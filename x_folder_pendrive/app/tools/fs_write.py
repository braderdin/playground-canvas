import re
import shutil
from pathlib import Path
from typing import Any, Dict

from app.tools.sandbox import resolve_sandbox_target

LEAKED_THINK_RE = re.compile(
    r"(<\|channel>thought.*?<channel\|>|<think>.*?</think>|<\|think\|>)",
    re.DOTALL | re.IGNORECASE,
)


def _sanitize_code_content(text: str) -> str:
    # Buang sebarang blok pemikiran dalaman model jika tersilap masuk ke dalam kandungan fail
    cleaned = LEAKED_THINK_RE.sub("", text or "")
    return cleaned.lstrip("\n") if cleaned != (text or "") else (text or "")


def tool_write_file(workspace: Path, file_path: str, content: str) -> Dict[str, Any]:
    file_path = (file_path or '').strip().lstrip('@')
    # Menulis atau mencipta fail baharu di dalam workspace (dengan sandaran .bak jika fail wujud)
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    clean_content = _sanitize_code_content(content)

    backed_up = False
    if target.exists() and target.is_file():
        bak_path = target.with_name(target.name + ".bak")
        shutil.copy2(target, bak_path)
        backed_up = True

    target.write_text(clean_content, encoding="utf-8")
    return {
        "status": "written",
        "file": target.relative_to(workspace).as_posix(),
        "bytes": len(clean_content.encode("utf-8")),
        "backup_created": backed_up,
    }


def tool_replace_in_file(workspace: Path, file_path: str, old_text: str, new_text: str) -> Dict[str, Any]:
    file_path = (file_path or '').strip().lstrip('@')
    # Menggantikan blok teks tepat di dalam fail sedia ada (dengan sandaran .bak)
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail tidak ditemui: {file_path}")

    original = target.read_text(encoding="utf-8")
    if old_text not in original:
        raise ValueError(f"Teks sasaran tidak ditemui di dalam {file_path}. Baca fail dahulu untuk semak teks tepat.")

    clean_new = _sanitize_code_content(new_text)
    bak_path = target.with_name(target.name + ".bak")
    shutil.copy2(target, bak_path)

    updated = original.replace(old_text, clean_new, 1)
    target.write_text(updated, encoding="utf-8")
    return {
        "status": "replaced",
        "file": target.relative_to(workspace).as_posix(),
        "backup_created": True,
    }
