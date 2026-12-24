#!/usr/bin/env python3
# ==============================================================================
# A01_ibx_qwen35_2b_llm.py — Modul Klien LLM (Qwen3.5-2B-Q4_K_M @ InstaBox)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /llm_chat & GET /health)
# Model    : Qwen3.5-2B-Q4_K_M.gguf (hybrid DeltaNet + Attention, 8K ctx default)
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# PRESET TERSEDIA (8):
#   1. OFFICIAL_TEXT_NT       (default — teks non-thinking)
#   2. OFFICIAL_VL_NT         (visual non-thinking)
#   3. OFFICIAL_TEXT_THINK    (teks reasoning/thinking)
#   4. OFFICIAL_VL_CODE_THINK (coding / visual thinking)
#   5. LOW_045_SUMMARY        (ringkasan terkawal, temp=0.45)
#   6. LOW_030_CODE_EDIT      (suntingan kod, temp=0.30)
#   7. LOW_015_JSON_STRUCT    (output JSON berstruktur, temp=0.15)
#   8. ZERO_000_OCR_STRICT    (ekstraksi tepat/deterministik, temp=0.00)
#
# FUNGSI UTAMA (RUJUKAN):
#   - list_presets()         : Pulangkan salinan dict kesemua 8 preset sampling.
#   - load_ibx_config()      : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - format_meta_line()     : Bina baris meta sebaris [HH:MM:SS | ...s | ...t/s] <in=> ...
#   - check_health()         : Semak GET /health pelayan InstaBox.
#   - chat_llm()             : Panggilan utama POST /llm_chat (semua parameter boleh laras).
#   - generate_text()        : Pintasan ringkas yang memulangkan teks jawapan sahaja (str).
#   - dry_run()              : Ujian setempat tanpa menyentuh pelayan.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import httpx

# ------------------------------------------------------------------------------
# Tetapan Lalai & 8 Preset Sampling
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_PRESET = "OFFICIAL_TEXT_NT"
DEFAULT_TIMEOUT = 180.0

PRESETS: Dict[str, Dict[str, Any]] = {
    "OFFICIAL_TEXT_NT": {
        "temperature": 1.0,
        "top_p": 1.0,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 2.0,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
    "OFFICIAL_VL_NT": {
        "temperature": 0.7,
        "top_p": 0.80,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 1.5,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
    "OFFICIAL_TEXT_THINK": {
        "temperature": 1.0,
        "top_p": 0.95,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 1.5,
        "repeat_penalty": 1.0,
        "enable_thinking": True,
    },
    "OFFICIAL_VL_CODE_THINK": {
        "temperature": 0.6,
        "top_p": 0.95,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
        "enable_thinking": True,
    },
    "LOW_045_SUMMARY": {
        "temperature": 0.45,
        "top_p": 0.85,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.5,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
    "LOW_030_CODE_EDIT": {
        "temperature": 0.30,
        "top_p": 0.80,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
    "LOW_015_JSON_STRUCT": {
        "temperature": 0.15,
        "top_p": 0.80,
        "top_k": 10,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
    "ZERO_000_OCR_STRICT": {
        "temperature": 0.00,
        "top_p": 1.00,
        "top_k": 1,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
        "enable_thinking": False,
    },
}


# ------------------------------------------------------------------------------
# Helper Konfigurasi & Format Meta Sebaris
# ------------------------------------------------------------------------------
def list_presets() -> Dict[str, Dict[str, Any]]:
    """Pulangkan salinan semua preset sampling yang disokong."""
    return {k: dict(v) for k, v in PRESETS.items()}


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
    preset_fallback: str = DEFAULT_PRESET,
    wall_sec: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 0.56s | 37.6t/s] <in=33> <out=10> <ctx=8192> <ram=2.21G> <p=OFFICIAL_TEXT_NT>."""
    ts = timestamp or datetime.now().strftime("%H:%M:%S")
    usage = response.get("usage") or {}
    timings = response.get("timings") or {}
    metrics = response.get("metrics") or {}
    ram = metrics.get("ram") or {}

    infer_sec = metrics.get("infer_sec")
    dur = float(infer_sec if infer_sec is not None else (wall_sec or 0.0))
    tps = float(timings.get("predicted_per_second") or 0.0)
    in_tok = int(usage.get("prompt_tokens") or 0)
    out_tok = int(usage.get("completion_tokens") or 0)
    ctx = int(metrics.get("n_ctx") or 0)
    ram_used = float(ram.get("ram_used_gb") or 0.0)
    q_wait = float(metrics.get("queue_wait_sec") or 0.0)
    preset = str(response.get("preset") or preset_fallback)

    parts = [f"[{ts} | {dur:.2f}s | {tps:.1f}t/s]"]
    parts.append(f"<in={in_tok}>")
    parts.append(f"<out={out_tok}>")
    if ctx > 0:
        parts.append(f"<ctx={ctx}>")
    if ram_used > 0:
        parts.append(f"<ram={ram_used:.2f}G>")
    if q_wait > 0.05:
        parts.append(f"<q={q_wait:.2f}s>")
    parts.append(f"<p={preset}>")
    return " ".join(parts)


def _build_payload(
    prompt: str = "",
    messages: Optional[List[Dict[str, Any]]] = None,
    system_prompt: Optional[str] = None,
    preset: str = DEFAULT_PRESET,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    min_p: Optional[float] = None,
    presence_penalty: Optional[float] = None,
    repeat_penalty: Optional[float] = None,
    n_ctx: Optional[int] = None,
    max_tokens: Optional[int] = None,
    enable_thinking: Optional[bool] = None,
    strip_think: bool = True,
    json_mode: bool = False,
) -> Dict[str, Any]:
    if not prompt and not messages:
        raise ValueError("Sila berikan 'prompt' atau 'messages'.")
    if preset not in PRESETS:
        raise ValueError(f"Preset tidak sah: {preset!r}. Pilihan: {list(PRESETS)}")

    payload: Dict[str, Any] = {
        "preset": preset,
        "strip_think": bool(strip_think),
        "json_mode": bool(json_mode),
    }
    if messages is not None:
        payload["messages"] = messages
    else:
        payload["prompt"] = prompt
    if system_prompt is not None:
        payload["system_prompt"] = system_prompt

    overrides: Dict[str, Any] = {
        "temperature": temperature,
        "top_p": top_p,
        "top_k": top_k,
        "min_p": min_p,
        "presence_penalty": presence_penalty,
        "repeat_penalty": repeat_penalty,
        "n_ctx": n_ctx,
        "max_tokens": max_tokens,
        "enable_thinking": enable_thinking,
    }
    for k, v in overrides.items():
        if v is not None:
            payload[k] = v
    return payload


# ------------------------------------------------------------------------------
# Fungsi Awam (Importable API)
# ------------------------------------------------------------------------------
def check_health(
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    timeout: float = 15.0,
    env_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """Semak status GET /health pada pelayan ibx-qwen2b-engine."""
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")
    with httpx.Client(timeout=timeout) as client:
        resp = client.get(f"{cfg['base_url']}/health", headers=_build_headers(cfg["api_key"]))
        resp.raise_for_status()
        return resp.json()


def chat_llm(
    prompt: str = "",
    *,
    messages: Optional[List[Dict[str, Any]]] = None,
    system_prompt: Optional[str] = None,
    preset: str = DEFAULT_PRESET,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    min_p: Optional[float] = None,
    presence_penalty: Optional[float] = None,
    repeat_penalty: Optional[float] = None,
    n_ctx: Optional[int] = None,
    max_tokens: Optional[int] = None,
    enable_thinking: Optional[bool] = None,
    strip_think: bool = True,
    json_mode: bool = False,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Panggil POST /llm_chat dengan tetapan boleh laras dan pulangkan dict + meta_line."""
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    payload = _build_payload(
        prompt=prompt,
        messages=messages,
        system_prompt=system_prompt,
        preset=preset,
        temperature=temperature,
        top_p=top_p,
        top_k=top_k,
        min_p=min_p,
        presence_penalty=presence_penalty,
        repeat_penalty=repeat_penalty,
        n_ctx=n_ctx,
        max_tokens=max_tokens,
        enable_thinking=enable_thinking,
        strip_think=strip_think,
        json_mode=json_mode,
    )

    t0 = datetime.now()
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(
            f"{cfg['base_url']}/llm_chat",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    meta_line = format_meta_line(data, preset_fallback=preset, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)

    if show_meta:
        print(meta_line)
    return data


def generate_text(prompt: str, **kwargs: Any) -> str:
    """Pintasan mudah untuk mendapatkan string jawapan sahaja (terus cetak meta jika show_meta=True)."""
    return str(chat_llm(prompt=prompt, **kwargs).get("text") or "")


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian tanpa menyentuh pelayan InstaBox."""
    cfg = load_ibx_config()
    sample_payload = _build_payload(
        prompt="Ujian dry-run LLM",
        preset="LOW_015_JSON_STRUCT",
        max_tokens=256,
        json_mode=True,
    )
    sample_resp = {
        "preset": "OFFICIAL_TEXT_NT",
        "usage": {"prompt_tokens": 33, "completion_tokens": 10},
        "timings": {"predicted_per_second": 37.6},
        "metrics": {"infer_sec": 0.56, "queue_wait_sec": 0.0, "n_ctx": 8192, "ram": {"ram_used_gb": 2.21}},
    }
    sample_meta = format_meta_line(sample_resp)
    return {
        "ok": True,
        "module": "A01_ibx_qwen35_2b_llm",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "presets_count": len(PRESETS),
        "presets": list(PRESETS.keys()),
        "sample_payload": sample_payload,
        "sample_meta_line": sample_meta,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A01 IBX Qwen3.5-2B LLM Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi & format meta tanpa panggil pelayan.")
    parser.add_argument("--health", action="store_true", help="Semak GET /health pelayan InstaBox.")
    parser.add_argument("--test", action="store_true", help="Jalankan 1 ujian langsung POST /llm_chat.")
    parser.add_argument("--preset", default=DEFAULT_PRESET, help="Preset sampling untuk mod --test.")
    parser.add_argument("--prompt", default="Jawab 1 ayat ringkas bahasa Melayu: apakah fungsi CPU?")
    args = parser.parse_args()

    if args.health:
        print(json.dumps(check_health(), indent=2, ensure_ascii=False))
    elif args.test:
        res = chat_llm(args.prompt, preset=args.preset, max_tokens=128, show_meta=False)
        print(res.get("text", ""))
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
