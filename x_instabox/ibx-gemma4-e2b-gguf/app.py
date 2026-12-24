#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - IBX GEMMA-4-E2B-IT ENGINE (INSTABOX, MULTIMODAL + MTP)
# LOKASI: /home/braderdin/playground-canvas/x_instabox/ibx-gemma4-e2b-gguf/app.py
# REMOTE: /data/home/ibx-gemma4-e2b-gguf/app.py
# FUNGSI: Pelayan FastAPI (stateless reset lalai + pilihan cache_prompt) untuk:
#         - gemma-4-E2B-it-UD-Q4_K_XL.gguf (2.3B efektif / 5.1B PLE, 3.18 GB)
#         - mmproj-F16.gguf (986 MB, Vision + Audio projector)
#         - mtp-gemma-4-E2B-it.gguf (97.8 MB, Multi-Token Prediction draft-mtp)
#         - VLM PNG lossless (384px / 512px / 768px) & penapis <|channel>thought / <think>
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import ctypes
import gc
import io
import json
import os
import re
import signal
import subprocess
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# [PENANDA FUNGSI: IBXG4_01_KONFIGURASI_DAN_PRESET]
APP_DIR = Path(__file__).resolve().parent
MODELS_ROOT = Path(os.getenv("IBX_MODELS_ROOT", "/data/home/models"))
LLAMA_SERVER_BIN = Path(os.getenv("IBX_LLAMA_SERVER_BIN", str(APP_DIR / "bin" / "llama-server")))

MODEL_ID = "gemma-4-e2b-it-ud-q4kxl"
MODEL_REL = os.getenv("IBX_MODEL_REL", "gemma-4-E2B-it-GGUF/gemma-4-E2B-it-UD-Q4_K_XL.gguf")
MMPROJ_REL = os.getenv("IBX_MMPROJ_REL", "gemma-4-E2B-it-GGUF/mmproj-F16.gguf")
MTP_REL = os.getenv("IBX_MTP_REL", "gemma-4-E2B-it-GGUF/mtp-gemma-4-E2B-it.gguf")
LLAMA_PORT = int(os.getenv("IBX_LLAMA_PORT", "8081"))

DEFAULT_N_CTX = int(os.getenv("DEFAULT_N_CTX", "12288"))
DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "5120"))
MAX_LLM_CONCURRENT = int(os.getenv("MAX_LLM_CONCURRENT", "20"))
MAX_VLM_CONCURRENT = int(os.getenv("MAX_VLM_CONCURRENT", "20"))
PARALLEL_SLOTS = int(os.getenv("IBX_PARALLEL_SLOTS", "1"))

KV_TYPE_K = os.getenv("IBX_KV_TYPE_K", "q8_0")
KV_TYPE_V = os.getenv("IBX_KV_TYPE_V", "q8_0")
THREADS = int(os.getenv("IBX_THREADS", "4"))
THREADS_BATCH = int(os.getenv("IBX_THREADS_BATCH", str(THREADS)))
BATCH_SIZE = int(os.getenv("IBX_BATCH_SIZE", "2048"))
UBATCH_SIZE = int(os.getenv("IBX_UBATCH_SIZE", "512"))
MTP_DRAFT_N_MAX = int(os.getenv("IBX_MTP_DRAFT_N_MAX", "6"))
MTP_DRAFT_P_MIN = float(os.getenv("IBX_MTP_DRAFT_P_MIN", "0.5"))

IDLE_UNLOAD_SECONDS = float(os.getenv("IDLE_UNLOAD_SECONDS", "1800.0"))
CONTAINER_RAM_CAP_GB = float(os.getenv("CONTAINER_RAM_CAP_GB", "8.0"))
SAFE_MIN_FREE_RAM_GB = float(os.getenv("SAFE_MIN_FREE_RAM_GB", "0.5"))

ALLOWED_VLM_SIZES = (384, 512, 768)
DEFAULT_VLM_MAX_DIM = int(os.getenv("IBX_VLM_MAX_DIM", "512"))

# Menyokong tag rasmi Gemma 4 (<|channel>thought...<channel|>) dan <think>...</think>
_THINK_BLOCK_RE = re.compile(
    r"(?:<\|channel>thought\s*([\s\S]*?)(?:<channel\|>|$)|<think>([\s\S]*?)(?:</think>|$))",
    flags=re.IGNORECASE,
)

# Parameter sampling rasmi Gemma 4 (temp=1.0, top_p=0.95, top_k=64) + preset tugasan
SAMPLING_PRESETS: Dict[str, Dict[str, Any]] = {
    "NT_GENERAL": {
        "enable_thinking": False,
        "temperature": 1.00,
        "top_p": 0.95,
        "top_k": 64,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "NT_BM_CLEAN": {
        "enable_thinking": False,
        "temperature": 0.40,
        "top_p": 0.90,
        "top_k": 64,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "NT_JSON_STRICT": {
        "enable_thinking": False,
        "temperature": 0.15,
        "top_p": 0.80,
        "top_k": 40,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "THINK_GENERAL": {
        "enable_thinking": True,
        "temperature": 1.00,
        "top_p": 0.95,
        "top_k": 64,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "THINK_CODE": {
        "enable_thinking": True,
        "temperature": 0.60,
        "top_p": 0.95,
        "top_k": 64,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "VLM_GENERAL": {
        "enable_thinking": False,
        "temperature": 0.70,
        "top_p": 0.95,
        "top_k": 64,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "VLM_OCR": {
        "enable_thinking": False,
        "temperature": 0.20,
        "top_p": 0.85,
        "top_k": 40,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
}


# [PENANDA FUNGSI: IBXG4_02_UTILITI_RAM_TEKS_DAN_IMEJ]
def _force_linux_malloc_trim() -> None:
    gc.collect()
    try:
        libc = ctypes.CDLL("libc.so.6")
        libc.malloc_trim(0)
    except Exception:
        pass


def get_ram_stats() -> Dict[str, float]:
    info: Dict[str, int] = {}
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) >= 2:
                info[parts[0].rstrip(":")] = int(parts[1]) * 1024
    except Exception:
        return {}
    total = info.get("MemTotal", 0)
    avail = info.get("MemAvailable", 0)
    used = max(0, total - avail)
    swap_total = info.get("SwapTotal", 0)
    swap_free = info.get("SwapFree", 0)
    gb = 1024 ** 3
    return {
        "ram_total_gb": round(total / gb, 2),
        "ram_used_gb": round(used / gb, 2),
        "ram_available_gb": round(avail / gb, 2),
        "swap_total_gb": round(swap_total / gb, 2),
        "swap_free_gb": round(swap_free / gb, 2),
        "ram_cap_gb": CONTAINER_RAM_CAP_GB,
        "safe_min_free_gb": SAFE_MIN_FREE_RAM_GB,
    }


def split_thinking_text(raw_text: str) -> Tuple[str, str]:
    txt = str(raw_text or "")
    thinks: List[str] = []
    for m in _THINK_BLOCK_RE.finditer(txt):
        chunk = (m.group(1) or m.group(2) or "").strip()
        if chunk:
            thinks.append(chunk)
    clean = _THINK_BLOCK_RE.sub("", txt).strip()
    return "\n\n".join(thinks), clean


def _normalize_vlm_image_png_lossless(image_input: str, max_dim: int = DEFAULT_VLM_MAX_DIM) -> Tuple[str, Dict[str, Any]]:
    import httpx
    from PIL import Image

    target_dim = int(max_dim) if int(max_dim) in ALLOWED_VLM_SIZES else DEFAULT_VLM_MAX_DIM
    raw = str(image_input or "").strip()
    if not raw:
        raise ValueError("Data imej VLM kosong.")

    if raw.startswith("http://") or raw.startswith("https://"):
        resp = httpx.get(raw, timeout=30.0, follow_redirects=True)
        resp.raise_for_status()
        img_bytes = resp.content
    elif raw.startswith("data:image/"):
        _, b64_part = raw.split(",", 1)
        img_bytes = base64.b64decode(b64_part)
    else:
        img_bytes = base64.b64decode(raw)

    with Image.open(io.BytesIO(img_bytes)) as im:
        orig_w, orig_h = im.size
        mode_in = im.mode
        rgb = im.convert("RGBA") if "A" in mode_in else im.convert("RGB")
        if max(orig_w, orig_h) > target_dim:
            rgb.thumbnail((target_dim, target_dim), Image.Resampling.LANCZOS)
        out_w, out_h = rgb.size
        buf = io.BytesIO()
        rgb.save(buf, format="PNG", compress_level=1, optimize=False)
        png_bytes = buf.getvalue()

    b64_png = base64.b64encode(png_bytes).decode("ascii")
    meta = {
        "format": "PNG_LOSSLESS",
        "max_dim_requested": target_dim,
        "orig_size": f"{orig_w}x{orig_h}",
        "final_size": f"{out_w}x{out_h}",
        "png_kb": round(len(png_bytes) / 1024.0, 1),
    }
    return f"data:image/png;base64,{b64_png}", meta


def _build_dry_run_summary() -> Dict[str, Any]:
    model_path = MODELS_ROOT / MODEL_REL
    mmproj_path = MODELS_ROOT / MMPROJ_REL
    mtp_path = MODELS_ROOT / MTP_REL
    return {
        "ok": True,
        "engine": "ibx-gemma4-e2b-gguf",
        "mode": "multimodal_vlm_mtp",
        "model_id": MODEL_ID,
        "model_path": str(model_path),
        "model_exists": model_path.exists(),
        "mmproj_path": str(mmproj_path),
        "mmproj_exists": mmproj_path.exists(),
        "mtp_path": str(mtp_path),
        "mtp_exists": mtp_path.exists(),
        "llama_server_bin": str(LLAMA_SERVER_BIN),
        "llama_server_exists": LLAMA_SERVER_BIN.exists(),
        "defaults": {
            "n_ctx": DEFAULT_N_CTX,
            "max_tokens": DEFAULT_MAX_TOKENS,
            "parallel_slots": PARALLEL_SLOTS,
            "max_llm_concurrent": MAX_LLM_CONCURRENT,
            "max_vlm_concurrent": MAX_VLM_CONCURRENT,
            "kv_type_k": KV_TYPE_K,
            "kv_type_v": KV_TYPE_V,
            "threads": THREADS,
            "mtp_draft_n_max": MTP_DRAFT_N_MAX,
            "vlm_format": "PNG_LOSSLESS",
            "vlm_allowed_px": list(ALLOWED_VLM_SIZES),
            "vlm_default_px": DEFAULT_VLM_MAX_DIM,
            "idle_unload_seconds": IDLE_UNLOAD_SECONDS,
            "stateless_reset": True,
            "cache_prompt_default": False,
            "strip_think_default": True,
        },
        "presets": SAMPLING_PRESETS,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IBX Gemma-4-E2B-it Multimodal + MTP FastAPI Server")
    parser.add_argument("--dry-run", action="store_true", help="Papar konfigurasi tanpa mula server")
    args = parser.parse_args()
    if args.dry_run:
        print(json.dumps(_build_dry_run_summary(), indent=2))
        raise SystemExit(0)


# [PENANDA FUNGSI: IBXG4_03_PENGURUS_PROSES_LLAMA_SERVER]
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class ManagedLlamaGemma4:
    def __init__(self) -> None:
        self.port = LLAMA_PORT
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.n_ctx = DEFAULT_N_CTX
        self.parallel = PARALLEL_SLOTS
        self.mtp_enabled = False
        self.mmproj_enabled = False
        self.proc: Optional[subprocess.Popen[str]] = None
        self.last_used = time.time()
        self.active_requests = 0
        self.started_at_utc = ""
        self.launch_cmd: List[str] = []
        self._lock = threading.Lock()

    def is_alive(self) -> bool:
        return self.proc is not None and self.proc.poll() is None

    def model_path(self) -> Path:
        return MODELS_ROOT / MODEL_REL

    def mmproj_path(self) -> Path:
        return MODELS_ROOT / MMPROJ_REL

    def mtp_path(self) -> Path:
        return MODELS_ROOT / MTP_REL

    def start(self, n_ctx: Optional[int] = None, parallel: Optional[int] = None) -> None:
        target_ctx = int(n_ctx or DEFAULT_N_CTX)
        target_par = int(parallel or PARALLEL_SLOTS)
        with self._lock:
            if self.is_alive() and self.n_ctx == target_ctx and self.parallel == target_par:
                self.last_used = time.time()
                return
            if self.is_alive():
                self._stop_unlocked()

            if not LLAMA_SERVER_BIN.exists():
                raise RuntimeError(f"Binari llama-server tidak ditemui: {LLAMA_SERVER_BIN}")
            mpath = self.model_path()
            if not mpath.exists():
                raise RuntimeError(f"Fail model tidak ditemui: {mpath}")

            cmd: List[str] = [
                str(LLAMA_SERVER_BIN),
                "--model", str(mpath),
                "--host", "127.0.0.1",
                "--port", str(self.port),
                "--ctx-size", str(target_ctx),
                "--parallel", str(target_par),
                "--threads", str(THREADS),
                "--threads-batch", str(THREADS_BATCH),
                "--batch-size", str(BATCH_SIZE),
                "--ubatch-size", str(UBATCH_SIZE),
                "--cache-type-k", KV_TYPE_K,
                "--cache-type-v", KV_TYPE_V,
                "--flash-attn", "on",
                "--load-mode", "none",
                "--jinja",
            ]

            mmpath = self.mmproj_path()
            if mmpath.exists():
                cmd.extend(["--mmproj", str(mmpath)])
                self.mmproj_enabled = True
            else:
                self.mmproj_enabled = False

            mtppath = self.mtp_path()
            if mtppath.exists() and MTP_DRAFT_N_MAX > 0:
                cmd.extend([
                    "--model-draft", str(mtppath),
                    "--spec-type", "draft-mtp",
                    "--spec-draft-n-max", str(MTP_DRAFT_N_MAX),
                    "--spec-draft-p-min", str(MTP_DRAFT_P_MIN),
                ])
                self.mtp_enabled = True
            else:
                self.mtp_enabled = False

            self.launch_cmd = cmd
            self.n_ctx = target_ctx
            self.parallel = target_par
            self.proc = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
                start_new_session=True,
            )
            self.started_at_utc = datetime.now(timezone.utc).isoformat()
            self.last_used = time.time()

        # Tunggu /health sedia (max 180s)
        deadline = time.time() + 180.0
        while time.time() < deadline:
            if not self.is_alive():
                err_tail = ""
                if self.proc and self.proc.stderr:
                    try:
                        err_tail = self.proc.stderr.read()[-800:]
                    except Exception:
                        pass
                raise RuntimeError(f"llama-server berhenti awal: {err_tail}")
            try:
                r = httpx.get(f"{self.base_url}/health", timeout=2.0)
                if r.status_code == 200:
                    return
            except Exception:
                pass
            time.sleep(0.5)
        raise RuntimeError("Timeout menunggu llama-server /health sedia (180s)")

    def _stop_unlocked(self) -> bool:
        if self.proc is None:
            return False
        stopped = False
        try:
            pgid = os.getpgid(self.proc.pid)
            os.killpg(pgid, signal.SIGTERM)
            try:
                self.proc.wait(timeout=8.0)
            except subprocess.TimeoutExpired:
                os.killpg(pgid, signal.SIGKILL)
                self.proc.wait(timeout=4.0)
            stopped = True
        except Exception:
            try:
                self.proc.kill()
                stopped = True
            except Exception:
                pass
        self.proc = None
        self.started_at_utc = ""
        _force_linux_malloc_trim()
        return stopped

    def stop(self) -> bool:
        with self._lock:
            return self._stop_unlocked()

    def status(self) -> Dict[str, Any]:
        alive = self.is_alive()
        idle = round(max(0.0, time.time() - self.last_used), 1) if alive else 0.0
        return {
            "engine_id": "gemma4_e2b",
            "port": self.port,
            "alive": alive,
            "n_ctx": self.n_ctx,
            "parallel": self.parallel,
            "ctx_per_slot": self.n_ctx // max(1, self.parallel),
            "kv_type_k": KV_TYPE_K,
            "kv_type_v": KV_TYPE_V,
            "mmproj_enabled": self.mmproj_enabled,
            "mtp_enabled": self.mtp_enabled,
            "mtp_draft_n_max": MTP_DRAFT_N_MAX,
            "active_requests": self.active_requests,
            "idle_seconds": idle,
            "started_at_utc": self.started_at_utc,
        }


SERVER = ManagedLlamaGemma4()
LLM_SEM = threading.Semaphore(MAX_LLM_CONCURRENT)
VLM_SEM = threading.Semaphore(MAX_VLM_CONCURRENT)


def _background_supervisor() -> None:
    while True:
        time.sleep(30.0)
        if SERVER.is_alive() and SERVER.active_requests == 0:
            if (time.time() - SERVER.last_used) >= IDLE_UNLOAD_SECONDS:
                SERVER.stop()


# [PENANDA FUNGSI: IBXG4_04_SKEMA_DAN_HELPER_SAMPLING]
class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1)
    system_prompt: str = ""
    preset: str = "NT_BM_CLEAN"
    enable_thinking: Optional[bool] = None
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None
    top_p: Optional[float] = None
    top_k: Optional[int] = None
    min_p: Optional[float] = None
    presence_penalty: Optional[float] = None
    repeat_penalty: Optional[float] = None
    strip_think: bool = True
    stateless_reset: bool = True
    cache_prompt: Optional[bool] = None
    n_ctx: Optional[int] = None
    timeout_sec: float = 600.0
    json_mode: bool = False


class VlmRequest(ChatRequest):
    preset: str = "VLM_GENERAL"
    image_b64: str = ""
    image_url: str = ""
    max_dim: int = DEFAULT_VLM_MAX_DIM


def _resolve_cache_prompt(req: Dict[str, Any]) -> bool:
    if req.get("cache_prompt") is not None:
        return bool(req["cache_prompt"])
    return not bool(req.get("stateless_reset", True))


def _build_sampling(req: Dict[str, Any], default_preset: str) -> Tuple[Dict[str, Any], str, bool, bool]:
    preset_name = str(req.get("preset") or default_preset).strip().upper()
    if preset_name not in SAMPLING_PRESETS:
        preset_name = default_preset
    base = dict(SAMPLING_PRESETS[preset_name])

    enable_thinking = base["enable_thinking"] if req.get("enable_thinking") is None else bool(req["enable_thinking"])
    temp = float(base["temperature"] if req.get("temperature") is None else req["temperature"])
    top_p = float(base["top_p"] if req.get("top_p") is None else req["top_p"])
    top_k = int(base["top_k"] if req.get("top_k") is None else req["top_k"])
    min_p = float(base["min_p"] if req.get("min_p") is None else req["min_p"])
    pp = float(base["presence_penalty"] if req.get("presence_penalty") is None else req["presence_penalty"])
    rp = float(base["repeat_penalty"] if req.get("repeat_penalty") is None else req["repeat_penalty"])
    max_tokens = int(req.get("max_tokens") or DEFAULT_MAX_TOKENS)
    use_cache_prompt = _resolve_cache_prompt(req)

    params: Dict[str, Any] = {
        "max_tokens": max(1, min(16384, max_tokens)),
        "temperature": temp,
        "top_p": top_p,
        "top_k": top_k,
        "min_p": min_p,
        "presence_penalty": pp,
        "repeat_penalty": rp,
        "chat_template_kwargs": {"enable_thinking": enable_thinking},
        "cache_prompt": use_cache_prompt,
    }
    if req.get("json_mode"):
        params["response_format"] = {"type": "json_object"}
    return params, preset_name, enable_thinking, use_cache_prompt


def _run_inference(
    req: Dict[str, Any],
    messages: List[Dict[str, Any]],
    *,
    kind: str = "LLM",
    default_preset: str = "NT_BM_CLEAN",
    image_meta: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    sem = VLM_SEM if kind == "VLM" else LLM_SEM
    t_enter = time.perf_counter()
    with sem:
        queue_wait_sec = round(time.perf_counter() - t_enter, 3)
        SERVER.active_requests += 1
        try:
            SERVER.start(n_ctx=req.get("n_ctx") or DEFAULT_N_CTX)
            sampling, preset_name, enable_thinking, use_cache_prompt = _build_sampling(req, default_preset)
            payload: Dict[str, Any] = {
                "model": MODEL_ID,
                "messages": messages,
                "stream": False,
                **sampling,
            }
            timeout_s = float(req.get("timeout_sec") or 600.0)
            t0 = time.perf_counter()
            r = httpx.post(f"{SERVER.base_url}/v1/chat/completions", json=payload, timeout=timeout_s)
            infer_sec = round(time.perf_counter() - t0, 3)
            SERVER.last_used = time.time()

            if r.status_code != 200:
                raise HTTPException(status_code=502, detail=f"llama-server HTTP {r.status_code}: {r.text[:600]}")

            data = r.json()
            choice = (data.get("choices") or [{}])[0]
            msg = choice.get("message") or {}
            raw_content = str(msg.get("content") or "")
            raw_reasoning = str(msg.get("reasoning_content") or "")

            parsed_think, clean_text = split_thinking_text(raw_content)
            thinking_text = "\n\n".join(x for x in [raw_reasoning.strip(), parsed_think] if x)
            strip_think = bool(req.get("strip_think", True))
            final_text = clean_text if strip_think else raw_content

            usage = data.get("usage") or {}
            comp_tok = int(usage.get("completion_tokens") or 0)
            tps = round(comp_tok / infer_sec, 2) if infer_sec > 0 and comp_tok > 0 else 0.0

            out: Dict[str, Any] = {
                "ok": True,
                "mode": kind,
                "model": MODEL_ID,
                "preset": preset_name,
                "enable_thinking": enable_thinking,
                "text": final_text,
                "thinking_text": thinking_text,
                "finish_reason": choice.get("finish_reason"),
                "usage": usage,
                "sampling_applied": {
                    "temperature": sampling["temperature"],
                    "top_p": sampling["top_p"],
                    "top_k": sampling["top_k"],
                    "presence_penalty": sampling["presence_penalty"],
                    "repeat_penalty": sampling["repeat_penalty"],
                    "max_tokens": sampling["max_tokens"],
                    "stateless_reset": not use_cache_prompt,
                    "cache_prompt": use_cache_prompt,
                    "strip_think": strip_think,
                },
                "metrics": {
                    "queue_wait_sec": queue_wait_sec,
                    "infer_sec": infer_sec,
                    "tokens_per_sec": tps,
                    "n_ctx": SERVER.n_ctx,
                    "parallel": SERVER.parallel,
                    "mtp_enabled": SERVER.mtp_enabled,
                },
                "ram": get_ram_stats(),
                "error": None,
            }
            if image_meta is not None:
                out["image_meta"] = image_meta
            return out
        finally:
            SERVER.active_requests = max(0, SERVER.active_requests - 1)


# [PENANDA FUNGSI: IBXG4_05_APLIKASI_FASTAPI_DAN_ROUTE]
app = FastAPI(title="ibx-gemma4-e2b-gguf", version="1.0.0")


@app.on_event("startup")
def _on_startup() -> None:
    t = threading.Thread(target=_background_supervisor, daemon=True)
    t.start()


@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "ok": True,
        "engine": "ibx-gemma4-e2b-gguf",
        "mode": "multimodal_vlm_mtp",
        "llama_server_bin": str(LLAMA_SERVER_BIN),
        "llama_server_exists": LLAMA_SERVER_BIN.exists(),
        "model_path": str(SERVER.model_path()),
        "model_exists": SERVER.model_path().exists(),
        "mmproj_path": str(SERVER.mmproj_path()),
        "mmproj_exists": SERVER.mmproj_path().exists(),
        "mtp_path": str(SERVER.mtp_path()),
        "mtp_exists": SERVER.mtp_path().exists(),
        "defaults": {
            "n_ctx": DEFAULT_N_CTX,
            "max_tokens": DEFAULT_MAX_TOKENS,
            "parallel": PARALLEL_SLOTS,
            "max_llm_concurrent": MAX_LLM_CONCURRENT,
            "max_vlm_concurrent": MAX_VLM_CONCURRENT,
            "kv_type_k": KV_TYPE_K,
            "kv_type_v": KV_TYPE_V,
            "threads": THREADS,
            "mtp_draft_n_max": MTP_DRAFT_N_MAX,
            "vlm_format": "PNG_LOSSLESS",
            "vlm_allowed_px": list(ALLOWED_VLM_SIZES),
            "vlm_default_px": DEFAULT_VLM_MAX_DIM,
            "idle_unload_seconds": IDLE_UNLOAD_SECONDS,
            "stateless_reset": True,
            "cache_prompt_default": False,
            "strip_think_default": True,
        },
        "presets": list(SAMPLING_PRESETS.keys()),
        "ram": get_ram_stats(),
        "server": SERVER.status(),
    }


@app.post("/llm_chat")
def llm_chat(req: ChatRequest) -> Dict[str, Any]:
    messages: List[Dict[str, Any]] = []
    if req.system_prompt.strip():
        messages.append({"role": "system", "content": req.system_prompt.strip()})
    messages.append({"role": "user", "content": req.prompt})
    return _run_inference(req.model_dump(), messages, kind="LLM", default_preset="NT_BM_CLEAN")


@app.post("/vlm_chat")
def vlm_chat(req: VlmRequest) -> Dict[str, Any]:
    img_raw = (req.image_b64 or req.image_url or "").strip()
    if not img_raw:
        raise HTTPException(status_code=400, detail="image_b64 atau image_url diperlukan untuk /vlm_chat")
    data_uri, img_meta = _normalize_vlm_image_png_lossless(img_raw, max_dim=req.max_dim)

    # Susunan rasmi Gemma 4: letakkan imej sebelum teks
    messages: List[Dict[str, Any]] = []
    if req.system_prompt.strip():
        messages.append({"role": "system", "content": req.system_prompt.strip()})
    messages.append({
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": data_uri}},
            {"type": "text", "text": req.prompt},
        ],
    })
    return _run_inference(
        req.model_dump(),
        messages,
        kind="VLM",
        default_preset="VLM_GENERAL",
        image_meta=img_meta,
    )


@app.post("/unload")
def unload_all() -> Dict[str, Any]:
    stopped = SERVER.stop()
    return {
        "ok": True,
        "stopped": ["gemma4_e2b"] if stopped else [],
        "ram": get_ram_stats(),
    }


@app.get("/v1/models")
def openai_models() -> Dict[str, Any]:
    return {
        "object": "list",
        "data": [
            {
                "id": MODEL_ID,
                "object": "model",
                "owned_by": "ibx-gemma4-e2b-gguf",
            }
        ],
    }


@app.post("/v1/chat/completions")
def openai_chat_completions(body: Dict[str, Any]) -> Dict[str, Any]:
    messages = body.get("messages") or []
    if not isinstance(messages, list) or not messages:
        raise HTTPException(status_code=400, detail="messages tidak boleh kosong")

    has_image = any(
        isinstance(m.get("content"), list)
        and any(isinstance(part, dict) and part.get("type") == "image_url" for part in m["content"])
        for m in messages
        if isinstance(m, dict)
    )
    kind = "VLM" if has_image else "LLM"

    req_dict: Dict[str, Any] = {
        "preset": body.get("preset") or ("VLM_GENERAL" if has_image else "NT_BM_CLEAN"),
        "max_tokens": body.get("max_tokens"),
        "temperature": body.get("temperature"),
        "top_p": body.get("top_p"),
        "top_k": body.get("top_k"),
        "min_p": body.get("min_p"),
        "presence_penalty": body.get("presence_penalty"),
        "repeat_penalty": body.get("repeat_penalty"),
        "strip_think": body.get("strip_think", True),
        "stateless_reset": body.get("stateless_reset", True),
        "cache_prompt": body.get("cache_prompt"),
        "n_ctx": body.get("n_ctx"),
        "timeout_sec": body.get("timeout_sec", 600.0),
        "json_mode": isinstance(body.get("response_format"), dict)
        and body["response_format"].get("type") == "json_object",
    }
    ct_kwargs = body.get("chat_template_kwargs")
    if isinstance(ct_kwargs, dict) and "enable_thinking" in ct_kwargs:
        req_dict["enable_thinking"] = bool(ct_kwargs["enable_thinking"])
    elif "enable_thinking" in body:
        req_dict["enable_thinking"] = bool(body["enable_thinking"])

    res = _run_inference(req_dict, messages, kind=kind, default_preset=req_dict["preset"])
    return {
        "id": f"chatcmpl-ibxg4-{int(time.time() * 1000)}",
        "object": "chat.completions",
        "created": int(time.time()),
        "model": MODEL_ID,
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": res["text"],
                    "reasoning_content": res["thinking_text"] or None,
                },
                "finish_reason": res.get("finish_reason") or "stop",
            }
        ],
        "usage": res["usage"],
        "ibx_metrics": res["metrics"],
        "ibx_ram": res["ram"],
    }
