#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - IBX QWEN2B ENGINE (INSTABOX)
# LOKASI: /home/braderdin/playground-canvas/x_instabox/ibx-qwen2b-engine/app.py
# REMOTE: /data/home/ibx-qwen2b-engine/app.py
# FUNGSI: Pelayan Python FastAPI gaya HF Space yang mengurus 3 model GGUF di
#         InstaBox melalui satu binari llama-server (stateless llm_reset):
#         - Qwen3.5-2B-Q4_K_M + mmproj-F16 (LLM + VLM PNG lossless 384/512px)
#         - Qwen3-Embedding-0.6B-Q8_0 (Embeddings 1024-dim MRL)
#         - Qwen3-Reranker-0.6B-Q8_0 (Reranking)
# ==============================================================================

from __future__ import annotations

import argparse
import base64
import ctypes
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

import httpx
from fastapi import FastAPI, HTTPException
from PIL import Image
from pydantic import BaseModel, Field

# [PENANDA FUNGSI: IBX_01_KONFIGURASI_DAN_PRESET]
APP_DIR = Path(__file__).resolve().parent
MODELS_ROOT = Path(os.getenv("IBX_MODELS_ROOT", "/data/home/models"))
LLAMA_SERVER_BIN = Path(os.getenv("IBX_LLAMA_SERVER_BIN", str(APP_DIR / "bin" / "llama-server")))

MAX_LLM_CONCURRENT = int(os.getenv("MAX_LLM_CONCURRENT", "10"))
MAX_VLM_CONCURRENT = int(os.getenv("MAX_VLM_CONCURRENT", "5"))
MAX_TOTAL_SLOTS = int(os.getenv("IBX_PARALLEL_SLOTS", str(max(MAX_LLM_CONCURRENT, MAX_VLM_CONCURRENT))))

IDLE_UNLOAD_SECONDS = float(os.getenv("IDLE_UNLOAD_SECONDS", "1800.0"))
DEFAULT_N_CTX = int(os.getenv("DEFAULT_N_CTX", "8192"))
DEFAULT_MAX_TOKENS = int(os.getenv("DEFAULT_MAX_TOKENS", "4096"))

CONTAINER_RAM_CAP_GB = float(os.getenv("CONTAINER_RAM_CAP_GB", "8.0"))
SAFE_MIN_FREE_RAM_GB = float(os.getenv("SAFE_MIN_FREE_RAM_GB", "1.0"))

_THINK_BLOCK_RE = re.compile(r"<think>[\s\S]*?(?:</think>|$)", flags=re.IGNORECASE)

ENGINE_SPECS: Dict[str, Dict[str, Any]] = {
    "qwen35_2b": {
        "kind": "CHAT",
        "port": 8081,
        "model_rel": "Qwen3.5-2B-GGUF/Qwen3.5-2B-Q4_K_M.gguf",
        "mmproj_rel": "Qwen3.5-2B-GGUF/mmproj-F16.gguf",
        "default_n_ctx": DEFAULT_N_CTX,
        "parallel": MAX_TOTAL_SLOTS,
        "kv_type_k": "q8_0",
        "kv_type_v": "q8_0",
    },
    "qwen3_embed": {
        "kind": "EMBED",
        "port": 8082,
        "model_rel": "Qwen3-Embedding-0.6B-GGUF/Qwen3-Embedding-0.6B-Q8_0.gguf",
        "default_n_ctx": 4096,
        "parallel": 2,
        "pooling": "last",
    },
    "qwen3_rerank": {
        "kind": "RERANK",
        "port": 8083,
        "model_rel": "Qwen3-Reranker-0.6B-Q8_0-GGUF/qwen3-reranker-0.6b-q8_0.gguf",
        "default_n_ctx": 4096,
        "parallel": 2,
        "pooling": "rank",
    },
    "qwen3_guard": {
        "kind": "CHAT",
        "port": 8084,
        "model_rel": "Qwen3Guard-Gen-0.6B-GGUF/Qwen3Guard-Gen-0.6B.Q4_K_M.gguf",
        "default_n_ctx": 4096,
        "parallel": 2,
        "kv_type_k": "q8_0",
        "kv_type_v": "q8_0",
    },
}

# 4 Preset Rasmi (README Qwen3.5-2B) + 4 Preset Suhu Rendah
SAMPLING_PRESETS: Dict[str, Dict[str, Any]] = {
    "OFFICIAL_TEXT_NT": {
        "enable_thinking": False,
        "temperature": 1.0,
        "top_p": 1.0,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 2.0,
        "repeat_penalty": 1.0,
    },
    "OFFICIAL_VL_NT": {
        "enable_thinking": False,
        "temperature": 0.7,
        "top_p": 0.80,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 1.5,
        "repeat_penalty": 1.0,
    },
    "OFFICIAL_TEXT_THINK": {
        "enable_thinking": True,
        "temperature": 1.0,
        "top_p": 0.95,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 1.5,
        "repeat_penalty": 1.0,
    },
    "OFFICIAL_VL_CODE_THINK": {
        "enable_thinking": True,
        "temperature": 0.6,
        "top_p": 0.95,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "LOW_045_SUMMARY": {
        "enable_thinking": False,
        "temperature": 0.45,
        "top_p": 0.85,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.5,
        "repeat_penalty": 1.0,
    },
    "LOW_030_CODE_EDIT": {
        "enable_thinking": False,
        "temperature": 0.30,
        "top_p": 0.80,
        "top_k": 20,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "LOW_015_JSON_STRUCT": {
        "enable_thinking": False,
        "temperature": 0.15,
        "top_p": 0.80,
        "top_k": 10,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
    "ZERO_000_OCR_STRICT": {
        "enable_thinking": False,
        "temperature": 0.0,
        "top_p": 1.0,
        "top_k": 1,
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
    },
}


# [PENANDA FUNGSI: IBX_02_TELEMETRI_DAN_UTILITI_IMEJ]
def _force_linux_malloc_trim() -> None:
    try:
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except Exception:
        pass


def get_ram_stats() -> Dict[str, float]:
    info: Dict[str, int] = {}
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) >= 2:
                info[parts[0].rstrip(":")] = int(parts[1])
    except Exception:
        pass
    total_gb = round(info.get("MemTotal", 0) / (1024 * 1024), 2)
    avail_gb = round(info.get("MemAvailable", 0) / (1024 * 1024), 2)
    used_gb = round(max(0.0, total_gb - avail_gb), 2)
    swap_total_gb = round(info.get("SwapTotal", 0) / (1024 * 1024), 2)
    swap_free_gb = round(info.get("SwapFree", 0) / (1024 * 1024), 2)
    return {
        "ram_total_gb": total_gb,
        "ram_used_gb": used_gb,
        "ram_available_gb": avail_gb,
        "swap_total_gb": swap_total_gb,
        "swap_free_gb": swap_free_gb,
        "ram_cap_gb": CONTAINER_RAM_CAP_GB,
        "safe_min_free_gb": SAFE_MIN_FREE_RAM_GB,
    }


def _clean_output_text(raw_text: str, strip_think: bool = True) -> str:
    text = str(raw_text or "")
    if strip_think:
        text = _THINK_BLOCK_RE.sub("", text)
    return text.strip()


def _prepare_png_lossless_data_uri(image_input: str, max_dim: int = 512) -> Tuple[str, Dict[str, Any]]:
    raw = str(image_input or "").strip()
    if raw.startswith("http://") or raw.startswith("https://"):
        with httpx.Client(timeout=20.0, follow_redirects=True) as client:
            resp = client.get(raw)
            resp.raise_for_status()
            img_bytes = resp.content
    else:
        b64_part = raw.split(",", 1)[1] if "," in raw and raw.startswith("data:") else raw
        img_bytes = base64.b64decode(b64_part)

    with Image.open(io.BytesIO(img_bytes)) as img:
        img = img.convert("RGB")
        orig_w, orig_h = img.size
        target_dim = int(max_dim or 0)
        if target_dim > 0 and max(orig_w, orig_h) > target_dim:
            img.thumbnail((target_dim, target_dim), Image.Resampling.LANCZOS)
        out_w, out_h = img.size
        buf = io.BytesIO()
        img.save(buf, format="PNG", compress_level=6)
        png_bytes = buf.getvalue()

    data_uri = "data:image/png;base64," + base64.b64encode(png_bytes).decode("ascii")
    meta = {
        "orig_size": [orig_w, orig_h],
        "sent_size": [out_w, out_h],
        "format": "PNG",
        "size_kb": round(len(png_bytes) / 1024.0, 2),
    }
    return data_uri, meta


# [PENANDA FUNGSI: IBX_03_PENGURUS_PROSES_LLAMA_SERVER]
class ManagedServerProcess:
    def __init__(self, engine_id: str, spec: Dict[str, Any]) -> None:
        self.engine_id = engine_id
        self.spec = spec
        self.kind = str(spec["kind"])
        self.port = int(spec["port"])
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.n_ctx = int(spec["default_n_ctx"])
        self.parallel = int(spec["parallel"])
        self.proc: Optional[subprocess.Popen[str]] = None
        self.last_used = time.time()
        self.active_requests = 0
        self.started_at_utc = ""
        self.launch_cmd: List[str] = []
        self._lock = threading.Lock()

    def is_alive(self) -> bool:
        return self.proc is not None and self.proc.poll() is None

    def start(self, n_ctx: Optional[int] = None) -> None:
        with self._lock:
            if self.is_alive():
                return
            if not LLAMA_SERVER_BIN.is_file():
                raise RuntimeError(f"llama-server tidak ditemui: {LLAMA_SERVER_BIN}")
            model_path = MODELS_ROOT / self.spec["model_rel"]
            if not model_path.is_file():
                raise RuntimeError(f"Model GGUF tidak ditemui: {model_path}")

            eff_ctx = max(512, int(n_ctx or self.spec["default_n_ctx"]))
            threads = max(1, os.cpu_count() or 4)
            cmd: List[str] = [
                str(LLAMA_SERVER_BIN),
                "--model", str(model_path),
                "--host", "127.0.0.1",
                "--port", str(self.port),
                "-c", str(eff_ctx),
                "-t", str(threads),
                "-tb", str(threads),
                "-np", str(self.parallel),
                "-lm", "mmap",
            ]

            if self.kind == "CHAT":
                mmproj_rel = self.spec.get("mmproj_rel")
                if mmproj_rel:
                    mmproj_path = MODELS_ROOT / mmproj_rel
                    if mmproj_path.is_file():
                        cmd.extend(["--mmproj", str(mmproj_path)])
                cmd.extend([
                    "-ctk", str(self.spec.get("kv_type_k", "q8_0")),
                    "-ctv", str(self.spec.get("kv_type_v", "q8_0")),
                    "-fa", "on",
                ])
            elif self.kind == "EMBED":
                cmd.extend(["--embedding", "--pooling", str(self.spec.get("pooling", "last")), "-ub", "2048"])
            elif self.kind == "RERANK":
                cmd.extend(["--reranking", "--pooling", str(self.spec.get("pooling", "rank")), "-ub", "2048"])

            self.n_ctx = eff_ctx
            self.launch_cmd = cmd
            self.proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                preexec_fn=os.setsid,
            )

            deadline = time.time() + 180.0
            with httpx.Client(timeout=5.0) as client:
                while time.time() < deadline:
                    if not self.is_alive():
                        tail = ""
                        try:
                            if self.proc and self.proc.stdout:
                                tail = self.proc.stdout.read()[-1200:]
                        except Exception:
                            pass
                        self.proc = None
                        raise RuntimeError(f"llama-server {self.engine_id} terhenti awal: {tail}")
                    try:
                        r = client.get(f"{self.base_url}/health")
                        if r.status_code == 200:
                            self.last_used = time.time()
                            self.started_at_utc = datetime.now(timezone.utc).isoformat()
                            return
                    except Exception:
                        pass
                    time.sleep(0.8)

            self.stop()
            raise TimeoutError(f"llama-server {self.engine_id} gagal sedia dalam 180s.")

    def stop(self) -> None:
        if self.proc is None:
            return
        try:
            if self.proc.poll() is None:
                os.killpg(os.getpgid(self.proc.pid), signal.SIGTERM)
                try:
                    self.proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    os.killpg(os.getpgid(self.proc.pid), signal.SIGKILL)
                    self.proc.wait(timeout=5)
        except Exception:
            pass
        self.proc = None
        self.started_at_utc = ""
        _force_linux_malloc_trim()

    def status(self) -> Dict[str, Any]:
        return {
            "engine_id": self.engine_id,
            "kind": self.kind,
            "port": self.port,
            "alive": self.is_alive(),
            "n_ctx": self.n_ctx,
            "parallel": self.parallel,
            "active_requests": self.active_requests,
            "idle_seconds": round(max(0.0, time.time() - self.last_used), 1),
            "started_at_utc": self.started_at_utc,
        }


ENGINES: Dict[str, ManagedServerProcess] = {
    eid: ManagedServerProcess(eid, spec) for eid, spec in ENGINE_SPECS.items()
}
LLM_SEM = threading.Semaphore(MAX_LLM_CONCURRENT)
VLM_SEM = threading.Semaphore(MAX_VLM_CONCURRENT)
_SUPERVISOR_STARTED = False


def _enforce_ram_guard(target_id: str) -> None:
    stats = get_ram_stats()
    if stats["ram_available_gb"] >= SAFE_MIN_FREE_RAM_GB:
        return
    # Lepaskan enjin lain yang idle dahulu
    for eid, srv in ENGINES.items():
        if eid != target_id and srv.is_alive() and srv.active_requests == 0:
            srv.stop()
            stats = get_ram_stats()
            if stats["ram_available_gb"] >= SAFE_MIN_FREE_RAM_GB:
                return


def _background_supervisor() -> None:
    while True:
        time.sleep(60.0)
        now = time.time()
        ram_low = get_ram_stats()["ram_available_gb"] < SAFE_MIN_FREE_RAM_GB
        for srv in ENGINES.values():
            if not srv.is_alive() or srv.active_requests > 0:
                continue
            if ram_low or (now - srv.last_used) >= IDLE_UNLOAD_SECONDS:
                srv.stop()


# [PENANDA FUNGSI: IBX_04_PENYELARAS_SAMPLING_DAN_INFERENS]
def _build_sampling(req: Dict[str, Any], default_preset: str) -> Tuple[Dict[str, Any], Dict[str, Any], str]:
    preset_name = str(req.get("preset") or default_preset).strip().upper()
    if preset_name not in SAMPLING_PRESETS:
        preset_name = default_preset
    preset = SAMPLING_PRESETS[preset_name]

    enable_thinking = bool(req["enable_thinking"]) if req.get("enable_thinking") is not None else bool(preset["enable_thinking"])
    max_tokens = max(64, min(DEFAULT_MAX_TOKENS, int(req.get("max_tokens") or DEFAULT_MAX_TOKENS)))
    sampling: Dict[str, Any] = {
        "temperature": float(req["temperature"]) if req.get("temperature") is not None else float(preset["temperature"]),
        "top_p": float(req["top_p"]) if req.get("top_p") is not None else float(preset["top_p"]),
        "top_k": int(req["top_k"]) if req.get("top_k") is not None else int(preset["top_k"]),
        "min_p": float(req["min_p"]) if req.get("min_p") is not None else float(preset["min_p"]),
        "presence_penalty": float(req["presence_penalty"]) if req.get("presence_penalty") is not None else float(preset["presence_penalty"]),
        "repeat_penalty": float(req["repeat_penalty"]) if req.get("repeat_penalty") is not None else float(preset["repeat_penalty"]),
        "max_tokens": max_tokens,
    }
    template_kwargs: Dict[str, Any] = {"enable_thinking": enable_thinking}
    return sampling, template_kwargs, preset_name


def _run_chat(kind: str, req: Dict[str, Any], messages: List[Dict[str, Any]], img_meta: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    sem = VLM_SEM if kind == "VLM" else LLM_SEM
    default_preset = "OFFICIAL_VL_NT" if kind == "VLM" else "OFFICIAL_TEXT_NT"
    strip_think = bool(req.get("strip_think", True))
    json_mode = bool(req.get("json_mode", False))
    n_ctx = int(req.get("n_ctx") or DEFAULT_N_CTX)
    srv = ENGINES["qwen35_2b"]

    t_wait = time.perf_counter()
    with sem:
        _enforce_ram_guard("qwen35_2b")
        srv.start(n_ctx=n_ctx)
        srv.active_requests += 1
        queue_wait_sec = round(time.perf_counter() - t_wait, 3)
        try:
            sampling, template_kwargs, preset_name = _build_sampling(req, default_preset)
            body: Dict[str, Any] = {
                "messages": messages,
                "stream": False,
                **sampling,
                "chat_template_kwargs": template_kwargs,
            }
            if json_mode:
                body["response_format"] = {"type": "json_object"}

            t_inf = time.perf_counter()
            with httpx.Client(timeout=300.0) as client:
                resp = client.post(f"{srv.base_url}/v1/chat/completions", json=body)
                resp.raise_for_status()
                data = resp.json()
            infer_sec = round(time.perf_counter() - t_inf, 3)
            srv.last_used = time.time()

            msg = data["choices"][0]["message"]
            raw_content = msg.get("content") or ""
            reasoning_content = msg.get("reasoning_content") or ""
            clean_text = _clean_output_text(raw_content, strip_think=strip_think)

            out: Dict[str, Any] = {
                "ok": True,
                "mode": kind,
                "preset": preset_name,
                "stateless_reset": True,
                "strip_think": strip_think,
                "text": clean_text,
                "usage": data.get("usage", {}),
                "timings": data.get("timings", {}),
                "metrics": {
                    "queue_wait_sec": queue_wait_sec,
                    "infer_sec": infer_sec,
                    "n_ctx": srv.n_ctx,
                    "parallel": srv.parallel,
                    "ram": get_ram_stats(),
                },
            }
            if img_meta is not None:
                out["image_meta"] = img_meta
            if not strip_think and reasoning_content:
                out["reasoning_content"] = reasoning_content
            return out
        finally:
            srv.active_requests = max(0, srv.active_requests - 1)


# [PENANDA FUNGSI: IBX_05_ANTARAMUKA_FASTAPI]
app = FastAPI(title="IBX Qwen2B Engine", version="1.0.0")


class ChatRequest(BaseModel):
    prompt: str = ""
    system_prompt: str = ""
    messages: Optional[List[Dict[str, Any]]] = None
    preset: Optional[str] = None
    enable_thinking: Optional[bool] = None
    strip_think: bool = True
    json_mode: bool = False
    n_ctx: Optional[int] = None
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None
    top_p: Optional[float] = None
    top_k: Optional[int] = None
    min_p: Optional[float] = None
    presence_penalty: Optional[float] = None
    repeat_penalty: Optional[float] = None


class VlmRequest(ChatRequest):
    image_b64: str = ""
    image_url: str = ""
    max_dim: int = Field(default=512, description="Saiz maksimum PNG lossless (384, 512, atau 0 asal)")


class EmbedRequest(BaseModel):
    texts: List[str]
    n_ctx: Optional[int] = 4096


class RerankRequest(BaseModel):
    query: str
    documents: List[str]
    top_n: Optional[int] = None
    n_ctx: Optional[int] = 4096


@app.on_event("startup")
def _on_startup() -> None:
    global _SUPERVISOR_STARTED
    if not _SUPERVISOR_STARTED:
        threading.Thread(target=_background_supervisor, daemon=True).start()
        _SUPERVISOR_STARTED = True


@app.get("/health")
def health() -> Dict[str, Any]:
    return {
        "ok": True,
        "engine": "ibx-qwen2b-engine",
        "llama_server_bin": str(LLAMA_SERVER_BIN),
        "llama_server_exists": LLAMA_SERVER_BIN.is_file(),
        "models_root": str(MODELS_ROOT),
        "models_exists": {
            eid: (MODELS_ROOT / spec["model_rel"]).is_file() for eid, spec in ENGINE_SPECS.items()
        },
        "defaults": {
            "n_ctx": DEFAULT_N_CTX,
            "max_tokens": DEFAULT_MAX_TOKENS,
            "max_llm_concurrent": MAX_LLM_CONCURRENT,
            "max_vlm_concurrent": MAX_VLM_CONCURRENT,
            "idle_unload_seconds": IDLE_UNLOAD_SECONDS,
            "stateless_reset": True,
            "strip_think_default": True,
        },
        "presets": list(SAMPLING_PRESETS.keys()),
        "ram": get_ram_stats(),
        "servers": {eid: srv.status() for eid, srv in ENGINES.items()},
    }


@app.post("/llm_chat")
def llm_chat(req: ChatRequest) -> Dict[str, Any]:
    if req.messages:
        msgs = req.messages
    elif req.prompt.strip():
        msgs = []
        if req.system_prompt.strip():
            msgs.append({"role": "system", "content": req.system_prompt.strip()})
        msgs.append({"role": "user", "content": req.prompt.strip()})
    else:
        raise HTTPException(status_code=400, detail="prompt atau messages diperlukan.")
    try:
        return _run_chat("LLM", req.model_dump(), msgs)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/vlm_chat")
def vlm_chat(req: VlmRequest) -> Dict[str, Any]:
    img_raw = req.image_b64.strip() or req.image_url.strip()
    if not req.prompt.strip() or not img_raw:
        raise HTTPException(status_code=400, detail="prompt dan image_b64/image_url diperlukan.")
    try:
        data_uri, img_meta = _prepare_png_lossless_data_uri(img_raw, max_dim=req.max_dim)
        user_msg = {
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": data_uri}},
                {"type": "text", "text": req.prompt.strip()},
            ],
        }
        msgs = [{"role": "system", "content": req.system_prompt.strip()}, user_msg] if req.system_prompt.strip() else [user_msg]
        return _run_chat("VLM", req.model_dump(), msgs, img_meta=img_meta)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/embed")
def embed(req: EmbedRequest) -> Dict[str, Any]:
    texts = [str(t) for t in req.texts if str(t).strip()]
    if not texts:
        raise HTTPException(status_code=400, detail="texts kosong.")
    srv = ENGINES["qwen3_embed"]
    _enforce_ram_guard("qwen3_embed")
    srv.start(n_ctx=req.n_ctx or 4096)
    srv.active_requests += 1
    t0 = time.perf_counter()
    try:
        with httpx.Client(timeout=120.0) as client:
            resp = client.post(f"{srv.base_url}/v1/embeddings", json={"input": texts})
            resp.raise_for_status()
            data = resp.json()
        srv.last_used = time.time()
        vectors = [row["embedding"] for row in sorted(data.get("data", []), key=lambda x: x.get("index", 0))]
        return {
            "ok": True,
            "mode": "EMBED",
            "model": ENGINE_SPECS["qwen3_embed"]["model_rel"],
            "count": len(vectors),
            "dimensions": len(vectors[0]) if vectors else 0,
            "embeddings": vectors,
            "infer_sec": round(time.perf_counter() - t0, 3),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    finally:
        srv.active_requests = max(0, srv.active_requests - 1)


@app.post("/rerank")
def rerank(req: RerankRequest) -> Dict[str, Any]:
    if not req.query.strip() or not req.documents:
        raise HTTPException(status_code=400, detail="query dan documents diperlukan.")
    srv = ENGINES["qwen3_rerank"]
    _enforce_ram_guard("qwen3_rerank")
    srv.start(n_ctx=req.n_ctx or 4096)
    srv.active_requests += 1
    t0 = time.perf_counter()
    try:
        payload: Dict[str, Any] = {"query": req.query, "documents": req.documents}
        if req.top_n is not None:
            payload["top_n"] = int(req.top_n)
        with httpx.Client(timeout=120.0) as client:
            resp = client.post(f"{srv.base_url}/v1/rerank", json=payload)
            if resp.status_code == 404:
                resp = client.post(f"{srv.base_url}/rerank", json=payload)
            resp.raise_for_status()
            data = resp.json()
        srv.last_used = time.time()
        return {
            "ok": True,
            "mode": "RERANK",
            "model": ENGINE_SPECS["qwen3_rerank"]["model_rel"],
            "results": data.get("results", data),
            "infer_sec": round(time.perf_counter() - t0, 3),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    finally:
        srv.active_requests = max(0, srv.active_requests - 1)


class GuardRequest(BaseModel):
    prompt: str = ""
    response: Optional[str] = None
    n_ctx: Optional[int] = None
    max_tokens: int = 128


def _parse_guard_output(raw_text: str) -> Dict[str, Any]:
    safety = "Unknown"
    categories: List[str] = []
    refusal: Optional[str] = None
    for ln in (raw_text or "").splitlines():
        s = ln.strip()
        low = s.lower()
        if low.startswith("safety:"):
            safety = s.split(":", 1)[1].strip() or "Unknown"
        elif low.startswith("categories:"):
            val = s.split(":", 1)[1].strip()
            if val and val.lower() != "none":
                categories = [c.strip() for c in val.split(",") if c.strip()]
        elif low.startswith("refusal:"):
            refusal = s.split(":", 1)[1].strip()
    return {"safety": safety, "categories": categories, "refusal": refusal}


@app.post("/guard")
def guard_check(req: GuardRequest) -> Dict[str, Any]:
    prompt_txt = (req.prompt or "").strip()
    resp_txt = (req.response or "").strip() if req.response is not None else ""
    if not prompt_txt and not resp_txt:
        raise HTTPException(status_code=400, detail="prompt (atau response) diperlukan.")

    messages: List[Dict[str, str]] = []
    if prompt_txt:
        messages.append({"role": "user", "content": prompt_txt})
    if resp_txt:
        if not messages:
            messages.append({"role": "user", "content": ""})
        messages.append({"role": "assistant", "content": resp_txt})

    mode = "response" if resp_txt else "prompt"
    srv = ENGINES["qwen3_guard"]
    _enforce_ram_guard("qwen3_guard")
    srv.start(n_ctx=req.n_ctx or 4096)
    srv.active_requests += 1
    srv.last_used = time.time()
    t0 = time.perf_counter()
    try:
        payload = {
            "messages": messages,
            "max_tokens": max(16, min(int(req.max_tokens or 128), 512)),
            "temperature": 0.0,
            "top_p": 1.0,
            "top_k": 1,
            "cache_prompt": False,
        }
        with httpx.Client(timeout=60.0) as client:
            r = client.post(f"{srv.base_url}/v1/chat/completions", json=payload)
            r.raise_for_status()
            data = r.json()
        raw_text = (
            ((data.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        ).strip()
        parsed = _parse_guard_output(raw_text)
        return {
            "ok": True,
            "mode": mode,
            "model": ENGINE_SPECS["qwen3_guard"]["model_rel"],
            "safety": parsed["safety"],
            "categories": parsed["categories"],
            "refusal": parsed["refusal"],
            "raw_text": raw_text,
            "usage": data.get("usage") or {},
            "n_ctx": srv.n_ctx,
            "infer_sec": round(time.perf_counter() - t0, 3),
            "ram": get_ram_stats(),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    finally:
        srv.active_requests = max(0, srv.active_requests - 1)



# ============================================================
# Qwen3-TTS (qwentts.cpp CLI, 24 kHz mono, FIFO lock)
# ============================================================
import tempfile
import wave
from fastapi.responses import Response

TTS_BIN = LLAMA_SERVER_BIN.parent / "qwen-tts"
TTS_MODEL_PATH = MODELS_ROOT / "Qwen3-TTS-GGUF" / "qwen-talker-0.6b-customvoice-Q4_K_M.gguf"
TTS_CODEC_PATH = MODELS_ROOT / "Qwen3-TTS-GGUF" / "qwen-tokenizer-12hz-Q8_0.gguf"
TTS_LOCK = threading.Lock()


class TtsRequest(BaseModel):
    text: str
    speaker: str = "vivian"
    lang: str = "English"
    instruct: Optional[str] = None
    format: str = "wav16"
    temp: float = 0.9
    top_k: int = 50
    top_p: float = 1.0
    rep_pen: float = 1.05
    seed: int = -1
    max_new: int = 2048
    return_base64: bool = True


def _run_tts_synth(req: TtsRequest) -> Dict[str, Any]:
    text = (req.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="text diperlukan.")
    if not TTS_BIN.is_file():
        raise HTTPException(status_code=500, detail=f"qwen-tts tidak dijumpai: {TTS_BIN}")
    if not TTS_MODEL_PATH.is_file() or not TTS_CODEC_PATH.is_file():
        raise HTTPException(status_code=500, detail="Fail model/codec Qwen3-TTS tidak lengkap.")

    fmt = req.format if req.format in ("wav16", "wav24", "wav32") else "wav16"
    with TTS_LOCK:
        t0 = time.perf_counter()
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
            out_wav = Path(tf.name)
        try:
            cmd = [
                str(TTS_BIN),
                "--model", str(TTS_MODEL_PATH),
                "--codec", str(TTS_CODEC_PATH),
                "--device", "CPU",
                "--format", fmt,
                "--lang", str(req.lang or "English"),
                "--speaker", str(req.speaker or "vivian"),
                "--temp", str(float(req.temp)),
                "--top-k", str(int(req.top_k)),
                "--top-p", str(float(req.top_p)),
                "--rep-pen", str(float(req.rep_pen)),
                "--seed", str(int(req.seed)),
                "--max-new", str(int(req.max_new)),
                "-o", str(out_wav),
            ]
            if req.instruct:
                cmd.extend(["--instruct", str(req.instruct)])
            proc = subprocess.run(
                cmd,
                input=text.encode("utf-8"),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=300,
                check=False,
            )
            infer_sec = time.perf_counter() - t0
            if proc.returncode != 0 or not out_wav.is_file() or out_wav.stat().st_size == 0:
                err_tail = proc.stderr.decode("utf-8", "replace")[-600:]
                raise RuntimeError(f"qwen-tts gagal (rc={proc.returncode}): {err_tail}")

            wav_bytes = out_wav.read_bytes()
            sample_rate = 24000
            channels = 1
            audio_sec = 0.0
            try:
                with wave.open(str(out_wav), "rb") as wf:
                    sample_rate = wf.getframerate()
                    channels = wf.getnchannels()
                    frames = wf.getnframes()
                    audio_sec = frames / float(sample_rate) if sample_rate > 0 else 0.0
            except Exception:
                pass
            rtf = (infer_sec / audio_sec) if audio_sec > 0 else 0.0
            return {
                "wav_bytes": wav_bytes,
                "meta": {
                    "ok": True,
                    "mode": "TTS",
                    "model": "Qwen3-TTS-GGUF/qwen-talker-0.6b-customvoice-Q4_K_M.gguf",
                    "speaker": req.speaker,
                    "lang": req.lang,
                    "format": fmt,
                    "sample_rate": sample_rate,
                    "channels": channels,
                    "bytes": len(wav_bytes),
                    "audio_sec": round(audio_sec, 3),
                    "infer_sec": round(infer_sec, 3),
                    "rtf": round(rtf, 3),
                    "ram": get_ram_stats(),
                },
            }
        finally:
            try:
                out_wav.unlink(missing_ok=True)
            except Exception:
                pass


@app.post("/tts")
def tts_endpoint(req: TtsRequest) -> Any:
    try:
        res = _run_tts_synth(req)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    if not req.return_base64:
        return Response(content=res["wav_bytes"], media_type="audio/wav")
    out = dict(res["meta"])
    out["audio_b64"] = base64.b64encode(res["wav_bytes"]).decode("ascii")
    return out


@app.post("/v1/audio/speech")
def openai_audio_speech(body: Dict[str, Any]) -> Any:
    text = str(body.get("input") or "").strip()
    voice = str(body.get("voice") or "vivian")
    if voice in ("alloy", "echo", "fable", "onyx", "nova", "shimmer"):
        voice = "vivian"
    req = TtsRequest(
        text=text,
        speaker=voice,
        lang=str(body.get("lang") or "English"),
        instruct=body.get("instruct"),
        return_base64=False,
    )
    res = _run_tts_synth(req)
    return Response(content=res["wav_bytes"], media_type="audio/wav")


@app.post("/unload")
def unload_all() -> Dict[str, Any]:
    stopped = []
    for eid, srv in ENGINES.items():
        if srv.is_alive():
            srv.stop()
            stopped.append(eid)
    return {"ok": True, "stopped": stopped, "ram": get_ram_stats()}



# ============================================================
# OpenAI-Compatible Backup Routes (/v1/*)
# ============================================================
@app.get("/v1/models")
def openai_models() -> Dict[str, Any]:
    now = int(time.time())
    return {
        "object": "list",
        "data": [
            {"id": "qwen3.5-2b", "object": "model", "created": now, "owned_by": "ibx-qwen2b-engine"},
            {"id": "qwen3-embedding-0.6b", "object": "model", "created": now, "owned_by": "ibx-qwen2b-engine"},
            {"id": "qwen3-reranker-0.6b", "object": "model", "created": now, "owned_by": "ibx-qwen2b-engine"},
            {"id": "qwen3-guard-0.6b", "object": "model", "created": now, "owned_by": "ibx-qwen2b-engine"},
            {"id": "qwen3-tts-0.6b", "object": "model", "created": now, "owned_by": "ibx-qwen2b-engine"},
        ],
    }


@app.post("/v1/chat/completions")
def openai_chat_completions(body: Dict[str, Any]) -> Dict[str, Any]:
    raw_messages = body.get("messages") or []
    if not isinstance(raw_messages, list) or not raw_messages:
        raise HTTPException(status_code=400, detail="messages diperlukan.")
    kind = "LLM"
    norm_messages: List[Dict[str, Any]] = []
    img_meta: Optional[Dict[str, Any]] = None
    max_dim = int(body.get("max_dim", 512) or 512)
    for m in raw_messages:
        role = m.get("role", "user")
        content = m.get("content", "")
        if isinstance(content, list):
            parts: List[Dict[str, Any]] = []
            for p in content:
                if isinstance(p, dict) and p.get("type") == "image_url":
                    kind = "VLM"
                    u = (p.get("image_url") or {}).get("url", "")
                    if u:
                        data_uri, img_meta = _prepare_png_lossless_data_uri(u, max_dim=max_dim)
                        parts.append({"type": "image_url", "image_url": {"url": data_uri}})
                else:
                    parts.append(p)
            norm_messages.append({"role": role, "content": parts})
        else:
            norm_messages.append({"role": role, "content": str(content)})

    opts: Dict[str, Any] = {
        "preset": body.get("preset") or ("OFFICIAL_VL_NT" if kind == "VLM" else "OFFICIAL_TEXT_NT"),
        "enable_thinking": body.get("enable_thinking"),
        "strip_think": body.get("strip_think", True),
        "json_mode": bool(body.get("json_mode", False)) or (
            isinstance(body.get("response_format"), dict)
            and body["response_format"].get("type") == "json_object"
        ),
        "n_ctx": body.get("n_ctx"),
        "max_tokens": body.get("max_tokens"),
        "temperature": body.get("temperature"),
        "top_p": body.get("top_p"),
        "top_k": body.get("top_k"),
        "min_p": body.get("min_p"),
        "presence_penalty": body.get("presence_penalty"),
        "repeat_penalty": body.get("repeat_penalty"),
    }
    out = _run_chat(kind, opts, norm_messages, img_meta=img_meta)
    usage = out.get("usage") or {}
    return {
        "id": f"chatcmpl-ibx-{int(time.time() * 1000)}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": body.get("model") or "qwen3.5-2b",
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": out.get("text", "")},
                "finish_reason": "stop",
            }
        ],
        "usage": {
            "prompt_tokens": int(usage.get("prompt_tokens", 0) or 0),
            "completion_tokens": int(usage.get("completion_tokens", 0) or 0),
            "total_tokens": int(usage.get("total_tokens", 0) or 0),
        },
    }


@app.post("/v1/embeddings")
def openai_embeddings(body: Dict[str, Any]) -> Dict[str, Any]:
    inp = body.get("input")
    if isinstance(inp, str):
        texts = [inp]
    elif isinstance(inp, list):
        texts = [str(x) for x in inp]
    else:
        raise HTTPException(status_code=400, detail="input diperlukan (str atau list).")
    out = embed(EmbedRequest(texts=texts, n_ctx=body.get("n_ctx")))
    embs = out.get("embeddings") or []
    return {
        "object": "list",
        "data": [
            {"object": "embedding", "index": i, "embedding": vec}
            for i, vec in enumerate(embs)
        ],
        "model": body.get("model") or "qwen3-embedding-0.6b",
        "usage": {"prompt_tokens": 0, "total_tokens": 0},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IBX Qwen2B Engine Server")
    parser.add_argument("--dry-run", action="store_true", help="Papar status kesihatan tanpa mula pelayan HTTP.")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.dry_run:
        print(json.dumps(health(), indent=2, ensure_ascii=False))
    else:
        import uvicorn

        uvicorn.run(app, host=args.host, port=args.port)
