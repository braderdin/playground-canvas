#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - PENYELARAS MODEL HF KE INSTABOX (Z99)
# LOKASI: /home/braderdin/playground-canvas/x_tools/Z99_ibx_sync_hf_models.py
# FUNGSI: Bangunkan mesin InstaBox (IBX) dan muat turun 3 repo GGUF terus dari
#         Hugging Face ke cakera kekal /data/home/models/<folder>/ melalui API
#         rasmi POST /v1/machines/{id}/exec (tiada pustaka tambahan diperlukan).
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

# [PENANDA FUNGSI: Z99_01_KONFIGURASI_DAN_SENARAI_MODEL]
INSTABOX_API_BASE = os.getenv("INSTABOX_API_URL", "https://api.instabox.sh").rstrip("/")
API_KEY_ENV = "QWEN_2B_IBX_API_KEY"
REMOTE_MODELS_ROOT = "/data/home/models"
EXEC_TIMEOUT_SEC = 580

MODEL_MANIFEST: List[Dict[str, Any]] = [
    {
        "folder": "Qwen3.5-2B-GGUF",
        "repo": "unsloth/Qwen3.5-2B-GGUF",
        "files": [
            {"name": "Qwen3.5-2B-Q4_K_M.gguf", "min_bytes": 1_000_000_000},
            {"name": "mmproj-F16.gguf", "min_bytes": 500_000_000},
            {"name": "README.md", "min_bytes": 100},
        ],
    },
    {
        "folder": "Qwen3-Embedding-0.6B-GGUF",
        "repo": "Qwen/Qwen3-Embedding-0.6B-GGUF",
        "files": [
            {"name": "Qwen3-Embedding-0.6B-Q8_0.gguf", "min_bytes": 500_000_000},
            {"name": "README.md", "min_bytes": 100},
        ],
    },
    {
        "folder": "Qwen3-Reranker-0.6B-Q8_0-GGUF",
        "repo": "ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF",
        "files": [
            {"name": "qwen3-reranker-0.6b-q8_0.gguf", "min_bytes": 500_000_000},
            {"name": "README.md", "min_bytes": 100},
        ],
    },
    {
        "folder": "Qwen3-TTS-GGUF",
        "repo": "Serveurperso/Qwen3-TTS-GGUF",
        "files": [
            {"name": "qwen-talker-0.6b-customvoice-Q4_K_M.gguf", "min_bytes": 550_000_000},
            {"name": "qwen-tokenizer-12hz-Q8_0.gguf", "min_bytes": 250_000_000},
            {"name": "README.md", "min_bytes": 100},
        ],
    },
    {
        "folder": "Qwen3Guard-Gen-0.6B-GGUF",
        "repo": "mradermacher/Qwen3Guard-Gen-0.6B-GGUF",
        "files": [
            {"name": "Qwen3Guard-Gen-0.6B.Q4_K_M.gguf", "min_bytes": 400_000_000},
            {"name": "README.md", "min_bytes": 100},
        ],
    },
]


# [PENANDA FUNGSI: Z99_02_KREDENSIAL_DAN_KLIEN_HTTP]
def _resolve_api_key() -> str:
    env_val = os.getenv(API_KEY_ENV, "").strip()
    if env_val:
        return env_val

    env_file = Path(__file__).resolve().parents[1] / ".env.local"
    if env_file.is_file():
        for raw_line in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == API_KEY_ENV:
                return v.strip().strip('"').strip("'")
    return ""


def _http_json(
    method: str,
    path: str,
    api_key: str,
    payload: Dict[str, Any] | None = None,
    timeout_sec: int = 60,
) -> Any:
    url = f"{INSTABOX_API_BASE}{path}"
    headers = {
        "X-API-Key": api_key,
        "Accept": "application/json",
        "User-Agent": "PlaygroundCanvas-Z99-IBX-Sync/1.0",
    }
    data_bytes = None
    if payload is not None:
        data_bytes = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")[:800]
        raise RuntimeError(f"InstaBox HTTP {exc.code} ({method} {path}): {err_body}") from exc


# [PENANDA FUNGSI: Z99_03_URUS_MESIN_DAN_MUAT_TURUN]
def _pick_machine(machines: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not machines:
        raise RuntimeError("Tiada mesin InstaBox ditemui untuk kunci API ini.")
    target_id = os.getenv("INSTABOX_MACHINE_ID", "").strip()
    target_name = os.getenv("INSTABOX_MACHINE_NAME", "").strip()
    if target_id:
        for m in machines:
            if m.get("id") == target_id:
                return m
        raise RuntimeError(f"Mesin INSTABOX_MACHINE_ID={target_id} tidak ditemui.")
    if target_name:
        for m in machines:
            if m.get("name") == target_name:
                return m
        raise RuntimeError(f"Mesin INSTABOX_MACHINE_NAME={target_name} tidak ditemui.")
    return machines[0]


def _exec_remote(api_key: str, machine_id: str, cmd: str, timeout_sec: int = EXEC_TIMEOUT_SEC) -> Dict[str, Any]:
    return _http_json(
        "POST",
        f"/v1/machines/{machine_id}/exec",
        api_key=api_key,
        payload={"cmd": cmd, "cwd": "/data/home", "timeoutSeconds": timeout_sec},
        timeout_sec=timeout_sec + 30,
    )


def _hf_resolve_url(repo: str, filename: str) -> str:
    return f"https://huggingface.co/{repo}/resolve/main/{filename}"


def _build_download_cmd(folder_path: str, file_url: str, filename: str, min_bytes: int) -> str:
    dest = f"{folder_path}/{filename}"
    q_dir = shlex.quote(folder_path)
    q_dest = shlex.quote(dest)
    q_url = shlex.quote(file_url)
    return (
        f"set -euo pipefail; mkdir -p {q_dir}; "
        f"if [ -f {q_dest} ] && [ $(stat -c%s {q_dest}) -ge {int(min_bytes)} ]; then "
        f"echo '[SKIP] Sudah lengkap: {filename} ('$(stat -c%s {q_dest})' bytes)'; "
        f"else "
        f"echo '[DOWNLOAD] {filename}'; "
        f"curl -fL --retry 3 --retry-delay 3 --continue-at - -sS -o {q_dest} {q_url}; "
        f"SIZE=$(stat -c%s {q_dest}); "
        f"if [ \"$SIZE\" -lt {int(min_bytes)} ]; then "
        f"echo '[ERR] Saiz fail terlalu kecil: ' \"$SIZE\" 'bytes' >&2; exit 1; fi; "
        f"echo '[OK] {filename} ('\"$SIZE\"' bytes)'; "
        f"fi"
    )


# [PENANDA FUNGSI: Z99_04_PELAKSANAAN_UTAMA_CLI]
def run_sync(dry_run: bool = False) -> int:
    plan = []
    for entry in MODEL_MANIFEST:
        folder_path = f"{REMOTE_MODELS_ROOT}/{entry['folder']}"
        for fobj in entry["files"]:
            plan.append({
                "folder": entry["folder"],
                "remote_path": f"{folder_path}/{fobj['name']}",
                "url": _hf_resolve_url(entry["repo"], fobj["name"]),
                "min_bytes": fobj["min_bytes"],
            })

    if dry_run:
        print(json.dumps({
            "mode": "dry_run",
            "api_base": INSTABOX_API_BASE,
            "api_key_env": API_KEY_ENV,
            "api_key_present": bool(_resolve_api_key()),
            "remote_models_root": REMOTE_MODELS_ROOT,
            "total_files": len(plan),
            "files": plan,
        }, indent=2, ensure_ascii=False))
        return 0

    api_key = _resolve_api_key()
    if not api_key:
        print(f"[ERR] Kunci API {API_KEY_ENV} tidak ditemui.", file=sys.stderr)
        return 1

    raw_list = _http_json("GET", "/v1/machines", api_key=api_key)
    machines = raw_list.get("machines", raw_list) if isinstance(raw_list, dict) else raw_list
    machine = _pick_machine(machines)
    machine_id = str(machine["id"])
    state = str(machine.get("state") or "")
    print(f"[IBX] Mesin dipilih: {machine.get('name')} ({machine_id}) | state={state}", flush=True)

    if state != "running":
        print(f"[IBX] Membangunkan mesin {machine_id}...", flush=True)
        woke = _http_json("POST", f"/v1/machines/{machine_id}/wake", api_key=api_key, timeout_sec=120)
        print(f"[IBX] Wake selesai | state={woke.get('state')}", flush=True)

    for entry in MODEL_MANIFEST:
        folder_path = f"{REMOTE_MODELS_ROOT}/{entry['folder']}"
        print(f"\n=== FOLDER: {folder_path} ===", flush=True)
        for fobj in entry["files"]:
            url = _hf_resolve_url(entry["repo"], fobj["name"])
            cmd = _build_download_cmd(folder_path, url, fobj["name"], fobj["min_bytes"])
            res = _exec_remote(api_key, machine_id, cmd, timeout_sec=EXEC_TIMEOUT_SEC)
            out = (res.get("stdout") or "").strip()
            err = (res.get("stderr") or "").strip()
            if out:
                print(out, flush=True)
            if err:
                print(err, file=sys.stderr, flush=True)
            if res.get("diskWarning"):
                print(f"[DISK WARNING] {res['diskWarning']}", file=sys.stderr, flush=True)
            if int(res.get("exitCode") or 0) != 0:
                print(f"[ERR] Gagal muat turun {fobj['name']} (exitCode={res.get('exitCode')})", file=sys.stderr)
                return int(res.get("exitCode") or 1)

    print("\n=== SEMAKAN AKHIR STORAN INSTABOX ===", flush=True)
    verify_cmd = f"ls -lh {shlex.quote(REMOTE_MODELS_ROOT)}/* && echo '---' && df -h /data"
    verify = _exec_remote(api_key, machine_id, verify_cmd, timeout_sec=60)
    print((verify.get("stdout") or "").strip(), flush=True)
    return 0 if int(verify.get("exitCode") or 0) == 0 else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Z99: Muat turun model HF GGUF ke InstaBox")
    parser.add_argument("--dry-run", action="store_true", help="Papar pelan tanpa panggil API InstaBox.")
    args = parser.parse_args()
    raise SystemExit(run_sync(dry_run=args.dry_run))


if __name__ == "__main__":
    main()
