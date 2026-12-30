# -*- coding: utf-8 -*-
"""
FastAPI Router untuk OpenRouter Proxy (/opr/*) + Unified Dispatcher (/v1/*)
yang mengekalkan keserasian penuh dengan cohere_proxy di mini-engine.
"""
from __future__ import annotations

import hmac
import os
import time
from typing import Any, Awaitable, Callable, Dict, List, Optional

from fastapi import APIRouter, HTTPException, Request  # type: ignore[import-not-found]
from fastapi.responses import JSONResponse, PlainTextResponse, StreamingResponse  # type: ignore[import-not-found]

from .catalog import OpenRouterCatalog
from .client import OpenRouterClient
from .config import OPR_CONFIG
from .help_docs import build_opr_help_markdown, build_opr_help_payload
from .router import OpenRouterRedisRouter

CohereChatFallback = Callable[[Request], Awaitable[Any]]


# [PENANDA FUNGSI: OPR_HF_TOKEN_AUTH_GUARD]
def _get_allowed_tokens() -> List[str]:
    tokens: List[str] = []
    for k in ("SSE_HF_TOKEN", "HF_TOKEN", "HUGGINGFACE_HUB_TOKEN"):
        v = os.getenv(k, "").strip()
        if v and v not in tokens:
            tokens.append(v)
    return tokens


def _verify_hf_bearer(request: Request) -> None:
    allowed = _get_allowed_tokens()
    if not allowed:
        raise HTTPException(
            status_code=503,
            detail="Pengesahan server tidak dikonfigurasi (tiada SSE_HF_TOKEN / HF_TOKEN).",
        )
    auth = request.headers.get("authorization", "").strip()
    if not auth.lower().startswith("bearer "):
        raise HTTPException(
            status_code=401,
            detail="Pengesahan diperlukan: guna header Authorization: Bearer <HF_TOKEN>.",
        )
    provided = auth[7:].strip()
    if not provided or not any(hmac.compare_digest(provided, tok) for tok in allowed):
        raise HTTPException(status_code=401, detail="Token HF tidak sah.")


def is_openrouter_model(model_name: Any) -> bool:
    """Model OpenRouter menggunakan format provider/model (ada '/') atau prefix 'opr:'."""
    m = str(model_name or "").strip()
    if not m:
        return False
    return m.lower().startswith("opr:") or ("/" in m)


def _strip_opr_prefix(model_name: str) -> str:
    m = str(model_name or "").strip()
    if m.lower().startswith("opr:"):
        return m[4:].strip()
    return m


def _extract_assistant_text(resp_dict: Dict[str, Any]) -> str:
    choices = resp_dict.get("choices") or []
    if not choices or not isinstance(choices[0], dict):
        return ""
    msg = choices[0].get("message") or {}
    content = msg.get("content")
    return content if isinstance(content, str) else ""


# [PENANDA FUNGSI: BUILD_OPR_PROXY_ROUTER]
def build_opr_proxy_router(
    cohere_chat_fallback: Optional[CohereChatFallback] = None,
) -> APIRouter:
    api = APIRouter()
    router_core = OpenRouterRedisRouter()
    client = OpenRouterClient(router=router_core)
    catalog = OpenRouterCatalog()

    async def _handle_openrouter_chat(request: Request, body: Dict[str, Any]):
        messages = body.get("messages")
        if not isinstance(messages, list) or not messages:
            raise HTTPException(status_code=400, detail="Parameter `messages` diperlukan.")

        raw_model = str(body.get("model") or "").strip()
        if not raw_model:
            raise HTTPException(status_code=400, detail="Parameter `model` OpenRouter diperlukan.")

        payload = dict(body)
        payload["model"] = _strip_opr_prefix(raw_model)

        session_id = str(
            body.get("session_id") or request.headers.get("x-session-id") or ""
        ).strip()
        if session_id and len(messages) == 1:
            history = router_core.load_session_messages(session_id)
            if history:
                messages = history + messages
                payload["messages"] = messages

        stream = bool(payload.get("stream", False))
        force_long = bool(
            body.get("force_long_timeout")
            or request.headers.get("x-opr-long-timeout", "").strip().lower() in ("1", "true", "yes")
        )

        if not stream:
            try:
                res = client.chat_completion(payload, force_long_timeout=force_long)
            except Exception as exc:
                raise HTTPException(status_code=502, detail=str(exc))

            if session_id:
                reply_txt = _extract_assistant_text(res)
                if reply_txt:
                    router_core.save_session_messages(
                        session_id,
                        messages + [{"role": "assistant", "content": reply_txt}],
                    )
            return JSONResponse(res)

        def _on_stream_done(full_text: str) -> None:
            if session_id and full_text:
                router_core.save_session_messages(
                    session_id,
                    messages + [{"role": "assistant", "content": full_text}],
                )

        return StreamingResponse(
            client.stream_chat(
                payload,
                force_long_timeout=force_long,
                on_complete=_on_stream_done if session_id else None,
            ),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no",
            },
        )

    async def _handle_openrouter_responses(request: Request, body: Dict[str, Any]):
        if "input" not in body or body.get("input") is None:
            raise HTTPException(status_code=400, detail="Parameter `input` diperlukan untuk /v1/responses.")

        raw_model = str(body.get("model") or "").strip()
        if not raw_model:
            raise HTTPException(status_code=400, detail="Parameter `model` OpenRouter diperlukan.")

        payload = dict(body)
        payload["model"] = _strip_opr_prefix(raw_model)

        stream = bool(payload.get("stream", False))
        force_long = bool(
            body.get("force_long_timeout")
            or request.headers.get("x-opr-long-timeout", "").strip().lower() in ("1", "true", "yes")
        )

        if not stream:
            try:
                res = client.responses_completion(payload, force_long_timeout=force_long)
            except Exception as exc:
                raise HTTPException(status_code=502, detail=str(exc))
            return JSONResponse(res)

        return StreamingResponse(
            client.stream_responses(
                payload,
                force_long_timeout=force_long,
            ),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no",
            },
        )

    @api.get("/opr/help")
    async def opr_help(request: Request, format: Optional[str] = None):
        base = str(request.base_url).rstrip("/")
        if (format or "").lower() == "md":
            return PlainTextResponse(build_opr_help_markdown(base), media_type="text/markdown")
        return JSONResponse(build_opr_help_payload(base))

    @api.get("/opr/status")
    async def opr_status(request: Request):
        _verify_hf_bearer(request)
        summary = router_core.status_summary()
        summary["catalog"] = catalog.stats()
        return JSONResponse(summary)

    @api.get("/opr/models")
    async def opr_models(
        request: Request,
        free: bool = False,
        refresh: bool = False,
    ):
        _verify_hf_bearer(request)
        if refresh:
            catalog.refresh(force=True)
        models = catalog.get_openai_model_entries(free_only=free)
        return JSONResponse({
            "object": "list",
            "data": models,
            "catalog_stats": catalog.stats(),
        })

    @api.delete("/opr/sessions/{session_id}")
    async def opr_delete_session(request: Request, session_id: str):
        _verify_hf_bearer(request)
        deleted = router_core.delete_session_messages(session_id)
        return JSONResponse({"ok": True, "session_id": session_id, "deleted": deleted})

    @api.post("/opr/chat")
    async def opr_native_chat(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        return await _handle_openrouter_chat(request, body)

    @api.get("/v1/models")
    async def unified_list_models(request: Request, free: bool = False):
        _verify_hf_bearer(request)
        now_ts = int(time.time())
        combined: List[Dict[str, Any]] = [
            {"id": "north-mini-code-1.0", "object": "model", "created": now_ts, "owned_by": "cohere-proxy"},
            {"id": "Qwen3-Embedding-0.6B-Q8_0.gguf", "object": "model", "created": now_ts, "owned_by": "mini-engine-local"},
        ]
        if OPR_CONFIG.include_openrouter_in_v1_models:
            combined.extend(catalog.get_openai_model_entries(free_only=free))
        return JSONResponse({"object": "list", "data": combined})

    @api.post("/v1/chat/completions")
    async def unified_chat_completions(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        model_id = body.get("model")

        if is_openrouter_model(model_id):
            return await _handle_openrouter_chat(request, body)

        if cohere_chat_fallback is not None:
            return await cohere_chat_fallback(request)

        raise HTTPException(
            status_code=400,
            detail=(
                "Model tidak dikenali untuk OpenRouter (guna format provider/model seperti 'qwen/...:free' "
                "atau pastikan cohere_proxy aktif untuk model Cohere)."
            ),
        )

    @api.post("/v1/responses")
    async def unified_responses(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        return await _handle_openrouter_responses(request, body)

    return api
