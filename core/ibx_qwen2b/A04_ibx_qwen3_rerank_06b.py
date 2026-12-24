#!/usr/bin/env python3
# ==============================================================================
# A04_ibx_qwen3_rerank_06b.py — Modul Klien Reranker (Qwen3-Reranker-0.6B-Q8_0)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /rerank)
# Model    : qwen3-reranker-0.6b-q8_0.gguf (penyusunan semula relevan dokumen)
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# FUNGSI UTAMA (RUJUKAN):
#   - load_ibx_config()        : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - filter_and_attach_docs() : Tapis ikut min_score, potong top_n & lampirkan teks dokumen.
#   - format_meta_line()       : Bina baris meta [HH:MM:SS | 0.49s] <docs=10> <top=0.777> <ctx=4096> <ram=3.17G>.
#   - rerank()                 : Panggilan utama POST /rerank (semua parameter boleh laras).
#   - rerank_texts()           : Pintasan mudah yang memulangkan senarai teks tersusun sahaja.
#   - dry_run()                : Ujian setempat tanpa menyentuh pelayan.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import httpx

# ------------------------------------------------------------------------------
# Tetapan Lalai
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_N_CTX = 4096
DEFAULT_TIMEOUT = 120.0


# ------------------------------------------------------------------------------
# Helper Konfigurasi, Penapisan & Format Meta Sebaris
# ------------------------------------------------------------------------------
def _read_env_file(env_path: Path) -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not env_path.is_file():
        return values
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        values[key.strip()] = val.strip().strip('"').strip("'")
    return values


def load_ibx_config(
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
) -> Dict[str, str]:
    """Muat URL asas pelayan IBX & token Bearer daripada parameter, env, atau .env.local."""
    file_env = _read_env_file(Path(env_path) if env_path else DEFAULT_ENV_PATH)

    raw_url = (
        base_url
        or os.getenv("IBX_PORT_URL")
        or file_env.get("IBX_PORT_URL")
        or os.getenv("IBX_OPENAI_BASE_URL")
        or file_env.get("IBX_OPENAI_BASE_URL")
        or ""
    ).strip().rstrip("/")
    if raw_url.endswith("/v1"):
        raw_url = raw_url[:-3].rstrip("/")

    raw_key = (
        api_key
        or os.getenv("IBX_OPENAI_API_KEY")
        or file_env.get("IBX_OPENAI_API_KEY")
        or ""
    ).strip()

    return {"base_url": raw_url, "api_key": raw_key}


def _build_headers(api_key: str) -> Dict[str, str]:
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    return headers


def filter_and_attach_docs(
    raw_results: Sequence[Dict[str, Any]],
    documents: Sequence[str],
    *,
    min_score: Optional[float] = None,
    top_n: Optional[int] = None,
    return_documents: bool = True,
) -> List[Dict[str, Any]]:
    """Susun menurun, tapis ikut min_score, potong top_n, dan pilihan sertakan teks penuh."""
    items: List[Dict[str, Any]] = []
    for r in raw_results:
        idx = int(r.get("index", -1))
        score = float(r.get("relevance_score", r.get("score", 0.0)))
        if min_score is not None and score < float(min_score):
            continue
        entry: Dict[str, Any] = {"index": idx, "relevance_score": score}
        if return_documents and 0 <= idx < len(documents):
            entry["document"] = documents[idx]
        items.append(entry)

    items.sort(key=lambda x: x["relevance_score"], reverse=True)
    if top_n is not None:
        items = items[: max(0, int(top_n))]
    return items


def format_meta_line(
    response: Dict[str, Any],
    *,
    docs_count: int = 0,
    ctx: int = DEFAULT_N_CTX,
    wall_sec: Optional[float] = None,
    ram_used_gb: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 0.49s] <docs=10> <top=0.777> <ctx=4096> <ram=3.17G>."""
    ts = timestamp or datetime.now().strftime("%H:%M:%S")
    infer_sec = response.get("infer_sec")
    dur = float(infer_sec if infer_sec is not None else (wall_sec or 0.0))
    results = response.get("results") or []
    top_score = float(results[0].get("relevance_score", 0.0)) if results else 0.0

    if ram_used_gb is None:
        ram_info = (response.get("metrics") or {}).get("ram") or response.get("ram") or {}
        if isinstance(ram_info, dict) and ram_info.get("ram_used_gb"):
            ram_used_gb = float(ram_info["ram_used_gb"])

    parts = [f"[{ts} | {dur:.2f}s]"]
    parts.append(f"<docs={int(docs_count)}>")
    parts.append(f"<top={top_score:.3f}>")
    if ctx > 0:
        parts.append(f"<ctx={int(ctx)}>")
    if ram_used_gb is not None and ram_used_gb > 0:
        parts.append(f"<ram={ram_used_gb:.2f}G>")
    return " ".join(parts)


# ------------------------------------------------------------------------------
# Fungsi Awam (Importable API)
# ------------------------------------------------------------------------------
def rerank(
    query: str,
    documents: Sequence[str],
    *,
    top_n: Optional[int] = None,
    n_ctx: Optional[int] = None,
    min_score: Optional[float] = None,
    return_documents: bool = True,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Panggil POST /rerank dan pulangkan hasil tersusun + meta_line."""
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    doc_list = [str(d) for d in documents]
    if not query.strip():
        raise ValueError("'query' tidak boleh kosong.")
    if not doc_list:
        raise ValueError("Senarai 'documents' tidak boleh kosong.")

    payload: Dict[str, Any] = {"query": query, "documents": doc_list}
    if top_n is not None:
        payload["top_n"] = int(top_n)
    if n_ctx is not None:
        payload["n_ctx"] = int(n_ctx)

    t0 = datetime.now()
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(
            f"{cfg['base_url']}/rerank",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    processed = filter_and_attach_docs(
        data.get("results") or [],
        doc_list,
        min_score=min_score,
        top_n=top_n,
        return_documents=return_documents,
    )
    data["results"] = processed
    data["docs_input_count"] = len(doc_list)
    data["docs_returned_count"] = len(processed)

    used_ctx = int(n_ctx if n_ctx is not None else DEFAULT_N_CTX)
    meta_line = format_meta_line(data, docs_count=len(doc_list), ctx=used_ctx, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)

    if show_meta:
        print(meta_line)
    return data


def rerank_texts(query: str, documents: Sequence[str], **kwargs: Any) -> List[str]:
    """Pintasan mudah untuk mendapatkan senarai teks dokumen tersusun sahaja."""
    kwargs["return_documents"] = True
    out = rerank(query=query, documents=documents, **kwargs)
    return [str(item.get("document", "")) for item in (out.get("results") or [])]


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian: uji penapisan min_score, top_n, return_documents & format meta."""
    cfg = load_ibx_config()
    docs = [
        "Resipi nasi goreng kampung dengan ikan bilis dan cili.",
        "Jadual penerbangan ke Tokyo minggu depan.",
        "Panduan menumis bawang untuk nasi goreng Cina.",
    ]
    fake_raw = [
        {"index": 1, "relevance_score": 0.0001},
        {"index": 0, "relevance_score": 0.7772},
        {"index": 2, "relevance_score": 0.4125},
    ]
    filtered = filter_and_attach_docs(fake_raw, docs, min_score=0.1, top_n=2, return_documents=True)
    idx_only = filter_and_attach_docs(fake_raw, docs, min_score=0.1, top_n=2, return_documents=False)
    sample_resp = {
        "results": filtered,
        "infer_sec": 0.49,
        "metrics": {"ram": {"ram_used_gb": 3.17}},
    }
    return {
        "ok": True,
        "module": "A04_ibx_qwen3_rerank_06b",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "filtered_with_docs": filtered,
        "filtered_index_only": idx_only,
        "sample_meta_line": format_meta_line(sample_resp, docs_count=10, ctx=4096),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A04 IBX Qwen3-Reranker-0.6B Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi, penapis skor & meta tanpa panggil pelayan.")
    parser.add_argument("--test", action="store_true", help="Jalankan 1 ujian langsung POST /rerank.")
    parser.add_argument("--query", default="cara masak nasi goreng")
    parser.add_argument("--top-n", type=int, default=2)
    args = parser.parse_args()

    if args.test:
        docs = [
            "Resipi nasi goreng kampung dengan ikan bilis dan cili.",
            "Jadual penerbangan ke Tokyo minggu depan.",
        ]
        res = rerank(args.query, docs, top_n=args.top_n, show_meta=False)
        print(json.dumps(res["results"], indent=2, ensure_ascii=False))
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
