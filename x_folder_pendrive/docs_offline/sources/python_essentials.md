# Python 3 Rujukan Pantas & Amalan Terbaik
## Struktur Data & Fungsi Asas
- `list`, `dict`, `set`, `tuple`: Gunakan `dict` atau `set` untuk carian `O(1)`.
- `pathlib.Path`: Gunakan `Path("folder") / "fail.txt"` untuk keserasian merentas Windows dan Linux/WSL tanpa isu pemisah laluan.
- `sqlite3`: Gunakan `with sqlite3.connect("data.db") as conn:` supaya transaksi di-commit secara automatik dan selamat daripada kunci fail.

## Pengendalian Ralat & Asyncio
- Sentiasa tangkap pengecualian khusus (`ValueError`, `FileNotFoundError`, `OSError`) berbanding `except Exception:` kosong.
- Untuk pelayan FastAPI, elakkan operasi menyekat (*blocking I/O*) lama di dalam `async def`; gunakan `httpx.AsyncClient` untuk panggilan rangkaian tak segerak.
