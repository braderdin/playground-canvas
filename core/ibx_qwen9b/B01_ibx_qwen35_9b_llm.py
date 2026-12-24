#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - MODUL KLIEN IBX QWEN3.5-9B TEXT-ONLY (B01)
# LOKASI: /home/braderdin/playground-canvas/core/ibx_qwen9b/B01_ibx_qwen35_9b_llm.py
# MESIN : ibx-qwen35-9b-gguf (text-only, n_ctx=6144, max_tokens=4096, kv=q8_0, parallel=1)
# ENV   : IBX_QWEN9B_PORT_URL, IBX_QWEN9B_OPENAI_API_KEY (env / GitHub Secret / .env.local)
#         (Nota: QWEN_9B_IBX_API_KEY [ibk_*] khusus untuk API mesin Instabox, bukan proksi port)
# ARGS  : --dry-run | --health | --test
#
# RUJUKAN MODEL ASAL (unsloth/Qwen3.5-9B-GGUF / Qwen/Qwen3.5-9B):
#   - Seni Bina Hibrid 32 Lapisan: 8 x (3 x Gated DeltaNet -> FFN + 1 x Gated Attention -> FFN).
#     75% lapisan linear attention (tiada KV cache) + 25% Gated Attention (4 kepala KV, dim 256).
#   - Fail Berat: Qwen3.5-9B-Q4_K_M.gguf (~5.3 GiB, text-only tanpa mmproj).
#   - Kawalan Mod: Thinking aktif secara lalai (<think>...</think> sebelum jawapan akhir);
#     tiada soft-switch /think atau /nothink — kawal melalui chat_template_kwargs.enable_thinking.
#   - Parameter Rasmi: Thinking Am (temp=1.0, top_p=0.95, top_k=20), Thinking Kod (temp=0.6,
#     top_p=0.95, top_k=20, pp=0.0), Instruct Am (temp=0.7, top_p=0.8, top_k=20); modul ini
#     mengunci presence_penalty <= 0.5 & repeat_penalty = 1.0 bagi mengelakkan campur bahasa BM/EN.
#
# DAPATAN PENANDA ARAS & PENALAAN INSTABOX (AMD EPYC 4 Teras Fizikal AVX-512, 7.84 GiB RAM):
#   - Tetapan Pelayan: --threads 4 --threads-batch 4 --ubatch-size 512 --load-mode none
#     --cache-type-k q8_0 --cache-type-v q8_0 --flash-attn on --parallel 1 + gc/malloc_trim.
#   - Kelajuan Terukur: ~11.1-12.8 tok/s (No-Thinking) & ~11.9-13.8 tok/s (Thinking/Code).
#   - Gelung Menunggu: parallel=1 menggunakan Semaphore pelayan (panggilan bertindih menunggu giliran).
#   - Panduan Token & RAM: n_ctx=6144 (~107 MB KV q8_0) mengekalkan margin RAM selamat;
#     mod Thinking memerlukan max_tokens mencukupi (lalai 4096) agar tidak terpotong di <think>.
#
# FUNGSI:
#   - load_config()          : Baca base URL & token tanpa dedah nilai mentah
#   - format_meta_line()     : Bina baris meta sebaris gaya B01
#   - generate_text()        : Panggil POST /llm_chat (pp dikunci <= 0.5)
#   - generate_no_thinking() : Panggilan pantas tanpa blok <think>
#   - generate_thinking()    : Panggilan penaakulan dengan blok <think> dipisahkan
#   - health() / unload()    : Semak status & lepaskan RAM
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

# [PENANDA FUNGSI: B01_9B_01_KONFIGURASI_DAN_ENV]
REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"

URL_ENV = "IBX_QWEN9B_PORT_URL"
KEY_ENV = "IBX_QWEN9B_OPENAI_API_KEY"
DEFAULT_PRESET = "NT_BM_CLEAN"
DEFAULT_MAX_TOKENS = 4096
DEFAULT_N_CTX = 6144
MAX_PP_CAP = 0.5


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


def load_config() -> Dict[str, str]:
    file_env = _read_env_file(ENV_LOCAL_PATH)
    base_url = (os.environ.get(URL_ENV) or file_env.get(URL_ENV) or "").rstrip("/")
    api_key = os.environ.get(KEY_ENV) or file_env.get(KEY_ENV) or ""
    return {"base_url": base_url, "api_key": api_key}


def _mask_key(key: str) -> str:
    if not key:
        return ""
    return "***" if len(key) <= 6 else f"{key[:6]}..."


def format_meta_line(
    *,
    infer_sec: float,
    tps: float,
    in_tok: int,
    out_tok: int,
    n_ctx: int,
    ram_gb: float,
    preset: str,
    thinking: bool = False,
) -> str:
    ts = datetime.now().strftime("%H:%M:%S")
    mode = "THINK" if thinking else "NT"
    return (
        f"[{ts} | {infer_sec:.2f}s | {tps:.1f}t/s] "
        f"<in={in_tok}> <out={out_tok}> <ctx={n_ctx}> <ram={ram_gb:.2f}G> <m={mode}> <p={preset}>"
    )


# [PENANDA FUNGSI: B01_9B_02_HELPER_HTTP]
def _http_json(
    method: str,
    endpoint: str,
    payload: Optional[Dict[str, Any]] = None,
    timeout: float = 600.0,
) -> Dict[str, Any]:
    cfg = load_config()
    if not cfg["base_url"] or not cfg["api_key"]:
        raise RuntimeError(f"{URL_ENV} atau {KEY_ENV} tiada dalam env atau {ENV_LOCAL_PATH}")
    url = f"{cfg['base_url']}{endpoint}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {cfg['api_key']}",
        "Accept": "application/json",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} {endpoint}: {body[:500]}") from e


# [PENANDA FUNGSI: B01_9B_03_FUNGSI_UTAMA_LLM]
def health() -> Dict[str, Any]:
    return _http_json("GET", "/health", timeout=30.0)


def unload() -> Dict[str, Any]:
    return _http_json("POST", "/unload", payload={}, timeout=30.0)


def generate_text(
    prompt: str,
    *,
    system_prompt: str = "",
    preset: str = DEFAULT_PRESET,
    enable_thinking: Optional[bool] = None,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    top_k: Optional[int] = None,
    presence_penalty: Optional[float] = None,
    repeat_penalty: Optional[float] = None,
    strip_think: bool = True,
    stateless_reset: bool = True,
    n_ctx: int = DEFAULT_N_CTX,
    timeout_sec: float = 600.0,
    json_mode: bool = False,
) -> Dict[str, Any]:
    clean_prompt = str(prompt or "").strip()
    if not clean_prompt:
        raise ValueError("prompt tidak boleh kosong")

    payload: Dict[str, Any] = {
        "prompt": clean_prompt,
        "system_prompt": str(system_prompt or "").strip(),
        "preset": preset,
        "max_tokens": int(max_tokens),
        "strip_think": bool(strip_think),
        "stateless_reset": bool(stateless_reset),
        "n_ctx": int(n_ctx),
        "timeout_sec": float(timeout_sec),
        "json_mode": bool(json_mode),
    }
    if enable_thinking is not None:
        payload["enable_thinking"] = bool(enable_thinking)
    if temperature is not None:
        payload["temperature"] = float(temperature)
    if top_p is not None:
        payload["top_p"] = float(top_p)
    if top_k is not None:
        payload["top_k"] = int(top_k)
    if presence_penalty is not None:
        payload["presence_penalty"] = max(0.0, min(MAX_PP_CAP, float(presence_penalty)))
    if repeat_penalty is not None:
        payload["repeat_penalty"] = float(repeat_penalty)

    t0 = time.perf_counter()
    res = _http_json("POST", "/llm_chat", payload=payload, timeout=timeout_sec + 30.0)
    wall_sec = round(time.perf_counter() - t0, 3)

    raw_usage = res.get("usage")
    raw_metrics = res.get("metrics")
    raw_ram = res.get("ram")
    usage: Dict[str, Any] = raw_usage if isinstance(raw_usage, dict) else {}
    metrics: Dict[str, Any] = raw_metrics if isinstance(raw_metrics, dict) else {}
    ram: Dict[str, Any] = raw_ram if isinstance(raw_ram, dict) else {}

    in_tok = int(usage.get("prompt_tokens") or 0)
    out_tok = int(usage.get("completion_tokens") or 0)
    infer_sec = float(metrics.get("infer_sec") or wall_sec)
    tps = float(metrics.get("tokens_per_sec") or 0.0)
    eff_ctx = int(metrics.get("n_ctx") or n_ctx)
    ram_gb = float(ram.get("ram_used_gb") or 0.0)
    eff_preset = str(res.get("preset") or preset)
    eff_think = bool(res.get("enable_thinking"))

    meta_line = format_meta_line(
        infer_sec=infer_sec,
        tps=tps,
        in_tok=in_tok,
        out_tok=out_tok,
        n_ctx=eff_ctx,
        ram_gb=ram_gb,
        preset=eff_preset,
        thinking=eff_think,
    )
    return {
        **res,
        "wall_sec": wall_sec,
        "meta_line": meta_line,
    }


def generate_no_thinking(prompt: str, **kwargs: Any) -> Dict[str, Any]:
    kwargs.setdefault("preset", "NT_BM_CLEAN")
    kwargs["enable_thinking"] = False
    return generate_text(prompt, **kwargs)


def generate_thinking(prompt: str, **kwargs: Any) -> Dict[str, Any]:
    kwargs.setdefault("preset", "THINK_GENERAL")
    kwargs["enable_thinking"] = True
    return generate_text(prompt, **kwargs)


# [PENANDA FUNGSI: B01_9B_04_CLI]
def main() -> int:
    parser = argparse.ArgumentParser(description="B01: Klien IBX Qwen3.5-9B Text-Only")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi tanpa panggil API")
    parser.add_argument("--health", action="store_true", help="Panggil GET /health")
    parser.add_argument("--test", action="store_true", help="Uji 1 panggilan ringkas BM no_thinking")
    args = parser.parse_args()

    cfg = load_config()
    if args.dry_run:
        sample = format_meta_line(
            infer_sec=4.2,
            tps=7.8,
            in_tok=24,
            out_tok=32,
            n_ctx=DEFAULT_N_CTX,
            ram_gb=6.60,
            preset=DEFAULT_PRESET,
            thinking=False,
        )
        print(json.dumps({
            "ok": True,
            "module": "B01_ibx_qwen35_9b_llm",
            "base_url": cfg["base_url"],
            "api_key_loaded": bool(cfg["api_key"]),
            "api_key_prefix": _mask_key(cfg["api_key"]),
            "default_preset": DEFAULT_PRESET,
            "max_pp_cap": MAX_PP_CAP,
            "sample_meta_line": sample,
        }, indent=2))
        return 0

    if args.health:
        print(json.dumps(health(), indent=2))
        return 0

    if args.test:
        res = generate_no_thinking(
            "Apakah ibu negara Malaysia? Jawab dalam satu ayat Bahasa Melayu yang tepat.",
            max_tokens=100,
        )
        print(res.get("text", ""))
        print(res.get("meta_line", ""))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
