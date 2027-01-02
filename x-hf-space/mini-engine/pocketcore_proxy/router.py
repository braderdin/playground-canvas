from __future__ import annotations

import asyncio
import json
from typing import Any, AsyncIterator, Dict, Optional

import httpx
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, StreamingResponse


def _has_vision_payload(messages: Any) -> bool:
    if not isinstance(messages, list):
        return False
    for m in messages:
        if not isinstance(m, dict):
            continue
        c = m.get("content")
        if isinstance(c, list):
            for part in c:
                if isinstance(part, dict) and part.get("type") == "image_url":
                    return True
    return False


def build_pocketcore_router(pool_manager: Any, normalize_variant_fn: Any) -> APIRouter:
    """
    FastAPI router terasing untuk penstriman SSE token-demi-token PocketCore-X1.
    Meminjam slot daripada GEMMA4_POOL_MANAGER dan mengalirkan terus /v1/chat/completions
    daripada llama-server Space tanpa menyekat event loop FastAPI.
    """
    router = APIRouter()

    @router.post("/v1/pocketcore/chat/completions")
    async def pocketcore_chat_completions(request: Request):
        try:
            req: Dict[str, Any] = await request.json()
        except Exception as exc:
            return JSONResponse({"ok": False, "error": f"JSON tidak sah: {exc}"}, status_code=400)

        messages = req.get("messages")
        if not isinstance(messages, list) or not messages:
            return JSONResponse({"ok": False, "error": "Medan 'messages' diperlukan."}, status_code=400)

        variant = normalize_variant_fn(str(req.get("variant") or "qat"))
        cloud_mode = str(req.get("cloud_mode") or req.get("mode") or "model").lower().strip()
        use_mmproj = bool(req.get("use_mmproj", cloud_mode in ("mmproj", "full")))
        use_mtp = bool(req.get("use_mtp", cloud_mode in ("mtp", "full")))
        if _has_vision_payload(messages):
            use_mmproj = True

        n_ctx = max(2048, min(131072, int(req.get("n_ctx", 32768) or 32768)))
        max_tokens = max(64, min(n_ctx - 512, int(req.get("max_tokens", 4096) or 4096)))
        draft_n_max = int(req.get("draft_n_max", 8) or 8)
        want_stream = bool(req.get("stream", True))

        body: Dict[str, Any] = {
            "messages": messages,
            "temperature": float(req.get("temperature", 0.4)),
            "top_p": float(req.get("top_p", 0.9)),
            "top_k": int(req.get("top_k", 40)),
            "max_tokens": max_tokens,
            "stream": want_stream,
        }
        if want_stream:
            body["stream_options"] = {"include_usage": True}
        if req.get("repeat_penalty") is not None:
            body["repeat_penalty"] = float(req["repeat_penalty"])
        if req.get("presence_penalty") is not None:
            body["presence_penalty"] = float(req["presence_penalty"])
        if isinstance(req.get("chat_template_kwargs"), dict):
            body["chat_template_kwargs"] = req["chat_template_kwargs"]
        elif req.get("enable_thinking") is not None:
            body["chat_template_kwargs"] = {"enable_thinking": bool(req["enable_thinking"])}
        if isinstance(req.get("tools"), list) and req["tools"]:
            body["tools"] = req["tools"]
        if req.get("cache_prompt") is not None:
            body["cache_prompt"] = bool(req["cache_prompt"])

        # Pinjam slot worker dalam thread supaya tidak menyekat event loop FastAPI
        try:
            worker = await asyncio.to_thread(
                pool_manager.acquire_worker,
                variant=variant,
                use_mmproj=use_mmproj,
                use_mtp=use_mtp,
                n_ctx=n_ctx,
                draft_n_max=draft_n_max,
            )
        except Exception as exc:
            return JSONResponse({"ok": False, "error": f"Slot worker gagal diperoleh: {exc}"}, status_code=503)

        if not want_stream:
            try:
                async with httpx.AsyncClient(timeout=300.0) as client:
                    resp = await client.post(f"{worker.base_url}/v1/chat/completions", json=body)
                return JSONResponse(resp.json(), status_code=resp.status_code)
            except Exception as exc:
                return JSONResponse({"ok": False, "error": str(exc)}, status_code=502)
            finally:
                pool_manager.release_worker(worker)

        async def sse_generator() -> AsyncIterator[bytes]:
            try:
                async with httpx.AsyncClient(timeout=httpx.Timeout(300.0, connect=30.0)) as client:
                    async with client.stream("POST", f"{worker.base_url}/v1/chat/completions", json=body) as resp:
                        if resp.status_code != 200:
                            err_txt = (await resp.aread()).decode("utf-8", errors="ignore")[:500]
                            err_evt = json.dumps({"error": {"message": f"llama-server HTTP {resp.status_code}: {err_txt}"}})
                            yield f"data: {err_evt}\n\ndata: [DONE]\n\n".encode("utf-8")
                            return
                        async for chunk in resp.aiter_bytes():
                            if chunk:
                                yield chunk
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                err_evt = json.dumps({"error": {"message": str(exc)}})
                yield f"data: {err_evt}\n\ndata: [DONE]\n\n".encode("utf-8")
            finally:
                pool_manager.release_worker(worker)

        return StreamingResponse(
            sse_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    return router
