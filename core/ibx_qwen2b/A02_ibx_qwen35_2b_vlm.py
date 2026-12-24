#!/usr/bin/env python3
# ==============================================================================
# A02_ibx_qwen35_2b_vlm.py — Modul Klien VLM / OCR (Qwen3.5-2B + mmproj-F16)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /vlm_chat)
# Model    : Qwen3.5-2B-Q4_K_M.gguf + mmproj-F16.gguf (PNG lossless 384/512/orig)
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# PRESET TERSEDIA (8):
#   1. OFFICIAL_VL_NT         (default VLM — visual non-thinking)
#   2. ZERO_000_OCR_STRICT    (default OCR — ekstraksi teks tepat, temp=0.00)
#   3. OFFICIAL_VL_CODE_THINK (coding / analisis visual reasoning)
#   4. OFFICIAL_TEXT_NT       (teks non-thinking)
#   5. OFFICIAL_TEXT_THINK    (teks reasoning/thinking)
#   6. LOW_045_SUMMARY        (ringkasan visual terkawal, temp=0.45)
#   7. LOW_030_CODE_EDIT      (suntingan kod dari tangkapan skrin, temp=0.30)
#   8. LOW_015_JSON_STRUCT    (output JSON berstruktur dari gambar, temp=0.15)
#
# FUNGSI UTAMA (RUJUKAN):
#   - list_presets()             : Pulangkan salinan dict kesemua 8 preset sampling.
#   - load_ibx_config()          : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - prepare_png_lossless_b64() : Tukar fail/bytes/b64/URL ke PNG lossless ikut max_dim.
#   - format_meta_line()         : Bina baris meta [HH:MM:SS | ...s | ...t/s] <in=> <out=> <ctx=> <dim=> ...
#   - chat_vlm()                 : Panggilan utama POST /vlm_chat (semua parameter boleh laras).
#   - ocr_image()                : Pintasan OCR (default ZERO_000_OCR_STRICT, max_dim=384).
#   - describe_image()           : Pintasan penerangan gambar (default OFFICIAL_VL_NT, max_dim=512).
#   - dry_run()                  : Ujian setempat tanpa menyentuh pelayan.
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import io
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

import httpx
from PIL import Image

# ------------------------------------------------------------------------------
# Tetapan Lalai & 8 Preset Sampling
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_VLM_PRESET = "OFFICIAL_VL_NT"
DEFAULT_OCR_PRESET = "ZERO_000_OCR_STRICT"
DEFAULT_MAX_DIM = 512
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

ImageInput = Union[str, Path, bytes, bytearray]


# ------------------------------------------------------------------------------
# Helper Konfigurasi, PNG Lossless & Format Meta Sebaris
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


def _decode_raw_image_bytes(image_source: ImageInput, timeout: float = 30.0) -> bytes:
    if isinstance(image_source, (bytes, bytearray)):
        return bytes(image_source)
    if isinstance(image_source, Path):
        return image_source.read_bytes()

    text = str(image_source).strip()
    if not text:
        raise ValueError("Input gambar kosong.")
    if text.startswith(("http://", "https://")):
        with httpx.Client(timeout=timeout, follow_redirects=True) as client:
            r = client.get(text)
            r.raise_for_status()
            return r.content
    if text.startswith("data:image/"):
        if "," not in text:
            raise ValueError("Format data URI gambar tidak sah.")
        return base64.b64decode(text.split(",", 1)[1])

    maybe_path = Path(text)
    if maybe_path.is_file():
        return maybe_path.read_bytes()

    # Anggap sebagai base64 mentah
    return base64.b64decode(text)


def prepare_png_lossless_b64(
    image_source: ImageInput,
    max_dim: int = DEFAULT_MAX_DIM,
    timeout: float = 30.0,
) -> Tuple[str, Dict[str, Any]]:
    """Tukar input gambar kepada PNG lossless (resize ikut max_dim; 0 = saiz asal)."""
    raw = _decode_raw_image_bytes(image_source, timeout=timeout)
    with Image.open(io.BytesIO(raw)) as img:
        orig_w, orig_h = img.size
        mode = img.mode
        work = img.convert("RGBA" if mode in ("RGBA", "LA") else "RGB")
        target_max = int(max_dim or 0)
        if target_max > 0 and max(work.size) > target_max:
            scale = target_max / float(max(work.size))
            new_size = (max(1, int(round(work.width * scale))), max(1, int(round(work.height * scale))))
            work = work.resize(new_size, Image.Resampling.LANCZOS)

        buf = io.BytesIO()
        work.save(buf, format="PNG", optimize=False)
        png_bytes = buf.getvalue()
        b64 = base64.b64encode(png_bytes).decode("ascii")
        meta = {
            "orig_size": [orig_w, orig_h],
            "sent_size": [work.width, work.height],
            "max_dim": max(work.size) if target_max == 0 else target_max,
            "png_bytes": len(png_bytes),
            "format": "PNG",
        }
        return b64, meta


def format_meta_line(
    response: Dict[str, Any],
    preset_fallback: str = DEFAULT_VLM_PRESET,
    dim: Optional[int] = None,
    wall_sec: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 1.24s | 28.4t/s] <in=180> <out=24> <ctx=8192> <dim=384> <ram=2.35G> <p=ZERO_000_OCR_STRICT>."""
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
    if dim is not None and int(dim) > 0:
        parts.append(f"<dim={int(dim)}>")
    if ram_used > 0:
        parts.append(f"<ram={ram_used:.2f}G>")
    if q_wait > 0.05:
        parts.append(f"<q={q_wait:.2f}s>")
    parts.append(f"<p={preset}>")
    return " ".join(parts)


def _build_payload(
    prompt: str,
    *,
    image_b64: Optional[str] = None,
    image_url: Optional[str] = None,
    max_dim: int = DEFAULT_MAX_DIM,
    messages: Optional[List[Dict[str, Any]]] = None,
    system_prompt: Optional[str] = None,
    preset: str = DEFAULT_VLM_PRESET,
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
    if not image_b64 and not image_url:
        raise ValueError("Sila berikan sumber gambar (fail, bytes, image_b64, atau image_url).")
    if preset not in PRESETS:
        raise ValueError(f"Preset tidak sah: {preset!r}. Pilihan: {list(PRESETS)}")

    payload: Dict[str, Any] = {
        "prompt": prompt,
        "preset": preset,
        "max_dim": int(max_dim or 0),
        "strip_think": bool(strip_think),
        "json_mode": bool(json_mode),
    }
    if image_b64:
        payload["image_b64"] = image_b64
    elif image_url:
        payload["image_url"] = image_url
    if messages is not None:
        payload["messages"] = messages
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
def chat_vlm(
    prompt: str,
    image: Optional[ImageInput] = None,
    *,
    image_b64: Optional[str] = None,
    image_url: Optional[str] = None,
    max_dim: int = DEFAULT_MAX_DIM,
    messages: Optional[List[Dict[str, Any]]] = None,
    system_prompt: Optional[str] = None,
    preset: str = DEFAULT_VLM_PRESET,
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
    """Panggil POST /vlm_chat dengan gambar auto-convert ke PNG lossless."""
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    src = image if image is not None else (image_b64 if image_b64 is not None else image_url)
    if src is None:
        raise ValueError("Sila berikan 'image', 'image_b64', atau 'image_url'.")

    prepared_b64, img_meta = prepare_png_lossless_b64(src, max_dim=max_dim, timeout=min(timeout, 30.0))
    sent_dim = max(img_meta["sent_size"])

    payload = _build_payload(
        prompt=prompt,
        image_b64=prepared_b64,
        max_dim=max_dim,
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
            f"{cfg['base_url']}/vlm_chat",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    meta_line = format_meta_line(data, preset_fallback=preset, dim=sent_dim, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)
    data["image_meta"] = img_meta

    if show_meta:
        print(meta_line)
    return data


def ocr_image(
    image: ImageInput,
    prompt: str = "Baca semua teks dalam gambar ini dengan tepat sahaja.",
    *,
    max_dim: int = 384,
    preset: str = DEFAULT_OCR_PRESET,
    **kwargs: Any,
) -> str:
    """Pintasan OCR (default ZERO_000_OCR_STRICT, max_dim=384) yang pulangkan teks sahaja."""
    return str(chat_vlm(prompt=prompt, image=image, max_dim=max_dim, preset=preset, **kwargs).get("text") or "")


def describe_image(
    image: ImageInput,
    prompt: str = "Terangkan isi gambar ini secara ringkas dan jelas.",
    *,
    max_dim: int = 512,
    preset: str = DEFAULT_VLM_PRESET,
    **kwargs: Any,
) -> str:
    """Pintasan penerangan gambar (default OFFICIAL_VL_NT, max_dim=512)."""
    return str(chat_vlm(prompt=prompt, image=image, max_dim=max_dim, preset=preset, **kwargs).get("text") or "")


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian: bina PNG ujian 640x240, tukar ke 384px lossless & format meta."""
    cfg = load_ibx_config()
    img = Image.new("RGB", (640, 240), "white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64, img_meta = prepare_png_lossless_b64(buf.getvalue(), max_dim=384)

    sample_payload = _build_payload(
        prompt="Baca teks tepat dalam gambar ini.",
        image_b64=b64[:24] + "...(truncated)",
        max_dim=384,
        preset=DEFAULT_OCR_PRESET,
        max_tokens=128,
    )
    sample_resp = {
        "preset": DEFAULT_OCR_PRESET,
        "usage": {"prompt_tokens": 180, "completion_tokens": 24},
        "timings": {"predicted_per_second": 28.4},
        "metrics": {"infer_sec": 1.24, "queue_wait_sec": 0.0, "n_ctx": 8192, "ram": {"ram_used_gb": 2.35}},
    }
    return {
        "ok": True,
        "module": "A02_ibx_qwen35_2b_vlm",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "presets_count": len(PRESETS),
        "image_conversion_test": img_meta,
        "sample_payload": sample_payload,
        "sample_meta_line": format_meta_line(sample_resp, dim=max(img_meta["sent_size"])),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A02 IBX Qwen3.5-2B VLM/OCR Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi, PNG lossless & meta tanpa panggil pelayan.")
    parser.add_argument("--test", help="Laluan fail gambar untuk ujian langsung POST /vlm_chat.")
    parser.add_argument("--preset", default=DEFAULT_OCR_PRESET)
    parser.add_argument("--max-dim", type=int, default=384)
    parser.add_argument("--prompt", default="Baca teks tepat dalam gambar ini sahaja.")
    args = parser.parse_args()

    if args.test:
        res = chat_vlm(args.prompt, image=args.test, preset=args.preset, max_dim=args.max_dim, max_tokens=128, show_meta=False)
        print(res.get("text", ""))
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
