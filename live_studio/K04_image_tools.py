#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - LIVE STUDIO IMAGE & SNAPSHOT TOOLS (K04)
# LOKASI: /home/braderdin/playground-canvas/live_studio/K04_image_tools.py
# TEMP  : /home/braderdin/playground-canvas/live_studio/temp/
# FUNGSI: Menyahkod data URI snapshot/contengan dari pelayar, memampatkan imej
#         ke PNG/WEBP (384px / 512px / 768px / 1024px / asal), serta menyimpan
#         ke folder temp/ untuk rujukan VLM atau hantaran ke Gemini.
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import io
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Tuple

from PIL import Image, ImageDraw

# [PENANDA FUNGSI: K04_01_KONFIGURASI_DAN_PRESET]
STUDIO_DIR = Path(__file__).resolve().parent
TEMP_DIR = STUDIO_DIR / "temp"
ALLOWED_FORMATS = ("PNG", "WEBP")
ALLOWED_MAX_DIMS = (0, 384, 512, 768, 1024, 1280)


def _slug(value: str, fallback: str = "canvas") -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "_", (value or "").strip()).strip("_")
    return (cleaned[:40] or fallback)


def _timestamp_tag() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]


# [PENANDA FUNGSI: K04_02_PENYAHKOD_DAN_PENYEDIA_IMEJ]
def decode_data_uri_to_bytes(data_uri_or_b64: str) -> bytes:
    raw = (data_uri_or_b64 or "").strip()
    if not raw:
        raise ValueError("Data imej kosong.")
    if "," in raw and raw.startswith("data:"):
        _, raw = raw.split(",", 1)
    return base64.b64decode(raw)


def encode_bytes_to_data_uri(img_bytes: bytes, img_format: str) -> str:
    fmt = img_format.upper()
    mime = "image/webp" if fmt == "WEBP" else "image/png"
    b64 = base64.b64encode(img_bytes).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _resize_image_keep_ratio(im: Image.Image, max_dim: int) -> Image.Image:
    if max_dim <= 0:
        return im
    w, h = im.size
    if max(w, h) <= max_dim:
        return im
    scale = max_dim / float(max(w, h))
    new_w = max(1, int(round(w * scale)))
    new_h = max(1, int(round(h * scale)))
    return im.resize((new_w, new_h), Image.Resampling.LANCZOS)


# [PENANDA FUNGSI: K04_03_SIMPAN_DAN_MAMPAT_SNAPSHOT]
def save_and_compress_snapshot(
    *,
    image_data: str | bytes,
    project_name: str = "canvas",
    img_format: str = "PNG",
    max_dim: int = 512,
    webp_quality: int = 82,
    annotated: bool = False,
    include_data_uri: bool = False,
    out_dir: Path = TEMP_DIR,
) -> Dict[str, Any]:
    fmt = (img_format or "PNG").upper().strip()
    if fmt not in ALLOWED_FORMATS:
        fmt = "PNG"

    dim = int(max_dim or 0)
    if dim < 0:
        dim = 0

    raw_bytes = image_data if isinstance(image_data, (bytes, bytearray)) else decode_data_uri_to_bytes(image_data)
    with Image.open(io.BytesIO(raw_bytes)) as src_im:
        mode = "RGBA" if src_im.mode in ("RGBA", "LA") and fmt == "PNG" else "RGB"
        if src_im.mode != mode:
            bg = Image.new("RGB", src_im.size, (255, 255, 255)) if mode == "RGB" and src_im.mode in ("RGBA", "LA", "P") else None
            if bg is not None:
                rgba = src_im.convert("RGBA")
                bg.paste(rgba, mask=rgba.split()[-1])
                work_im = bg
            else:
                work_im = src_im.convert(mode)
        else:
            work_im = src_im.copy()

        resized = _resize_image_keep_ratio(work_im, dim)
        buf = io.BytesIO()
        if fmt == "WEBP":
            q = max(35, min(95, int(webp_quality)))
            resized.save(buf, format="WEBP", quality=q, method=6)
            ext = "webp"
        else:
            resized.save(buf, format="PNG", optimize=True)
            ext = "png"

        out_bytes = buf.getvalue()
        width_px, height_px = resized.size

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    kind_tag = "edit" if annotated else "snap"
    dim_tag = f"{dim}px" if dim > 0 else "orig"
    file_name = f"K04_{_slug(project_name)}_{kind_tag}_{dim_tag}_{_timestamp_tag()}.{ext}"
    out_path = out_dir / file_name
    out_path.write_bytes(out_bytes)

    result: Dict[str, Any] = {
        "ok": True,
        "file_name": file_name,
        "file_path": str(out_path),
        "img_format": fmt,
        "width_px": width_px,
        "height_px": height_px,
        "size_kb": round(len(out_bytes) / 1024.0, 2),
        "annotated": bool(annotated),
    }
    if include_data_uri:
        result["data_uri"] = encode_bytes_to_data_uri(out_bytes, fmt)
    return result


def get_summary() -> Dict[str, Any]:
    return {
        "module": "K04_image_tools",
        "temp_dir": str(TEMP_DIR),
        "temp_exists": TEMP_DIR.exists(),
        "allowed_formats": list(ALLOWED_FORMATS),
        "allowed_max_dims": list(ALLOWED_MAX_DIMS),
    }


def _run_self_test() -> Tuple[Dict[str, Any], Dict[str, Any]]:
    img = Image.new("RGB", (960, 540), (24, 28, 36))
    draw = ImageDraw.Draw(img)
    draw.rectangle((40, 40, 920, 500), outline=(56, 189, 248), width=4)
    draw.text((80, 250), "LIVE STUDIO K04 TEST", fill=(241, 245, 249))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    raw = buf.getvalue()

    res_png = save_and_compress_snapshot(
        image_data=raw,
        project_name="selftest",
        img_format="PNG",
        max_dim=512,
        annotated=False,
    )
    res_webp = save_and_compress_snapshot(
        image_data=raw,
        project_name="selftest",
        img_format="WEBP",
        max_dim=384,
        annotated=True,
    )
    return res_png, res_webp


# [PENANDA FUNGSI: K04_04_CLI_DAN_UJIAN]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="K04: Alat Snapshot & Mampatan PNG/WEBP Live Studio")
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan konfigurasi.")
    parser.add_argument("--self-test", action="store_true", help="Uji jana & mampat PNG 512px + WEBP 384px.")
    args = parser.parse_args()

    if args.self_test:
        png_res, webp_res = _run_self_test()
        print(json.dumps({"summary": get_summary(), "png_512": png_res, "webp_384": webp_res}, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(get_summary(), ensure_ascii=False, indent=2))
