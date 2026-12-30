# -*- coding: utf-8 -*-
"""
Klien Passthrough OpenRouter OpenAI-Compatible (opr_proxy/client.py)
- Menggunakan `httpx` dengan timeout berasingan: connect (15s), read (180s/300s).
- Teruskan penuh: tools, tool_choice, vision (image_url), kvcache (cache_control),
  reasoning, provider, response_format, transforms, plugins, dan SSE streaming.
- Auto-failover merentas kunci +1 HANYA sebelum bait pertama SSE dihantar ke klien.
"""
from __future__ import annotations

import email.utils
import json
import time
from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple

import httpx

from .config import OPR_CONFIG
from .router import OpenRouterRedisRouter

INVALID_KEY_CODES = {401, 402, 403}        # Cooldown kunci 24 jam + failover (kecuali 403 policy/guardrail)
KEY_RATE_LIMIT_CODES = {429}              # Cooldown kunci ikut Retry-After / X-RateLimit-Reset (default 150s)
MODEL_TRANSIENT_CODES = {408, 500, 502, 503, 504}  # Jangan kunci API key; retry max 5x + model cooldown
MAX_FAILOVER_ATTEMPTS = 5  # Had keselamatan supaya 1 model sesak tidak mengunci semua kunci Redis
MODEL_COOLDOWN_SEC = 60
MODEL_COOLDOWN_MIN_SEC = 10
MODEL_COOLDOWN_MAX_SEC = 180
RATE_LIMIT_MIN_SEC = 15
RATE_LIMIT_UPSTREAM_429_SEC = 35  # 429 dari upstream/provider model (bukan kuota harian kunci)
RATE_LIMIT_BURST_MAX_SEC = 3600
RATE_LIMIT_DAILY_MAX_SEC = 86400

NON_KEY_403_ERROR_TYPES = {
    "content_policy_violation",
    "moderation",
    "refusal",
    "guardrail_blocked",
    "region_restricted",
    "regional_restriction",
    "permission_denied_model",
}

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


def _parse_retry_after_sec(headers: Any) -> Optional[int]:
    if not headers:
        return None
    raw = str(headers.get("retry-after") or headers.get("Retry-After") or "").strip()
    if not raw:
        return None
    try:
        return max(0, int(float(raw)))
    except ValueError:
        pass
    try:
        dt = email.utils.parsedate_to_datetime(raw)
        return max(0, int(dt.timestamp() - time.time()))
    except Exception:
        return None


def _parse_ratelimit_reset_sec(headers: Any) -> Optional[int]:
    if not headers:
        return None
    raw = str(headers.get("x-ratelimit-reset") or headers.get("X-RateLimit-Reset") or "").strip()
    if not raw:
        return None
    try:
        val = float(raw)
    except ValueError:
        return None
    if val > 1e11:  # epoch milisaat
        return max(0, int((val / 1000.0) - time.time()))
    if val > 1e9:   # epoch saat
        return max(0, int(val - time.time()))
    return max(0, int(val))


def _is_upstream_model_429(err_text: str) -> bool:
    low = (err_text or "").lower()
    return any(
        tok in low
        for tok in (
            "temporarily rate-limited upstream",
            "rate-limited upstream",
            "upstream",
            "provider returned error",
            "provider_overloaded",
            "provider_unavailable",
        )
    )


def _resolve_rate_limit_ttl(headers: Any, default_sec: int = 150, err_text: str = "") -> int:
    ra = _parse_retry_after_sec(headers)
    if ra is not None:
        return max(RATE_LIMIT_MIN_SEC, min(RATE_LIMIT_BURST_MAX_SEC, ra))
    reset_s = _parse_ratelimit_reset_sec(headers)
    if reset_s is not None:
        if reset_s > RATE_LIMIT_BURST_MAX_SEC:
            return min(RATE_LIMIT_DAILY_MAX_SEC, reset_s)
        return max(RATE_LIMIT_MIN_SEC, reset_s)
    if _is_upstream_model_429(err_text):
        return RATE_LIMIT_UPSTREAM_429_SEC
    return int(default_sec)


def _resolve_model_cooldown_ttl(headers: Any, default_sec: int = MODEL_COOLDOWN_SEC) -> int:
    ra = _parse_retry_after_sec(headers)
    if ra is not None:
        return max(MODEL_COOLDOWN_MIN_SEC, min(MODEL_COOLDOWN_MAX_SEC, ra))
    return int(default_sec)


def _should_abort_retry(headers: Any) -> bool:
    if not headers:
        return False
    val = str(headers.get("x-should-retry") or headers.get("X-Should-Retry") or "").strip().lower()
    return val == "false"


def _extract_error_info(raw_text_or_obj: Any) -> Tuple[str, str]:
    obj = raw_text_or_obj
    if isinstance(obj, str):
        try:
            obj = json.loads(obj)
        except Exception:
            return "", obj[:240]
    if not isinstance(obj, dict):
        return "", ""
    err = obj.get("error")
    if not isinstance(err, dict):
        return "", ""
    raw_meta = err.get("metadata")
    meta: Dict[str, Any] = raw_meta if isinstance(raw_meta, dict) else {}
    err_type = str(meta.get("error_type") or err.get("type") or "").strip().lower()
    err_msg = str(err.get("message") or "").strip()
    return err_type, err_msg


def _is_policy_or_guardrail_403(status_code: int, raw_text: str) -> bool:
    if status_code != 403:
        return False
    err_type, err_msg = _extract_error_info(raw_text)
    if err_type in NON_KEY_403_ERROR_TYPES:
        return True
    low = f"{err_type} {err_msg}".lower()
    return any(tok in low for tok in ("moderation", "content policy", "guardrail", "region", "refusal"))


def _resolve_max_tokens_hint(payload: Dict[str, Any]) -> Optional[int]:
    return (
        _parse_int_or_none(payload.get("max_tokens"))
        or _parse_int_or_none(payload.get("max_completion_tokens"))
        or _parse_int_or_none(payload.get("max_output_tokens"))
    )


def _extract_stream_text_delta(sse_line: str) -> str:
    if not sse_line or sse_line.startswith(":") or not sse_line.startswith("data:"):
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

    @property
    def responses_url(self) -> str:
        return f"{OPR_CONFIG.openrouter_base_url}/responses"

    def responses_completion(
        self,
        body: Dict[str, Any],
        *,
        max_attempts: Optional[int] = None,
        force_long_timeout: bool = False,
    ) -> Dict[str, Any]:
        return self.chat_completion(
            body,
            max_attempts=max_attempts,
            force_long_timeout=force_long_timeout,
            _endpoint_url=self.responses_url,
        )

    def stream_responses(
        self,
        body: Dict[str, Any],
        *,
        max_attempts: Optional[int] = None,
        force_long_timeout: bool = False,
        on_complete: Optional[Callable[[str], None]] = None,
    ) -> Iterator[bytes]:
        return self.stream_chat(
            body,
            max_attempts=max_attempts,
            force_long_timeout=force_long_timeout,
            on_complete=on_complete,
            _endpoint_url=self.responses_url,
        )

    def chat_completion(
        self,
        body: Dict[str, Any],
        *,
        max_attempts: Optional[int] = None,
        force_long_timeout: bool = False,
        _endpoint_url: Optional[str] = None,
    ) -> Dict[str, Any]:
        target_url = _endpoint_url or self.chat_url
        payload = _sanitize_payload(body, stream=False)
        max_tokens = _resolve_max_tokens_hint(payload)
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
                        target_url,
                        headers=_build_headers(lease.api_key, stream=False),
                        json=payload,
                    )
                elapsed = round(time.monotonic() - t0, 3)

                if resp.status_code >= 400 and _should_abort_retry(resp.headers):
                    err_snippet = (resp.text or "")[:400]
                    raise RuntimeError(f"OpenRouter HTTP {resp.status_code} (X-Should-Retry: false, key #{lease.index:02d} kekal sihat): {err_snippet}")

                if _is_policy_or_guardrail_403(resp.status_code, resp.text or ""):
                    err_snippet = (resp.text or "")[:400]
                    raise RuntimeError(f"OpenRouter HTTP 403 policy/guardrail (key #{lease.index:02d} kekal sihat): {err_snippet}")

                if resp.status_code in INVALID_KEY_CODES or resp.status_code in KEY_RATE_LIMIT_CODES:
                    err_snippet = (resp.text or "")[:240]
                    ttl_override = (
                        _resolve_rate_limit_ttl(resp.headers, self.router.cooldown_transient_sec, err_text=err_snippet)
                        if resp.status_code in KEY_RATE_LIMIT_CODES
                        else None
                    )
                    ttl = self.router.mark_cooldown(
                        lease.index,
                        resp.status_code,
                        reason=err_snippet,
                        ttl_override_sec=ttl_override,
                    )
                    attempt_logs.append({
                        "attempt": attempt_no,
                        "key_index": lease.index,
                        "status": resp.status_code,
                        "scope": "key",
                        "cooldown_ttl_s": ttl,
                        "elapsed_s": elapsed,
                    })
                    last_err = RuntimeError(f"OpenRouter HTTP {resp.status_code} on key #{lease.index:02d} (ttl={ttl}s)")
                    continue

                if resp.status_code in MODEL_TRANSIENT_CODES:
                    err_snippet = (resp.text or "")[:240]
                    model_ttl = _resolve_model_cooldown_ttl(resp.headers, MODEL_COOLDOWN_SEC)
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
                        self.router.mark_model_cooldown(str(payload.get("model") or ""), resp.status_code, model_ttl, err_snippet)
                    continue

                if resp.status_code >= 400:
                    err_snippet = (resp.text or "")[:400]
                    raise RuntimeError(f"OpenRouter HTTP {resp.status_code} (key #{lease.index:02d}): {err_snippet}")

                data = resp.json()
                if isinstance(data, dict) and isinstance(data.get("error"), dict) and data.get("error"):
                    err_type, err_msg = _extract_error_info(data)
                    raise RuntimeError(f"OpenRouter HTTP 200 error ({err_type or 'upstream_error'}): {err_msg}")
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
        _endpoint_url: Optional[str] = None,
    ) -> Iterator[bytes]:
        """
        SSE streaming baris demi baris terus daripada OpenRouter.
        Auto-failover HANYA berlaku sebelum bait pertama dihantar ke klien.
        """
        target_url = _endpoint_url or self.chat_url
        payload = _sanitize_payload(body, stream=True)
        max_tokens = _resolve_max_tokens_hint(payload)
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
                        target_url,
                        headers=_build_headers(lease.api_key, stream=True),
                        json=payload,
                    ) as resp:
                        if resp.status_code >= 400 and _should_abort_retry(resp.headers):
                            err_body = resp.read().decode("utf-8", errors="ignore")[:400]
                            err_evt = {
                                "error": {
                                    "message": f"OpenRouter HTTP {resp.status_code} (X-Should-Retry: false): {err_body}",
                                    "type": "upstream_error",
                                    "code": resp.status_code,
                                }
                            }
                            yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n".encode("utf-8")
                            yield b"data: [DONE]\n\n"
                            return

                        if resp.status_code == 403:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:400]
                            if _is_policy_or_guardrail_403(403, err_body):
                                err_evt = {
                                    "error": {
                                        "message": f"OpenRouter HTTP 403 policy/guardrail: {err_body}",
                                        "type": "policy_error",
                                        "code": 403,
                                    }
                                }
                                yield f"data: {json.dumps(err_evt, ensure_ascii=False)}\n\n".encode("utf-8")
                                yield b"data: [DONE]\n\n"
                                return
                            self.router.mark_cooldown(lease.index, 403, reason=err_body[:240])
                            last_err = RuntimeError(f"OpenRouter HTTP 403 on key #{lease.index:02d}")
                            continue

                        if resp.status_code in INVALID_KEY_CODES or resp.status_code in KEY_RATE_LIMIT_CODES:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:240]
                            ttl_override = (
                                _resolve_rate_limit_ttl(resp.headers, self.router.cooldown_transient_sec, err_text=err_body)
                                if resp.status_code in KEY_RATE_LIMIT_CODES
                                else None
                            )
                            self.router.mark_cooldown(
                                lease.index,
                                resp.status_code,
                                reason=err_body,
                                ttl_override_sec=ttl_override,
                            )
                            last_err = RuntimeError(f"OpenRouter HTTP {resp.status_code} on key #{lease.index:02d}")
                            continue

                        if resp.status_code in MODEL_TRANSIENT_CODES:
                            err_body = resp.read().decode("utf-8", errors="ignore")[:240]
                            model_ttl = _resolve_model_cooldown_ttl(resp.headers, MODEL_COOLDOWN_SEC)
                            last_err = RuntimeError(f"OpenRouter model/provider HTTP {resp.status_code} (key #{lease.index:02d} kekal sihat)")
                            if _attempt_no >= attempts_limit:
                                self.router.mark_model_cooldown(str(payload.get("model") or ""), resp.status_code, model_ttl, err_body)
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
                            if line.startswith(":"):
                                # Langkau komen SSE (: OPENROUTER PROCESSING) tanpa mengganggu failover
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
