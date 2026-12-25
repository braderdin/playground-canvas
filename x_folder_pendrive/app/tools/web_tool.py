import html
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple
from urllib.parse import quote_plus

import httpx

ROOT_DIR = Path(__file__).resolve().parents[2]
OFFLINE_DB_PATH = ROOT_DIR / "docs_offline" / "docs_index.sqlite"


def _strip_html(raw_html: str) -> str:
    cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw_html, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned


def _clean_slice(text: str, offset: int = 0, max_chars: int = 4000) -> Tuple[str, bool, int]:
    # Potong pada sempadan perenggan/baris baharu terakhir supaya blok kod atau ayat tidak cacat
    total_len = len(text)
    start = max(0, min(int(offset), total_len))
    if start >= total_len:
        return "", False, total_len

    end_limit = min(total_len, start + max_chars)
    if end_limit >= total_len:
        return text[start:], False, total_len

    window = text[start:end_limit]
    cut_pos = max(window.rfind("\n\n"), window.rfind("\n"), window.rfind(". "))
    if cut_pos > int(max_chars * 0.6):
        actual_end = start + cut_pos + 1
    else:
        actual_end = end_limit

    return text[start:actual_end].rstrip(), actual_end < total_len, actual_end


def search_offline_docs(query: str, max_chars: int = 4000, offset: int = 0) -> Dict[str, Any]:
    # Enjin carian luar talian SQLite FTS5 pantas (<15ms) dalam folder docs_offline/
    if not OFFLINE_DB_PATH.exists():
        return {
            "status": "offline_no_index",
            "query": query,
            "message": "Tiada internet dan pangkalan data docs_offline/docs_index.sqlite belum dibina.",
            "results": [],
        }

    tokens = re.findall(r"[a-zA-Z0-9_]{2,}", query or "")
    if not tokens:
        return {"status": "offline_empty_query", "query": query, "results": []}

    fts_query = " OR ".join(dict.fromkeys(tokens[:10]))
    results: List[Dict[str, Any]] = []
    used_chars = 0

    try:
        with sqlite3.connect(OFFLINE_DB_PATH) as conn:
            rows = conn.execute(
                """
                SELECT category, title, source_path, content, bm25(docs_fts) AS rank
                FROM docs_fts
                WHERE docs_fts MATCH ?
                ORDER BY rank
                LIMIT 6
                """,
                (fts_query,),
            ).fetchall()

            for cat, title, src_path, content, _rank in rows:
                rem = max_chars - used_chars
                if rem < 400:
                    break
                chunk, has_more, next_off = _clean_slice(content or "", offset=offset, max_chars=rem)
                if not chunk:
                    continue
                used_chars += len(chunk)
                results.append({
                    "title": f"[OFFLINE: {cat}] {title}",
                    "source": src_path,
                    "snippet": chunk,
                    "has_more": has_more,
                    "next_offset": next_off if has_more else None,
                })
    except Exception as exc:
        return {"status": "offline_db_error", "query": query, "message": str(exc), "results": []}

    return {
        "status": "offline_docs_fts5",
        "query": query,
        "total_chars": used_chars,
        "results": results,
    }


async def tool_web_search(query: str, max_results: int = 5, max_chars: int = 4000) -> Dict[str, Any]:
    # Carian web & PyPI apabila online; automatik fallback ke docs_offline/ jika tiada internet
    q = (query or "").strip()
    if not q:
        raise ValueError("Kata kunci carian web tidak boleh kosong.")

    limit = max(1, min(8, int(max_results)))
    char_budget = max(1000, min(12000, int(max_chars)))
    results: List[Dict[str, Any]] = []

    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            pypi_match = re.search(r"(?:pypi|pip install|python)\s+([a-zA-Z0-9_.-]+)", q, re.IGNORECASE)
            if pypi_match:
                pkg = pypi_match.group(1).lower()
                pr = await client.get(f"https://pypi.org/pypi/{pkg}/json")
                if pr.status_code == 200:
                    info = pr.json().get("info", {})
                    results.append({
                        "title": f"PyPI Official: {info.get('name', pkg)} v{info.get('version', '')}",
                        "url": info.get("project_url") or f"https://pypi.org/project/{pkg}/",
                        "snippet": (info.get("summary") or "")[:450],
                    })

            url = f"https://lite.duckduckgo.com/lite/?q={quote_plus(q)}"
            headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AI-Pocket-Lab/1.0"}
            resp = await client.post(url, data={"q": q}, headers=headers)
            if resp.status_code == 200:
                links = re.findall(
                    r'<a[^>]+class=["\']result-link["\'][^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>',
                    resp.text,
                    flags=re.DOTALL | re.IGNORECASE,
                )
                snippets = re.findall(
                    r'<td[^>]+class=["\']result-snippet["\'][^>]*>(.*?)</td>',
                    resp.text,
                    flags=re.DOTALL | re.IGNORECASE,
                )
                per_snip = max(300, char_budget // max(1, limit))
                for idx, (href, raw_title) in enumerate(links[:limit]):
                    snip = _strip_html(snippets[idx]) if idx < len(snippets) else ""
                    results.append({
                        "title": _strip_html(raw_title),
                        "url": href,
                        "snippet": snip[:per_snip],
                    })

        if results:
            return {"status": "online", "query": q, "results": results[:limit]}
        offline_res = search_offline_docs(q, max_chars=char_budget)
        if offline_res.get("results"):
            return offline_res
        return {"status": "online_no_results", "query": q, "results": []}
    except Exception as exc:
        offline_res = search_offline_docs(q, max_chars=char_budget)
        if offline_res.get("results"):
            offline_res["network_note"] = f"Offline fallback aktif ({exc})"
            return offline_res
        return {
            "status": "offline_or_unreachable",
            "query": q,
            "message": f"Tiada sambungan internet & tiada padanan dalam docs_offline ({exc}).",
            "results": [],
        }


async def tool_fetch_webpage(url: str, max_chars: int = 4000, offset: int = 0) -> Dict[str, Any]:
    # Membaca dokumentasi rasmi dengan pemotongan bersih & penanda sambungan offset
    target_url = (url or "").strip()
    if not target_url.startswith(("http://", "https://")):
        raise ValueError("URL mesti bermula dengan http:// atau https://")

    cap = max(1000, min(12000, int(max_chars)))
    try:
        async with httpx.AsyncClient(timeout=12.0, follow_redirects=True) as client:
            headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AI-Pocket-Lab/1.0"}
            resp = await client.get(target_url, headers=headers)
            if resp.status_code != 200:
                return {"status": "http_error", "url": target_url, "code": resp.status_code, "content": ""}

            ctype = resp.headers.get("content-type", "").lower()
            full_text = resp.text if "application/json" in ctype else _strip_html(resp.text)
            chunk, has_more, next_off = _clean_slice(full_text, offset=offset, max_chars=cap)

            out: Dict[str, Any] = {
                "status": "ok",
                "url": target_url,
                "chars_returned": len(chunk),
                "total_chars": len(full_text),
                "truncated": has_more,
                "content": chunk,
            }
            if has_more:
                out["next_offset"] = next_off
                out["hint"] = f"Document continues. Call fetch_webpage with offset={next_off} if more details are needed."
            return out
    except Exception as exc:
        return {
            "status": "offline_or_unreachable",
            "url": target_url,
            "content": f"Gagal memuat turun halaman (Offline Mode): {exc}",
        }
