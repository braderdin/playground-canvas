# -*- coding: utf-8 -*-
"""
FAIL KONFIGURASI OPENROUTER PROXY (opr_proxy/config.py)
- Tiada model ID atau context_length yang dikunci (hardcode).
- Semua nilai boleh diubah di VS Code atau dioverride melalui HF Space Variables.
"""
from __future__ import annotations

import os
from dataclasses import asdict, dataclass
from typing import Any, Dict, Optional

DEFAULT_SESSION_TTL_SEC = 7 * 24 * 60 * 60   # 7 hari (604,800 saat)
DEFAULT_COOLDOWN_TRANSIENT_SEC = 150         # 429/500/503/504
DEFAULT_COOLDOWN_INVALID_SEC = 24 * 60 * 60  # 401/403 (24 jam)
DEFAULT_MIN_DELAY_SEC = 1.0                  # Jeda 1 saat per panggilan kunci
DEFAULT_TIMEOUT_NORMAL_SEC = 180             # 3 minit untuk panggilan biasa
DEFAULT_TIMEOUT_LONG_SEC = 300               # 5 minit max per 1 panggilan kunci


# [PENANDA FUNGSI: OPR_ENV_PARSE_HELPERS]
def _env_float(name: str, default: float) -> float:
    raw = os.getenv(name, "").strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    raw = os.getenv(name, "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name, "").strip().lower()
    if raw in ("1", "true", "yes", "on"):
        return True
    if raw in ("0", "false", "no", "off"):
        return False
    return default


# [PENANDA FUNGSI: OPR_PROXY_CONFIG]
@dataclass(frozen=True)
class OpenRouterProxyConfig:
    # Endpoint rasmi OpenRouter (OpenAI-compatible)
    openrouter_base_url: str = (
        os.getenv("OPR_BASE_URL", "https://openrouter.ai/api/v1").strip().rstrip("/")
        or "https://openrouter.ai/api/v1"
    )

    # Header pengenalan OpenRouter (ranking & kestabilan routing)
    http_referer: str = (
        os.getenv("OPR_HTTP_REFERER", "https://braderdin007-mini-engine.hf.space").strip()
        or "https://braderdin007-mini-engine.hf.space"
    )
    x_title: str = (
        os.getenv("OPR_X_TITLE", "mini-engine-openrouter-proxy").strip()
        or "mini-engine-openrouter-proxy"
    )

    # Round-robin, jeda & cooldown Redis
    min_delay_sec: float = _env_float("OPR_MIN_DELAY_SEC", DEFAULT_MIN_DELAY_SEC)
    cooldown_transient_sec: int = _env_int("OPR_COOLDOWN_SEC", DEFAULT_COOLDOWN_TRANSIENT_SEC)
    cooldown_invalid_sec: int = _env_int("OPR_INVALID_COOLDOWN_SEC", DEFAULT_COOLDOWN_INVALID_SEC)

    # Had masa CPU per 1 panggilan kunci (normal 3 minit / panjang 5 minit max)
    connect_timeout_sec: float = _env_float("OPR_CONNECT_TIMEOUT_SEC", 15.0)
    timeout_normal_sec: int = _env_int("OPR_TIMEOUT_NORMAL_SEC", DEFAULT_TIMEOUT_NORMAL_SEC)
    timeout_long_sec: int = _env_int("OPR_TIMEOUT_LONG_SEC", DEFAULT_TIMEOUT_LONG_SEC)
    long_call_max_tokens_threshold: int = _env_int("OPR_LONG_MAX_TOKENS_THRESHOLD", 4096)

    # Sesi Redis (digunakan apabila session_id dihantar)
    session_ttl_sec: int = _env_int("OPR_SESSION_TTL_SEC", DEFAULT_SESSION_TTL_SEC)
    session_max_messages: int = _env_int("OPR_SESSION_MAX_MESSAGES", 200)

    # Cache katalog model live (tiada senarai model / ctx hardcode)
    catalog_cache_ttl_sec: int = _env_int("OPR_CATALOG_CACHE_TTL_SEC", 1800)
    include_openrouter_in_v1_models: bool = _env_bool("OPR_INCLUDE_IN_V1_MODELS", True)

    def resolve_read_timeout(
        self,
        *,
        stream: bool = False,
        max_tokens: Optional[int] = None,
        force_long: bool = False,
    ) -> float:
        """Pilih timeout 180s (biasa) atau 300s max (streaming / kod panjang)."""
        is_long = bool(
            force_long
            or stream
            or (max_tokens is not None and int(max_tokens) >= self.long_call_max_tokens_threshold)
        )
        chosen = self.timeout_long_sec if is_long else self.timeout_normal_sec
        return float(max(10, min(chosen, self.timeout_long_sec)))

    def to_public_dict(self) -> Dict[str, Any]:
        return asdict(self)


OPR_CONFIG = OpenRouterProxyConfig()
