#!/usr/bin/env python3
# ==============================================================================
# A06_ibx_qwen3_tts_06b.py — Modul Klien TTS (Qwen3-TTS-0.6B CustomVoice)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /tts @ qwentts.cpp 24 kHz mono)
# Model    : qwen-talker-0.6b-customvoice-Q4_K_M.gguf + qwen-tokenizer-12hz-Q8_0.gguf
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# FUNGSI UTAMA (RUJUKAN):
#   - load_ibx_config()  : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - format_meta_line() : Bina baris meta [HH:MM:SS | 2.40s | rtf=0.80] <dur=3.0s> <sr=24k> <voice=vivian> <ram=0.84G>.
#   - synthesize_wav()   : Panggilan utama POST /tts (pulangkan dict + wav_bytes + meta_line).
#   - save_wav()         : Pintasan ringkas untuk jana & terus simpan fail .wav (pulangkan Path).
#   - dry_run()          : Ujian setempat tanpa menyentuh pelayan InstaBox.
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Union

import httpx

# ------------------------------------------------------------------------------
# Tetapan Lalai
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_VOICE = "vivian"
DEFAULT_LANGUAGE = "English"
DEFAULT_FORMAT = "wav16"
DEFAULT_TIMEOUT = 240.0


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
    voice_fallback: str = DEFAULT_VOICE,
    wall_sec: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 2.40s | rtf=0.80] <dur=3.0s> <sr=24k> <voice=vivian> <ram=0.84G>."""
    ts = timestamp or datetime.now().strftime("%H:%M:%S")
    infer_sec = response.get("infer_sec")
    dur_infer = float(infer_sec if infer_sec is not None else (wall_sec or 0.0))
    audio_sec = float(response.get("audio_sec") or 0.0)
    raw_rtf = response.get("rtf")
    rtf = float(raw_rtf) if raw_rtf is not None else ((dur_infer / audio_sec) if audio_sec > 0 else 0.0)
    sr = int(response.get("sample_rate") or 24000)
    sr_label = f"{sr // 1000}k" if sr % 1000 == 0 else str(sr)
    voice = str(response.get("speaker") or voice_fallback)
    ram_info = response.get("ram") or {}
    ram_used = float(ram_info.get("ram_used_gb") or 0.0) if isinstance(ram_info, dict) else 0.0

    parts = [f"[{ts} | {dur_infer:.2f}s | rtf={rtf:.2f}]"]
    parts.append(f"<dur={audio_sec:.1f}s>")
    parts.append(f"<sr={sr_label}>")
    parts.append(f"<voice={voice}>")
    if ram_used > 0:
        parts.append(f"<ram={ram_used:.2f}G>")
    return " ".join(parts)


# ------------------------------------------------------------------------------
# Fungsi Awam (Importable API)
# ------------------------------------------------------------------------------
def synthesize_wav(
    text: str,
    *,
    voice: str = DEFAULT_VOICE,
    language: str = DEFAULT_LANGUAGE,
    instruct: Optional[str] = None,
    temperature: float = 0.9,
    top_p: float = 1.0,
    top_k: int = 50,
    rep_pen: float = 1.05,
    seed: int = -1,
    max_new: int = 2048,
    audio_format: str = DEFAULT_FORMAT,
    out_path: Optional[Union[str, Path]] = None,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Panggil POST /tts dan pulangkan dict (termasuk wav_bytes, saved_path & meta_line)."""
    clean_text = (text or "").strip()
    if not clean_text:
        raise ValueError("'text' tidak boleh kosong.")

    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    fmt = audio_format if audio_format in ("wav16", "wav24", "wav32") else DEFAULT_FORMAT
    payload: Dict[str, Any] = {
        "text": clean_text,
        "speaker": str(voice or DEFAULT_VOICE),
        "lang": str(language or DEFAULT_LANGUAGE),
        "format": fmt,
        "temp": float(temperature),
        "top_k": int(top_k),
        "top_p": float(top_p),
        "rep_pen": float(rep_pen),
        "seed": int(seed),
        "max_new": int(max_new),
        "return_base64": True,
    }
    if instruct:
        payload["instruct"] = str(instruct)

    t0 = datetime.now()
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(
            f"{cfg['base_url']}/tts",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    b64_audio = str(data.pop("audio_b64", "") or "")
    wav_bytes = base64.b64decode(b64_audio) if b64_audio else b""
    data["wav_bytes"] = wav_bytes

    saved_path: Optional[str] = None
    if out_path is not None and wav_bytes:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(wav_bytes)
        saved_path = str(dest)
    data["saved_path"] = saved_path

    meta_line = format_meta_line(data, voice_fallback=voice, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)

    if show_meta:
        print(meta_line)
    return data


def save_wav(text: str, out_path: Union[str, Path], **kwargs: Any) -> Path:
    """Pintasan ringkas untuk menjana audio & simpan terus sebagai fail .wav."""
    out = synthesize_wav(text=text, out_path=out_path, **kwargs)
    return Path(str(out.get("saved_path") or out_path))


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian tanpa menyentuh pelayan InstaBox."""
    cfg = load_ibx_config()
    sample_resp = {
        "speaker": "vivian",
        "sample_rate": 24000,
        "audio_sec": 3.0,
        "infer_sec": 2.40,
        "rtf": 0.80,
        "ram": {"ram_used_gb": 4.50},
    }
    return {
        "ok": True,
        "module": "A06_ibx_qwen3_tts_06b",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "default_voice": DEFAULT_VOICE,
        "default_language": DEFAULT_LANGUAGE,
        "sample_meta_line": format_meta_line(sample_resp),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A06 IBX Qwen3-TTS-0.6B CustomVoice Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi & meta tanpa panggil pelayan.")
    parser.add_argument("--test", action="store_true", help="Jalankan 1 ujian langsung POST /tts.")
    parser.add_argument("--text", default="Hello from InstaBox Qwen3 TTS module A06.")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--out", default="temp/instabox_exp/a06_test.wav")
    args = parser.parse_args()

    if args.test:
        res = synthesize_wav(args.text, voice=args.voice, out_path=args.out, show_meta=False)
        print(f"SAVED={res['saved_path']} bytes={res['bytes']} audio_sec={res['audio_sec']}")
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
