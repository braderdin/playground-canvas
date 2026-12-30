# -*- coding: utf-8 -*-
"""OpenRouter OpenAI-compatible proxy package for braderdin007/mini-engine."""
from .config import OPR_CONFIG, OpenRouterProxyConfig
from .router import OpenRouterRedisRouter
from .catalog import OpenRouterCatalog
from .client import OpenRouterClient
from .proxy_routes import build_opr_proxy_router, is_openrouter_model

__all__ = [
    "OPR_CONFIG",
    "OpenRouterProxyConfig",
    "OpenRouterRedisRouter",
    "OpenRouterCatalog",
    "OpenRouterClient",
    "build_opr_proxy_router",
    "is_openrouter_model",
]
