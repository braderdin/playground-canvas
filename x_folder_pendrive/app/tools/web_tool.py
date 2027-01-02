import asyncio
import html
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple
from urllib.parse import quote_plus, urldefrag, urljoin, urlparse

import httpx

ROOT_DIR = Path(__file__).resolve().parents[2]
OFFLINE_DB_PATH = ROOT_DIR / "docs_offline" / "docs_index.sqlite"
MAX_STEP_CHARS = 4000

CHALLENGE_PATTERNS = (
    "just a moment...",
    "checking your browser before accessing",
    "challenges.cloudflare.com",
    "cf-turnstile",
    "attention required! | cloudflare",
    "enable javascript and cookies to continue",
)
META_REFRESH_RE = re.compile(
    r"""<meta[^>]+http-equiv=["']?refresh["']?[^>]+content=["'][^"']*url=([^"'\s>]+)""",
    re.IGNORECASE,
)


def _resolve_fetch_candidates(url: str) -> List[str]:
    # Naik taraf URL GitHub/Supabase terus ke sumber Markdown mentah yang ringan
    clean_url, _ = urldefrag((url or "").strip())
    parsed = urlparse(clean_url)
    host = parsed.netloc.lower()
    if host == "github.com":
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) == 2:
            owner, repo = parts
            return [
                f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
                f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
                clean_url,
            ]
        if len(parts) >= 5 and parts[2] == "blob":
            owner, repo, _, branch = parts[:4]
            subpath = "/".join(parts[4:])
            return [f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{subpath}", clean_url]
    if host == "supabase.com" and parsed.path.startswith("/docs/") and not parsed.path.endswith(".md"):
        return [f"{clean_url.rstrip('/')}.md", clean_url]
    return [clean_url]


def _detect_challenge(status_code: int, body: str) -> Tuple[bool, str]:
    # Kesan cabaran JS/Cloudflare Turnstile supaya agent tidak tersangkut
    low = (body or "").lower()
    if status_code in (403, 429, 503):
        for pat in CHALLENGE_PATTERNS:
            if pat in low:
                return True, f"http_{status_code}:{pat}"
        if status_code == 403 and "cloudflare" in low:
            return True, "http_403:cloudflare"
    for pat in CHALLENGE_PATTERNS[:4]:
        if pat in low and len(low) < 60000:
            return True, f"js_challenge:{pat}"
    return False, ""


def _strip_html(raw_html: str) -> str:
    cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw_html, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned


def _extract_clean_text(body: str, is_markdown: bool = False) -> Tuple[str, str]:
    if not body:
        return "none", ""
    if is_markdown:
        return "raw_md", re.sub(r"\n{3,}", "\n\n", body.strip())

    # Lapisan utama: selectolax 1.0+ (Lexbor backend)
    try:
        from selectolax.lexbor import LexborHTMLParser

        tree = LexborHTMLParser(body)
        for tag in ("script", "style", "noscript", "svg", "nav", "footer", "header", "aside"):
            for node in tree.css(tag):
                node.decompose()
        main_node = tree.css_first("article") or tree.css_first("main") or tree.body
        raw_txt = main_node.text(separator="\n") if main_node else ""
        cleaned = re.sub(r"\n{3,}", "\n\n", "\n".join(ln.strip() for ln in raw_txt.splitlines() if ln.strip()))
        if cleaned:
            return "selectolax_lexbor", cleaned
    except Exception:
        pass

    # Sandaran: beautifulsoup4
    try:
        from bs4 import BeautifulSoup

        soup = BeautifulSoup(body, "html.parser")
        for tag in soup(["script", "style", "noscript", "svg", "nav", "footer", "header", "aside"]):
            tag.decompose()
        root = soup.find("article") or soup.find("main") or soup.body or soup
        raw_txt = root.get_text(separator="\n")
        cleaned = re.sub(r"\n{3,}", "\n\n", "\n".join(ln.strip() for ln in raw_txt.splitlines() if ln.strip()))
        if cleaned:
            return "bs4", cleaned
    except Exception:
        pass

    return "regex", _strip_html(body)


def _clean_slice(text: str, offset: int = 0, max_chars: int = MAX_STEP_CHARS) -> Tuple[str, bool, int]:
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


LOW_VALUE_DOMAINS = (
    "pinterest.",
    "etsy.",
    "youtube.com",
    "youtu.be",
    "tiktok.com",
    "instagram.com",
    "facebook.com",
    "x.com",
    "twitter.com",
)


def _ddgs_search_sync(query: str, max_results: int) -> List[Dict[str, str]]:
    from ddgs import DDGS

    fetch_n = max(10, int(max_results) * 2)
    seen_urls = set()
    primary_rows: List[Dict[str, str]] = []
    secondary_rows: List[Dict[str, str]] = []

    for backend in ("bing", "yahoo", "duckduckgo", "brave"):
        try:
            with DDGS() as ddgs:
                rows = list(ddgs.text(query, max_results=fetch_n, backend=backend))
        except Exception:
            continue
        for r in rows:
            href = str(r.get("href") or r.get("url") or "").strip()
            if not href.startswith(("http://", "https://")):
                continue
            if href in seen_urls:
                continue
            seen_urls.add(href)
            item = {
                "title": str(r.get("title") or "").strip(),
                "url": href,
                "snippet": str(r.get("body") or r.get("snippet") or "").strip(),
            }
            host = urlparse(href).netloc.lower()
            if any(dom in host for dom in LOW_VALUE_DOMAINS):
                secondary_rows.append(item)
            else:
                primary_rows.append(item)
        if len(primary_rows) >= max_results:
            break

    return (primary_rows + secondary_rows)[:max_results]


def _curl_cffi_get_sync(url: str, timeout_s: float = 14.0) -> Tuple[int, str, str, str]:
    from curl_cffi import requests as c_req

    resp = c_req.get(
        url,
        impersonate="chrome",
        timeout=timeout_s,
        allow_redirects=True,
        headers={"Accept-Language": "en-US,en;q=0.9,ms;q=0.8"},
    )
    ctype = str(resp.headers.get("content-type") or "").lower()
    return int(resp.status_code), str(resp.url or url), ctype, (resp.text or "")


def search_offline_docs(query: str, max_chars: int = MAX_STEP_CHARS, offset: int = 0) -> Dict[str, Any]:
    # Enjin carian luar talian SQLite FTS5 pantas (<15ms) dalam folder docs_offline/
    if not OFFLINE_DB_PATH.exists():
        return {
            "status": "offline_no_index",
            "query": query,
            "message": "Tiada internet dan pangkalan data docs_offline/docs_index.sqlite belum dibina.",
            "results": [],
        }

    # Pecahkan pada garis bawah (_) & tapis kata kunci FTS5 agar serasi dengan detail!=full
    raw_tokens = re.findall(r"[a-zA-Z0-9]{2,}", query or "")
    tokens = [t for t in raw_tokens if t.upper() not in ("AND", "OR", "NOT", "NEAR")]
    if not tokens:
        return {"status": "offline_empty_query", "query": query, "results": []}

    cap = max(500, min(MAX_STEP_CHARS, int(max_chars)))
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
                rem = cap - used_chars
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


async def tool_web_search(query: str, max_results: int = 5, max_chars: int = MAX_STEP_CHARS) -> Dict[str, Any]:
    # Carian 3 lapisan: PyPI rasmi + ddgs (online) dengan fallback automatik SQLite FTS5 (had 4000 aksara/step)
    q = (query or "").strip()
    if not q:
        raise ValueError("Kata kunci carian web tidak boleh kosong.")

    limit = max(1, min(8, int(max_results)))
    char_budget = max(500, min(MAX_STEP_CHARS, int(max_chars)))
    per_snip = max(250, min(700, char_budget // max(1, limit)))
    results: List[Dict[str, Any]] = []
    engine_used = "ddgs"

    try:
        # Carian pantas PyPI rasmi jika melibatkan nama pakej Python
        pypi_match = re.search(r"(?:pypi|pip install|python)\s+([a-zA-Z0-9_.-]+)", q, re.IGNORECASE)
        if pypi_match:
            pkg = pypi_match.group(1).lower()
            try:
                async with httpx.AsyncClient(timeout=6.0, follow_redirects=True) as client:
                    pr = await client.get(f"https://pypi.org/pypi/{pkg}/json")
                    if pr.status_code == 200:
                        info = pr.json().get("info", {})
                        results.append({
                            "title": f"PyPI Official: {info.get('name', pkg)} v{info.get('version', '')}",
                            "url": info.get("project_url") or f"https://pypi.org/project/{pkg}/",
                            "snippet": (info.get("summary") or "")[:400],
                        })
            except Exception:
                pass

        # Utama: ddgs (berasingan di thread supaya tidak menyekat FastAPI)
        net_errors: List[str] = []
        try:
            ddgs_items = await asyncio.to_thread(_ddgs_search_sync, q, limit)
            if not ddgs_items and len(q.split()) > 5:
                short_q = " ".join(q.split()[:5])
                ddgs_items = await asyncio.to_thread(_ddgs_search_sync, short_q, limit)
            for item in ddgs_items[:limit]:
                results.append({
                    "title": item["title"],
                    "url": item["url"],
                    "snippet": item["snippet"][:per_snip],
                })
        except Exception as e1:
            net_errors.append(str(e1))

        # Sandaran online kedua jika ddgs kosong atau ralat (masih utamakan internet sebenar)
        if not results:
            engine_used = "httpx_ddg_lite"
            async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
                url = f"https://lite.duckduckgo.com/lite/?q={quote_plus(q)}"
                headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AI-Pocket-Lab/2.0"}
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
                            "snippet": snip[:per_snip],
                        })

        if results:
            trimmed: List[Dict[str, Any]] = []
            used = 0
            for item in results[:limit]:
                est = len(item.get("title", "")) + len(item.get("url", "")) + len(item.get("snippet", ""))
                if trimmed and used + est > char_budget:
                    break
                trimmed.append(item)
                used += est
            return {
                "status": "online",
                "engine": engine_used,
                "query": q,
                "chars_returned": used,
                "results": trimmed,
                "next_step_hint": (
                    "MANDATORY: Do NOT stop after web_search snippets alone. "
                    "Call fetch_webpage on 3 to 5 of the https:// URLs above (aiming for 5 to 10 total web_search + fetch_webpage checks across ALL topics requested by the user) before answering."
                ),
            }

        is_live_query = bool(re.search(
            r"\b(latest|version|pypi|release|releases|terbaharu|terkini|today|pricing|harga|news|berita)\b",
            q,
            re.IGNORECASE,
        ))
        if net_errors and not is_live_query:
            offline_res = search_offline_docs(q, max_chars=char_budget)
            if offline_res.get("results"):
                offline_res["network_note"] = f"Offline fallback aktif ({net_errors[0]})"
                return offline_res
        return {
            "status": "online_no_results",
            "engine": engine_used,
            "query": q,
            "message": "Tiada hasil online sepadan. Cuba kueri lebih ringkas atau buka URL rasmi dengan fetch_webpage.",
            "results": [],
        }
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


async def tool_fetch_webpage(url: str, max_chars: int = MAX_STEP_CHARS, offset: int = 0) -> Dict[str, Any]:
    # Membaca halaman web menggunakan curl-cffi + selectolax Lexbor + pengesan Turnstile (had keras 4000 aksara/step)
    target_url = (url or "").strip()
    if not target_url.startswith(("http://", "https://")):
        raise ValueError("URL mesti bermula dengan http:// atau https://")

    cap = max(500, min(MAX_STEP_CHARS, int(max_chars)))
    last_err = "gagal memuat turun halaman"

    for cand in _resolve_fetch_candidates(target_url):
        cur_url = cand
        for _hop in range(2):
            try:
                try:
                    status_code, final_url, ctype, body = await asyncio.to_thread(_curl_cffi_get_sync, cur_url, 14.0)
                    transport = "curl_cffi"
                except Exception:
                    async with httpx.AsyncClient(timeout=12.0, follow_redirects=True) as client:
                        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AI-Pocket-Lab/2.0"}
                        resp = await client.get(cur_url, headers=headers)
                        status_code = int(resp.status_code)
                        final_url = str(resp.url or cur_url)
                        ctype = str(resp.headers.get("content-type") or "").lower()
                        body = resp.text or ""
                        transport = "httpx"

                # Ikut meta http-equiv="refresh" untuk halaman redirect kecil
                if status_code == 200 and len(body) < 4096:
                    m = META_REFRESH_RE.search(body)
                    if m:
                        cur_url = urljoin(final_url, m.group(1).strip())
                        continue

                is_md = ("text/markdown" in ctype) or final_url.lower().endswith((".md", ".txt", ".rst"))
                if not is_md:
                    is_chal, reason = _detect_challenge(status_code, body)
                    if is_chal:
                        return {
                            "status": "challenge_blocked",
                            "url": final_url,
                            "code": status_code,
                            "reason": reason,
                            "content": "",
                            "hint": "Page is protected by Cloudflare Turnstile/JS challenge. Pick another URL from web_search results.",
                        }

                if status_code != 200:
                    last_err = f"HTTP {status_code}"
                    break

                if "application/json" in ctype:
                    parser_used, full_text = "json", body
                else:
                    parser_used, full_text = _extract_clean_text(body, is_markdown=is_md)

                chunk, has_more, next_off = _clean_slice(full_text, offset=offset, max_chars=cap)
                out: Dict[str, Any] = {
                    "status": "ok",
                    "url": final_url,
                    "transport": transport,
                    "parser": parser_used,
                    "chars_returned": len(chunk),
                    "total_chars": len(full_text),
                    "offset": int(offset),
                    "truncated": has_more,
                    "content": chunk,
                }
                if has_more:
                    out["next_offset"] = next_off
                    out["hint"] = f"Content continues. Call fetch_webpage with offset={next_off} in the next step if more details are needed."
                return out
            except Exception as exc:
                last_err = str(exc)
                break

    return {
        "status": "offline_or_unreachable",
        "url": target_url,
        "content": f"Gagal memuat turun halaman ({last_err}).",
    }
