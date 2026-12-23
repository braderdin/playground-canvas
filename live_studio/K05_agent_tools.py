#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - LIVE STUDIO AGENTIC TOOLS ENGINE (K05)
# LOKASI: /home/braderdin/playground-canvas/live_studio/K05_agent_tools.py
# FUNGSI: Menyediakan alatan fail sandbox (list/read/search/patch/write),
#         alatan web rujukan (search/fetch), dan gelung multi-step ala Cline
#         supaya F02/F04/F05/H01 boleh baca, fikir, ubah kod, dan semak semula.
# ==============================================================================

from __future__ import annotations

import argparse
import html as html_lib
import ipaddress
import json
import re
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple
from urllib.parse import parse_qs, unquote, urlparse

try:
    import httpx
except ImportError:  # pragma: no cover
    httpx = None  # type: ignore[assignment]

# [PENANDA FUNGSI: K05_01_KONFIGURASI_DAN_KESELAMATAN]
STUDIO_DIR = Path(__file__).resolve().parent
BACKUP_ROOT = STUDIO_DIR / "temp" / "backups"

IGNORED_PARTS = {
    ".git",
    ".github",
    ".vscode",
    "__pycache__",
    "venv",
    "node_modules",
}
BLOCKED_FILENAMES = {
    ".env",
    ".env.local",
    ".env.production",
    ".env.development",
}
ALLOWED_TEXT_EXTS = {
    ".html", ".htm", ".css", ".js", ".mjs", ".cjs",
    ".json", ".py", ".md", ".txt", ".svg", ".xml",
    ".yml", ".yaml", ".toml", ".ini", ".csv",
}
MAX_READ_CHARS = 16000
MAX_WRITE_CHARS = 120000
MAX_SEARCH_HITS = 40
MAX_WEB_CHARS = 9000
HTTP_TIMEOUT = 15.0
USER_AGENT = "LiveStudioAgent/1.0 (+local-workbench)"

TOOL_CALL_RE = re.compile(r"```tool_call\s*(\{.*?\})\s*```", re.DOTALL | re.IGNORECASE)


def _safe_resolve(project_dir: Path, rel_path: str) -> Optional[Path]:
    raw = (rel_path or "").strip().replace("\\", "/").lstrip("/")
    if not raw or ".." in raw.split("/"):
        return None
    base = project_dir.resolve()
    target = (base / raw).resolve()
    try:
        rel = target.relative_to(base)
    except ValueError:
        return None
    if any(part in IGNORED_PARTS or part.startswith(".") for part in rel.parts):
        return None
    if target.name.lower() in BLOCKED_FILENAMES:
        return None
    return target


def _backup_file(project_name: str, project_dir: Path, target: Path) -> Optional[str]:
    if not target.exists() or not target.is_file():
        return None
    safe_proj = re.sub(r"[^A-Za-z0-9_.-]+", "_", project_name or "project")
    rel = target.relative_to(project_dir.resolve())
    ts = time.strftime("%Y%m%d_%H%M%S")
    dest = BACKUP_ROOT / safe_proj / f"{rel.as_posix().replace('/', '__')}.{ts}.bak"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(target, dest)
    return str(dest)


def _is_safe_public_url(raw_url: str) -> Tuple[bool, str]:
    parsed = urlparse((raw_url or "").strip())
    if parsed.scheme not in ("http", "https"):
        return False, "Hanya URL http/https dibenarkan."
    host = (parsed.hostname or "").strip().lower()
    if not host or host in ("localhost", "0.0.0.0"):
        return False, "Akses ke localhost disekat."
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            return False, "Akses ke IP dalaman disekat."
    except ValueError:
        pass
    return True, parsed.geturl()


def _strip_html_to_text(raw_html: str) -> str:
    cleaned = re.sub(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw_html, flags=re.DOTALL | re.IGNORECASE)
    cleaned = re.sub(r"</(p|div|li|h[1-6]|tr|br|pre|code|section|article)>", "\n", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html_lib.unescape(cleaned)
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in cleaned.splitlines()]
    lines = [ln for ln in lines if ln]
    return "\n".join(lines)


# [PENANDA FUNGSI: K05_02_ALATAN_FAIL_SANDBOX]
def tool_list_files(project_dir: Path, subpath: str = "", max_items: int = 200) -> Dict[str, Any]:
    base = project_dir.resolve()
    scan_dir = base if not subpath.strip() else _safe_resolve(base, subpath)
    if scan_dir is None or not scan_dir.is_dir():
        return {"ok": False, "error": f"Folder tidak sah atau tidak ditemui: {subpath}"}

    dirs: List[str] = []
    files: List[str] = []
    for item in sorted(scan_dir.rglob("*"), key=lambda p: p.as_posix().lower()):
        rel = item.relative_to(base)
        if any(part in IGNORED_PARTS or part.startswith(".") for part in rel.parts):
            continue
        if item.name.lower() in BLOCKED_FILENAMES:
            continue
        if item.is_dir():
            dirs.append(rel.as_posix() + "/")
        elif item.is_file():
            files.append(rel.as_posix())
        if len(dirs) + len(files) >= max_items:
            break
    return {
        "ok": True,
        "subpath": subpath or "/",
        "dirs": dirs,
        "files": files,
        "count": len(files),
        "truncated": (len(dirs) + len(files)) >= max_items,
    }


def tool_read_file(
    project_dir: Path,
    path: str,
    start_line: int = 1,
    end_line: int = 400,
) -> Dict[str, Any]:
    target = _safe_resolve(project_dir, path)
    if target is None or not target.is_file():
        return {"ok": False, "error": f"Fail tidak ditemui atau disekat: {path}"}
    if target.suffix.lower() not in ALLOWED_TEXT_EXTS:
        return {"ok": False, "error": f"Sambungan fail tidak disokong untuk bacaan teks: {target.suffix}"}
    try:
        content = target.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        return {"ok": False, "error": f"Gagal baca fail: {exc}"}

    lines = content.splitlines()
    total = len(lines)
    s = max(1, int(start_line or 1))
    e = min(total, max(s, int(end_line or 400)))
    numbered = "\n".join(f"{i}: {lines[i - 1]}" for i in range(s, e + 1)) if total else ""
    truncated = False
    if len(numbered) > MAX_READ_CHARS:
        numbered = numbered[:MAX_READ_CHARS] + "\n...[dipotong kerana melebihi had bacaan]..."
        truncated = True

    return {
        "ok": True,
        "path": target.relative_to(project_dir.resolve()).as_posix(),
        "total_lines": total,
        "start_line": s,
        "end_line": e,
        "truncated": truncated,
        "content": numbered,
    }


def tool_search_text(project_dir: Path, query: str, subpath: str = "") -> Dict[str, Any]:
    q = (query or "").strip()
    if not q:
        return {"ok": False, "error": "Query carian kosong."}
    base = project_dir.resolve()
    scan_dir = base if not subpath.strip() else _safe_resolve(base, subpath)
    if scan_dir is None or not scan_dir.is_dir():
        return {"ok": False, "error": f"Folder carian tidak sah: {subpath}"}

    q_lower = q.lower()
    hits: List[Dict[str, Any]] = []
    for item in sorted(scan_dir.rglob("*"), key=lambda p: p.as_posix().lower()):
        if not item.is_file() or item.suffix.lower() not in ALLOWED_TEXT_EXTS:
            continue
        rel = item.relative_to(base)
        if any(part in IGNORED_PARTS or part.startswith(".") for part in rel.parts):
            continue
        if item.name.lower() in BLOCKED_FILENAMES:
            continue
        try:
            text = item.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for idx, line in enumerate(text.splitlines(), start=1):
            if q_lower in line.lower():
                hits.append({
                    "path": rel.as_posix(),
                    "line": idx,
                    "text": line.strip()[:220],
                })
                if len(hits) >= MAX_SEARCH_HITS:
                    return {"ok": True, "query": q, "hits": hits, "truncated": True}
    return {"ok": True, "query": q, "hits": hits, "truncated": False}


def tool_patch_file(
    project_name: str,
    project_dir: Path,
    path: str,
    old_text: str,
    new_text: str,
    mode: str,
) -> Dict[str, Any]:
    if mode.lower() != "act":
        return {"ok": False, "error": "patch_file hanya dibenarkan dalam mod 'act'."}
    target = _safe_resolve(project_dir, path)
    if target is None or not target.is_file():
        return {"ok": False, "error": f"Fail tidak ditemui atau disekat: {path}"}
    if target.suffix.lower() not in ALLOWED_TEXT_EXTS:
        return {"ok": False, "error": f"Sambungan fail tidak dibenarkan: {target.suffix}"}
    if not old_text:
        return {"ok": False, "error": "old_text tidak boleh kosong."}

    current = target.read_text(encoding="utf-8", errors="replace")
    count = current.count(old_text)
    if count == 0:
        return {"ok": False, "error": "old_text tidak ditemui dalam fail. Baca fail semula untuk baris tepat."}
    if count > 1:
        return {"ok": False, "error": f"old_text muncul {count} kali. Berikan konteks baris lebih unik."}

    backup_path = _backup_file(project_name, project_dir, target)
    updated = current.replace(old_text, new_text, 1)
    if len(updated) > MAX_WRITE_CHARS:
        return {"ok": False, "error": "Saiz fail selepas patch melebihi had maksimum."}
    target.write_text(updated, encoding="utf-8")
    return {
        "ok": True,
        "path": target.relative_to(project_dir.resolve()).as_posix(),
        "action": "patched",
        "backup": backup_path,
        "changed": True,
    }


def tool_write_file(
    project_name: str,
    project_dir: Path,
    path: str,
    content: str,
    mode: str,
) -> Dict[str, Any]:
    if mode.lower() != "act":
        return {"ok": False, "error": "write_file hanya dibenarkan dalam mod 'act'."}
    target = _safe_resolve(project_dir, path)
    if target is None:
        return {"ok": False, "error": f"Laluan fail tidak sah atau disekat: {path}"}
    if target.suffix.lower() not in ALLOWED_TEXT_EXTS:
        return {"ok": False, "error": f"Sambungan fail tidak dibenarkan: {target.suffix}"}
    if len(content) > MAX_WRITE_CHARS:
        return {"ok": False, "error": "Kandungan fail melebihi had maksimum."}

    existed = target.exists()
    backup_path = _backup_file(project_name, project_dir, target) if existed else None
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return {
        "ok": True,
        "path": target.relative_to(project_dir.resolve()).as_posix(),
        "action": "overwritten" if existed else "created",
        "backup": backup_path,
        "bytes": len(content.encode("utf-8")),
        "changed": True,
    }


# [PENANDA FUNGSI: K05_03_ALATAN_WEB_RUJUKAN]
def tool_web_search(query: str, max_results: int = 5) -> Dict[str, Any]:
    if httpx is None:
        return {"ok": False, "error": "httpx tidak tersedia dalam venv."}
    q = (query or "").strip()
    if not q:
        return {"ok": False, "error": "Query carian web kosong."}
    limit = max(1, min(10, int(max_results or 5)))

    try:
        with httpx.Client(timeout=HTTP_TIMEOUT, follow_redirects=True, headers={"User-Agent": USER_AGENT}) as client:
            resp = client.get("https://html.duckduckgo.com/html/", params={"q": q})
            resp.raise_for_status()
            body = resp.text
    except Exception as exc:
        return {"ok": False, "error": f"Carian web gagal: {exc}"}

    pattern = re.compile(
        r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
        re.DOTALL | re.IGNORECASE,
    )
    snip_pattern = re.compile(
        r'<a[^>]*class="result__snippet"[^>]*>(.*?)</a>|<div[^>]*class="result__snippet"[^>]*>(.*?)</div>',
        re.DOTALL | re.IGNORECASE,
    )
    snippets = [
        _strip_html_to_text(m.group(1) or m.group(2) or "")
        for m in snip_pattern.finditer(body)
    ]

    results: List[Dict[str, str]] = []
    for idx, m in enumerate(pattern.finditer(body)):
        raw_href = html_lib.unescape(m.group(1))
        if "duckduckgo.com/l/" in raw_href:
            qs = parse_qs(urlparse(raw_href).query)
            raw_href = unquote((qs.get("uddg") or [raw_href])[0])
        title = _strip_html_to_text(m.group(2))
        snippet = snippets[idx] if idx < len(snippets) else ""
        if raw_href.startswith(("http://", "https://")) and title:
            results.append({"title": title, "url": raw_href, "snippet": snippet[:280]})
        if len(results) >= limit:
            break
    return {"ok": True, "query": q, "results": results}


def tool_fetch_webpage(url: str, max_chars: int = MAX_WEB_CHARS) -> Dict[str, Any]:
    if httpx is None:
        return {"ok": False, "error": "httpx tidak tersedia dalam venv."}
    safe, checked = _is_safe_public_url(url)
    if not safe:
        return {"ok": False, "error": checked}
    cap = max(500, min(MAX_WEB_CHARS, int(max_chars or MAX_WEB_CHARS)))

    try:
        with httpx.Client(timeout=HTTP_TIMEOUT, follow_redirects=True, headers={"User-Agent": USER_AGENT}) as client:
            resp = client.get(checked)
            resp.raise_for_status()
            ctype = resp.headers.get("content-type", "").lower()
            raw = resp.text
    except Exception as exc:
        return {"ok": False, "error": f"Gagal muat turun halaman: {exc}"}

    text = _strip_html_to_text(raw) if "html" in ctype or "<html" in raw[:500].lower() else raw
    truncated = len(text) > cap
    if truncated:
        text = text[:cap] + "\n...[dipotong]..."
    return {"ok": True, "url": checked, "truncated": truncated, "content": text}


# [PENANDA FUNGSI: K05_04_PENYELARAS_DAN_GELUNG_MULTISTEP]
def build_tools_instruction(mode: str) -> str:
    write_note = (
        "- `patch_file`: {\"path\": \"style.css\", \"old_text\": \"...\", \"new_text\": \"...\"} (UBAH fail tepat)\n"
        "- `write_file`: {\"path\": \"fail_baru.html\", \"content\": \"...\"} (CIPTA atau tulis ganti fail)\n"
        if mode.lower() == "act"
        else "- NOTA: Mod semasa ialah baca-sahaja (`" + mode + "`). JANGAN guna `patch_file` atau `write_file`.\n"
    )
    return (
        "\n\n=== PROTOKOL ALATAN (MULTI-STEP) ===\n"
        "Anda mempunyai akses kepada alatan sebenar projek ini. Jika anda perlu membaca fail, "
        "mencari kod, merujuk web, atau mengubah kod, JANGAN meneka — panggil alatan dengan format TEPAT:\n"
        "```tool_call\n"
        "{\"tool\": \"nama_alatan\", \"args\": {\"...\": \"...\"}}\n"
        "```\n"
        "Keluarkan SATU blok `tool_call` sahaja setiap giliran dan tunggu hasil `TOOL_RESULT`.\n"
        "Alatan yang tersedia:\n"
        "- `list_files`: {\"subpath\": \"\"}\n"
        "- `read_file`: {\"path\": \"index.html\", \"start_line\": 1, \"end_line\": 400}\n"
        "- `search_text`: {\"query\": \"kata_kunci\", \"subpath\": \"\"}\n"
        f"{write_note}"
        "- `web_search`: {\"query\": \"carian web\", \"max_results\": 5}\n"
        "- `fetch_webpage`: {\"url\": \"https://...\"}\n"
        "Apabila semua kerja selesai atau anda sudah mempunyai jawapan tepat, balas terus kepada pengguna tanpa blok `tool_call`."
    )


def parse_tool_call(text: str) -> Optional[Dict[str, Any]]:
    if not text:
        return None
    m = TOOL_CALL_RE.search(text)
    if not m:
        return None
    try:
        obj = json.loads(m.group(1))
    except json.JSONDecodeError:
        return None
    if not isinstance(obj, dict) or not isinstance(obj.get("tool"), str):
        return None
    args = obj.get("args")
    if args is None:
        args = {}
    if not isinstance(args, dict):
        return None
    return {"tool": obj["tool"].strip(), "args": args}


def execute_tool(
    tool_name: str,
    args: Dict[str, Any],
    project_name: str,
    project_dir: Path,
    mode: str,
) -> Dict[str, Any]:
    name = tool_name.strip().lower()
    if name == "list_files":
        return tool_list_files(
            project_dir=project_dir,
            subpath=str(args.get("subpath") or ""),
            max_items=int(args.get("max_items") or 200),
        )
    if name == "read_file":
        return tool_read_file(
            project_dir=project_dir,
            path=str(args.get("path") or ""),
            start_line=int(args.get("start_line") or 1),
            end_line=int(args.get("end_line") or 400),
        )
    if name == "search_text":
        return tool_search_text(
            project_dir=project_dir,
            query=str(args.get("query") or ""),
            subpath=str(args.get("subpath") or ""),
        )
    if name == "patch_file":
        return tool_patch_file(
            project_name=project_name,
            project_dir=project_dir,
            path=str(args.get("path") or ""),
            old_text=str(args.get("old_text") or ""),
            new_text=str(args.get("new_text") or ""),
            mode=mode,
        )
    if name == "write_file":
        return tool_write_file(
            project_name=project_name,
            project_dir=project_dir,
            path=str(args.get("path") or ""),
            content=str(args.get("content") or ""),
            mode=mode,
        )
    if name == "web_search":
        return tool_web_search(
            query=str(args.get("query") or ""),
            max_results=int(args.get("max_results") or 5),
        )
    if name == "fetch_webpage":
        return tool_fetch_webpage(
            url=str(args.get("url") or ""),
            max_chars=int(args.get("max_chars") or MAX_WEB_CHARS),
        )
    return {"ok": False, "error": f"Alatan tidak dikenali: {tool_name}"}


def run_agent_loop(
    llm_call: Callable[[str, str], str],
    user_prompt: str,
    base_system_prompt: str,
    project_name: str,
    project_dir: Path,
    mode: str = "ask",
    max_steps: int = 6,
) -> Dict[str, Any]:
    system_prompt = base_system_prompt + build_tools_instruction(mode)
    transcript: List[str] = [f"USER:\n{user_prompt}"]
    trace: List[Dict[str, Any]] = []
    changed_files: List[str] = []
    final_reply = ""

    steps_limit = max(1, min(20, int(max_steps or 6)))
    for step in range(1, steps_limit + 1):
        prompt_now = "\n\n".join(transcript)
        reply = str(llm_call(prompt_now, system_prompt) or "").strip()
        call = parse_tool_call(reply)
        if call is None:
            final_reply = reply
            break

        tool_name = call["tool"]
        tool_args = call["args"]
        res = execute_tool(
            tool_name=tool_name,
            args=tool_args,
            project_name=project_name,
            project_dir=project_dir,
            mode=mode,
        )
        if res.get("ok") and res.get("changed") and res.get("path"):
            changed_path = str(res["path"])
            if changed_path not in changed_files:
                changed_files.append(changed_path)

        trace.append({
            "step": step,
            "tool": tool_name,
            "args": {k: (str(v)[:80] if isinstance(v, str) else v) for k, v in tool_args.items()},
            "ok": bool(res.get("ok")),
            "error": res.get("error"),
            "path": res.get("path"),
        })

        compact_res = json.dumps(res, ensure_ascii=False)
        if len(compact_res) > 12000:
            compact_res = compact_res[:12000] + '..."truncated":true}'
        transcript.append(f"ASSISTANT:\n{reply}")
        transcript.append(f"TOOL_RESULT ({tool_name}):\n{compact_res}")
    else:
        final_reply = (
            "Langkah alatan mencapai had maksimum "
            f"({steps_limit} langkah). Sila sambung dengan arahan ringkas seterusnya."
        )

    return {
        "ok": True,
        "reply": final_reply,
        "steps_used": len(trace),
        "trace": trace,
        "changed_files": changed_files,
    }


# [PENANDA FUNGSI: K05_05_UJI_KENDIRI_CLI]
def _self_test() -> Dict[str, Any]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "sub").mkdir()
        (root / "index.html").write_text("<h1>Hello Staging</h1>\n", encoding="utf-8")
        (root / "sub" / "style.css").write_text("body { color: #00ff88; }\n", encoding="utf-8")
        (root / ".env.local").write_text("SECRET=123\n", encoding="utf-8")

        listing = tool_list_files(root)
        blocked_env = tool_read_file(root, ".env.local")
        blocked_trav = tool_read_file(root, "../etc/passwd")
        read_ok = tool_read_file(root, "sub/style.css")
        search_ok = tool_search_text(root, "00ff88")
        patch_blocked_ask = tool_patch_file("selftest", root, "index.html", "Hello", "Hi", mode="ask")
        patch_ok_act = tool_patch_file("selftest", root, "index.html", "Hello", "Hi", mode="act")
        write_ok_act = tool_write_file("selftest", root, "sub/note.txt", "ok", mode="act")
        bad_url = _is_safe_public_url("http://127.0.0.1:8765/api/projects")

        return {
            "module": "K05_agent_tools",
            "list_files_ok": listing.get("ok") and ".env.local" not in listing.get("files", []),
            "env_blocked": not blocked_env.get("ok"),
            "traversal_blocked": not blocked_trav.get("ok"),
            "read_ok": read_ok.get("ok") and "00ff88" in read_ok.get("content", ""),
            "search_ok": search_ok.get("ok") and len(search_ok.get("hits", [])) == 1,
            "patch_blocked_in_ask": not patch_blocked_ask.get("ok"),
            "patch_ok_in_act": patch_ok_act.get("ok") and bool(patch_ok_act.get("backup")),
            "write_ok_in_act": write_ok_act.get("ok") and (root / "sub" / "note.txt").exists(),
            "localhost_url_blocked": not bad_url[0],
            "httpx_available": httpx is not None,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Live Studio K05 Agent Tools")
    parser.add_argument("--self-test", action="store_true", help="Jalankan ujian kendiri sandbox")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(_self_test(), indent=2, ensure_ascii=False))
    else:
        print("Guna --self-test untuk sahkan modul K05_agent_tools.")


if __name__ == "__main__":
    main()
