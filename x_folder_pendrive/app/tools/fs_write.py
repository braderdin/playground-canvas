import re
import shutil
from pathlib import Path
from typing import Any, Dict

from app.tools.sandbox import resolve_sandbox_target

LEAKED_THINK_RE = re.compile(
    r"(<\|channel>thought.*?<channel\|>|<think>.*?</think>|<\|think\|>)",
    re.DOTALL | re.IGNORECASE,
)
LINE_NUM_PREFIX_RE = re.compile(r"^\d{3,5}:\s?")


def _sanitize_code_content(text: str) -> str:
    # Buang sebarang blok pemikiran dalaman model jika tersilap masuk ke dalam kandungan fail
    cleaned = LEAKED_THINK_RE.sub("", text or "")
    return cleaned.lstrip("\n") if cleaned != (text or "") else (text or "")


def _strip_line_prefixes(block: str) -> str:
    lines = block.splitlines()
    if not lines:
        return block
    prefixed_count = sum(1 for ln in lines if LINE_NUM_PREFIX_RE.match(ln))
    if prefixed_count >= max(1, len(lines) // 2):
        return "\n".join(LINE_NUM_PREFIX_RE.sub("", ln, count=1) for ln in lines)
    return block


def tool_write_file(workspace: Path, file_path: str, content: str) -> Dict[str, Any]:
    file_path = (file_path or "").strip().lstrip("@")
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
    file_path = (file_path or "").strip().lstrip("@")
    # Menggantikan blok teks tepat di dalam fail sedia ada (dengan sandaran .bak & normalisasi baris)
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail tidak ditemui: {file_path}")

    original = target.read_text(encoding="utf-8").replace("\r\n", "\n")
    clean_old = _strip_line_prefixes(_sanitize_code_content(old_text)).replace("\r\n", "\n")
    clean_new = _strip_line_prefixes(_sanitize_code_content(new_text)).replace("\r\n", "\n")

    updated = ""
    if clean_old and clean_old in original:
        updated = original.replace(clean_old, clean_new, 1)
    else:
        # Padanan pintar mengikut baris jika terdapat perbezaan ruang kosong di hujung baris
        orig_lines = original.split("\n")
        old_lines = [ln.rstrip() for ln in clean_old.split("\n")]
        n_old = len(old_lines)
        match_idx = -1
        if n_old > 0 and any(old_lines):
            for i in range(len(orig_lines) - n_old + 1):
                if [ln.rstrip() for ln in orig_lines[i : i + n_old]] == old_lines:
                    match_idx = i
                    break
        if match_idx == -1:
            raise ValueError(
                f"Teks sasaran tidak ditemui di dalam {file_path}. Gunakan read_file untuk menyemak baris tepat tanpa nombor baris."
            )
        merged_lines = orig_lines[:match_idx] + clean_new.split("\n") + orig_lines[match_idx + n_old :]
        updated = "\n".join(merged_lines)

    bak_path = target.with_name(target.name + ".bak")
    shutil.copy2(target, bak_path)
    target.write_text(updated, encoding="utf-8")
    return {
        "status": "replaced",
        "file": target.relative_to(workspace).as_posix(),
        "backup_created": True,
    }
