# -*- coding: utf-8 -*-
"""
Katalog Model Live OpenRouter (opr_proxy/catalog.py)
- Tiada model ID atau context_length yang dikunci (hardcode).
- Tarik terus daripada OpenRouter `/models` & cache dalam memori mengikut TTL.
"""
from __future__ import annotations

import threading
import time
from typing import Any, Dict, List, Optional

import httpx

from .config import OPR_CONFIG


# [PENANDA FUNGSI: OPR_MODEL_CATALOG_CACHE]
class OpenRouterCatalog:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._models: List[Dict[str, Any]] = []
        self._by_id: Dict[str, Dict[str, Any]] = {}
        self._fetched_at: float = 0.0
        self._last_error: str = ""

    def _is_stale(self) -> bool:
        if not self._models:
            return True
        return (time.time() - self._fetched_at) >= max(60, OPR_CONFIG.catalog_cache_ttl_sec)

    def _is_free_model(self, model: Dict[str, Any]) -> bool:
        mid = str(model.get("id") or "")
        if mid.endswith(":free"):
            return True
        pricing = model.get("pricing") or {}
        if isinstance(pricing, dict):
            p_in = str(pricing.get("prompt") or "").strip()
            p_out = str(pricing.get("completion") or "").strip()
            if p_in in ("0", "0.0") and p_out in ("0", "0.0"):
                return True
        return False

    def refresh(self, force: bool = False) -> bool:
        with self._lock:
            if not force and not self._is_stale():
                return True

        url = f"{OPR_CONFIG.openrouter_base_url}/models"
        headers = {
            "Accept": "application/json",
            "HTTP-Referer": OPR_CONFIG.http_referer,
            "X-Title": OPR_CONFIG.x_title,
        }
        try:
            with httpx.Client(timeout=httpx.Timeout(connect=10.0, read=20.0, write=10.0, pool=10.0)) as client:
                resp = client.get(url, headers=headers)
                resp.raise_for_status()
                payload = resp.json()
            raw_list = payload.get("data") if isinstance(payload, dict) else None
            if not isinstance(raw_list, list):
                raise ValueError("Format respons katalog OpenRouter tidak sah.")

            cleaned: List[Dict[str, Any]] = []
            by_id: Dict[str, Dict[str, Any]] = {}
            for item in raw_list:
                if not isinstance(item, dict):
                    continue
                mid = str(item.get("id") or "").strip()
                if not mid:
                    continue
                cleaned.append(item)
                by_id[mid] = item

            with self._lock:
                self._models = cleaned
                self._by_id = by_id
                self._fetched_at = time.time()
                self._last_error = ""
            return True
        except Exception as exc:
            with self._lock:
                self._last_error = str(exc)[:220]
            return False

    def get_models(self, *, force_refresh: bool = False, free_only: bool = False) -> List[Dict[str, Any]]:
        if force_refresh or self._is_stale():
            self.refresh(force=force_refresh)
        with self._lock:
            items = list(self._models)
        if free_only:
            items = [m for m in items if self._is_free_model(m)]
        return items

    def get_model_info(self, model_id: str) -> Optional[Dict[str, Any]]:
        mid = str(model_id or "").strip()
        if not mid:
            return None
        if self._is_stale():
            self.refresh(force=False)
        with self._lock:
            return self._by_id.get(mid)

    def get_openai_model_entries(self, *, free_only: bool = False) -> List[Dict[str, Any]]:
        now_ts = int(time.time())
        out: List[Dict[str, Any]] = []
        for m in self.get_models(free_only=free_only):
            mid = str(m.get("id") or "").strip()
            if not mid:
                continue
            entry: Dict[str, Any] = {
                "id": mid,
                "object": "model",
                "created": int(m.get("created") or now_ts),
                "owned_by": "openrouter",
            }
            if m.get("context_length") is not None:
                entry["context_length"] = m["context_length"]
            if m.get("name"):
                entry["name"] = m["name"]
            if m.get("architecture"):
                entry["architecture"] = m["architecture"]
            if m.get("supported_parameters"):
                entry["supported_parameters"] = m["supported_parameters"]
            out.append(entry)
        return out

    def stats(self) -> Dict[str, Any]:
        with self._lock:
            age = round(time.time() - self._fetched_at, 1) if self._fetched_at > 0 else None
            return {
                "cached_models_count": len(self._models),
                "cache_age_sec": age,
                "cache_ttl_sec": OPR_CONFIG.catalog_cache_ttl_sec,
                "last_error": self._last_error,
            }
