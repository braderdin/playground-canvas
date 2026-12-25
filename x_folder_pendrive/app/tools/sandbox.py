import os
import platform
import re
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Optional

PENDRIVE_ROOT = Path(__file__).resolve().parent.parent.parent


def _get_pendrive_mount_root() -> Optional[Path]:
    # Kesan titik mount fizikal pendrive USB supaya keseluruhan pemacu USB turut dikunci
    try:
        if os.name == "nt":
            drv = PENDRIVE_ROOT.drive
            if drv:
                return Path(drv + "\\").resolve()
        else:
            res = subprocess.run(
                ["df", "--output=target", str(PENDRIVE_ROOT)],
                capture_output=True,
                text=True,
                timeout=3,
            )
            lines = [ln.strip() for ln in (res.stdout or "").splitlines() if ln.strip()]
            if len(lines) >= 2:
                mnt = Path(lines[-1]).resolve()
                # Kunci jika mount point khusus USB (cth. /media/..., /mnt/e, /run/media/...) dan bukan /
                if str(mnt) not in ("/", "/home", "/mnt", "/media"):
                    return mnt
    except Exception:
        pass
    return None


USB_MOUNT_ROOT = _get_pendrive_mount_root()


def translate_user_path(raw_path: str) -> Path:
    # Tukar laluan Windows (D:\projek) <-> WSL (/mnt/d/projek) secara automatik
    p_str = (raw_path or "").strip().strip('"').strip("'")
    if not p_str:
        raise ValueError("Laluan folder kosong.")

    is_wsl = "microsoft" in platform.release().lower() or "wsl" in platform.release().lower()

    if os.name != "nt":
        # Contoh: D:\Folder\Sub -> /mnt/d/Folder/Sub
        win_match = re.match(r"^([a-zA-Z]):[\\/](.*)$", p_str)
        if win_match:
            drive_letter = win_match.group(1).lower()
            rest = win_match.group(2).replace("\\", "/")
            p_str = f"/mnt/{drive_letter}/{rest}".rstrip("/") or f"/mnt/{drive_letter}"
    else:
        # Contoh: /mnt/d/Folder/Sub -> D:\Folder\Sub
        wsl_match = re.match(r"^/mnt/([a-zA-Z])(?:/(.*))?$", p_str)
        if wsl_match:
            drive_letter = wsl_match.group(1).upper()
            rest = (wsl_match.group(2) or "").replace("/", "\\")
            p_str = f"{drive_letter}:\\{rest}"
        elif is_wsl is False and p_str.startswith("/"):
            p_str = p_str.replace("/", "\\")

    return Path(p_str).expanduser().resolve()


def is_protected_pendrive_path(candidate: Path) -> bool:
    # Kunci mutlak folder pendrive dan semua sub-foldernya daripada akses model
    cand = candidate.resolve()
    protected_roots = [PENDRIVE_ROOT]
    if USB_MOUNT_ROOT is not None:
        protected_roots.append(USB_MOUNT_ROOT)

    for root in protected_roots:
        if cand == root or root in cand.parents:
            return True
    return False


def validate_workspace_dir(raw_path: str) -> Path:
    target = translate_user_path(raw_path)
    if is_protected_pendrive_path(target):
        raise PermissionError(
            "AKSES DISEKAT: Folder pendrive & fail sistem AI Pocket Lab dikunci sepenuhnya daripada akses model."
        )
    if not target.exists():
        raise FileNotFoundError(f"Folder tidak ditemui: {target}")
    if not target.is_dir():
        raise NotADirectoryError(f"Laluan bukan folder: {target}")
    return target


def resolve_sandbox_target(workspace_dir: Path, rel_or_abs: str, allow_nonexistent: bool = False) -> Path:
    # Pastikan setiap operasi fail kekal di dalam workspace_dir dan tidak menyentuh pendrive
    ws = workspace_dir.resolve()
    if is_protected_pendrive_path(ws):
        raise PermissionError("AKSES DISEKAT: Workspace berada di dalam kawasan pendrive yang dikunci.")

    raw = (rel_or_abs or ".").strip()
    cand_raw = Path(raw)
    if cand_raw.is_absolute():
        target = translate_user_path(raw)
    else:
        target = (ws / cand_raw).resolve()

    if is_protected_pendrive_path(target):
        raise PermissionError("AKSES DISEKAT: Cubaan mencapai fail pendrive telah dihalang.")

    if target != ws and ws not in target.parents:
        raise PermissionError(
            f"AKSES DISEKAT: Laluan '{target}' berada di luar folder projek aktif ({ws})."
        )

    if not allow_nonexistent and not target.exists():
        raise FileNotFoundError(f"Fail atau folder tidak ditemui: {target}")

    return target


def build_workspace_tree(workspace_dir: Path, max_entries: int = 120) -> List[Dict[str, Any]]:
    # Senaraikan folder dan fail dalam workspace aktif untuk paparan Zon 2 WebUI
    ws = validate_workspace_dir(str(workspace_dir))
    items: List[Dict[str, Any]] = []
    ignore_dirs = {".git", "__pycache__", "node_modules", ".venv", "venv", ".next"}

    for root, dirs, files in os.walk(ws):
        root_p = Path(root)
        dirs[:] = sorted([d for d in dirs if d not in ignore_dirs and not d.startswith(".")])
        rel_dir = root_p.relative_to(ws)

        if str(rel_dir) != ".":
            items.append({
                "type": "dir",
                "rel_path": rel_dir.as_posix(),
                "name": root_p.name,
                "depth": len(rel_dir.parts),
            })
            if len(items) >= max_entries:
                break

        for fn in sorted(files):
            if fn.startswith(".") or fn.endswith(".bak"):
                continue
            fp = root_p / fn
            rel_f = fp.relative_to(ws)
            items.append({
                "type": "file",
                "rel_path": rel_f.as_posix(),
                "name": fn,
                "depth": len(rel_f.parts),
                "size_kb": round(fp.stat().st_size / 1024, 1),
            })
            if len(items) >= max_entries:
                break
        if len(items) >= max_entries:
            break

    return items
