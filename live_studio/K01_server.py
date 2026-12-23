#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - LIVE STUDIO SERVER UTAMA (K01)
# LOKASI: /home/braderdin/playground-canvas/live_studio/K01_server.py
# UI    : /home/braderdin/playground-canvas/live_studio/web_ui/
# FUNGSI: Melayan antaramuka 3-panel Live Studio, pratonton iframe folder
#         projek, API snapshot/compress (K04), SQLite (K03), dan chat AI (K02).
# ==============================================================================

from __future__ import annotations

import argparse
import json
import mimetypes
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import parse_qs, unquote, urlparse

# [PENANDA FUNGSI: K01_01_KONFIGURASI_DAN_IMPORT]
STUDIO_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = STUDIO_DIR.parent
WEB_UI_DIR = STUDIO_DIR / "web_ui"

if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from K02_model_router import list_models, run_chat_request
from K03_storage import StudioStorage
from K04_image_tools import TEMP_DIR, save_and_compress_snapshot

IGNORED_ROOT_DIRS = {
    ".git",
    ".github",
    ".vscode",
    "__pycache__",
    "venv",
    "node_modules",
    "core",
    "live_studio",
    "temp",
    "x-hf-space",
}
ALLOWED_FILE_EXTS = {
    ".html", ".htm", ".css", ".js", ".mjs", ".json",
    ".py", ".md", ".txt", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif",
}

STORE = StudioStorage()
PROJECTS_JSON = STUDIO_DIR / "data" / "K01_projects.json"


# [PENANDA FUNGSI: K01_02_UTILITI_PROJEK_DAN_KESELAMATAN]
def _load_external_projects() -> Dict[str, str]:
    if not PROJECTS_JSON.exists():
        return {}
    try:
        raw = json.loads(PROJECTS_JSON.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            return {str(k): str(v) for k, v in raw.items() if k and v}
    except Exception:
        pass
    return {}


def _save_external_projects(mapping: Dict[str, str]) -> None:
    PROJECTS_JSON.parent.mkdir(parents=True, exist_ok=True)
    PROJECTS_JSON.write_text(json.dumps(mapping, indent=2, ensure_ascii=False), encoding="utf-8")


def _list_project_folders() -> List[str]:
    names = set()
    for item in PROJECT_ROOT.iterdir():
        if not item.is_dir():
            continue
        if item.name.startswith(".") or item.name in IGNORED_ROOT_DIRS:
            continue
        names.add(item.name)
    for name, raw_path in _load_external_projects().items():
        if Path(raw_path).is_dir():
            names.add(name)
    return sorted(names, key=lambda s: s.lower())


def _safe_project_path(project_name: str, rel_file: str = "") -> Path | None:
    if not project_name or "/" in project_name or "\\" in project_name or ".." in project_name:
        return None
    ext_map = _load_external_projects()
    if project_name in ext_map:
        proj_dir = Path(ext_map[project_name]).resolve()
        if not proj_dir.is_dir():
            return None
    else:
        proj_dir = (PROJECT_ROOT / project_name).resolve()
        if not proj_dir.is_dir() or proj_dir.parent != PROJECT_ROOT.resolve():
            return None
    if not rel_file:
        return proj_dir
    target = (proj_dir / rel_file).resolve()
    try:
        target.relative_to(proj_dir)
    except ValueError:
        return None
    return target


def _list_project_files(project_name: str) -> List[str]:
    proj_dir = _safe_project_path(project_name)
    if proj_dir is None:
        return []
    out: List[str] = []
    for p in sorted(proj_dir.rglob("*")):
        if not p.is_file():
            continue
        if any(part.startswith(".") or part in ("node_modules", "__pycache__", "venv") for part in p.relative_to(proj_dir).parts):
            continue
        if p.suffix.lower() in ALLOWED_FILE_EXTS:
            out.append(p.relative_to(proj_dir).as_posix())
    return out[:400]


# [PENANDA FUNGSI: K01_03_HANDLER_HTTP_DAN_API]
class LiveStudioHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        # Elak log spam untuk setiap fail statik
        return

    def _send_json(self, payload: Dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, file_path: Path) -> None:
        if not file_path.is_file():
            self.send_error(404, "Fail tidak ditemui")
            return
        mime, _ = mimetypes.guess_type(str(file_path))
        if not mime:
            mime = "application/octet-stream"
        data = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = unquote(parsed.path)
        qs = parse_qs(parsed.query)

        if path in ("/", "/index.html"):
            return self._send_file(WEB_UI_DIR / "index.html")

        if path.startswith("/web_ui/"):
            rel = path[len("/web_ui/"):]
            target = (WEB_UI_DIR / rel).resolve()
            try:
                target.relative_to(WEB_UI_DIR.resolve())
            except ValueError:
                return self.send_error(403, "Dilarang")
            return self._send_file(target)

        if path.startswith("/preview/"):
            parts = path[len("/preview/"):].split("/", 1)
            project_name = parts[0]
            rel_file = parts[1] if len(parts) > 1 and parts[1] else "index.html"
            target = _safe_project_path(project_name, rel_file)
            if target is None:
                return self.send_error(403, "Laluan projek tidak sah")
            return self._send_file(target)

        if path == "/api/projects":
            return self._send_json({"ok": True, "projects": _list_project_folders()})

        if path == "/api/models":
            return self._send_json({"ok": True, "models": list_models()})

        if path == "/api/files":
            proj = (qs.get("project") or [""])[0]
            files = _list_project_files(proj)
            if proj and _safe_project_path(proj):
                entry = "index.html" if "index.html" in files else (next((f for f in files if f.endswith(".html")), ""))
                STORE.upsert_project(proj, entry)
            return self._send_json({"ok": True, "project": proj, "files": files})

        if path == "/api/file":
            proj = (qs.get("project") or [""])[0]
            rel_path = (qs.get("path") or [""])[0]
            proj_dir = _safe_project_path(proj)
            if proj_dir is None:
                return self._send_json({"ok": False, "error": "Projek tidak sah"}, status=404)
            from K05_agent_tools import tool_read_file

            return self._send_json(tool_read_file(proj_dir, rel_path, start_line=1, end_line=800))

        if path == "/api/messages":
            proj = (qs.get("project") or [""])[0]
            return self._send_json({"ok": True, "messages": STORE.get_messages(proj, limit=80)})

        if path == "/api/snapshots":
            proj = (qs.get("project") or [""])[0]
            return self._send_json({"ok": True, "snapshots": STORE.list_snapshots(proj, limit=40)})

        return self.send_error(404, "Endpoint tidak ditemui")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        try:
            body = self._read_json_body()
        except Exception as exc:
            return self._send_json({"ok": False, "error": f"JSON tidak sah: {exc}"}, status=400)

        if path == "/api/projects/add":
            raw_path = str(body.get("path") or "").strip().strip('"').strip("'")
            if not raw_path:
                return self._send_json({"ok": False, "error": "Laluan folder kosong"}, status=400)
            folder = Path(raw_path).expanduser().resolve()
            if not folder.is_dir():
                return self._send_json({"ok": False, "error": f"Folder tidak ditemui: {folder}"}, status=404)
            proj_name = str(body.get("name") or folder.name).strip()
            if not proj_name or "/" in proj_name or "\\" in proj_name or ".." in proj_name:
                return self._send_json({"ok": False, "error": "Nama projek tidak sah"}, status=400)
            ext_map = _load_external_projects()
            ext_map[proj_name] = str(folder)
            _save_external_projects(ext_map)
            return self._send_json({
                "ok": True,
                "project": proj_name,
                "path": str(folder),
                "projects": _list_project_folders(),
            })

        if path == "/api/snapshot":
            try:
                proj = str(body.get("project") or "canvas")
                res = save_and_compress_snapshot(
                    image_data=str(body.get("image_data") or ""),
                    project_name=proj,
                    img_format=str(body.get("img_format") or "PNG"),
                    max_dim=int(body.get("max_dim") or 512),
                    webp_quality=int(body.get("webp_quality") or 82),
                    annotated=bool(body.get("annotated", False)),
                    out_dir=TEMP_DIR,
                )
                STORE.add_snapshot(
                    project_folder=proj,
                    file_name=res["file_name"],
                    file_path=res["file_path"],
                    img_format=res["img_format"],
                    width_px=res["width_px"],
                    height_px=res["height_px"],
                    size_kb=res["size_kb"],
                    annotated=res["annotated"],
                )
                return self._send_json(res)
            except Exception as exc:
                return self._send_json({"ok": False, "error": str(exc)}, status=400)

        if path == "/api/chat":
            proj = str(body.get("project") or "global")
            mode = str(body.get("mode") or "ask").lower()
            model_code = str(body.get("model_code") or "F02").upper()
            prompt = str(body.get("prompt") or "").strip()
            thinking = bool(body.get("thinking", False))
            image_path = body.get("image_path")
            try:
                max_tokens = max(200, min(10000, int(body.get("max_tokens") or 2000)))
            except (TypeError, ValueError):
                max_tokens = 2000
            try:
                max_steps = max(5, min(20, int(body.get("max_steps") or 6)))
            except (TypeError, ValueError):
                max_steps = 6

            if not prompt:
                return self._send_json({"ok": False, "error": "Prompt kosong."}, status=400)

            STORE.add_message(
                project_folder=proj,
                mode=mode,
                role="user",
                model_code=model_code,
                content=prompt,
                meta={"image_path": image_path} if image_path else {},
            )

            files_preview = _list_project_files(proj)
            ctx_text = f"Folder: {proj}\nFiles ({len(files_preview)}): {', '.join(files_preview[:30])}" if files_preview else ""
            proj_dir = _safe_project_path(proj)
            res = run_chat_request(
                mode=mode,
                model_code=model_code,
                prompt=prompt,
                context_text=ctx_text,
                image_path=image_path,
                project_name=proj,
                project_dir=proj_dir,
                max_tokens=max_tokens,
                max_steps=max_steps,
                thinking=thinking,
            )

            STORE.add_message(
                project_folder=proj,
                mode=mode,
                role="assistant",
                model_code=model_code,
                content=res["text"] if res.get("ok") else f"RALAT: {res.get('error')}",
                meta={
                    "elapsed_ms": res.get("elapsed_ms", 0.0),
                    "ok": res.get("ok", False),
                    "steps_used": res.get("steps_used", 0),
                    "changed_files": res.get("changed_files", []),
                    "trace": res.get("trace", []),
                },
            )
            return self._send_json(res)

        if path == "/api/messages/clear":
            proj = str(body.get("project") or "")
            deleted = STORE.clear_messages(proj) if proj else 0
            return self._send_json({"ok": True, "deleted": deleted})

        return self.send_error(404, "Endpoint tidak ditemui")


# [PENANDA FUNGSI: K01_04_PELANCAR_SERVER_DAN_CLI]
def get_summary() -> Dict[str, Any]:
    return {
        "module": "K01_server",
        "project_root": str(PROJECT_ROOT),
        "web_ui_dir": str(WEB_UI_DIR),
        "web_ui_ready": (WEB_UI_DIR / "index.html").exists(),
        "projects_detected": _list_project_folders(),
        "storage": STORE.get_summary(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="K01: Pelayan Utama Live Studio")
    parser.add_argument("--host", default="127.0.0.1", help="Alamat host (lalai: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Port pelayan (lalai: 8765)")
    parser.add_argument("--no-browser", action="store_true", help="Jangan buka pelayar automatik.")
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan konfigurasi tanpa mula server.")
    args = parser.parse_args()

    STORE.init_db()
    if args.dry_run:
        print(json.dumps(get_summary(), ensure_ascii=False, indent=2))
        return

    url = f"http://{args.host}:{args.port}"
    server = ThreadingHTTPServer((args.host, args.port), LiveStudioHandler)
    print(f"\n[LIVE STUDIO] Berjalan di: {url}")
    print(f"[LIVE STUDIO] Projek ditemui: {_list_project_folders()}")
    print("[LIVE STUDIO] Tekan Ctrl+C untuk berhenti.\n", flush=True)

    if not args.no_browser:
        try:
            webbrowser.open(url)
        except Exception:
            pass

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[LIVE STUDIO] Dihentikan dengan selamat.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
