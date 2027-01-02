import asyncio
import atexit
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

from app.security_gate import verify_or_activate_pendrive
from app.tools.registry import (
    check_permission,
    execute_single_tool,
    get_tools_for_mode,
)
from app.tools.web_tool import search_offline_docs
from tool_parsers import dispatch_model_tool_parser
from app.tools.sandbox import (
    build_workspace_tree,
    is_protected_pendrive_path,
    translate_user_path,
    validate_workspace_dir,
)
from app.tools.staging import (
    discard_staged,
    get_staged_diff,
    keep_staged,
    list_staged_changes,
)

APP_DIR = ROOT_DIR / "app"
WEBUI_DIR = APP_DIR / "webui"
LOGS_DIR = ROOT_DIR / "logs_db"
TMPL_DIR = ROOT_DIR / "prompt_templates"
MODEL_PRESETS_DIR = ROOT_DIR / "model_presets"
LOGS_DIR.mkdir(parents=True, exist_ok=True)
TMPL_DIR.mkdir(parents=True, exist_ok=True)
MODEL_PRESETS_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = LOGS_DIR / "pocket_history.sqlite"
CUSTOM_PROMPTS_DB = LOGS_DIR / "custom_prompts.sqlite"
MAX_CUSTOM_PROMPTS = 10
PRESETS = json.loads((APP_DIR / "presets.json").read_text(encoding="utf-8"))

LLAMA_PORT = int(os.environ.get("LLAMA_INTERNAL_PORT", "18081"))
WEBUI_PORT = int(os.environ.get("POCKET_WEBUI_PORT", "18080"))
LLAMA_BASE_URL = f"http://127.0.0.1:{LLAMA_PORT}"
DB_RETENTION_DAYS = 14
DB_MAX_ROWS = 500

THOUGHT_BLOCK_RE = re.compile(r"<\|channel>thought\n(.*?)<channel\|>", re.DOTALL)
QWEN_THINK_BLOCK_RE = re.compile(r"<think>\s*(.*?)\s*</think>", re.DOTALL)
TMPL_HEADER_RE = re.compile(r"^\[TEMPLATE:\s*([A-Za-z0-9_-]+)\s*\|\s*(.+?)\]\s*$")


def init_db() -> Dict[str, Any]:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS chat_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                model_name TEXT,
                image_count INTEGER DEFAULT 0,
                prompt_text TEXT,
                thought_text TEXT,
                answer_text TEXT,
                tokens_per_sec REAL,
                elapsed_sec REAL
            )
            """
        )
        # Migrasi selamat jika jadual lama belum mempunyai lajur image_count
        cols = [r[1] for r in conn.execute("PRAGMA table_info(chat_logs)").fetchall()]
        if "image_count" not in cols:
            conn.execute("ALTER TABLE chat_logs ADD COLUMN image_count INTEGER DEFAULT 0")

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS benchmark_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                cpu_name TEXT,
                gpu_name TEXT,
                ram_gb REAL,
                ram_mhz INTEGER,
                model_name TEXT,
                tokens_per_sec REAL,
                elapsed_sec REAL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS model_configs (
                model_id TEXT PRIMARY KEY,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                runtime_json TEXT,
                params_json TEXT
            )
            """
        )
        # Jadual simpanan sejarah laluan folder workspace (Zon 1)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS workspace_paths (
                path_str TEXT PRIMARY KEY,
                last_used TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()
    return purge_old_db_records()


def purge_old_db_records(days: int = DB_RETENTION_DAYS, max_rows: int = DB_MAX_ROWS) -> Dict[str, Any]:
    deleted_chats = 0
    deleted_bench = 0
    with sqlite3.connect(DB_PATH) as conn:
        c1 = conn.execute(
            f"DELETE FROM chat_logs WHERE created_at < datetime('now', '-{int(days)} days')"
        )
        deleted_chats += c1.rowcount or 0

        c2 = conn.execute(
            f"""
            DELETE FROM chat_logs WHERE id NOT IN (
                SELECT id FROM chat_logs ORDER BY id DESC LIMIT {int(max_rows)}
            )
            """
        )
        deleted_chats += c2.rowcount or 0

        b1 = conn.execute(
            f"DELETE FROM benchmark_logs WHERE created_at < datetime('now', '-{int(days)} days')"
        )
        deleted_bench += b1.rowcount or 0
        conn.commit()

        if (deleted_chats + deleted_bench) > 0:
            conn.execute("VACUUM")

    size_kb = round(DB_PATH.stat().st_size / 1024, 1) if DB_PATH.exists() else 0.0
    return {
        "retention_days": days,
        "deleted_chats": deleted_chats,
        "deleted_bench": deleted_bench,
        "db_size_kb": size_kb,
    }


def save_workspace_history(path_str: str) -> List[str]:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO workspace_paths (path_str, last_used)
            VALUES (?, CURRENT_TIMESTAMP)
            ON CONFLICT(path_str) DO UPDATE SET last_used=CURRENT_TIMESTAMP
            """,
            (path_str,),
        )
        conn.execute(
            """
            DELETE FROM workspace_paths WHERE path_str NOT IN (
                SELECT path_str FROM workspace_paths ORDER BY last_used DESC LIMIT 20
            )
            """
        )
        conn.commit()
        rows = conn.execute("SELECT path_str FROM workspace_paths ORDER BY last_used DESC").fetchall()
    return [r[0] for r in rows]


def get_workspace_history() -> List[str]:
    if not DB_PATH.exists():
        return []
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT path_str FROM workspace_paths ORDER BY last_used DESC LIMIT 20").fetchall()
    return [r[0] for r in rows]


def load_model_prompt_templates(model_stem: str) -> List[Dict[str, str]]:
    # Baca 1 fail .txt bagi model yang dipilih di dalam prompt_templates/
    txt_file = TMPL_DIR / f"{model_stem}.txt"
    if not txt_file.exists():
        return []

    templates: List[Dict[str, str]] = []
    cur_key: Optional[str] = None
    cur_label: str = ""
    buf: List[str] = []

    for line in txt_file.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("#"):
            continue
        m = TMPL_HEADER_RE.match(line.strip())
        if m:
            if cur_key is not None:
                templates.append({"key": cur_key, "label": cur_label, "prompt": "\n".join(buf).strip()})
            cur_key = m.group(1)
            cur_label = m.group(2)
            buf = []
        elif cur_key is not None:
            buf.append(line)

    if cur_key is not None:
        templates.append({"key": cur_key, "label": cur_label, "prompt": "\n".join(buf).strip()})

    return templates


def load_model_presets(model_stem: str) -> Dict[str, Any]:
    # Baca 1 fail .json preset khusus bagi model yang dipilih di dalam model_presets/
    json_file = MODEL_PRESETS_DIR / f"{model_stem}.json"
    if not json_file.exists():
        return {}
    try:
        data = json.loads(json_file.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def delete_model_profile(model_id: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM model_configs WHERE model_id = ?", (model_id,))
        conn.commit()


def save_model_profile(model_id: str, runtime_cfg: Dict[str, Any], llm_params: Dict[str, Any]) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO model_configs (model_id, updated_at, runtime_json, params_json)
            VALUES (?, CURRENT_TIMESTAMP, ?, ?)
            ON CONFLICT(model_id) DO UPDATE SET
                updated_at=CURRENT_TIMESTAMP,
                runtime_json=excluded.runtime_json,
                params_json=excluded.params_json
            """,
            (model_id, json.dumps(runtime_cfg), json.dumps(llm_params)),
        )
        conn.commit()


def load_all_model_profiles() -> Dict[str, Dict[str, Any]]:
    if not DB_PATH.exists():
        return {}
    out: Dict[str, Dict[str, Any]] = {}
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT model_id, runtime_json, params_json FROM model_configs").fetchall()
        for mid, rj, pj in rows:
            try:
                out[mid] = {
                    "runtime_cfg": json.loads(rj) if rj else {},
                    "llm_params": json.loads(pj) if pj else {},
                }
            except Exception:
                pass
    return out


def _detect_ram_speed_mhz() -> int:
    try:
        if os.name == "nt":
            r = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "(Get-CimInstance Win32_PhysicalMemory | Measure-Object -Property ConfiguredClockSpeed -Maximum).Maximum",
                ],
                capture_output=True,
                text=True,
                timeout=4,
            )
            val = (r.stdout or "").strip()
            if val.isdigit():
                return int(val)
        else:
            r = subprocess.run(
                ["dmidecode", "-t", "memory"],
                capture_output=True,
                text=True,
                timeout=3,
            )
            speeds = [int(m) for m in re.findall(r"Configured Memory Speed:\s*(\d+)\s*MT/s", r.stdout or "")]
            if speeds:
                return max(speeds)
    except Exception:
        pass
    return 0


def detect_compute_hardware() -> Dict[str, Any]:
    mem = psutil.virtual_memory()
    total_ram_gb = round(mem.total / (1024 ** 3), 2)
    avail_ram_gb = round(mem.available / (1024 ** 3), 2)
    ram_mhz = _detect_ram_speed_mhz()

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

    gpu_name = "Tiada GPU Diskret (CPU AVX2 Mode)"
    raw_gpu_name = ""
    vram_mb = 0
    has_discrete_gpu = False
    is_igpu_only = False

    try:
        nv = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
            capture_output=True,
            text=True,
            timeout=4,
        )
        if nv.returncode == 0 and nv.stdout.strip():
            parts = [x.strip() for x in nv.stdout.strip().splitlines()[0].split(",")]
            raw_gpu_name = parts[0] if parts[0].upper().startswith("NVIDIA") else f"NVIDIA {parts[0]}"
            vram_mb = int(float(parts[1])) if len(parts) > 1 and parts[1].replace(".", "", 1).isdigit() else 0
            if vram_mb >= 3000:
                gpu_name = f"{raw_gpu_name} ({round(vram_mb / 1024, 1)} GB VRAM)"
                has_discrete_gpu = True
            else:
                gpu_name = f"{raw_gpu_name} ({vram_mb} MB < 3.0GB -> CPU Mode)"
                is_igpu_only = True
    except Exception:
        pass

    if not raw_gpu_name and os.name == "nt":
        try:
            ps_cmd = (
                "$reg = Get-ItemProperty 'HKLM:\\SYSTEM\\ControlSet001\\Control\\Class\\{4d36e968-e325-11ce-bfc1-08002be10318}\\0*' "
                "-ErrorAction SilentlyContinue | Where-Object { $_.DriverDesc -and $_.'HardwareInformation.qwMemorySize' }; "
                "if ($reg) { $reg | ForEach-Object { \"$($_.DriverDesc)|$($_.'HardwareInformation.qwMemorySize')\" } } "
                "else { Get-CimInstance Win32_VideoController | ForEach-Object { \"$($_.Name)|$($_.AdapterRAM)\" } }"
            )
            ps_gpu = subprocess.run(
                ["powershell", "-NoProfile", "-Command", ps_cmd],
                capture_output=True,
                text=True,
                timeout=6,
            )
            gpus = [ln.strip() for ln in (ps_gpu.stdout or "").splitlines() if ln.strip() and "microsoft basic" not in ln.lower()]
            for item in gpus:
                g_parts = item.split("|")
                g = g_parts[0].strip()
                g_bytes = int(g_parts[1]) if len(g_parts) > 1 and g_parts[1].strip().isdigit() else 0
                g_mb = int(g_bytes / (1024 * 1024)) if g_bytes > 0 else 0
                gl = g.lower()
                is_discrete_label = any(k in gl for k in ("rtx", "gtx", "radeon rx", "radeon r9", "radeon pro", "quadro", "arc a", "arc b"))
                if is_discrete_label and (g_mb >= 3000 or g_mb == 0):
                    raw_gpu_name = g
                    vram_mb = g_mb if g_mb > 0 else 4096
                    gpu_name = f"{g} ({round(vram_mb / 1024, 1)} GB VRAM, Vulkan)" if g_mb > 0 else f"{g} (Discrete Vulkan)"
                    has_discrete_gpu = True
                    break
            if not has_discrete_gpu and gpus:
                first_g = gpus[0].split("|")[0].strip()
                gpu_name = f"{first_g} (iGPU / <2.5GB -> CPU Mode)"
                is_igpu_only = True
        except Exception:
            pass

    if not raw_gpu_name and os.name != "nt":
        try:
            best_mb = 0
            best_name = ""
            for vram_file in sorted(Path("/sys/class/drm").glob("card*/device/mem_info_vram_total")):
                try:
                    raw_b = int(vram_file.read_text(encoding="utf-8", errors="ignore").strip())
                    card_mb = int(raw_b / (1024 * 1024))
                    if card_mb > best_mb:
                        best_mb = card_mb
                        vendor_f = vram_file.parent / "vendor"
                        vid = vendor_f.read_text(encoding="utf-8", errors="ignore").strip().lower() if vendor_f.exists() else ""
                        best_name = "AMD Radeon GPU" if "1002" in vid else "Linux Vulkan GPU"
                except Exception:
                    continue
            if best_mb > 0:
                try:
                    lp = subprocess.run(["lspci"], capture_output=True, text=True, timeout=3)
                    for ln in (lp.stdout or "").splitlines():
                        ll = ln.lower()
                        if ("vga" in ll or "display" in ll or "3d" in ll) and any(k in ll for k in ("amd", "radeon", "ati", "intel arc")):
                            best_name = ln.split(":", 2)[-1].strip()
                            break
                except Exception:
                    pass
                raw_gpu_name = best_name
                vram_mb = best_mb
                if vram_mb >= 3000:
                    gpu_name = f"{raw_gpu_name} ({round(vram_mb / 1024, 1)} GB VRAM, Vulkan)"
                    has_discrete_gpu = True
                else:
                    gpu_name = f"{raw_gpu_name} ({vram_mb} MB < 3.0GB -> CPU Mode)"
                    is_igpu_only = True
        except Exception:
            pass

    tiers = [8, 12, 16, 24, 32, 64]
    recommended_tier = min(tiers, key=lambda t: abs(t - total_ram_gb))
    if total_ram_gb < 10:
        recommended_tier = 8
    elif total_ram_gb >= 56:
        recommended_tier = 64

    is_high_spec = has_discrete_gpu or (total_ram_gb >= 15.5 and ram_mhz >= 4000)

    return {
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "cpu_name": cpu_name,
        "physical_cores": phys_cores,
        "logical_threads": logical_threads,
        "total_ram_gb": total_ram_gb,
        "avail_ram_gb": avail_ram_gb,
        "ram_mhz": ram_mhz,
        "has_gpu": has_discrete_gpu,
        "vram_mb": vram_mb,
        "is_igpu_only": is_igpu_only,
        "is_high_spec": is_high_spec,
        "gpu_name": gpu_name,
        "recommended_ram_tier": str(recommended_tier),
    }


def resolve_models_root() -> Path:
    local_models = ROOT_DIR / "models"
    if local_models.exists() and any(local_models.rglob("*.gguf")):
        return local_models
    wsl_models = Path("/home/braderdin/X-HF-model-gguf")
    if wsl_models.exists() and any(wsl_models.rglob("*.gguf")):
        return wsl_models
    return local_models


def discover_models() -> List[Dict[str, Any]]:
    mroot = resolve_models_root()
    if not mroot.exists():
        return []

    saved_profiles = load_all_model_profiles()
    found: List[Dict[str, Any]] = []
    for gguf in sorted(mroot.rglob("*.gguf")):
        if gguf.parent == mroot:
            continue
        name_low = gguf.name.lower()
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
                "is_locked": False,
                "has_vision": mmproj_path is not None,
                "mmproj_path": str(mmproj_path) if mmproj_path else None,
                "has_mtp": (mtp_path is not None) or ("-mtp" in name_low),
                "has_builtin_mtp": (mtp_path is None) and ("-mtp" in name_low),
                "mtp_type": "external" if mtp_path is not None else ("builtin" if "-mtp" in name_low else "none"),
                "mtp_path": str(mtp_path) if mtp_path else None,
                "is_gemma4": "gemma-4" in name_low or "gemma4" in name_low,
                "saved_profile": saved_profiles.get(rel_id),
                "prompt_templates": load_model_prompt_templates(gguf.stem),
                "model_presets": load_model_presets(gguf.stem),
            }
        )
    return found


@dataclass
class QueueTask:
    task_id: str
    prompt: str
    images: List[Dict[str, str]] = field(default_factory=list)  # [{b64, mime, name, size_px}]
    system_prompt: str = "Anda ialah pembantu AI luar talian yang bijak, tepat, dan mesra."
    params: Dict[str, Any] = field(default_factory=dict)
    agent_mode: str = "ask"  # ask | plan | act
    agent_shell: str = "pwsh"  # pwsh | bash
    auto_approve: Dict[str, bool] = field(default_factory=dict)
    workspace_path: Optional[str] = None
    max_steps: int = 15
    max_tools_per_step: int = 15
    current_step: int = 0
    todo_items: List[Dict[str, Any]] = field(default_factory=list)
    status: str = "queued"  # queued | running | awaiting_approval | done | error
    created_at: float = field(default_factory=time.time)
    started_at: Optional[float] = None
    finished_at: Optional[float] = None
    thought: str = ""
    answer: str = ""
    error: str = ""
    tokens_per_sec: float = 0.0
    tool_logs: List[Dict[str, Any]] = field(default_factory=list)
    pending_tool: Optional[Dict[str, Any]] = None
    approval_event: Optional[asyncio.Event] = None
    approval_granted: bool = False
    cancel_requested: bool = False
    ctx_used_tokens: int = 0


class EngineManager:
    def __init__(self) -> None:
        self.hw = detect_compute_hardware()
        self.fernet = None
        self.usb_info: Dict[str, Any] = {}
        self.db_stats: Dict[str, Any] = {}
        self.proc: Optional[subprocess.Popen] = None
        self.active_model: Optional[Dict[str, Any]] = None
        self.engine_status: str = "stopped"
        self.engine_error: str = ""
        self.safety_caps: List[str] = []
        self.active_workspace: Optional[str] = None

        rec_tier = self.hw["recommended_ram_tier"]
        prof = PRESETS["ram_profiles"][rec_tier]

        # Optimumkan threads & kelajuan: CPU-only guna ~85-90% logical_threads (anti-stuck Windows)
        if self.hw["has_gpu"]:
            opt_threads = self.hw["physical_cores"]
        else:
            opt_threads = max(2, self.hw["logical_threads"] - 1) if self.hw["logical_threads"] >= 4 else self.hw["logical_threads"]

        self.runtime_cfg: Dict[str, Any] = {
            "ram_tier": rec_tier,
            "threads": opt_threads,
            "threads_mode": "auto",
            "gpu_enabled": bool(self.hw["has_gpu"]),
            "ngl_mode": "auto",
            "ctx_size": prof["ctx_size"],
            "use_mmap": False if self.hw["ram_mhz"] >= 4000 and self.hw["total_ram_gb"] >= 12 else prof["use_mmap"],
            "ngl": prof["ngl_gpu"] if self.hw["has_gpu"] else prof["ngl_cpu"],
            "use_mtp": True if self.hw["is_high_spec"] else prof["mtp_default"],
            "use_vision": True,
            "flash_attn": "on" if self.hw["has_gpu"] else prof["flash_attn"],
            "batch_size": prof.get("batch_size", 512),
            "ubatch_size": prof.get("ubatch_size", 256),
            "cache_reuse": 256,
        }
        self.llm_params: Dict[str, Any] = dict(PRESETS["default_llm_params"])
        self.history: List[Dict[str, Any]] = []
        self.force_fresh_cache: bool = False
        self.last_ctx_used: int = 0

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
        self.active_model = None
        self.engine_status = "stopped"

    async def start_model(self, model_id: str, overrides: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if overrides:
            self.runtime_cfg.update(overrides)

        models = discover_models()
        target = next((m for m in models if m["id"] == model_id), None)
        if not target:
            raise HTTPException(status_code=404, detail=f"Model tidak ditemui: {model_id}")

        self.stop_llama()
        self.engine_status = "starting"
        self.engine_error = ""

        bin_path, env = self._get_llama_binary()
        target_mp = target.get("model_presets") or {}
        eff_ctx = int(self.runtime_cfg.get("ctx_size", 4096))
        max_ctx_limit = int(target_mp.get("max_ctx", 0) or 0)
        if max_ctx_limit > 0 and eff_ctx > max_ctx_limit:
            eff_ctx = max_ctx_limit
            self.runtime_cfg["ctx_size"] = eff_ctx

        safety_caps: List[str] = []
        vram_mb = int(self.hw.get("vram_mb", 0) or 0)
        size_gb = float(target.get("size_gb", 2.5))
        weight_mb = size_gb * 1024.0
        t_name_low = str(target.get("name", "")).lower()
        if "qwen3.5-4b" in t_name_low:
            est_layers = 32
        elif "qwen3.5-0.8b" in t_name_low:
            est_layers = 24
        elif size_gb >= 3.8:
            est_layers = 28
        else:
            est_layers = 36

        # Pemilihan KV Cache pintar universal (merentas PC lama & baharu)
        kv_req = str(self.runtime_cfg.get("kv_cache_type", "auto") or "auto").lower().strip()
        if kv_req not in ("auto", "q8_0", "q4_0"):
            kv_req = "auto"
        if vram_mb < 3000:
            eff_kv_type = "q8_0"
        elif kv_req in ("q8_0", "q4_0"):
            eff_kv_type = kv_req
        elif vram_mb >= 6000:
            eff_kv_type = "q8_0"
        else:
            eff_kv_type = "q4_0" if eff_ctx >= 8192 else "q8_0"

        kv_f16_per_1k = 28.0 if size_gb < 2.5 else (48.0 if size_gb < 4.0 else 72.0)
        kv_mult = 0.25 if eff_kv_type == "q4_0" else (0.50 if eff_kv_type == "q8_0" else 1.0)
        kv_est_mb = (eff_ctx / 1024.0) * kv_f16_per_1k * kv_mult

        vulkan_overhead_mb = 350.0 if size_gb >= 2.5 else 200.0
        if "qwen3.5-4b" in t_name_low:
            vulkan_overhead_mb += 150.0

        _is_builtin_mtp = bool(target.get("has_builtin_mtp"))
        _mtp_req = bool(self.runtime_cfg.get("use_mtp"))
        _vis_req = bool(self.runtime_cfg.get("use_vision"))
        mtp_est_mb = 400.0 if (_is_builtin_mtp and _mtp_req) else (150.0 if ((not _is_builtin_mtp) and _mtp_req and target.get("mtp_path")) else 0.0)
        mmproj_est_mb = 0.0
        if _vis_req and target.get("mmproj_path") and not (_is_builtin_mtp and _mtp_req):
            try:
                mmproj_est_mb = Path(target["mmproj_path"]).stat().st_size / (1024 * 1024)
            except Exception:
                mmproj_est_mb = 640.0

        vram_cap_ratio = 0.70 if vram_mb < 3000 else 0.90
        max_vram_budget = min(vram_mb * vram_cap_ratio, max(0.0, vram_mb - 512.0)) if vram_mb > 0 else 0.0
        free_for_weights_mb = max_vram_budget - kv_est_mb - mtp_est_mb - mmproj_est_mb - vulkan_overhead_mb
        if vram_mb <= 0 or free_for_weights_mb < 250.0:
            recommended_ngl = 0
        elif free_for_weights_mb >= weight_mb:
            recommended_ngl = 99
        else:
            recommended_ngl = max(4, int(est_layers * (free_for_weights_mb / max(512.0, weight_mb))))

        gpu_on = bool(self.runtime_cfg.get("gpu_enabled", True))
        ngl_mode = str(self.runtime_cfg.get("ngl_mode", "auto")).lower()
        if not gpu_on:
            eff_ngl = 0
        elif ngl_mode == "auto":
            if vram_mb < 3000:
                eff_ngl = 0
            else:
                eff_ngl = recommended_ngl
        else:
            req_ngl = max(0, int(self.runtime_cfg.get("ngl", 0)))
            eff_ngl = req_ngl
            if req_ngl > 0 and vram_mb <= 0:
                eff_ngl = 0
                safety_caps.append(f"[SAFETY-CAP] Tiada VRAM khusus dikesan; ngl={req_ngl} diturunkan ke 0 (CPU).")
            elif req_ngl > 0 and recommended_ngl < req_ngl:
                eff_ngl = recommended_ngl
                cap_pct = int(round(vram_cap_ratio * 100))
                if eff_ngl == 0:
                    safety_caps.append(
                        f"[SAFETY-CAP] Had VRAM {cap_pct}% tidak cukup (bebas ~{int(max(0, free_for_weights_mb))} MB, KV ~{int(kv_est_mb)}MB, MTP ~{int(mtp_est_mb)}MB, VLM ~{int(mmproj_est_mb)}MB): ngl={req_ngl} -> 0 (CPU). Cuba turunkan ctx={eff_ctx}."
                    )
                else:
                    safety_caps.append(
                        f"[SAFETY-CAP] Had VRAM {cap_pct}% ({vram_mb} MB | KV ~{int(kv_est_mb)}MB, MTP ~{int(mtp_est_mb)}MB, VLM ~{int(mmproj_est_mb)}MB): ngl={req_ngl} -> {eff_ngl} (optimum utk ctx={eff_ctx})."
                    )

        phys_c = max(1, int(self.hw.get("physical_cores", 4) or 4))
        lt = max(phys_c, int(self.hw.get("logical_threads", phys_c) or phys_c))
        if vram_mb < 3000 or lt <= 4:
            max_safe_t = max(1, min(phys_c, max(1, lt - 1)))
        else:
            # GPU moden >= 2.5 GB: simpan sekurang-kurangnya 2 logical thread untuk OS
            max_safe_t = max(phys_c, lt - 2)

        threads_mode = str(self.runtime_cfg.get("threads_mode", "auto")).lower()
        if threads_mode == "auto":
            eff_threads = min(phys_c, max_safe_t)
        else:
            req_t = max(1, int(self.runtime_cfg.get("threads", phys_c)))
            eff_threads = min(req_t, max_safe_t)
            if req_t > max_safe_t:
                safety_caps.append(
                    f"[SAFETY-CAP] CPU headroom: threads={req_t} dihadkan ke {eff_threads} ({phys_c}C/{lt}T)."
                )
        # Tinggalkan ruang nafas CPU supaya Windows UI, tetikus & pelayar tidak jem
        if lt >= 8:
            safe_bt = max(eff_threads, lt - 2)
        elif lt >= 4:
            safe_bt = max(eff_threads, lt - 1)
        elif lt >= 2:
            safe_bt = max(eff_threads, lt - 1)
        else:
            safe_bt = 1
        eff_batch_threads = safe_bt

        eff_batch = int(self.runtime_cfg.get("batch_size", 512))
        eff_ubatch = int(self.runtime_cfg.get("ubatch_size", 256))
        total_ram_gb = float(self.hw.get("total_ram_gb", 16) or 16)
        avail_ram_gb = total_ram_gb
        try:
            import psutil
            avail_ram_gb = psutil.virtual_memory().available / (1024 ** 3)
        except Exception:
            pass
        if avail_ram_gb < 2.5 or (eff_ngl == 0 and total_ram_gb <= 10.0):
            if eff_batch > 256 or eff_ubatch > 128:
                safety_caps.append(
                    f"[SAFETY-CAP] Lantai RAM 2.5 GB (bebas ~{avail_ram_gb:.1f} GB): batch {eff_batch}/{eff_ubatch} -> 256/128."
                )
            eff_batch = min(eff_batch, 256)
            eff_ubatch = min(eff_ubatch, 128)

        cmd: List[str] = [
            str(bin_path),
            "-m", target["path"],
            "--host", "127.0.0.1",
            "--port", str(LLAMA_PORT),
            "-np", "1",
            "-t", str(eff_threads),
            "-tb", str(eff_batch_threads),
            "-c", str(eff_ctx),
            "-ngl", str(eff_ngl),
            "-b", str(eff_batch),
            "-ub", str(eff_ubatch),
            "--cache-reuse", str(int(self.runtime_cfg.get("cache_reuse", 256))),
            "--slots",
            "-fa", "on" if eff_kv_type in ("q8_0", "q4_0") else str(self.runtime_cfg.get("flash_attn", "auto")),
            "-ctk", eff_kv_type,
            "-ctv", eff_kv_type,
        ]

        if self.runtime_cfg.get("use_mmap", True):
            cmd.extend(["--load-mode", "mmap"])
        else:
            cmd.extend(["--load-mode", "none"])

        is_builtin_mtp = bool(target.get("has_builtin_mtp"))
        mtp_req = bool(self.runtime_cfg.get("use_mtp"))
        vision_req = bool(self.runtime_cfg.get("use_vision"))

        if is_builtin_mtp and mtp_req:
            # MTP terbina (cth. Qwen3.5-*-MTP.gguf): tiada --model-draft & tiada --mmproj serentak
            cmd.extend([
                "--spec-type", "draft-mtp",
                "--spec-draft-n-max", "6",
            ])
        else:
            if vision_req and target.get("mmproj_path"):
                cmd.extend(["--mmproj", target["mmproj_path"]])
            if mtp_req and target.get("mtp_path"):
                cmd.extend([
                    "--model-draft", target["mtp_path"],
                    "--spec-type", "draft-mtp",
                    "--spec-draft-n-max", "4",
                ])

        def _set_flag_val(argv: List[str], flag: str, val: str) -> None:
            if flag in argv:
                idx = argv.index(flag)
                if idx + 1 < len(argv):
                    argv[idx + 1] = val

        attempts = [eff_ngl, 0] if eff_ngl > 0 else [0]
        used_fallback_cpu = False
        last_err_tail = ""

        for try_idx, try_ngl in enumerate(attempts):
            try_cmd = list(cmd)
            _set_flag_val(try_cmd, "-ngl", str(try_ngl))
            if try_ngl == 0 and try_idx > 0:
                used_fallback_cpu = True
                if total_ram_gb <= 10.0:
                    _set_flag_val(try_cmd, "-b", str(min(eff_batch, 256)))
                    _set_flag_val(try_cmd, "-ub", str(min(eff_ubatch, 128)))

            log_path = LOGS_DIR / "llama_server.log"
            log_out = open(log_path, "w", encoding="utf-8")
            if safety_caps:
                for _sc in safety_caps:
                    log_out.write(_sc + "\n")
                log_out.flush()
            if used_fallback_cpu:
                log_out.write(f"[AUTO-FALLBACK] GPU (-ngl {eff_ngl}) gagal mula -> beralih ke mod CPU (-ngl 0).\n")
                safety_caps.append(f"[CPU-FALLBACK] GPU (-ngl {eff_ngl}) gagal mula -> beralih ke CPU (-ngl 0). Cuba turunkan ngl atau ctx={eff_ctx}.")
                log_out.flush()

            popen_kwargs: Dict[str, Any] = {
                "stdout": log_out,
                "stderr": subprocess.STDOUT,
                "env": env,
            }
            # Mod anti-freeze Windows: BELOW_NORMAL hanya untuk mod CPU atau GPU lama (< 3,000 MB)
            if os.name == "nt" and (try_ngl == 0 or vram_mb < 3000):
                popen_kwargs["creationflags"] = 0x00004000
            elif os.name != "nt" and (try_ngl == 0 or vram_mb < 3000):
                popen_kwargs["preexec_fn"] = lambda: os.nice(10)

            self.proc = subprocess.Popen(try_cmd, **popen_kwargs)
            self.active_model = target

            async with httpx.AsyncClient(timeout=3.0) as client:
                for _ in range(90):
                    if self.proc.poll() is not None:
                        last_err_tail = log_path.read_text(errors="ignore")[-1200:]
                        break
                    try:
                        r = await client.get(f"{LLAMA_BASE_URL}/health")
                        if r.status_code == 200:
                            self.engine_status = "ready"
                            self.safety_caps = list(safety_caps)
                            await self.reset_kv_cache()
                            return {
                                "status": "ready",
                                "model": target,
                                "cmd": " ".join(try_cmd),
                                "fallback_cpu": used_fallback_cpu,
                                "effective_ngl": try_ngl,
                                "effective_threads": eff_threads,
                                "safety_caps": safety_caps,
                                "recommended_ngl": recommended_ngl,
                                "effective_batch_threads": eff_batch_threads,
                            }
                    except Exception:
                        pass
                    await asyncio.sleep(0.5)
                else:
                    self.engine_status = "error"
                    self.engine_error = "Timeout menunggu llama-server sedia."
                    raise HTTPException(status_code=504, detail=self.engine_error)

            # Jika GPU gagal dan masih ada cubaan CPU (-ngl 0), terus cuba semula
            if try_idx < len(attempts) - 1:
                continue

        self.engine_status = "error"
        self.engine_error = last_err_tail
        raise HTTPException(status_code=500, detail=f"llama-server gagal bermula:\n{last_err_tail}")

    async def reset_kv_cache(self) -> Dict[str, Any]:
        self.history.clear()
        self.force_fresh_cache = True
        self.last_ctx_used = 0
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

    def _extract_live_stream_parts(self, raw_text: str, reasoning_buf: str) -> tuple[str, str]:
        # Ekstrak blok pemikiran termasuk yang masih belum ditutup (<|channel>thought) semasa penstriman
        closed_thoughts = THOUGHT_BLOCK_RE.findall(raw_text)
        without_closed = THOUGHT_BLOCK_RE.sub("", raw_text)
        open_tag = "<|channel>thought"
        live_open = ""
        if open_tag in without_closed:
            before_open, after_open = without_closed.split(open_tag, 1)
            live_open = after_open.lstrip("\n")
            visible_ans = before_open.strip()
        else:
            visible_ans = without_closed.strip()

        parts = [p.strip() for p in [reasoning_buf, *closed_thoughts, live_open] if p and p.strip()]
        return "\n".join(parts), visible_ans

    def _strip_stray_qwen_tags(self, text: str) -> str:
        return re.sub(r"</?think>", "", text or "").strip()

    def _parse_qwen35_output(self, raw_text: str, thinking_on: bool = True, has_reasoning_buf: bool = False) -> tuple[str, str]:
        txt = raw_text or ""
        if has_reasoning_buf and "</think>" not in txt:
            # llama-server sudah mengasingkan pemikiran ke reasoning_content; bersihkan sebarang sisa tag <think>
            return "", self._strip_stray_qwen_tags(txt)
        if "</think>" in txt and "<think>" not in txt:
            txt = "<think>\n" + txt
        thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
        thought_str = "\n".join(t.strip() for t in thoughts if t.strip())
        clean_answer = self._strip_stray_qwen_tags(QWEN_THINK_BLOCK_RE.sub("", txt))
        return thought_str, clean_answer

    def _extract_qwen35_live_stream_parts(self, raw_text: str, reasoning_buf: str, thinking_on: bool = True) -> tuple[str, str]:
        # Ekstrak blok <think>...</think> khusus Qwen3.5 tanpa membocorkan tag mentah ke jawapan akhir
        txt = raw_text or ""
        if reasoning_buf.strip():
            # Pemikiran sudah distrim melalui delta.reasoning_content; raw_text ialah jawapan bersih
            closed_thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
            visible_ans = self._strip_stray_qwen_tags(QWEN_THINK_BLOCK_RE.sub("", txt))
            parts = [p.strip() for p in [reasoning_buf, *closed_thoughts] if p and p.strip()]
            return "\n".join(parts), visible_ans

        if "</think>" in txt and "<think>" not in txt:
            txt = "<think>\n" + txt
        elif thinking_on and txt and "<think>" not in txt and "</think>" not in txt:
            txt = "<think>\n" + txt

        closed_thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
        without_closed = QWEN_THINK_BLOCK_RE.sub("", txt)
        open_tag = "<think>"
        live_open = ""
        if open_tag in without_closed:
            before_open, after_open = without_closed.split(open_tag, 1)
            live_open = after_open.lstrip("\n")
            visible_ans = self._strip_stray_qwen_tags(before_open)
        else:
            visible_ans = self._strip_stray_qwen_tags(without_closed)

        parts = [p.strip() for p in [reasoning_buf, *closed_thoughts, live_open] if p and p.strip()]
        return "\n".join(parts), visible_ans

    async def _run_inference(self, task: QueueTask) -> None:
        # Gelung inferens multi-step berstrim langsung menyokong ASK, PLAN (baca sahaja), dan ACT
        if self.engine_status != "ready" or not self.active_model:
            raise RuntimeError("Tiada model aktif. Sila muatkan model dahulu.")

        p = {**self.llm_params, **task.params}
        is_gemma4 = self.active_model.get("is_gemma4", False)
        thinking_on = bool(p.get("thinking_mode", True))
        mode = (task.agent_mode or "ask").lower()

        agent_shell = (task.agent_shell or "pwsh").strip().lower()
        if agent_shell not in ("pwsh", "bash"):
            agent_shell = "pwsh" if os.name == "nt" else "bash"

        if os.name == "nt":
            if agent_shell == "bash":
                shell_env_note = (
                    "Windows Portable GNU Bash (`bash.exe` from pendrive) + Portable Python — "
                    "ALWAYS write POSIX Bash syntax (e.g., `ls -la`, `pwd`, `grep`, `sed`, `awk`, `&&`, forward slashes); "
                    "NEVER use PowerShell cmdlets like `Get-ChildItem`, `Select-String`, or `Set-Content`"
                )
            else:
                has_pwsh7 = (ROOT_DIR / "runtime" / "pwsh_win" / "pwsh.exe").exists()
                shell_label = "Windows PowerShell 7 (pwsh.exe from pendrive)" if has_pwsh7 else "Windows PowerShell"
                shell_env_note = (
                    f"{shell_label} + Portable Python — "
                    "use PowerShell 7 syntax & `python`; avoid bash-only commands like `grep`/`sed`/`awk`"
                )
        else:
            if agent_shell == "pwsh":
                shell_env_note = "Linux PowerShell / Bash + Portable Python (match active shell syntax)"
            else:
                shell_env_note = "Linux GNU Bash + Portable Python (use standard bash & python3 commands)"

        sys_text = task.system_prompt.strip()
        if mode == "plan":
            sys_text += (
                "\n[CURRENT MODE: PLAN ONLY (STRICT READ-ONLY — YOU ARE NOT IN ACT MODE)]\n"
                "- MODE LOCK CONFIRMATION: You are currently locked in PLAN MODE (read-only). You are NOT in ACT mode, even if the user explicitly asks to create, write, build, edit, fix, refactor, or run a new file. Write/create/edit tools (`write_file`, `replace_in_file`, `edit_lines`, `create_directory`, `move_or_delete_file`, `run_python_eval`) DO NOT EXIST in PLAN mode and are strictly blocked.\n"
                "- ALLOWED READ-ONLY TOOLS IN PLAN MODE (14 built-in, 16 with MCP Context7): `list_dir`, `file_search`, `read_file`, `grep_search`, `run_terminal` (read-only diagnostics/version/listing only — file writes/deletes are blocked), `search_offline_docs`, `web_search`, `fetch_webpage`, `code_outline_and_check`, `inspect_workspace_image`, `manage_todo_list`, `save_verified_skill`, `read_document_markdown`, `memory_note` (+ `context7_resolve_library`, `context7_query_docs` when MCP is active).\n"
                "- If the user mentions `@filename` (e.g., `@dashboard.html`), inspect it using `read_file` or read any preloaded `@filename` block below.\n"
                "- MANDATORY DEEP RESEARCH FIRST (ONLINE vs OFFLINE vs MCP): Distinguish sources clearly — `search_offline_docs` queries local `docs_offline/docs_index.sqlite`, `context7_resolve_library`/`context7_query_docs` queries online library docs via MCP Context7, and `web_search` + `fetch_webpage` searches the live internet. Whenever the user asks for online/web research, fresh ideas, comparisons, or up-to-date references, you MUST perform thorough online verification FIRST: perform 5 to 10 total `web_search` + `fetch_webpage` checks (1-3 focused `web_search` queries covering EVERY distinct topic asked, followed by `fetch_webpage` on at least 2 to 3 distinct relevant URLs PER topic — minimum 5 full pages read in total) so every single question and detail is thoroughly verified BEFORE presenting your answer or plan. NEVER stop at search snippets alone, and NEVER write 'I will check...' without actually emitting the tool calls.\n"
                f"- Active Agent Terminal Shell: {shell_env_note}. Match every `run_terminal` command to this exact shell.\n"
                "- STRICT ANTI-HALLUCINATION & READ-ONLY RULE: NEVER call `mkdir`, `touch`, `rm`, `write_file`, `replace_in_file`, `edit_lines`, or `create_directory` in PLAN mode. NEVER try to execute or search repeatedly for a brand-new file that does not exist yet (e.g., `python new_script.py`). NEVER claim any file or folder has already been created or edited in PLAN mode.\n"
                "- SMART INTENT ROUTING (CHOOSE EXACTLY ONE PATH BASED ON THE USER'S REQUEST):\n"
                "  * PATH A — CASUAL CONVERSATION, CONCEPT EXPLANATIONS, OR PURE READ-ONLY INSPECTION (user is chatting casually, asking a general/technical question, or only asking to read/list/check existing files or run read-only diagnostics without asking to build/create/edit/fix any file):\n"
                "    - Call the allowed read-only tools first if workspace/terminal/doc verification is needed, then reply naturally, clearly, and directly in the user's language.\n"
                "    - Do NOT output `- [ ] Step ...` To-Do checkboxes, do NOT print `[CURRENT MODE: ...]` in your reply, and do NOT call `manage_todo_list`.\n"
                "  * PATH B — BUILDING, CREATING, EDITING, FIXING BUGS, REFACTORING, OR IMPROVING FILES/FEATURES (user asks to create a new file/script/page, modify existing code, fix errors, or add new features):\n"
                "    - Remember you are STILL in PLAN MODE (read-only). Do NOT attempt to create or run the new file now.\n"
                "    - Inspect existing relevant workspace files/docs first using read-only tools if needed so your plan is grounded in real paths and code.\n"
                "    - Present a clear, thorough architectural & implementation plan in prose, and ALWAYS end your response with a clean step-by-step To-Do Checklist for ACT mode using exact plain-Markdown checkboxes (one concrete file/feature action per line, no nested sub-bullets, max 40 steps, NEVER raw tool syntax like `list_dir(...)`, and NEVER inside triple-backtick code blocks), e.g.:\n"
                "  - [ ] Step 1: <exact action & target file path>\n"
                "  - [ ] Step 2: <exact action & target file path>\n"
                "    - When outputting a PATH B implementation plan, also save that checklist via `manage_todo_list` if available so the user can review and switch to ACT mode for step-by-step execution.\n"
                "- Do NOT call `memory_note` repeatedly in PLAN mode."
            )
        elif mode == "act":
            sys_text += (
                "\n[CURRENT MODE: ACT (AUTONOMOUS FULL EXECUTION — SILENT STAGING ENABLED)]\n"
                "- You have 21 built-in tools (23 with MCP Context7): `list_dir`, `file_search`, `read_file`, `grep_search`, `write_file`, `replace_in_file`, `edit_lines`, `create_directory`, `move_or_delete_file`, `run_terminal`, `run_python_eval`, `code_outline_and_check`, `inspect_workspace_image`, `read_document_markdown`, `search_offline_docs`, `web_search`, `fetch_webpage`, `manage_todo_list`, `save_verified_skill`, `memory_note`, and `update_project_memory` (+ `context7_resolve_library`, `context7_query_docs` when MCP is active).\n"
                f"- Host environment for `run_terminal`: {shell_env_note}. Verify edits directly via `run_terminal` when helpful.\n"
                "- CRITICAL AUTONOMY RULE: Silent Staging ALREADY protects all user files (the user reviews Keep/Discard after you finish). Therefore, NEVER stop to ask permission ('Adakah sesuai?', 'Adakah anda mahu saya teruskan?', 'Boleh saya edit?'). Execute ALL steps autonomously until complete!\n"
                "- STRICT ANTI-HALLUCINATION RULE: NEVER write promises like 'Saya akan mengedit sekarang...' or 'Sila tunggu...' without emitting the actual tool call in the same turn, and NEVER claim a file was edited unless a tool call returned success.\n"
                "- TO-DO STEP-BY-STEP EXECUTION: Follow the latest PLAN To-Do checklist (or user instructions) ONE pending `[ ]` item at a time — read the target file (`read_file`), apply the real edit (`write_file` / `edit_lines` / `replace_in_file`), verify completion, and move IMMEDIATELY to the next `[ ]` item without stopping or asking. Use `manage_todo_list` to track/check off completed steps when available.\n"
                "- Only give your final summary AFTER every requested step has been completed with real tool outputs."
            )
        elif mode == "ask":
            sys_text += (
                "\n[CURRENT MODE: ASK (CHAT & Q&A ONLY — NO WORKSPACE TOOLS)]\n"
                "- Answer directly, accurately, and concisely in the user's language without calling workspace file tools.\n"
                "- If the user wants to inspect files, plan a build, or edit code, tell them to switch to PLAN or ACT mode."
            )

        if is_gemma4 and thinking_on and not sys_text.startswith("<|think|>"):
            sys_text = f"<|think|>\n{sys_text}"

        messages: List[Dict[str, Any]] = [{"role": "system", "content": sys_text}]
        # Had sejarah perbualan dinamik mengikut saiz ctx semasa (output mentah tool kekal tidak disalin)
        eff_ctx = int((getattr(self, "runtime_cfg", None) or {}).get("ctx_size", 8192) or 8192)
        if eff_ctx >= 32768:
            hist_limit = 40
        elif eff_ctx >= 16384:
            hist_limit = 24
        else:
            hist_limit = 12
        for h in self.history[-hist_limit:]:
            messages.append({"role": h["role"], "content": h["content"]})

        # Mekanisme Pintar Auto-VLM: aktifkan template VLM & tandakan indeks setiap gambar secara eksplisit
        if task.images:
            model_stem = self.active_model.get("name", "")
            vlm_tpl_prompt = ""
            for tpl in load_model_prompt_templates(model_stem):
                k_low = str(tpl.get("key", "")).lower()
                if "vlm_visual" in k_low or "vlm" in k_low:
                    vlm_tpl_prompt = str(tpl.get("prompt", "")).strip()
                    break

            if vlm_tpl_prompt and vlm_tpl_prompt not in messages[0]["content"]:
                messages[0]["content"] += f"\n\n[ACTIVE MODEL VLM SPECIALIST INSTRUCTIONS]:\n{vlm_tpl_prompt}"

            attached_imgs = task.images[:5]
            n_imgs = len(attached_imgs)
            user_content: Any = [
                {
                    "type": "text",
                    "text": (
                        f"[CURRENT TURN VISUAL INPUT: EXACTLY {n_imgs} IMAGE(S) ATTACHED — Image 1 to Image {n_imgs}. "
                        f"Analyze ONLY these {n_imgs} image(s) in strict order and ignore image counts from previous messages.]"
                    ),
                }
            ]
            for idx, img in enumerate(attached_imgs, start=1):
                mime = img.get("mime", "image/png")
                img_name = img.get("name", f"image_{idx}.png")
                data_uri = f"data:{mime};base64,{img['b64']}"
                user_content.append({"type": "text", "text": f"[Image {idx} of {n_imgs}: {img_name}]"})
                user_content.append({"type": "image_url", "image_url": {"url": data_uri}})
            user_content.append({"type": "text", "text": f"[USER REQUEST]:\n{task.prompt}"})
        else:
            user_content = task.prompt

        # Gaya Cline/Copilot: Peta workspace + @mention kekal dalam sejarah perbualan
        if task.workspace_path and mode in ("plan", "act"):
            try:
                ws_root = validate_workspace_dir(task.workspace_path)
                rules_file = ws_root / "llm_rules.md"
                if rules_file.exists() and rules_file.is_file():
                    rules_txt = rules_file.read_text(encoding="utf-8", errors="ignore").strip()[:3000]
                    if rules_txt:
                        messages[0]["content"] += f"\n\n[MANDATORY WORKSPACE RULES FROM llm_rules.md]:\n{rules_txt}"

                ctx_limit = int(self.runtime_cfg.get("ctx_size", 8192) or 8192)
                char_allowance = max(2500, min(18000, int(ctx_limit * 0.6)))
                tree_lines = []
                for item in sorted(ws_root.rglob("*")):
                    if any(part.startswith(".") or part in ("__pycache__", "node_modules", "venv") for part in item.parts):
                        continue
                    if item.is_file():
                        rel_p = item.relative_to(ws_root).as_posix()
                        sz_kb = round(item.stat().st_size / 1024, 1)
                        tree_lines.append(f"- {rel_p} ({sz_kb} KB)")
                    if len(tree_lines) >= 60:
                        break
                if tree_lines:
                    messages[0]["content"] += (
                        f"\n\n[ACTIVE WORKSPACE DIRECTORY ({ws_root})]:\n"
                        + "\n".join(tree_lines)
                        + "\n(Use exact relative filenames without '@' when calling read_file, write_file, or replace_in_file.)"
                    )

                mentioned_files = list(dict.fromkeys(re.findall(r"(?<![\w.-])@([a-zA-Z0-9_./\\-]+\.[a-zA-Z0-9]{1,10})", task.prompt or "")))
                preloaded_blocks = []
                used_preload = 0
                for rel_name in mentioned_files[:4]:
                    clean_rel = rel_name.replace("\\", "/").lstrip("/")
                    cand = (ws_root / clean_rel).resolve()
                    if str(cand).startswith(str(ws_root)) and cand.exists() and cand.is_file():
                        rem = char_allowance - used_preload
                        if rem < 500:
                            break
                        f_txt = cand.read_text(encoding="utf-8", errors="ignore")[:rem]
                        used_preload += len(f_txt)
                        preloaded_blocks.append(f"--- WORKSPACE FILE: {clean_rel} ---\n{f_txt}")
                if preloaded_blocks:
                    attached_str = "\n\n[ATTACHED FILE CONTEXT]:\n" + "\n\n".join(preloaded_blocks)
                    if isinstance(user_content, str):
                        user_content += attached_str
                    elif isinstance(user_content, list):
                        user_content.append({"type": "text", "text": attached_str})
            except Exception:
                pass

        messages.append({"role": "user", "content": user_content})
        from mcp.mcp_store import is_server_enabled
        _mcp_ok = bool(task.auto_approve.get("use_mcp", False)) and is_server_enabled("context7")
        tools_schema = [] if task.images else get_tools_for_mode(mode, include_mcp=_mcp_ok)
        if _mcp_ok and not task.images:
            messages.append({
                "role": "system",
                "content": (
                    "[ACTIVE MCP: Context7 Live Docs]\n"
                    "Live up-to-date official library documentation is ENABLED in this session:\n"
                    "1. context7_resolve_library(library_name, query) -> find exact library_id (e.g. /websites/fastapi_tiangolo).\n"
                    "2. context7_query_docs(library_id, query, language?, version?, offset=0) -> fetch official docs & code snippets (4,000 chars/step; use next_offset if truncated).\n"
                    "Use Context7 proactively for version-specific APIs, setup steps, or current library docs. Fall back to web_search if offline."
                ),
            })

        t0 = time.perf_counter()
        completed_thoughts: List[str] = []
        clean_answer = ""
        last_tps = 0.0
        active_tier = str(self.runtime_cfg.get("ram_tier", self.hw.get("recommended_ram_tier", "8")))
        active_ram_prof = PRESETS.get("ram_profiles", {}).get(active_tier, {})
        total_tool_char_cap = int(active_ram_prof.get("tool_total_chars", 6000))
        max_steps = 1 if mode == "ask" else max(1, min(40, int(task.max_steps or 15)))
        sig_counts: Dict[str, int] = {}
        tool_fail_streak: Dict[str, int] = {}
        consecutive_sig = ""
        consecutive_count = 0
        unresolved_failure: Optional[Dict[str, str]] = None
        json_recovery_count = 0
        max_json_recovery = 2
        auto_continue_count = 0
        max_auto_continue = 3
        failure_recovery_count = 0
        max_failure_recovery = 2
        if mode != "ask":
            try:
                from app.tools.skill_memory import format_skill_hints
                skill_note = format_skill_hints(task.prompt)
                if skill_note:
                    messages.append({"role": "system", "content": skill_note})
            except Exception:
                pass

        async with httpx.AsyncClient(timeout=300.0) as client:
            for step_idx in range(1, max_steps + 1):
                if task.cancel_requested:
                    clean_answer = (clean_answer or "") + "\n[Tugasan dihentikan oleh pengguna. Model kekal aktif di dalam RAM.]"
                    break
                task.current_step = step_idx
                active_mp = self.active_model.get("model_presets") or {}
                supports_thinking = active_mp.get("supports_thinking", True) is not False
                # Gabung semua mesej system ke indeks 0 (elak ralat Jinja Qwen3.5)
                _sys_parts: List[str] = []
                _non_sys_msgs: List[Dict[str, Any]] = []
                for _m in messages:
                    if isinstance(_m, dict) and _m.get("role") == "system":
                        _c = _m.get("content", "")
                        if isinstance(_c, list):
                            _txt = "\n".join(
                                str(x.get("text", "")).strip()
                                for x in _c
                                if isinstance(x, dict) and x.get("type") == "text" and str(x.get("text", "")).strip()
                            )
                            if _txt:
                                _sys_parts.append(_txt)
                        elif str(_c).strip():
                            _sys_parts.append(str(_c).strip())
                    else:
                        _non_sys_msgs.append(_m)
                _norm_messages = (
                    [{"role": "system", "content": "\n\n".join(_sys_parts)}] + _non_sys_msgs
                    if _sys_parts
                    else _non_sys_msgs
                )

                # Auto-trim konteks pintar (elak HTTP 400 exceed_context_size_error semasa ACT panjang)
                _safe_ctx_chars = max(6000, int(eff_ctx * 0.72 * 3))
                def _msg_chars(_ml: List[Dict[str, Any]]) -> int:
                    _tot = 0
                    for _x in _ml:
                        _c = _x.get("content", "")
                        _tot += len(json.dumps(_c, ensure_ascii=False)) if isinstance(_c, list) else len(str(_c))
                        if _x.get("tool_calls"):
                            _tot += len(json.dumps(_x.get("tool_calls"), ensure_ascii=False))
                    return _tot

                if _msg_chars(_norm_messages) > _safe_ctx_chars:
                    # Fasa A: Padatkan output alat lama dahulu (kekalkan 4 mesej terkini penuh)
                    _keep_tail = max(1, len(_norm_messages) - 4)
                    for _idx in range(1, _keep_tail):
                        _m = _norm_messages[_idx]
                        if _m.get("role") == "tool":
                            _tc = str(_m.get("content", ""))
                            if len(_tc) > 500:
                                _m["content"] = _tc[:240] + "\n...[dipendekkan automatik untuk jimat konteks]...\n" + _tc[-160:]
                    # Fasa B: Jika masih melebihi had, gugurkan mesej lama TETAPI lindungi mesej user terakhir
                    while _msg_chars(_norm_messages) > _safe_ctx_chars and len(_norm_messages) > 4:
                        _start = 1 if _norm_messages[0].get("role") == "system" else 0
                        _user_idxs = [i for i, m in enumerate(_norm_messages) if m.get("role") == "user"]
                        _last_user_idx = _user_idxs[-1] if _user_idxs else -1
                        _drop_idx = None
                        for _ci in range(_start, len(_norm_messages) - 2):
                            if _ci != _last_user_idx:
                                _drop_idx = _ci
                                break
                        if _drop_idx is None:
                            break
                        _norm_messages.pop(_drop_idx)
                    # Jaminan Jinja Qwen3.5: wajib ada sekurang-kurangnya 1 mesej role="user"
                    if not any(m.get("role") == "user" for m in _norm_messages):
                        _ins = 1 if (_norm_messages and _norm_messages[0].get("role") == "system") else 0
                        _norm_messages.insert(_ins, {"role": "user", "content": str(task.prompt or "Continue the active task.")[:2000]})
                    print(f"[AUTO-TRIM] step={step_idx} msgs={len(_norm_messages)} chars={_msg_chars(_norm_messages)}/{_safe_ctx_chars}", flush=True)

                # Penapis protokol standard: elak HTTP 400 'Cannot continue an assistant message that contains tool calls.'
                _sanitized_msgs: List[Dict[str, Any]] = []
                _mi = 0
                while _mi < len(_norm_messages):
                    _cur = _norm_messages[_mi]
                    _role = _cur.get("role")
                    _tcs = _cur.get("tool_calls") if _role == "assistant" else None
                    if _tcs:
                        _mj = _mi + 1
                        _tool_replies: List[Dict[str, Any]] = []
                        while _mj < len(_norm_messages) and _norm_messages[_mj].get("role") == "tool":
                            _tool_replies.append(_norm_messages[_mj])
                            _mj += 1
                        _replied_ids = {str(_tr.get("tool_call_id", "")) for _tr in _tool_replies if _tr.get("tool_call_id")}
                        _matched_tcs = [
                            _tc for _tc in _tcs
                            if isinstance(_tc, dict) and str(_tc.get("id", "")) in _replied_ids
                        ]
                        _matched_ids = {str(_tc.get("id", "")) for _tc in _matched_tcs}
                        _matched_replies = [
                            _tr for _tr in _tool_replies
                            if str(_tr.get("tool_call_id", "")) in _matched_ids
                        ]
                        if _matched_tcs and _matched_replies:
                            _clean_asst: Dict[str, Any] = dict(_cur)
                            _clean_asst["tool_calls"] = _matched_tcs
                            _sanitized_msgs.append(_clean_asst)
                            _sanitized_msgs.extend(_matched_replies)
                        elif str(_cur.get("content", "")).strip():
                            _sanitized_msgs.append({"role": "assistant", "content": _cur["content"]})
                        _mi = _mj
                        continue
                    if _role == "tool":
                        _mi += 1
                        continue
                    _sanitized_msgs.append(_cur)
                    _mi += 1
                if _sanitized_msgs and _sanitized_msgs[-1].get("role") == "assistant" and _sanitized_msgs[-1].get("tool_calls"):
                    _last = dict(_sanitized_msgs[-1])
                    _last.pop("tool_calls", None)
                    if str(_last.get("content", "")).strip():
                        _sanitized_msgs[-1] = _last
                    else:
                        _sanitized_msgs.pop()
                _norm_messages = _sanitized_msgs

                _eff_max_tokens = int(p.get("max_tokens", 2048))
                _mp_tok_cap = active_mp.get("max_output_tokens_cap")
                if _mp_tok_cap is not None:
                    try:
                        _cap_val = int(_mp_tok_cap)
                        if _cap_val >= 256:
                            _eff_max_tokens = min(_eff_max_tokens, _cap_val)
                    except Exception:
                        pass

                if step_idx == 1 and not any("[[DEBUG_BG_PROMPT_START]]" in c for c in completed_thoughts):
                    _dbg_sys = (
                        str(_norm_messages[0].get("content", ""))
                        if _norm_messages and _norm_messages[0].get("role") == "system"
                        else ""
                    )
                    _dbg_hdr = f"mode={mode.upper()} | ctx={eff_ctx} | max_tok={_eff_max_tokens} | thinking={'ON' if thinking_on else 'OFF'} | msgs={len(_norm_messages)} | temp={p.get('temperature', 1.0)}"
                    _dbg_body = _dbg_sys
                    completed_thoughts.insert(0, f"[[DEBUG_BG_PROMPT_START]]\n{_dbg_hdr}\n---\n{_dbg_body}\n[[DEBUG_BG_PROMPT_END]]")

                payload: Dict[str, Any] = {
                    "messages": _norm_messages,
                    "temperature": float(p.get("temperature", 1.0)),
                    "top_p": float(p.get("top_p", 0.95)),
                    "top_k": int(p.get("top_k", 64)),
                    "repeat_penalty": float(p.get("repeat_penalty", 1.05)),
                    "presence_penalty": float(p.get("presence_penalty", 0.0)),
                    "max_tokens": _eff_max_tokens,
                    "cache_prompt": not self.force_fresh_cache,
                    "stream": True,
                    "stream_options": {"include_usage": True},
                }
                if supports_thinking:
                    payload["chat_template_kwargs"] = {"enable_thinking": thinking_on}
                if tools_schema:
                    payload["tools"] = tools_schema

                self.force_fresh_cache = False
                step_t0 = time.perf_counter()
                raw_reply = ""
                reasoning_buf = ""
                streamed_tokens = 0
                native_calls_map: Dict[int, Dict[str, Any]] = {}
                stream_aborted_reason = ""
                stream_aborted_detail = ""
                live_tc_note = ""
                last_tc_progress_len = 0

                async with client.stream("POST", f"{LLAMA_BASE_URL}/v1/chat/completions", json=payload) as resp:
                    if resp.status_code != 200:
                        err_body = (await resp.aread()).decode("utf-8", errors="ignore")
                        if "Failed to parse tool call arguments as JSON" in err_body and json_recovery_count < max_json_recovery and step_idx < max_steps:
                            json_recovery_count += 1
                            completed_thoughts.append(f"[AUTO-RECOVERY {json_recovery_count}/{max_json_recovery}] JSON tool call terpotong/rosak — meminta model menulis semula fail lebih ringkas.")
                            messages.append({
                                "role": "user",
                                "content": "Your previous tool call JSON was truncated or malformed (too long or unescaped quotes). Write a cleaner, shorter file (under 6,000 chars, compact inline SVG) and continue completing the remaining To-Do steps.",
                            })
                            continue
                        raise RuntimeError(f"Ralat llama-server ({resp.status_code}): {err_body[:500]}")

                    async for line in resp.aiter_lines():
                        if task.cancel_requested:
                            break
                        if not line or not line.startswith("data: "):
                            continue
                        chunk_str = line[6:].strip()
                        if chunk_str == "[DONE]":
                            break
                        try:
                            chunk = json.loads(chunk_str)
                        except Exception:
                            continue

                        if isinstance(chunk, dict) and chunk.get("error"):
                            _sse_err = chunk.get("error")
                            _sse_msg = str(_sse_err.get("message") if isinstance(_sse_err, dict) else _sse_err)
                            if "parse tool call" in _sse_msg.lower() or "json" in _sse_msg.lower():
                                stream_aborted_reason = "sse_tool_json_error"
                                stream_aborted_detail = _sse_msg[:180]
                                break
                            raise RuntimeError(f"Ralat strim llama-server: {_sse_msg[:500]}")

                        usage = chunk.get("usage") or {}
                        if usage.get("total_tokens"):
                            task.ctx_used_tokens = int(usage["total_tokens"])
                            self.last_ctx_used = task.ctx_used_tokens

                        timings = chunk.get("timings") or {}
                        if timings.get("predicted_per_second"):
                            last_tps = float(timings["predicted_per_second"])
                        if timings.get("prompt_n") is not None and timings.get("predicted_n") is not None:
                            tok_sum = int(timings["prompt_n"]) + int(timings["predicted_n"])
                            if tok_sum > 0:
                                task.ctx_used_tokens = tok_sum
                                self.last_ctx_used = tok_sum

                        choices = chunk.get("choices") or []
                        if not choices:
                            continue
                        delta = choices[0].get("delta") or {}

                        if delta.get("reasoning_content"):
                            reasoning_buf += delta["reasoning_content"]
                            streamed_tokens += 1
                        if delta.get("content"):
                            raw_reply += delta["content"]
                            streamed_tokens += 1
                            _tc_open = raw_reply.rfind("<tool_call>")
                            _tc_close = raw_reply.rfind("</tool_call>")
                            if _tc_open != -1 and _tc_open > _tc_close:
                                _raw_tc_len = len(raw_reply) - _tc_open
                                if _raw_tc_len > 18000:
                                    stream_aborted_reason = "runaway_tool_json"
                                    stream_aborted_detail = f"<tool_call> mentah ({_raw_tc_len} aksara)"
                                    break
                                if _raw_tc_len - last_tc_progress_len >= 512:
                                    last_tc_progress_len = _raw_tc_len
                                    live_tc_note = f"[Menjana hujah alat (<tool_call>) — {_raw_tc_len:,} aksara...]"

                        for tc in delta.get("tool_calls") or []:
                            c_idx = int(tc.get("index", 0))
                            if c_idx not in native_calls_map:
                                native_calls_map[c_idx] = {
                                    "id": tc.get("id") or f"call_{step_idx}_{c_idx}",
                                    "type": "function",
                                    "function": {"name": "", "arguments": ""},
                                }
                            if tc.get("id"):
                                native_calls_map[c_idx]["id"] = tc["id"]
                            fn_delta = tc.get("function") or {}
                            if fn_delta.get("name"):
                                native_calls_map[c_idx]["function"]["name"] += fn_delta["name"]
                            if fn_delta.get("arguments"):
                                native_calls_map[c_idx]["function"]["arguments"] += fn_delta["arguments"]
                                _fn_name = native_calls_map[c_idx]["function"]["name"] or "tool"
                                _arg_len = len(native_calls_map[c_idx]["function"]["arguments"])
                                if _arg_len > 16000:
                                    stream_aborted_reason = "runaway_tool_json"
                                    stream_aborted_detail = f"{_fn_name} ({_arg_len:,} aksara)"
                                    break
                                if _arg_len - last_tc_progress_len >= 512:
                                    last_tc_progress_len = _arg_len
                                    live_tc_note = f"[Menjana hujah alat: {_fn_name} — {_arg_len:,} aksara...]"
                        if stream_aborted_reason:
                            break

                        # Kemas kini paparan thinking secara langsung semasa penstriman berjalan (terasing ikut model)
                        is_qwen35 = "qwen3.5" in (self.active_model.get("name", "").lower()) or "qwen3_5" in (self.active_model.get("name", "").lower())
                        if is_qwen35:
                            live_step_thought, live_step_ans = self._extract_qwen35_live_stream_parts(raw_reply, reasoning_buf, thinking_on=thinking_on)
                        else:
                            live_step_thought, live_step_ans = self._extract_live_stream_parts(raw_reply, reasoning_buf)
                        if live_tc_note:
                            live_step_thought = f"{live_step_thought}\n{live_tc_note}".strip() if live_step_thought else live_tc_note
                        prefix_thought = "\n---\n".join(completed_thoughts)
                        task.thought = f"{prefix_thought}\n---\n{live_step_thought}".strip(" -\n") if prefix_thought and live_step_thought else (live_step_thought or prefix_thought)
                        live_clean_ans = re.sub(r"<tool_call>.*?(?:</tool_call>|$)", "", live_step_ans or "", flags=re.DOTALL).strip()
                        if live_clean_ans:
                            task.answer = live_clean_ans

                if stream_aborted_reason:
                    if json_recovery_count < max_json_recovery and step_idx < max_steps:
                        json_recovery_count += 1
                        completed_thoughts.append(
                            f"[WATCHDOG {json_recovery_count}/{max_json_recovery}] Strim alat dihentikan awal: {stream_aborted_detail} — meminta model menulis semula fail lebih ringkas."
                        )
                        messages.append({
                            "role": "user",
                            "content": (
                                f"Your previous tool call ({stream_aborted_detail}) was aborted early because its JSON arguments exceeded the safe limit or were malformed (likely a runaway SVG/code loop). "
                                "Do NOT output huge inline SVGs or repeat patterns. Write a compact, clean file (under 6,000 chars) or split large assets into smaller steps, then continue the remaining To-Do steps."
                            ),
                        })
                        continue
                    completed_thoughts.append(
                        f"[WATCHDOG BERHENTI] Strim alat dihentikan: {stream_aborted_detail} (had pemulihan {max_json_recovery}/{max_json_recovery} dicapai)."
                    )
                    clean_answer = (
                        f"Tugasan dihentikan dengan selamat kerana model menjana hujah alat terlalu panjang/berulang "
                        f"({stream_aborted_detail}). Fail separuh siap tidak ditulis untuk mengelakkan kerosakan."
                    )
                    break

                step_elapsed = max(0.001, time.perf_counter() - step_t0)
                if last_tps <= 0 and streamed_tokens > 0:
                    last_tps = round(streamed_tokens / step_elapsed, 2)

                is_qwen35 = "qwen3.5" in (self.active_model.get("name", "").lower()) or "qwen3_5" in (self.active_model.get("name", "").lower())
                thought, parsed_text = (
                    self._parse_qwen35_output(raw_reply, thinking_on=thinking_on, has_reasoning_buf=bool(reasoning_buf.strip()))
                    if is_qwen35
                    else self._parse_gemma4_output(raw_reply)
                )
                if reasoning_buf.strip():
                    thought = f"{reasoning_buf.strip()}\n{thought}".strip() if thought else reasoning_buf.strip()
                if thought:
                    completed_thoughts.append(thought)

                # Hantar output ke parser terasing mengikut model aktif (tool_parsers/<model_stem>.py)
                native_calls = [native_calls_map[k] for k in sorted(native_calls_map.keys())]
                model_stem = self.active_model.get("name", "")
                parsed_calls, parsed_text = dispatch_model_tool_parser(
                    model_stem,
                    parsed_text,
                    native_calls,
                    step_idx,
                )

                if task.cancel_requested:
                    clean_answer = parsed_text or "[Tugasan dihentikan oleh pengguna. Model kekal aktif di dalam RAM.]"
                    break

                if not parsed_calls or mode == "ask":
                    if mode in ("plan", "act") and not unresolved_failure and step_idx < max_steps:
                        _rg_count = sum(
                            1 for _m in messages
                            if isinstance(_m, dict)
                            and _m.get("role") == "user"
                            and str(_m.get("content", "")).startswith("[RESEARCH GATE")
                        )
                        if _rg_count < 2:
                            _ws_groups: List[Dict[str, Any]] = []
                            _all_ws_urls: List[str] = []
                            _fetched_urls: set[str] = set()
                            _fetch_ok_calls = 0
                            _had_empty_ws = False
                            _c7_resolved = False
                            _c7_queried = False
                            for _lg in task.tool_logs:
                                if not isinstance(_lg, dict):
                                    continue
                                _lt = _lg.get("tool")
                                _raw_lr = _lg.get("result")
                                _lr: Dict[str, Any] = _raw_lr if isinstance(_raw_lr, dict) else {}
                                _raw_la = _lg.get("args")
                                _la: Dict[str, Any] = _raw_la if isinstance(_raw_la, dict) else {}
                                if _lt == "web_search":
                                    if _lr.get("status") == "online":
                                        _grp_q = str(_la.get("query") or _lr.get("query") or "web").strip()
                                        _grp_urls: List[str] = []
                                        _res_list = _lr.get("results")
                                        if isinstance(_res_list, list):
                                            for _it in _res_list:
                                                if isinstance(_it, dict):
                                                    _u = str(_it.get("url") or "").strip()
                                                    if _u.startswith(("http://", "https://")):
                                                        if _u not in _grp_urls:
                                                            _grp_urls.append(_u)
                                                        if _u not in _all_ws_urls:
                                                            _all_ws_urls.append(_u)
                                        if _grp_urls:
                                            _ws_groups.append({"query": _grp_q, "urls": _grp_urls})
                                    elif _lr.get("status") == "online_no_results":
                                        _had_empty_ws = True
                                elif _lt == "fetch_webpage":
                                    _fu = str(_la.get("url") or _lr.get("url") or "").strip()
                                    if _fu:
                                        _fetched_urls.add(_fu)
                                    if _lr.get("status") == "ok":
                                        _fetch_ok_calls += 1
                                elif _lt == "context7_resolve_library" and _lr.get("status") == "ok":
                                    _c7_resolved = True
                                elif _lt == "context7_query_docs":
                                    _c7_queried = True

                            _prompt_low = (task.prompt or "").lower()
                            _wants_online = bool(
                                re.search(
                                    r"\b(cari\s+online|search\s+online|carian\s+online|carian\s+web|online|internet|web\s*search|terkini|terbaharu|latest|free\s*tier|freetier)\b",
                                    _prompt_low,
                                )
                            ) and not bool(re.search(r"\b(offline|luar\s+talian)\b", _prompt_low))
                            _multi_topic = bool(
                                re.search(r"\b(dan\s+juga|serta\s+pasal|dan\s+pasal|bandingkan|vs\.?|and\s+also)\b", _prompt_low)
                            )

                            # Gerbang 1: Pengguna minta carian online tetapi model belum panggil web_search/fetch/context7 langsung
                            if _wants_online and not _ws_groups and not _had_empty_ws and not _fetched_urls and not _c7_queried:
                                task.answer = "⏳ Sedang menjalankan carian internet rasmi..."
                                if parsed_text:
                                    messages.append({"role": "assistant", "content": parsed_text})
                                messages.append({
                                    "role": "user",
                                    "content": (
                                        f"[RESEARCH GATE {_rg_count + 1}/2] STOP: You answered from memory WITHOUT calling `web_search` or `fetch_webpage`! "
                                        "Never claim you verified online when 0 web tools were called. "
                                        "Call `web_search` RIGHT NOW with short English queries (emit ONE separate `web_search` call per distinct service/topic asked by the user), "
                                        "then read the returned official pages with `fetch_webpage` before writing your final answer."
                                    ),
                                })
                                continue

                            # Gerbang 2: Pengguna tanya 2+ topik tetapi model baru cari 1 topik sahaja
                            if _wants_online and _multi_topic and len(_ws_groups) == 1 and _rg_count == 0:
                                task.answer = "⏳ Sedang menyemak topik kedua secara online..."
                                _only_q = str(_ws_groups[0]["query"])
                                _rem_first = [_u for _u in _ws_groups[0]["urls"] if _u not in _fetched_urls][:2]
                                _extra_u = ("\nYou can also fetch these pages in parallel:\n" + "\n".join(f"- {_u}" for _u in _rem_first)) if _rem_first else ""
                                if parsed_text:
                                    messages.append({"role": "assistant", "content": parsed_text})
                                messages.append({
                                    "role": "user",
                                    "content": (
                                        f"[RESEARCH GATE {_rg_count + 1}/2] The user asked about MULTIPLE topics, but you only ran `web_search` for ONE topic (`{_only_q}`). "
                                        "Do NOT answer the other topic(s) from memory! "
                                        f"Call `web_search` RIGHT NOW for the remaining unsearched topic(s) from the user's prompt.{_extra_u}"
                                    ),
                                })
                                continue

                            # Gerbang 3: Wajib baca sekurang-kurangnya 2 halaman per topik (kira juga bacaan offset penuh) dan tamat pantas bila cukup
                            _per_topic_min = 2
                            _total_target = min(max(2, len(_ws_groups) * 2), len(_all_ws_urls))
                            _uncovered_topics: List[str] = []
                            _seen_uncov_q: set[str] = set()
                            _prioritized_picks: List[str] = []
                            _seen_picks: set[str] = set()

                            for _rank_i in range(3):
                                for _grp in _ws_groups:
                                    _g_urls: List[str] = _grp["urls"]
                                    _g_q = str(_grp["query"])
                                    _g_fetched = sum(1 for _u in _g_urls if _u in _fetched_urls)
                                    # Jika 1 topik sahaja dan sudah buat >=2 panggilan fetch_webpage berjaya (cth. baca offset 0 + offset 3892), anggap cukup
                                    if len(_ws_groups) == 1 and _fetch_ok_calls >= 2:
                                        _g_fetched = max(_g_fetched, 2)
                                    _g_need = min(_per_topic_min, len(_g_urls))
                                    if _g_fetched < _g_need:
                                        if _g_q not in _seen_uncov_q:
                                            _seen_uncov_q.add(_g_q)
                                            _uncovered_topics.append(f"{_g_q} ({_g_fetched}/{_g_need})")
                                        _g_rem = [_u for _u in _g_urls if _u not in _fetched_urls and _u not in _seen_picks]
                                        if _rank_i < len(_g_rem):
                                            _u_pick = _g_rem[_rank_i]
                                            _seen_picks.add(_u_pick)
                                            _prioritized_picks.append(f"- [{_g_q}] {_u_pick}")

                            _effective_fetched = max(len(_fetched_urls), _fetch_ok_calls) if len(_ws_groups) == 1 else len(_fetched_urls)
                            if _prioritized_picks and (_uncovered_topics or _effective_fetched < _total_target):
                                task.answer = "⏳ Sedang membaca halaman rujukan rasmi untuk melengkapkan jawapan..."
                                _pick_list = "\n".join(_prioritized_picks[:4])
                                _gap_note = f" Uncovered topic(s): {', '.join(_uncovered_topics)}." if _uncovered_topics else ""
                                if parsed_text:
                                    messages.append({"role": "assistant", "content": parsed_text})
                                messages.append({
                                    "role": "user",
                                    "content": (
                                        f"[RESEARCH GATE {_rg_count + 1}/2] Your online research is incomplete "
                                        f"({_effective_fetched}/{_total_target} pages fetched).{_gap_note} "
                                        "Call `fetch_webpage` on the prioritized URLs below RIGHT NOW (2-3 in parallel), then write your final complete answer:\n"
                                        f"{_pick_list}"
                                    ),
                                })
                                continue
                            if not _ws_groups and _had_empty_ws and _rg_count == 0:
                                task.answer = "⏳ Cuba semula carian internet dengan kata kunci lebih ringkas..."
                                if parsed_text:
                                    messages.append({"role": "assistant", "content": parsed_text})
                                messages.append({
                                    "role": "user",
                                    "content": (
                                        f"[RESEARCH GATE {_rg_count + 1}/2] Your previous `web_search` returned 0 results because the query was too long or specific. "
                                        "Retry `web_search` RIGHT NOW using shorter, simpler 3 to 4 word keywords, then fetch the returned pages with `fetch_webpage`."
                                    ),
                                })
                                continue
                            if _c7_resolved and not _c7_queried:
                                task.answer = "⏳ Sedang mengambil dokumentasi penuh melalui MCP Context7..."
                                if parsed_text:
                                    messages.append({"role": "assistant", "content": parsed_text})
                                messages.append({
                                    "role": "user",
                                    "content": (
                                        f"[RESEARCH GATE {_rg_count + 1}/2] You called `context7_resolve_library` and obtained a library ID, "
                                        "but you have NOT called `context7_query_docs` yet. "
                                        "Call `context7_query_docs` with the resolved `library_id` (e.g., `/org/project`) and a specific query RIGHT NOW before answering."
                                    ),
                                })
                                continue
                    if (
                        mode == "act"
                        and not unresolved_failure
                        and auto_continue_count < max_auto_continue
                        and step_idx < max_steps
                        and re.search(r"(?m)^\s*(?:[-*+]|\d+[.)])?\s*\[\s*\]\s+", parsed_text or "")
                    ):
                        auto_continue_count += 1
                        if parsed_text:
                            messages.append({"role": "assistant", "content": parsed_text})
                        messages.append({
                            "role": "user",
                            "content": (
                                f"[AUTO-CONTINUE {auto_continue_count}/{max_auto_continue}] "
                                "You wrote a pending `[ ]` To-Do step as plain text WITHOUT calling any tool. "
                                "Do NOT repeat the checklist text or ask permission — emit the actual tool call "
                                "(e.g., `write_file`, `replace_in_file`, `run_terminal`) for that step RIGHT NOW."
                            ),
                        })
                        continue
                    if (
                        mode != "ask"
                        and unresolved_failure
                        and failure_recovery_count < max_failure_recovery
                        and step_idx < max_steps
                    ):
                        failure_recovery_count += 1
                        if parsed_text:
                            messages.append({"role": "assistant", "content": parsed_text})
                        if mode == "plan":
                            rec_msg = (
                                f"[PLAN MODE CONFIRMATION {failure_recovery_count}/{max_failure_recovery}] "
                                f"Tool `{unresolved_failure['tool']}` failed/was blocked ({unresolved_failure['summary']}). "
                                "REMINDER: You are STILL in PLAN MODE (READ-ONLY). You CANNOT create, edit, or execute uncreated files in PLAN mode — write tools only exist in ACT mode. "
                                "NEVER claim a file was created or edited. Stop retrying failed commands and immediately output your complete architectural plan ending with plain Markdown `- [ ] Step 1: ...` To-Do checkboxes so the user can switch to ACT mode."
                            )
                        else:
                            rec_msg = (
                                f"[RECOVERY REQUIRED {failure_recovery_count}/{max_failure_recovery}] "
                                f"Tool `{unresolved_failure['tool']}` previously failed with: "
                                f"{unresolved_failure['summary']}. "
                                "Do NOT claim completion yet. Inspect the target file or error first "
                                "(read_file / list_dir), fix the root issue, and verify using a tool."
                            )
                        messages.append({"role": "user", "content": rec_msg})
                        continue
                    clean_answer = parsed_text
                    break

                # Hadkan bilangan panggilan tool per langkah (1-40, lalai 15)
                cap_tools = max(1, min(40, int(task.max_tools_per_step or 15)))
                parsed_calls = parsed_calls[:cap_tools]

                # Simpan mesej assistant lengkap dengan tool_calls supaya model tahu langkah ini sudah dibuat
                asst_msg: Dict[str, Any] = {"role": "assistant", "content": parsed_text or ""}
                if native_calls:
                    _parsed_ids = {str(c.get("id", "")) for c in parsed_calls if isinstance(c, dict)}
                    _kept_native = [nc for nc in native_calls[:cap_tools] if str(nc.get("id", "")) in _parsed_ids]
                    if _kept_native:
                        asst_msg["tool_calls"] = _kept_native
                messages.append(asst_msg)

                for call in parsed_calls:
                    t_name = call["name"]
                    t_args = call["arguments"]
                    sig = f"{t_name}:{json.dumps(t_args, sort_keys=True)}"

                    # Asingkan To-Do sebenar (PLAN/manage_todo_list) daripada log Tools Calling
                    todo_entry = {"status": "running"}

                    if sig == consecutive_sig:
                        consecutive_count += 1
                    else:
                        consecutive_sig = sig
                        consecutive_count = 1
                    sig_counts[sig] = sig_counts.get(sig, 0) + 1

                    # Sekat jika 5 kali berturut-turut sama tanpa pembaikan
                    if consecutive_count >= 5:
                        if mode == "plan":
                            loop_override = (
                                f"CRITICAL STOP — PLAN MODE CONFIRMATION: You are STILL in PLAN MODE (READ-ONLY) and repeated `{t_name}` 5 times without progress. "
                                "File creation/editing tools (`write_file`, `replace_in_file`, `edit_lines`, `create_directory`) are ONLY available in ACT mode. "
                                "STOP calling tools immediately and output your complete architectural plan ending with plain Markdown `- [ ] Step 1: ...` To-Do checkboxes so the user can switch to ACT mode."
                            )
                        else:
                            loop_override = (
                                f"CRITICAL STOP: You repeated `{t_name}` 5 times with the exact same arguments and failed to progress. "
                                "DO NOT call this tool again with the same inputs. Immediately change your strategy: "
                                "use `read_file` to inspect the broken code, rewrite/fix it with `write_file`, or report the exact error honestly to the user."
                            )
                        tool_res = {
                            "error": "Loop limit reached: identical tool call repeated 5 times consecutively without resolving the issue.",
                            "MANDATORY_ENGLISH_OVERRIDE": loop_override,
                        }
                        todo_entry["status"] = "error"
                        if consecutive_count >= 7:
                            task.tool_logs.append({"step": step_idx, "tool": t_name, "args": t_args, "result": tool_res})
                            break
                    else:
                        perm = check_permission(mode, t_name, task.auto_approve)

                        if perm == "deny":
                            tool_res = {
                                "error": f"BLOCKED: '{t_name}' is an ACT-only tool and is NOT allowed in {mode.upper()} mode.",
                                "PLAN_MODE_CONFIRMATION": (
                                    f"SYSTEM CONFIRMATION: You are STILL in {mode.upper()} MODE (READ-ONLY). "
                                    f"The tool `{t_name}` is ONLY available in ACT mode and cannot execute here. "
                                    "DO NOT retry write/edit/create tools or pretend the file was created. "
                                    "Immediately output your complete architectural plan ending with plain Markdown `- [ ] Step 1: ...` To-Do checkboxes so the user can review and switch to ACT mode."
                                ),
                            }
                            todo_entry["status"] = "error"
                        elif perm == "ask_user":
                            # Jeda tugasan dan minta kelulusan manual daripada pengguna di WebUI
                            task.status = "awaiting_approval"
                            task.pending_tool = {"name": t_name, "arguments": t_args}
                            task.approval_event = asyncio.Event()
                            task.approval_granted = False
                            await task.approval_event.wait()
                            task.status = "running"
                            task.pending_tool = None

                            if task.cancel_requested:
                                tool_res = {"status": "cancelled_by_user", "message": "Tugasan dihentikan oleh pengguna."}
                                todo_entry["status"] = "error"
                            elif task.approval_granted:
                                try:
                                    tool_res = await execute_single_tool(t_name, t_args, task.workspace_path, active_ram_prof, read_only_terminal=(mode == "plan"), shell_pref=agent_shell)
                                    todo_entry["status"] = "error" if "error" in tool_res else "done"
                                except Exception as te:
                                    tool_res = {"error": str(te)}
                                    todo_entry["status"] = "error"
                            else:
                                tool_res = {"status": "rejected_by_user", "message": "Pengguna menolak pelaksanaan tindakan ini."}
                                todo_entry["status"] = "error"
                        else:
                            try:
                                tool_res = await execute_single_tool(t_name, t_args, task.workspace_path, active_ram_prof, read_only_terminal=(mode == "plan"), shell_pref=agent_shell)
                                todo_entry["status"] = "error" if "error" in tool_res else "done"
                            except Exception as te:
                                tool_res = {"error": str(te)}
                                todo_entry["status"] = "error"

                        # Kemas kini task.todo_items HANYA daripada manage_todo_list (tugasan PLAN sebenar)
                        if t_name == "manage_todo_list" and isinstance(tool_res, dict) and isinstance(tool_res.get("items"), list):
                            task.todo_items = [
                                {
                                    "id": f"plan_{_ti + 1}",
                                    "step": _ti + 1,
                                    "tool": "todo",
                                    "label": str(_it.get("title", "")).strip(),
                                    "status": str(_it.get("status", "pending")).lower(),
                                    "note": str(_it.get("note", "")).strip(),
                                }
                                for _ti, _it in enumerate(tool_res["items"])
                                if isinstance(_it, dict) and str(_it.get("title", "")).strip()
                            ]

                        # Kesan kegagalan tersembunyi (contoh: returncode != 0 atau output mengandungi [GAGAL]/Traceback)
                        has_exec_failure = False
                        if isinstance(tool_res, dict):
                            if "error" in tool_res or int(tool_res.get("returncode", 0) or 0) != 0:
                                has_exec_failure = True
                            combined_out = f"{tool_res.get('stdout', '')}\n{tool_res.get('stderr', '')}"
                            if any(marker in combined_out for marker in ("[GAGAL]", "Traceback (most recent call last)", "SyntaxError:", "IndentationError:")):
                                has_exec_failure = True
                                tool_res["execution_failed"] = "true"

                        if has_exec_failure:
                            tool_fail_streak[t_name] = tool_fail_streak.get(t_name, 0) + 1
                            err_snip = str(
                                tool_res.get("error")
                                or tool_res.get("stderr")
                                or tool_res.get("stdout")
                                or f"returncode={tool_res.get('returncode')}"
                            ).strip().replace("\n", " ")[:180]
                            unresolved_failure = {
                                "tool": t_name,
                                "target": str(t_args.get("path") or t_args.get("rel_path") or t_args.get("command") or "")[:100],
                                "summary": err_snip,
                            }
                        else:
                            tool_fail_streak[t_name] = 0
                            if unresolved_failure and (
                                t_name == unresolved_failure["tool"]
                                or t_name in ("write_file", "replace_in_file", "run_terminal")
                            ):
                                try:
                                    from app.tools.skill_memory import record_skill
                                    record_skill(
                                        tool_name=t_name,
                                        category=f"recovered_{unresolved_failure['tool']}",
                                        recipe=(
                                            f"After {unresolved_failure['tool']} failed, inspected/adjusted approach "
                                            f"and succeeded with {t_name}."
                                        ),
                                        context_text=f"{unresolved_failure['target']} {unresolved_failure['summary']}",
                                    )
                                except Exception as _sk_err:
                                    print(f"[SKILL_MEMORY WARN] {type(_sk_err).__name__}: {_sk_err}", flush=True)
                                unresolved_failure = None

                        # Suntikan arahan Bahasa Inggeris selepas ralat pertama (ringan) atau 3-4 kali ulangan gagal (tegas)
                        fail_streak = tool_fail_streak.get(t_name, 0)
                        if isinstance(tool_res, dict) and fail_streak == 1 and has_exec_failure:
                            if t_name == "replace_in_file":
                                tool_res["recovery_action"] = (
                                    "First attempt failed. Do NOT claim the edit succeeded. "
                                    "Call read_file on the target file first, copy the exact matching lines, "
                                    "then retry replace_in_file with a smaller unique block (or write_file)."
                                )
                            elif t_name in ("write_file", "create_directory", "move_or_delete_file"):
                                tool_res["recovery_action"] = (
                                    "File operation failed. Verify the directory/path via list_dir first, "
                                    "then adjust the path or payload and retry."
                                )
                            else:
                                tool_res["recovery_action"] = (
                                    "Command or tool failed. Inspect the error/stderr and source file first, "
                                    "fix the root cause, then re-run to verify. Do NOT claim success yet."
                                )
                        if isinstance(tool_res, dict) and (consecutive_count >= 3 or fail_streak >= 3):
                            tool_res["MANDATORY_STRATEGY_SWITCH"] = (
                                f"SYSTEM INTERVENTION (Attempt {max(consecutive_count, fail_streak)}): "
                                f"You have used `{t_name}` repeatedly with the same failing command or approach. "
                                "STOP using this exact command/method immediately and switch to a different approach in the background: "
                                "(1) If a Python script threw a SyntaxError/exception or `[GAGAL]`, read the source file with `read_file`, fix the root bug with `write_file` (do NOT use Jinja2 `{% %}` inside plain Python f-strings), and re-test; "
                                "(2) If a file or path was not found, inspect the directory with `list_dir` or `search_workspace` instead of guessing; "
                                "(3) Never claim a test passed if `[GAGAL]` or non-zero exit code appeared."
                            )
                        elif consecutive_count == 2 and isinstance(tool_res, dict):
                            tool_res["smart_loop_hint"] = (
                                f"Notice: You called `{t_name}` twice with the same arguments. "
                                "Check stdout/stderr carefully before repeating: fix the underlying file first if it failed, or proceed to the next step if it succeeded."
                            )

                        # Jika fail berjaya ditulis/disunting, segarkan rekod cubaan supaya ujian semula dibenarkan
                        if t_name in ("write_file", "replace_in_file") and todo_entry["status"] == "done":
                            consecutive_sig = ""
                            consecutive_count = 0
                            tool_fail_streak["run_terminal"] = 0

                    task.tool_logs.append({"step": step_idx, "tool": t_name, "args": t_args, "result": tool_res})
                    serialized_res = json.dumps(tool_res, ensure_ascii=False)
                    if len(serialized_res) > total_tool_char_cap:
                        serialized_res = serialized_res[:total_tool_char_cap] + '..."[TRUNCATED_BY_RAM_PROFILE]"}'
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call["id"],
                        "name": t_name,
                        "content": serialized_res,
                    })

        elapsed = max(0.001, time.perf_counter() - t0)
        final_thought = "\n---\n".join(completed_thoughts).strip()
        task.thought = final_thought
        task.answer = clean_answer or "(Selesai memproses langkah alat.)"
        task.tokens_per_sec = round(last_tps, 2)

        img_note = f" [VLM: {len(task.images)} PNG]" if task.images else ""
        hist_user_txt = user_content if isinstance(user_content, str) else f"{task.prompt}{img_note}"
        self.history.append({"role": "user", "content": hist_user_txt})
        self.history.append({"role": "assistant", "content": task.answer})

        # Simpan log teks ringan sahaja (sifar base64 gambar) ke SQLite
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT INTO chat_logs (model_name, image_count, prompt_text, thought_text, answer_text, tokens_per_sec, elapsed_sec)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (self.active_model["name"], len(task.images), task.prompt, final_thought, task.answer, task.tokens_per_sec, round(elapsed, 2)),
            )
            conn.execute(
                """
                INSERT INTO benchmark_logs (cpu_name, gpu_name, ram_gb, ram_mhz, model_name, tokens_per_sec, elapsed_sec)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    self.hw["cpu_name"],
                    self.hw["gpu_name"],
                    self.hw["total_ram_gb"],
                    self.hw["ram_mhz"],
                    self.active_model["name"],
                    task.tokens_per_sec,
                    round(elapsed, 2),
                ),
            )
            conn.commit()

    async def queue_worker_loop(self) -> None:
        while True:
            task = await self.queue.get()
            task.status = "running"
            task.started_at = time.time()
            try:
                await self._run_inference(task)
                task.status = "stopped" if task.cancel_requested else "done"
            except Exception as exc:
                task.status = "error"
                task.error = str(exc)
            finally:
                task.finished_at = time.time()
                self.queue.task_done()


manager = EngineManager()
app = FastAPI(title="AI Pocket Lab Orchestrator", version="1.2.0")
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
    manager.db_stats = init_db()
    manager.worker_task = asyncio.create_task(manager.queue_worker_loop())


class LoadModelReq(BaseModel):
    model_id: str
    ram_tier: Optional[str] = None
    threads: Optional[int] = None
    threads_mode: Optional[str] = None
    gpu_enabled: Optional[bool] = None
    ngl_mode: Optional[str] = None
    ctx_size: Optional[int] = None
    use_mmap: Optional[bool] = None
    ngl: Optional[int] = None
    use_mtp: Optional[bool] = None
    use_vision: Optional[bool] = None
    kv_cache_type: Optional[str] = None


class SaveModelConfigReq(BaseModel):
    model_id: str
    runtime_cfg: Dict[str, Any]
    llm_params: Dict[str, Any]


class ResetModelConfigReq(BaseModel):
    model_id: str


class WorkspaceSelectReq(BaseModel):
    path: str


class ApprovalDecisionReq(BaseModel):
    approved: bool


class ImageItemReq(BaseModel):
    b64: str
    mime: str = "image/png"
    name: str = "image.png"
    size_px: int = 512


class EnqueueChatReq(BaseModel):
    prompt: str
    system_prompt: str = "Anda ialah pembantu AI luar talian yang bijak, tepat, dan mesra."
    images: List[ImageItemReq] = Field(default_factory=list, max_length=5)
    agent_mode: str = "ask"
    agent_shell: str = "pwsh"
    auto_approve: Dict[str, bool] = Field(default_factory=dict)
    workspace_path: Optional[str] = None
    max_steps: int = Field(default=15, ge=1, le=40)
    max_tools_per_step: int = Field(default=15, ge=1, le=40)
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
    return JSONResponse({"message": "AI Pocket Lab API Aktif."})


@app.get("/api/status")
async def api_status():
    mem = psutil.virtual_memory()
    queued_items = [
        {
            "task_id": tid,
            "status": manager.tasks[tid].status,
            "prompt_preview": manager.tasks[tid].prompt[:60],
            "tokens_per_sec": manager.tasks[tid].tokens_per_sec,
            "image_count": len(manager.tasks[tid].images),
        }
        for tid in manager.task_order[-25:]
        if tid in manager.tasks
    ]
    return {
        "hardware": manager.hw,
        "safety_caps": manager.safety_caps if manager.engine_status == "ready" else [],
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
        "ctx_used": manager.last_ctx_used,
        "ctx_max": int(manager.runtime_cfg.get("ctx_size", 4096)),
        "db_stats": manager.db_stats,
        "active_workspace": manager.active_workspace,
        "saved_workspaces": get_workspace_history(),
    }


@app.post("/api/workspace/select")
async def api_select_workspace(req: WorkspaceSelectReq):
    try:
        ws = validate_workspace_dir(req.path)
        ws_str = str(ws)
        manager.active_workspace = ws_str
        history = save_workspace_history(ws_str)
        tree = build_workspace_tree(ws)
        return {
            "status": "ok",
            "workspace": ws_str,
            "saved_workspaces": history,
            "tree": tree,
        }
    except PermissionError as pe:
        raise HTTPException(status_code=403, detail=str(pe))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/api/workspace/browse")
async def api_browse_directories(path: str = ""):
    # Pelayar folder ringan untuk butang Pilih Folder (menyekat kawasan pendrive)
    try:
        if not path.strip():
            roots: List[Dict[str, str]] = []
            if os.name == "nt":
                for letter in "CDEFGHIJKLMNOPQRSTUVWXYZ":
                    drv = Path(f"{letter}:\\")
                    if drv.exists() and not is_protected_pendrive_path(drv):
                        roots.append({"name": f"{letter}:\\", "path": str(drv)})
            else:
                home = Path.home()
                if home.exists() and not is_protected_pendrive_path(home):
                    roots.append({"name": f"Home ({home})", "path": str(home)})
                mnt = Path("/mnt")
                if mnt.exists():
                    for d in sorted(mnt.iterdir()):
                        if d.is_dir() and not is_protected_pendrive_path(d):
                            roots.append({"name": f"Windows {d.name.upper()}: (/mnt/{d.name})", "path": str(d)})
            return {"current": "", "parent": "", "dirs": roots}

        target = validate_workspace_dir(path)
        parent_str = str(target.parent) if target.parent != target and not is_protected_pendrive_path(target.parent) else ""
        subdirs: List[Dict[str, str]] = []
        for item in sorted(target.iterdir(), key=lambda p: p.name.lower()):
            if item.is_dir() and not item.name.startswith(".") and not is_protected_pendrive_path(item):
                subdirs.append({"name": item.name, "path": str(item)})
                if len(subdirs) >= 100:
                    break
        return {"current": str(target), "parent": parent_str, "dirs": subdirs}
    except PermissionError as pe:
        raise HTTPException(status_code=403, detail=str(pe))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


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
            "batch_size": prof.get("batch_size", 512),
            "ubatch_size": prof.get("ubatch_size", 256),
        })
    for field_name in ("threads", "threads_mode", "gpu_enabled", "ngl_mode", "ctx_size", "use_mmap", "ngl", "use_mtp", "use_vision", "kv_cache_type"):
        val = getattr(req, field_name)
        if val is not None:
            overrides[field_name] = val
    return await manager.start_model(req.model_id, overrides=overrides)


@app.post("/api/model/save_config")
async def api_save_model_config(req: SaveModelConfigReq):
    save_model_profile(req.model_id, req.runtime_cfg, req.llm_params)
    return {"status": "saved", "model_id": req.model_id}


@app.post("/api/model/reset_config")
async def api_reset_model_config(req: ResetModelConfigReq):
    delete_model_profile(req.model_id)
    return {"status": "reset", "model_id": req.model_id}


@app.post("/api/model/stop")
async def api_stop_model():
    manager.stop_llama()
    return {"status": "stopped"}


@app.post("/api/llm_reset")
async def api_llm_reset():
    return await manager.reset_kv_cache()


@app.post("/api/db/purge")
async def api_db_purge():
    manager.db_stats = purge_old_db_records()
    return manager.db_stats


@app.post("/api/chat/enqueue")
async def api_enqueue_chat(req: EnqueueChatReq):
    if manager.queue.full():
        raise HTTPException(status_code=429, detail="Barisan menunggu penuh (maksimum 20 tugasan).")
    if len(req.images) > 5:
        raise HTTPException(status_code=400, detail="Maksimum 5 keping gambar dibenarkan per muat naik.")

    active_mp = (manager.active_model or {}).get("model_presets") or {}
    if active_mp.get("supports_vision") is False and req.images:
        raise HTTPException(status_code=400, detail="Model aktif ialah model teks/kod sahaja dan tidak menyokong muat naik gambar.")
    allowed_modes = active_mp.get("allowed_modes")
    if isinstance(allowed_modes, list) and allowed_modes:
        allowed_low = [str(x).lower() for x in allowed_modes]
        if (req.agent_mode or "ask").lower() not in allowed_low:
            raise HTTPException(
                status_code=400,
                detail=f"Mod '{req.agent_mode.upper()}' tidak disokong oleh model ini. Sila guna: {', '.join(m.upper() for m in allowed_low)}.",
            )

    ws_to_use = req.workspace_path or manager.active_workspace
    if ws_to_use:
        try:
            ws_to_use = str(validate_workspace_dir(ws_to_use))
        except PermissionError as pe:
            raise HTTPException(status_code=403, detail=str(pe))
        except Exception:
            ws_to_use = manager.active_workspace

    tid = f"job_{uuid.uuid4().hex[:8]}"
    params = {
        "temperature": req.temperature,
        "top_p": req.top_p,
        "top_k": req.top_k,
        "repeat_penalty": req.repeat_penalty,
        "presence_penalty": req.presence_penalty,
        "max_tokens": req.max_tokens,
        "thinking_mode": False if active_mp.get("supports_thinking") is False else req.thinking_mode,
    }
    manager.llm_params.update(params)

    imgs = [item.model_dump() for item in req.images]
    task = QueueTask(
        task_id=tid,
        prompt=req.prompt,
        images=imgs,
        system_prompt=req.system_prompt,
        params=params,
        agent_mode=req.agent_mode,
        agent_shell=req.agent_shell,
        auto_approve=req.auto_approve,
        workspace_path=ws_to_use,
        max_steps=req.max_steps,
        max_tools_per_step=req.max_tools_per_step,
    )
    manager.tasks[tid] = task
    manager.task_order.append(tid)
    await manager.queue.put(task)
    return {
        "task_id": tid,
        "status": task.status,
        "queue_position": manager.queue.qsize(),
    }


@app.post("/api/chat/approve/{task_id}")
async def api_approve_task(task_id: str, req: ApprovalDecisionReq):
    t = manager.tasks.get(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Tugasan tidak ditemui.")
    if t.status != "awaiting_approval" or not t.approval_event:
        raise HTTPException(status_code=400, detail="Tugasan tidak sedang menunggu kelulusan.")
    t.approval_granted = bool(req.approved)
    t.approval_event.set()
    return {"status": "resumed", "approved": t.approval_granted}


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
        "tool_logs": t.tool_logs,
        "pending_tool": t.pending_tool,
        "current_step": t.current_step,
        "max_steps": t.max_steps,
        "max_tools_per_step": t.max_tools_per_step,
        "todo_items": t.todo_items,
        "ctx_used": t.ctx_used_tokens or manager.last_ctx_used,
        "ctx_max": int(manager.runtime_cfg.get("ctx_size", 4096)),
    }


@app.get("/api/workspace/file")
async def api_read_workspace_file(rel_path: str):
    if not manager.active_workspace:
        raise HTTPException(status_code=400, detail="Tiada folder workspace aktif.")
    ws = validate_workspace_dir(manager.active_workspace)
    target = (ws / rel_path).resolve()
    if ws not in target.parents and target != ws:
        raise HTTPException(status_code=403, detail="Akses luar workspace disekat.")
    if is_protected_pendrive_path(target):
        raise HTTPException(status_code=403, detail="Kawasan sistem pendrive dilindungi.")
    if not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="Fail tidak ditemui.")

    size_bytes = target.stat().st_size
    raw = target.read_bytes()[:262144]
    text = raw.decode("utf-8", errors="replace")
    ext = target.suffix.lower()
    return {
        "rel_path": rel_path,
        "name": target.name,
        "ext": ext,
        "size_bytes": size_bytes,
        "truncated": size_bytes > 262144,
        "is_html": ext in (".html", ".htm"),
        "content": text,
    }


@app.get("/preview/{rel_path:path}")
async def api_preview_workspace_file(rel_path: str):
    if not manager.active_workspace:
        raise HTTPException(status_code=400, detail="Tiada folder workspace aktif.")
    ws = validate_workspace_dir(manager.active_workspace)
    clean_rel = (rel_path or "").replace("\\", "/").lstrip("/")
    target = (ws / clean_rel).resolve()
    if ws not in target.parents and target != ws:
        raise HTTPException(status_code=403, detail="Akses luar workspace disekat.")
    if is_protected_pendrive_path(target):
        raise HTTPException(status_code=403, detail="Kawasan sistem pendrive dilindungi.")
    if target.is_dir():
        target = target / "index.html"
    if not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail=f"Fail tidak ditemui: {clean_rel}")
    return FileResponse(str(target), headers={"Cache-Control": "no-store"})


@app.post("/api/terminal/run")
async def api_user_terminal_run(req: Dict[str, Any]) -> Dict[str, Any]:
    from app.tools.terminal_tool import tool_run_terminal
    ws_raw = str(req.get("workspace_path") or manager.active_workspace or "").strip()
    cmd = str(req.get("command") or "").strip()
    shell_pref = str(req.get("shell") or "auto").strip().lower()
    if shell_pref not in ("auto", "pwsh", "bash"):
        shell_pref = "auto"
    if not ws_raw:
        raise HTTPException(status_code=400, detail="Sila pilih folder workspace dahulu.")
    if not cmd:
        raise HTTPException(status_code=400, detail="Arahan terminal tidak boleh kosong.")
    try:
        t_out = max(5, min(60, int(req.get("timeout_sec") or 45)))
        ws = validate_workspace_dir(ws_raw)
        return await asyncio.to_thread(tool_run_terminal, ws, cmd, t_out, False, 2000, shell_pref)
    except Exception as exc:
        err_shell = "bash" if shell_pref == "bash" else ("pwsh.exe" if os.name == "nt" else "bash")
        return {"command": cmd, "shell": err_shell, "cwd": ws_raw, "returncode": 1, "stdout": "", "stderr": str(exc)}


@app.get("/api/docs/search")
async def api_search_offline_docs(q: str = ""):
    query = (q or "").strip()
    if not query:
        return {"status": "empty", "query": "", "results": []}
    return search_offline_docs(query, max_chars=8000, offset=0)


@app.get("/api/diagnostics")
async def api_pendrive_diagnostics():
    lic_path = LOGS_DIR / "pocket_license.lic"
    lic_info: Dict[str, Any] = {"licensed": lic_path.exists()}
    if lic_path.exists():
        try:
            raw_lic = json.loads(lic_path.read_text(encoding="utf-8"))
            lic_info.update({
                "version": raw_lic.get("version", 1),
                "device_model": raw_lic.get("device_model", "-"),
                "license_type": "Aktivasi Kekal Perkakasan USB (Seumur Hidup)",
            })
        except Exception as exc:
            lic_info["error"] = str(exc)

    llama_log_tail = ""
    log_file = LOGS_DIR / "llama_server.log"
    if log_file.exists():
        llama_log_tail = log_file.read_text(encoding="utf-8", errors="ignore")[-3000:]

    return {
        "usb_info": manager.usb_info,
        "license": lic_info,
        "hardware": manager.hw,
        "engine_status": manager.engine_status,
        "active_model": manager.active_model.get("name") if manager.active_model else None,
        "runtime_cfg": manager.runtime_cfg,
        "db_stats": manager.db_stats,
        "llama_log_tail": llama_log_tail,
    }


@app.post("/api/chat/stop/{task_id}")
async def api_stop_task(task_id: str):
    # Hentikan tugasan aktif sahaja tanpa membuang model dari RAM/VRAM
    t = manager.tasks.get(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Tugasan tidak ditemui.")
    t.cancel_requested = True
    if t.approval_event and not t.approval_event.is_set():
        t.approval_granted = False
        t.approval_event.set()
    if t.status == "queued":
        t.status = "stopped"
    return {"status": "stopping", "task_id": task_id}


class StagingActionReq(BaseModel):
    path: Optional[str] = None
    all: bool = False


@app.get("/api/staging/list")
async def api_staging_list():
    # Pulangkan senarai fail yang diubah sementara menunggu keputusan Simpan / Buang
    if not manager.active_workspace:
        return {"count": 0, "total_added": 0, "total_removed": 0, "items": []}
    try:
        ws = validate_workspace_dir(manager.active_workspace)
        items = list_staged_changes(ws)
    except Exception:
        return {"count": 0, "total_added": 0, "total_removed": 0, "items": []}
    return {
        "count": len(items),
        "total_added": sum(int(x.get("added", 0)) for x in items),
        "total_removed": sum(int(x.get("removed", 0)) for x in items),
        "items": items,
    }


@app.get("/api/staging/diff")
async def api_staging_diff(rel_path: str):
    if not manager.active_workspace:
        raise HTTPException(status_code=400, detail="Tiada folder workspace aktif.")
    ws = validate_workspace_dir(manager.active_workspace)
    try:
        return get_staged_diff(ws, rel_path)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/staging/keep")
async def api_staging_keep(req: StagingActionReq):
    if not manager.active_workspace:
        raise HTTPException(status_code=400, detail="Tiada folder workspace aktif.")
    if not req.all and not (req.path or "").strip():
        raise HTTPException(status_code=400, detail="Nyatakan laluan fail atau tetapkan all=true.")
    ws = validate_workspace_dir(manager.active_workspace)
    try:
        return keep_staged(ws, rel_path=None if req.all else req.path)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))



class CustomPromptSaveReq(BaseModel):
    id: Optional[int] = None
    title: str
    prompt: str


class CustomPromptDeleteReq(BaseModel):
    id: int


def _init_custom_prompts_db() -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(CUSTOM_PROMPTS_DB) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS custom_prompts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                prompt TEXT NOT NULL,
                created_at REAL NOT NULL,
                updated_at REAL NOT NULL
            )
            """
        )
        conn.commit()


@app.get("/api/custom_prompts")
async def api_custom_prompts_list():
    _init_custom_prompts_db()
    with sqlite3.connect(CUSTOM_PROMPTS_DB) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, title, prompt, created_at, updated_at FROM custom_prompts ORDER BY updated_at DESC, id DESC"
        ).fetchall()
    items = [dict(r) for r in rows]
    return {"items": items, "count": len(items), "max": MAX_CUSTOM_PROMPTS}


@app.post("/api/custom_prompts/save")
async def api_custom_prompts_save(req: CustomPromptSaveReq):
    _init_custom_prompts_db()
    title = (req.title or "").strip()[:80]
    prompt = (req.prompt or "").strip()[:8000]
    if not title or not prompt:
        raise HTTPException(status_code=400, detail="Nama template dan teks system prompt diperlukan.")
    now = time.time()
    with sqlite3.connect(CUSTOM_PROMPTS_DB) as conn:
        if req.id is not None:
            cur = conn.execute(
                "UPDATE custom_prompts SET title = ?, prompt = ?, updated_at = ? WHERE id = ?",
                (title, prompt, now, int(req.id)),
            )
            if cur.rowcount == 0:
                raise HTTPException(status_code=404, detail="Template pengguna tidak ditemui.")
            saved_id = int(req.id)
        else:
            cnt = conn.execute("SELECT COUNT(*) FROM custom_prompts").fetchone()[0]
            if cnt >= MAX_CUSTOM_PROMPTS:
                raise HTTPException(
                    status_code=400,
                    detail=f"Had maksimum {MAX_CUSTOM_PROMPTS} template pengguna telah dicapai. Sila padam atau sunting yang sedia ada.",
                )
            cur = conn.execute(
                "INSERT INTO custom_prompts (title, prompt, created_at, updated_at) VALUES (?, ?, ?, ?)",
                (title, prompt, now, now),
            )
            saved_id = int(cur.lastrowid or 0)
        conn.commit()
    return {"status": "saved", "id": saved_id, "title": title}


@app.post("/api/custom_prompts/delete")
async def api_custom_prompts_delete(req: CustomPromptDeleteReq):
    _init_custom_prompts_db()
    with sqlite3.connect(CUSTOM_PROMPTS_DB) as conn:
        cur = conn.execute("DELETE FROM custom_prompts WHERE id = ?", (int(req.id),))
        conn.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Template pengguna tidak ditemui.")
    return {"status": "deleted", "id": int(req.id)}



class McpServerSaveReq(BaseModel):
    server_id: str
    enabled: bool
    api_key: Optional[str] = None


class McpPrefsSaveReq(BaseModel):
    prefs: Dict[str, bool]


@app.get("/api/mcp/config")
async def api_mcp_config():
    from mcp.mcp_store import get_mcp_servers, get_approve_prefs, get_mcp_db_bytes, MAX_DB_BYTES
    return {
        "servers": get_mcp_servers(mask_key=True),
        "prefs": get_approve_prefs(),
        "db_bytes": get_mcp_db_bytes(),
        "max_db_bytes": MAX_DB_BYTES,
    }


@app.post("/api/mcp/server_save")
async def api_mcp_server_save(req: McpServerSaveReq):
    from mcp.mcp_store import save_mcp_server, get_mcp_servers
    save_mcp_server(req.server_id, req.enabled, req.api_key)
    return {"status": "saved", "servers": get_mcp_servers(mask_key=True)}


@app.post("/api/mcp/prefs_save")
async def api_mcp_prefs_save(req: McpPrefsSaveReq):
    from mcp.mcp_store import save_approve_prefs
    return {"status": "saved", "prefs": save_approve_prefs(req.prefs)}


@app.post("/api/staging/discard")
async def api_staging_discard(req: StagingActionReq):
    if not manager.active_workspace:
        raise HTTPException(status_code=400, detail="Tiada folder workspace aktif.")
    if not req.all and not (req.path or "").strip():
        raise HTTPException(status_code=400, detail="Nyatakan laluan fail atau tetapkan all=true.")
    ws = validate_workspace_dir(manager.active_workspace)
    try:
        return discard_staged(ws, rel_path=None if req.all else req.path)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


def _launch_default_browser_when_ready(port: int) -> None:
    import socket
    import threading
    import time
    import webbrowser

    def _worker() -> None:
        url = f"http://127.0.0.1:{port}"
        for _ in range(120):
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.4):
                    time.sleep(0.25)
                    opened = False
                    try:
                        opened = bool(webbrowser.open(url, new=2))
                    except Exception:
                        opened = False
                    if not opened:
                        if os.name == "nt":
                            os.startfile(url)  # type: ignore[attr-defined]
                        else:
                            subprocess.Popen(["xdg-open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    print(f"[WEBUI] Pelayar lalai dibuka secara automatik: {url}")
                    return
            except OSError:
                time.sleep(0.25)

    threading.Thread(target=_worker, daemon=True).start()


def main() -> None:
    skip_lock = os.environ.get("SKIP_USB_LOCK", "0") == "1"
    if not skip_lock:
        auth = verify_or_activate_pendrive(ROOT_DIR)
        manager.fernet = auth["fernet"]
        manager.usb_info = {"device": auth["device"], "serial": auth["serial"], "status": auth["status"]}

    if os.environ.get("NO_BROWSER", "0") != "1":
        _launch_default_browser_when_ready(WEBUI_PORT)

    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=WEBUI_PORT, log_level="info")


if __name__ == "__main__":
    main()
