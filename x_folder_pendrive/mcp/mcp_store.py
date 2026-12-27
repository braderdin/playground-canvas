import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, List

MCP_DIR = Path(__file__).resolve().parent
MCP_DB_PATH = MCP_DIR / "mcp_config.sqlite"
MAX_DB_BYTES = 10 * 1024 * 1024  # Had keras 10 MB

DEFAULT_SERVERS = [
    (
        "context7",
        "Context7 (Live Library Docs)",
        "https://mcp.context7.com/mcp",
        "Dokumentasi rasmi & contoh kod versi terkini (FastAPI, Next.js, Tailwind, Python, dll.). Boleh guna tanpa API key atau tambah key percuma untuk had lebih tinggi.",
        0,
        "",
    ),
]

DEFAULT_APPROVE_PREFS: Dict[str, bool] = {
    "read_files": True,
    "edit_files": False,
    "execute_commands": False,
    "fetch_web": True,
    "use_mcp": False,
}


def _conn() -> sqlite3.Connection:
    MCP_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(MCP_DB_PATH), timeout=5.0)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS mcp_servers (
            server_id TEXT PRIMARY KEY,
            display_name TEXT NOT NULL,
            url TEXT NOT NULL,
            description TEXT NOT NULL DEFAULT '',
            enabled INTEGER NOT NULL DEFAULT 0,
            api_key TEXT NOT NULL DEFAULT '',
            updated_at REAL NOT NULL
        )
        """
    )
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS ui_prefs (
            pref_key TEXT PRIMARY KEY,
            pref_val INTEGER NOT NULL,
            updated_at REAL NOT NULL
        )
        """
    )
    return con


def init_mcp_db() -> None:
    now = time.time()
    con = _conn()
    try:
        for sid, name, url, desc, enabled, api_key in DEFAULT_SERVERS:
            con.execute(
                """
                INSERT OR IGNORE INTO mcp_servers
                    (server_id, display_name, url, description, enabled, api_key, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (sid, name, url, desc, enabled, api_key, now),
            )
        for k, v in DEFAULT_APPROVE_PREFS.items():
            con.execute(
                "INSERT OR IGNORE INTO ui_prefs (pref_key, pref_val, updated_at) VALUES (?, ?, ?)",
                (k, 1 if v else 0, now),
            )
        con.commit()
    finally:
        con.close()


def get_mcp_servers(mask_key: bool = True) -> List[Dict[str, Any]]:
    init_mcp_db()
    con = _conn()
    try:
        rows = con.execute(
            "SELECT server_id, display_name, url, description, enabled, api_key, updated_at FROM mcp_servers ORDER BY server_id"
        ).fetchall()
        out: List[Dict[str, Any]] = []
        for r in rows:
            raw_key = str(r["api_key"] or "")
            item: Dict[str, Any] = {
                "server_id": r["server_id"],
                "display_name": r["display_name"],
                "url": r["url"],
                "description": r["description"],
                "enabled": bool(r["enabled"]),
                "has_api_key": bool(raw_key),
                "api_key_masked": (f"{raw_key[:4]}...{raw_key[-4:]}" if len(raw_key) > 8 else ("****" if raw_key else "")),
            }
            if not mask_key:
                item["api_key"] = raw_key
            out.append(item)
        return out
    finally:
        con.close()


def get_server_raw(server_id: str) -> Dict[str, Any]:
    init_mcp_db()
    con = _conn()
    try:
        row = con.execute(
            "SELECT server_id, display_name, url, enabled, api_key FROM mcp_servers WHERE server_id = ?",
            (server_id,),
        ).fetchone()
        if not row:
            return {}
        return {
            "server_id": row["server_id"],
            "display_name": row["display_name"],
            "url": row["url"],
            "enabled": bool(row["enabled"]),
            "api_key": str(row["api_key"] or ""),
        }
    finally:
        con.close()


def is_server_enabled(server_id: str) -> bool:
    srv = get_server_raw(server_id)
    return bool(srv.get("enabled", False))


def save_mcp_server(server_id: str, enabled: bool, api_key: str | None = None) -> Dict[str, Any]:
    init_mcp_db()
    now = time.time()
    con = _conn()
    try:
        if api_key is None:
            con.execute(
                "UPDATE mcp_servers SET enabled = ?, updated_at = ? WHERE server_id = ?",
                (1 if enabled else 0, now, server_id),
            )
        else:
            con.execute(
                "UPDATE mcp_servers SET enabled = ?, api_key = ?, updated_at = ? WHERE server_id = ?",
                (1 if enabled else 0, api_key.strip()[:256], now, server_id),
            )
        con.commit()
        enforce_db_size_limit(con)
    finally:
        con.close()
    return get_server_raw(server_id)


def get_approve_prefs() -> Dict[str, bool]:
    init_mcp_db()
    con = _conn()
    try:
        rows = con.execute("SELECT pref_key, pref_val FROM ui_prefs").fetchall()
        prefs = dict(DEFAULT_APPROVE_PREFS)
        for r in rows:
            if r["pref_key"] in prefs:
                prefs[r["pref_key"]] = bool(r["pref_val"])
        return prefs
    finally:
        con.close()


def save_approve_prefs(prefs: Dict[str, Any]) -> Dict[str, bool]:
    init_mcp_db()
    now = time.time()
    con = _conn()
    try:
        for k in DEFAULT_APPROVE_PREFS:
            if k in prefs:
                con.execute(
                    """
                    INSERT INTO ui_prefs (pref_key, pref_val, updated_at)
                    VALUES (?, ?, ?)
                    ON CONFLICT(pref_key) DO UPDATE SET pref_val=excluded.pref_val, updated_at=excluded.updated_at
                    """,
                    (k, 1 if bool(prefs[k]) else 0, now),
                )
        con.commit()
    finally:
        con.close()
    return get_approve_prefs()


def enforce_db_size_limit(con: sqlite3.Connection) -> None:
    """Pastikan mcp_config.sqlite tidak melebihi 10 MB; padam rekod paling lama jika melebihi."""
    try:
        if not MCP_DB_PATH.exists() or MCP_DB_PATH.stat().st_size <= MAX_DB_BYTES:
            return
        # Padam rekod bukan-asas paling lama dahulu
        con.execute(
            """
            DELETE FROM mcp_servers
            WHERE server_id != 'context7'
              AND server_id IN (
                  SELECT server_id FROM mcp_servers
                  WHERE server_id != 'context7'
                  ORDER BY updated_at ASC LIMIT 20
              )
            """
        )
        con.commit()
        con.execute("VACUUM")
    except sqlite3.Error:
        pass


def get_mcp_db_bytes() -> int:
    init_mcp_db()
    return int(MCP_DB_PATH.stat().st_size) if MCP_DB_PATH.exists() else 0
