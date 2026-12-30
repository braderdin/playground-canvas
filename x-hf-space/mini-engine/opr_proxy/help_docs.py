# -*- coding: utf-8 -*-
"""Dokumentasi /opr/help untuk OpenRouter OpenAI-compatible proxy."""
from __future__ import annotations

from typing import Any, Dict

from .config import OPR_CONFIG


# [PENANDA FUNGSI: OPR_BUILD_HELP_PAYLOAD]
def build_opr_help_payload(base_url: str = "https://braderdin007-mini-engine.hf.space") -> Dict[str, Any]:
    return {
        "service": "Mini-Engine OpenRouter OpenAI-Compatible Proxy",
        "auth": {
            "required": True,
            "header": "Authorization: Bearer <SSE_HF_TOKEN or HF_TOKEN>",
            "note": "Semua kunci OpenRouter & Redis kekal selamat dalam HF Secrets.",
        },
        "openai_compatible_base_url": f"{base_url}/v1",
        "routing_rule": {
            "openrouter": "Model ID mengandungi '/' (contoh: qwen/..., deepseek/..., google/..., :free) atau prefix 'opr:'.",
            "cohere": "Model ID tanpa '/' seperti 'north-mini-code-1.0' terus dihala ke cohere_proxy sedia ada.",
        },
        "endpoints": {
            "GET /opr/help": "Dokumentasi ini (tambah ?format=md untuk Markdown).",
            "GET /opr/status": "Status jumlah kunci, Redis PING, cooldown aktif, cache katalog & config.",
            "GET /opr/models": "Katalog model live OpenRouter berserta context_length asal (?free=true, ?refresh=true).",
            "GET /v1/models": "Senarai gabungan Cohere + Local Embedding + katalog live OpenRouter.",
            "POST /v1/chat/completions": "Endpoint OpenAI-compatible serasi Cline/Roo Code/Copilot/Chatbox/LobeHub (stream & non-stream, tools, vision, kvcache/prompt-cache).",
            "POST /opr/chat": "Alias terus ke OpenRouter (sokong session_id Redis TTL 7 hari).",
            "DELETE /opr/sessions/{session_id}": "Padam sejarah sesi Redis tertentu.",
        },
        "session_modes": {
            "ide_stateless": "Jangan hantar session_id — 100% stateless OpenAI-compatible.",
            "python_stateful": "Hantar session_id (dalam JSON body atau header X-Session-Id) — sejarah disimpan di Redis selama 7 hari.",
        },
        "active_config_defaults": OPR_CONFIG.to_public_dict(),
    }


def build_opr_help_markdown(base_url: str = "https://braderdin007-mini-engine.hf.space") -> str:
    cfg = OPR_CONFIG.to_public_dict()
    return (
        "# Mini-Engine OpenRouter Proxy — `/opr/help`\n\n"
        f"- **OpenAI-Compatible Base URL:** `{base_url}/v1`\n"
        "- **Auth:** `Authorization: Bearer <SSE_HF_TOKEN / HF_TOKEN>`\n"
        "- **Routing Pintar:** Model ada `/` (atau `opr:`) → OpenRouter; `north-mini-code-1.0` → Cohere.\n"
        f"- **Round-Robin & Jeda:** `+1` Redis atomik (`opr:*`) | jeda `{cfg['min_delay_sec']}s` | "
        f"cooldown `{cfg['cooldown_transient_sec']}s` (429/5xx) / `{cfg['cooldown_invalid_sec']}s` (401/403)\n"
        f"- **Timeout / Sesi:** `{cfg['timeout_normal_sec']}s` biasa / `{cfg['timeout_long_sec']}s` max (stream/kod panjang) | "
        f"sesi Redis TTL `{cfg['session_ttl_sec']}s` (7 hari)\n\n"
        "## Endpoint\n"
        "- `GET /opr/help` (`?format=md` untuk Markdown)\n"
        "- `GET /opr/status` (Auth)\n"
        "- `GET /opr/models` (Auth — `?free=true`, `?refresh=true`)\n"
        "- `GET /v1/models` (Auth — gabungan Cohere + Local + OpenRouter live)\n"
        "- `POST /v1/chat/completions` (Auth — tools, vision, kvcache, reasoning, SSE real-time)\n"
        "- `POST /opr/chat` (Auth — terus ke OpenRouter + `session_id`)\n"
        "- `DELETE /opr/sessions/{session_id}` (Auth)\n"
    )
