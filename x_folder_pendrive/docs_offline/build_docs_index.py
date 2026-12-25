"""
Pengindeks Dokumentasi Luar Talian (SQLite FTS5) — AI Pocket Lab
Letakkan sebarang fail rujukan .md atau .txt (sehingga ~200MB) di dalam folder:
  docs_offline/sources/
Kemudian jalankan skrip ini untuk membina semula docs_offline/docs_index.sqlite.
"""
import re
import sqlite3
from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent
SOURCES_DIR = DOCS_DIR / "sources"
DB_PATH = DOCS_DIR / "docs_index.sqlite"
CHUNK_SIZE = 3200


def split_markdown_chunks(text: str, max_len: int = CHUNK_SIZE) -> list[tuple[str, str]]:
    sections = re.split(r"(?=^#{1,2}\s+)", text, flags=re.MULTILINE)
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
                    if cut > start + int(max_len * 0.6):
                        end = cut
                chunks.append((f"{first_line} (Bhg {part})", sec[start:end].strip()))
                start = end
                part += 1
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
        conn.execute(
            """
            CREATE VIRTUAL TABLE docs_fts USING fts5(
                category,
                title,
                source_path,
                content,
                tokenize='porter unicode61'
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
    size_kb = round(DB_PATH.stat().st_size / 1024, 1)
    print(f"[OK] Indeks FTS5 siap: {len(files)} fail -> {total_chunks} rekod ({size_kb} KB) di {DB_PATH}")


if __name__ == "__main__":
    build_index()
