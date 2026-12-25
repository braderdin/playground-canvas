import shutil
from pathlib import Path
from typing import Any, Dict

from app.tools.sandbox import resolve_sandbox_target


def tool_write_file(workspace: Path, file_path: str, content: str) -> Dict[str, Any]:
    # Menulis atau mencipta fail baharu di dalam workspace (dengan sandaran .bak jika fail wujud)
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=True)
    target.parent.mkdir(parents=True, exist_ok=True)

    backed_up = False
    if target.exists() and target.is_file():
        bak_path = target.with_name(target.name + ".bak")
        shutil.copy2(target, bak_path)
        backed_up = True

    target.write_text(content, encoding="utf-8")
    return {
        "status": "written",
        "file": target.relative_to(workspace).as_posix(),
        "bytes": len(content.encode("utf-8")),
        "backup_created": backed_up,
    }


def tool_replace_in_file(workspace: Path, file_path: str, old_text: str, new_text: str) -> Dict[str, Any]:
    # Menggantikan blok teks tepat di dalam fail sedia ada (dengan sandaran .bak)
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail tidak ditemui: {file_path}")

    original = target.read_text(encoding="utf-8")
    if old_text not in original:
        raise ValueError(f"Teks sasaran tidak ditemui di dalam {file_path}. Baca fail dahulu untuk semak teks tepat.")

    bak_path = target.with_name(target.name + ".bak")
    shutil.copy2(target, bak_path)

    updated = original.replace(old_text, new_text, 1)
    target.write_text(updated, encoding="utf-8")
    return {
        "status": "replaced",
        "file": target.relative_to(workspace).as_posix(),
        "backup_created": True,
    }
