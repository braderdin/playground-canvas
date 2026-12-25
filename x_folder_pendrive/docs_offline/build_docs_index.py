"""
Pengindeks Dokumentasi Luar Talian (SQLite FTS5) — AI Pocket Lab (V4)
Dioptimumkan untuk model 4B-14B: potongan ~1800 aksara (~400-500 token) mengikut tajuk # / ## / ###
serta detail=column untuk mengecilkan saiz pangkalan data tanpa menjejaskan skor BM25.
"""
import re
import sqlite3
from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent
SOURCES_DIR = DOCS_DIR / "sources"
DB_PATH = DOCS_DIR / "docs_index.sqlite"
CHUNK_SIZE = 1800


def split_markdown_chunks(text: str, max_len: int = CHUNK_SIZE) -> list[tuple[str, str]]:
    sections = re.split(r"(?=^#{1,3}\s+)", text, flags=re.MULTILINE)
    chunks: list[tuple[str, str]] = []
    for sec in sections:
        sec = sec.strip()
        if not sec:
            continue
        first_line = sec.splitlines()[0].lstrip("#").strip()[:120] or "Nota Rujukan"
        if len(sec) <= max_len:
            chunks.append((first_line, sec))
        else:
            start = 0
            part = 1
            while start < len(sec):
                end = min(len(sec), start + max_len)
                if end < len(sec):
                    cut = max(sec.rfind("\n\n", start, end), sec.rfind("\n", start, end))
                    if cut > start + int(max_len * 0.55):
                        end = cut
                piece = sec[start:end].strip()
                if piece:
                    chunks.append((f"{first_line} (Bhg {part})", piece))
                    part += 1
                start = end
    return chunks


def build_index() -> None:
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    tmp_db = DOCS_DIR / "docs_index.sqlite.tmp"
    if tmp_db.exists():
        tmp_db.unlink()

    files = sorted(
        p for p in SOURCES_DIR.rglob("*")
        if p.is_file() and p.suffix.lower() in (".md", ".txt", ".rst")
    )

    total_chunks = 0
    with sqlite3.connect(tmp_db) as conn:
        conn.execute("PRAGMA journal_mode=DELETE;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute(
            """
            CREATE VIRTUAL TABLE docs_fts USING fts5(
                category,
                title,
                source_path,
                content,
                tokenize='porter unicode61',
                detail=column
            )
            """
        )
        for fp in files:
            rel = str(fp.relative_to(SOURCES_DIR))
            category = fp.parent.name if fp.parent != SOURCES_DIR else "General"
            raw = fp.read_text(encoding="utf-8", errors="ignore")
            for title, chunk in split_markdown_chunks(raw):
                conn.execute(
                    "INSERT INTO docs_fts (category, title, source_path, content) VALUES (?, ?, ?, ?)",
                    (category, title, rel, chunk),
                )
                total_chunks += 1
        conn.commit()

    if DB_PATH.exists():
        DB_PATH.unlink()
    tmp_db.replace(DB_PATH)
    size_mb = round(DB_PATH.stat().st_size / (1024 * 1024), 2)
    print(f"[OK] Indeks FTS5 V4 siap: {len(files)} fail -> {total_chunks} rekod ({size_mb} MB) di {DB_PATH}")


if __name__ == "__main__":
    build_index()
