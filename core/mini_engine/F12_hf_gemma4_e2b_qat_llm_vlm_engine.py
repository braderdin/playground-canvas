#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - ENJIN LLM & VLM GEMMA 4 E2B QAT (F12)
# LOKASI: /home/braderdin/playground-canvas/core/mini_engine/F12_hf_gemma4_e2b_qat_llm_vlm_engine.py
# MODEL : unsloth-gemma-4-E2B-it-qat-GGUF/gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf
#         + mmproj-F16.gguf + MTP/mtp-gemma-4-E2B-it-Q4_0.gguf (braderdin007/mini-engine)
# API   : /gemma4_chat | /gemma4_health (3 slot CPU serentak, 40 queue, auto-unload 2 jam)
#
# NOTA RASMI GEMMA 4 E2B & MTP:
# [1] SAMPLING RASMI: temperature=1.0, top_p=0.95, top_k=64, rp=1.0, pp=0.0.
# [2] THINKING MODE : Boolean sahaja (`enable_thinking=True/False`, lalai False).
#     Blok fikiran (`<|channel>thought...<channel|>` & `<think>...</think>`)
#     diasingkan supaya bersih untuk sejarah multi-turn.
# [3] MTP DRAFT     : `--spec-type draft-mtp --spec-draft-n-max <1..6>`.
#     Kualiti kekal sama seperti model utama; pecutan terbaik pada koding & JSON.
# [4] 4 MOD BEBAS   : `model` | `mmproj` | `mtp` | `full` (semua boleh dilaras pemanggil).
# [5] VLM LOSSLESS  : 384px (lalai) / 512px (maks), PNG lossless quality=100.
#
# RUJUKAN SPESIFIKASI & LAPORAN UJIAN LIVE (gemma4_bench_20270101_190206.json, 100% PASS):
# [6] INFRA SPACE   : braderdin007/mini-engine | 16 vCPU | 96.86 GB RAM | llama-server b13880.
#     KV cache wajib q8_0 (`-ctk q8_0 -ctv q8_0 -fa on`), tanpa `--no-mmap`, aktif `--slots`.
# [7] SAIZ FAIL QAT : model UD-Q4_K_XL 2498.98 MB | mmproj-F16 939.99 MB | MTP Q4_0 56.49 MB.
# [8] 4 MOD (QAT)   : model 36.39 tok/s | mtp 45.13 tok/s (acc 31.6%) |
#     mmproj 38.83 tok/s (384px, OCR=PASS) | full 67.42 tok/s (512px, acc 84.8%, OCR=PASS).
# [9] BM PANJANG    : (temp=1.0, model vs mtp) 100: 38.39 vs 44.35 | 200: 38.54 vs 34.68 |
#     500: 39.85 vs 32.78 | 1000: 35.33 vs 30.16 -> `use_mtp=False` lebih laju utk BM bebas.
# [10] KUALITI      : G4_CHAT_CERIA 22.59 tok/s | G4_KODING_LAJU 61.25 tok/s (acc 54.9%) |
#      G4_KODING_KETAT 90.89 tok/s (acc 90.9%, JSON PASS) | G4_OFFICIAL_THINK 59.31 tok/s
#      (acc 63.0%, ans=27 OK, min max_tokens>=3072) | G4_SOAL_JAWAB 47.22 tok/s (BIRU-774 OK).
# [11] PARALLEL 1-5 : (mode=mtp, max=1024) p=1 avg 25.14/agg 23.93 | p=2 avg 22.80/agg 31.79 |
#      p=3 avg 24.35/agg 44.56 (q=6.17s) [TITIK SEIMBANG] | p=4 avg 17.58/agg 43.92 |
#      p=5 avg 15.66/agg 49.53 (q=11.96s). Tetapan produksi: MAX_GEMMA4_CONCURRENT=3, queue=40.
# [12] CADANGAN     : MODEL PRODUKSI UTAMA (BM bersih, 100% OCR PASS, tiada looping).
#      Had token disyorkan: no_thinking >= 1024 | thinking >= 2500-5000 (lalai ujian: 3072).
#
# UJIAN PENGESAHAN TUNING (gemma4_tuning_check_20270101_194237.json, max_concurrent=3):
# [13] TUNGGAL (QAT): chat_rasmi G4_OFFICIAL (mtp=off) 67.89 tok/s (out=123, 4.24s, 18.35 GB) |
#      koding_python G4_KODING_LAJU (mtp=on, acc 56.4%) 82.10 tok/s (out=909, 15.04s, 20.02 GB) |
#      koding_web G4_KODING_LAJU (mtp=on, acc 56.2%) 89.68 tok/s (out=1564, 18.35s, 20.04 GB).
# [14] PARALLEL 3/5 : (G4_SOAL_JAWAB, max=1024, RAM 23.42-23.44 GB, semua 8/8 OK)
#      p=3: wall 15.13s | out=787 | avg 31.31 tok/s | agg 52.02 tok/s |
#      p=5: wall 23.25s | out=1277 | avg 23.07 tok/s | agg 54.92 tok/s
#      (p5_#4 26.27 tok/s & p5_#5 28.76 tok/s masuk terus selepas slot #2 & #1 bebas).
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import io
import json
import re
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

from PIL import Image, ImageFilter, ImageOps

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.mini_engine.F01_hf_mini_space_guard import get_mini_space_guard

# [PENANDA FUNGSI: F12_01_TETAPAN_LALAI_DAN_7_PRESET_GEMMA4]
GEMMA4_API_ENDPOINT = "/gemma4_chat"
GEMMA4_HEALTH_ENDPOINT = "/gemma4_health"
GEMMA4_REPO_ID = "braderdin007/gemma4-e2b-it-qat-gguf"

GEMMA4_VARIANTS: Dict[str, Dict[str, str]] = {
    "qat": {
        "model": "unsloth-gemma-4-E2B-it-qat-GGUF/gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf",
        "mmproj": "unsloth-gemma-4-E2B-it-qat-GGUF/mmproj-F16.gguf",
        "mtp": "unsloth-gemma-4-E2B-it-qat-GGUF/MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "label": "Gemma 4 E2B QAT (UD-Q4_K_XL)",
    },
    "qat_mobile": {
        "model": "unsloth-gemma-4-E2B-it-qat-mobile-GGUF/gemma-4-E2B-it-qat-UD-Q2_K_XL.gguf",
        "mmproj": "unsloth-gemma-4-E2B-it-qat-mobile-GGUF/mmproj-F16.gguf",
        "mtp": "unsloth-gemma-4-E2B-it-qat-mobile-GGUF/MTP/mtp-gemma-4-E2B-it-Q4_0.gguf",
        "label": "Gemma 4 E2B QAT Mobile (UD-Q2_K_XL)",
    },
}

DEFAULT_N_CTX: int = 32768
MAX_N_CTX: int = 131072
DEFAULT_MAX_TOKENS: int = 16384
DEFAULT_KV_CACHE_TYPE: str = "q8_0"
DEFAULT_DRAFT_N_MAX: int = 4
DEFAULT_IMAGE_DIM_PX: int = 384
MAX_IMAGE_DIM_PX: int = 512
DEFAULT_IMAGE_QUALITY: int = 100

IMAGE_DIM_PRESETS: Dict[str, int] = {
    "FAST_384": 384,
    "BALANCED_512": 512,
}

GEMMA4_PRESETS: Dict[str, Dict[str, Any]] = {
    "G4_OFFICIAL": {
        "label": "Rasmi Google Gemma 4 :: Seimbang & Semula Jadi",
        "temperature": 1.00,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.00,
        "enable_thinking": False,
        "use_mtp": False,
        "draft_n_max": 4,
    },
    "G4_OFFICIAL_THINK": {
        "label": "Rasmi Google Gemma 4 :: Thinking Mode (Taakulan Dalam)",
        "temperature": 1.00,
        "top_p": 0.95,
        "top_k": 64,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.00,
        "enable_thinking": True,
        "use_mtp": True,
        "draft_n_max": 4,
    },
    "G4_CHAT_CERIA": {
        "label": "Chat Ceria :: Sembang Santai, Mesra & Kreatif",
        "temperature": 0.85,
        "top_p": 0.92,
        "top_k": 50,
        "repeat_penalty": 1.02,
        "presence_penalty": 0.15,
        "enable_thinking": False,
        "use_mtp": False,
        "draft_n_max": 4,
    },
    "G4_SOAL_JAWAB": {
        "label": "Soal Jawab :: Fakta & Ringkasan Tepat",
        "temperature": 0.35,
        "top_p": 0.85,
        "top_k": 32,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.05,
        "enable_thinking": False,
        "use_mtp": True,
        "draft_n_max": 4,
    },
    "G4_KODING_LAJU": {
        "label": "Koding Laju :: Skrip & Debug Harian Pantas",
        "temperature": 0.20,
        "top_p": 0.80,
        "top_k": 20,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.00,
        "enable_thinking": False,
        "use_mtp": True,
        "draft_n_max": 4,
    },
    "G4_KODING_KETAT": {
        "label": "Koding Ketat :: JSON, Metadata & Output Berstruktur",
        "temperature": 0.10,
        "top_p": 0.70,
        "top_k": 16,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.00,
        "enable_thinking": False,
        "use_mtp": True,
        "draft_n_max": 4,
    },
    "G4_VLM_OCR": {
        "label": "VLM & OCR :: Audit Imej, Teks & Penerangan Visual (384/512px)",
        "temperature": 0.20,
        "top_p": 0.80,
        "top_k": 20,
        "repeat_penalty": 1.00,
        "presence_penalty": 0.00,
        "enable_thinking": False,
        "use_mtp": True,
        "draft_n_max": 2,
    },
}

_THINK_TAG_RE = re.compile(r"<think>([\s\S]*?)(?:</think>|$)", flags=re.IGNORECASE)
_GEMMA_CHANNEL_RE = re.compile(
    r"<\|channel>\s*thought\s*([\s\S]*?)(?:<channel\|>|$)",
    flags=re.IGNORECASE,
)
_CODE_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", flags=re.IGNORECASE | re.MULTILINE)


# [PENANDA FUNGSI: F12_02_PEMBANTU_IMEJ_TEKS_JSON_DAN_TELEMETRI]
def prepare_gemma4_vlm_image_b64(
    image_source: Union[str, Path, bytes, Image.Image],
    *,
    max_dim_px: int = DEFAULT_IMAGE_DIM_PX,
    image_format: str = "PNG",
    image_quality: int = DEFAULT_IMAGE_QUALITY,
    enhance_ocr: bool = False,
) -> Dict[str, Any]:
    """Menyelaras imej 384px/512px dan menukar ke data URI PNG lossless (quality=100)."""
    cap_dim = max(128, min(MAX_IMAGE_DIM_PX, int(max_dim_px)))
    eff_quality = max(1, min(100, int(image_quality)))

    if isinstance(image_source, Image.Image):
        im_orig = image_source.copy()
    elif isinstance(image_source, bytes):
        im_orig = Image.open(io.BytesIO(image_source))
    else:
        src_str = str(image_source).strip()
        if src_str.startswith("data:image/") and "," in src_str[:80]:
            raw = base64.b64decode(src_str.split(",", 1)[1])
            im_orig = Image.open(io.BytesIO(raw))
        else:
            p = Path(src_str)
            if not p.exists() or not p.is_file():
                raise FileNotFoundError(f"Fail imej VLM tidak ditemui: {p}")
            im_orig = Image.open(p)

    with im_orig:
        rgb = im_orig.convert("RGB")
        orig_w, orig_h = rgb.size
        if max(orig_w, orig_h) > cap_dim:
            rgb.thumbnail((cap_dim, cap_dim), Image.Resampling.LANCZOS)
        if enhance_ocr:
            rgb = ImageOps.autocontrast(rgb, cutoff=1)
            rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.0, percent=115, threshold=2))
        new_w, new_h = rgb.size
        buf = io.BytesIO()
        fmt = "WEBP" if str(image_format).upper() == "WEBP" else "PNG"
        if fmt == "WEBP":
            rgb.save(buf, format="WEBP", quality=eff_quality, lossless=(eff_quality >= 100), method=4)
            mime = "image/webp"
        else:
            # PNG sentiasa lossless; compress_level=0 jika quality=100 untuk kepantasan tanpa mampatan agresif
            c_level = 0 if eff_quality >= 100 else 6
            rgb.save(buf, format="PNG", compress_level=c_level, optimize=(eff_quality < 100))
            mime = "image/png"
        raw_bytes_out = buf.getvalue()

    b64_str = base64.b64encode(raw_bytes_out).decode("ascii")
    return {
        "image_b64": f"data:{mime};base64,{b64_str}",
        "image_format": fmt,
        "image_quality": eff_quality,
        "orig_dimensions": f"{orig_w}x{orig_h}",
        "dimensions": f"{new_w}x{new_h}",
        "dim_cap_px": cap_dim,
        "compressed_kb": round(len(raw_bytes_out) / 1024.0, 2),
        "enhance_ocr": bool(enhance_ocr),
    }


def extract_thinking_and_clean_text(raw_text: str, server_reasoning: str = "") -> Dict[str, str]:
    """Memisahkan blok `<|channel>thought...<channel|>` dan `<think>...</think>`."""
    txt = str(raw_text or "")
    thinks: List[str] = []
    if server_reasoning and str(server_reasoning).strip():
        thinks.append(str(server_reasoning).strip())
    for m in _GEMMA_CHANNEL_RE.finditer(txt):
        if m.group(1).strip():
            thinks.append(m.group(1).strip())
    for m in _THINK_TAG_RE.finditer(txt):
        if m.group(1).strip():
            thinks.append(m.group(1).strip())
    clean = _GEMMA_CHANNEL_RE.sub("", txt)
    clean = _THINK_TAG_RE.sub("", clean).strip()
    return {
        "thinking_text": "\n\n".join(thinks),
        "clean_text": clean,
    }


def parse_clean_json_payload(raw_text: str) -> Any:
    """Membersihkan pagar markdown dan mengekstrak objek/senarai JSON sah."""
    parts = extract_thinking_and_clean_text(raw_text)
    cleaned = _CODE_FENCE_RE.sub("", parts["clean_text"]).strip()
    try:
        return json.loads(cleaned)
    except Exception:
        pass

    first_obj, last_obj = cleaned.find("{"), cleaned.rfind("}")
    first_arr, last_arr = cleaned.find("["), cleaned.rfind("]")
    candidates: List[str] = []
    if first_obj != -1 and last_obj > first_obj:
        candidates.append(cleaned[first_obj : last_obj + 1])
    if first_arr != -1 and last_arr > first_arr:
        candidates.append(cleaned[first_arr : last_arr + 1])

    for cand in candidates:
        try:
            return json.loads(cand)
        except Exception:
            continue

    raise ValueError(f"Output Gemma 4 bukan JSON sah: {cleaned[:280]}")


def summarize_timings(timings: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    t: Dict[str, Any] = timings if isinstance(timings, dict) else {}
    draft_n = int(t.get("draft_n") or 0)
    draft_acc = int(t.get("draft_n_accepted") or 0)
    accept_pct = round((draft_acc / draft_n) * 100.0, 1) if draft_n > 0 else 0.0
    return {
        "cached_tokens": int(t.get("cache_n") or 0),
        "prompt_tokens_eval": int(t.get("prompt_n") or 0),
        "prompt_tok_per_sec": round(float(t.get("prompt_per_second") or 0.0), 2),
        "decode_tok_per_sec": round(float(t.get("predicted_per_second") or 0.0), 2),
        "predicted_tokens": int(t.get("predicted_n") or 0),
        "draft_n": draft_n,
        "draft_n_accepted": draft_acc,
        "mtp_accept_rate_pct": accept_pct,
    }


def resolve_mode_flags(
    *,
    mode: Optional[str] = None,
    use_mmproj: Optional[bool] = None,
    use_mtp: Optional[bool] = None,
    has_image: bool = False,
    preset_mtp_default: bool = True,
) -> Tuple[str, bool, bool]:
    """Menyelesaikan 4 mod bebas: model | mmproj | mtp | full."""
    if mode is not None and str(mode).strip():
        m_key = str(mode).strip().lower()
        if m_key in ("model", "llm", "text"):
            eff_mm, eff_mtp = False, False
        elif m_key in ("mmproj", "vlm", "model+mmproj"):
            eff_mm, eff_mtp = True, False
        elif m_key in ("mtp", "model+mtp", "fast"):
            eff_mm, eff_mtp = False, True
        elif m_key in ("full", "all", "model+mmproj+mtp", "vlm+mtp"):
            eff_mm, eff_mtp = True, True
        else:
            raise ValueError(f"Mod tidak sah: '{mode}'. Pilih: model | mmproj | mtp | full.")
    else:
        eff_mm = bool(use_mmproj) if use_mmproj is not None else bool(has_image)
        eff_mtp = bool(use_mtp) if use_mtp is not None else bool(preset_mtp_default)

    if has_image and not eff_mm:
        eff_mm = True

    if eff_mm and eff_mtp:
        norm_mode = "full"
    elif eff_mm:
        norm_mode = "mmproj"
    elif eff_mtp:
        norm_mode = "mtp"
    else:
        norm_mode = "model"
    return norm_mode, eff_mm, eff_mtp


def resolve_gemma4_sampling(
    *,
    preset_code: str = "G4_OFFICIAL",
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    repeat_penalty: Optional[float] = None,
    presence_penalty: Optional[float] = None,
    enable_thinking: Optional[bool] = None,
    no_thinking: Optional[bool] = None,
    draft_n_max: Optional[int] = None,
) -> Dict[str, Any]:
    key = (preset_code or "G4_OFFICIAL").strip().upper()
    preset = GEMMA4_PRESETS.get(key, GEMMA4_PRESETS["G4_OFFICIAL"])

    if no_thinking is not None:
        eff_think = not bool(no_thinking)
    elif enable_thinking is not None:
        eff_think = bool(enable_thinking)
    else:
        eff_think = bool(preset["enable_thinking"])

    raw_n_max = int(draft_n_max) if draft_n_max is not None else int(preset.get("draft_n_max", DEFAULT_DRAFT_N_MAX))
    return {
        "preset_code": key if key in GEMMA4_PRESETS else "G4_OFFICIAL",
        "temperature": float(temperature) if temperature is not None else float(preset["temperature"]),
        "top_p": float(top_p) if top_p is not None else float(preset["top_p"]),
        "top_k": int(top_k) if top_k is not None else int(preset["top_k"]),
        "repeat_penalty": float(repeat_penalty) if repeat_penalty is not None else float(preset["repeat_penalty"]),
        "presence_penalty": float(presence_penalty) if presence_penalty is not None else float(preset["presence_penalty"]),
        "enable_thinking": eff_think,
        "preset_mtp_default": bool(preset.get("use_mtp", True)),
        "draft_n_max": max(1, min(6, raw_n_max)),
    }


def format_telemetry_line(
    *,
    in_tok: int,
    out_tok: int,
    tok_s: float,
    prefill_tok_s: float,
    n_ctx: int,
    max_tokens: int,
    temperature: float,
    top_p: float,
    top_k: int,
    repeat_penalty: float,
    presence_penalty: float,
    use_mtp: bool,
    mtp_acc_pct: float,
    enable_thinking: bool,
    mode: str,
    vlm_dim_px: int,
    ram_gb: float,
    elapsed_s: float,
) -> str:
    """Membina satu baris tag telemetri ringkas & mudah dibaca di terminal/log."""
    mtp_str = "on" if use_mtp else "off"
    think_str = "on" if enable_thinking else "off"
    vlm_str = str(vlm_dim_px) if vlm_dim_px > 0 else "off"
    return (
        f"<in={in_tok}> <out={out_tok}> <tok/s={tok_s:.2f}> <prefill={prefill_tok_s:.2f}> "
        f"<ctx={n_ctx}> <max={max_tokens}> <temp={temperature:.2f}> <top_p={top_p:.2f}> "
        f"<top_k={top_k}> <rp={repeat_penalty:.2f}> <pp={presence_penalty:.2f}> "
        f"<mtp={mtp_str}> <mtp_acc={mtp_acc_pct:.1f}%> <think={think_str}> "
        f"<mode={mode}> <vlm={vlm_str}> <ram={ram_gb:.2f}GB> <t={elapsed_s:.2f}s>"
    )


def build_gemma4_usage_meta(
    *,
    usage: Optional[Dict[str, Any]],
    speed: Optional[Dict[str, Any]],
    metrics: Optional[Dict[str, Any]],
    elapsed_sec: float,
    variant: str,
    model_name: str,
    cfg: Dict[str, Any],
    mode: str,
    use_mmproj: bool,
    use_mtp: bool,
    n_ctx: int,
    max_tokens: int,
    vlm_dim_px: int = 0,
) -> Dict[str, Any]:
    u: Dict[str, Any] = usage if isinstance(usage, dict) else {}
    sp: Dict[str, Any] = speed if isinstance(speed, dict) else {}
    m: Dict[str, Any] = metrics if isinstance(metrics, dict) else {}
    raw_snap = m.get("pool_snapshot")
    snap: Dict[str, Any] = raw_snap if isinstance(raw_snap, dict) else {}
    raw_p_det = u.get("prompt_tokens_details")
    p_det: Dict[str, Any] = raw_p_det if isinstance(raw_p_det, dict) else {}

    in_tok = int(u.get("prompt_tokens") or u.get("input_tokens") or sp.get("prompt_tokens_eval") or 0)
    out_tok = int(u.get("completion_tokens") or u.get("output_tokens") or sp.get("predicted_tokens") or 0)
    cached_tok = int(p_det.get("cached_tokens") or u.get("cached_tokens") or sp.get("cached_tokens") or 0)
    total_tok = int(u.get("total_tokens") or (in_tok + out_tok))
    tok_s = float(sp.get("decode_tok_per_sec") or 0.0)
    if tok_s <= 0.0 and out_tok > 0 and elapsed_sec > 0.0:
        tok_s = round(out_tok / elapsed_sec, 2)
    prefill_tok_s = float(sp.get("prompt_tok_per_sec") or 0.0)
    mtp_acc_pct = float(sp.get("mtp_accept_rate_pct") or 0.0)
    ram_gb = float(snap.get("ram_used_gb") or snap.get("ram_used_gib") or m.get("ram_used_gb") or 0.0)
    ram_pct = float(snap.get("ram_percent") or snap.get("ram_used_pct") or 0.0)

    telemetry_line = format_telemetry_line(
        in_tok=in_tok,
        out_tok=out_tok,
        tok_s=tok_s,
        prefill_tok_s=prefill_tok_s,
        n_ctx=n_ctx,
        max_tokens=max_tokens,
        temperature=cfg["temperature"],
        top_p=cfg["top_p"],
        top_k=cfg["top_k"],
        repeat_penalty=cfg["repeat_penalty"],
        presence_penalty=cfg["presence_penalty"],
        use_mtp=use_mtp,
        mtp_acc_pct=mtp_acc_pct,
        enable_thinking=cfg["enable_thinking"],
        mode=mode,
        vlm_dim_px=vlm_dim_px,
        ram_gb=ram_gb,
        elapsed_s=elapsed_sec,
    )

    return {
        "usage": {
            "input_tokens": in_tok,
            "output_tokens": out_tok,
            "cached_tokens": cached_tok,
            "total_tokens": total_tok,
        },
        "meta": {
            "provider": "mini_engine_gemma4",
            "variant": variant,
            "model": model_name,
            "endpoint": GEMMA4_API_ENDPOINT,
            "preset_code": cfg["preset_code"],
            "mode": mode,
            "use_mmproj": use_mmproj,
            "use_mtp": use_mtp,
            "draft_n_max": cfg["draft_n_max"] if use_mtp else 0,
            "kv_cache_type": DEFAULT_KV_CACHE_TYPE,
            "n_ctx": n_ctx,
            "max_tokens": max_tokens,
            "temperature": cfg["temperature"],
            "top_p": cfg["top_p"],
            "top_k": cfg["top_k"],
            "repeat_penalty": cfg["repeat_penalty"],
            "presence_penalty": cfg["presence_penalty"],
            "enable_thinking": cfg["enable_thinking"],
            "vlm_dim_px": vlm_dim_px,
            "elapsed_s": round(float(elapsed_sec), 3),
            "queue_wait_s": round(float(m.get("queue_wait_sec") or 0.0), 3),
            "infer_s": round(float(m.get("infer_sec") or 0.0), 3),
            "prefill_tok_per_sec": prefill_tok_s,
            "decode_tok_per_sec": tok_s,
            "mtp_accept_rate_pct": mtp_acc_pct,
            "ram_used_gib": round(ram_gb, 2),
            "ram_percent": round(ram_pct, 1),
            "telemetry_line": telemetry_line,
        },
        "telemetry_line": telemetry_line,
        "elapsed_s": round(float(elapsed_sec), 3),
        "endpoint": GEMMA4_API_ENDPOINT,
    }


# [PENANDA FUNGSI: F12_03_KELAS_ENJIN_GEMMA4_LLM_VLM]
class MiniGemma4Engine:
    """Enjin LLM & VLM Gemma 4 E2B (qat / qat_mobile) melalui braderdin007/mini-engine."""

    def __init__(self, variant: str = "qat", module_name: str = "F12_hf_gemma4_e2b_qat_llm_vlm_engine") -> None:
        v_key = str(variant or "qat").strip().lower()
        if v_key not in GEMMA4_VARIANTS:
            raise ValueError(f"Variant Gemma 4 tidak sah: '{variant}'. Pilih: {list(GEMMA4_VARIANTS.keys())}")
        self.variant = v_key
        self.module_name = module_name
        self.files = GEMMA4_VARIANTS[v_key]
        self.guard = get_mini_space_guard()
        self.space_id = self.guard.space_id

    def _dispatch(
        self,
        *,
        user_prompt: str,
        system_prompt: str = "",
        image_source: Optional[Union[str, Path, bytes, Image.Image]] = None,
        image_max_dim: int = DEFAULT_IMAGE_DIM_PX,
        image_format: str = "PNG",
        image_quality: int = DEFAULT_IMAGE_QUALITY,
        enhance_ocr: bool = False,
        preset_code: str = "G4_OFFICIAL",
        mode: Optional[str] = None,
        use_mmproj: Optional[bool] = None,
        use_mtp: Optional[bool] = None,
        draft_n_max: Optional[int] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        top_k: Optional[int] = None,
        repeat_penalty: Optional[float] = None,
        presence_penalty: Optional[float] = None,
        n_ctx: int = DEFAULT_N_CTX,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        kv_cache_type: str = DEFAULT_KV_CACHE_TYPE,
        flash_attn: bool = True,
        enable_thinking: Optional[bool] = None,
        no_thinking: Optional[bool] = None,
        json_mode: bool = False,
        messages: Optional[List[Dict[str, Any]]] = None,
        task_tag: str = "GEMMA4_TASK",
        max_retries: int = 2,
    ) -> Dict[str, Any]:
        cfg = resolve_gemma4_sampling(
            preset_code=preset_code,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            repeat_penalty=repeat_penalty,
            presence_penalty=presence_penalty,
            enable_thinking=enable_thinking,
            no_thinking=no_thinking,
            draft_n_max=draft_n_max,
        )

        has_image = image_source is not None
        norm_mode, eff_mm, eff_mtp = resolve_mode_flags(
            mode=mode,
            use_mmproj=use_mmproj,
            use_mtp=use_mtp,
            has_image=has_image,
            preset_mtp_default=cfg["preset_mtp_default"],
        )

        eff_ctx = max(2048, min(MAX_N_CTX, int(n_ctx)))
        eff_max_tok = max(64, min(eff_ctx, int(max_tokens)))

        prep: Optional[Dict[str, Any]] = None
        if has_image and image_source is not None:
            prep = prepare_gemma4_vlm_image_b64(
                image_source,
                max_dim_px=image_max_dim,
                image_format=image_format,
                image_quality=image_quality,
                enhance_ocr=enhance_ocr,
            )

        payload: Dict[str, Any] = {
            "variant": self.variant,
            "mode": norm_mode,
            "use_mmproj": eff_mm,
            "use_mtp": eff_mtp,
            "draft_n_max": cfg["draft_n_max"] if eff_mtp else 0,
            "kv_cache_type": str(kv_cache_type or DEFAULT_KV_CACHE_TYPE),
            "flash_attn": bool(flash_attn),
            "n_ctx": eff_ctx,
            "max_tokens": eff_max_tok,
            "temperature": cfg["temperature"],
            "top_p": cfg["top_p"],
            "top_k": cfg["top_k"],
            "repeat_penalty": cfg["repeat_penalty"],
            "presence_penalty": cfg["presence_penalty"],
            "enable_thinking": cfg["enable_thinking"],
            "strip_think": False,
            "json_mode": bool(json_mode),
        }

        if messages:
            payload["messages"] = messages
        else:
            clean_user = str(user_prompt or "").strip()
            if not clean_user:
                raise ValueError("Parameter `user_prompt` tidak boleh kosong.")
            payload["prompt"] = clean_user
            payload["system_prompt"] = str(system_prompt or "").strip()

        if prep is not None:
            payload["image_b64"] = prep["image_b64"]

        t0 = time.perf_counter()
        raw_res = self.guard.predict_json_endpoint(
            api_name=GEMMA4_API_ENDPOINT,
            payload=payload,
            max_retries=max_retries,
        )
        elapsed_sec = round(time.perf_counter() - t0, 2)

        vlm_dim = int(prep["dim_cap_px"]) if prep is not None else 0
        if not raw_res.get("ok"):
            err_line = format_telemetry_line(
                in_tok=0,
                out_tok=0,
                tok_s=0.0,
                prefill_tok_s=0.0,
                n_ctx=eff_ctx,
                max_tokens=eff_max_tok,
                temperature=cfg["temperature"],
                top_p=cfg["top_p"],
                top_k=cfg["top_k"],
                repeat_penalty=cfg["repeat_penalty"],
                presence_penalty=cfg["presence_penalty"],
                use_mtp=eff_mtp,
                mtp_acc_pct=0.0,
                enable_thinking=cfg["enable_thinking"],
                mode=norm_mode,
                vlm_dim_px=vlm_dim,
                ram_gb=0.0,
                elapsed_s=elapsed_sec,
            )
            return {
                "ok": False,
                "task_tag": task_tag,
                "space_id": self.space_id,
                "variant": self.variant,
                "model": self.files["model"],
                "mode": norm_mode,
                "text": "",
                "thinking_text": "",
                "telemetry_line": err_line,
                "elapsed_sec": elapsed_sec,
                "error": raw_res.get("error") or "Ralat panggilan /gemma4_chat.",
            }

        split_out = extract_thinking_and_clean_text(
            str(raw_res.get("text") or ""),
            server_reasoning=str(raw_res.get("reasoning_content") or ""),
        )
        raw_usage = raw_res.get("usage")
        usage: Dict[str, Any] = raw_usage if isinstance(raw_usage, dict) else {}
        raw_timings = raw_res.get("timings")
        timings: Dict[str, Any] = raw_timings if isinstance(raw_timings, dict) else {}
        raw_metrics = raw_res.get("metrics")
        s_metrics: Dict[str, Any] = raw_metrics if isinstance(raw_metrics, dict) else {}

        speed = summarize_timings(timings)
        meta_block = build_gemma4_usage_meta(
            usage=usage,
            speed=speed,
            metrics=s_metrics,
            elapsed_sec=elapsed_sec,
            variant=self.variant,
            model_name=self.files["model"],
            cfg=cfg,
            mode=norm_mode,
            use_mmproj=eff_mm,
            use_mtp=eff_mtp,
            n_ctx=eff_ctx,
            max_tokens=eff_max_tok,
            vlm_dim_px=vlm_dim,
        )

        out: Dict[str, Any] = {
            "ok": True,
            "task_tag": task_tag,
            "space_id": self.space_id,
            "variant": self.variant,
            "model": self.files["model"],
            "preset_code": cfg["preset_code"],
            "mode": norm_mode,
            "use_mmproj": eff_mm,
            "use_mtp": eff_mtp,
            "enable_thinking": cfg["enable_thinking"],
            "text": split_out["clean_text"],
            "thinking_text": split_out["thinking_text"],
            "word_count": len(split_out["clean_text"].split()),
            "prompt_tokens": meta_block["usage"]["input_tokens"],
            "completion_tokens": meta_block["usage"]["output_tokens"],
            "speed_summary": speed,
            "space_metrics": s_metrics,
            **meta_block,
            "elapsed_sec": elapsed_sec,
            "error": None,
        }
        if prep is not None:
            out["image_info"] = {
                "orig_dimensions": prep["orig_dimensions"],
                "dimensions": prep["dimensions"],
                "image_format": prep["image_format"],
                "image_quality": prep["image_quality"],
                "compressed_kb": prep["compressed_kb"],
                "enhance_ocr": prep["enhance_ocr"],
            }
        return out

    def generate_stateless(
        self,
        *,
        user_prompt: str,
        system_prompt: str = "",
        preset_code: str = "G4_OFFICIAL",
        mode: Optional[str] = None,
        use_mmproj: Optional[bool] = None,
        use_mtp: Optional[bool] = None,
        draft_n_max: Optional[int] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        top_k: Optional[int] = None,
        repeat_penalty: Optional[float] = None,
        presence_penalty: Optional[float] = None,
        n_ctx: int = DEFAULT_N_CTX,
        max_tokens: int = DEFAULT_MAX_TOKENS,
        enable_thinking: Optional[bool] = None,
        no_thinking: Optional[bool] = None,
        json_mode: bool = False,
        task_tag: str = "GEMMA4_LLM_TASK",
    ) -> Dict[str, Any]:
        """Panggilan teks LLM single-turn (bebas pilih mode model/mtp/mmproj/full)."""
        return self._dispatch(
            user_prompt=user_prompt,
            system_prompt=system_prompt,
            preset_code=preset_code,
            mode=mode,
            use_mmproj=use_mmproj,
            use_mtp=use_mtp,
            draft_n_max=draft_n_max,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            repeat_penalty=repeat_penalty,
            presence_penalty=presence_penalty,
            n_ctx=n_ctx,
            max_tokens=max_tokens,
            enable_thinking=enable_thinking,
            no_thinking=no_thinking,
            json_mode=json_mode,
            task_tag=task_tag,
        )

    def generate_json_strict(
        self,
        *,
        user_prompt: str,
        system_prompt: str = "",
        preset_code: str = "G4_KODING_KETAT",
        use_mtp: Optional[bool] = True,
        n_ctx: int = DEFAULT_N_CTX,
        max_tokens: int = 4096,
        enable_thinking: bool = False,
        max_json_retries: int = 2,
        task_tag: str = "GEMMA4_JSON_TASK",
    ) -> Dict[str, Any]:
        """Menjana & mengesahkan output JSON sah dengan cubaan semula automatik."""
        last_err = ""
        last_raw = ""
        last_line = ""
        for attempt in range(1, max(1, max_json_retries) + 1):
            p_try = user_prompt if attempt == 1 else (
                f"{user_prompt}\n\nCRITICAL: Return ONLY valid JSON without markdown fences or extra text."
            )
            res = self.generate_stateless(
                user_prompt=p_try,
                system_prompt=system_prompt,
                preset_code=preset_code,
                use_mtp=use_mtp,
                n_ctx=n_ctx,
                max_tokens=max_tokens,
                enable_thinking=enable_thinking,
                json_mode=True,
                task_tag=f"{task_tag}#try{attempt}",
            )
            last_line = str(res.get("telemetry_line") or "")
            if not res.get("ok"):
                last_err = str(res.get("error") or "Gagal memanggil Gemma 4.")
                continue
            last_raw = str(res.get("text") or "")
            try:
                return {
                    **res,
                    "data": parse_clean_json_payload(last_raw),
                    "json_attempts": attempt,
                    "error": None,
                }
            except Exception as exc:
                last_err = str(exc)

        return {
            "ok": False,
            "task_tag": task_tag,
            "space_id": self.space_id,
            "variant": self.variant,
            "model": self.files["model"],
            "data": None,
            "text": last_raw,
            "telemetry_line": last_line,
            "error": f"Gagal mengesahkan JSON selepas {max_json_retries} cubaan: {last_err}",
        }

    def analyze_image(
        self,
        *,
        image_source: Union[str, Path, bytes, Image.Image],
        custom_prompt: str = "",
        custom_system_prompt: str = "",
        topic_hint: str = "",
        image_max_dim: int = DEFAULT_IMAGE_DIM_PX,
        image_format: str = "PNG",
        image_quality: int = DEFAULT_IMAGE_QUALITY,
        enhance_ocr: bool = False,
        preset_code: str = "G4_VLM_OCR",
        use_mtp: Optional[bool] = False,
        draft_n_max: Optional[int] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        top_k: Optional[int] = None,
        repeat_penalty: Optional[float] = None,
        presence_penalty: Optional[float] = None,
        n_ctx: int = DEFAULT_N_CTX,
        max_tokens: int = 4096,
        enable_thinking: Optional[bool] = False,
        task_tag: str = "GEMMA4_VLM_TASK",
    ) -> Dict[str, Any]:
        """Analisis VLM/OCR 1 imej (384px/512px PNG quality=100, bebas hidup/mati MTP)."""
        is_custom = bool(str(custom_prompt or "").strip())
        if is_custom:
            sys_p = str(custom_system_prompt or "").strip()
            usr_p = str(custom_prompt).strip()
        else:
            sys_p = (
                "You are a precise English visual OCR and scene inspector. "
                "Output valid JSON only with keys: "
                "\"object_count\" (int), \"main_objects\" (list of short English strings), "
                "\"visible_text\" (exact visible text or \"NONE\"), "
                "\"background_detail\" (full description of background colors, lighting, and setting)."
            )
            hint_line = f" Context hint: {topic_hint.strip()}." if topic_hint.strip() else ""
            usr_p = (
                f"Inspect this image carefully.{hint_line} "
                "Extract all visible text accurately, list main objects, and describe the full background."
            )

        return self._dispatch(
            user_prompt=usr_p,
            system_prompt=sys_p,
            image_source=image_source,
            image_max_dim=image_max_dim,
            image_format=image_format,
            image_quality=image_quality,
            enhance_ocr=enhance_ocr,
            preset_code=preset_code,
            use_mmproj=True,
            use_mtp=use_mtp,
            draft_n_max=draft_n_max,
            temperature=temperature,
            top_p=top_p,
            top_k=top_k,
            repeat_penalty=repeat_penalty,
            presence_penalty=presence_penalty,
            n_ctx=n_ctx,
            max_tokens=max_tokens,
            enable_thinking=enable_thinking,
            json_mode=not is_custom,
            task_tag=task_tag,
        )

    def audit_stock_image_quality(
        self,
        *,
        image_source: Union[str, Path, bytes, Image.Image],
        expected_subject: str = "",
        forbid_people: bool = False,
        forbid_text_watermark: bool = True,
        image_max_dim: int = 512,
        image_quality: int = DEFAULT_IMAGE_QUALITY,
        enhance_ocr: bool = False,
        use_mtp: Optional[bool] = False,
    ) -> Dict[str, Any]:
        """Audit kualiti komersial stok (artifak, anatomi, tera air, kehadiran manusia)."""
        subj_note = f"Expected subject: '{expected_subject.strip()}'. " if expected_subject.strip() else ""
        sys_p = (
            "You are a strict commercial stock photography quality auditor (Adobe Stock / Shutterstock standards). "
            "Respond ONLY with valid JSON containing keys: "
            "\"passed\" (bool), \"quality_score\" (int 1-100), \"has_people\" (bool), "
            "\"has_text_or_watermark\" (bool), \"has_artifacts_or_deformity\" (bool), "
            "\"issues\" (list of short English strings), \"summary_en\" (1 concise English sentence)."
        )
        usr_p = (
            f"{subj_note}Inspect this image carefully for commercial stock submission. "
            "Check for distorted anatomy/extra limbs, blurry/muddy regions, unwanted text/watermarks, "
            "and whether any human figure/face appears."
        )

        res = self.analyze_image(
            image_source=image_source,
            custom_prompt=usr_p,
            custom_system_prompt=sys_p,
            image_max_dim=image_max_dim,
            image_quality=image_quality,
            enhance_ocr=enhance_ocr,
            preset_code="G4_VLM_OCR",
            use_mtp=use_mtp,
            temperature=0.10,
            max_tokens=1024,
            enable_thinking=False,
            task_tag="GEMMA4_STOCK_AUDIT",
        )
        if not res.get("ok"):
            return {"ok": False, "passed": False, "telemetry_line": res.get("telemetry_line", ""), "error": res.get("error")}

        audit_json: Dict[str, Any] = {}
        try:
            obj = parse_clean_json_payload(res["text"])
            if isinstance(obj, dict):
                audit_json = obj
        except Exception:
            pass

        has_people = bool(audit_json.get("has_people", False))
        has_txt = bool(audit_json.get("has_text_or_watermark", False))
        has_art = bool(audit_json.get("has_artifacts_or_deformity", False))
        score = int(audit_json.get("quality_score") or 75)
        issues: List[str] = [str(x) for x in (audit_json.get("issues") or []) if str(x).strip()]

        if forbid_people and has_people:
            issues.append("Unexpected human presence detected")
        if forbid_text_watermark and has_txt:
            issues.append("Unwanted text or watermark detected")
        if has_art:
            issues.append("Visual artifacts or structural deformity detected")

        final_passed = bool(audit_json.get("passed", True)) and (score >= 70) and (len(issues) == 0)
        return {
            "ok": True,
            "passed": final_passed,
            "quality_score": score,
            "has_people": has_people,
            "has_text_or_watermark": has_txt,
            "has_artifacts_or_deformity": has_art,
            "issues": issues,
            "summary_en": str(audit_json.get("summary_en") or res["text"]),
            "image_info": res.get("image_info"),
            "usage": res.get("usage"),
            "meta": res.get("meta"),
            "telemetry_line": res.get("telemetry_line", ""),
            "elapsed_sec": res.get("elapsed_sec"),
            "error": None,
        }

    def get_health(self) -> Dict[str, Any]:
        return self.guard.predict_json_endpoint(api_name=GEMMA4_HEALTH_ENDPOINT, payload=None, max_retries=1)

    def get_settings_summary(self) -> Dict[str, Any]:
        return {
            "module": self.module_name,
            "space_id": self.space_id,
            "model_repo": GEMMA4_REPO_ID,
            "variant": self.variant,
            "label": self.files["label"],
            "files": self.files,
            "api_endpoint": GEMMA4_API_ENDPOINT,
            "health_endpoint": GEMMA4_HEALTH_ENDPOINT,
            "supported_modes": ["model", "mmproj", "mtp", "full"],
            "kv_cache_type": DEFAULT_KV_CACHE_TYPE,
            "default_n_ctx": DEFAULT_N_CTX,
            "max_n_ctx": MAX_N_CTX,
            "default_max_tokens": DEFAULT_MAX_TOKENS,
            "default_draft_n_max": DEFAULT_DRAFT_N_MAX,
            "vlm_default_dim_px": DEFAULT_IMAGE_DIM_PX,
            "vlm_max_dim_px": MAX_IMAGE_DIM_PX,
            "vlm_default_format": "PNG",
            "vlm_default_quality": DEFAULT_IMAGE_QUALITY,
            "image_dim_presets": IMAGE_DIM_PRESETS,
            "sample_telemetry_line": format_telemetry_line(
                in_tok=0,
                out_tok=0,
                tok_s=0.0,
                prefill_tok_s=0.0,
                n_ctx=DEFAULT_N_CTX,
                max_tokens=DEFAULT_MAX_TOKENS,
                temperature=1.0,
                top_p=0.95,
                top_k=64,
                repeat_penalty=1.0,
                presence_penalty=0.0,
                use_mtp=True,
                mtp_acc_pct=0.0,
                enable_thinking=False,
                mode="mtp",
                vlm_dim_px=0,
                ram_gb=0.0,
                elapsed_s=0.0,
            ),
            "hf_token_configured": bool(self.guard.hf_token),
            "presets": [{"code": k, **v} for k, v in GEMMA4_PRESETS.items()],
        }


# [PENANDA FUNGSI: F12_04_SINGLETON_DAN_HELPER_IMPORT]
_DEFAULT_F12_ENGINE: Optional[MiniGemma4Engine] = None


def get_gemma4_qat_engine() -> MiniGemma4Engine:
    global _DEFAULT_F12_ENGINE
    if _DEFAULT_F12_ENGINE is None:
        _DEFAULT_F12_ENGINE = MiniGemma4Engine(
            variant="qat",
            module_name="F12_hf_gemma4_e2b_qat_llm_vlm_engine",
        )
    return _DEFAULT_F12_ENGINE


def gemma4_qat_generate(user_prompt: str, **kwargs: Any) -> Dict[str, Any]:
    return get_gemma4_qat_engine().generate_stateless(user_prompt=user_prompt, **kwargs)


def gemma4_qat_analyze_image(image_source: Union[str, Path, bytes, Image.Image], **kwargs: Any) -> Dict[str, Any]:
    return get_gemma4_qat_engine().analyze_image(image_source=image_source, **kwargs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="F12: Enjin LLM & VLM Gemma 4 E2B QAT (braderdin007/mini-engine)")
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan konfigurasi F12 tanpa panggilan rangkaian.")
    parser.add_argument("--health", action="store_true", help="Semak status hidup /gemma4_health pada Space.")
    args = parser.parse_args()
    eng = get_gemma4_qat_engine()
    if args.health:
        print(json.dumps(eng.get_health(), indent=2, ensure_ascii=False))
    else:
        print(json.dumps(eng.get_settings_summary(), indent=2, ensure_ascii=False))
