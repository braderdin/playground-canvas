#!/usr/bin/env python3
# info: Sinkronisasi model gemma-4-E2B-it-GGUF (UD-Q4_K_XL + mmproj-F16 + MTP) dari HF ke InstaBox ibx-gemma4-e2b-gguf
# env : GEMMA4_E2B_IBX_API_KEY (dari environment / GitHub Secret atau .env.local)
# args: --dry-run | --verify-only | --machine ibx-gemma4-e2b-gguf | --models-root /data/home/models
# func:
#   - load_api_key()       : Muat kunci GEMMA4_E2B_IBX_API_KEY tanpa dedah nilai penuh
#   - ibx_request()        : Panggil REST API InstaBox (https://api.instabox.sh)
#   - find_machine_id()    : Cari ID mesin mengikut nama
#   - exec_cmd()           : Jalankan arahan shell di mesin InstaBox melalui /v1/machines/{id}/exec
#   - sync_manifest()      : Cipta folder gemma-4-E2B-it-GGUF & muat turun fail menggunakan curl -C -
#   - main()               : Titik masuk CLI

from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

# ── Tetapan Asas ────────────────────────────────────────────────────────────
API_BASE = "https://api.instabox.sh"
DEFAULT_MACHINE_NAME = "ibx-gemma4-e2b-gguf"
DEFAULT_MODELS_ROOT = "/data/home/models"
API_KEY_ENV = "GEMMA4_E2B_IBX_API_KEY"
REPO_ROOT = Path(__file__).resolve().parents[1]
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"

MODEL_MANIFEST: List[Dict[str, Any]] = [
    {
        "repo": "unsloth/gemma-4-E2B-it-GGUF",
        "folder": "gemma-4-E2B-it-GGUF",
        "files": [
            {"remote_path": "gemma-4-E2B-it-UD-Q4_K_XL.gguf", "filename": "gemma-4-E2B-it-UD-Q4_K_XL.gguf", "min_bytes": 3_100_000_000},
            {"remote_path": "mmproj-F16.gguf", "filename": "mmproj-F16.gguf", "min_bytes": 950_000_000},
            {"remote_path": "mtp-gemma-4-E2B-it.gguf", "filename": "mtp-gemma-4-E2B-it.gguf", "min_bytes": 90_000_000},
            {"remote_path": "README.md", "filename": "README.md", "min_bytes": 1_000},
            {"remote_path": "MTP/README.md", "filename": "README-MTP.md", "min_bytes": 500},
        ],
    }
]


# ── Utiliti Env & API ───────────────────────────────────────────────────────
def load_api_key(env_name: str = API_KEY_ENV) -> str:
    val = os.environ.get(env_name, "").strip()
    if val:
        return val
    if ENV_LOCAL_PATH.exists():
        for raw_line in ENV_LOCAL_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == env_name:
                return v.strip().strip('"').strip("'")
    return ""


def mask_key(key: str) -> str:
    if not key:
        return ""
    if len(key) <= 6:
        return "***"
    return f"{key[:6]}..."


def ibx_request(
    method: str,
    path: str,
    api_key: str,
    payload: Optional[Dict[str, Any]] = None,
    timeout: int = 60,
) -> Any:
    url = f"{API_BASE}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "X-API-Key": api_key,
        "Accept": "application/json",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"InstaBox HTTP {e.code} {path}: {body[:500]}") from e


def find_machine_id(api_key: str, machine_name: str) -> Dict[str, Any]:
    res = ibx_request("GET", "/v1/machines", api_key, timeout=30)
    items = res if isinstance(res, list) else (res.get("machines") or res.get("items") or res.get("data") or [])
    for m in items:
        if m.get("name") == machine_name or m.get("id") == machine_name:
            return m
    names = [str(m.get("name")) for m in items]
    raise RuntimeError(f"Mesin '{machine_name}' tidak ditemui. Mesin sedia ada: {names}")


def exec_cmd(api_key: str, machine_id: str, cmd: str, timeout_seconds: int = 600) -> Dict[str, Any]:
    payload = {"cmd": cmd, "timeoutSeconds": min(int(timeout_seconds), 600)}
    return ibx_request("POST", f"/v1/machines/{machine_id}/exec", api_key, payload=payload, timeout=timeout_seconds + 30)


# ── Logik Sinkronisasi ──────────────────────────────────────────────────────
def build_download_cmd(models_root: str, folder: str, repo: str, remote_path: str, filename: str, min_bytes: int) -> str:
    dest_dir = f"{models_root.rstrip('/')}/{folder}"
    dest_file = f"{dest_dir}/{filename}"
    hf_url = f"https://huggingface.co/{repo}/resolve/main/{remote_path}"
    q_dir = shlex.quote(dest_dir)
    q_file = shlex.quote(dest_file)
    q_url = shlex.quote(hf_url)
    return (
        f"set -e; "
        f"mkdir -p {q_dir}; "
        f"if [ -f {q_file} ] && [ $(wc -c < {q_file}) -ge {int(min_bytes)} ]; then "
        f"echo '[SKIP] Sudah lengkap: {filename} ('$(du -h {q_file} | cut -f1)')'; "
        f"else "
        f"echo '[DOWN] Muat turun {remote_path} -> {filename} ...'; "
        f"curl -L --fail --retry 5 --retry-delay 5 --connect-timeout 30 -C - -sS -o {q_file} {q_url}; "
        f"SIZE=$(wc -c < {q_file}); "
        f"if [ \"$SIZE\" -lt {int(min_bytes)} ]; then echo '[FAIL] Saiz terlalu kecil:' $SIZE >&2; exit 1; fi; "
        f"echo '[OK] Siap: {filename} ('$(du -h {q_file} | cut -f1)', bytes='$SIZE')'; "
        f"fi"
    )


def sync_manifest(api_key: str, machine_id: str, models_root: str, verify_only: bool = False) -> None:
    print("=== [1/3] SEMAK RUANG /data ===")
    res_df = exec_cmd(api_key, machine_id, f"mkdir -p {shlex.quote(models_root)} && df -h /data", timeout_seconds=60)
    print((res_df.get("stdout") or "").strip())
    if res_df.get("exitCode", 1) != 0:
        raise RuntimeError(res_df.get("stderr") or "Gagal semak /data")

    if not verify_only:
        print("\n=== [2/3] MUAT TURUN MODEL GEMMA 4 E2B DARI HUGGING FACE ===")
        for item in MODEL_MANIFEST:
            repo = str(item["repo"])
            folder = str(item["folder"])
            for f in item["files"]:
                remote_path = str(f.get("remote_path") or f["filename"])
                filename = str(f["filename"])
                cmd = build_download_cmd(
                    models_root=models_root,
                    folder=folder,
                    repo=repo,
                    remote_path=remote_path,
                    filename=filename,
                    min_bytes=int(f["min_bytes"]),
                )
                r = exec_cmd(api_key, machine_id, cmd, timeout_seconds=600)
                out = (r.get("stdout") or "").strip()
                err = (r.get("stderr") or "").strip()
                if out:
                    print(out)
                if r.get("exitCode", 1) != 0:
                    if err:
                        print(err, file=sys.stderr)
                    raise RuntimeError(f"Gagal muat turun {remote_path} (exitCode={r.get('exitCode')})")

    print("\n=== [3/3] SEMAK FAIL & BAKI RUANG ===")
    target_dir = f"{models_root.rstrip('/')}/gemma-4-E2B-it-GGUF"
    res_ls = exec_cmd(
        api_key,
        machine_id,
        f"ls -lh {shlex.quote(target_dir)} 2>/dev/null || echo '(Folder belum wujud)'; echo '---'; df -h /data",
        timeout_seconds=60,
    )
    print((res_ls.get("stdout") or "").strip())


# ── Titik Masuk CLI ─────────────────────────────────────────────────────────
def main() -> int:
    parser = argparse.ArgumentParser(description="Sync unsloth/gemma-4-E2B-it-GGUF ke InstaBox")
    parser.add_argument("--machine", default=DEFAULT_MACHINE_NAME, help="Nama atau ID mesin InstaBox")
    parser.add_argument("--models-root", default=DEFAULT_MODELS_ROOT, help="Folder asas model di InstaBox")
    parser.add_argument("--dry-run", action="store_true", help="Papar pelan sahaja tanpa panggil API")
    parser.add_argument("--verify-only", action="store_true", help="Semak fail sedia ada sahaja")
    args = parser.parse_args()

    api_key = load_api_key()
    if args.dry_run:
        info = {
            "ok": True,
            "script": "Z87_gemma4e2b_sync_hf_models",
            "api_key_env": API_KEY_ENV,
            "api_key_loaded": bool(api_key),
            "api_key_prefix": mask_key(api_key),
            "machine": args.machine,
            "target_dir": f"{args.models_root.rstrip('/')}/gemma-4-E2B-it-GGUF",
            "manifest": MODEL_MANIFEST,
        }
        print(json.dumps(info, indent=2))
        return 0

    if not api_key:
        print(f"[ERROR] {API_KEY_ENV} tidak ditemui dalam env atau {ENV_LOCAL_PATH}", file=sys.stderr)
        return 1

    m = find_machine_id(api_key, args.machine)
    mid = str(m["id"])
    print(f"[IBX] Mesin: {m.get('name')} ({mid}) | state={m.get('state')}")
    sync_manifest(api_key, mid, args.models_root, verify_only=args.verify_only)
    print("\n[SELESAI] Sinkronisasi gemma-4-E2B-it-GGUF tamat.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
