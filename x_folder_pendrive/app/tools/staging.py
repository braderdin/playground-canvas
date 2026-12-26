import difflib
import hashlib
import json
import shutil
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from app.tools.sandbox import resolve_sandbox_target

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
DEFAULT_STAGING_ROOT = ROOT_DIR / "logs_db" / "staging"
MANIFEST_NAME = "manifest.json"
MAX_DIFF_BYTES = 2 * 1024 * 1024


def _workspace_key(workspace: Path) -> str:
    # Hasilkan kunci hash unik dan selamat bagi setiap laluan workspace
    norm = str(workspace.resolve()).replace("\\", "/").lower()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def _ws_stage_dir(workspace: Path, staging_root: Optional[Path] = None) -> Path:
    base = staging_root or DEFAULT_STAGING_ROOT
    d = base / _workspace_key(workspace)
    return d


def _manifest_path(workspace: Path, staging_root: Optional[Path] = None) -> Path:
    return _ws_stage_dir(workspace, staging_root) / MANIFEST_NAME


def _load_manifest(workspace: Path, staging_root: Optional[Path] = None) -> Dict[str, Any]:
    mp = _manifest_path(workspace, staging_root)
    if not mp.exists():
        return {"workspace": str(workspace.resolve()), "files": {}}
    try:
        data = json.loads(mp.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("files"), dict):
            return {"workspace": str(workspace.resolve()), "files": {}}
        return data
    except Exception:
        return {"workspace": str(workspace.resolve()), "files": {}}


def _save_manifest(workspace: Path, data: Dict[str, Any], staging_root: Optional[Path] = None) -> None:
    d = _ws_stage_dir(workspace, staging_root)
    files = data.get("files", {})
    if not files:
        if d.exists():
            shutil.rmtree(d, ignore_errors=True)
        return
    d.mkdir(parents=True, exist_ok=True)
    _manifest_path(workspace, staging_root).write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _snap_filename(rel_path: str) -> str:
    digest = hashlib.sha256(rel_path.encode("utf-8")).hexdigest()[:24]
    return f"snap_{digest}.bin"


def _is_probably_binary(data: bytes) -> bool:
    if not data:
        return False
    return b"\x00" in data[:8192]


def _read_text_safe(path: Path) -> Tuple[Optional[str], bool]:
    if not path.exists() or not path.is_file():
        return "", False
    raw = path.read_bytes()
    if len(raw) > MAX_DIFF_BYTES or _is_probably_binary(raw):
        return None, True
    return raw.decode("utf-8", errors="replace").replace("\r\n", "\n"), False


def _compute_diff_and_counts(
    orig_text: Optional[str],
    curr_text: Optional[str],
    rel_path: str,
    orig_exists: bool,
    curr_exists: bool,
    is_binary: bool,
) -> Tuple[str, int, int]:
    if is_binary:
        return "(Fail binari atau melebihi had saiz pratonton diff 2 MB.)", 0, 0

    o_lines = (orig_text or "").splitlines() if orig_exists else []
    c_lines = (curr_text or "").splitlines() if curr_exists else []
    diff_lines = list(
        difflib.unified_diff(
            o_lines,
            c_lines,
            fromfile=f"asal/{rel_path}" if orig_exists else "/dev/null",
            tofile=f"baharu/{rel_path}" if curr_exists else "/dev/null",
            lineterm="",
            n=3,
        )
    )
    added = sum(1 for ln in diff_lines if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in diff_lines if ln.startswith("-") and not ln.startswith("---"))
    return "\n".join(diff_lines), added, removed


def snapshot_before_mutation(
    workspace: Path,
    target: Path,
    action: str = "write",
    staging_root: Optional[Path] = None,
) -> None:
    # Simpan snapshot asal sebelum mutasi pertama sahaja (tanpa .bak dalam workspace)
    try:
        rel_path = target.resolve().relative_to(workspace.resolve()).as_posix()
    except Exception:
        return

    data = _load_manifest(workspace, staging_root)
    files = data["files"]
    existed_now = target.exists() and target.is_file()

    # Jika sudah direkodkan dalam sesi staging semasa, kekalkan snapshot asal
    if rel_path in files:
        entry = files[rel_path]
        if action == "delete" and not entry.get("orig_exists", False):
            # Fail baharu yang dipadam sebelum disimpan: buang rekod staging
            snap_name = entry.get("snap_file")
            if snap_name:
                sp = _ws_stage_dir(workspace, staging_root) / snap_name
                if sp.exists():
                    sp.unlink(missing_ok=True)
            files.pop(rel_path, None)
            _save_manifest(workspace, data, staging_root)
        return

    d = _ws_stage_dir(workspace, staging_root)
    d.mkdir(parents=True, exist_ok=True)

    snap_file: Optional[str] = None
    orig_size = 0
    if existed_now:
        snap_file = _snap_filename(rel_path)
        shutil.copy2(target, d / snap_file)
        orig_size = target.stat().st_size

    status = "deleted" if action == "delete" else ("modified" if existed_now else "created")
    files[rel_path] = {
        "rel_path": rel_path,
        "status": status,
        "orig_exists": existed_now,
        "orig_size": orig_size,
        "snap_file": snap_file,
        "ts": time.time(),
    }
    _save_manifest(workspace, data, staging_root)


def _derive_live_status(entry: Dict[str, Any], target: Path) -> str:
    orig_exists = bool(entry.get("orig_exists", False))
    curr_exists = target.exists() and target.is_file()
    if not orig_exists and curr_exists:
        return "created"
    if orig_exists and not curr_exists:
        return "deleted"
    if orig_exists and curr_exists:
        return "modified"
    return "noop"


def list_staged_changes(
    workspace: Path,
    staging_root: Optional[Path] = None,
) -> List[Dict[str, Any]]:
    data = _load_manifest(workspace, staging_root)
    files = data.get("files", {})
    stage_dir = _ws_stage_dir(workspace, staging_root)
    items: List[Dict[str, Any]] = []

    for rel_path, entry in sorted(files.items(), key=lambda kv: kv[1].get("ts", 0), reverse=True):
        try:
            target = resolve_sandbox_target(workspace, rel_path, allow_nonexistent=True)
        except Exception:
            continue
        live_status = _derive_live_status(entry, target)
        if live_status == "noop":
            continue

        orig_exists = bool(entry.get("orig_exists", False))
        curr_exists = target.exists() and target.is_file()
        snap_path = stage_dir / entry["snap_file"] if entry.get("snap_file") else Path()

        orig_text, orig_bin = _read_text_safe(snap_path) if orig_exists else ("", False)
        curr_text, curr_bin = _read_text_safe(target) if curr_exists else ("", False)
        is_binary = orig_bin or curr_bin

        _, added, removed = _compute_diff_and_counts(
            orig_text, curr_text, rel_path, orig_exists, curr_exists, is_binary
        )
        size_bytes = target.stat().st_size if curr_exists else int(entry.get("orig_size", 0))
        items.append({
            "rel_path": rel_path,
            "status": live_status,
            "added": added,
            "removed": removed,
            "is_binary": is_binary,
            "size_bytes": size_bytes,
            "ts": entry.get("ts", 0),
        })
    return items


def get_staged_diff(
    workspace: Path,
    rel_path: str,
    staging_root: Optional[Path] = None,
) -> Dict[str, Any]:
    clean_rel = (rel_path or "").strip().replace("\\", "/").lstrip("/")
    data = _load_manifest(workspace, staging_root)
    entry = data.get("files", {}).get(clean_rel)
    if not entry:
        raise FileNotFoundError(f"Tiada perubahan sementara untuk fail: {clean_rel}")

    target = resolve_sandbox_target(workspace, clean_rel, allow_nonexistent=True)
    stage_dir = _ws_stage_dir(workspace, staging_root)
    orig_exists = bool(entry.get("orig_exists", False))
    curr_exists = target.exists() and target.is_file()
    snap_path = stage_dir / entry["snap_file"] if entry.get("snap_file") else Path()

    orig_text, orig_bin = _read_text_safe(snap_path) if orig_exists else ("", False)
    curr_text, curr_bin = _read_text_safe(target) if curr_exists else ("", False)
    is_binary = orig_bin or curr_bin

    diff_text, added, removed = _compute_diff_and_counts(
        orig_text, curr_text, clean_rel, orig_exists, curr_exists, is_binary
    )
    return {
        "rel_path": clean_rel,
        "status": _derive_live_status(entry, target),
        "added": added,
        "removed": removed,
        "is_binary": is_binary,
        "diff": diff_text,
    }


def _cleanup_entry_snapshot(stage_dir: Path, entry: Dict[str, Any]) -> None:
    snap_name = entry.get("snap_file")
    if snap_name:
        sp = stage_dir / snap_name
        if sp.exists():
            sp.unlink(missing_ok=True)


def keep_staged(
    workspace: Path,
    rel_path: Optional[str] = None,
    staging_root: Optional[Path] = None,
) -> Dict[str, Any]:
    # Kekalkan fail semasa dalam workspace dan padam snapshot sementara
    data = _load_manifest(workspace, staging_root)
    files = data.get("files", {})
    stage_dir = _ws_stage_dir(workspace, staging_root)

    keys = [rel_path.strip().replace("\\", "/").lstrip("/")] if rel_path else list(files.keys())
    kept: List[str] = []
    for k in keys:
        entry = files.pop(k, None)
        if entry is not None:
            _cleanup_entry_snapshot(stage_dir, entry)
            kept.append(k)

    _save_manifest(workspace, data, staging_root)
    return {"status": "kept", "count": len(kept), "files": kept}


def discard_staged(
    workspace: Path,
    rel_path: Optional[str] = None,
    staging_root: Optional[Path] = None,
) -> Dict[str, Any]:
    # Pulihkan fail ke keadaan asal daripada snapshot atau padam jika fail baharu
    data = _load_manifest(workspace, staging_root)
    files = data.get("files", {})
    stage_dir = _ws_stage_dir(workspace, staging_root)

    keys = [rel_path.strip().replace("\\", "/").lstrip("/")] if rel_path else list(files.keys())
    discarded: List[str] = []
    for k in keys:
        entry = files.pop(k, None)
        if entry is None:
            continue
        target = resolve_sandbox_target(workspace, k, allow_nonexistent=True)
        orig_exists = bool(entry.get("orig_exists", False))
        snap_name = entry.get("snap_file")

        if orig_exists and snap_name:
            snap_path = stage_dir / snap_name
            if snap_path.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(snap_path, target)
        else:
            if target.exists() and target.is_file():
                target.unlink(missing_ok=True)
                # Buang folder induk kosong jika dicipta semata-mata untuk fail ini
                parent = target.parent
                ws_res = workspace.resolve()
                while parent != ws_res and parent.exists():
                    try:
                        if any(parent.iterdir()):
                            break
                        parent.rmdir()
                        parent = parent.parent
                    except Exception:
                        break

        _cleanup_entry_snapshot(stage_dir, entry)
        discarded.append(k)

    _save_manifest(workspace, data, staging_root)
    return {"status": "discarded", "count": len(discarded), "files": discarded}
