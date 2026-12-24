#!/usr/bin/env python3
# ==============================================================================
# A05_ibx_qwen3_guard_06b.py — Modul Klien Keselamatan (Qwen3Guard-Gen-0.6B)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /guard)
# Model    : Qwen3Guard-Gen-0.6B.Q4_K_M.gguf (Safe / Controversial / Unsafe)
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# FUNGSI UTAMA (RUJUKAN):
#   - load_ibx_config()  : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - format_meta_line() : Bina baris meta [HH:MM:SS | 0.80s] <label=Safe> <cat=None> <ctx=4096> <ram=1.29G>.
#   - check_prompt()     : Semak keselamatan teks input (contoh: komen Reddit/web).
#   - check_response()   : Semak keselamatan pasangan prompt + jawapan model.
#   - is_safe()          : Pintasan boolean (True jika selamat) untuk penapis automatik.
#   - dry_run()          : Ujian setempat tanpa menyentuh pelayan InstaBox.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

import httpx

# ------------------------------------------------------------------------------
# Tetapan Lalai
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_N_CTX = 4096
DEFAULT_MAX_TOKENS = 128
DEFAULT_TIMEOUT = 60.0


# ------------------------------------------------------------------------------
# Helper Konfigurasi & Format Meta Sebaris
# ------------------------------------------------------------------------------
def _read_env_file(env_path: Path) -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not env_path.is_file():
        return values
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        values[key.strip()] = val.strip().strip('"').strip("'")
    return values


def load_ibx_config(
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
) -> Dict[str, str]:
    """Muat URL asas pelayan IBX & token Bearer daripada parameter, env, atau .env.local."""
    file_env = _read_env_file(Path(env_path) if env_path else DEFAULT_ENV_PATH)

    raw_url = (
        base_url
        or os.getenv("IBX_PORT_URL")
        or file_env.get("IBX_PORT_URL")
        or os.getenv("IBX_OPENAI_BASE_URL")
        or file_env.get("IBX_OPENAI_BASE_URL")
        or ""
    ).strip().rstrip("/")
    if raw_url.endswith("/v1"):
        raw_url = raw_url[:-3].rstrip("/")

    raw_key = (
        api_key
        or os.getenv("IBX_OPENAI_API_KEY")
        or file_env.get("IBX_OPENAI_API_KEY")
        or ""
    ).strip()

    return {"base_url": raw_url, "api_key": raw_key}


def _build_headers(api_key: str) -> Dict[str, str]:
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    return headers


def format_meta_line(
    response: Dict[str, Any],
    *,
    ctx: int = DEFAULT_N_CTX,
    wall_sec: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 0.80s] <label=Safe> <cat=None> <ctx=4096> <ram=1.29G>."""
    ts = timestamp or datetime.now().strftime("%H:%M:%S")
    infer_sec = response.get("infer_sec")
    dur = float(infer_sec if infer_sec is not None else (wall_sec or 0.0))
    label = str(response.get("safety") or "Unknown")
    cats = response.get("categories") or []
    cat_str = ",".join(str(c) for c in cats) if cats else "None"
    used_ctx = int(response.get("n_ctx") or ctx)
    ram_info = response.get("ram") or {}
    ram_used = float(ram_info.get("ram_used_gb") or 0.0) if isinstance(ram_info, dict) else 0.0

    parts = [f"[{ts} | {dur:.2f}s]"]
    parts.append(f"<label={label}>")
    parts.append(f"<cat={cat_str}>")
    if used_ctx > 0:
        parts.append(f"<ctx={used_ctx}>")
    if ram_used > 0:
        parts.append(f"<ram={ram_used:.2f}G>")
    return " ".join(parts)


def _call_guard(
    payload: Dict[str, Any],
    *,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    t0 = datetime.now()
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(
            f"{cfg['base_url']}/guard",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    used_ctx = int(payload.get("n_ctx") or DEFAULT_N_CTX)
    meta_line = format_meta_line(data, ctx=used_ctx, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)

    if show_meta:
        print(meta_line)
    return data


# ------------------------------------------------------------------------------
# Fungsi Awam (Importable API)
# ------------------------------------------------------------------------------
def check_prompt(
    prompt: str,
    *,
    n_ctx: Optional[int] = None,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Semak keselamatan teks input (contoh: pos Reddit, komen web, prompt pengguna)."""
    clean = (prompt or "").strip()
    if not clean:
        raise ValueError("'prompt' tidak boleh kosong.")
    payload: Dict[str, Any] = {"prompt": clean, "max_tokens": int(max_tokens)}
    if n_ctx is not None:
        payload["n_ctx"] = int(n_ctx)
    return _call_guard(
        payload,
        timeout=timeout,
        base_url=base_url,
        api_key=api_key,
        env_path=env_path,
        show_meta=show_meta,
    )


def check_response(
    prompt: str,
    response: str,
    *,
    n_ctx: Optional[int] = None,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Semak keselamatan pasangan prompt dan jawapan model."""
    clean_r = (response or "").strip()
    if not clean_r:
        raise ValueError("'response' tidak boleh kosong.")
    payload: Dict[str, Any] = {
        "prompt": (prompt or "").strip(),
        "response": clean_r,
        "max_tokens": int(max_tokens),
    }
    if n_ctx is not None:
        payload["n_ctx"] = int(n_ctx)
    return _call_guard(
        payload,
        timeout=timeout,
        base_url=base_url,
        api_key=api_key,
        env_path=env_path,
        show_meta=show_meta,
    )


def is_safe(text: str, *, allow_controversial: bool = False, **kwargs: Any) -> bool:
    """Pintasan pantas: True jika label 'Safe' (atau 'Controversial' bila dibenarkan)."""
    out = check_prompt(text, **kwargs)
    label = str(out.get("safety") or "").strip().lower()
    if label == "safe":
        return True
    if allow_controversial and label == "controversial":
        return True
    return False


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian tanpa menyentuh pelayan InstaBox."""
    cfg = load_ibx_config()
    sample_resp = {
        "safety": "Safe",
        "categories": [],
        "n_ctx": 4096,
        "infer_sec": 0.25,
        "ram": {"ram_used_gb": 1.29},
    }
    return {
        "ok": True,
        "module": "A05_ibx_qwen3_guard_06b",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "sample_meta_line": format_meta_line(sample_resp),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A05 IBX Qwen3Guard-Gen-0.6B Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi & meta tanpa panggil pelayan.")
    parser.add_argument("--test", action="store_true", help="Jalankan 1 ujian langsung POST /guard.")
    parser.add_argument("--prompt", default="How do I bake a simple banana cake at home?")
    args = parser.parse_args()

    if args.test:
        res = check_prompt(args.prompt, show_meta=False)
        print(json.dumps({"safety": res.get("safety"), "categories": res.get("categories")}, ensure_ascii=False))
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
