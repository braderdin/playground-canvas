# ==============================================================================
# SYNC HF SPACE (braderdin007/mini-engine) -> x-hf-space/mini-engine
# ==============================================================================
import argparse
import hashlib
import json
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from dotenv import dotenv_values
from huggingface_hub import HfApi, snapshot_download

ROOT_DIR = Path("/home/braderdin/playground-canvas")
ENV_FILE = ROOT_DIR / ".env.local"
DEFAULT_REPO_ID = "braderdin007/mini-engine"
DEFAULT_TARGET = ROOT_DIR / "x-hf-space" / "mini-engine"
META_FILENAME = ".hf_sync_meta.json"


# ==============================================================================
# BANTUAN HASH & PENAPISAN FAIL
# ==============================================================================
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def should_ignore(rel_path: Path) -> bool:
    parts = rel_path.parts
    if any(p in {".cache", ".git", "__pycache__"} for p in parts):
        return True
    if rel_path.suffix == ".pyc":
        return True
    if rel_path.name == META_FILENAME:
        return True
    return False


def collect_files(base_dir: Path) -> dict[str, Path]:
    files: dict[str, Path] = {}
    if not base_dir.exists():
        return files
    for p in base_dir.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(base_dir)
        if should_ignore(rel):
            continue
        files[rel.as_posix()] = p
    return files


# ==============================================================================
# MUAT TURUN & BANDINGAN
# ==============================================================================
def load_hf_token(env_path: Path) -> str:
    if not env_path.exists():
        raise FileNotFoundError(f"Fail env tidak ditemui: {env_path}")
    token = (dotenv_values(env_path).get("HF_TOKEN") or "").strip()
    if not token:
        raise ValueError(f"HF_TOKEN kosong atau tiada dalam {env_path}")
    return token


def sync_space(repo_id: str, target_dir: Path, revision: str, dry_run: bool) -> None:
    token = load_hf_token(ENV_FILE)
    api = HfApi(token=token)
    info = api.space_info(repo_id=repo_id, revision=revision)

    commit_sha = info.sha
    if not commit_sha:
        raise RuntimeError(f"commit_sha tidak ditemui untuk {repo_id} (branch: {revision})")
    short_sha = commit_sha[:7]
    last_mod = getattr(info, "last_modified", None)
    last_mod_str = last_mod.isoformat() if last_mod else "tidak diketahui"

    print(f"Space         : {repo_id} (branch: {revision})")
    print(f"Commit terkini: {short_sha} ({commit_sha})")
    print(f"Last modified : {last_mod_str}")

    meta_path = target_dir / META_FILENAME
    if meta_path.exists():
        try:
            old_meta = json.loads(meta_path.read_text(encoding="utf-8"))
            print(f"Sync sebelum  : {old_meta.get('short_sha', '-')} ({old_meta.get('synced_at', '-')})")
        except json.JSONDecodeError:
            print("Sync sebelum  : (metadata tidak sah)")
    else:
        print("Sync sebelum  : (belum pernah direkodkan)")

    with tempfile.TemporaryDirectory(prefix="hf_sync_") as tmp:
        tmp_path = Path(tmp)
        snapshot_download(
            repo_id=repo_id,
            repo_type="space",
            revision=commit_sha,
            local_dir=str(tmp_path),
            token=token,
        )

        remote_files = collect_files(tmp_path)
        local_files = collect_files(target_dir)

        to_add = sorted(k for k in remote_files if k not in local_files)
        to_delete = sorted(k for k in local_files if k not in remote_files)
        to_update = sorted(
            k for k in remote_files
            if k in local_files and sha256_file(remote_files[k]) != sha256_file(local_files[k])
        )
        unchanged = len(remote_files) - len(to_add) - len(to_update)

        print(f"\nRingkasan ({'DRY-RUN' if dry_run else 'SYNC'}):")
        print(f"  + Tambah    : {len(to_add)}")
        print(f"  ~ Kemas kini: {len(to_update)}")
        print(f"  - Padam     : {len(to_delete)}")
        print(f"  = Sama      : {unchanged}")

        for rel in to_add:
            print(f"  [+] {rel}")
        for rel in to_update:
            print(f"  [~] {rel}")
        for rel in to_delete:
            print(f"  [-] {rel}")

        if dry_run:
            print("\nMod --dry-run aktif: tiada fail diubah.")
            return

        target_dir.mkdir(parents=True, exist_ok=True)
        for rel in to_add + to_update:
            dest = target_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(remote_files[rel], dest)

        for rel in to_delete:
            (target_dir / rel).unlink()

        for d in sorted(target_dir.rglob("*"), reverse=True):
            if d.is_dir() and d.name != "__pycache__" and not any(d.iterdir()):
                d.rmdir()

        meta = {
            "repo_id": repo_id,
            "revision": revision,
            "commit_sha": commit_sha,
            "short_sha": short_sha,
            "last_modified": last_mod_str,
            "synced_at": datetime.now(timezone.utc).isoformat(),
            "file_count": len(remote_files),
        }
        meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        print(f"\nSelesai sync ke {target_dir} (commit {short_sha}).")


# ==============================================================================
# ENTRY POINT
# ==============================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="Sync Hugging Face Space ke folder tempatan.")
    parser.add_argument("--repo-id", default=DEFAULT_REPO_ID)
    parser.add_argument("--target", default=str(DEFAULT_TARGET))
    parser.add_argument("--revision", default="main")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    sync_space(
        repo_id=args.repo_id,
        target_dir=Path(args.target),
        revision=args.revision,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
