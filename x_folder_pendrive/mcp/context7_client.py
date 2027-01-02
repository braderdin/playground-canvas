import json
from typing import Any, Dict, Optional

import httpx

from mcp.mcp_store import get_server_raw

DEFAULT_URL = "https://mcp.context7.com/mcp"
MAX_STEP_CHARS = 4000


def _parse_mcp_response(resp: httpx.Response) -> Dict[str, Any]:
    ctype = (resp.headers.get("content-type") or "").lower()
    if "text/event-stream" in ctype:
        for ln in resp.text.splitlines():
            if ln.startswith("data:"):
                payload = ln[5:].strip()
                if payload:
                    return json.loads(payload)
        return {"raw_sse": resp.text[:600]}
    return resp.json()


def _extract_text(data: Dict[str, Any]) -> str:
    if "error" in data:
        err = data["error"]
        return f"ERROR: {err.get('message', err) if isinstance(err, dict) else err}"
    parts = ((data.get("result") or {}).get("content") or [])
    texts = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("type") == "text"]
    return "\n".join(t for t in texts if t).strip()


def _paginate(text: str, offset: int = 0, max_chars: int = MAX_STEP_CHARS) -> Dict[str, Any]:
    total = len(text)
    off = max(0, int(offset or 0))
    cap = min(max(500, int(max_chars or MAX_STEP_CHARS)), MAX_STEP_CHARS)
    chunk = text[off : off + cap]
    truncated = (off + cap) < total
    return {
        "content": chunk,
        "chars_returned": len(chunk),
        "total_chars": total,
        "offset": off,
        "truncated": truncated,
        "next_offset": (off + cap) if truncated else None,
    }


async def _call_context7(tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    srv = get_server_raw("context7")
    if not srv or not srv.get("enabled"):
        return {"error": "MCP Context7 tidak aktif. Sila aktifkan dahulu di butang MCP."}

    url = srv.get("url") or DEFAULT_URL
    api_key = str(srv.get("api_key") or "").strip()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            resp = await client.post(url, headers=headers, json=body)
        if resp.status_code != 200:
            return {
                "error": f"Context7 HTTP {resp.status_code}",
                "detail": resp.text[:300],
            }
        data = _parse_mcp_response(resp)
        text = _extract_text(data)
        return {
            "status": "ok",
            "source": "mcp_context7",
            "authenticated": bool(api_key),
            "text": text,
        }
    except Exception as exc:
        return {"error": f"Gagal menghubungi Context7 MCP: {exc}"}


async def tool_context7_resolve_library(library_name: str, query: str) -> Dict[str, Any]:
    lib = (library_name or "").strip()
    q = (query or "").strip()
    if not lib or not q:
        return {"error": "library_name dan query diperlukan."}
    res = await _call_context7("resolve-library-id", {"libraryName": lib, "query": q})
    if "error" in res:
        return res
    page = _paginate(res["text"], offset=0, max_chars=MAX_STEP_CHARS)
    return {
        "status": "ok",
        "source": "mcp_context7",
        "authenticated": res["authenticated"],
        **page,
        "next_step_hint": (
            "MANDATORY: Now call context7_query_docs using the best matching library_id (e.g. '/org/project') "
            "and a focused technical query before answering the user."
        ),
    }


async def tool_context7_query_docs(
    library_id: str,
    query: str,
    language: Optional[str] = None,
    version: Optional[str] = None,
    offset: int = 0,
    max_chars: int = MAX_STEP_CHARS,
) -> Dict[str, Any]:
    lib_id = (library_id or "").strip()
    q = (query or "").strip()
    if not lib_id or not q:
        return {"error": "library_id dan query diperlukan."}
    args: Dict[str, Any] = {"libraryId": lib_id, "query": q}
    if language:
        args["language"] = str(language).strip()
    if version:
        args["version"] = str(version).strip()
    res = await _call_context7("query-docs", args)
    if "error" in res:
        return res
    page = _paginate(res["text"], offset=offset, max_chars=max_chars)
    return {
        "status": "ok",
        "source": "mcp_context7",
        "authenticated": res["authenticated"],
        **page,
    }
