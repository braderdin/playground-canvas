import fnmatch
import os
from pathlib import Path
from typing import Any, Dict, List

from app.tools.sandbox import resolve_sandbox_target


def tool_list_dir(workspace: Path, path: str = ".") -> Dict[str, Any]:
    # Menyenaraikan kandungan folder di dalam workspace aktif
    target = resolve_sandbox_target(workspace, path, allow_nonexistent=False)
    if not target.is_dir():
        raise NotADirectoryError(f"Bukan direktori: {path}")

    entries: List[Dict[str, Any]] = []
    for item in sorted(target.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
        if item.name.startswith("."):
            continue
        entries.append({
            "name": item.name,
            "type": "dir" if item.is_dir() else "file",
            "rel_path": item.relative_to(workspace).as_posix(),
            "size_bytes": 0 if item.is_dir() else item.stat().st_size,
        })
        if len(entries) >= 150:
            break

    return {"directory": target.relative_to(workspace).as_posix(), "count": len(entries), "entries": entries}


def tool_file_search(workspace: Path, pattern: str = "*", sub_dir: str = ".") -> Dict[str, Any]:
    # Mencari fail mengikut corak glob (cth. *.py, *.html) di dalam workspace
    base = resolve_sandbox_target(workspace, sub_dir, allow_nonexistent=False)
    if not base.is_dir():
        raise NotADirectoryError(f"Bukan direktori: {sub_dir}")

    ignore_dirs = {".git", "__pycache__", "node_modules", ".venv", "venv"}
    matches: List[str] = []
    pat = pattern.strip() or "*"

    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in ignore_dirs and not d.startswith(".")]
        for fn in sorted(files):
            if fnmatch.fnmatch(fn, pat) or fnmatch.fnmatch(fn.lower(), pat.lower()):
                rel = (Path(root) / fn).relative_to(workspace).as_posix()
                matches.append(rel)
                if len(matches) >= 100:
                    break
        if len(matches) >= 100:
            break

    return {"pattern": pat, "matches": matches, "total": len(matches)}
