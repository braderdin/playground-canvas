import csv
import html
import importlib
import io
import re
import sqlite3
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parents[2]
SKILLS_DIR = BASE_DIR / "skills"
NOTES_DB_PATH = SKILLS_DIR / "project_notes.sqlite"

MAX_STEP_CHARS = 4000
MAX_NOTES = 150
MAX_NOTE_CHARS = 500

_VALID_STATUS = {"pending", "in_progress", "done", "error"}
_PLACEHOLDER_RE = re.compile(
    r"(\.\.\.\s*\(?(full|rest|existing|unchanged|same|updated)|/\*\s*(rest|existing)|//\s*(rest|existing))",
    re.IGNORECASE,
)


def _safe_ws_path(ws: Path, rel_path: str) -> Path:
    ws_root = ws.resolve()
    target = (ws_root / (rel_path or "")).resolve()
    try:
        target.relative_to(ws_root)
    except ValueError:
        raise ValueError(f"Laluan di luar workspace tidak dibenarkan: {rel_path}")
    return target


def _snapshot_if_available(ws: Path, target: Path) -> None:
    try:
        from app.tools.staging import snapshot_before_mutation
        snapshot_before_mutation(ws, target)
    except Exception:
        pass


# 1. edit_lines (1-indexed inclusive, padan dengan nombor baris read_file)
def tool_edit_lines(
    ws: Path,
    file_path: str,
    start_line: int,
    end_line: int,
    new_text: str,
    mode: str = "replace",
) -> Dict[str, Any]:
    if not file_path:
        return {"error": "file_path diperlukan."}
    try:
        target = _safe_ws_path(ws, file_path)
    except ValueError as ve:
        return {"error": str(ve)}
    if not target.exists() or not target.is_file():
        return {"error": f"Fail tidak ditemui: {file_path}"}
    if start_line < 1:
        return {"error": "start_line mesti >= 1."}
    if _PLACEHOLDER_RE.search(new_text or ""):
        return {"error": "Teks placeholder malas dikesan. Sila hantar kod sebenar yang lengkap."}

    raw = target.read_text(encoding="utf-8", errors="replace")
    eol = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.splitlines(keepends=False)
    total = len(lines)
    new_lines = (new_text or "").splitlines()
    eff_mode = (mode or "replace").lower().strip()

    if eff_mode == "insert_before":
        idx = min(start_line - 1, total)
        updated = lines[:idx] + new_lines + lines[idx:]
        removed, added = 0, len(new_lines)
        focus_start = max(1, idx)
    elif eff_mode == "append":
        updated = lines + new_lines
        removed, added = 0, len(new_lines)
        focus_start = max(1, total)
    else:
        if end_line <= 0 and start_line >= 1:
            end_line = start_line
        if end_line < start_line or start_line > total:
            return {"error": f"Julat baris tidak sah ({start_line}-{end_line}) untuk fail {total} baris."}
        e_idx = min(end_line, total)
        updated = lines[: start_line - 1] + new_lines + lines[e_idx:]
        removed = e_idx - (start_line - 1)
        added = len(new_lines)
        focus_start = max(1, start_line - 1)

    _snapshot_if_available(ws, target)
    target.write_text(
        eol.join(updated) + (eol if raw.endswith(("\n", "\r\n")) else ""),
        encoding="utf-8",
    )

    preview_end = min(len(updated), focus_start + max(added, 3) + 1)
    preview = "\n".join(f"{i:04d}: {updated[i - 1]}" for i in range(focus_start, preview_end + 1))
    return {
        "status": "edited",
        "file": file_path,
        "mode": eff_mode,
        "lines_removed": removed,
        "lines_added": added,
        "total_lines": len(updated),
        "preview": preview,
    }


# 2. manage_todo_list (Enjin To-Do Pintar: maks 40, 5 aksi, audit fail & giliran retry)
_TODO_MAX_ITEMS = 40
_TODO_EXT_STATUS = {"pending", "in_progress", "done", "deferred", "error"}
_TODO_BOARDS: Dict[str, List[Dict[str, Any]]] = {}


def _todo_board_key(workspace_path: str = "") -> str:
    return (workspace_path or "").strip() or "__default__"


def _todo_summary(board: List[Dict[str, Any]], action: str) -> Dict[str, Any]:
    done = sum(1 for x in board if x["status"] == "done")
    deferred = sum(1 for x in board if x["status"] == "deferred")
    err = sum(1 for x in board if x["status"] == "error")
    pending = sum(1 for x in board if x["status"] == "pending")
    active = next((x["title"] for x in board if x["status"] == "in_progress"), None)
    extra = []
    if deferred:
        extra.append(f"{deferred} ditangguh")
    if err:
        extra.append(f"{err} ralat")
    prog = f"{done}/{len(board)} siap" + (f" ({', '.join(extra)})" if extra else "")
    return {
        "status": "updated",
        "action": action,
        "progress": prog,
        "pending_count": pending,
        "deferred_count": deferred,
        "error_count": err,
        "active_step": active,
        "items": board,
    }


def tool_manage_todo_list(
    items: Optional[List[Dict[str, Any]]] = None,
    action: str = "",
    item_id: Optional[int] = None,
    status: str = "",
    note: str = "",
    workspace_path: str = "",
) -> Dict[str, Any]:
    import re as _re
    key = _todo_board_key(workspace_path)
    board = _TODO_BOARDS.get(key, [])
    act = (action or "").lower().strip()
    if not act:
        act = "set" if items else ("update" if item_id is not None else "next")

    if act == "set":
        cleaned = []
        for idx, it in enumerate((items or [])[:_TODO_MAX_ITEMS], start=1):
            if not isinstance(it, dict):
                continue
            title = str(it.get("title", "")).strip()[:160]
            if not title:
                continue
            st = str(it.get("status", "pending")).lower().strip()
            if st not in _TODO_EXT_STATUS:
                st = "pending"
            it_note = str(it.get("note", "")).strip()[:200]
            cleaned.append({"id": int(it.get("id", idx)), "title": title, "status": st, "note": it_note})
        _TODO_BOARDS[key] = cleaned
        return _todo_summary(cleaned, "set")

    if act == "update":
        if not board:
            return {"status": "empty", "action": "update", "message": "Senarai To-Do kosong. Panggil action='set' dahulu.", "items": []}
        st = (status or "done").lower().strip()
        if st not in _TODO_EXT_STATUS:
            st = "pending"
        it_note = (note or "").strip()[:200]
        found = None
        for it in board:
            if item_id is not None and int(it["id"]) == int(item_id):
                found = it
                break
        if found is None and items and isinstance(items[0], dict):
            target_t = str(items[0].get("title", "")).lower().strip()
            found = next((x for x in board if target_t and target_t in x["title"].lower()), None)
        if found is None:
            return {"status": "not_found", "action": "update", "message": f"Langkah id={item_id} tidak ditemui.", "items": board}
        found["status"] = st
        if it_note:
            found["note"] = it_note
        _TODO_BOARDS[key] = board
        return _todo_summary(board, "update")

    if act == "next":
        nxt = next((x for x in board if x["status"] == "pending"), None)
        res = _todo_summary(board, "next")
        res["next_step"] = nxt
        if nxt is None:
            rem = [x for x in board if x["status"] in ("deferred", "error")]
            res["hint"] = (
                "Tiada langkah pending. Panggil action='retry_queue' untuk menyemak langkah ditangguh/ralat."
                if rem else "Semua langkah pending selesai. Panggil action='audit' sebelum menulis rumusan akhir."
            )
        return res

    if act == "retry_queue":
        rq = [x for x in board if x["status"] in ("deferred", "error")]
        res = _todo_summary(board, "retry_queue")
        res["retry_items"] = rq
        return res

    if act == "audit":
        res = _todo_summary(board, "audit")
        missing_files: List[str] = []
        tiny_files: List[str] = []
        if workspace_path:
            ws_p = Path(workspace_path)
            if ws_p.exists():
                seen = set()
                pat = _re.compile(r"([A-Za-z0-9_./-]+\.(?:html|css|js|py|json|md|txt))")
                for it in board:
                    for fp in pat.findall(it.get("title", "")):
                        if fp in seen:
                            continue
                        seen.add(fp)
                        cand = ws_p / fp
                        if not cand.exists():
                            missing_files.append(fp)
                        elif cand.is_file() and cand.stat().st_size == 0:
                            tiny_files.append(fp)
        res["missing_files"] = missing_files
        res["empty_files"] = tiny_files
        res["audit_ok"] = (
            res["pending_count"] == 0
            and res["deferred_count"] == 0
            and res["error_count"] == 0
            and not missing_files
            and not tiny_files
        )
        return res

    return _todo_summary(board, act or "status")


# 3. read_document_markdown (stdlib DOCX/XLSX/CSV + selectolax HTML + pypdf opsional)
def _docx_to_md(path: Path) -> str:
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    out = []
    for p in root.findall(".//w:p", ns):
        texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
        if texts:
            out.append("".join(texts).strip())
    return "\n\n".join(out)


def _xlsx_to_md(path: Path, max_rows: int = 80) -> str:
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        shared: List[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in sroot.findall("m:si", ns):
                shared.append("".join(t.text or "" for t in si.findall(".//m:t", ns)))
        sheet_names = sorted(
            n for n in zf.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")
        )
        if not sheet_names:
            return "(Tiada lembaran ditemui dalam fail .xlsx)"
        root = ET.fromstring(zf.read(sheet_names[0]))
        rows = []
        for r in root.findall(".//m:sheetData/m:row", ns)[:max_rows]:
            vals = []
            for c in r.findall("m:c", ns):
                t = c.attrib.get("t", "")
                v = c.find("m:v", ns)
                if v is None or v.text is None:
                    vals.append("")
                elif t == "s":
                    idx = int(v.text)
                    vals.append(shared[idx] if 0 <= idx < len(shared) else v.text)
                else:
                    vals.append(v.text)
            if any(vals):
                rows.append(vals)
        if not rows:
            return "(Lembaran kosong)"
        md = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join(["---"] * len(rows[0])) + " |"]
        for row in rows[1:]:
            row = row + [""] * (len(rows[0]) - len(row))
            md.append("| " + " | ".join(row[: len(rows[0])]) + " |")
        return "\n".join(md)


def _html_to_md(raw: str) -> str:
    try:
        from selectolax.lexbor import LexborHTMLParser
        tree = LexborHTMLParser(raw)
        for tag in tree.css("script, style, noscript"):
            tag.decompose()
        return "\n".join(line.strip() for line in tree.text(separator="\n").splitlines() if line.strip())
    except Exception:
        cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
        cleaned = re.sub(r"<[^>]+>", "\n", cleaned)
        return "\n".join(line.strip() for line in html.unescape(cleaned).splitlines() if line.strip())


def tool_read_document_markdown(
    ws: Path, file_path: str, offset: int = 0, max_chars: int = MAX_STEP_CHARS
) -> Dict[str, Any]:
    if not file_path:
        return {"error": "file_path diperlukan."}
    try:
        p = _safe_ws_path(ws, file_path)
    except ValueError as ve:
        return {"error": str(ve)}
    if not p.exists() or not p.is_file():
        return {"error": f"Fail tidak ditemui: {file_path}"}

    ext = p.suffix.lower()
    engine = "stdlib"
    try:
        if ext in (".html", ".htm"):
            text = _html_to_md(p.read_text(encoding="utf-8", errors="replace"))
            engine = "selectolax_lexbor"
        elif ext == ".docx":
            text = _docx_to_md(p)
            engine = "stdlib_zip_xml_docx"
        elif ext == ".xlsx":
            text = _xlsx_to_md(p)
            engine = "stdlib_zip_xml_xlsx"
        elif ext == ".csv":
            raw = p.read_text(encoding="utf-8", errors="replace")
            rows = list(csv.reader(io.StringIO(raw)))[:100]
            if rows:
                md = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join(["---"] * len(rows[0])) + " |"]
                md.extend("| " + " | ".join(r) + " |" for r in rows[1:])
                text = "\n".join(md)
            else:
                text = "(CSV kosong)"
        elif ext == ".pdf":
            try:
                pypdf = importlib.import_module("pypdf")
                reader = pypdf.PdfReader(str(p))
                text = "\n\n".join((pg.extract_text() or "").strip() for pg in reader.pages[:20])
                engine = "pypdf"
            except ImportError:
                return {"error": "Pustaka PDF (pypdf) belum dipasang dalam runtime pendrive ini."}
        else:
            text = p.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        return {"error": f"Gagal membaca {ext}: {exc}"}

    total = len(text)
    off = max(0, int(offset or 0))
    cap = min(max(500, int(max_chars or MAX_STEP_CHARS)), MAX_STEP_CHARS)
    chunk = text[off : off + cap]
    truncated = (off + cap) < total
    return {
        "file": file_path,
        "engine": engine,
        "total_chars": total,
        "offset": off,
        "truncated": truncated,
        "next_offset": off + cap if truncated else None,
        "content": chunk,
    }


# 4. memory_note (SQLite3 ringan, had 150 nota / 500 aksara)
def _note_conn() -> sqlite3.Connection:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(NOTES_DB_PATH), timeout=5.0)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS project_notes (
            note_key TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            tags TEXT NOT NULL DEFAULT '',
            updated_at REAL NOT NULL
        )
        """
    )
    return con


def tool_memory_note(
    action: str,
    title: str = "",
    content: str = "",
    query: str = "",
    tags: str = "",
) -> Dict[str, Any]:
    con = _note_conn()
    try:
        act = (action or "").lower().strip()
        now = time.time()
        if act == "save":
            t = (title or "").strip()[:80]
            c = (content or "").strip()[:MAX_NOTE_CHARS]
            if not t or not c:
                return {"error": "title dan content diperlukan untuk action=save."}
            key = re.sub(r"\s+", "_", t.lower())
            con.execute(
                """
                INSERT INTO project_notes (note_key, title, content, tags, updated_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(note_key) DO UPDATE SET
                    title=excluded.title, content=excluded.content,
                    tags=excluded.tags, updated_at=excluded.updated_at
                """,
                (key, t, c, (tags or "").strip()[:80], now),
            )
            con.execute(
                """
                DELETE FROM project_notes WHERE note_key IN (
                    SELECT note_key FROM project_notes ORDER BY updated_at DESC LIMIT -1 OFFSET ?
                )
                """,
                (MAX_NOTES,),
            )
            con.commit()
            return {"status": "saved", "title": t, "chars": len(c)}
        if act == "search":
            q = f"%{(query or title or '').strip().lower()}%"
            rows = con.execute(
                """
                SELECT title, content, tags FROM project_notes
                WHERE lower(title) LIKE ? OR lower(content) LIKE ? OR lower(tags) LIKE ?
                ORDER BY updated_at DESC LIMIT 8
                """,
                (q, q, q),
            ).fetchall()
            return {"status": "ok", "count": len(rows), "notes": [dict(r) for r in rows]}
        if act == "list":
            rows = con.execute(
                "SELECT title, tags, length(content) AS chars FROM project_notes ORDER BY updated_at DESC LIMIT 20"
            ).fetchall()
            return {"status": "ok", "count": len(rows), "notes": [dict(r) for r in rows]}
        if act == "delete":
            key = re.sub(r"\s+", "_", (title or "").strip().lower())
            cur = con.execute("DELETE FROM project_notes WHERE note_key = ?", (key,))
            con.commit()
            return {"status": "deleted" if cur.rowcount else "not_found", "title": title}
        return {"error": f"action tidak dikenali: {action}. Guna: save, search, list, delete."}
    except sqlite3.Error as exc:
        return {"error": f"Ralat SQLite memory_note: {exc}"}
    finally:
        con.close()
