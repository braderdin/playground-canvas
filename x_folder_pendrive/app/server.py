import asyncio
import atexit
import base64
import json
import os
import platform
import re
import signal
import sqlite3
import subprocess
import sys
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import httpx
import psutil
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.security_gate import (
    detect_hardware_identity,
    is_gguf_locked,
    lock_gguf_header,
    unlock_gguf_header_inplace,
    verify_or_activate_pendrive,
)

APP_DIR = ROOT_DIR / "app"
WEBUI_DIR = APP_DIR / "webui"
LOGS_DIR = ROOT_DIR / "logs_db"
LOGS_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = LOGS_DIR / "pocket_history.sqlite"
PRESETS = json.loads((APP_DIR / "presets.json").read_text(encoding="utf-8"))

LLAMA_PORT = int(os.environ.get("LLAMA_INTERNAL_PORT", "18081"))
WEBUI_PORT = int(os.environ.get("POCKET_WEBUI_PORT", "18080"))
LLAMA_BASE_URL = f"http://127.0.0.1:{LLAMA_PORT}"

THOUGHT_BLOCK_RE = re.compile(r"<\|channel>thought\n(.*?)<channel\|>", re.DOTALL)


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS chat_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                model_name TEXT,
                prompt_text TEXT,
                thought_text TEXT,
                answer_text TEXT,
                tokens_per_sec REAL,
                elapsed_sec REAL
            )
            """
        )
        conn.commit()


def detect_compute_hardware() -> Dict[str, Any]:
    mem = psutil.virtual_memory()
    total_ram_gb = round(mem.total / (1024 ** 3), 2)
    avail_ram_gb = round(mem.available / (1024 ** 3), 2)

    phys_cores = psutil.cpu_count(logical=False) or 2
    logical_threads = psutil.cpu_count(logical=True) or phys_cores

    cpu_name = platform.processor() or "Unknown CPU"
    if os.name != "nt" and Path("/proc/cpuinfo").exists():
        for line in Path("/proc/cpuinfo").read_text(errors="ignore").splitlines():
            if line.lower().startswith("model name"):
                cpu_name = line.split(":", 1)[1].strip()
                break
    elif os.name == "nt":
        try:
            r = subprocess.run(
                ["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_Processor).Name"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if r.stdout.strip():
                cpu_name = r.stdout.strip().splitlines()[0]
        except Exception:
            pass

    gpu_name = "Tiada GPU Khusus (CPU AVX2 Mode)"
    has_gpu = False
    try:
        nv = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            timeout=4,
        )
        if nv.returncode == 0 and nv.stdout.strip():
            gpu_name = f"NVIDIA {nv.stdout.strip().splitlines()[0]}"
            has_gpu = True
    except Exception:
        pass

    if not has_gpu and os.name == "nt":
        try:
            ps_gpu = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-CimInstance Win32_VideoController | Select-Object -First 1).Name",
                ],
                capture_output=True,
                text=True,
                timeout=5,
            )
            g = ps_gpu.stdout.strip()
            if g and "microsoft basic" not in g.lower():
                gpu_name = f"{g} (Vulkan Ready)"
                has_gpu = True
        except Exception:
            pass

    # Padankan ke profil RAM terdekat (8, 12, 16, 24, 32)
    tiers = [8, 12, 16, 24, 32]
    recommended_tier = min(tiers, key=lambda t: abs(t - total_ram_gb))
    if total_ram_gb < 10:
        recommended_tier = 8

    return {
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "cpu_name": cpu_name,
        "physical_cores": phys_cores,
        "logical_threads": logical_threads,
        "total_ram_gb": total_ram_gb,
        "avail_ram_gb": avail_ram_gb,
        "has_gpu": has_gpu,
        "gpu_name": gpu_name,
        "recommended_ram_tier": str(recommended_tier),
    }


def resolve_models_root() -> Path:
    local_models = ROOT_DIR / "models"
    if local_models.exists() and any(local_models.rglob("*.gguf")):
        return local_models
    # Fallback mod pembangunan WSL
    wsl_models = Path("/home/braderdin/X-HF-model-gguf")
    if wsl_models.exists() and any(wsl_models.rglob("*.gguf")):
        return wsl_models
    return local_models


def discover_models() -> List[Dict[str, Any]]:
    mroot = resolve_models_root()
    if not mroot.exists():
        return []

    found: List[Dict[str, Any]] = []
    for gguf in sorted(mroot.rglob("*.gguf")):
        # Abaikan fail longgar di root; setiap model mesti berada dalam sub-folder sendiri
        if gguf.parent == mroot:
            continue
        name_low = gguf.name.lower()
        # Abaikan fail tambahan mmproj dan mtp daripada senarai model utama
        if "mmproj" in name_low or name_low.startswith("mtp-") or "mtp" in [p.lower() for p in gguf.parts]:
            continue

        parent = gguf.parent
        mmproj_path: Optional[Path] = None
        for cand in sorted(parent.glob("*mmproj*.gguf")):
            mmproj_path = cand
            break

        mtp_path: Optional[Path] = None
        for cand in list(parent.glob("mtp-*.gguf")) + list((parent / "MTP").glob("mtp-*.gguf")):
            if cand.exists():
                mtp_path = cand
                break

        size_gb = round(gguf.stat().st_size / (1024 ** 3), 2)
        rel_id = str(gguf.relative_to(mroot))
        found.append(
            {
                "id": rel_id,
                "name": gguf.stem,
                "filename": gguf.name,
                "path": str(gguf),
                "size_gb": size_gb,
                "is_locked": is_gguf_locked(gguf),
                "has_vision": mmproj_path is not None,
                "mmproj_path": str(mmproj_path) if mmproj_path else None,
                "has_mtp": mtp_path is not None,
                "mtp_path": str(mtp_path) if mtp_path else None,
                "is_gemma4": "gemma-4" in name_low or "gemma4" in name_low,
            }
        )
    return found


@dataclass
class QueueTask:
    task_id: str
    prompt: str
    image_b64: Optional[str] = None
    image_mime: str = "image/jpeg"
    system_prompt: str = "Anda ialah pembantu AI luar talian yang bijak, tepat, dan mesra."
    params: Dict[str, Any] = field(default_factory=dict)
    status: str = "queued"  # queued | running | done | error
    created_at: float = field(default_factory=time.time)
    started_at: Optional[float] = None
    finished_at: Optional[float] = None
    thought: str = ""
    answer: str = ""
    error: str = ""
    tokens_per_sec: float = 0.0


class EngineManager:
    def __init__(self) -> None:
        self.hw = detect_compute_hardware()
        self.fernet = None
        self.usb_info: Dict[str, Any] = {}
        self.proc: Optional[subprocess.Popen] = None
        self.active_model: Optional[Dict[str, Any]] = None
        self.unlocked_paths: List[Path] = []
        self.engine_status: str = "stopped"  # stopped | starting | ready | error
        self.engine_error: str = ""

        rec_tier = self.hw["recommended_ram_tier"]
        prof = PRESETS["ram_profiles"][rec_tier]
        self.runtime_cfg: Dict[str, Any] = {
            "ram_tier": rec_tier,
            "threads": self.hw["physical_cores"],
            "ctx_size": prof["ctx_size"],
            "use_mmap": prof["use_mmap"],
            "ngl": prof["ngl_gpu"] if self.hw["has_gpu"] else prof["ngl_cpu"],
            "use_mtp": prof["mtp_default"],
            "use_vision": True,
            "flash_attn": prof["flash_attn"],
            "cache_reuse": 256,
        }
        self.llm_params: Dict[str, Any] = dict(PRESETS["default_llm_params"])
        self.history: List[Dict[str, Any]] = []
        self.force_fresh_cache: bool = False

        # Sistem giliran FIFO (Parallel = 1, maksimum 20 beratur)
        self.queue: asyncio.Queue[QueueTask] = asyncio.Queue(maxsize=20)
        self.tasks: Dict[str, QueueTask] = {}
        self.task_order: List[str] = []
        self.worker_task: Optional[asyncio.Task] = None

    def _get_llama_binary(self) -> tuple[Path, Dict[str, str]]:
        env = os.environ.copy()
        if os.name == "nt":
            eng_dir = ROOT_DIR / "engines" / "win_vulkan"
            bin_path = eng_dir / "llama-server.exe"
            env["PATH"] = f"{eng_dir};{env.get('PATH', '')}"
        else:
            eng_dir = ROOT_DIR / "engines" / "linux_vulkan"
            bin_path = eng_dir / "llama-server"
            env["LD_LIBRARY_PATH"] = f"{eng_dir}:{env.get('LD_LIBRARY_PATH', '')}"
        if not bin_path.exists():
            raise FileNotFoundError(f"Binari llama-server tidak ditemui di {bin_path}")
        return bin_path, env

    def relock_active_files(self) -> None:
        if not self.fernet:
            self.unlocked_paths.clear()
            return
        for p in list(self.unlocked_paths):
            try:
                if p.exists() and not is_gguf_locked(p):
                    lock_gguf_header(p, self.fernet)
            except Exception:
                pass
        self.unlocked_paths.clear()

    def stop_llama(self) -> None:
        if self.proc is not None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=8)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass
            self.proc = None
        self.relock_active_files()
        self.active_model = None
        self.engine_status = "stopped"

    async def start_model(self, model_id: str, overrides: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if overrides:
            self.runtime_cfg.update(overrides)

        models = discover_models()
        target = next((m for m in models if m["id"] == model_id), None)
        if not target:
            raise HTTPException(status_code=404, detail=f"Model tidak ditemui: {model_id}")

        # Hentikan proses lama dahulu (1 model sahaja aktif per sesi)
        self.stop_llama()
        self.engine_status = "starting"
        self.engine_error = ""

        # Buka kunci pengepala GGUF sementara jika model terkunci
        files_to_unlock = [Path(target["path"])]
        if self.runtime_cfg.get("use_vision") and target.get("mmproj_path"):
            files_to_unlock.append(Path(target["mmproj_path"]))
        if self.runtime_cfg.get("use_mtp") and target.get("mtp_path"):
            files_to_unlock.append(Path(target["mtp_path"]))

        for fp in files_to_unlock:
            if is_gguf_locked(fp):
                if not self.fernet:
                    self.engine_status = "error"
                    raise HTTPException(status_code=403, detail="Model terkunci tetapi sesi lesen belum dibuka.")
                unlock_gguf_header_inplace(fp, self.fernet)
                self.unlocked_paths.append(fp)

        bin_path, env = self._get_llama_binary()
        cmd: List[str] = [
            str(bin_path),
            "-m", target["path"],
            "--host", "127.0.0.1",
            "--port", str(LLAMA_PORT),
            "-np", "1",  # Parallel = 1
            "-t", str(int(self.runtime_cfg.get("threads", 4))),
            "-c", str(int(self.runtime_cfg.get("ctx_size", 4096))),
            "-ngl", str(int(self.runtime_cfg.get("ngl", 0))),
            "--cache-reuse", str(int(self.runtime_cfg.get("cache_reuse", 256))),
            "--slots",
            "-fa", str(self.runtime_cfg.get("flash_attn", "auto")),
        ]

        if not self.runtime_cfg.get("use_mmap", True):
            cmd.append("--no-mmap")

        if self.runtime_cfg.get("use_vision") and target.get("mmproj_path"):
            cmd.extend(["--mmproj", target["mmproj_path"]])

        if self.runtime_cfg.get("use_mtp") and target.get("mtp_path"):
            cmd.extend([
                "--model-draft", target["mtp_path"],
                "--spec-type", "draft-mtp",
                "--spec-draft-n-max", "4",
            ])

        log_out = open(LOGS_DIR / "llama_server.log", "w", encoding="utf-8")
        self.proc = subprocess.Popen(
            cmd,
            stdout=log_out,
            stderr=subprocess.STDOUT,
            env=env,
        )
        self.active_model = target

        # Tunggu sehingga llama-server sedia (/health)
        async with httpx.AsyncClient(timeout=3.0) as client:
            for _ in range(90):
                if self.proc.poll() is not None:
                    self.engine_status = "error"
                    err_tail = (LOGS_DIR / "llama_server.log").read_text(errors="ignore")[-1200:]
                    self.engine_error = err_tail
                    self.relock_active_files()
                    raise HTTPException(status_code=500, detail=f"llama-server gagal bermula:\n{err_tail}")
                try:
                    r = await client.get(f"{LLAMA_BASE_URL}/health")
                    if r.status_code == 200:
                        self.engine_status = "ready"
                        await self.reset_kv_cache()
                        return {"status": "ready", "model": target, "cmd": " ".join(cmd)}
                except Exception:
                    pass
                await asyncio.sleep(0.5)

        self.engine_status = "error"
        self.engine_error = "Timeout menunggu llama-server sedia."
        raise HTTPException(status_code=504, detail=self.engine_error)

    async def reset_kv_cache(self) -> Dict[str, Any]:
        self.history.clear()
        self.force_fresh_cache = True
        cleared_slot = False
        if self.engine_status == "ready":
            async with httpx.AsyncClient(timeout=5.0) as client:
                try:
                    r = await client.post(f"{LLAMA_BASE_URL}/slots/0?action=erase", json={})
                    if r.status_code in (200, 204):
                        cleared_slot = True
                except Exception:
                    pass
        return {"status": "reset_ok", "history_cleared": True, "kv_slot_erased": cleared_slot or self.force_fresh_cache}

    def _parse_gemma4_output(self, raw_text: str) -> tuple[str, str]:
        thoughts = THOUGHT_BLOCK_RE.findall(raw_text)
        thought_str = "\n".join(t.strip() for t in thoughts if t.strip())
        clean_answer = THOUGHT_BLOCK_RE.sub("", raw_text).strip()
        return thought_str, clean_answer

    async def _run_inference(self, task: QueueTask) -> None:
        if self.engine_status != "ready" or not self.active_model:
            raise RuntimeError("Tiada model aktif. Sila muatkan model dahulu.")

        p = {**self.llm_params, **task.params}
        is_gemma4 = self.active_model.get("is_gemma4", False)
        thinking_on = bool(p.get("thinking_mode", True))

        sys_text = task.system_prompt.strip()
        if is_gemma4 and thinking_on and not sys_text.startswith("<|think|>"):
            sys_text = f"<|think|>\n{sys_text}"

        messages: List[Dict[str, Any]] = [{"role": "system", "content": sys_text}]
        # Peraturan Gemma 4: sejarah multi-turn hanya simpan jawapan bersih (tanpa thought block)
        for h in self.history[-12:]:
            messages.append({"role": h["role"], "content": h["content"]})

        # Peraturan Gemma 4 Multimodal: gambar diletakkan SEBELUM teks
        if task.image_b64:
            data_uri = f"data:{task.image_mime};base64,{task.image_b64}"
            user_content: Any = [
                {"type": "image_url", "image_url": {"url": data_uri}},
                {"type": "text", "text": task.prompt},
            ]
        else:
            user_content = task.prompt

        messages.append({"role": "user", "content": user_content})

        payload = {
            "messages": messages,
            "temperature": float(p.get("temperature", 1.0)),
            "top_p": float(p.get("top_p", 0.95)),
            "top_k": int(p.get("top_k", 64)),
            "repeat_penalty": float(p.get("repeat_penalty", 1.05)),
            "presence_penalty": float(p.get("presence_penalty", 0.0)),
            "max_tokens": int(p.get("max_tokens", 2048)),
            "chat_template_kwargs": {"enable_thinking": thinking_on},
            "cache_prompt": not self.force_fresh_cache,  # KV cache aktif secara lalai kecuali selepas llm_reset
            "stream": False,
        }

        self.force_fresh_cache = False
        t0 = time.perf_counter()
        async with httpx.AsyncClient(timeout=300.0) as client:
            resp = await client.post(f"{LLAMA_BASE_URL}/v1/chat/completions", json=payload)
            if resp.status_code != 200:
                raise RuntimeError(f"Ralat llama-server ({resp.status_code}): {resp.text[:500]}")
            data = resp.json()

        elapsed = max(0.001, time.perf_counter() - t0)
        msg_obj = data["choices"][0]["message"]
        raw_reply = msg_obj.get("content") or ""
        api_reasoning = (msg_obj.get("reasoning_content") or "").strip()
        thought, clean_answer = self._parse_gemma4_output(raw_reply)
        if api_reasoning:
            thought = f"{api_reasoning}\n{thought}".strip() if thought else api_reasoning

        timings = data.get("timings", {})
        tps = float(timings.get("predicted_per_second", 0.0))
        if tps <= 0:
            comp_tokens = data.get("usage", {}).get("completion_tokens", 0)
            tps = round(comp_tokens / elapsed, 2) if comp_tokens else 0.0

        task.thought = thought
        task.answer = clean_answer
        task.tokens_per_sec = round(tps, 2)

        # Simpan ke sejarah (jawapan bersih sahaja) & SQLite
        self.history.append({"role": "user", "content": task.prompt})
        self.history.append({"role": "assistant", "content": clean_answer})

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT INTO chat_logs (model_name, prompt_text, thought_text, answer_text, tokens_per_sec, elapsed_sec)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (self.active_model["name"], task.prompt, thought, clean_answer, task.tokens_per_sec, round(elapsed, 2)),
            )
            conn.commit()

    async def queue_worker_loop(self) -> None:
        while True:
            task = await self.queue.get()
            task.status = "running"
            task.started_at = time.time()
            try:
                await self._run_inference(task)
                task.status = "done"
            except Exception as exc:
                task.status = "error"
                task.error = str(exc)
            finally:
                task.finished_at = time.time()
                self.queue.task_done()


manager = EngineManager()
app = FastAPI(title="AI Pocket Lab Orchestrator", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

if WEBUI_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(WEBUI_DIR)), name="static")


def _cleanup_on_exit(*_args: Any) -> None:
    manager.stop_llama()


atexit.register(_cleanup_on_exit)
signal.signal(signal.SIGINT, _cleanup_on_exit)
signal.signal(signal.SIGTERM, _cleanup_on_exit)


@app.on_event("startup")
async def on_startup() -> None:
    init_db()
    manager.worker_task = asyncio.create_task(manager.queue_worker_loop())


class LoadModelReq(BaseModel):
    model_id: str
    ram_tier: Optional[str] = None
    threads: Optional[int] = None
    ctx_size: Optional[int] = None
    use_mmap: Optional[bool] = None
    ngl: Optional[int] = None
    use_mtp: Optional[bool] = None
    use_vision: Optional[bool] = None


class EnqueueChatReq(BaseModel):
    prompt: str
    system_prompt: str = "Anda ialah pembantu AI luar talian yang bijak, tepat, dan mesra."
    image_b64: Optional[str] = None
    image_mime: str = "image/jpeg"
    temperature: float = Field(default=1.0, ge=0.0, le=2.0)
    top_p: float = Field(default=0.95, ge=0.05, le=1.0)
    top_k: int = Field(default=64, ge=1, le=200)
    repeat_penalty: float = Field(default=1.05, ge=0.8, le=1.5)
    presence_penalty: float = Field(default=0.0, ge=0.0, le=2.0)
    max_tokens: int = Field(default=2048, ge=32, le=32768)
    thinking_mode: bool = True


@app.get("/")
async def serve_index():
    idx = WEBUI_DIR / "index.html"
    if idx.exists():
        return FileResponse(str(idx))
    return JSONResponse({"message": "AI Pocket Lab API Aktif. Sila bina WebUI di app/webui/index.html."})


@app.get("/api/status")
async def api_status():
    mem = psutil.virtual_memory()
    queued_items = [
        {
            "task_id": tid,
            "status": manager.tasks[tid].status,
            "prompt_preview": manager.tasks[tid].prompt[:60],
            "tokens_per_sec": manager.tasks[tid].tokens_per_sec,
        }
        for tid in manager.task_order[-25:]
        if tid in manager.tasks
    ]
    return {
        "hardware": manager.hw,
        "live_ram_used_gb": round((mem.total - mem.available) / (1024 ** 3), 2),
        "live_ram_avail_gb": round(mem.available / (1024 ** 3), 2),
        "presets": PRESETS,
        "runtime_cfg": manager.runtime_cfg,
        "llm_params": manager.llm_params,
        "engine_status": manager.engine_status,
        "engine_error": manager.engine_error,
        "active_model": manager.active_model,
        "models": discover_models(),
        "queue_waiting": manager.queue.qsize(),
        "queue_capacity": 20,
        "recent_tasks": queued_items,
        "history_turns": len(manager.history) // 2,
    }


@app.post("/api/model/load")
async def api_load_model(req: LoadModelReq):
    overrides: Dict[str, Any] = {}
    if req.ram_tier and req.ram_tier in PRESETS["ram_profiles"]:
        prof = PRESETS["ram_profiles"][req.ram_tier]
        overrides.update({
            "ram_tier": req.ram_tier,
            "ctx_size": prof["ctx_size"],
            "use_mmap": prof["use_mmap"],
            "ngl": prof["ngl_gpu"] if manager.hw["has_gpu"] else prof["ngl_cpu"],
            "use_mtp": prof["mtp_default"],
            "flash_attn": prof["flash_attn"],
        })
    for field_name in ("threads", "ctx_size", "use_mmap", "ngl", "use_mtp", "use_vision"):
        val = getattr(req, field_name)
        if val is not None:
            overrides[field_name] = val
    return await manager.start_model(req.model_id, overrides=overrides)


@app.post("/api/model/stop")
async def api_stop_model():
    manager.stop_llama()
    return {"status": "stopped"}


@app.post("/api/llm_reset")
async def api_llm_reset():
    return await manager.reset_kv_cache()


@app.post("/api/chat/enqueue")
async def api_enqueue_chat(req: EnqueueChatReq):
    if manager.queue.full():
        raise HTTPException(status_code=429, detail="Barisan menunggu penuh (maksimum 20 tugasan).")

    tid = f"job_{uuid.uuid4().hex[:8]}"
    params = {
        "temperature": req.temperature,
        "top_p": req.top_p,
        "top_k": req.top_k,
        "repeat_penalty": req.repeat_penalty,
        "presence_penalty": req.presence_penalty,
        "max_tokens": req.max_tokens,
        "thinking_mode": req.thinking_mode,
    }
    manager.llm_params.update(params)

    task = QueueTask(
        task_id=tid,
        prompt=req.prompt,
        image_b64=req.image_b64,
        image_mime=req.image_mime,
        system_prompt=req.system_prompt,
        params=params,
    )
    manager.tasks[tid] = task
    manager.task_order.append(tid)
    await manager.queue.put(task)
    return {
        "task_id": tid,
        "status": task.status,
        "queue_position": manager.queue.qsize(),
    }


@app.get("/api/chat/task/{task_id}")
async def api_get_task(task_id: str):
    t = manager.tasks.get(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Tugasan tidak ditemui.")
    return {
        "task_id": t.task_id,
        "status": t.status,
        "thought": t.thought,
        "answer": t.answer,
        "error": t.error,
        "tokens_per_sec": t.tokens_per_sec,
    }


def main() -> None:
    skip_lock = os.environ.get("SKIP_USB_LOCK", "0") == "1"
    if not skip_lock:
        auth = verify_or_activate_pendrive(ROOT_DIR)
        manager.fernet = auth["fernet"]
        manager.usb_info = {"device": auth["device"], "serial": auth["serial"], "status": auth["status"]}

    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=WEBUI_PORT, log_level="info")


if __name__ == "__main__":
    main()
