import subprocess
from pathlib import Path
from typing import Any, Dict

from app.tools.sandbox import is_protected_pendrive_path, validate_workspace_dir


def tool_run_terminal(workspace: Path, command: str, timeout_sec: int = 25) -> Dict[str, Any]:
    # Menjalankan arahan terminal di dalam folder workspace sahaja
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

    t_out = max(3, min(60, int(timeout_sec)))
    proc = subprocess.run(
        cmd_str,
        shell=True,
        cwd=str(ws),
        capture_output=True,
        text=True,
        timeout=t_out,
    )
    stdout_trim = (proc.stdout or "")[-3500:]
    stderr_trim = (proc.stderr or "")[-2000:]
    return {
        "command": cmd_str,
        "cwd": str(ws),
        "returncode": proc.returncode,
        "stdout": stdout_trim,
        "stderr": stderr_trim,
    }
