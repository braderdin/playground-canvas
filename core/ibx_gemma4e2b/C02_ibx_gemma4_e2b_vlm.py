#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - MODUL KLIEN IBX GEMMA-4-E2B-IT VLM (C02)
# LOKASI: /home/braderdin/playground-canvas/core/ibx_gemma4e2b/C02_ibx_gemma4_e2b_vlm.py
# MESIN : ibx-gemma4-e2b-gguf (gemma-4-E2B-it-UD-Q4_K_XL + mmproj-F16.gguf + MTP n_max=6,
#         n_ctx=12288 penuh, parallel=1, queue=20 VLM, batch=2048, kv=q8_0)
# ENV   : IBX_GEMMA4_E2B_PORT_URL, IBX_GEMMA4_E2B_OPENAI_API_KEY (env / GitHub Secret / .env.local)
# ARGS  : --dry-run | --health | --test
#
# RUJUKAN VLM, README RASMI & DAPATAN UJIAN (unsloth/gemma-4-E2B-it-GGUF + mmproj-F16.gguf):
#   - Projektor Multimodal: mmproj-F16.gguf (986 MB, ~150M vision encoder + ~300M audio encoder)
#     menyokong nisbah aspek boleh ubah, OCR berbilang bahasa, carta, UI, dan pengesanan objek.
#   - Bajet Token Visual Diskret Gemma 4 (70, 140, 280, 560, 1120 — README Bahagian 5):
#     * 384px & 512px PNG Lossless: jatuh ke tangga bajet rendah (~100–118 input token); pantas
#       (~2.96s siap dengan batch=2048) untuk pengelasan, penerangan adegan, dan audit stok.
#     * 768px PNG Lossless: naik ke tangga bajet seterusnya (~204 input token); disyorkan untuk
#       kolaj padat, resit, dokumen, dan teks halus (terbukti membaca papan tanda kecil).
#   - Profil RAM Teruji: ~5.13–5.35 GiB pada 7.84 GiB RAM (0.0 GiB swap); sehingga 20 panggilan
#     VLM serentak beratur dalam gelung menunggu dan diproses satu demi satu tanpa OOM.
#   - Susunan Rasmi Gemma 4: Pelayan meletakkan kandungan imej sebelum teks pengguna
#     dan membuang blok pemikiran (<|channel>thought...<channel|>) secara lalai.
#   - Stateless Reset Lalai: `stateless_reset=True` (`cache_prompt=False`) untuk elak
#     kebocoran slot visual; boleh tetapkan `cache_prompt=True` bila perlu.
#
# FUNGSI UTAMA & PARAMETER BOLEH LARAS:
#   - load_config()               : Baca URL & token daripada env / GitHub Secret / .env.local
#   - prepare_vlm_image_png()     : Tukar Path/bytes/Image/b64 ke PNG lossless (384/512/768px)
#   - format_vlm_meta_line()      : Bina baris meta sebaris <temp=> <in=> <out=> <ctx=> <dim=> ...
#   - analyze_image()             : Panggil POST /vlm_chat (semua parameter boleh dilaras)
#   - ocr_image()                 : Pintasan OCR resolusi tinggi (768px, temp=0.20, VLM_OCR)
#   - analyze_image_json()        : Ekstrak & sahkan output JSON daripada imej
#   - IbxGemma4E2BVLMEngine       : Kelas pembungkus + singleton get_ibx_gemma4_vlm_engine()
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

from PIL import Image, ImageDraw

# [PENANDA FUNGSI: C02_G4_01_KONFIGURASI_DAN_ENV]
REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"

URL_ENV = "IBX_GEMMA4_E2B_PORT_URL"
KEY_ENV = "IBX_GEMMA4_E2B_OPENAI_API_KEY"
DEFAULT_PRESET = "VLM_GENERAL"
DEFAULT_MAX_TOKENS = 5120
DEFAULT_N_CTX = 12288
ALLOWED_VLM_SIZES = (384, 512, 768)
DEFAULT_VLM_MAX_DIM = 512

_THINK_BLOCK_RE = re.compile(
    r"(?:<\|channel>thought\s*([\s\S]*?)(?:<channel\|>|$)|<think>([\s\S]*?)(?:</think>|$))",
    flags=re.IGNORECASE,
)
_CODE_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", flags=re.IGNORECASE | re.MULTILINE)


def _read_env_file(path: Path) -> Dict[str, str]:
    out: Dict[str, str] = {}
    if not path.exists():
        return out
    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def load_config(
    *,
    base_url_override: Optional[str] = None,
    api_key_override: Optional[str] = None,
) -> Dict[str, str]:
    file_env = _read_env_file(ENV_LOCAL_PATH)
    base_url = (
        base_url_override
        or os.environ.get(URL_ENV)
        or file_env.get(URL_ENV)
        or ""
    ).strip().rstrip("/")
    api_key = (
        api_key_override
        or os.environ.get(KEY_ENV)
        or file_env.get(KEY_ENV)
        or ""
    ).strip()
    return {"base_url": base_url, "api_key": api_key}


def _mask_key(key: str) -> str:
    if not key:
        return ""
    return "***" if len(key) <= 6 else f"{key[:6]}..."


def format_vlm_meta_line(
    *,
    infer_sec: float,
    tps: float,
    temperature: float,
    in_tok: int,
    out_tok: int,
    n_ctx: int,
    max_dim: int,
    ram_gb: float,
    preset: str,
    thinking: bool = False,
    mtp_enabled: bool = True,
    cache_prompt: bool = False,
) -> str:
    ts = datetime.now().strftime("%H:%M:%S")
    mode = "VLM_THINK" if thinking else "VLM"
    mtp_flag = 1 if mtp_enabled else 0
    cache_flag = 1 if cache_prompt else 0
    return (
        f"[{ts} | {infer_sec:.2f}s | {tps:.1f}t/s] "
        f"<temp={temperature:.2f}> <in={in_tok}> <out={out_tok}> <ctx={n_ctx}> <dim={max_dim}> "
        f"<ram={ram_gb:.2f}G> <m={mode}> <p={preset}> <mtp={mtp_flag}> <cache={cache_flag}>"
    )


def strip_think_and_fences(raw_text: str) -> str:
    txt = _THINK_BLOCK_RE.sub("", str(raw_text or "")).strip()
    return _CODE_FENCE_RE.sub("", txt).strip()


def parse_clean_json_payload(raw_text: str) -> Any:
    cleaned = strip_think_and_fences(raw_text)
    try:
        return json.loads(cleaned)
    except Exception:
        pass

    candidates: List[str] = []
    i0, i1 = cleaned.find("{"), cleaned.rfind("}")
    if i0 != -1 and i1 > i0:
        candidates.append(cleaned[i0 : i1 + 1])
    a0, a1 = cleaned.find("["), cleaned.rfind("]")
    if a0 != -1 and a1 > a0:
        candidates.append(cleaned[a0 : a1 + 1])

    for cand in candidates:
        try:
            return json.loads(cand)
        except Exception:
            continue
    raise ValueError(f"Output VLM bukan JSON sah: {cleaned[:280]}")


# [PENANDA FUNGSI: C02_G4_02_PEMPROSESAN_IMEJ_PNG_LOSSLESS]
def _normalize_max_dim(max_dim: int) -> int:
    val = int(max_dim)
    if val in ALLOWED_VLM_SIZES:
        return val
    return min(ALLOWED_VLM_SIZES, key=lambda s: abs(s - val))


def prepare_vlm_image_png(
    image_source: Union[str, Path, bytes, Image.Image],
    max_dim: int = DEFAULT_VLM_MAX_DIM,
) -> Tuple[Dict[str, str], Dict[str, Any]]:
    """Menyediakan payload imej (data URI PNG lossless atau URL) + metadata dimensi."""
    target_dim = _normalize_max_dim(max_dim)

    if isinstance(image_source, str):
        src_str = image_source.strip()
        if not src_str:
            raise ValueError("image_source tidak boleh kosong")
        if src_str.startswith("http://") or src_str.startswith("https://"):
            return (
                {"image_url": src_str},
                {"source": "url", "max_dim_requested": target_dim, "final_size": f"<={target_dim}px"},
            )
        if src_str.startswith("data:image/") and "," in src_str[:80]:
            raw_bytes = base64.b64decode(src_str.split(",", 1)[1])
            im_orig = Image.open(io.BytesIO(raw_bytes))
        else:
            p = Path(src_str)
            if p.exists() and p.is_file():
                im_orig = Image.open(p)
            else:
                raw_bytes = base64.b64decode(src_str)
                im_orig = Image.open(io.BytesIO(raw_bytes))
    elif isinstance(image_source, Path):
        if not image_source.exists() or not image_source.is_file():
            raise FileNotFoundError(f"Fail imej tidak ditemui: {image_source}")
        im_orig = Image.open(image_source)
    elif isinstance(image_source, bytes):
        im_orig = Image.open(io.BytesIO(image_source))
    elif isinstance(image_source, Image.Image):
        im_orig = image_source.copy()
    else:
        raise TypeError(f"Jenis image_source tidak disokong: {type(image_source).__name__}")

    with im_orig:
        orig_w, orig_h = im_orig.size
        rgb = im_orig.convert("RGBA") if "A" in im_orig.mode else im_orig.convert("RGB")
        if max(orig_w, orig_h) > target_dim:
            rgb.thumbnail((target_dim, target_dim), Image.Resampling.LANCZOS)
        out_w, out_h = rgb.size
        buf = io.BytesIO()
        rgb.save(buf, format="PNG", compress_level=1, optimize=False)
        png_bytes = buf.getvalue()

    b64_png = base64.b64encode(png_bytes).decode("ascii")
    meta: Dict[str, Any] = {
        "format": "PNG_LOSSLESS",
        "max_dim_requested": target_dim,
        "orig_size": f"{orig_w}x{orig_h}",
        "final_size": f"{out_w}x{out_h}",
        "png_kb": round(len(png_bytes) / 1024.0, 1),
    }
    return {"image_b64": f"data:image/png;base64,{b64_png}"}, meta


# [PENANDA FUNGSI: C02_G4_03_HELPER_HTTP]
def _http_json(
    method: str,
    endpoint: str,
    payload: Optional[Dict[str, Any]] = None,
    timeout: float = 600.0,
    base_url_override: Optional[str] = None,
    api_key_override: Optional[str] = None,
) -> Dict[str, Any]:
    cfg = load_config(base_url_override=base_url_override, api_key_override=api_key_override)
    if not cfg["base_url"]:
        raise RuntimeError(f"{URL_ENV} tiada dalam env atau {ENV_LOCAL_PATH}")
    url = f"{cfg['base_url']}{endpoint}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Accept": "application/json",
    }
    if cfg["api_key"]:
        headers["Authorization"] = f"Bearer {cfg['api_key']}"
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} {endpoint}: {body[:500]}") from e


# [PENANDA FUNGSI: C02_G4_04_FUNGSI_UTAMA_VLM]
def health(
    *,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    return _http_json("GET", "/health", timeout=30.0, base_url_override=base_url, api_key_override=api_key)


def unload(
    *,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    return _http_json("POST", "/unload", payload={}, timeout=30.0, base_url_override=base_url, api_key_override=api_key)


def analyze_image(
    image_source: Union[str, Path, bytes, Image.Image],
    prompt: str,
    *,
    system_prompt: str = "",
    preset: str = DEFAULT_PRESET,
    max_dim: int = DEFAULT_VLM_MAX_DIM,
    enable_thinking: Optional[bool] = None,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    min_p: Optional[float] = None,
    presence_penalty: Optional[float] = None,
    repeat_penalty: Optional[float] = None,
    strip_think: bool = True,
    stateless_reset: bool = True,
    cache_prompt: Optional[bool] = None,
    n_ctx: int = DEFAULT_N_CTX,
    timeout_sec: float = 600.0,
    json_mode: bool = False,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    clean_prompt = str(prompt or "").strip()
    if not clean_prompt:
        raise ValueError("prompt tidak boleh kosong")

    target_dim = _normalize_max_dim(max_dim)
    img_field, local_img_meta = prepare_vlm_image_png(image_source, max_dim=target_dim)

    payload: Dict[str, Any] = {
        "prompt": clean_prompt,
        "system_prompt": str(system_prompt or "").strip(),
        "preset": preset,
        "max_dim": target_dim,
        "max_tokens": int(max_tokens),
        "strip_think": bool(strip_think),
        "stateless_reset": bool(stateless_reset),
        "n_ctx": int(n_ctx),
        "timeout_sec": float(timeout_sec),
        "json_mode": bool(json_mode),
        **img_field,
    }
    if cache_prompt is not None:
        payload["cache_prompt"] = bool(cache_prompt)
    if enable_thinking is not None:
        payload["enable_thinking"] = bool(enable_thinking)
    if temperature is not None:
        payload["temperature"] = float(temperature)
    if top_p is not None:
        payload["top_p"] = float(top_p)
    if top_k is not None:
        payload["top_k"] = int(top_k)
    if min_p is not None:
        payload["min_p"] = float(min_p)
    if presence_penalty is not None:
        payload["presence_penalty"] = float(presence_penalty)
    if repeat_penalty is not None:
        payload["repeat_penalty"] = float(repeat_penalty)

    t0 = time.perf_counter()
    res = _http_json(
        "POST",
        "/vlm_chat",
        payload=payload,
        timeout=timeout_sec + 30.0,
        base_url_override=base_url,
        api_key_override=api_key,
    )
    wall_sec = round(time.perf_counter() - t0, 3)

    raw_usage = res.get("usage")
    raw_metrics = res.get("metrics")
    raw_ram = res.get("ram")
    raw_samp = res.get("sampling_applied")
    raw_srv_img = res.get("image_meta")

    usage: Dict[str, Any] = raw_usage if isinstance(raw_usage, dict) else {}
    metrics: Dict[str, Any] = raw_metrics if isinstance(raw_metrics, dict) else {}
    ram: Dict[str, Any] = raw_ram if isinstance(raw_ram, dict) else {}
    samp: Dict[str, Any] = raw_samp if isinstance(raw_samp, dict) else {}
    srv_img: Dict[str, Any] = raw_srv_img if isinstance(raw_srv_img, dict) else local_img_meta

    in_tok = int(usage.get("prompt_tokens") or 0)
    out_tok = int(usage.get("completion_tokens") or 0)
    infer_sec = float(metrics.get("infer_sec") or wall_sec)
    tps = float(metrics.get("tokens_per_sec") or 0.0)
    eff_ctx = int(metrics.get("n_ctx") or n_ctx)
    ram_gb = float(ram.get("ram_used_gb") or 0.0)

    raw_temp = samp.get("temperature")
    if raw_temp is not None:
        eff_temp = float(raw_temp)
    elif temperature is not None:
        eff_temp = float(temperature)
    else:
        eff_temp = 0.70

    eff_preset = str(res.get("preset") or preset)
    eff_think = bool(res.get("enable_thinking"))
    eff_mtp = bool(metrics.get("mtp_enabled", True))
    eff_cache = bool(samp.get("cache_prompt", False))

    meta_line = format_vlm_meta_line(
        infer_sec=infer_sec,
        tps=tps,
        temperature=eff_temp,
        in_tok=in_tok,
        out_tok=out_tok,
        n_ctx=eff_ctx,
        max_dim=target_dim,
        ram_gb=ram_gb,
        preset=eff_preset,
        thinking=eff_think,
        mtp_enabled=eff_mtp,
        cache_prompt=eff_cache,
    )
    return {
        **res,
        "image_meta": srv_img,
        "wall_sec": wall_sec,
        "meta_line": meta_line,
    }


def ocr_image(
    image_source: Union[str, Path, bytes, Image.Image],
    prompt: str = "Extract all visible text accurately from this image without adding commentary.",
    *,
    max_dim: int = 768,
    preset: str = "VLM_OCR",
    temperature: float = 0.20,
    **kwargs: Any,
) -> Dict[str, Any]:
    kwargs.setdefault("enable_thinking", False)
    return analyze_image(
        image_source,
        prompt,
        preset=preset,
        max_dim=max_dim,
        temperature=temperature,
        **kwargs,
    )


def analyze_image_json(
    image_source: Union[str, Path, bytes, Image.Image],
    prompt: str,
    *,
    system_prompt: str = "",
    preset: str = "VLM_OCR",
    max_dim: int = 512,
    max_tokens: int = 4096,
    enable_thinking: bool = False,
    max_json_retries: int = 2,
    **kwargs: Any,
) -> Dict[str, Any]:
    last_err = ""
    last_res: Dict[str, Any] = {}
    for attempt in range(1, max(1, int(max_json_retries)) + 1):
        p_try = (
            prompt
            if attempt == 1
            else f"{prompt}\n\nCRITICAL: Return ONLY valid JSON without markdown fences or commentary."
        )
        res = analyze_image(
            image_source,
            p_try,
            system_prompt=system_prompt,
            preset=preset,
            max_dim=max_dim,
            max_tokens=max_tokens,
            enable_thinking=enable_thinking,
            strip_think=True,
            json_mode=True,
            **kwargs,
        )
        last_res = res
        try:
            parsed = parse_clean_json_payload(str(res.get("text") or ""))
            return {
                **res,
                "data": parsed,
                "json_attempts": attempt,
            }
        except Exception as exc:
            last_err = str(exc)
    raise RuntimeError(f"Gagal mengesahkan JSON VLM selepas {max_json_retries} cubaan: {last_err} | raw={str(last_res.get('text', ''))[:240]}")


# [PENANDA FUNGSI: C02_G4_05_KELAS_PEMBUNGKUS_DAN_SINGLETON]
class IbxGemma4E2BVLMEngine:
    """Kelas pembungkus klien VLM Gemma-4-E2B-it yang boleh dilaras oleh skrip pengimport."""

    def __init__(
        self,
        *,
        default_preset: str = DEFAULT_PRESET,
        default_max_dim: int = DEFAULT_VLM_MAX_DIM,
        default_max_tokens: int = DEFAULT_MAX_TOKENS,
        default_n_ctx: int = DEFAULT_N_CTX,
        stateless_reset: bool = True,
        cache_prompt: Optional[bool] = None,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
    ) -> None:
        self.default_preset = default_preset
        self.default_max_dim = _normalize_max_dim(default_max_dim)
        self.default_max_tokens = int(default_max_tokens)
        self.default_n_ctx = int(default_n_ctx)
        self.stateless_reset = bool(stateless_reset)
        self.cache_prompt = cache_prompt
        self.base_url = base_url
        self.api_key = api_key

    def analyze(
        self,
        image_source: Union[str, Path, bytes, Image.Image],
        prompt: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        kwargs.setdefault("preset", self.default_preset)
        kwargs.setdefault("max_dim", self.default_max_dim)
        kwargs.setdefault("max_tokens", self.default_max_tokens)
        kwargs.setdefault("n_ctx", self.default_n_ctx)
        kwargs.setdefault("stateless_reset", self.stateless_reset)
        if self.cache_prompt is not None:
            kwargs.setdefault("cache_prompt", self.cache_prompt)
        if self.base_url is not None:
            kwargs.setdefault("base_url", self.base_url)
        if self.api_key is not None:
            kwargs.setdefault("api_key", self.api_key)
        return analyze_image(image_source, prompt, **kwargs)

    def ocr(
        self,
        image_source: Union[str, Path, bytes, Image.Image],
        prompt: str = "Extract all visible text accurately from this image without adding commentary.",
        **kwargs: Any,
    ) -> Dict[str, Any]:
        kwargs.setdefault("max_dim", 768)
        kwargs.setdefault("max_tokens", self.default_max_tokens)
        kwargs.setdefault("n_ctx", self.default_n_ctx)
        kwargs.setdefault("stateless_reset", self.stateless_reset)
        if self.cache_prompt is not None:
            kwargs.setdefault("cache_prompt", self.cache_prompt)
        if self.base_url is not None:
            kwargs.setdefault("base_url", self.base_url)
        if self.api_key is not None:
            kwargs.setdefault("api_key", self.api_key)
        return ocr_image(image_source, prompt, **kwargs)

    def analyze_json(
        self,
        image_source: Union[str, Path, bytes, Image.Image],
        prompt: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        kwargs.setdefault("max_dim", self.default_max_dim)
        kwargs.setdefault("max_tokens", self.default_max_tokens)
        kwargs.setdefault("n_ctx", self.default_n_ctx)
        kwargs.setdefault("stateless_reset", self.stateless_reset)
        if self.base_url is not None:
            kwargs.setdefault("base_url", self.base_url)
        if self.api_key is not None:
            kwargs.setdefault("api_key", self.api_key)
        return analyze_image_json(image_source, prompt, **kwargs)

    def health(self) -> Dict[str, Any]:
        return health(base_url=self.base_url, api_key=self.api_key)

    def unload(self) -> Dict[str, Any]:
        return unload(base_url=self.base_url, api_key=self.api_key)


_DEFAULT_VLM_ENGINE: Optional[IbxGemma4E2BVLMEngine] = None


def get_ibx_gemma4_vlm_engine() -> IbxGemma4E2BVLMEngine:
    global _DEFAULT_VLM_ENGINE
    if _DEFAULT_VLM_ENGINE is None:
        _DEFAULT_VLM_ENGINE = IbxGemma4E2BVLMEngine()
    return _DEFAULT_VLM_ENGINE


# [PENANDA FUNGSI: C02_G4_06_CLI]
def _make_sample_ocr_image() -> Image.Image:
    im = Image.new("RGB", (320, 120), color=(255, 255, 255))
    draw = ImageDraw.Draw(im)
    draw.rectangle([10, 10, 310, 110], outline=(0, 0, 0), width=2)
    draw.text((28, 48), "GEMMA4 E2B OCR 2026", fill=(0, 0, 0))
    return im


def main() -> int:
    parser = argparse.ArgumentParser(description="C02: Klien IBX Gemma-4-E2B-it VLM (PNG Lossless)")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi tanpa panggil API")
    parser.add_argument("--health", action="store_true", help="Panggil GET /health")
    parser.add_argument("--test", action="store_true", help="Uji 1 panggilan VLM OCR imej PNG ujian")
    args = parser.parse_args()

    cfg = load_config()
    if args.dry_run:
        sample = format_vlm_meta_line(
            infer_sec=3.40,
            tps=24.8,
            temperature=0.20,
            in_tok=295,
            out_tok=64,
            n_ctx=DEFAULT_N_CTX,
            max_dim=DEFAULT_VLM_MAX_DIM,
            ram_gb=5.58,
            preset="VLM_OCR",
            thinking=False,
            mtp_enabled=True,
            cache_prompt=False,
        )
        print(json.dumps({
            "ok": True,
            "module": "C02_ibx_gemma4_e2b_vlm",
            "url_env": URL_ENV,
            "key_env": KEY_ENV,
            "base_url": cfg["base_url"],
            "api_key_loaded": bool(cfg["api_key"]),
            "api_key_prefix": _mask_key(cfg["api_key"]),
            "default_preset": DEFAULT_PRESET,
            "allowed_vlm_sizes_px": list(ALLOWED_VLM_SIZES),
            "default_vlm_max_dim": DEFAULT_VLM_MAX_DIM,
            "default_n_ctx": DEFAULT_N_CTX,
            "default_max_tokens": DEFAULT_MAX_TOKENS,
            "stateless_reset_default": True,
            "sample_meta_line": sample,
        }, indent=2))
        return 0

    if args.health:
        print(json.dumps(health(), indent=2))
        return 0

    if args.test:
        sample_img = _make_sample_ocr_image()
        res = ocr_image(
            sample_img,
            "Read the exact text printed inside the box. Reply with the text only.",
            max_dim=384,
            max_tokens=100,
        )
        print(res.get("text", ""))
        print(res.get("meta_line", ""))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
