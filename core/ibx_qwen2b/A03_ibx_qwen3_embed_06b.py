#!/usr/bin/env python3
# ==============================================================================
# A03_ibx_qwen3_embed_06b.py — Modul Klien Embedding (Qwen3-Embedding-0.6B-Q8_0)
# ==============================================================================
# Projek   : playground-canvas / core / ibx_qwen2b
# Sasaran  : ibx-qwen2b-engine (POST /embed)
# Model    : Qwen3-Embedding-0.6B-Q8_0.gguf (1024-dim MRL 32-1024, 100+ bahasa)
# Auth     : Authorization: Bearer <IBX_OPENAI_API_KEY> (dibaca dari .env.local)
#
# FUNGSI UTAMA (RUJUKAN):
#   - load_ibx_config()    : Baca IBX_PORT_URL & IBX_OPENAI_API_KEY dari env/.env.local.
#   - apply_instruction()  : Format teks instruction-aware ("Instruct: ...\nQuery: ...").
#   - l2_normalize()       : Normalisasi vektor L2 (stdlib math, tiada numpy).
#   - truncate_mrl()       : Potong dimensi MRL (32-1024) + pilihan re-normalize.
#   - cosine_similarity()  : Kira kesamaan kosinus antara dua vektor (stdlib sahaja).
#   - rank_by_similarity() : Susun dokumen ikut skor kosinus tertinggi.
#   - format_meta_line()   : Bina baris meta [HH:MM:SS | 0.18s] <n=4> <dim=1024> <ctx=4096> <ram=2.67G>.
#   - embed_texts()        : Panggilan utama POST /embed (terima str atau list[str]).
#   - embed_one()          : Pintasan satu teks yang memulangkan vektor list[float].
#   - dry_run()            : Ujian setempat (MRL, normalize, cosine, meta) tanpa pelayan.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import math
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Union

import httpx

# ------------------------------------------------------------------------------
# Tetapan Lalai
# ------------------------------------------------------------------------------
DEFAULT_ENV_PATH = Path(__file__).resolve().parents[2] / ".env.local"
DEFAULT_N_CTX = 4096
DEFAULT_TIMEOUT = 120.0
MIN_MRL_DIM = 32
MAX_MRL_DIM = 1024

TextInput = Union[str, Sequence[str]]


# ------------------------------------------------------------------------------
# Helper Konfigurasi & Operasi Vektor (Pure Stdlib)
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


def apply_instruction(text: str, instruction: Optional[str]) -> str:
    """Format instruction-aware rasmi Qwen3-Embedding untuk peningkatan ketepatan carian."""
    if not instruction:
        return text
    return f"Instruct: {instruction.strip()}\nQuery: {text}"


def l2_normalize(vec: Sequence[float]) -> List[float]:
    """Normalisasi L2 ke panjang unit 1.0 (pure stdlib)."""
    norm_sq = sum(float(x) * float(x) for x in vec)
    if norm_sq <= 0.0:
        return [float(x) for x in vec]
    inv = 1.0 / math.sqrt(norm_sq)
    return [float(x) * inv for x in vec]


def truncate_mrl(
    vec: Sequence[float],
    truncate_dim: Optional[int],
    renormalize: bool = True,
) -> List[float]:
    """Potong vektor mengikut dimensi MRL (32-1024) dan pilihan re-normalize."""
    out = [float(x) for x in vec]
    if truncate_dim is not None:
        dim = int(truncate_dim)
        if dim < MIN_MRL_DIM or dim > MAX_MRL_DIM:
            raise ValueError(f"truncate_dim mesti antara {MIN_MRL_DIM} hingga {MAX_MRL_DIM}, dapat {dim}.")
        out = out[:dim]
    return l2_normalize(out) if renormalize else out


def cosine_similarity(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Kira kesamaan kosinus (-1.0 hingga 1.0) antara dua vektor menggunakan stdlib sahaja."""
    if len(vec_a) != len(vec_b):
        raise ValueError(f"Dimensi vektor tidak sama: {len(vec_a)} vs {len(vec_b)}.")
    if not vec_a:
        return 0.0
    dot = 0.0
    na = 0.0
    nb = 0.0
    for a, b in zip(vec_a, vec_b):
        fa = float(a)
        fb = float(b)
        dot += fa * fb
        na += fa * fa
        nb += fb * fb
    if na <= 0.0 or nb <= 0.0:
        return 0.0
    return dot / (math.sqrt(na) * math.sqrt(nb))


def rank_by_similarity(
    query_vec: Sequence[float],
    doc_vecs: Sequence[Sequence[float]],
    top_k: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """Susun indeks dokumen mengikut skor kesamaan kosinus menurun."""
    scored = [
        {"index": i, "score": cosine_similarity(query_vec, dv)}
        for i, dv in enumerate(doc_vecs)
    ]
    scored.sort(key=lambda item: item["score"], reverse=True)
    if top_k is not None:
        return scored[: max(0, int(top_k))]
    return scored


def format_meta_line(
    response: Dict[str, Any],
    *,
    ctx: int = DEFAULT_N_CTX,
    wall_sec: Optional[float] = None,
    ram_used_gb: Optional[float] = None,
    timestamp: Optional[str] = None,
) -> str:
    """Bina baris meta padat: [HH:MM:SS | 0.18s] <n=4> <dim=1024> <ctx=4096> <ram=2.67G>."""
    ts = timestamp or datetime.now().strftime("%H:%M:%S")
    infer_sec = response.get("infer_sec")
    dur = float(infer_sec if infer_sec is not None else (wall_sec or 0.0))
    embs = response.get("embeddings") or []
    raw_count = response.get("count")
    count = int(raw_count) if raw_count is not None else len(embs)
    dim = int(response.get("dimensions") or (len(embs[0]) if embs else 0))

    if ram_used_gb is None:
        ram_info = (response.get("metrics") or {}).get("ram") or response.get("ram") or {}
        if isinstance(ram_info, dict) and ram_info.get("ram_used_gb"):
            ram_used_gb = float(ram_info["ram_used_gb"])

    parts = [f"[{ts} | {dur:.2f}s]"]
    parts.append(f"<n={count}>")
    parts.append(f"<dim={dim}>")
    if ctx > 0:
        parts.append(f"<ctx={int(ctx)}>")
    if ram_used_gb is not None and ram_used_gb > 0:
        parts.append(f"<ram={ram_used_gb:.2f}G>")
    return " ".join(parts)


# ------------------------------------------------------------------------------
# Fungsi Awam (Importable API)
# ------------------------------------------------------------------------------
def embed_texts(
    texts: TextInput,
    *,
    n_ctx: Optional[int] = None,
    normalize: bool = True,
    instruction: Optional[str] = None,
    truncate_dim: Optional[int] = None,
    timeout: float = DEFAULT_TIMEOUT,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    env_path: Optional[Path] = None,
    show_meta: bool = True,
) -> Dict[str, Any]:
    """Panggil POST /embed untuk satu teks atau senarai teks dengan sokongan MRL & normalize."""
    cfg = load_ibx_config(base_url=base_url, api_key=api_key, env_path=env_path)
    if not cfg["base_url"]:
        raise RuntimeError("IBX_PORT_URL tiada dalam parameter atau .env.local.")

    raw_list = [texts] if isinstance(texts, str) else [str(t) for t in texts]
    if not raw_list:
        raise ValueError("Senarai 'texts' tidak boleh kosong.")

    prepared = [apply_instruction(t, instruction) for t in raw_list]
    payload: Dict[str, Any] = {"texts": prepared}
    if n_ctx is not None:
        payload["n_ctx"] = int(n_ctx)

    t0 = datetime.now()
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(
            f"{cfg['base_url']}/embed",
            headers=_build_headers(cfg["api_key"]),
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()
    wall_sec = (datetime.now() - t0).total_seconds()

    raw_embs = data.get("embeddings") or []
    processed = [
        truncate_mrl(vec, truncate_dim=truncate_dim, renormalize=normalize)
        for vec in raw_embs
    ]
    data["embeddings"] = processed
    data["count"] = len(processed)
    data["dimensions"] = len(processed[0]) if processed else 0
    data["normalized"] = bool(normalize)
    data["instruction_used"] = bool(instruction)

    used_ctx = int(n_ctx if n_ctx is not None else DEFAULT_N_CTX)
    meta_line = format_meta_line(data, ctx=used_ctx, wall_sec=wall_sec)
    data["meta_line"] = meta_line
    data["wall_sec"] = round(wall_sec, 3)

    if show_meta:
        print(meta_line)
    return data


def embed_one(text: str, **kwargs: Any) -> List[float]:
    """Pintasan mudah untuk mendapatkan satu vektor embedding list[float]."""
    out = embed_texts(texts=[text], **kwargs)
    embs = out.get("embeddings") or []
    return embs[0] if embs else []


def dry_run() -> Dict[str, Any]:
    """Semakan luar talian: uji instruction format, MRL truncate, normalize, cosine & meta."""
    cfg = load_ibx_config()
    v1 = truncate_mrl([float(i + 1) for i in range(64)], truncate_dim=32, renormalize=True)
    v2 = truncate_mrl([float(i + 1) for i in range(64)], truncate_dim=32, renormalize=True)
    v3 = truncate_mrl([float(64 - i) for i in range(64)], truncate_dim=32, renormalize=True)

    sample_resp = {
        "count": 4,
        "dimensions": 1024,
        "infer_sec": 0.18,
        "metrics": {"ram": {"ram_used_gb": 2.67}},
    }
    return {
        "ok": True,
        "module": "A03_ibx_qwen3_embed_06b",
        "base_url": cfg["base_url"] or "(belum diset)",
        "api_key_loaded": bool(cfg["api_key"]),
        "api_key_prefix": (cfg["api_key"][:6] + "...") if cfg["api_key"] else "(tiada)",
        "instruction_sample": apply_instruction("cara masak nasi goreng", "Cari dokumen resipi relevan"),
        "mrl_test_dim": len(v1),
        "cosine_same": round(cosine_similarity(v1, v2), 6),
        "cosine_diff": round(cosine_similarity(v1, v3), 6),
        "sample_meta_line": format_meta_line(sample_resp, ctx=4096),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A03 IBX Qwen3-Embedding-0.6B Client")
    parser.add_argument("--dry-run", action="store_true", help="Semak konfigurasi, MRL, cosine & meta tanpa panggil pelayan.")
    parser.add_argument("--test", action="store_true", help="Jalankan 1 ujian langsung POST /embed.")
    parser.add_argument("--text", default="Kucing makan ikan di dapur.")
    parser.add_argument("--truncate-dim", type=int, default=None)
    args = parser.parse_args()

    if args.test:
        res = embed_texts(args.text, truncate_dim=args.truncate_dim, show_meta=False)
        print(f"count={res['count']} dim={res['dimensions']}")
        print(res["meta_line"])
    else:
        print(json.dumps(dry_run(), indent=2, ensure_ascii=False))
