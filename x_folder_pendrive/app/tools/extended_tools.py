import ast
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List

from app.tools.sandbox import (
    PENDRIVE_ROOT,
    is_protected_pendrive_path,
    resolve_sandbox_target,
    validate_workspace_dir,
)
from app.tools.staging import snapshot_before_mutation


def tool_create_directory(workspace: Path, dir_path: str) -> Dict[str, Any]:
    clean_p = (dir_path or "").strip().lstrip("@")
    if not clean_p:
        raise ValueError("Laluan direktori tidak boleh kosong.")
    target = resolve_sandbox_target(workspace, clean_p, allow_nonexistent=True)
    if target.exists() and not target.is_dir():
        raise FileExistsError(f"Laluan sudah wujud sebagai fail: {clean_p}")
    target.mkdir(parents=True, exist_ok=True)
    return {
        "status": "directory_ready",
        "directory": target.relative_to(workspace).as_posix(),
    }


def tool_move_or_delete_file(
    workspace: Path,
    action: str,
    source_path: str,
    dest_path: str = "",
) -> Dict[str, Any]:
    act = (action or "").strip().lower()
    if act not in ("move", "rename", "delete"):
        raise ValueError("Tindakan tidak sah. Gunakan 'move', 'rename', atau 'delete'.")

    src_clean = (source_path or "").strip().lstrip("@")
    src = resolve_sandbox_target(workspace, src_clean, allow_nonexistent=False)
    if src == workspace:
        raise PermissionError("Tidak dibenarkan memindah atau memadam folder akar workspace.")

    if act == "delete":
        if src.is_dir():
            if any(src.iterdir()):
                raise IsADirectoryError(
                    f"Folder '{src_clean}' tidak kosong. Kosongkan isi fail dahulu demi keselamatan."
                )
            src.rmdir()
            return {"status": "deleted_empty_dir", "target": src_clean}
        snapshot_before_mutation(workspace, src, action="delete")
        src.unlink()
        return {
            "status": "deleted_file",
            "deleted": src_clean,
            "staged_backup": True,
        }

    dst_clean = (dest_path or "").strip().lstrip("@")
    if not dst_clean:
        raise ValueError("dest_path wajib diisi untuk tindakan 'move' atau 'rename'.")
    dst = resolve_sandbox_target(workspace, dst_clean, allow_nonexistent=True)
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_file():
        snapshot_before_mutation(workspace, src, action="delete")
        snapshot_before_mutation(workspace, dst, action="write")
    shutil.move(str(src), str(dst))
    return {
        "status": f"{act}_ok",
        "from": src_clean,
        "to": dst.relative_to(workspace).as_posix(),
    }


def tool_code_outline_and_check(workspace: Path, file_path: str) -> Dict[str, Any]:
    clean_p = (file_path or "").strip().lstrip("@")
    target = resolve_sandbox_target(workspace, clean_p, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail tidak ditemui: {clean_p}")

    raw = target.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    ext = target.suffix.lower()
    rel = target.relative_to(workspace).as_posix()

    if ext == ".py":
        try:
            tree = ast.parse(raw, filename=rel)
        except SyntaxError as exc:
            return {
                "file": rel,
                "language": "python",
                "syntax_ok": False,
                "error_line": exc.lineno,
                "error_msg": str(exc.msg),
                "total_lines": len(lines),
            }

        imports: List[str] = []
        classes: List[Dict[str, Any]] = []
        functions: List[Dict[str, Any]] = []

        for node in tree.body:
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.append(node.module)
            elif isinstance(node, ast.ClassDef):
                methods = [
                    f"{sub.name}(L{sub.lineno})"
                    for sub in node.body
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef))
                ]
                classes.append({"name": node.name, "line": node.lineno, "methods": methods[:25]})
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args_list = [a.arg for a in node.args.args]
                functions.append({
                    "name": node.name,
                    "async": isinstance(node, ast.AsyncFunctionDef),
                    "line": node.lineno,
                    "args": args_list,
                })

        return {
            "file": rel,
            "language": "python",
            "syntax_ok": True,
            "total_lines": len(lines),
            "imports": list(dict.fromkeys(imports))[:30],
            "classes": classes[:25],
            "functions": functions[:40],
        }

    if ext == ".json":
        try:
            parsed = json.loads(raw)
            top_keys = list(parsed.keys())[:30] if isinstance(parsed, dict) else f"list[{len(parsed)}]"
            return {"file": rel, "language": "json", "syntax_ok": True, "total_lines": len(lines), "structure": top_keys}
        except json.JSONDecodeError as exc:
            return {"file": rel, "language": "json", "syntax_ok": False, "error_line": exc.lineno, "error_msg": str(exc.msg)}

    # Ringkasan umum untuk HTML/CSS/JS/MD
    headings_or_defs: List[str] = []
    for idx, ln in enumerate(lines, start=1):
        s = ln.strip()
        if s.startswith(("#", "function ", "async function ", "class ", "export ", "<section", "<form", "<script")):
            headings_or_defs.append(f"L{idx}: {s[:100]}")
        if len(headings_or_defs) >= 35:
            break

    return {
        "file": rel,
        "language": ext.lstrip(".") or "text",
        "total_lines": len(lines),
        "outline": headings_or_defs,
    }


def tool_inspect_workspace_image(workspace: Path, file_path: str) -> Dict[str, Any]:
    clean_p = (file_path or "").strip().lstrip("@")
    target = resolve_sandbox_target(workspace, clean_p, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail imej tidak ditemui: {clean_p}")

    rel = target.relative_to(workspace).as_posix()
    size_kb = round(target.stat().st_size / 1024.0, 2)

    try:
        from PIL import Image  # type: ignore

        with Image.open(target) as im:
            w, h = im.size
            fmt = im.format or target.suffix.lstrip(".").upper()
            mode = im.mode
            small = im.convert("RGB").resize((16, 16))
            pixels = list(small.getdata())
            avg_r = sum(p[0] for p in pixels) // len(pixels)
            avg_g = sum(p[1] for p in pixels) // len(pixels)
            avg_b = sum(p[2] for p in pixels) // len(pixels)
            avg_hex = f"#{avg_r:02x}{avg_g:02x}{avg_b:02x}"
            return {
                "file": rel,
                "format": fmt,
                "color_mode": mode,
                "width_px": w,
                "height_px": h,
                "aspect_ratio": round(w / max(1, h), 3),
                "size_kb": size_kb,
                "average_color_hex": avg_hex,
                "note": "Untuk audit visual kandungan penuh, minta pengguna seret imej ini ke kotak sembang VLM.",
            }
    except ImportError:
        return {
            "file": rel,
            "extension": target.suffix.lower(),
            "size_kb": size_kb,
            "note": "Pillow tidak dipasang; metadata asas fail dikembalikan.",
        }


def tool_run_python_eval(workspace: Path, code: str, timeout_sec: int = 20) -> Dict[str, Any]:
    ws = validate_workspace_dir(str(workspace))
    if is_protected_pendrive_path(ws):
        raise PermissionError("AKSES DISEKAT: Tidak dibenarkan menjalankan kod di dalam pendrive.")

    snippet = (code or "").strip()
    if not snippet:
        raise ValueError("Kod Python tidak boleh kosong.")

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    if os.name == "nt":
        py_win = PENDRIVE_ROOT / "runtime" / "python_win" / "python.exe"
        py_bin = str(py_win) if py_win.exists() else sys.executable
    else:
        py_lin = PENDRIVE_ROOT / "runtime" / "python_linux" / "python" / "bin" / "python3"
        py_bin = str(py_lin) if py_lin.exists() else sys.executable

    t_out = max(3, min(45, int(timeout_sec)))
    proc = subprocess.run(
        [py_bin, "-c", snippet],
        cwd=str(ws),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=t_out,
    )
    return {
        "returncode": proc.returncode,
        "stdout": (proc.stdout or "")[-3500:],
        "stderr": (proc.stderr or "")[-2000:],
    }


def tool_update_project_memory(
    workspace: Path,
    rule_entry: str,
    section: str = "Project Rules & Architecture",
) -> Dict[str, Any]:
    entry = (rule_entry or "").strip()
    if not entry:
        raise ValueError("Kandungan memori projek tidak boleh kosong.")

    rules_path = resolve_sandbox_target(workspace, "llm_rules.md", allow_nonexistent=True)
    sec_title = (section or "Project Rules & Architecture").strip()
    existing = rules_path.read_text(encoding="utf-8") if rules_path.exists() else "# Project Rules & Persistent Memory (llm_rules.md)\n"

    header = f"## {sec_title}"
    bullet = f"- {entry}" if not entry.startswith("-") else entry

    if bullet in existing:
        return {"status": "already_exists", "file": "llm_rules.md", "section": sec_title}

    if header in existing:
        parts = existing.split(header, 1)
        updated = f"{parts[0]}{header}\n{bullet}{parts[1]}"
    else:
        updated = f"{existing.rstrip()}\n\n{header}\n{bullet}\n"

    rules_path.write_text(updated, encoding="utf-8")
    return {
        "status": "memory_saved",
        "file": "llm_rules.md",
        "section": sec_title,
        "entry": bullet,
    }
