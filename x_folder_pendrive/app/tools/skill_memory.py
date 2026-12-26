import hashlib
import re
import sqlite3
import time
from pathlib import Path
from typing import Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parents[2]
SKILLS_DIR = BASE_DIR / "skills"
SKILLS_DB_PATH = SKILLS_DIR / "skills.sqlite"

MAX_SKILLS = 200
MAX_UNUSED_DAYS = 60
MAX_RECIPE_CHARS = 260
MAX_PROMPT_HINT_CHARS = 420

_WORD_RE = re.compile(r"[a-zA-Z0-9_]{3,}")

STARTER_SKILLS = [
    (
        "replace_in_file",
        "replace_mismatch",
        "target text not found replace_in_file edit html css py",
        "Call read_file on the exact target file first, copy an exact 3-8 line block verbatim, then retry replace_in_file with a smaller unique target (or write_file if rewriting most of a short file).",
    ),
    (
        "write_file",
        "write_path_error",
        "write_file create file directory not found json error",
        "Verify the parent directory exists via list_dir or create_directory first. Keep write_file payloads compact and clean without unescaped quotes.",
    ),
    (
        "run_terminal",
        "terminal_syntax_or_exit",
        "run_terminal powershell pwsh bash exit code error syntax traceback",
        "Read the failing stderr or source file with read_file, fix the root bug first, then re-run a single clean verification command. Never claim success if returncode != 0.",
    ),
    (
        "fetch_webpage",
        "web_pagination_or_block",
        "web_search fetch_webpage truncated offset challenge_blocked docs",
        "Read long pages sequentially using offset/next_offset (4000 chars per step). If challenge_blocked appears, inform the user honestly or search another official doc/raw GitHub source.",
    ),
]


def _conn() -> sqlite3.Connection:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(SKILLS_DB_PATH), timeout=5.0)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    con.execute("PRAGMA synchronous=NORMAL;")
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS verified_skills (
            skill_key TEXT PRIMARY KEY,
            tool_name TEXT NOT NULL,
            category TEXT NOT NULL,
            keywords TEXT NOT NULL,
            recipe TEXT NOT NULL,
            source TEXT NOT NULL DEFAULT 'auto',
            success_count INTEGER NOT NULL DEFAULT 1,
            created_at REAL NOT NULL,
            last_used_at REAL NOT NULL
        )
        """
    )
    con.execute(
        "CREATE INDEX IF NOT EXISTS idx_skills_rank ON verified_skills (success_count DESC, last_used_at DESC)"
    )
    return con


def init_skill_db() -> None:
    now = time.time()
    con = _conn()
    try:
        for tool_name, category, keywords, recipe in STARTER_SKILLS:
            key = _make_key(tool_name, category, recipe)
            con.execute(
                """
                INSERT OR IGNORE INTO verified_skills
                    (skill_key, tool_name, category, keywords, recipe, source, success_count, created_at, last_used_at)
                VALUES (?, ?, ?, ?, ?, 'starter', 1, ?, ?)
                """,
                (key, tool_name, category, keywords, recipe[:MAX_RECIPE_CHARS], now, now),
            )
        con.commit()
    finally:
        con.close()


def _make_key(tool_name: str, category: str, recipe: str) -> str:
    raw = f"{tool_name.strip().lower()}|{category.strip().lower()}|{recipe.strip().lower()[:80]}"
    return hashlib.sha1(raw.encode("utf-8", errors="ignore")).hexdigest()[:16]


def _extract_keywords(text: str, max_words: int = 12) -> str:
    seen = []
    for tok in _WORD_RE.findall((text or "").lower()):
        if tok not in seen:
            seen.append(tok)
        if len(seen) >= max_words:
            break
    return " ".join(seen)


def _prune_if_needed(con: sqlite3.Connection) -> None:
    cutoff = time.time() - (MAX_UNUSED_DAYS * 86400)
    deleted = 0
    cur = con.execute(
        "DELETE FROM verified_skills WHERE source != 'starter' AND last_used_at < ? AND success_count <= 1",
        (cutoff,),
    )
    deleted += cur.rowcount or 0

    total = con.execute("SELECT COUNT(*) FROM verified_skills").fetchone()[0]
    if total > MAX_SKILLS:
        excess = total - MAX_SKILLS
        cur = con.execute(
            """
            DELETE FROM verified_skills
            WHERE skill_key IN (
                SELECT skill_key FROM verified_skills
                WHERE source != 'starter'
                ORDER BY success_count ASC, last_used_at ASC
                LIMIT ?
            )
            """,
            (excess,),
        )
        deleted += cur.rowcount or 0

    if deleted > 0:
        con.commit()
        try:
            con.execute("VACUUM")
        except sqlite3.Error:
            pass


def record_skill(
    tool_name: str,
    category: str,
    recipe: str,
    context_text: str = "",
    source: str = "auto",
) -> None:
    clean_tool = (tool_name or "").strip()[:48]
    clean_cat = (category or "general").strip()[:48]
    clean_recipe = " ".join((recipe or "").strip().split())[:MAX_RECIPE_CHARS]
    if not clean_tool or not clean_recipe:
        return

    keywords = _extract_keywords(f"{clean_tool} {clean_cat} {context_text}")
    skill_key = _make_key(clean_tool, clean_cat, clean_recipe)
    now = time.time()

    con = _conn()
    try:
        row = con.execute(
            "SELECT skill_key FROM verified_skills WHERE skill_key = ?",
            (skill_key,),
        ).fetchone()
        if row:
            con.execute(
                """
                UPDATE verified_skills
                SET success_count = success_count + 1,
                    last_used_at = ?
                WHERE skill_key = ?
                """,
                (now, skill_key),
            )
        else:
            con.execute(
                """
                INSERT INTO verified_skills
                    (skill_key, tool_name, category, keywords, recipe, source, success_count, created_at, last_used_at)
                VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?)
                """,
                (skill_key, clean_tool, clean_cat, keywords, clean_recipe, source[:16], now, now),
            )
        con.commit()
        _prune_if_needed(con)
    except sqlite3.Error:
        pass
    finally:
        con.close()


def get_relevant_skills(prompt_text: str, limit: int = 3) -> List[Dict[str, str]]:
    init_skill_db()
    tokens = set(_WORD_RE.findall((prompt_text or "").lower()))
    con = _conn()
    try:
        rows = con.execute(
            """
            SELECT skill_key, tool_name, category, keywords, recipe, success_count
            FROM verified_skills
            ORDER BY success_count DESC, last_used_at DESC
            LIMIT 60
            """
        ).fetchall()
        scored = []
        for r in rows:
            kw = set((r["keywords"] or "").split())
            overlap = len(tokens & kw)
            score = overlap * 3 + min(int(r["success_count"] or 1), 5)
            scored.append((score, overlap, r))
        scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
        chosen = [r for score, overlap, r in scored if overlap > 0][:limit]
        if not chosen:
            chosen = [r for _, _, r in scored[: min(2, limit)]]

        now = time.time()
        for r in chosen:
            con.execute(
                "UPDATE verified_skills SET last_used_at = ? WHERE skill_key = ?",
                (now, r["skill_key"]),
            )
        con.commit()
        return [
            {
                "tool": r["tool_name"],
                "category": r["category"],
                "recipe": r["recipe"],
                "uses": str(r["success_count"]),
            }
            for r in chosen
        ]
    except sqlite3.Error:
        return []
    finally:
        con.close()


def format_skill_hints(prompt_text: str, max_chars: int = MAX_PROMPT_HINT_CHARS) -> str:
    items = get_relevant_skills(prompt_text, limit=3)
    if not items:
        return ""
    lines = ["[VERIFIED TOOL RECIPES]"]
    total = len(lines[0])
    for it in items:
        line = f"- {it['tool']}: {it['recipe']}"
        if total + len(line) + 1 > max_chars:
            break
        lines.append(line)
        total += len(line) + 1
    return "\n".join(lines) if len(lines) > 1 else ""


def get_skill_stats() -> Dict[str, Optional[int]]:
    init_skill_db()
    con = _conn()
    try:
        total = con.execute("SELECT COUNT(*) FROM verified_skills").fetchone()[0]
        db_bytes = SKILLS_DB_PATH.stat().st_size if SKILLS_DB_PATH.exists() else 0
        return {"total_skills": int(total), "db_bytes": int(db_bytes), "max_skills": MAX_SKILLS}
    finally:
        con.close()
