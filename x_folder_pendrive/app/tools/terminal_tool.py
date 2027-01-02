import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, List

from app.tools.sandbox import PENDRIVE_ROOT, is_protected_pendrive_path, validate_workspace_dir


def _build_portable_env() -> Dict[str, str]:
    # Suntik laluan Python mudah alih pendrive ke hadapan PATH supaya modul seperti psutil sentiasa tersedia
    env = os.environ.copy()
    if os.name == "nt":
        py_win = PENDRIVE_ROOT / "runtime" / "python_win"
        pwsh_win = PENDRIVE_ROOT / "runtime" / "pwsh_win"
        bash_win = PENDRIVE_ROOT / "runtime" / "bash_win"
        busybox_win = PENDRIVE_ROOT / "runtime" / "busybox_win"
        extra = [str(d) for d in (py_win, py_win / "Scripts", pwsh_win, bash_win / "cmd", bash_win, busybox_win) if d.exists()]
        env["PATH"] = ";".join(extra + [env.get("PATH", "")])
        env["PYTHONUTF8"] = "1"
        env["NO_COLOR"] = "1"
    else:
        py_lin = PENDRIVE_ROOT / "runtime" / "python_linux" / "python" / "bin"
        extra = [str(py_lin)] if py_lin.exists() else []
        env["PATH"] = ":".join(extra + [env.get("PATH", "")])
        env["PYTHONUTF8"] = "1"
        env["NO_COLOR"] = "1"
    return env


ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
MUTATING_CMD_RE = re.compile(
    r"(?i)(?:\b(?:set-content|add-content|out-file|new-item|remove-item|move-item|copy-item|rename-item|clear-content|export-csv|tee-object|tee|touch|truncate|mkdir|rmdir|unlink|pip\s+install|pip\s+uninstall|npm\s+install|npm\s+uninstall|git\s+(?:add|commit|push|reset|checkout|rm|clean|merge|rebase)|sed\s+-i|write_text|write_bytes|rmtree|shutil\.move|shutil\.copy|os\.remove|os\.unlink)\b|(?:^|[\s;&|])(?:rm|del|erase|rd|mv|move|cp|copy|md)\s+|(?:>>|1>|2>|(?<![-=])>(?!=)))"
)


def _ensure_read_only_command(cmd_str: str) -> None:
    if MUTATING_CMD_RE.search(cmd_str or ""):
        raise PermissionError(
            "BLOCKED IN PLAN MODE (READ-ONLY): run_terminal does NOT allow creating, editing, or deleting files/folders (e.g., mkdir, touch, rm, redirection). "
            "Do NOT retry this command. Stop calling write/create tools and output your complete text plan ending with a `- [ ] Step 1: ...` To-Do checklist right now."
        )


def _find_windows_bash() -> tuple[List[str], str] | None:
    # Pengesanan GNU Bash 100% mudah alih daripada pendrive sahaja (tiada kebergantungan host Windows)
    for rel in (
        ("bash_win", "bin", "bash.exe"),
        ("bash_win", "bash.exe"),
        ("bash_win", "usr", "bin", "bash.exe"),
    ):
        cand = PENDRIVE_ROOT / "runtime" / Path(*rel)
        if cand.exists():
            return [str(cand), "-c"], "pendrive-bash"
    for rel in (("bash_win", "busybox.exe"), ("busybox_win", "busybox.exe")):
        local_bb = PENDRIVE_ROOT / "runtime" / rel[0] / rel[1]
        if local_bb.exists():
            return [str(local_bb), "sh", "-c"], "pendrive-busybox-sh"
    return None


def _resolve_shell_args(cmd_str: str, shell_pref: str = "auto") -> tuple[List[str] | str, bool, str]:
    # Kekalkan lalai asal: Windows = PowerShell 7 Portable (pwsh.exe), Linux = bash/sh
    pref = (shell_pref or "auto").strip().lower()
    if pref == "bash":
        if os.name == "nt":
            found = _find_windows_bash()
            if not found:
                raise FileNotFoundError(
                    "Bash mudah alih tidak ditemui dalam pendrive. Letakkan busybox.exe (~600 KB) di runtime/bash_win/busybox.exe, atau guna PowerShell 7."
                )
            prefix, label = found
            return [*prefix, cmd_str], False, label
        bash_bin = shutil.which("bash") or "/bin/sh"
        return [bash_bin, "-c", cmd_str], False, Path(bash_bin).name

    if os.name == "nt":
        local_pwsh = PENDRIVE_ROOT / "runtime" / "pwsh_win" / "pwsh.exe"
        sys_pwsh = shutil.which("pwsh")
        ps_bin = str(local_pwsh) if local_pwsh.exists() else (sys_pwsh or "powershell.exe")
        wrapped = f"[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; {cmd_str}"
        return [ps_bin, "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", wrapped], False, Path(ps_bin).name

    if pref == "pwsh":
        sys_pwsh = shutil.which("pwsh")
        if sys_pwsh:
            return [sys_pwsh, "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", cmd_str], False, "pwsh"

    bash_bin = shutil.which("bash") or "/bin/sh"
    return [bash_bin, "-c", cmd_str], False, Path(bash_bin).name


def _trim_tail_lines(text: str, max_lines: int = 2000, max_chars: int = 120000) -> str:
    clean = ANSI_ESCAPE_RE.sub("", text or "")
    lines = clean.splitlines()
    if len(lines) > max_lines:
        clean = f"...[{len(lines) - max_lines} baris awal dipotong; memaparkan {max_lines} baris terakhir]...\n" + "\n".join(lines[-max_lines:])
    if len(clean) > max_chars:
        clean = "...[output panjang dipendekkan]...\n" + clean[-max_chars:]
    return clean


def tool_run_terminal(workspace: Path, command: str, timeout_sec: int = 25, read_only: bool = False, max_lines: int = 2000, shell_pref: str = "auto") -> Dict[str, Any]:
    # Menjalankan arahan terminal di dalam folder workspace menggunakan Python mudah alih & PowerShell 7/Bash
    ws = validate_workspace_dir(str(workspace))
    cmd_str = (command or "").strip()
    if not cmd_str:
        raise ValueError("Arahan terminal tidak boleh kosong.")

    # Sekat arahan merbahaya tahap sistem akar
    blocked_patterns = ("rm -rf /", "mkfs", "dd if=", ":(){", "shutdown", "reboot", "format ")
    low = cmd_str.lower()
    if any(b in low for b in blocked_patterns):
        raise PermissionError("Arahan sistem berisiko tinggi disekat oleh keselamatan sandbox.")

    if is_protected_pendrive_path(ws):
        raise PermissionError("AKSES DISEKAT: Terminal tidak dibenarkan berjalan di dalam pendrive.")
    if read_only:
        _ensure_read_only_command(cmd_str)

    t_out = max(3, min(60, int(timeout_sec)))
    env = _build_portable_env()
    exec_args, use_shell, shell_used = _resolve_shell_args(cmd_str, shell_pref=shell_pref)
    if os.name == "nt" and shell_used in ("pendrive-bash", "pendrive-busybox-sh"):
        env["CHERE_INVOKING"] = "1"
        env["MSYS_NO_PATHCONV"] = "1"

    proc = subprocess.run(
        exec_args,
        shell=use_shell,
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=t_out,
    )
    stdout_trim = _trim_tail_lines(proc.stdout or "", max_lines=max_lines)
    stderr_trim = _trim_tail_lines(proc.stderr or "", max_lines=max_lines, max_chars=40000)
    return {
        "command": cmd_str,
        "shell": shell_used,
        "cwd": str(ws),
        "returncode": proc.returncode,
        "stdout": stdout_trim,
        "stderr": stderr_trim,
    }
