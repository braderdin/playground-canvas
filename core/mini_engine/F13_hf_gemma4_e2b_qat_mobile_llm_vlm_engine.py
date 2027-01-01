#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - ENJIN LLM & VLM GEMMA 4 E2B QAT MOBILE (F13)
# LOKASI: /home/braderdin/playground-canvas/core/mini_engine/F13_hf_gemma4_e2b_qat_mobile_llm_vlm_engine.py
# MODEL : unsloth-gemma-4-E2B-it-qat-mobile-GGUF/gemma-4-E2B-it-qat-UD-Q2_K_XL.gguf
#         + mmproj-F16.gguf + MTP/mtp-gemma-4-E2B-it-Q4_0.gguf (braderdin007/mini-engine)
# API   : /gemma4_chat | /gemma4_health (guna teras bersama daripada F12)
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
