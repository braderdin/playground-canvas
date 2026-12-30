# -*- coding: utf-8 -*-
"""
Klien Passthrough OpenRouter OpenAI-Compatible (opr_proxy/client.py)
- Menggunakan `httpx` dengan timeout berasingan: connect (15s), read (180s/300s).
- Teruskan penuh: tools, tool_choice, vision (image_url), kvcache (cache_control),
  reasoning, provider, response_format, transforms, plugins, dan SSE streaming.
- Auto-failover merentas kunci +1 HANYA sebelum bait pertama SSE dihantar ke klien.
"""
from __future__ import annotations

import json
import time
from typing import Any, Callable, Dict, Iterator, List, Optional

import httpx

from .config import OPR_CONFIG
from .router import OpenRouterRedisRouter

INVALID_KEY_CODES = {401, 402, 403}        # Cooldown kunci 24 jam + failover
KEY_RATE_LIMIT_CODES = {429}              # Cooldown kunci 150s + failover
MODEL_TRANSIENT_CODES = {408, 500, 502, 503, 504}  # Jangan kunci API key; retry max 5x + model cooldown 60s
MAX_FAILOVER_ATTEMPTS = 5  # Had keselamatan supaya 1 model sesak tidak mengunci semua kunci Redis
MODEL_COOLDOWN_SEC = 60

# Medan dalaman proxy yang tidak boleh dihantar ke OpenRouter
INTERNAL_PAYLOAD_KEYS = {
    "session_id",
    "force_long_timeout",
    "max_attempts",
    "opr_meta",
}


# [PENANDA FUNGSI: OPR_CLIENT_HELPERS]
def _build_headers(api_key: str, *, stream: bool = False) -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "text/event-stream" if stream else "application/json",
        "HTTP-Referer": OPR_CONFIG.http_referer,
        "X-Title": OPR_CONFIG.x_title,
    }


def _sanitize_payload(raw_body: Dict[str, Any], *, stream: bool) -> Dict[str, Any]:
    """Kekalkan semua parameter OpenRouter / OpenAI tanpa membuang tools/vision/cache."""
    payload = {k: v for k, v in raw_body.items() if k not in INTERNAL_PAYLOAD_KEYS}
    payload["stream"] = bool(stream)
    return payload


def _parse_int_or_none(val: Any) -> Optional[int]:
    if val is None or val == "":
        return None
    try:
        return int(val)
    except (TypeError, ValueError):
        return None


def _extract_stream_text_delta(sse_line: str) -> str:
    if not sse_line.startswith("data:"):
        return ""
    raw = sse_line[5:].strip()
    if not raw or raw == "[DONE]":
        return ""
    try:
        evt = json.loads(raw)
    except json.JSONDecodeError:
        return ""
    choices = evt.get("choices") or []
    if not choices or not isinstance(choices[0], dict):
        return ""
    delta = choices[0].get("delta") or {}
    content = delta.get("content")
    return content if isinstance(content, str) else ""


# [PENANDA FUNGSI: OPR_HTTP_CLIENT]
class OpenRouterClient:
    def __init__(self, router: Optional[OpenRouterRedisRouter] = None) -> None:
        self.router = router or OpenRouterRedisRouter()

    @property
    def chat_url(self) -> str:
        return f"{OPR_CONFIG.openrouter_base_url}/chat/completions"

    def chat_completion(
        self,
        body: Dict[str, Any],
        *,
        max_attempts: Optional[int] = None,
        force_long_timeout: bool = False,
    ) -> Dict[str, Any]:
        payload = _sanitize_payload(body, stream=False)
        max_tokens = _parse_int_or_none(payload.get("max_tokens"))
        read_timeout = OPR_CONFIG.resolve_read_timeout(
            stream=False,
            max_tokens=max_tokens,
            force_long=force_long_timeout or bool(body.get("force_long_timeout")),
        )
        timeout = httpx.Timeout(
            connect=OPR_CONFIG.connect_timeout_sec,
            read=read_timeout,
            write=30.0,
            pool=OPR_CONFIG.connect_timeout_sec,
        )

        total_keys = max(1, self.router.total_keys)
        attempts_limit = min(int(max_attempts or body.get("max_attempts") or MAX_FAILOVER_ATTEMPTS), total_keys, MAX_FAILOVER_ATTEMPTS)
        tried: set[int] = set()
        attempt_logs: List[Dict[str, Any]] = []
        last_err: Optional[Exception] = None

        for attempt_no in range(1, attempts_limit + 1):
            lease = self.router.acquire_key(exclude_indices=tried, apply_delay=True)
            tried.add(lease.index)
            t0 = time.monotonic()

            try:
                with httpx.Client(timeout=timeout) as client:
                    resp = client.post(
                        self.chat_url,
                        headers=_build_headers(lease.api_key, stream=False),
                        json=payload,
                    )
                elapsed = round(time.monotonic() - t0, 3)

                if resp.status_code in INVALID_KEY_CODES or resp.status_code in KEY_RATE_LIMIT_CODES:
                    err_snippet = (resp.text or "")[:240]
                    ttl = self.router.mark_cooldown(lease.index, resp.status_code, reason=err_snippet)
                    attempt_logs.append({
                        "attempt": attempt_no,
                        "key_index": lease.index,
                        "status": resp.status_code,
                        "scope": "key",
                        "cooldown_ttl_s": ttl,
                        "elapsed_s": elapsed,
                    })
                    last_err = RuntimeError(f"OpenRouter HTTP {resp.status_code} on key #{lease.index:02d}")
                    continue

                if resp.status_code in MODEL_TRANSIENT_CODES:
                    err_snippet = (resp.text or "")[:240]
                    attempt_logs.append({
                        "attempt": attempt_no,
                        "key_index": lease.index,
                        "status": resp.status_code,
                        "scope": "model",
                        "cooldown_ttl_s": 0,
                        "elapsed_s": elapsed,
                    })
                    last_err = RuntimeError(f"OpenRouter model/provider HTTP {resp.status_code} (key #{lease.index:02d} kekal sihat)")
                    if attempt_no >= attempts_limit:
                        self.router.mark_model_cooldown(str(payload.get('model') or ''), resp.status_code, MODEL_COOLDOWN_SEC, err_snippet)
                    continue

                if resp.status_code >= 400:
                    err_snippet = (resp.text or "")[:400]
                    raise RuntimeError(f"OpenRouter HTTP {resp.status_code} (key #{lease.index:02d}): {err_snippet}")

                data = resp.json()
                if isinstance(data, dict):
                    data["opr_meta"] = {
                        "key_index": lease.index,
                        "rr_counter": lease.rr_counter,
                        "wait_applied_s": lease.wait_applied_s,
                        "elapsed_s": elapsed,
                        "read_timeout_s": read_timeout,
                        "attempts": attempt_no,
                        "attempt_logs": attempt_logs,
                    }
                return data
            except RuntimeError:
                raise
            except Exception as exc:
                elapsed = round(time.monotonic() - t0, 3)
                attempt_logs.append({
                    "attempt": attempt_no,
                    "key_index": lease.index,
                    "status": "network_or_timeout",
                    "error": str(exc)[:180],
                    "elapsed_s": elapsed,
                })
                last_err = exc
                continue

        raise RuntimeError(
            f"Semua {attempts_limit} cubaan kunci OpenRouter gagal. Ralat terakhir: {last_err}"
        )

    def stream_chat(
        self,
        body: Dict[str, Any],
        *,
        max_attempts: Optional[int] = None,
        force_long_timeout: bool = False,
        on_complete: Optional[Callable[[str], None]] = None,
    ) -> Iterator[bytes]:
        """
        SSE streaming baris demi baris terus daripada OpenRouter.
        Auto-failover HANYA berlaku sebelum bait pertama dihantar ke klien.
        """
        payload = _sanitize_payload(body, stream=True)
        max_tokens = _parse_int_or_none(payload.get("max_tokens"))
        read_timeout = OPR_CONFIG.resolve_read_timeout(
            stream=True,
            max_tokens=max_tokens,
            force_long=force_long_timeout or bool(body.get("force_long_timeout")),
        )
        timeout = httpx.Timeout(
            connect=OPR_CONFIG.connect_timeout_sec,
            read=read_timeout,
            write=30.0,
            pool=OPR_CONFIG.connect_timeout_sec,
        )

        total_keys = max(1, self.router.total_keys)
        attempts_limit = min(int(max_attempts or body.get("max_attempts") or MAX_FAILOVER_ATTEMPTS), total_keys, MAX_FAILOVER_ATTEMPTS)
        tried: set[int] = set()
        last_err: Optional[Exception] = None

        for _attempt_no in range(1, attempts_limit + 1):
            lease = self.router.acquire_key(exclude_indices=tried, apply_delay=True)
            tried.add(lease.index)
            emitted_any = False
            collected_text: List[str] = []

            try:
                with httpx.Client(timeout=timeout) as client:
                    with client.stream(
                        "POST",
                        self.chat_url,
                        headers=_build_headers(lease.api_key, stream=True),
                        json=payload,
                    ) as resp:
                        if resp.status_code in INVALID_KEY_CODES or resp.status_code in KEY_RATE_LIMIT_CODES:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:240]
                            self.router.mark_cooldown(lease.index, resp.status_code, reason=err_body)
                            last_err = RuntimeError(f"OpenRouter HTTP {resp.status_code} on key #{lease.index:02d}")
                            continue

                        if resp.status_code in MODEL_TRANSIENT_CODES:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:240]
                            last_err = RuntimeError(f"OpenRouter model/provider HTTP {resp.status_code} (key #{lease.index:02d} kekal sihat)")
                            if _attempt_no >= attempts_limit:
                                self.router.mark_model_cooldown(str(payload.get('model') or ''), resp.status_code, MODEL_COOLDOWN_SEC, err_body)
                            continue

                        if resp.status_code >= 400:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:400]
                            err_evt = {
                                "error": {
                                    "message": f"OpenRouter HTTP {resp.status_code}: {err_body}",
                                    "type": "upstream_error",
                                    "code": resp.status_code,
                                }
                            }
                            yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n".encode("utf-8")
                            yield b"data: [DONE]\n\n"
                            return

                        for line in resp.iter_lines():
                            if not line:
                                if emitted_any:
                                    yield b"\n"
                                continue
                            emitted_any = True
                            if on_complete is not None:
                                delta_txt = _extract_stream_text_delta(line)
                                if delta_txt:
                                    collected_text.append(delta_txt)
                            yield (line + "\n").encode("utf-8")

                        if emitted_any:
                            yield b"\n"
                        if on_complete is not None and collected_text:
                            on_complete("".join(collected_text))
                        return
            except Exception as exc:
                if emitted_any:
                    err_evt = {
                        "error": {
                            "message": f"Sambungan streaming terputus pada kunci #{lease.index:02d}: {str(exc)[:220]}",
                            "type": "stream_interrupted",
                        }
                    }
                    yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n".encode("utf-8")
                    yield b"data: [DONE]\n\n"
                    return
                last_err = exc
                continue

        err_evt = {
            "error": {
                "message": f"Semua {attempts_limit} cubaan kunci OpenRouter gagal. Ralat terakhir: {last_err}",
                "type": "all_keys_failed",
            }
        }
        yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n".encode("utf-8")
        yield b"data: [DONE]\n\n"
