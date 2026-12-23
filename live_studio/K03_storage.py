#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - LIVE STUDIO STORAGE SQLITE3 (K03)
# LOKASI: /home/braderdin/playground-canvas/live_studio/K03_storage.py
# DB    : /home/braderdin/playground-canvas/live_studio/data/K03_live_studio.db
# FUNGSI: Menyimpan rekod projek dibuka, sejarah chat AI (Ask/Plan/Act),
#         dan metadata snapshot/mampatan untuk Live Studio.
# ==============================================================================

from __future__ import annotations

import argparse
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

# [PENANDA FUNGSI: K03_01_KONFIGURASI_LALUAN_DB]
STUDIO_DIR = Path(__file__).resolve().parent
DATA_DIR = STUDIO_DIR / "data"
DEFAULT_DB_PATH = DATA_DIR / "K03_live_studio.db"


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


# [PENANDA FUNGSI: K03_02_KELAS_PENGURUS_SQLITE]
class StudioStorage:
    """Pengurus pangkalan data SQLite3 ringan untuk Live Studio."""

    def __init__(self, db_path: Path = DEFAULT_DB_PATH) -> None:
        self.db_path = Path(db_path)

    def _connect(self) -> sqlite3.Connection:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        return conn

    def init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    folder_rel TEXT NOT NULL UNIQUE,
                    entry_file TEXT NOT NULL DEFAULT 'index.html',
                    last_opened_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    project_folder TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    role TEXT NOT NULL,
                    model_code TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL,
                    meta_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS snapshots (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    project_folder TEXT NOT NULL,
                    file_name TEXT NOT NULL,
                    file_path TEXT NOT NULL,
                    img_format TEXT NOT NULL,
                    width_px INTEGER NOT NULL DEFAULT 0,
                    height_px INTEGER NOT NULL DEFAULT 0,
                    size_kb REAL NOT NULL DEFAULT 0.0,
                    annotated INTEGER NOT NULL DEFAULT 0,
                    note TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL
                );

                CREATE INDEX IF NOT EXISTS idx_messages_project
                    ON messages(project_folder, id);
                CREATE INDEX IF NOT EXISTS idx_snapshots_project
                    ON snapshots(project_folder, id);
                """
            )

    # [PENANDA FUNGSI: K03_03_OPERASI_PROJEK]
    def upsert_project(self, folder_rel: str, entry_file: str = "index.html") -> Dict[str, Any]:
        now = _utc_now()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO projects (folder_rel, entry_file, last_opened_at)
                VALUES (?, ?, ?)
                ON CONFLICT(folder_rel) DO UPDATE SET
                    entry_file = excluded.entry_file,
                    last_opened_at = excluded.last_opened_at
                """,
                (folder_rel, entry_file, now),
            )
        return {"folder_rel": folder_rel, "entry_file": entry_file, "last_opened_at": now}

    def list_projects(self, limit: int = 30) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT folder_rel, entry_file, last_opened_at FROM projects ORDER BY last_opened_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    # [PENANDA FUNGSI: K03_04_OPERASI_CHAT_DAN_SNAPSHOT]
    def add_message(
        self,
        *,
        project_folder: str,
        mode: str,
        role: str,
        content: str,
        model_code: str = "",
        meta: Optional[Dict[str, Any]] = None,
    ) -> int:
        now = _utc_now()
        meta_json = json.dumps(meta or {}, ensure_ascii=False)
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO messages (project_folder, mode, role, model_code, content, meta_json, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (project_folder, mode, role, model_code, content, meta_json, now),
            )
            return int(cur.lastrowid or 0)

    def get_messages(self, project_folder: str, limit: int = 50) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, project_folder, mode, role, model_code, content, meta_json, created_at
                FROM messages
                WHERE project_folder = ?
                ORDER BY id DESC LIMIT ?
                """,
                (project_folder, limit),
            ).fetchall()
        out: List[Dict[str, Any]] = []
        for r in reversed(rows):
            d = dict(r)
            try:
                d["meta"] = json.loads(d.pop("meta_json") or "{}")
            except Exception:
                d["meta"] = {}
            out.append(d)
        return out

    def clear_messages(self, project_folder: str) -> int:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM messages WHERE project_folder = ?", (project_folder,))
            return int(cur.rowcount or 0)

    def add_snapshot(
        self,
        *,
        project_folder: str,
        file_name: str,
        file_path: str,
        img_format: str,
        width_px: int,
        height_px: int,
        size_kb: float,
        annotated: bool = False,
        note: str = "",
    ) -> int:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO snapshots
                    (project_folder, file_name, file_path, img_format, width_px, height_px, size_kb, annotated, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    project_folder,
                    file_name,
                    file_path,
                    img_format.upper(),
                    int(width_px),
                    int(height_px),
                    round(float(size_kb), 2),
                    1 if annotated else 0,
                    note,
                    now,
                ),
            )
            return int(cur.lastrowid or 0)

    def list_snapshots(self, project_folder: str = "", limit: int = 40) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            if project_folder:
                rows = conn.execute(
                    """
                    SELECT * FROM snapshots WHERE project_folder = ?
                    ORDER BY id DESC LIMIT ?
                    """,
                    (project_folder, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM snapshots ORDER BY id DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [dict(r) for r in rows]

    def get_summary(self) -> Dict[str, Any]:
        exists = self.db_path.exists()
        counts = {"projects": 0, "messages": 0, "snapshots": 0}
        if exists:
            with self._connect() as conn:
                for tbl in counts:
                    row = conn.execute(f"SELECT COUNT(*) AS c FROM {tbl}").fetchone()
                    counts[tbl] = int(row["c"]) if row else 0
        return {
            "module": "K03_storage",
            "db_path": str(self.db_path),
            "db_exists": exists,
            "tables": ["projects", "messages", "snapshots"],
            "counts": counts,
        }


# [PENANDA FUNGSI: K03_05_CLI_DAN_UJIAN]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="K03: Pengurus SQLite3 Live Studio")
    parser.add_argument("--dry-run", action="store_true", help="Papar ringkasan skema tanpa menulis DB.")
    parser.add_argument("--init", action="store_true", help="Cipta/sahkan jadual SQLite3 K03_live_studio.db.")
    args = parser.parse_args()

    store = StudioStorage()
    if args.init:
        store.init_db()
    print(json.dumps(store.get_summary(), ensure_ascii=False, indent=2))
