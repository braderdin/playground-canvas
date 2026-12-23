#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - LIVE STUDIO MODEL ROUTER (K02)
# LOKASI: /home/braderdin/playground-canvas/live_studio/K02_model_router.py
# PROMPT: /home/braderdin/playground-canvas/live_studio/prompts/K02_*_system.txt
# FUNGSI: Menghubungkan antaramuka Live Studio (Ask / Plan / Act) ke modul
#         LLM (F02, F04, F05, H01) dan VLM (F03, F06, H02) secara modular.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

# [PENANDA FUNGSI: K02_01_KONFIGURASI_MODEL_DAN_PROMPT]
STUDIO_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = STUDIO_DIR.parent
PROMPTS_DIR = STUDIO_DIR / "prompts"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

PROMPT_FILES: Dict[str, Path] = {
    "ask": PROMPTS_DIR / "K02_ask_system.txt",
    "plan": PROMPTS_DIR / "K02_plan_system.txt",
    "act": PROMPTS_DIR / "K02_act_system.txt",
}

LLM_MODELS: Dict[str, str] = {
    "F02": "Qwen3.5-4B (mini-engine, pantas / BM)",
    "F04": "Cohere north-mini-code-1.0 (kod / debug EN)",
    "F05": "Cohere command-a-plus-05-2026 (penaakulan / vision)",
    "H01": "Qwen4-35B-A3B (qwen-turbo-engine, otak utama)",
}

VLM_MODELS: Dict[str, str] = {
    "F03": "Qwen3.5-4B VLM (mini-engine, OCR / audit pantas)",
    "F06": "Cohere c4ai-aya-vision-32b (vision ringan & pantas)",
    "H02": "Qwen4-35B-A3B VLM (qwen-turbo-engine, ketepatan tinggi)",
}


def load_system_prompt(mode: str) -> str:
    key = (mode or "ask").lower().strip()
    path = PROMPT_FILES.get(key, PROMPT_FILES["ask"])
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return f"You are Live Studio assistant in {key.upper()} mode."


def list_models() -> Dict[str, List[Dict[str, str]]]:
    return {
        "llm": [{"code": k, "label": v} for k, v in LLM_MODELS.items()],
        "vlm": [{"code": k, "label": v} for k, v in VLM_MODELS.items()],
    }


# [PENANDA FUNGSI: K02_02_PENGHALA_LLM_DAN_VLM]
def _call_llm(
    model_code: str,
    prompt: str,
    system_prompt: str,
    max_tokens: int,
    thinking: bool,
) -> str:
    code = model_code.upper().strip()
    if code == "F02":
        from core.mini_engine.F02_hf_qwen35_llm_engine import get_mini_llm_engine

        eng = get_mini_llm_engine()
        res = eng.generate_stateless(
            user_prompt=prompt,
            system_prompt=system_prompt,
            mood_code="M3_FAKTA_KETAT",
            enable_thinking=thinking,
            max_tokens=max_tokens,
            task_tag="LIVE_STUDIO_F02",
        )
        if not res.get("ok"):
            raise RuntimeError(str(res.get("error") or "F02 gagal."))
        return str(res.get("text") or "").strip()

    if code == "F04":
        from core.mini_engine.F04_hf_cohere_north_mini_code_client import (
            CohereCallConfig,
            get_cohere_client,
        )

        cli = get_cohere_client()
        eff_max = max(max_tokens, 4096) if thinking else max(max_tokens, 1600)
        eff_budget = min(2048, eff_max // 2) if thinking else 0
        cfg = CohereCallConfig(
            max_tokens=eff_max,
            thinking_enabled=thinking,
            thinking_budget=eff_budget,
        )
        try:
            return str(cli.generate_text(prompt, system_prompt=system_prompt, config=cfg) or "").strip()
        except RuntimeError as exc:
            err_msg = str(exc)
            if thinking and ("422" in err_msg or "NO_VALID_RESPONSE_GENERATED" in err_msg):
                cfg_fb = CohereCallConfig(
                    max_tokens=max(max_tokens, 1600),
                    thinking_enabled=False,
                    thinking_budget=0,
                )
                return str(cli.generate_text(prompt, system_prompt=system_prompt, config=cfg_fb) or "").strip()
            raise

    if code == "F05":
        from core.mini_engine.F05_hf_cohere_command_a_plus_client import (
            CommandAPlusConfig,
            get_command_a_plus_client,
        )

        cli = get_command_a_plus_client()
        cfg = CommandAPlusConfig(
            max_tokens=max(max_tokens, 2048),
            system_prompt=system_prompt or None,
        )
        return str(cli.generate_text(prompt, config=cfg) or "").strip()

    if code == "H01":
        from core.qwen_turbo.H01_hf_qwen4_35b_a3b_llm_engine import get_qwen4_llm_engine

        eng = get_qwen4_llm_engine()
        res = eng.generate_stateless(
            user_prompt=prompt,
            system_prompt=system_prompt,
            preset_code="Q4_THINKING_OFFICIAL" if thinking else "Q4_LOW_035_BM_CLEAN",
            enable_thinking=thinking,
            reasoning_effort="high" if thinking else "off",
            max_tokens=max_tokens,
            task_tag="LIVE_STUDIO_H01",
        )
        if not res.get("ok"):
            raise RuntimeError(str(res.get("error") or "H01 gagal."))
        return str(res.get("text") or "").strip()

    raise ValueError(f"Model LLM tidak dikenali: {code}")


def _call_vlm(
    model_code: str,
    prompt: str,
    system_prompt: str,
    image_path: str,
    max_tokens: int,
) -> str:
    code = model_code.upper().strip()
    img_p = Path(image_path)
    if not img_p.exists():
        raise FileNotFoundError(f"Fail snapshot tidak ditemui: {img_p}")

    if code == "F03":
        from core.mini_engine.F03_hf_qwen35_vlm_auditor import get_mini_vlm_auditor

        aud = get_mini_vlm_auditor()
        res = aud.analyze_single_image(
            image_source=img_p,
            image_max_dim=512,
            image_format="PNG",
            custom_prompt=prompt,
            custom_system_prompt=system_prompt,
            max_tokens=max_tokens,
        )
        if not res.get("ok"):
            raise RuntimeError(str(res.get("error") or "F03 gagal."))
        return str(res.get("text") or "").strip()

    if code == "F06":
        from core.mini_engine.F06_hf_cohere_aya_vision_32b_client import (
            AyaVisionConfig,
            get_aya_vision_client,
        )

        cli = get_aya_vision_client()
        cfg = AyaVisionConfig(max_tokens=max_tokens)
        full_prompt = f"{system_prompt}\n\n{prompt}".strip() if system_prompt else prompt
        return str(cli.describe_image([img_p], prompt=full_prompt, config=cfg) or "").strip()

    if code == "H02":
        from core.qwen_turbo.H02_hf_qwen4_35b_a3b_vlm_auditor import get_qwen4_vlm_auditor

        aud = get_qwen4_vlm_auditor()
        res = aud.analyze_single_image(
            image_source=img_p,
            dim_preset="BALANCED_512",
            image_format="PNG",
            enhance_ocr=True,
            custom_prompt=prompt,
            custom_system_prompt=system_prompt,
            preset_code="Q4_LOW_020_ANALISIS",
            enable_thinking=False,
            max_tokens=max_tokens,
        )
        if not res.get("ok"):
            raise RuntimeError(str(res.get("error") or "H02 gagal."))
        return str(res.get("text") or "").strip()

    raise ValueError(f"Model VLM tidak dikenali: {code}")


# [PENANDA FUNGSI: K02_03_ANTARAMUKA_UTAMA_ROUTER]
def run_chat_request(
    *,
    mode: str = "ask",
    model_code: str = "F02",
    prompt: str,
    context_text: str = "",
    image_path: Optional[str] = None,
    project_name: str = "",
    project_dir: Optional[Path] = None,
    max_steps: int = 6,
    max_tokens: int = 1200,
    thinking: bool = False,
) -> Dict[str, Any]:
    t0 = time.perf_counter()
    clean_mode = (mode or "ask").lower().strip()
    if clean_mode not in PROMPT_FILES:
        clean_mode = "ask"

    max_tokens = max(200, min(10000, int(max_tokens or 1200)))
    max_steps = max(5, min(20, int(max_steps or 6)))
    sys_prompt = load_system_prompt(clean_mode)
    user_payload = prompt.strip()
    if context_text.strip():
        user_payload = f"Project Context:\n{context_text.strip()}\n\nUser Request:\n{user_payload}"

    code = (model_code or "F02").upper().strip()
    trace: List[Dict[str, Any]] = []
    changed_files: List[str] = []
    steps_used = 0
    try:
        if image_path and code in VLM_MODELS:
            text = _call_vlm(code, user_payload, sys_prompt, image_path, max_tokens=max_tokens)
        elif code in VLM_MODELS and not image_path:
            raise ValueError(f"Model VLM ({code}) memerlukan gambar snapshot.")
        elif project_dir is not None and Path(project_dir).is_dir() and code != "F05":
            from K05_agent_tools import run_agent_loop

            try:
                loop_res = run_agent_loop(
                    llm_call=lambda p_now, s_now: _call_llm(
                        code, p_now, s_now, max_tokens=max_tokens, thinking=thinking
                    ),
                    user_prompt=user_payload,
                    base_system_prompt=sys_prompt,
                    project_name=project_name or Path(project_dir).name,
                    project_dir=Path(project_dir),
                    mode=clean_mode,
                    max_steps=max_steps,
                )
                text = str(loop_res.get("reply") or "")
                trace = list(loop_res.get("trace") or [])
                changed_files = list(loop_res.get("changed_files") or [])
                steps_used = int(loop_res.get("steps_used") or 0)
            except RuntimeError as loop_exc:
                err_s = str(loop_exc)
                if code == "F04" and ("422" in err_s or "NO_VALID_RESPONSE_GENERATED" in err_s):
                    text = _call_llm(code, user_payload, sys_prompt, max_tokens=max_tokens, thinking=False)
                else:
                    raise
        else:
            text = _call_llm(code, user_payload, sys_prompt, max_tokens=max_tokens, thinking=thinking)

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        return {
            "ok": True,
            "mode": clean_mode,
            "model_code": code,
            "text": text,
            "elapsed_ms": elapsed_ms,
            "steps_used": steps_used,
            "trace": trace,
            "changed_files": changed_files,
            "error": None,
        }
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        return {
            "ok": False,
            "mode": clean_mode,
            "model_code": code,
            "text": "",
            "elapsed_ms": elapsed_ms,
            "steps_used": 0,
            "trace": [],
            "changed_files": [],
            "error": str(exc),
        }


def get_summary() -> Dict[str, Any]:
    return {
        "module": "K02_model_router",
        "prompts_dir": str(PROMPTS_DIR),
        "prompts_ready": {k: p.exists() for k, p in PROMPT_FILES.items()},
        "models": list_models(),
    }


# [PENANDA FUNGSI: K02_04_CLI_DAN_UJIAN]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="K02: Penghala Model AI Live Studio")
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan model & prompt.")
    args = parser.parse_args()
    print(json.dumps(get_summary(), ensure_ascii=False, indent=2))
