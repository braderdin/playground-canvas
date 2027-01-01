# -*- coding: utf-8 -*-
"""
FastAPI Router for OpenAI-compatible Base URL (/v1/*), native /cohere/chat,
/cohere/status, and /help — protected by 1x HF Token auth.
"""
from __future__ import annotations

import base64
import hmac
import json
import os
import time
import uuid
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, HTTPException, Request  # type: ignore[import-not-found]
from fastapi.responses import JSONResponse, PlainTextResponse, StreamingResponse  # type: ignore[import-not-found]

from .client import CohereV2Client
from .compactor import compact_session_messages
from .config import COHERE_CONFIG
from .help_docs import build_help_markdown, build_help_payload
from .router import CohereRedisRouter


# [PENANDA FUNGSI: HF_TOKEN_AUTH_GUARD]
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


def _map_finish_reason_to_openai(cohere_reason: str, has_tools: bool) -> str:
    r = (cohere_reason or "").upper()
    if has_tools or r == "TOOL_CALL":
        return "tool_calls"
    if r == "MAX_TOKENS":
        return "length"
    return "stop"


def _to_openai_usage(usage: Dict[str, Any]) -> Dict[str, int]:
    toks = usage.get("tokens") or {}
    p_tok = int(toks.get("input_tokens") or 0)
    c_tok = int(toks.get("output_tokens") or 0)
    return {
        "prompt_tokens": p_tok,
        "completion_tokens": c_tok,
        "total_tokens": p_tok + c_tok,
    }


def _to_openai_response(res: Dict[str, Any]) -> Dict[str, Any]:
    created = int(time.time())
    tc_out: List[Dict[str, Any]] = []
    for tc in res.get("tool_calls") or []:
        tc_out.append({
            "id": tc.get("id") or f"call_{uuid.uuid4().hex[:12]}",
            "type": "function",
            "function": {
                "name": tc["function"]["name"],
                "arguments": tc["function"]["arguments"],
            },
        })

    msg: Dict[str, Any] = {"role": "assistant", "content": res.get("text") or (None if tc_out else "")}
    if tc_out:
        msg["tool_calls"] = tc_out
    if res.get("thinking"):
        msg["reasoning_content"] = res["thinking"]

    return {
        "id": res.get("id") or f"chatcmpl-{uuid.uuid4().hex[:16]}",
        "object": "chat.completion",
        "created": created,
        "model": res.get("model", COHERE_CONFIG.default_model),
        "choices": [{
            "index": 0,
            "message": msg,
            "finish_reason": _map_finish_reason_to_openai(res.get("finish_reason", ""), bool(tc_out)),
        }],
        "usage": _to_openai_usage(res.get("usage") or {}),
        "cohere_meta": {
            "key_index": res.get("key_index"),
            "elapsed_s": res.get("elapsed_s"),
            "within_ideal_3m": res.get("within_ideal_3m"),
            "cached_tokens": (res.get("usage") or {}).get("cached_tokens", 0),
        },
    }


# [PENANDA FUNGSI: BUILD_COHERE_PROXY_ROUTER]
def build_cohere_proxy_router() -> APIRouter:
    api = APIRouter()
    router_core = CohereRedisRouter()
    client = CohereV2Client(router=router_core)

    @api.get("/help")
    @api.get("/cohere/help")
    async def cohere_help(request: Request, format: Optional[str] = None):
        base = str(request.base_url).rstrip("/")
        if (format or "").lower() == "md":
            return PlainTextResponse(build_help_markdown(base), media_type="text/markdown")
        return JSONResponse(build_help_payload(base))

    @api.get("/cohere/status")
    async def cohere_status(request: Request):
        _verify_hf_bearer(request)
        return JSONResponse(router_core.status_summary())

    @api.get("/v1/models")
    async def list_models(request: Request):
        _verify_hf_bearer(request)
        now_ts = int(time.time())
        return JSONResponse({
            "object": "list",
            "data": [
                {"id": "north-mini-code-1.0", "object": "model", "created": now_ts, "owned_by": "cohere-proxy"},
                {"id": "Qwen3-Embedding-0.6B-Q8_0.gguf", "object": "model", "created": now_ts, "owned_by": "mini-engine-local"},
            ],
        })

    @api.post("/v1/chat/completions")
    async def openai_chat_completions(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        messages = body.get("messages") or []
        if not isinstance(messages, list) or not messages:
            raise HTTPException(status_code=400, detail="Parameter `messages` diperlukan.")

        session_id = str(body.get("session_id") or request.headers.get("x-session-id") or "").strip()
        if session_id and len(messages) == 1:
            history = router_core.load_session_messages(session_id)
            if history:
                messages = history + messages

        eff_thinking = body.get("thinking")
        if eff_thinking is None and body.get("reasoning_effort") is not None:
            re_val = str(body.get("reasoning_effort") or "").strip().lower()
            if re_val == "none":
                eff_thinking = {"type": "disabled"}
            elif re_val == "high":
                eff_thinking = {"type": "enabled", "token_budget": COHERE_CONFIG.default_thinking_budget}

        stream = bool(body.get("stream", False))
        call_kwargs: Dict[str, Any] = {
            "model": body.get("model") or COHERE_CONFIG.default_model,
            "max_tokens": body.get("max_tokens"),
            "temperature": body.get("temperature"),
            "p": body.get("top_p", body.get("p")),
            "k": body.get("top_k", body.get("k")),
            "tools": body.get("tools"),
            "tool_choice": body.get("tool_choice"),
            "strict_tools": body.get("strict_tools"),
            "thinking": eff_thinking,
            "response_format": body.get("response_format"),
            "stop_sequences": body.get("stop"),
            "seed": body.get("seed"),
            "frequency_penalty": body.get("frequency_penalty"),
            "presence_penalty": body.get("presence_penalty"),
        }

        if not stream:
            try:
                res = client.chat(messages=messages, stream=False, **call_kwargs)
            except ValueError as ve:
                raise HTTPException(status_code=400, detail=str(ve))
            except Exception as exc:
                raise HTTPException(status_code=502, detail=str(exc))

            if session_id and res.get("text"):
                router_core.save_session_messages(
                    session_id,
                    (messages + [{"role": "assistant", "content": res["text"]}])[-200:],
                )
            return JSONResponse(_to_openai_response(res))

        # OpenAI SSE Streaming response (real-time token-by-token)
        def _sse_gen():
            cid = f"chatcmpl-{uuid.uuid4().hex[:16]}"
            created = int(time.time())
            model_name = call_kwargs["model"]
            sent_role = False
            finish_reason = ""
            has_tools = False
            final_text = ""

            def _emit_chunk(delta: Dict[str, Any], reason: Optional[str] = None) -> str:
                nonlocal sent_role
                payload_delta = dict(delta)
                if not sent_role and reason is None:
                    payload_delta["role"] = "assistant"
                    sent_role = True
                obj = {
                    "id": cid,
                    "object": "chat.completion.chunk",
                    "created": created,
                    "model": model_name,
                    "choices": [{"index": 0, "delta": payload_delta, "finish_reason": reason}],
                }
                return f"data: {json.dumps(obj, ensure_ascii=False)}\n\n"

            try:
                for evt in client.stream_chat_events(messages=messages, **call_kwargs):
                    et = evt.get("type")
                    if et == "thinking":
                        yield _emit_chunk({"reasoning_content": evt["delta"]})
                    elif et == "text":
                        yield _emit_chunk({"content": evt["delta"]})
                    elif et == "tool_call_start":
                        has_tools = True
                        yield _emit_chunk({
                            "tool_calls": [{
                                "index": evt["index"],
                                "id": evt.get("id") or f"call_{uuid.uuid4().hex[:12]}",
                                "type": "function",
                                "function": {"name": evt.get("name", ""), "arguments": evt.get("arguments", "")},
                            }]
                        })
                    elif et == "tool_call_delta":
                        has_tools = True
                        yield _emit_chunk({
                            "tool_calls": [{
                                "index": evt["index"],
                                "function": {"arguments": evt.get("arguments", "")},
                            }]
                        })
                    elif et == "end":
                        finish_reason = str(evt.get("finish_reason") or "")
                        has_tools = has_tools or bool(evt.get("has_tools"))
                        final_text = str(evt.get("text") or "")
            except Exception as exc:
                err_evt = {"error": {"message": str(exc), "type": "proxy_error"}}
                yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n"
                yield "data: [DONE]\n\n"
                return

            yield _emit_chunk({}, _map_finish_reason_to_openai(finish_reason, has_tools))
            yield "data: [DONE]\n\n"

            if session_id and final_text:
                router_core.save_session_messages(
                    session_id,
                    (messages + [{"role": "assistant", "content": final_text}])[-200:],
                )

        return StreamingResponse(
            _sse_gen(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @api.post("/cohere/chat")
    async def native_cohere_chat(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        messages = body.get("messages") or []
        if not isinstance(messages, list) or not messages:
            raise HTTPException(status_code=400, detail="Parameter `messages` diperlukan.")

        session_id = str(body.get("session_id") or "").strip()
        if session_id and len(messages) == 1:
            history = router_core.load_session_messages(session_id)
            if history:
                messages = history + messages

        compact_meta: Optional[Dict[str, Any]] = None
        if session_id or body.get("compact_threshold_tokens"):
            messages, compact_meta = compact_session_messages(
                client=client,
                model=body.get("model"),
                messages=messages,
                enabled=body.get("auto_compact"),
                threshold_override=body.get("compact_threshold_tokens"),
                keep_recent_override=body.get("compact_keep_recent"),
            )
            if session_id and compact_meta.get("compacted"):
                router_core.save_session_messages(session_id, messages[-200:])

        try:
            res = client.chat(
                messages=messages,
                model=body.get("model"),
                stream=bool(body.get("stream", False)),
                max_tokens=body.get("max_tokens"),
                temperature=body.get("temperature"),
                p=body.get("p", body.get("top_p")),
                k=body.get("k", body.get("top_k")),
                tools=body.get("tools"),
                tool_choice=body.get("tool_choice"),
                strict_tools=body.get("strict_tools"),
                thinking=body.get("thinking"),
                response_format=body.get("response_format"),
                documents=body.get("documents"),
                safety_mode=body.get("safety_mode"),
                stop_sequences=body.get("stop_sequences"),
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))

        if session_id and res.get("text"):
            router_core.save_session_messages(
                session_id,
                (messages + [{"role": "assistant", "content": res["text"]}])[-200:],
            )
        if compact_meta is not None:
            res["compaction"] = compact_meta
        return JSONResponse(res)

    @api.post("/cohere/embed")
    async def native_cohere_embed(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        try:
            res = client.embed(
                model=body.get("model") or "embed-v5.0-fast",
                input_type=body.get("input_type") or "search_document",
                texts=body.get("texts"),
                images=body.get("images"),
                inputs=body.get("inputs"),
                output_dimension=body.get("output_dimension"),
                embedding_types=body.get("embedding_types"),
                truncate=body.get("truncate"),
                max_tokens=body.get("max_tokens"),
                priority=body.get("priority"),
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))
        return JSONResponse(res)

    @api.post("/cohere/rerank")
    async def native_cohere_rerank(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        try:
            res = client.rerank(
                query=body.get("query") or "",
                documents=body.get("documents") or [],
                model=body.get("model") or "rerank-v5.0-fast",
                top_n=body.get("top_n"),
                max_tokens_per_doc=body.get("max_tokens_per_doc"),
                relevant_spans=body.get("relevant_spans"),
                priority=body.get("priority"),
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))
        return JSONResponse(res)

    @api.post("/cohere/parse")
    async def native_cohere_parse(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        doc = body.get("document")
        if not isinstance(doc, dict) and body.get("image_url"):
            doc = {"type": "image_url", "image_url": body.get("image_url")}
        try:
            res = client.parse(
                document=doc or {},
                model=body.get("model") or "parse-v5.1",
                output_format=body.get("output_format") or "markdown",
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))
        return JSONResponse(res)

    @api.post("/cohere/transcribe")
    async def native_cohere_transcribe(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        try:
            res = client.transcribe(
                audio_base64=body.get("audio_base64") or "",
                filename=body.get("filename") or "sample.wav",
                content_type=body.get("content_type") or "audio/wav",
                model=body.get("model") or "cohere-transcribe-2.0-nano",
                language=body.get("language") or "auto",
                response_format=body.get("response_format") or "verbose_json",
                timestamp_granularities=body.get("timestamp_granularities"),
                transcript_mode=body.get("transcript_mode"),
                temperature=body.get("temperature"),
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))
        return JSONResponse(res)

    @api.post("/v1/embeddings")
    async def openai_embeddings(request: Request):
        _verify_hf_bearer(request)
        body = await request.json()
        raw_input = body.get("input")
        if isinstance(raw_input, str):
            texts = [raw_input]
        elif isinstance(raw_input, list):
            texts = [str(x) for x in raw_input]
        else:
            raise HTTPException(status_code=400, detail="Parameter `input` (str atau list[str]) diperlukan.")
        if not texts:
            raise HTTPException(status_code=400, detail="Parameter `input` tidak boleh kosong.")

        model_name = str(body.get("model") or "embed-v5.0-fast").strip()
        enc_fmt = str(body.get("encoding_format") or "float").strip().lower()
        if enc_fmt not in ("float", "base64"):
            raise HTTPException(status_code=400, detail="encoding_format mesti 'float' atau 'base64'.")

        try:
            res = client.embed(
                model=model_name,
                input_type=str(body.get("input_type") or "search_document"),
                texts=texts,
                embedding_types=[enc_fmt],
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))

        emb_obj = res.get("embeddings") or {}
        vecs = emb_obj.get(enc_fmt) if isinstance(emb_obj, dict) else (emb_obj if isinstance(emb_obj, list) else [])
        meta_toks = ((res.get("meta") or {}).get("billed_units") or {}).get("input_tokens") or 0
        p_tok = int(meta_toks)
        return JSONResponse({
            "object": "list",
            "data": [
                {"object": "embedding", "index": i, "embedding": vec}
                for i, vec in enumerate(vecs or [])
            ],
            "model": model_name,
            "usage": {"prompt_tokens": p_tok, "total_tokens": p_tok},
        })

    @api.post("/v1/audio/transcriptions")
    async def openai_audio_transcriptions(request: Request):
        _verify_hf_bearer(request)
        form = await request.form()
        upload = form.get("file")
        if upload is None or not hasattr(upload, "read"):
            raise HTTPException(status_code=400, detail="Fail audio `file` (multipart) diperlukan.")

        raw_bytes = await upload.read()
        if not raw_bytes:
            raise HTTPException(status_code=400, detail="Fail audio `file` kosong.")
        b64_audio = base64.b64encode(raw_bytes).decode("ascii")
        temp_raw = form.get("temperature")
        temp_val = None
        if temp_raw not in (None, ""):
            try:
                temp_val = float(temp_raw)
            except ValueError:
                raise HTTPException(status_code=400, detail="Parameter `temperature` mesti nombor.")

        ts_gran = form.getlist("timestamp_granularities[]") or form.getlist("timestamp_granularities") or None
        try:
            res = client.transcribe(
                audio_base64=b64_audio,
                filename=getattr(upload, "filename", None) or "audio.wav",
                content_type=getattr(upload, "content_type", None) or "audio/wav",
                model=str(form.get("model") or "cohere-transcribe-2.0"),
                language=str(form.get("language") or "auto"),
                response_format=str(form.get("response_format") or "json"),
                timestamp_granularities=[str(g) for g in ts_gran] if ts_gran else None,
                temperature=temp_val,
            )
        except ValueError as ve:
            raise HTTPException(status_code=400, detail=str(ve))
        except Exception as exc:
            raise HTTPException(status_code=502, detail=str(exc))
        return JSONResponse(res)

    return api
