import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from app.tools.extended_tools import (
    tool_code_outline_and_check,
    tool_create_directory,
    tool_inspect_workspace_image,
    tool_move_or_delete_file,
    tool_run_python_eval,
    tool_update_project_memory,
)
from app.tools.fs_read import tool_grep_search, tool_read_file
from app.tools.fs_search import tool_file_search, tool_list_dir
from app.tools.fs_write import tool_replace_in_file, tool_write_file
from app.tools.sandbox import validate_workspace_dir
from app.tools.terminal_tool import tool_run_terminal
from app.tools.extra_tools import (
    tool_edit_lines,
    tool_manage_todo_list,
    tool_read_document_markdown,
    tool_memory_note,
)
from app.tools.web_tool import search_offline_docs, tool_fetch_webpage, tool_web_search
from tool_parsers import dispatch_model_tool_parser

TOOL_CATEGORY_MAP = {
    "list_dir": "read_files",
    "file_search": "read_files",
    "read_file": "read_files",
    "grep_search": "read_files",
    "code_outline_and_check": "read_files",
    "inspect_workspace_image": "read_files",
    "create_directory": "edit_files",
    "write_file": "edit_files",
    "replace_in_file": "edit_files",
    "move_or_delete_file": "edit_files",
    "update_project_memory": "edit_files",
    "run_terminal": "execute_commands",
    "run_python_eval": "execute_commands",
    "search_offline_docs": "read_files",
    "web_search": "fetch_web",
    "fetch_webpage": "fetch_web",
    "edit_lines": "edit_files",
    "manage_todo_list": "read_files",
    "save_verified_skill": "read_files",
    "read_document_markdown": "read_files",
    "memory_note": "read_files",
    "context7_resolve_library": "use_mcp",
    "context7_query_docs": "use_mcp",
}

ALL_OPENAI_TOOLS: List[Dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "list_dir",
            "description": "List files and folders inside the active project workspace.",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string", "description": "Relative directory path (default '.')"}},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "file_search",
            "description": "Search files by glob pattern (e.g. '*.py', '*.html') inside the active workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "pattern": {"type": "string", "description": "Glob pattern such as '*.py'"},
                    "sub_dir": {"type": "string", "description": "Relative subdirectory (default '.')"},
                },
                "required": ["pattern"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read file contents with line numbers from the active workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path to file"},
                    "start_line": {"type": "integer", "description": "Start line (1-based)"},
                    "end_line": {"type": "integer", "description": "End line"},
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "grep_search",
            "description": "Search exact text or function names across files in the active workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search keyword"},
                    "sub_dir": {"type": "string", "description": "Relative subdirectory (default '.')"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Create or overwrite a file in the active workspace (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path to file"},
                    "content": {"type": "string", "description": "Full file content"},
                },
                "required": ["file_path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "replace_in_file",
            "description": "Replace an exact text block in an existing workspace file (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path to file"},
                    "old_text": {"type": "string", "description": "Exact existing text to replace"},
                    "new_text": {"type": "string", "description": "Replacement text"},
                },
                "required": ["file_path", "old_text", "new_text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_terminal",
            "description": "Execute a shell command inside the active workspace directory (READ-ONLY commands allowed in PLAN mode; full execution in ACT mode).",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "Shell command to execute"},
                    "timeout_sec": {"type": "integer", "description": "Timeout in seconds (default 25)"},
                },
                "required": ["command"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_offline_docs",
            "description": "Search the built-in LOCAL offline SQLite FTS5 official documentation database (docs_offline/docs_index.sqlite). Works 100% offline with ZERO internet. Use this when offline, without internet, or when MCP is disabled.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Topic or library keywords (e.g. 'sqlite fts5 bm25', 'httpx MockTransport', 'fastapi lifespan')"},
                    "max_chars": {"type": "integer", "description": "Max characters to return (500-4000)"},
                    "offset": {"type": "integer", "description": "Offset for reading continuation when has_more=true"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "ONLINE internet search via ddgs + PyPI for current versions, news, and official web links (auto-falls back offline if disconnected).",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "max_results": {"type": "integer", "description": "Max results (1-8)"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "fetch_webpage",
            "description": "Fetch and read official documentation, README, or web page text when online. Supports offset for continuation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "HTTP/HTTPS URL"},
                    "max_chars": {"type": "integer", "description": "Max characters to read per step (4000-8000)"},
                    "offset": {"type": "integer", "description": "Character offset to continue reading truncated pages (default 0)"},
                },
                "required": ["url"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "code_outline_and_check",
            "description": "Inspect Python/JSON/HTML/JS structure (imports, classes, functions, line numbers) and verify syntax without reading the whole file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path to file inside workspace"},
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "inspect_workspace_image",
            "description": "Inspect image file dimensions (width/height), format, file size, and average color inside the workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path to image file"},
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_directory",
            "description": "Create a new folder or nested directory structure inside the workspace (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "dir_path": {"type": "string", "description": "Relative directory path to create"},
                },
                "required": ["dir_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "move_or_delete_file",
            "description": "Move, rename, or safely delete a file (with .deleted.bak backup) inside the workspace (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "description": "One of: 'move', 'rename', or 'delete'"},
                    "source_path": {"type": "string", "description": "Relative path of source file/empty dir"},
                    "dest_path": {"type": "string", "description": "Relative destination path (required for move/rename)"},
                },
                "required": ["action", "source_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_python_eval",
            "description": "Execute a quick Python snippet in a fresh subprocess inside the workspace (always import workspace modules explicitly, e.g. from pkg.mod import fn) without creating temporary files (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "description": "Python code snippet to execute"},
                    "timeout_sec": {"type": "integer", "description": "Timeout in seconds (default 20)"},
                },
                "required": ["code"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "update_project_memory",
            "description": "Save persistent project architecture notes, conventions, or user rules into llm_rules.md in the workspace root (ACT mode only).",
            "parameters": {
                "type": "object",
                "properties": {
                    "rule_entry": {"type": "string", "description": "Concise rule or architectural note to remember"},
                    "section": {"type": "string", "description": "Markdown section heading inside llm_rules.md"},
                },
                "required": ["rule_entry"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "edit_lines",
            "description": "Edit a file by 1-indexed line numbers from read_file (ACT mode only). Safer than replace_in_file when indentation is tricky.",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path inside the workspace."},
                    "start_line": {"type": "integer", "description": "1-indexed start line."},
                    "end_line": {"type": "integer", "description": "1-indexed inclusive end line (ignored for insert_before/append)."},
                    "new_text": {"type": "string", "description": "Exact replacement or inserted text (no placeholders)."},
                    "mode": {"type": "string", "enum": ["replace", "insert_before", "append"], "default": "replace"},
                },
                "required": ["file_path", "start_line", "end_line", "new_text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "manage_todo_list",
            "description": "Smart multi-step task checklist (max 40). Actions: 'set' (save list), 'update' (mark done/deferred/error with optional note), 'next' (get next pending item), 'retry_queue' (get deferred/error items to retry at the end), 'audit' (check completion & missing files).",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["set", "update", "next", "retry_queue", "audit"]},
                    "id": {"type": "integer"},
                    "status": {"type": "string", "enum": ["pending", "in_progress", "done", "deferred", "error"]},
                    "note": {"type": "string"},
                    "items": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "integer"},
                                "title": {"type": "string"},
                                "status": {"type": "string", "enum": ["pending", "in_progress", "done", "deferred", "error"]},
                                "note": {"type": "string"},
                            },
                            "required": ["title", "status"],
                        },
                    },
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "save_verified_skill",
            "description": "Save a concise, reusable technical fix or verified pattern to skills.sqlite after solving a tricky bug or tool error (1 short sentence recipe).",
            "parameters": {
                "type": "object",
                "properties": {
                    "tool_name": {"type": "string", "description": "Primary tool involved, e.g. replace_in_file, write_file, run_terminal."},
                    "category": {"type": "string", "description": "Short snake_case bug category, e.g. css_media_query_fix."},
                    "recipe": {"type": "string", "description": "1 concise verified sentence describing how to fix or avoid the issue."},
                    "keywords": {"type": "string", "description": "Optional space-separated keywords for future lookup."},
                },
                "required": ["tool_name", "category", "recipe"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_document_markdown",
            "description": "Read .docx, .xlsx, .csv, .html, .md, .txt, or .pdf workspace documents as clean paginated text/Markdown (4000 chars per step).",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {"type": "string", "description": "Relative path inside the workspace."},
                    "offset": {"type": "integer", "default": 0},
                    "max_chars": {"type": "integer", "default": 4000},
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "memory_note",
            "description": "Save, search, list, or delete persistent project notes in local SQLite (max 150 notes, 500 chars each).",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["save", "search", "list", "delete"]},
                    "title": {"type": "string"},
                    "content": {"type": "string"},
                    "query": {"type": "string"},
                    "tags": {"type": "string"},
                },
                "required": ["action"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "context7_resolve_library",
            "description": "MCP Context7: Resolve a library or framework name (e.g. fastapi, next.js, tailwind) into a Context7-compatible library ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "library_name": {"type": "string", "description": "Library name such as fastapi, next.js, react, zod."},
                    "query": {"type": "string", "description": "Topic or question to rank matching libraries."},
                },
                "required": ["library_name", "query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "context7_query_docs",
            "description": "MCP Context7: Fetch up-to-date official documentation & code examples for a libraryId (4000 chars per step, paginate via offset).",
            "parameters": {
                "type": "object",
                "properties": {
                    "library_id": {"type": "string", "description": "Exact ID from context7_resolve_library (e.g. /websites/fastapi_tiangolo)."},
                    "query": {"type": "string", "description": "Specific documentation question or API feature."},
                    "language": {"type": "string", "description": "Optional programming language filter."},
                    "version": {"type": "string", "description": "Optional library version filter."},
                    "offset": {"type": "integer", "default": 0},
                    "max_chars": {"type": "integer", "default": 4000},
                },
                "required": ["library_id", "query"],
            },
        },
    },
]

GEMMA_TOOL_CALL_RE = re.compile(r"<\|tool_call>call:([a-zA-Z0-9_]+)\{(.*?)\}<tool_call\|>", re.DOTALL)


def get_tools_for_mode(agent_mode: str, include_mcp: bool = False) -> List[Dict[str, Any]]:
    mode = (agent_mode or "ask").lower()
    if mode == "ask":
        return []
    if mode == "plan":
        # PLAN mode: alat baca, audit sintaks, semakan imej, carian dokumentasi & terminal baca sahaja dibenarkan
        allowed = {
            "list_dir",
            "file_search",
            "read_file",
            "grep_search",
            "code_outline_and_check",
            "inspect_workspace_image",
            "search_offline_docs",
            "web_search",
            "fetch_webpage",
            "run_terminal",
            "manage_todo_list",
            "save_verified_skill",
            "read_document_markdown",
            "memory_note",
        }
        if include_mcp:
            allowed.update({"context7_resolve_library", "context7_query_docs"})
        return [t for t in ALL_OPENAI_TOOLS if t["function"]["name"] in allowed]
    if include_mcp:
        return list(ALL_OPENAI_TOOLS)
    return [t for t in ALL_OPENAI_TOOLS if TOOL_CATEGORY_MAP.get(t["function"]["name"]) != "use_mcp"]


def parse_gemma_inline_tool_calls(raw_text: str) -> Tuple[List[Dict[str, Any]], str]:
    # Sokongan tambahan jika model mengeluarkan format <|tool_call>call:nama{...}<tool_call|>
    calls: List[Dict[str, Any]] = []
    for idx, m in enumerate(GEMMA_TOOL_CALL_RE.finditer(raw_text or "")):
        fn_name = m.group(1)
        body = "{" + m.group(2) + "}"
        # Tukar key tanpa petikan Gemma (cth. file_path:"a.py") kepada JSON sah
        jsonified = re.sub(r'([{\s,])([a-zA-Z0-9_]+)\s*:', r'\1"\2":', body)
        try:
            args = json.loads(jsonified)
        except Exception:
            args = {"raw": m.group(2)}
        calls.append({
            "id": f"call_gemma_{idx}",
            "name": fn_name,
            "arguments": args,
        })
    cleaned = GEMMA_TOOL_CALL_RE.sub("", raw_text or "").strip()
    return calls, cleaned


def check_permission(agent_mode: str, tool_name: str, auto_approve: Dict[str, bool]) -> str:
    # Pulangkan: "allow" | "ask_user" | "deny"
    mode = (agent_mode or "ask").lower()
    cat = TOOL_CATEGORY_MAP.get(tool_name)
    if not cat:
        return "deny"
    if mode == "ask":
        return "deny"
    if mode == "plan":
        if tool_name == "run_terminal":
            return "allow" if auto_approve.get(cat, True) else "ask_user"
        if cat in ("edit_files", "execute_commands"):
            return "deny"
        return "allow" if auto_approve.get(cat, True) else "ask_user"
    # ACT mode
    return "allow" if auto_approve.get(cat, False) else "ask_user"


async def execute_single_tool(
    tool_name: str,
    args: Dict[str, Any],
    workspace_path: Optional[str],
    ram_profile: Optional[Dict[str, Any]] = None,
    read_only_terminal: bool = False, shell_pref: str = "auto",
) -> Dict[str, Any]:
    cat = TOOL_CATEGORY_MAP.get(tool_name)
    if not cat:
        return {"error": f"Tool tidak dikenali: {tool_name}"}

    if tool_name == "search_offline_docs":
        default_step_chars = int((ram_profile or {}).get("tool_per_step_chars", 4000))
        req_chars = int(args.get("max_chars", default_step_chars))
        eff_chars = min(max(500, req_chars), default_step_chars)
        return search_offline_docs(
            args.get("query", ""),
            max_chars=eff_chars,
            offset=int(args.get("offset", 0)),
        )

    if cat == "fetch_web":
        default_step_chars = int((ram_profile or {}).get("tool_per_step_chars", 4000))
        if tool_name == "web_search":
            return await tool_web_search(
                args.get("query", ""),
                int(args.get("max_results", 5)),
                max_chars=default_step_chars,
            )
        if tool_name == "fetch_webpage":
            req_chars = int(args.get("max_chars", default_step_chars))
            eff_chars = min(max(1000, req_chars), default_step_chars)
            return await tool_fetch_webpage(
                args.get("url", ""),
                max_chars=eff_chars,
                offset=int(args.get("offset", 0)),
            )

    if tool_name == "context7_resolve_library":
        from mcp.context7_client import tool_context7_resolve_library
        return await tool_context7_resolve_library(
            args.get("library_name", ""),
            args.get("query", ""),
        )
    if tool_name == "context7_query_docs":
        from mcp.context7_client import tool_context7_query_docs
        return await tool_context7_query_docs(
            args.get("library_id", ""),
            args.get("query", ""),
            args.get("language"),
            args.get("version"),
            int(args.get("offset", 0)),
            int(args.get("max_chars", 4000)),
        )
    if tool_name == "manage_todo_list":
        return tool_manage_todo_list(
            items=args.get("items"),
            action=args.get("action", ""),
            item_id=args.get("id"),
            status=args.get("status", ""),
            note=args.get("note", ""),
            workspace_path=workspace_path or "",
        )
    if tool_name == "save_verified_skill":
        from app.tools.skill_memory import record_skill
        _tn = str(args.get("tool_name", "") or "general").strip()[:48]
        _cat = str(args.get("category", "") or "general").strip()[:48]
        _rec = str(args.get("recipe", "") or "").strip()[:300]
        _kw = str(args.get("keywords", "") or "").strip()[:200]
        if not _rec:
            return {"status": "error", "error": "recipe is required."}
        record_skill(tool_name=_tn, category=_cat, recipe=_rec, context_text=_kw, source="agent")
        return {"status": "saved", "tool_name": _tn, "category": _cat, "recipe": _rec}
    if tool_name == "memory_note":
        return tool_memory_note(
            args.get("action", ""),
            args.get("title", ""),
            args.get("content", ""),
            args.get("query", ""),
            args.get("tags", ""),
        )

    if not workspace_path:
        return {"error": "Tiada folder workspace dipilih. Sila pilih atau tampal laluan folder di bar atas dahulu."}

    ws = validate_workspace_dir(workspace_path)
    if tool_name == "list_dir":
        return tool_list_dir(ws, args.get("path", "."))
    if tool_name == "file_search":
        return tool_file_search(ws, args.get("pattern", "*"), args.get("sub_dir", "."))
    if tool_name == "read_file":
        return tool_read_file(ws, args.get("file_path", ""), int(args.get("start_line", 1)), int(args.get("end_line", 250)))
    if tool_name == "grep_search":
        return tool_grep_search(ws, args.get("query", ""), args.get("sub_dir", "."))
    if tool_name == "write_file":
        _rel_fp = str(args.get("file_path", "") or "")
        _new_cnt = args.get("content", "") or ""
        if _rel_fp.lower().endswith((".html", ".htm")) and isinstance(_new_cnt, str):
            _low_c = _new_cnt.lstrip().lower()
            _has_html_tag = any(t in _low_c for t in ("<!doctype", "<html", "<head", "<body", "<div", "<main", "<section"))
            _looks_css = _low_c.startswith(("/*", ":root", "body {", "body{", "@media", "@import", "* {"))
            if _looks_css and not _has_html_tag:
                return {
                    "error": (
                        f"BLOCKED: Refused to write CSS content into HTML file '{_rel_fp}'. "
                        "Write CSS into a .css file (e.g., style.css) and keep valid HTML markup in the .html file."
                    )
                }
        _prev_bytes = 0
        try:
            _cand = (ws / _rel_fp).resolve()
            if _cand.exists() and _cand.is_file():
                _prev_bytes = _cand.stat().st_size
        except Exception:
            _prev_bytes = 0
        _wres = tool_write_file(ws, _rel_fp, _new_cnt)
        if isinstance(_wres, dict) and _prev_bytes >= 500:
            _new_bytes = len(_new_cnt.encode("utf-8")) if isinstance(_new_cnt, str) else 0
            if _new_bytes < int(_prev_bytes * 0.30):
                _wres["shrink_warning"] = (
                    f"WARNING: {_rel_fp} shrank from {_prev_bytes} bytes to {_new_bytes} bytes (>70% smaller). "
                    "If you only wanted a partial edit, do NOT leave it truncated — write the full file content or use replace_in_file."
                )
        if isinstance(_wres, dict) and "error" not in _wres and _rel_fp.lower().endswith((".html", ".htm")) and isinstance(_new_cnt, str):
            try:
                _html_dir = (ws / _rel_fp).resolve().parent
                _missing_refs: List[str] = []
                for _m in re.finditer(r'(?:src|href)\s*=\s*["\']([^"\']+)["\']', _new_cnt, flags=re.IGNORECASE):
                    _ref = _m.group(1).strip().split("?", 1)[0].split("#", 1)[0]
                    if not _ref or _ref.startswith(("http://", "https://", "data:", "mailto:", "javascript:", "//")):
                        continue
                    _target = (_html_dir / _ref).resolve()
                    if not _target.exists():
                        _hint = ""
                        _bname = Path(_ref).name
                        if _bname:
                            _found = [str(p.relative_to(ws)) for p in ws.rglob(_bname) if p.is_file()][:2]
                            if _found:
                                _hint = f" (found at: {', '.join(_found)})"
                        _missing_refs.append(f"{_ref}{_hint}")
                if _missing_refs:
                    _wres["path_warning"] = (
                        f"WARNING: '{_rel_fp}' references local asset(s) not found relative to its folder: "
                        f"{'; '.join(_missing_refs[:5])}. Make sure the file exists at that exact relative path or fix src/href."
                    )
            except Exception:
                pass
        return _wres
    if tool_name == "replace_in_file":
        return tool_replace_in_file(ws, args.get("file_path", ""), args.get("old_text", ""), args.get("new_text", ""))
    if tool_name == "run_terminal":
        return tool_run_terminal(ws, args.get("command", ""), int(args.get("timeout_sec", 25)), read_only=read_only_terminal, shell_pref=shell_pref)
    if tool_name == "code_outline_and_check":
        return tool_code_outline_and_check(ws, args.get("file_path", ""))
    if tool_name == "inspect_workspace_image":
        return tool_inspect_workspace_image(ws, args.get("file_path", ""))
    if tool_name == "create_directory":
        return tool_create_directory(ws, args.get("dir_path", ""))
    if tool_name == "move_or_delete_file":
        return tool_move_or_delete_file(ws, args.get("action", ""), args.get("source_path", ""), args.get("dest_path", ""))
    if tool_name == "run_python_eval":
        return tool_run_python_eval(ws, args.get("code", ""), int(args.get("timeout_sec", 20)))
    if tool_name == "update_project_memory":
        return tool_update_project_memory(ws, args.get("rule_entry", ""), args.get("section", "Project Rules & Architecture"))
    if tool_name == "edit_lines":
        return tool_edit_lines(
            ws,
            args.get("file_path", ""),
            int(args.get("start_line", 1)),
            int(args.get("end_line", args.get("start_line", 1))),
            args.get("new_text", ""),
            args.get("mode", "replace"),
        )
    if tool_name == "read_document_markdown":
        return tool_read_document_markdown(
            ws,
            args.get("file_path", ""),
            int(args.get("offset", 0)),
            int(args.get("max_chars", 4000)),
        )

    return {"error": f"Pelaksanaan tidak disokong untuk {tool_name}"}
