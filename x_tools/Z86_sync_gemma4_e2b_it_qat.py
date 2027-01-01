#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS
# MODUL : x_tools/Z86_sync_gemma4_e2b_it_qat.py
# FUNGSI:
#   Menyegerakkan 12 fail terpilih daripada:
#     1) `unsloth/gemma-4-E2B-it-qat-GGUF` (6 fail)
#     2) `unsloth/gemma-4-E2B-it-qat-mobile-GGUF` (6 fail)
#   ke folder berasingan dalam repositori sasaran
#   `braderdin007/gemma4-e2b-it-qat-gguf` menggunakan `HF_TOKEN`.
# ==============================================================================

from __future__ import annotations

import argparse
import os
import shutil
import tempfile
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List

from huggingface_hub import HfApi, hf_hub_download

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ENV_LOCAL = PROJECT_ROOT / ".env.local"

REPO_QAT = "unsloth/gemma-4-E2B-it-qat-GGUF"
FOLDER_QAT = "unsloth-gemma-4-E2B-it-qat-GGUF"

REPO_QAT_MOBILE = "unsloth/gemma-4-E2B-it-qat-mobile-GGUF"
FOLDER_QAT_MOBILE = "unsloth-gemma-4-E2B-it-qat-mobile-GGUF"

DEFAULT_TARGET_REPO = "braderdin007/gemma4-e2b-it-qat-gguf"

# [PENANDA FUNGSI: Z86_01_MANIFEST_12_FAIL_GEMMA4_E2B_QAT]
SYNC_MANIFEST: List[Dict[str, str]] = [
    # --- 1. unsloth/gemma-4-E2B-it-qat-GGUF (6 fail) ---
    {
        "source_repo": REPO_QAT,
        "source_file": "gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf",
        "target_file": f"{FOLDER_QAT}/gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf",
        "label": "Gemma 4 E2B QAT UD-Q4_K_XL (2.62 GB)",
    },
    {
        "source_repo": REPO_QAT,
        "source_file": "mmproj-F16.gguf",
        "target_file": f"{FOLDER_QAT}/mmproj-F16.gguf",
        "label": "Gemma 4 E2B QAT mmproj-F16 (986 MB)",
    },
    {
        "source_repo": REPO_QAT,
        "source_file": "README.md",
        "target_file": f"{FOLDER_QAT}/README.md",
        "label": "Gemma 4 E2B QAT README (30.9 kB)",
    },
    {
        "source_repo": REPO_QAT,
        "source_file": "config.json",
        "target_file": f"{FOLDER_QAT}/config.json",
        "label": "Gemma 4 E2B QAT config.json (5.04 kB)",
    },
    {
        "source_repo": REPO_QAT,
        "source_file": "MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "target_file": f"{FOLDER_QAT}/MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "label": "Gemma 4 E2B QAT MTP Q4_0 (59.2 MB)",
    },
    {
        "source_repo": REPO_QAT,
        "source_file": "MTP/README.md",
        "target_file": f"{FOLDER_QAT}/MTP/README.md",
        "label": "Gemma 4 E2B QAT MTP README (2.52 kB)",
    },
    # --- 2. unsloth/gemma-4-E2B-it-qat-mobile-GGUF (6 fail) ---
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "gemma-4-E2B-it-qat-UD-Q2_K_XL.gguf",
        "target_file": f"{FOLDER_QAT_MOBILE}/gemma-4-E2B-it-qat-UD-Q2_K_XL.gguf",
        "label": "Gemma 4 E2B QAT Mobile UD-Q2_K_XL (2.19 GB)",
    },
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "mmproj-F16.gguf",
        "target_file": f"{FOLDER_QAT_MOBILE}/mmproj-F16.gguf",
        "label": "Gemma 4 E2B QAT Mobile mmproj-F16 (986 MB)",
    },
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "README.md",
        "target_file": f"{FOLDER_QAT_MOBILE}/README.md",
        "label": "Gemma 4 E2B QAT Mobile README (30.9 kB)",
    },
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "config.json",
        "target_file": f"{FOLDER_QAT_MOBILE}/config.json",
        "label": "Gemma 4 E2B QAT Mobile config.json (5.04 kB)",
    },
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "target_file": f"{FOLDER_QAT_MOBILE}/MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "label": "Gemma 4 E2B QAT Mobile MTP Q4_0 (59.2 MB)",
    },
    {
        "source_repo": REPO_QAT_MOBILE,
        "source_file": "MTP/README.md",
        "target_file": f"{FOLDER_QAT_MOBILE}/MTP/README.md",
        "label": "Gemma 4 E2B QAT Mobile MTP README (2.56 kB)",
    },
]


def _ts() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _log(msg: str) -> None:
    print(f"[{_ts()}] [Z86-SYNC] {msg}", flush=True)


def _fmt_size(num_bytes: int) -> str:
    if num_bytes >= 1024 ** 3:
        return f"{num_bytes / (1024 ** 3):.2f} GiB"
    if num_bytes >= 1024 ** 2:
        return f"{num_bytes / (1024 ** 2):.2f} MiB"
    return f"{num_bytes / 1024:.2f} KiB"


# [PENANDA FUNGSI: Z86_02_PENGESANAN_TOKEN_DAN_SEMAKAN_REPO]
def resolve_hf_token(env_local: Path = DEFAULT_ENV_LOCAL) -> str:
    for key in ("HF_TOKEN", "HUGGINGFACE_HUB_TOKEN", "SSE_HF_TOKEN"):
        val = os.getenv(key, "").strip()
        if val:
            return val

    if env_local.exists():
        for raw_line in env_local.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() in ("HF_TOKEN", "HUGGINGFACE_HUB_TOKEN", "SSE_HF_TOKEN"):
                cleaned = v.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return ""


def get_remote_file_sizes(api: HfApi, repo_id: str, token: str) -> Dict[str, int]:
    """Memulangkan peta `{nama_fail: saiz_bait}` bagi fail yang sudah wujud dalam repo."""
    sizes: Dict[str, int] = {}
    try:
        info = api.repo_info(repo_id=repo_id, repo_type="model", files_metadata=True, token=token)
        siblings = getattr(info, "siblings", None) or []
        for sib in siblings:
            rfilename = getattr(sib, "rfilename", "")
            size = getattr(sib, "size", None)
            if rfilename and isinstance(size, int):
                sizes[rfilename] = size
    except Exception:
        pass
    return sizes


# [PENANDA FUNGSI: Z86_03_ALIRAN_SEGERAK_GEMMA4_E2B_QAT]
def run_sync(
    target_repo: str = DEFAULT_TARGET_REPO,
    dry_run: bool = False,
    force: bool = False,
    work_dir: str = "",
) -> None:
    t0 = time.perf_counter()
    token = resolve_hf_token()
    if not token:
        raise RuntimeError(
            "HF_TOKEN tidak ditemui dalam environment / GitHub Secrets atau .env.local."
        )

    api = HfApi(token=token)
    _log(
        f"Mula penyegerakan {len(SYNC_MANIFEST)} fail ke '{target_repo}' "
        f"(dry_run={dry_run}, force={force})"
    )

    total_bytes = 0
    resolved_items: List[Dict[str, object]] = []
    for idx, item in enumerate(SYNC_MANIFEST, start=1):
        src_info = api.get_paths_info(
            repo_id=item["source_repo"],
            paths=[item["source_file"]],
            repo_type="model",
            token=token,
        )
        if not src_info:
            raise FileNotFoundError(
                f"Fail sumber tidak ditemui: {item['source_repo']}/{item['source_file']}"
            )
        expected_size = int(getattr(src_info[0], "size", 0) or 0)
        total_bytes += expected_size
        resolved_items.append({**item, "expected_size": expected_size})

        if dry_run:
            _log(
                f"[DRY-RUN {idx:02d}/{len(SYNC_MANIFEST)}] OK ({_fmt_size(expected_size)}) | "
                f"{item['source_repo']}/{item['source_file']} -> {target_repo}/{item['target_file']}"
            )

    if dry_run:
        _log(
            f"Semakan dry-run selesai dalam {time.perf_counter() - t0:.2f}s | "
            f"Jumlah saiz: {_fmt_size(total_bytes)}"
        )
        return

    api.create_repo(repo_id=target_repo, repo_type="model", private=False, exist_ok=True)
    existing_target_sizes = get_remote_file_sizes(api, target_repo, token)

    base_tmp = Path(work_dir).resolve() if work_dir else None
    if base_tmp:
        base_tmp.mkdir(parents=True, exist_ok=True)
    work_root = Path(tempfile.mkdtemp(prefix="z86_gemma4_sync_", dir=str(base_tmp) if base_tmp else None))

    uploaded_count = 0
    skipped_count = 0

    try:
        for idx, item in enumerate(resolved_items, start=1):
            step_t0 = time.perf_counter()
            src_repo = str(item["source_repo"])
            src_file = str(item["source_file"])
            dst_file = str(item["target_file"])
            raw_size = item["expected_size"]
            expected_size = raw_size if isinstance(raw_size, int) else 0

            if (
                not force
                and dst_file in existing_target_sizes
                and existing_target_sizes[dst_file] == expected_size
            ):
                skipped_count += 1
                _log(
                    f"[{idx:02d}/{len(resolved_items)}] LANGKAU (sudah wujud & saiz sepadan: "
                    f"{_fmt_size(expected_size)}) -> {dst_file}"
                )
                continue

            item_dir = work_root / f"item_{idx:02d}"
            item_dir.mkdir(parents=True, exist_ok=True)

            _log(
                f"[{idx:02d}/{len(resolved_items)}] Muat turun {src_repo}/{src_file} "
                f"({_fmt_size(expected_size)})..."
            )
            local_downloaded = Path(
                hf_hub_download(
                    repo_id=src_repo,
                    filename=src_file,
                    repo_type="model",
                    token=token,
                    local_dir=str(item_dir),
                )
            )

            dl_sec = time.perf_counter() - step_t0
            _log(
                f"[{idx:02d}/{len(resolved_items)}] Muat naik sebagai {target_repo}/{dst_file} "
                f"(muat turun siap {dl_sec:.1f}s)..."
            )
            up_t0 = time.perf_counter()
            api.upload_file(
                path_or_fileobj=str(local_downloaded),
                path_in_repo=dst_file,
                repo_id=target_repo,
                repo_type="model",
                commit_message=f"Sync {dst_file} from {src_repo}/{src_file}",
            )
            up_sec = time.perf_counter() - up_t0

            # Padam fail sementara serta-merta untuk menjimatkan ruang disk runner
            shutil.rmtree(item_dir, ignore_errors=True)
            uploaded_count += 1
            _log(
                f"[{idx:02d}/{len(resolved_items)}] Selesai "
                f"(dl={dl_sec:.1f}s | up={up_sec:.1f}s | total={time.perf_counter() - step_t0:.1f}s) "
                f"-> {dst_file}"
            )
    finally:
        shutil.rmtree(work_root, ignore_errors=True)

    _log(
        f"Penyegerakan tamat dalam {time.perf_counter() - t0:.2f}s | "
        f"Dimuat naik={uploaded_count} | Dilangkau={skipped_count} | Jumlah={len(resolved_items)}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Z86: Sync Gemma 4 E2B IT QAT & QAT Mobile (GGUF + mmproj-F16 + MTP Q4_0) to HF Repo"
    )
    parser.add_argument(
        "--target-repo",
        type=str,
        default=DEFAULT_TARGET_REPO,
        help="Repositori model HF sasaran.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Sahkan kewujudan & saiz semua fail sumber tanpa memuat naik.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Muat naik semula walaupun fail sasaran sudah wujud.",
    )
    parser.add_argument(
        "--work-dir",
        type=str,
        default="",
        help="Folder sementara pilihan untuk muat turun (contoh: /tmp).",
    )
    args = parser.parse_args()

    run_sync(
        target_repo=args.target_repo,
        dry_run=args.dry_run,
        force=args.force,
        work_dir=args.work_dir,
    )
