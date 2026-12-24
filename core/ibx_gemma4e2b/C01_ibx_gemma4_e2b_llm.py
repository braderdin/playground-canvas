#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - MODUL KLIEN IBX GEMMA-4-E2B-IT LLM (C01)
# LOKASI: /home/braderdin/playground-canvas/core/ibx_gemma4e2b/C01_ibx_gemma4_e2b_llm.py
# MESIN : ibx-gemma4-e2b-gguf (n_ctx=12288 penuh, max_tokens=5120, parallel=1, queue=20,
#         kv=q8_0, batch=2048, ubatch=512, MTP draft-mtp n_max=6 p_min=0.5)
# ENV   : IBX_GEMMA4_E2B_PORT_URL, IBX_GEMMA4_E2B_OPENAI_API_KEY (env / GitHub Secret / .env.local)
#         (Nota: GEMMA4_E2B_IBX_API_KEY [ibk_*] khusus untuk API mesin Instabox, bukan proksi port;
#         untuk OpenAI SDK pada port awam tanpa token, guna api_key="ibx-public")
# ARGS  : --dry-run | --health | --test
#
# RUJUKAN MODEL, README RASMI & DAPATAN UJIAN (unsloth/gemma-4-E2B-it-GGUF + MTP):
#   - Seni Bina PLE: 2.3B parameter efektif / 5.1B jumlah (35 lapisan, hybrid sliding-window 512
#     + unified global attention p-RoPE, 128K native ctx, 140+ bahasa).
#   - Pecutan MTP: mtp-gemma-4-E2B-it.gguf (97.8 MB Q8_0, --spec-type draft-mtp
#     --spec-draft-n-max 6 --spec-draft-p-min 0.5) berkongsi KV cache q8_0 (~0.55 acceptance).
#   - Profil Prestasi & RAM Teruji (4 vCPU AMD EPYC AVX-512 / 7.84 GiB RAM):
#     * RAM kekal mendatar pada ~5.08–5.35 GiB (0.0 GiB swap, ~2.49–2.76 GiB baki bebas).
#     * Kelajuan LLM: ~15–26 tok/s (~26.0 tok/s pada Thinking; ~20–25 tok/s puncak No-Thinking).
#     * Konkurensi: parallel=1 di llama-server + Semaphore(20) HTTP supaya 20 panggilan beratur
#       kemas dan diproses satu demi satu pada kelajuan CPU penuh tanpa membahagi cache.
#   - Panduan Mod Pemikiran Khusus E2B (README Bahagian 2):
#     * Thinking (`enable_thinking=True`): Wajib untuk fakta terbuka, penaakulan, kod, dan esei
#       panjang (`<|channel>thought\n...<channel|>`). Jangan simpan blok pemikiran dalam sejarah.
#     * No-Thinking (`enable_thinking=False`): Varian E2B tidak mengeluarkan tag kosong; sesuai
#       untuk rumusan teks dibekalkan, kata kunci SEO, JSON ketat, dan tugas pantas.
#   - Stateless Reset Lalai: `stateless_reset=True` (`cache_prompt=False`) mengelak kebocoran
#     konteks; boleh tetapkan `cache_prompt=True` bila perlu untuk sesi sembang panjang.
#   - Preset Pelayan: THINK_GENERAL (temp=1.0, top_p=0.95, top_k=64), THINK_CODE (temp=0.60),
#     NT_BM_CLEAN (temp=0.40), NT_GENERAL (temp=0.70), NT_JSON_STRICT (temp=0.15).
#
# FUNGSI UTAMA & PARAMETER BOLEH LARAS:
#   - load_config()               : Baca URL & token daripada env / GitHub Secret / .env.local
#   - format_meta_line()          : Bina baris meta sebaris <temp=> <in=> <out=> <ctx=> <ram=> ...
#   - generate_text()             : Panggil POST /llm_chat (semua parameter boleh dilaras pengimport)
#   - generate_no_thinking()      : Pintasan pantas tanpa blok pemikiran (lalai NT_BM_CLEAN)
#   - generate_thinking()         : Pintasan penaakulan langkah demi langkah (lalai THINK_GENERAL)
#   - generate_json_strict()      : Penjanaan & pengesahan JSON sah dengan cubaan semula automatik
#   - IbxGemma4E2BLLMEngine       : Kelas pembungkus berkeadaan + singleton get_ibx_gemma4_llm_engine()
#   - health() / unload()         : Semak status pelayan & lepaskan RAM secara manual
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

# [PENANDA FUNGSI: C01_G4_01_KONFIGURASI_DAN_ENV]
REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"

URL_ENV = "IBX_GEMMA4_E2B_PORT_URL"
KEY_ENV = "IBX_GEMMA4_E2B_OPENAI_API_KEY"
DEFAULT_PRESET = "NT_BM_CLEAN"
DEFAULT_MAX_TOKENS = 5120
DEFAULT_N_CTX = 12288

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


def format_meta_line(
    *,
    infer_sec: float,
    tps: float,
    temperature: float,
    in_tok: int,
    out_tok: int,
    n_ctx: int,
    ram_gb: float,
    preset: str,
    thinking: bool = False,
    mtp_enabled: bool = True,
    cache_prompt: bool = False,
) -> str:
    ts = datetime.now().strftime("%H:%M:%S")
    mode = "THINK" if thinking else "NT"
    mtp_flag = 1 if mtp_enabled else 0
    cache_flag = 1 if cache_prompt else 0
    return (
        f"[{ts} | {infer_sec:.2f}s | {tps:.1f}t/s] "
        f"<temp={temperature:.2f}> <in={in_tok}> <out={out_tok}> <ctx={n_ctx}> "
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
    raise ValueError(f"Output LLM bukan JSON sah: {cleaned[:280]}")


# [PENANDA FUNGSI: C01_G4_02_HELPER_HTTP]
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


# [PENANDA FUNGSI: C01_G4_03_FUNGSI_UTAMA_LLM]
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
        "/llm_chat",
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
    usage: Dict[str, Any] = raw_usage if isinstance(raw_usage, dict) else {}
    metrics: Dict[str, Any] = raw_metrics if isinstance(raw_metrics, dict) else {}
    ram: Dict[str, Any] = raw_ram if isinstance(raw_ram, dict) else {}
    samp: Dict[str, Any] = raw_samp if isinstance(raw_samp, dict) else {}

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
        eff_temp = 0.65
    eff_preset = str(res.get("preset") or preset)
    eff_think = bool(res.get("enable_thinking"))
    eff_mtp = bool(metrics.get("mtp_enabled", True))
    eff_cache = bool(samp.get("cache_prompt", False))

    meta_line = format_meta_line(
        infer_sec=infer_sec,
        tps=tps,
        temperature=eff_temp,
        in_tok=in_tok,
        out_tok=out_tok,
        n_ctx=eff_ctx,
        ram_gb=ram_gb,
        preset=eff_preset,
        thinking=eff_think,
        mtp_enabled=eff_mtp,
        cache_prompt=eff_cache,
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


def generate_json_strict(
    prompt: str,
    *,
    system_prompt: str = "",
    preset: str = "NT_JSON_STRICT",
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
            else f"{prompt}\n\nCRITICAL: Return ONLY valid JSON without markdown fences or extra commentary."
        )
        res = generate_text(
            p_try,
            system_prompt=system_prompt,
            preset=preset,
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
    raise RuntimeError(f"Gagal mengesahkan JSON selepas {max_json_retries} cubaan: {last_err} | raw={str(last_res.get('text', ''))[:240]}")


# [PENANDA FUNGSI: C01_G4_04_KELAS_PEMBUNGKUS_DAN_SINGLETON]
class IbxGemma4E2BLLMEngine:
    """Kelas pembungkus klien LLM Gemma-4-E2B-it yang boleh dilaras oleh skrip pengimport."""

    def __init__(
        self,
        *,
        default_preset: str = DEFAULT_PRESET,
        default_max_tokens: int = DEFAULT_MAX_TOKENS,
        default_n_ctx: int = DEFAULT_N_CTX,
        stateless_reset: bool = True,
        cache_prompt: Optional[bool] = None,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
    ) -> None:
        self.default_preset = default_preset
        self.default_max_tokens = int(default_max_tokens)
        self.default_n_ctx = int(default_n_ctx)
        self.stateless_reset = bool(stateless_reset)
        self.cache_prompt = cache_prompt
        self.base_url = base_url
        self.api_key = api_key

    def generate(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        kwargs.setdefault("preset", self.default_preset)
        kwargs.setdefault("max_tokens", self.default_max_tokens)
        kwargs.setdefault("n_ctx", self.default_n_ctx)
        kwargs.setdefault("stateless_reset", self.stateless_reset)
        if self.cache_prompt is not None:
            kwargs.setdefault("cache_prompt", self.cache_prompt)
        if self.base_url is not None:
            kwargs.setdefault("base_url", self.base_url)
        if self.api_key is not None:
            kwargs.setdefault("api_key", self.api_key)
        return generate_text(prompt, **kwargs)

    def no_thinking(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        kwargs.setdefault("preset", "NT_BM_CLEAN")
        kwargs["enable_thinking"] = False
        return self.generate(prompt, **kwargs)

    def thinking(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        kwargs.setdefault("preset", "THINK_GENERAL")
        kwargs["enable_thinking"] = True
        return self.generate(prompt, **kwargs)

    def json_strict(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        kwargs.setdefault("max_tokens", self.default_max_tokens)
        kwargs.setdefault("n_ctx", self.default_n_ctx)
        kwargs.setdefault("stateless_reset", self.stateless_reset)
        if self.base_url is not None:
            kwargs.setdefault("base_url", self.base_url)
        if self.api_key is not None:
            kwargs.setdefault("api_key", self.api_key)
        return generate_json_strict(prompt, **kwargs)

    def health(self) -> Dict[str, Any]:
        return health(base_url=self.base_url, api_key=self.api_key)

    def unload(self) -> Dict[str, Any]:
        return unload(base_url=self.base_url, api_key=self.api_key)


_DEFAULT_ENGINE: Optional[IbxGemma4E2BLLMEngine] = None


def get_ibx_gemma4_llm_engine() -> IbxGemma4E2BLLMEngine:
    global _DEFAULT_ENGINE
    if _DEFAULT_ENGINE is None:
        _DEFAULT_ENGINE = IbxGemma4E2BLLMEngine()
    return _DEFAULT_ENGINE


# [PENANDA FUNGSI: C01_G4_05_CLI]
def main() -> int:
    parser = argparse.ArgumentParser(description="C01: Klien IBX Gemma-4-E2B-it LLM")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi tanpa panggil API")
    parser.add_argument("--health", action="store_true", help="Panggil GET /health")
    parser.add_argument("--test", action="store_true", help="Uji 1 panggilan ringkas BM no_thinking")
    args = parser.parse_args()

    cfg = load_config()
    if args.dry_run:
        sample = format_meta_line(
            infer_sec=2.15,
            tps=29.5,
            temperature=0.65,
            in_tok=28,
            out_tok=44,
            n_ctx=DEFAULT_N_CTX,
            ram_gb=5.35,
            preset=DEFAULT_PRESET,
            thinking=False,
            mtp_enabled=True,
            cache_prompt=False,
        )
        print(json.dumps({
            "ok": True,
            "module": "C01_ibx_gemma4_e2b_llm",
            "url_env": URL_ENV,
            "key_env": KEY_ENV,
            "base_url": cfg["base_url"],
            "api_key_loaded": bool(cfg["api_key"]),
            "api_key_prefix": _mask_key(cfg["api_key"]),
            "default_preset": DEFAULT_PRESET,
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
        res = generate_no_thinking(
            "Apakah ibu negara Malaysia? Jawab dalam satu ayat Bahasa Melayu yang tepat.",
            max_tokens=128,
        )
        print(res.get("text", ""))
        print(res.get("meta_line", ""))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
