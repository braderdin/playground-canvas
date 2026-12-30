# -*- coding: utf-8 -*-
"""
OpenRouter Multi-Key Round-Robin Router + Upstash Redis (REST).
Namespace Redis terasing sepenuhnya daripada cohere_proxy (`opr:*`).
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from .config import OPR_CONFIG

REDIS_RR_KEY = "opr:router:rr_idx"
REDIS_COOLDOWN_PREFIX = "opr:router:cooldown:"
REDIS_MODEL_COOLDOWN_PREFIX = "opr:router:model_cooldown:"
REDIS_SESSION_PREFIX = "opr:session:"


# [PENANDA FUNGSI: OPR_DATACLASS_KEY_LEASE]
@dataclass(frozen=True)
class OprKeyLease:
    index: int
    api_key: str
    source: str
    rr_counter: int
    wait_applied_s: float


def _trailing_int(name: str) -> int:
    m = re.search(r"(\d+)$", str(name))
    return int(m.group(1)) if m else 999999


# [PENANDA FUNGSI: OPR_EXTRACT_AND_LOAD_KEYS]
def _extract_opr_keys(payload: Any) -> List[str]:
    found: List[str] = []
    if isinstance(payload, list):
        for item in payload:
            if isinstance(item, str) and item.strip():
                found.append(item.strip())
            elif isinstance(item, dict):
                for field in ("key", "api_key", "token", "value"):
                    val = item.get(field)
                    if isinstance(val, str) and val.strip():
                        found.append(val.strip())
                        break
    elif isinstance(payload, dict):
        if "keys" in payload and isinstance(payload["keys"], list):
            found.extend(_extract_opr_keys(payload["keys"]))
        else:
            for k in sorted(payload.keys(), key=_trailing_int):
                v = payload[k]
                if isinstance(v, str) and v.strip():
                    found.append(v.strip())
                elif isinstance(v, dict):
                    for field in ("key", "api_key", "token", "value"):
                        fv = v.get(field)
                        if isinstance(fv, str) and fv.strip():
                            found.append(fv.strip())
                            break
    return found


def _dedupe_keys(keys: List[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for k in keys:
        if k and k not in seen:
            seen.add(k)
            out.append(k)
    return out


def load_openrouter_keys() -> Tuple[List[str], str]:
    """Muat semua OPENROUTER_KEY_JSON_V1, V2, V3... secara dinamik tanpa had."""
    keys: List[str] = []
    sources: List[str] = []
    env_vars = [k for k in os.environ.keys() if re.match(r"^OPENROUTER_KEY_JSON_V\d+$", k)]
    env_vars.sort(key=_trailing_int)

    for name in env_vars:
        raw = os.environ.get(name, "").strip()
        if not raw:
            continue
        try:
            keys.extend(_extract_opr_keys(json.loads(raw)))
            sources.append(f"env:{name}")
        except json.JSONDecodeError:
            continue

    if not keys:
        single_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if single_key:
            keys.append(single_key)
            sources.append("env:OPENROUTER_API_KEY")

    unique = _dedupe_keys(keys)
    return unique, ", ".join(sources) if sources else "missing"


def _extract_redis_creds(payload: Any) -> Tuple[str, str]:
    """Sokong nama tepat OPENROUTER_REDIS_REST_URL/TOKEN & variasi biasa."""
    if not isinstance(payload, dict):
        return "", ""
    lower = {str(k).lower(): v for k, v in payload.items()}
    url = (
        lower.get("openrouter_redis_rest_url")
        or lower.get("redis_rest_url")
        or lower.get("upstash_redis_rest_url")
        or lower.get("rest_url")
        or lower.get("url")
        or ""
    )
    token = (
        lower.get("openrouter_redis_rest_token")
        or lower.get("redis_rest_token")
        or lower.get("upstash_redis_rest_token")
        or lower.get("rest_token")
        or lower.get("token")
        or ""
    )
    if isinstance(url, str) and isinstance(token, str):
        return url.strip().rstrip("/"), token.strip()
    return "", ""


def load_redis_creds() -> Tuple[str, str, str]:
    raw_secret = os.environ.get("OPENROUTER_REDIS_KEY_JSON", "").strip()
    if raw_secret:
        try:
            url, token = _extract_redis_creds(json.loads(raw_secret))
            if url and token:
                return url, token, "env:OPENROUTER_REDIS_KEY_JSON"
        except json.JSONDecodeError:
            pass
    direct_url = os.environ.get("OPENROUTER_REDIS_REST_URL", "").strip().rstrip("/")
    direct_tok = os.environ.get("OPENROUTER_REDIS_REST_TOKEN", "").strip()
    if direct_url and direct_tok:
        return direct_url, direct_tok, "env:OPENROUTER_REDIS_REST_URL"
    return "", "", "disabled"


# [PENANDA FUNGSI: OPR_UPSTASH_REDIS_REST]
class OprUpstashRedisRest:
    def __init__(self, rest_url: str, rest_token: str, timeout_sec: float = 8.0) -> None:
        self.rest_url = rest_url.rstrip("/")
        self.rest_token = rest_token
        self.timeout_sec = timeout_sec
        self.enabled = bool(self.rest_url and self.rest_token)

    def command(self, *args: Any) -> Any:
        if not self.enabled:
            raise RuntimeError("Upstash Redis (OpenRouter) tidak dikonfigurasi.")
        body = json.dumps(list(args)).encode("utf-8")
        req = urllib.request.Request(
            self.rest_url,
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bearer {self.rest_token}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if isinstance(data, dict) and data.get("error"):
            raise RuntimeError(f"Redis error: {data['error']}")
        return data.get("result") if isinstance(data, dict) else None

    def ping(self) -> bool:
        try:
            return str(self.command("PING")).upper() == "PONG"
        except Exception:
            return False


# [PENANDA FUNGSI: OPR_REDIS_ROUTER]
class OpenRouterRedisRouter:
    def __init__(self) -> None:
        self.keys, self.keys_source = load_openrouter_keys()
        url, tok, src = load_redis_creds()
        self.redis = OprUpstashRedisRest(url, tok)
        self.redis_source = src

        self.min_delay_sec = OPR_CONFIG.min_delay_sec
        self.cooldown_transient_sec = OPR_CONFIG.cooldown_transient_sec
        self.cooldown_invalid_sec = OPR_CONFIG.cooldown_invalid_sec
        self.session_ttl_sec = OPR_CONFIG.session_ttl_sec
        self.session_max_messages = OPR_CONFIG.session_max_messages

        self._lock = threading.Lock()
        self._local_rr_idx = 0
        self._last_call_monotonic = 0.0
        self._local_cooldowns: Dict[int, float] = {}

    @property
    def total_keys(self) -> int:
        return len(self.keys)

    def _apply_pacing_delay(self) -> float:
        if self.min_delay_sec <= 0.0:
            return 0.0
        with self._lock:
            now = time.monotonic()
            wait_s = (
                max(0.0, self.min_delay_sec - (now - self._last_call_monotonic))
                if self._last_call_monotonic > 0.0
                else 0.0
            )
            if wait_s > 0.0:
                time.sleep(wait_s)
            self._last_call_monotonic = time.monotonic()
            return round(wait_s, 3)

    def _next_rr_counter(self) -> int:
        if self.redis.enabled:
            try:
                val = self.redis.command("INCR", REDIS_RR_KEY)
                if isinstance(val, int) and val > 0:
                    return val
            except Exception:
                pass
        with self._lock:
            self._local_rr_idx += 1
            return self._local_rr_idx

    def get_active_cooldowns(self) -> Dict[int, str]:
        active: Dict[int, str] = {}
        now_ts = time.time()
        with self._lock:
            expired = [idx for idx, exp in self._local_cooldowns.items() if exp <= now_ts]
            for idx in expired:
                self._local_cooldowns.pop(idx, None)
            for idx in self._local_cooldowns:
                active[idx] = "local_cooldown"
        if self.redis.enabled and self.total_keys > 0:
            rkeys = [f"{REDIS_COOLDOWN_PREFIX}{i}" for i in range(1, self.total_keys + 1)]
            try:
                vals = self.redis.command("MGET", *rkeys)
                if isinstance(vals, list):
                    for idx, val in enumerate(vals, start=1):
                        if val is not None:
                            active[idx] = str(val)
            except Exception:
                pass
        return active

    def acquire_key(
        self,
        exclude_indices: Optional[set[int]] = None,
        apply_delay: bool = True,
    ) -> OprKeyLease:
        """Ambil kunci seterusnya (+1 round-robin), langkau yang sedang cooldown."""
        if not self.keys:
            raise RuntimeError("Tiada kunci OpenRouter ditemui dalam HF Secrets (OPENROUTER_KEY_JSON_V1).")
        excluded = set(exclude_indices or set())
        cooldowns = self.get_active_cooldowns()
        total = self.total_keys
        chosen_idx: Optional[int] = None
        # Sentiasa +1 atomik per panggilan (serasi panggilan serentak)
        start_counter = self._next_rr_counter()

        for offset in range(total):
            cand = ((start_counter - 1 + offset) % total) + 1
            if cand not in excluded and cand not in cooldowns:
                chosen_idx = cand
                break
        if chosen_idx is None:
            # Fallback tetap berputar ikut round-robin (+1), tidak jatuh ke key=#1
            for offset in range(total):
                cand = ((start_counter - 1 + offset) % total) + 1
                if cand not in excluded:
                    chosen_idx = cand
                    break
        if chosen_idx is None:
            raise RuntimeError("Semua kunci OpenRouter telah dicuba dalam permintaan ini.")

        wait_s = self._apply_pacing_delay() if apply_delay else 0.0
        return OprKeyLease(chosen_idx, self.keys[chosen_idx - 1], self.keys_source, start_counter, wait_s)

    def mark_cooldown(
        self,
        key_index: int,
        status_code: int,
        reason: str = "",
        ttl_override_sec: Optional[int] = None,
    ) -> int:
        if ttl_override_sec is not None:
            ttl = max(1, int(ttl_override_sec))
        else:
            ttl = self.cooldown_invalid_sec if status_code in (401, 402, 403) else self.cooldown_transient_sec
        payload = f"http_{status_code}:{reason[:80]}" if reason else f"http_{status_code}"
        with self._lock:
            self._local_cooldowns[key_index] = time.time() + ttl
        if self.redis.enabled:
            try:
                self.redis.command("SET", f"{REDIS_COOLDOWN_PREFIX}{key_index}", payload, "EX", ttl)
            except Exception:
                pass
        return ttl

    def mark_model_cooldown(self, model_id: str, status_code: int, ttl_sec: int = 60, reason: str = "") -> int:
        """Rekod cooldown sementara pada MODEL sahaja (tidak mengunci API key)."""
        safe_model = re.sub(r"[^a-zA-Z0-9._:/-]+", "_", str(model_id or "unknown").strip())
        payload = f"http_{status_code}:{reason[:80]}" if reason else f"http_{status_code}"
        if self.redis.enabled:
            try:
                self.redis.command("SET", f"{REDIS_MODEL_COOLDOWN_PREFIX}{safe_model}", payload, "EX", int(ttl_sec))
            except Exception:
                pass
        return int(ttl_sec)

    def save_session_messages(
        self,
        session_id: str,
        messages: List[Dict[str, Any]],
        ttl_sec: Optional[int] = None,
    ) -> bool:
        if not self.redis.enabled or not session_id:
            return False
        ttl = int(ttl_sec if ttl_sec is not None else self.session_ttl_sec)
        trimmed = messages[-self.session_max_messages :]
        try:
            res = self.redis.command(
                "SET",
                f"{REDIS_SESSION_PREFIX}{session_id}",
                json.dumps(trimmed, ensure_ascii=False),
                "EX",
                ttl,
            )
            return str(res).upper() == "OK"
        except Exception:
            return False

    def load_session_messages(self, session_id: str) -> List[Dict[str, Any]]:
        if not self.redis.enabled or not session_id:
            return []
        try:
            raw = self.redis.command("GET", f"{REDIS_SESSION_PREFIX}{session_id}")
            data = json.loads(raw) if raw else []
            return data if isinstance(data, list) else []
        except Exception:
            return []

    def delete_session_messages(self, session_id: str) -> bool:
        if not self.redis.enabled or not session_id:
            return False
        try:
            res = self.redis.command("DEL", f"{REDIS_SESSION_PREFIX}{session_id}")
            return bool(res)
        except Exception:
            return False

    def status_summary(self) -> Dict[str, Any]:
        return {
            "total_keys": self.total_keys,
            "keys_source": self.keys_source,
            "redis_enabled": self.redis.enabled,
            "redis_ping_ok": self.redis.ping() if self.redis.enabled else False,
            "redis_source": self.redis_source,
            "redis_namespace": "opr:*",
            "active_cooldown_indices": sorted(self.get_active_cooldowns().keys()),
            "config": OPR_CONFIG.to_public_dict(),
        }
