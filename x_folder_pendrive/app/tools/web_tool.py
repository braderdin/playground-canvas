import html
import re
from typing import Any, Dict, List
from urllib.parse import quote_plus

import httpx


def _strip_html(raw_html: str) -> str:
    cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw_html, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


async def tool_web_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    # Carian web & rujukan dokumentasi rasmi apabila komputer mempunyai sambungan internet
    q = (query or "").strip()
    if not q:
        raise ValueError("Kata kunci carian web tidak boleh kosong.")

    limit = max(1, min(8, int(max_results)))
    results: List[Dict[str, str]] = []

    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            # 1. Jika pertanyaan berkaitan pakej Python / PyPI, semak terus API rasmi PyPI
            pypi_match = re.search(r"(?:pypi|pip install|python)\s+([a-zA-Z0-9_.-]+)", q, re.IGNORECASE)
            if pypi_match:
                pkg = pypi_match.group(1).lower()
                pr = await client.get(f"https://pypi.org/pypi/{pkg}/json")
                if pr.status_code == 200:
                    info = pr.json().get("info", {})
                    results.append({
                        "title": f"PyPI Official: {info.get('name', pkg)} v{info.get('version', '')}",
                        "url": info.get("project_url") or f"https://pypi.org/project/{pkg}/",
                        "snippet": (info.get("summary") or "")[:300],
                    })

            # 2. Carian web umum melalui DuckDuckGo Lite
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
                for idx, (href, raw_title) in enumerate(links[:limit]):
                    snip = _strip_html(snippets[idx]) if idx < len(snippets) else ""
                    results.append({
                        "title": _strip_html(raw_title),
                        "url": href,
                        "snippet": snip[:320],
                    })

        return {"status": "online", "query": q, "results": results[:limit]}
    except Exception as exc:
        return {
            "status": "offline_or_unreachable",
            "query": q,
            "message": f"Tiada sambungan internet atau pelayan carian tidak dapat dicapai ({exc}).",
            "results": [],
        }


async def tool_fetch_webpage(url: str, max_chars: int = 4000) -> Dict[str, Any]:
    # Membaca kandungan halaman dokumentasi rasmi, GitHub README, atau PyPI JSON
    target_url = (url or "").strip()
    if not target_url.startswith(("http://", "https://")):
        raise ValueError("URL mesti bermula dengan http:// atau https://")

    cap = max(500, min(8000, int(max_chars)))
    try:
        async with httpx.AsyncClient(timeout=12.0, follow_redirects=True) as client:
            headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AI-Pocket-Lab/1.0"}
            resp = await client.get(target_url, headers=headers)
            if resp.status_code != 200:
                return {"status": "http_error", "url": target_url, "code": resp.status_code, "content": ""}

            ctype = resp.headers.get("content-type", "").lower()
            if "application/json" in ctype:
                text = resp.text[:cap]
            else:
                text = _strip_html(resp.text)[:cap]

            return {"status": "ok", "url": target_url, "content": text}
    except Exception as exc:
        return {
            "status": "offline_or_unreachable",
            "url": target_url,
            "content": f"Gagal memuat turun halaman (Offline Mode): {exc}",
        }
