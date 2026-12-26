import os
from pathlib import Path
from typing import Any, Dict, List

from app.tools.sandbox import resolve_sandbox_target


def tool_read_file(workspace: Path, file_path: str, start_line: int = 1, end_line: int = 250) -> Dict[str, Any]:
    file_path = (file_path or '').strip().lstrip('@')
    # Membaca kandungan fail mengikut julat baris di dalam workspace
    target = resolve_sandbox_target(workspace, file_path, allow_nonexistent=False)
    if not target.is_file():
        raise FileNotFoundError(f"Fail tidak ditemui: {file_path}")

    s_line = max(1, int(start_line))
    e_line = max(s_line, min(s_line + 400, int(end_line)))

    raw_lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
    total_lines = len(raw_lines)
    sliced = raw_lines[s_line - 1 : e_line]
    numbered = "\n".join(f"{idx:04d}: {ln}" for idx, ln in enumerate(sliced, start=s_line))

    return {
        "file": target.relative_to(workspace).as_posix(),
        "total_lines": total_lines,
        "shown_range": f"{s_line}-{min(e_line, total_lines)}",
        "content": numbered,
    }


def tool_grep_search(workspace: Path, query: str, sub_dir: str = ".") -> Dict[str, Any]:
    # Mencari padanan teks atau nama fungsi merentas fail projek
    if not query or not query.strip():
        raise ValueError("Kata kunci carian grep tidak boleh kosong.")
    base = resolve_sandbox_target(workspace, sub_dir, allow_nonexistent=False)
    ignore_dirs = {".git", "__pycache__", "node_modules", ".venv", "venv"}
    text_exts = {".py", ".html", ".css", ".js", ".ts", ".json", ".md", ".txt", ".sql", ".sh", ".bat", ".yaml", ".yml"}

    q_low = query.strip().lower()
    hits: List[Dict[str, Any]] = []

    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in ignore_dirs and not d.startswith(".")]
        for fn in sorted(files):
            fp = Path(root) / fn
            if fp.suffix.lower() not in text_exts:
                continue
            try:
                lines = fp.read_text(encoding="utf-8", errors="ignore").splitlines()
                for idx, ln in enumerate(lines, start=1):
                    if q_low in ln.lower():
                        hits.append({
                            "file": fp.relative_to(workspace).as_posix(),
                            "line": idx,
                            "text": ln.strip()[:180],
                        })
                        if len(hits) >= 60:
                            break
            except Exception:
                pass
            if len(hits) >= 60:
                break
        if len(hits) >= 60:
            break

    return {"query": query, "hits": hits, "total_hits": len(hits)}
