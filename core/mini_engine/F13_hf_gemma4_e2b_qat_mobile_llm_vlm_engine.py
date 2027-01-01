#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - ENJIN LLM & VLM GEMMA 4 E2B QAT MOBILE (F13)
# LOKASI: /home/braderdin/playground-canvas/core/mini_engine/F13_hf_gemma4_e2b_qat_mobile_llm_vlm_engine.py
# MODEL : unsloth-gemma-4-E2B-it-qat-mobile-GGUF/gemma-4-E2B-it-qat-UD-Q2_K_XL.gguf
#         + mmproj-F16.gguf + MTP/mtp-gemma-4-E2B-it-Q4_0.gguf (braderdin007/mini-engine)
# API   : /gemma4_chat | /gemma4_health (guna teras bersama daripada F12)
#         (3 slot CPU serentak, 40 queue, auto-unload 2 jam)
#
# NOTA RASMI & PRESET WARISAN (DARIPADA F12):
# [1] SAMPLING RASMI: temperature=1.0, top_p=0.95, top_k=64, rp=1.0, pp=0.0.
# [2] TUNING PRESET : G4_OFFICIAL & G4_CHAT_CERIA -> `use_mtp=False` (lebih laju BM bebas).
#     G4_KODING_LAJU, G4_KODING_KETAT, G4_OFFICIAL_THINK (draft=4) & G4_VLM_OCR (draft=2)
#     -> `use_mtp=True`.
#
# RUJUKAN SPESIFIKASI & LAPORAN UJIAN LIVE (gemma4_bench_20270101_190206.json, 100% PASS):
# [3] INFRA SPACE   : braderdin007/mini-engine | 16 vCPU | 96.86 GB RAM | llama-server b13880.
#     KV cache wajib q8_0 (`-ctk q8_0 -ctv q8_0 -fa on`), tanpa `--no-mmap`, aktif `--slots`.
# [4] SAIZ FAIL     : model UD-Q2_K_XL 2084.91 MB | mmproj-F16 939.99 MB | MTP Q4_0 56.49 MB.
# [5] 4 MOD (MOBILE): model 45.07 tok/s | mtp 41.32 tok/s (acc 21.8%) |
#     mmproj 59.26 tok/s (384px, OCR=FAIL) | full 62.13 tok/s (512px, acc 54.2%, OCR=FAIL).
# [6] BM PANJANG    : (temp=1.0, model vs mtp) 100: 49.80 vs 45.29 | 200: 46.17 vs 38.05 |
#     500: 53.21 vs 38.74 | 1000: 49.52 vs 40.86 -> `use_mtp=False` jauh lebih laju BM bebas.
# [7] KUALITI       : G4_CHAT_CERIA 32.55 tok/s (ralat ejaan BM ringan) |
#     G4_KODING_LAJU 60.80 tok/s (def OK) | G4_KODING_KETAT 111.07 tok/s (acc 93.2%, JSON PASS) |
#     G4_OFFICIAL_THINK 54.96 tok/s (ans=27 OK) | G4_SOAL_JAWAB 71.48 tok/s (BIRU-774 OK).
# [8] PARALLEL 1-5  : (mode=mtp, max=1024) p=1 avg 48.74/agg 45.86 | p=2 avg 29.77/agg 45.81 |
#     p=3 avg 20.28/agg 47.41 [TITIK SEIMBANG] | p=4 avg 20.79/agg 53.34 |
#     p=5 avg 16.04/agg 65.64 (beberapa item parallel mencecah had 1024/looping).
# [9] CADANGAN      : Sesuai utk JSON ketat pantas, koding ringan & mod jimat RAM sahaja.
#     Utk BM bersih & OCR VLM produksi utama, utamakan F12 (qat UD-Q4_K_XL).
# ==============================================================================

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Union

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.mini_engine.F12_hf_gemma4_e2b_qat_llm_vlm_engine import (
    DEFAULT_DRAFT_N_MAX,
    DEFAULT_IMAGE_DIM_PX,
    DEFAULT_IMAGE_QUALITY,
    DEFAULT_KV_CACHE_TYPE,
    DEFAULT_MAX_TOKENS,
    DEFAULT_N_CTX,
    GEMMA4_PRESETS,
    IMAGE_DIM_PRESETS,
    MAX_IMAGE_DIM_PX,
    MiniGemma4Engine,
)

# [PENANDA FUNGSI: F13_01_SINGLETON_DAN_HELPER_IMPORT_MOBILE]
_DEFAULT_F13_ENGINE: Optional[MiniGemma4Engine] = None


def get_gemma4_qat_mobile_engine() -> MiniGemma4Engine:
    global _DEFAULT_F13_ENGINE
    if _DEFAULT_F13_ENGINE is None:
        _DEFAULT_F13_ENGINE = MiniGemma4Engine(
            variant="qat_mobile",
            module_name="F13_hf_gemma4_e2b_qat_mobile_llm_vlm_engine",
        )
    return _DEFAULT_F13_ENGINE


def gemma4_qat_mobile_generate(user_prompt: str, **kwargs: Any) -> Dict[str, Any]:
    return get_gemma4_qat_mobile_engine().generate_stateless(user_prompt=user_prompt, **kwargs)


def gemma4_qat_mobile_analyze_image(
    image_source: Union[str, Path, bytes, Image.Image],
    **kwargs: Any,
) -> Dict[str, Any]:
    return get_gemma4_qat_mobile_engine().analyze_image(image_source=image_source, **kwargs)


__all__ = [
    "DEFAULT_DRAFT_N_MAX",
    "DEFAULT_IMAGE_DIM_PX",
    "DEFAULT_IMAGE_QUALITY",
    "DEFAULT_KV_CACHE_TYPE",
    "DEFAULT_MAX_TOKENS",
    "DEFAULT_N_CTX",
    "GEMMA4_PRESETS",
    "IMAGE_DIM_PRESETS",
    "MAX_IMAGE_DIM_PX",
    "MiniGemma4Engine",
    "get_gemma4_qat_mobile_engine",
    "gemma4_qat_mobile_generate",
    "gemma4_qat_mobile_analyze_image",
]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="F13: Enjin LLM & VLM Gemma 4 E2B QAT Mobile (braderdin007/mini-engine)"
    )
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan konfigurasi F13 tanpa panggilan rangkaian.")
    parser.add_argument("--health", action="store_true", help="Semak status hidup /gemma4_health pada Space.")
    args = parser.parse_args()
    eng = get_gemma4_qat_mobile_engine()
    if args.health:
        print(json.dumps(eng.get_health(), indent=2, ensure_ascii=False))
    else:
        print(json.dumps(eng.get_settings_summary(), indent=2, ensure_ascii=False))
