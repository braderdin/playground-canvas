from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import httpx

from model_servers.server_base import BaseModelServer

# ==============================================================================
# POCKETCORE-X1 — CLOUD-HYBRID FLAGSHIP DRIVER (TERASING 100% DARI GGUF LOKAL)
# ==============================================================================
WORKER_BASE_URL = "https://pocketcore-x1-gate.braderdinstudio.workers.dev"
USER_AGENT = "PocketCore-X1-Client/1.0"

# Bait XOR terpecah (diisi automatik oleh skrip seal sebelum kompilasi Nuitka .pyd/.so)
_SEALED_MASK: Tuple[int, ...] = (233, 210, 80, 32, 55, 79, 187, 3, 89, 116, 122, 219, 96, 230, 56, 180, 208, 139, 95, 247, 217, 202, 242, 186, 92, 55, 119, 52, 202, 255, 4, 53, 98, 39, 42, 8, 254, 128, 4, 240, 51, 178, 229, 117, 55, 207, 222, 97, 61, 228, 47, 117, 41, 196, 143, 174, 160, 97, 246, 161, 67, 81, 246, 132)
_SEALED_BLOB: Tuple[int, ...] = (136, 180, 102, 68, 5, 43, 140, 55, 111, 18, 76, 236, 89, 215, 12, 208, 227, 186, 111, 145, 188, 172, 150, 139, 111, 4, 79, 4, 175, 157, 101, 86, 3, 70, 72, 106, 155, 225, 54, 145, 10, 214, 132, 76, 2, 253, 230, 2, 92, 208, 74, 17, 29, 240, 189, 155, 198, 89, 149, 147, 119, 52, 149, 230)


def _project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _read_env_fallback(key: str) -> str:
    env_val = os.getenv(key, "").strip()
    if env_val:
        return env_val
    # Fallback pembangunan WSL sahaja (.env.local di luar pendrive)
    for cand in (_project_root().parent / ".env.local", _project_root() / ".env.local"):
        if cand.exists():
            for line in cand.read_text(encoding="utf-8", errors="ignore").splitlines():
                s = line.strip()
                if not s or s.startswith("#") or "=" not in s:
                    continue
                k, v = s.split("=", 1)
                if k.strip() == key:
                    return v.strip().strip('"').strip("'")
    return ""


def _get_app_secret() -> str:
    if _SEALED_MASK and _SEALED_BLOB and len(_SEALED_MASK) == len(_SEALED_BLOB):
        raw = bytes(b ^ m for b, m in zip(_SEALED_BLOB, _SEALED_MASK))
        return raw.decode("utf-8", errors="ignore").strip()
    return _read_env_fallback("POCKETCORE_APP_SECRET")


def derive_pocketcore_lic_id(root: Optional[Path] = None) -> Tuple[str, str]:
    """
    Baca logs_db/pocket_license.lic secara READ-ONLY dan terbitkan ID 24 aksara hex.
    Nombor siri USB dan kata laluan tidak pernah dihantar ke rangkaian.
    """
    base = root or _project_root()
    lic_file = base / "logs_db" / "pocket_license.lic"
    if lic_file.exists() and lic_file.is_file():
        try:
            data = json.loads(lic_file.read_text(encoding="utf-8"))
            hw_tag = str(data.get("hardware_tag", "")).strip()
            proof = str(data.get("binding_proof", "")).strip()
            if hw_tag and proof:
                raw = f"POCKETCORE_X1_V1::{hw_tag}::{proof}".encode("utf-8")
                return hashlib.sha256(raw).hexdigest()[:24], "USB_LICENSE_VERIFIED"
        except Exception:
            pass
    # Fallback selamat hanya untuk ujian WSL sandbox tanpa pocket_license.lic
    dev_raw = b"POCKETCORE_X1_V1::WSL_DEV_HW::WSL_DEV_PROOF"
    return hashlib.sha256(dev_raw).hexdigest()[:24], "WSL_DEV_SANDBOX"


def _sign_headers(secret: str, lic_id: str, path: str, body: bytes = b"") -> Dict[str, str]:
    ts_str = str(int(time.time()))
    body_sha = hashlib.sha256(body).hexdigest()
    msg = f"{ts_str}:{lic_id}:{path}:{body_sha}".encode("utf-8")
    sig = hmac.new(secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()
    return {
        "X-Pocket-Ts": ts_str,
        "X-Pocket-Lic": lic_id,
        "X-Pocket-Sig": sig,
        "User-Agent": USER_AGENT,
    }


def _parse_gradio_sse(sse_text: str) -> Dict[str, Any]:
    last_event = ""
    for line in (sse_text or "").splitlines():
        if line.startswith("event:"):
            last_event = line.split(":", 1)[1].strip()
        elif line.startswith("data:") and last_event == "complete":
            parsed = json.loads(line.split(":", 1)[1].strip())
            if isinstance(parsed, list) and parsed:
                item = parsed[0]
                if isinstance(item, str):
                    try:
                        obj = json.loads(item)
                        if isinstance(obj, dict):
                            return obj
                    except Exception:
                        return {"ok": True, "text": item}
                elif isinstance(item, dict):
                    return item
            if isinstance(parsed, dict):
                return parsed
    return {"ok": False, "error": f"Respons SSE tidak lengkap: {(sse_text or '')[-300:]}"}


class ModelServer(BaseModelServer):
    """Pemacu terasing Cloud-Hybrid untuk PocketCore-X1 (0 MB VRAM tempatan)."""

    driver_name: str = "server_PocketCore-X1"
    model_family: str = "pocketcore"
    think_style: str = "gemma4"
    prepend_think_token: bool = False
    is_cloud_hybrid: bool = True

    enable_research_gate: bool = False
    enable_plan_deep_research_prompt: bool = False
    enable_act_auto_continue: bool = True
    ui_plugin: str = "pocketcore_x1"

    def get_ui_capabilities(self) -> Dict[str, Any]:
        caps = super().get_ui_capabilities()
        lic_id, lic_state = derive_pocketcore_lic_id()
        caps.update(
            {
                "is_cloud_hybrid": True,
                "vram_mb_required": 0,
                "license_state": lic_state,
                "license_id_short": f"{lic_id[:6]}...{lic_id[-4:]}",
                "cloud_modes": [
                    {"id": "model", "label": "Seimbang (QAT)"},
                    {"id": "mtp", "label": "Pantas (MTP)"},
                    {"id": "full", "label": "VLM Penglihatan (Full)"},
                ],
            }
        )
        return caps

    def build_cloud_stream_request(
        self,
        *,
        payload: Dict[str, Any],
        cloud_mode: str = "model",
    ) -> Tuple[str, bytes, Dict[str, str]]:
        secret = _get_app_secret()
        if not secret:
            raise RuntimeError("Kunci dalaman PocketCore-X1 belum dipasang.")
        lic_id, _ = derive_pocketcore_lic_id()

        stream_body = dict(payload)
        stream_body["variant"] = "qat"
        stream_body["cloud_mode"] = cloud_mode if cloud_mode in ("model", "mtp", "mmproj", "full") else "model"
        stream_body["n_ctx"] = 32768
        stream_body["draft_n_max"] = 8 if stream_body["cloud_mode"] in ("mtp", "full") else 0
        stream_body["cache_prompt"] = True
        stream_body["stream"] = True
        stream_body["stream_options"] = {"include_usage": True}

        body_bytes = json.dumps(stream_body, ensure_ascii=False).encode("utf-8")
        stream_path = "/v1/stream/chat"
        headers = _sign_headers(secret, lic_id, stream_path, body_bytes)
        headers["Content-Type"] = "application/json"
        return f"{WORKER_BASE_URL}{stream_path}", body_bytes, headers

    async def check_cloud_health(self) -> Dict[str, Any]:
        secret = _get_app_secret()
        if not secret:
            raise RuntimeError("Kunci dalaman PocketCore-X1 belum dipasang.")
        lic_id, lic_state = derive_pocketcore_lic_id()
        post_body = b'{"data":[]}'
        post_path = "/v1/call/gemma4_health"
        headers = _sign_headers(secret, lic_id, post_path, post_body)
        headers["Content-Type"] = "application/json"

        async with httpx.AsyncClient(timeout=45.0) as client:
            r1 = await client.post(f"{WORKER_BASE_URL}{post_path}", content=post_body, headers=headers)
            if r1.status_code != 200:
                raise RuntimeError(f"Gerbang PocketCore-X1 menolak sambungan (HTTP {r1.status_code}): {r1.text[:220]}")
            ev_id = str((r1.json() or {}).get("event_id", "")).strip()
            if not ev_id:
                raise RuntimeError("Gerbang PocketCore-X1 tidak memulangkan event_id.")

            res_path = f"/v1/result/gemma4_health/{ev_id}"
            r2 = await client.get(f"{WORKER_BASE_URL}{res_path}", headers=_sign_headers(secret, lic_id, res_path))
            if r2.status_code != 200:
                raise RuntimeError(f"Gagal membaca status PocketCore-X1 (HTTP {r2.status_code}): {r2.text[:220]}")
            health = _parse_gradio_sse(r2.text)
            if not health.get("ok"):
                raise RuntimeError(f"Enjin awan PocketCore-X1 tidak bersedia: {health.get('error', 'unknown')}")
            health["license_state"] = lic_state
            health["license_id_short"] = f"{lic_id[:6]}...{lic_id[-4:]}"
            return health

    async def run_cloud_chat(
        self,
        *,
        messages: List[Dict[str, Any]],
        params: Dict[str, Any],
        thinking_on: bool,
        tools_schema: Optional[List[Dict[str, Any]]] = None,
        cloud_mode: str = "model",
    ) -> Dict[str, Any]:
        secret = _get_app_secret()
        if not secret:
            raise RuntimeError("Kunci dalaman PocketCore-X1 belum dipasang.")
        lic_id, _ = derive_pocketcore_lic_id()

        # Kesan jika mesej mengandungi imej VLM -> automatik guna mod 'full' (mmproj aktif)
        has_images = False
        for m in messages:
            c = m.get("content")
            if isinstance(c, list) and any(isinstance(x, dict) and x.get("type") == "image_url" for x in c):
                has_images = True
                break

        eff_mode = "full" if has_images else (cloud_mode if cloud_mode in ("model", "mtp", "mmproj", "full") else "model")

        # Jika dalam mod PLAN/ACT dengan alat aktif, suntik ringkasan skema alat supaya panggilan <tool_call> tepat
        send_messages = list(messages)
        if tools_schema:
            tool_names = [
                str(t.get("function", {}).get("name", ""))
                for t in tools_schema
                if isinstance(t, dict) and isinstance(t.get("function"), dict)
            ]
            if tool_names:
                tool_hint = (
                    "\n\n[POCKETCORE TOOL CALLING FORMAT]\n"
                    f"Active tools ({len(tool_names)}): {', '.join(tool_names)}.\n"
                    'To invoke a tool, output ONLY a clean block: <tool_call>{"name": "<tool_name>", "arguments": {...}}</tool_call>'
                )
                if send_messages and send_messages[0].get("role") == "system":
                    m0 = dict(send_messages[0])
                    m0["content"] = str(m0.get("content", "")) + tool_hint
                    send_messages[0] = m0

        chat_payload: Dict[str, Any] = {
            "variant": "qat",
            "mode": eff_mode,
            "messages": send_messages,
            "temperature": float(params.get("temperature", 0.7)),
            "top_p": float(params.get("top_p", 0.9)),
            "top_k": int(params.get("top_k", 40)),
            "max_tokens": int(params.get("max_tokens", 2048)),
            "enable_thinking": bool(thinking_on),
        }
        post_bytes = json.dumps({"data": [json.dumps(chat_payload, ensure_ascii=False)]}, ensure_ascii=False).encode("utf-8")
        post_path = "/v1/call/gemma4_chat"
        headers = _sign_headers(secret, lic_id, post_path, post_bytes)
        headers["Content-Type"] = "application/json"

        async with httpx.AsyncClient(timeout=180.0) as client:
            r1 = await client.post(f"{WORKER_BASE_URL}{post_path}", content=post_bytes, headers=headers)
            if r1.status_code != 200:
                raise RuntimeError(f"Ralat gerbang PocketCore-X1 (HTTP {r1.status_code}): {r1.text[:300]}")
            ev_id = str((r1.json() or {}).get("event_id", "")).strip()
            if not ev_id:
                raise RuntimeError("Gerbang PocketCore-X1 tidak memulangkan event_id.")

            res_path = f"/v1/result/gemma4_chat/{ev_id}"
            r2 = await client.get(f"{WORKER_BASE_URL}{res_path}", headers=_sign_headers(secret, lic_id, res_path))
            if r2.status_code != 200:
                raise RuntimeError(f"Ralat strim PocketCore-X1 (HTTP {r2.status_code}): {r2.text[:300]}")
            result = _parse_gradio_sse(r2.text)
            if not result.get("ok"):
                raise RuntimeError(f"Ralat inferens PocketCore-X1: {result.get('error', 'unknown')}")
            return result
