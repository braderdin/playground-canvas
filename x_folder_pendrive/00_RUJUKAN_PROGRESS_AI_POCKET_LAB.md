# Dokumentasi Kemajuan & Talaan Teknikal: AI Pocket Lab (64GB USB Offline Ecosystem)

> **Nota Penting:** Fail Markdown ini disimpan di `/home/braderdin/playground-canvas/x_folder_pendrive/00_RUJUKAN_PROGRESS_AI_POCKET_LAB.md` khusus sebagai rujukan pembangunan (untuk pemilik projek & sesi Gemini akan datang). **Jangan salin fail ini atau folder `.txt-archive/` ke dalam pendrive sebenar.**

---

## 1. Gambaran Keseluruhan & Falsafah Seni Bina

* **Tujuan Utama:** Membina makmal AI mudah alih luar talian (*zero-install*, *plug-and-play*) di atas pendrive **64 GB (format `exFAT`)** yang boleh dijalankan terus pada pelbagai komputer **Windows (10/11)** dan **Linux (x86_64)** merentasi pemproses **Intel (i3, i5, i7, i9)** serta **AMD Ryzen**, sama ada mempunyai GPU diskret (NVIDIA GTX/RTX, AMD Radeon) mahupun grafik terbina asas (Intel UHD/Iris).
* **Ekosistem Kendiri (*Self-Contained*):** Semua *runtime* Python, pustaka luar talian, binari enjin `llama-server`, dan antaramuka WebUI bergantung pada laluan relatif (*relative paths*).
* **Pemisahan Fail Semasa Penyalinan ke Pendrive:**
  * **Salin ke Root Pendrive:** `START_WINDOWS.bat`, `START_LINUX.sh`, `runtime/`, `engines/`, `app/`, `logs_db/` (kosongkan log ujian dahulu), dan folder `models/` (diisi dengan sub-folder model GGUF).
  * **Kekal di PC WSL Sahaja:** `00_RUJUKAN_PROGRESS_AI_POCKET_LAB.md` dan `.txt-archive/`.

---

## 2. Struktur Direktori Semasa (`x_folder_pendrive`)

    /home/braderdin/playground-canvas/x_folder_pendrive/
    ├── 00_RUJUKAN_PROGRESS_AI_POCKET_LAB.md   # [RUJUKAN SAHAJA - JANGAN COPY KE USB]
    ├── START_WINDOWS.bat                      # Pelancar satu klik Windows (buka CMD + browser)
    ├── START_LINUX.sh                         # Pelancar satu klik Linux (buka terminal + browser)
    ├── runtime/
    │   ├── python_win/                        # Python 3.12.8 Embeddable x64 + site-packages offline
    │   └── python_linux/                      # Python 3.12.16 Standalone x86_64 + site-packages offline
    ├── engines/
    │   ├── win_vulkan/                        # llama.cpp b13710 (llama-server.exe + ggml-vulkan + CPU AVX2)
    │   └── linux_vulkan/                      # llama.cpp b13710 (llama-server + .so tanpa symlink untuk exFAT)
    ├── app/
    │   ├── security_gate.py                   # Kunci siri fizikal USB + kata laluan + penyulitan GGUF
    │   ├── server.py                          # FastAPI Orchestrator + Auto-HW + KV Cache + FIFO Queue 20
    │   ├── presets.json                       # Profil RAM (8-32GB) & Template Preset Parameter
    │   └── webui/
    │       ├── index.html                     # Antaramuka 3-panel luar talian
    │       ├── style.css                      # Tema gelap responsif tanpa bergantung pada CDN luar
    │       └── app.js                         # Logik Vanilla JS + HTML5 Canvas PNG Lossless VLM
    ├── models/                                # [Fallback ke /home/braderdin/X-HF-model-gguf semasa ujian WSL]
    └── logs_db/
        ├── pocket_history.sqlite              # Log teks, penanda aras & profil per model (auto-purge 14 hari)
        └── llama_server.log                   # Log diagnostik proses enjin semasa

---

## 3. Log Kemajuan Setiap Komponen & Talaan yang Telah Dibuat

### A. Runtime Mudah Alih & Enjin Inferens (`Langkah 1`)
* **Python Rentas-OS:**
  * Windows: Python `3.12.8` Embeddable (`python312._pth` dikonfigurasi untuk memuatkan `Lib\site-packages`).
  * Linux: Python `3.12.16` Standalone (`python-build-standalone`).
  * Pustaka luar talian terpasang di kedua-duanya: `fastapi`, `uvicorn`, `psutil`, `httpx`, `cryptography`, `python-multipart`.
* **Enjin `llama.cpp` Binaan `b13710`:**
  * Menyokong seni bina **Gemma 4**, **Multi-Token Prediction (`--spec-type draft-mtp`)**, dan **Multimodal Vision (`--mmproj`)**.
  * **Talaan Keserasian `exFAT`:** Semua pautan simbolik (`symlink`) `.so` dan `.so.1` di dalam `engines/linux_vulkan/` telah ditukar kepada salinan fail sebenar supaya tidak rosak apabila disalin ke sistem fail `exFAT` pendrive.

### B. Mekanisma Keselamatan & Perlindungan Kod/Model (`Langkah 2` — `app/security_gate.py`)
* **Pengesanan Siri Fizikal Cip USB:**
  * Windows: Menggunakan `Get-Partition` -> `Get-Disk` (`BusType == "USB"`, `SerialNumber` kilang).
  * Linux: Membaca `/sys/block/<dev>/device/serial` atau `udevadm` (`ID_SERIAL_SHORT`).
  * Mod Ujian WSL: Menyokong pemboleh ubah `DEV_TEST_SERIAL` atau `SKIP_USB_LOCK=1` semasa pembangunan supaya fail model asal di `/home/braderdin/X-HF-model-gguf` tidak dikunci secara tidak sengaja.
* **Aliran Pengaktifan Kali Pertama (*First-Run Binding*):**
  * Apabila dijalankan buat kali pertama di pendrive baharu (tiada `logs_db/pocket_license.lic`), pengguna mencipta kata laluan.
  * Kunci kriptografi diterbitkan melalui **PBKDF2-HMAC-SHA256 (310,000 lelaran)** daripada gabungan `Siri Fizikal Cip USB + Kata Laluan`.
  * **4,096 bait pertama (*header*)** setiap fail `.gguf` dalam `models/` disulitkan dengan penanda `AIGATE01`.
* **Perlindungan Semasa Operasi:**
  * Jika pendrive diklon ke pendrive lain atau disalin ke cakera keras biasa, nombor siri tidak sepadan dan akses disekat serta-merta.
  * Semasa model dimuatkan oleh `server.py`, pengepala GGUF dinyahsulit secara sementara dan **dikunci semula secara automatik (`relock_active_files`)** apabila model dihentikan atau pelayan ditutup.

### C. Teras Orkestrator & Talaan Perkakasan (`Langkah 3` & Naik Taraf — `app/server.py` & `app/presets.json`)
* **Pengesanan Perkakasan Pintar (`detect_compute_hardware`):**
  * Mengesan jumlah RAM (GB), kelajuan RAM (MHz), bilangan teras fizikal vs *threads* logik CPU, serta membezakan **GPU diskret (NVIDIA GTX/RTX, Radeon RX, Intel Arc)** berbanding **grafik terbina (Intel UHD/Iris)**.
  * **Komputer Kawan (Intel UHD / Tiada GPU Diskret):** Mengunci mod CPU AVX2 selamat (`-ngl 0`), menyelaraskan `threads` mengikut teras fizikal supaya komputer tidak *lag*, dan mematikan MTP secara lalai pada mesin 8 GB RAM.
  * **Komputer Spesifikasi Tinggi (GPU GTX/RTX atau RAM 4000–6000+ MHz):** Meningkatkan peruntukan `threads`, mengaktifkan `-ngl 99`, `--no-mmap`, `-fa on`, saiz kelompok token lebih besar (`-b 1024 -ub 512`), dan menghidupkan `MTP Drafter`.
  * **Profil RAM Boleh Laras:** `8 GB`, `12 GB`, `16 GB`, `24 GB`, dan `32 GB` kekal boleh ditukar secara manual melalui WebUI.
* **Pengurusan Model Tunggal (`-np 1`), KV Cache & `llm_reset`:**
  * Hanya **1 model aktif** per sesi; menukar model akan mematikan proses lama dan membebaskan RAM dahulu.
  * **KV Cache Lalai (`--cache-reuse 256` & `--slots`):** Mengekalkan konteks sedia ada supaya pusingan sembang berikutnya pantas.
  * **Fungsi `llm_reset` (`/api/llm_reset`):** Mengosongkan sejarah perbualan, menghantar `POST /slots/0?action=erase` ke `llama-server`, dan memaksa `cache_prompt: False` pada permintaan berikutnya supaya tugasan baharu bersih sepenuhnya tanpa perlu memuatkan semula fail model.
* **Gelung Beratur FIFO (`Parallel = 1`, `Queue 2–20`):**
  * Menggunakan `asyncio.Queue(maxsize=20)` dengan satu *worker* bersiri (`parallel = 1`) supaya beberapa tugasan atau gambar boleh dihantar berturut-turut tanpa memenuhi RAM.
* **Talaan Khusus Model Pertama (`unsloth/gemma-4-E2B-it-qat-GGUF`):**
  * Pengimbas model (`discover_models`) dikonfigurasi untuk **hanya membaca model di dalam sub-folder khusus** (mengabaikan fail longgar di root).
  * Fail model aktif: `gemma-4-E2B-it-qat-UD-Q4_K_XL.gguf` (2.44 GB) + `mmproj-F16.gguf` (940 MB) + `MTP/mtp-gemma-4-E2B-it-Q4_0.gguf` (56.5 MB).
  * Pematuhan templat Gemma 4: menghantar `chat_template_kwargs: {"enable_thinking": ...}`, mengekstrak `reasoning_content` serta blok `<|channel>thought...<channel|>`, membuang blok berfikir daripada sejarah *multi-turn*, dan menyusun **semua gambar sebelum teks**.
* **Template Preset Parameter + Simpanan Terasing Per Model:**
  * **Sampling Asal (Default):** `Temp 1.0`, `Top P 0.95`, `Top K 64`, `RP 1.05`, `PP 0.0`, `Thinking ON`.
  * **Ketepatan & OCR:** `Temp 0.20`, `Top P 0.80`, `Top K 20`, `RP 1.05`, `PP 0.0`, `Thinking ON`.
  * **Koding & Logik:** `Temp 0.15`, `Top P 0.85`, `Top K 25`, `RP 1.03`, `PP 0.0`, `Thinking ON`.
  * **Kreatif & Santai:** `Temp 0.85`, `Top P 0.95`, `Top K 64`, `RP 1.08`, `PP 0.15`, `Thinking OFF`.
  * Butang **Simpan Model** menyimpan konfigurasi perkakasan dan parameter khusus bagi setiap ID model ke dalam jadual `model_configs` SQLite supaya model baharu (seperti Qwen 3.5-4B nanti) mempunyai profil berasingan.
* **Pangkalan Data SQLite3 (`logs_db/pocket_history.sqlite`) dengan Kawalan Anti-Bengkak:**
  * Menyimpan 3 jadual ringan: `chat_logs` (teks sahaja, **sifar Base64 gambar**), `benchmark_logs` (rekod `tok/s` merentasi spesifikasi CPU/GPU hos), dan `model_configs`.
  * **Auto-Purge 14 Hari + Had 500 Rekod + `VACUUM`:** Berjalan secara automatik setiap kali pelayan bermula (dan boleh dipicu melalui `/api/db/purge`) supaya saiz fail `.db` kekal kecil (sekitar puluhan KB hingga beberapa MB).

### D. WebUI & Pemprosesan VLM (`Langkah 4` & Naik Taraf — `app/webui/*`)
* **Pemprosesan Gambar HTML5 Canvas (Tanpa Pustaka Tambahan):**
  * Semua gambar muat naik (had maksimum **5 gambar per hantaran**) ditukar terus di dalam pelayar kepada **PNG *lossless* (`quality = 1.0`)**.
  * Resolusi sisi terpanjang dilaras secara automatik kepada **512px (Default Seimbang)** atau **384px (Mod Laju)** sebelum dihantar ke pelayan.

---

## 4. Keputusan Ujian & Penanda Aras Semasa (WSL2)

* **Perkakasan Ujian:** Intel Core i5-10400 (4C / 8T), 13.65 GB RAM, NVIDIA GeForce GTX 1650 SUPER (4096 MiB).
* **Prestasi Gemma 4 E2B QAT (`UD-Q4_K_XL` + `MTP Q4_0` + `mmproj-F16`):**
  * Sembang Teks (`no_thinking`): **14.77 – 15.11 tok/s**
  * Penaakulan (`thinking` + MTP): **21.59 – 23.74 tok/s**
  * Analisis Gambar VLM (bacaan papan tanda aksara Thai + penerangan objek): **14.36 tok/s**
  * Pengesahan Modul Keselamatan: Aktivasi kata laluan + kunci pengepala GGUF berjaya; simulasi klon siri USB disekat; nyahsulit pada siri asal sepadan.

---

## 5. Pelan Langkah Seterusnya (Belum Dilaksanakan)

1. **Ujian WebUI Terkini:** Jalankan `SKIP_USB_LOCK=1 ./START_LINUX.sh` dan uji butang *preset* parameter, muat naik berbilang gambar PNG 512px/384px (sehingga 5 keping), dan butang `Simpan Model`.
2. **Penambahan Model Kedua (`Qwen 3.5-4B`):** Susun `Qwen3.5-4B-Q4_K_M.gguf` dan `mmproj-F16.gguf` ke dalam sub-folder khusus di `/home/braderdin/X-HF-model-gguf/` dan simpan profil persampelan terasingnya dalam WebUI.
3. **Sandaran Enjin CPU Tulen untuk Linux Minimal:** Tambah folder `engines/linux_cpu` (~15 MB) sebagai *fallback* automatik jika pendrive dijalankan pada distro Linux yang tidak mempunyai pemacu `libvulkan.so.1`.
4. **Kompilasi Modul Keselamatan (`.pyd` & `.so`):** Kompil `app/security_gate.py` menggunakan Cython kepada binari natif Windows (`.pyd`) dan Linux (`.so`) supaya logik semakan siri USB tidak boleh diubah suai melalui teks biasa.
5. **Penerapan ke Pendrive Fizikal 64 GB (`exFAT`):** Salin keseluruhan isi `x_folder_pendrive` (kecuali fail `.md` rujukan) berserta folder `models/` ke root pendrive 64 GB, jalankan pengaktifan kata laluan kali pertama, dan uji pada PC Windows serta Linux sebenar.
=================================================================================================================


# 00 RUJUKAN PROGRESS — AI POCKET LAB (DOKUMEN INDUK)

> **Tarikh Kemas Kini:** 2027-01-03  
> **Lokasi Sumber (WSL2):** `/home/braderdin/playground-canvas/x_folder_pendrive`  
> **Lokasi Pendrive (USB):** `F:\AI_Pocket_Lab` (mount `/mnt/f` melalui `drvfs`)  
> **Cache Model HF (WSL2):** `/home/braderdin/X-HF-model-gguf/`  
> **Prinsip Produk:** **Offline-First (8 Model GGUF Tempatan) + Pilihan Cloud-Hybrid Ikonik (`PocketCore-X1`, 0 MB VRAM) melalui Cloudflare Worker — TIADA `HF_TOKEN` atau API key awan di dalam pendrive.**  
> **Enjin Universal:** Direka untuk pelbagai PC/laptop generasi lama & baharu (bukan dikunci pada satu PC sahaja).

---

## 1. Perkakasan Ujian & Tindanan Teknologi
- **PC Ujian:** Intel Core i5-10400 (6C/12T), 24 GB RAM (2666 MHz), NVIDIA GeForce GTX 1650 SUPER (**4.0 GB VRAM**).
- **Enjin Inferens:** `llama-server` (`1.2.0-dev build 13710, commit 5090ef288`), Vulkan (`engines/win_vulkan`, `engines/linux_vulkan`).
- **Tindanan Web/API:** Python 3.12 (`x_folder_pendrive/runtime/python_linux/python/bin/python3` & `runtime/python_win`), FastAPI, Uvicorn (`http://127.0.0.1:18080`), HTTPX, `curl-cffi`, `ddgs`, `selectolax`, `beautifulsoup4`, SQLite FTS5 (`docs_offline/docs_index.sqlite`), PowerShell 7 Portable (`pwsh.exe`), Bash (Linux), HTML/CSS/Vanilla JS (**tiada TypeScript**).

---

## 2. Peraturan Keras Pembangunan & Segerak
1. **Tiada kod tanpa pengesahan** (perbincangan/pelan = penjelasan sahaja).
2. **Tampalan tepat bersasar sahaja** (semak baris dahulu, guna `assert` padanan).
3. **Konfigurasi 100% terasing per model — 4 folder 1-to-1** (`model_presets/`, `prompt_templates/`, `tool_parsers/`, `model_servers/server_<model_stem>.py`).
4. **Tiada fail `.bak` atau klon tidak diminta.**
5. **Had saiz pangkalan data:** `skills.sqlite` (200 baris), `project_notes.sqlite` (150 nota), `custom_prompts.sqlite` (10 templat), `mcp_config.sqlite` (10 MB), `docs_index.sqlite` (300 MB had keras).
6. **Semakan wajib sebelum segerak:** `py_compile` (Python), `node --check` (JS), `json.tool` (JSON), kemudian salin menggunakan **`cp -f` + pengesahan `sha256sum`** (elak ralat `mkstemp Operation not permitted` oleh `rsync -av` di atas `drvfs`) dan akhiri dengan `sync && sudo umount /mnt/f`. **JANGAN** timpa `F:\AI_Pocket_Lab\skills\skills.sqlite` dengan salinan WSL2 (pendrive menyimpan 8 rekod hidup vs 4 rekod *starter* di WSL2).
7. **Jangan ulang `git push`** dan **jangan cetak kunci rahsia** daripada `.env.local`.

---

## 3. Senarai 9 Pemacu Model Aktif (8 GGUF Tempatan + 1 Cloud-Hybrid) & Penanda Aras Sebenar
*(Semua diuji pada GTX 1650 SUPER 4.0 GB VRAM)*

| # | Model (`.gguf`) | Saiz + Aset | Jenis MTP | Penanda Aras Disahkan | Status / Peranan |
|---|---|---|---|---|---|
| 1 | `gemma-4-E2B-it-qat-UD-Q4_K_XL` | 2499 MB + 940 MB `mmproj` + 56.5 MB `mtp` | External | **64.11 tok/s** cerpen DBP (puncak **106.97 tok/s** JSON) | **Juara Kualiti & Laju (10/10 BM)** |
| 2 | `Qwen3.5-4B-Q4_K_M` | 2614 MB + 641.3 MB `mmproj` | None (bebas `mmproj`) | **42.86 tok/s** ASK (`ctx=16384`, `q8_0` KV, `ngl=99`), **42.02–42.78 tok/s** PLAN (4/4 tools), **41.44 tok/s** ACT (`pwsh.exe`), **19.72 tok/s** VLM/OCR 3 imej (`ngl=25`, **100% tepat**) | **Juara Baharu OCR, Ejen & Koding 4B (8 Preset)** |
| 3 | `Qwen3.5-2B-UD-Q4_K_XL` | 1277.7 MB + 637.3 MB `mmproj` | None | **83.6 tok/s** ASK (selepas tampalan Jinja; sedikit ulangan ayat) | Pantas & ringan untuk GPU kecil |
| 4 | `Qwen3.5-4B-UD-Q4_K_XL-MTP` | 2852.1 MB + 641.3 MB `mmproj` | Built-in | 7.48–8.55 tok/s di 4 GB VRAM (`h_nextn` fallback) | Disimpan khas untuk GPU **6 GB+** |
| 5 | `Qwen3.5-0.8B-UD-Q4_K_XL-MTP` | 546.4 MB + 195.5 MB `mmproj` | Built-in | 60.85 tok/s (gelung ulangan pada teks panjang) | Eksperimen / tugas amat ringkas |
| 6 | `Qwen2.5-Coder-1.5B-Instruct-Q4_K_M` | 940.4 MB | None | Teks/Kod sahaja (tanpa `<think>`) | Koding pantas laptop lama |
| 7 | `Qwen2.5-Coder-3B-Instruct-Q4_K_M` | 1840.5 MB | None | Teks/Kod sahaja (tanpa `<think>`) | Koding seimbang |
| 8 | `Qwen2.5-Coder-7B-Instruct-Q4_K_M` | 4466.1 MB | None | Teks/Kod sahaja (tanpa `<think>`) | Untuk GPU 6–8 GB+ / RAM besar |
| 9 | **`PocketCore-X1`** *(Cloud-Hybrid)* | **0 MB VRAM** (HF Space `braderdin007/mini-engine`) | Cloud (`model`/`mtp`/`full`) | **44.59 tok/s** ASK (Gradio), **33.94 tok/s** ASK (SSE strim), **24.17 tok/s** PLAN (`web_search`+`fetch_webpage`), **58.62 tok/s** Worker | **Flagship Ikonik PC Lama (Tab Khas)** |

---

## 4. Peta Fail & Tampalan Penting Enjin (Selesai & Disahkan)

### `app/server.py`
- **Pengesanan perkakasan universal (`detect_compute_hardware()`, ~313):** Sokong VRAM 64-bit Windows (`qwMemorySize`), Linux AMD Radeon sysfs, `os.nice(10)`, nama GPU bersih (tiada pendua `"NVIDIA NVIDIA"`).
- **Penemuan model dinamik (`discover_models()`, ~475–525):** Mengesan automatik `has_vision`, `has_mtp`, `has_builtin_mtp`, `mtp_type` (`external` | `builtin` | `none`) tanpa sebarang *hardcode* model.
- **Mekanisme Pintar KV Cache + Anggaran VRAM Pra-Muat (~645–730):**
  - Had keselamatan: **70%** bagi `VRAM < 3000 MB`, **90%** bagi `VRAM >= 3000 MB` (termasuk mod manual).
  - Pemilihan KV Cache (`-fa on -ctk <type> -ctv <type>`):
    - `VRAM < 3000 MB` / CPU sahaja → dikunci selamat **`q8_0`**.
    - `VRAM 3000–5999 MB` (auto) → `q8_0` bagi `ctx <= 4096`, automatik **`q4_0`** bagi `ctx >= 8192`.
    - `VRAM >= 6000 MB` (auto) → **`q8_0`**.
    - Mod manual UI (`kv_cache_type`: `"auto" | "q8_0" | "q4_0"`) dihormati jika `VRAM >= 3000 MB`.
  - Kiraan `free_for_weights_mb`: `max_vram_budget - kv_est_mb - mtp_est_mb - mmproj_est_mb - vulkan_overhead_mb` (`+150 MB` tambahan untuk `qwen3.5-4b` akibat Gated DeltaNet & vocab 248k). Menghasilkan `recommended_ngl` berperingkat (contoh: `ngl=25` apabila `mmproj` aktif pada 4 GB VRAM).
  - Lapisan dianggar (`est_layers`): `32` (`qwen3.5-4b`), `24` (`qwen3.5-0.8b`), `28` (`>= 3.8 GB`), `36` (lain-lain).
- **Normalisasi mesej sistem Jinja (~1151–1180):** Menggabungkan semua mesej `role == "system"` ke indeks `0` sebelum dihantar ke `/v1/chat/completions` — menamatkan ralat HTTP 500 `System message must be at the beginning.` pada keluarga Qwen3.5.
- **API `load_model` (`~1590`, `~1758`):** Menerima parameter `kv_cache_type`.

### `app/webui/index.html` & `app/webui/app.js`
- **Badge `[SAFETY-CAP]` (`#safetyCapBadge`):** Amaran kuning apabila had keselamatan aktif.
- **Dropdown KV Cache (`#kvCacheWrap` / `#kvCacheSelect`):** `Auto (Pintar)` / `Q8 (Tepat)` / `Q4 (Jimat)`. Disembunyikan hanya jika `has_gpu === false` atau `vram_mb < 3000`.
- **MTP vs Vision isolation (`isBuiltinMtpModel()`):** Untuk model `builtin` MTP sahaja (dengan popup `confirm()` apabila gambar dijatuhkan). Model `none` (`Qwen3.5-4B-Q4_K_M`) dan `external` (`Gemma 4 E2B`) bebas mengaktifkan `mmproj`.
- **Sync `effective_ngl`:** Kemas kini nilai `#nglInput` kepada nilai selamat sebenar yang dipulangkan pelayan.

### Konfigurasi Terasing `Qwen3.5-4B-Q4_K_M`
- `model_presets/Qwen3.5-4B-Q4_K_M.json`: `supports_mtp: false`, `mtp_type: "none"`, **8 preset** (4 rasmi README + 4 suhu rendah OCR/koding: `Asal Think (1.0)`, `WebDev Think (0.6)`, `No-Think (0.7)`, `Penaakulan (1.0)`, `Koding Ketat (0.1)`, `Koding Pantas (0.2)`, `OCR Tepat (0.0)`, `OCR Analisis (0.2)`).
- `prompt_templates/Qwen3.5-4B-Q4_K_M.txt`: Bebas tag literal `<think>` (menggunakan *"inside your thinking block"* seperti `Gemma 4 E2B`).
- `tool_parsers/Qwen3.5-4B-Q4_K_M.py`: Salinan terasing daripada parser Qwen3.5.

### Modul Teras & Naik Taraf Sesi 2026-12-29 / 2026-12-30 (Selesai & Disahkan)
- **Inventori Rasmi *Tools* (`app/tools/registry.py`) — Selaras 100% merentas `server.py` & 9 `prompt_templates/*.txt`:**
  - `ASK`: **`0`** *tools*
  - `PLAN`: **`14` terbina dalam (`16` dengan MCP Context7)** — termasuk `fetch_webpage`, `manage_todo_list`, `save_verified_skill`, `code_outline_and_check`, `inspect_workspace_image`, `read_document_markdown`, `memory_note`.
  - `ACT`: **`21` terbina dalam (`23` dengan MCP Context7)** — tambahan `write_file`, `replace_in_file`, `edit_lines`, `create_directory`, `move_or_delete_file`, `run_python_eval`, `update_project_memory`.
- **Anti-Beku `Qwen3.5-2B` (4-Lapisan Terasing):**
  - `model_presets/Qwen3.5-2B-UD-Q4_K_XL.json`: `"max_output_tokens_cap": 8192` (terasing untuk `Qwen3.5-2B` sahaja; menghalang peluncur UI `32768` mengatasi had model).
  - `app/server.py`: *Streaming JSON Watchdog* (`16,000` aksara untuk `tool_calls`, `18,000` aksara untuk `<tool_call>` mentah), tangkapan ralat SSE, penunjuk kemajuan aksara langsung (`[Menjana hujah alat: ... — N aksara...]`), serta 3 pembilang pemulihan berasingan (`json_recovery_count` maks 2, `auto_continue_count` maks 3, `failure_recovery_count` maks 2).
- **Penapis Protokol Anti-HTTP 400 (`_sanitized_msgs` dalam `app/server.py`):**
  - Menghalang ralat `Cannot continue an assistant message that contains tool calls.` selepas tugasan `STOPPED`, `auto-trim`, atau `native_calls` tidak sepadan — tanpa mengganggu preset/prompt mana-mana model.
  - Turut dilindungi guard Jinja *auto-trim* (melindungi mesej `role == "user"` terakhir bagi mengelak HTTP 500 `No user query found in messages.`).
- **Pemisahan Bersih `Senarai To-Do (Plan)` ↔ `Tools Calling` (`server.py`, `app.js`, `index.html`):**
  - `task.todo_items` hanya diisi daripada tugasan sebenar `PLAN` / `manage_todo_list` (5 status: `[✓]`, `[~]`, `[!]`, `[x]`, `[ ]`).
  - `Tools Calling` kekal sebagai log teknikal padat bagi setiap panggilan alat; label gelangsar kedua dikemas kini kepada **`Tools / Task`**.
  - Live `PLAN` → `ACT`: **`To-Do Waiting List`** (`#btnTodoWaitlist` / `#todoWaitPanel`, maks 40, `localStorage`), `manage_todo_list` pintar (5 tindakan: `set`, `update`, `next`, `retry_queue`, `audit`), dan `Shrink Guard` pada `write_file`.
- **UI & Kemudahan Pembangun (`index.html`, `style.css`, `app.js`, `terminal_tool.py`):**
  - Susun atur ruang sembang luas (`258px / 245px` + butang lipat `◀`/`▶`, `.msg` 98%, *scrollbar* gelap `6px`), susunan 4 kotak hidup (`.term-console` → `.thought-box.is-live` → `.todo-box` → `.live-tools-box`).
  - Modal **`Terminal`** PowerShell 7 baharu (`#btnOpenTerminal`, `#userTerminalModal`, `POST /api/terminal/run`, had `2,000` baris, sejarah `↑`/`↓`).
  - Debug prompt latar belakang boleh lipat (`[[DEBUG_BG_PROMPT_START]]...[[DEBUG_BG_PROMPT_END]]` termasuk `max_tok=<eff>`).
- **Memori Kemahiran (`skills/skills.sqlite`):**
  - Alat `save_verified_skill` + `record_skill` automatik + suntikan `format_skill_hints` (100% *offline*, dikongsi semua model).
  - **Disahkan hidup di `F:\AI_Pocket_Lab\skills\skills.sqlite` dengan 8 rekod** (4 `starter` + 4 `auto`).
- **Penanda Aras Terkini (`Qwen3.5-2B` & `gemma-4-E2B`):**
  - `Qwen3.5-2B-UD-Q4_K_XL`: `PLAN` `DONE` **`70.06 tok/s`** (`job_98bf92d6`) terus selepas 2 tugasan `STOPPED` tanpa HTTP 400; `ACT` (`job_ef5fddd0`) menulis `index.html` (6.6 KB), `bilik.html` (10.9 KB), `aktiviti.html` dengan status strim langsung & pemisahan `To-Do (15)` kemas.
  - `gemma-4-E2B-it-qat-UD-Q4_K_XL`: `PLAN` **`71.13–77.37 tok/s`**, `ACT` **`52.47–68.92 tok/s`**.
- **Modul Teras Sedia Ada (Kekal Aktif):**
  - `docs_offline/docs_index.sqlite` (**1.73 MB**, 724 chunks, SQLite FTS5) + alat `search_offline_docs`.
  - Context7 MCP (`mcp_config.sqlite`), Silent staging UI (`app/tools/staging.py`, `#stagingModal`), `custom_prompts.sqlite`.

---

### Naik Taraf Sesi 2027-01-02 / 2027-01-03 (Selesai & Disahkan)
- **Pemisahan 4-Folder 1-to-1 (`model_servers/`):**
  - `app/server.py` dipecah menjadi teras agnostik model + `model_servers/server_base.py`, `__init__.py` (pemuat `importlib` dinamik dengan cache `mtime`), dan **9 pemacu terasing** (`8 GGUF` + `server_PocketCore-X1.py`).
  - Research Gate diasingkan eksklusif ke `server_gemma-4-E2B-it-qat-UD-Q4_K_XL.py` sahaja. Pylance **0 Problems**, `WIN PENDRIVE IMPORT: PASS`.
- **Baiki Pepijat Teras & `Qwen3.5-2B`:**
  - `app/tools/web_tool.py`: Baiki ralat SQLite FTS5 `detail!=full` pada `search_offline_docs` (buang `_` daripada regex token + tapis kata kunci `AND/OR/NOT/NEAR`).
  - `model_servers/server_Qwen3.5-2B-UD-Q4_K_XL.py`: Pemulihan jawapan kosong 1-shot (`force_disable_thinking=True`), hentikan gelung `memory_note` (`fail_streak >= 2`), dan tambah disiplin PLAN.
  - `server_base.py`: Cangkuk `build_mode_tool_guidance()` / `augment_tool_error()` menyuntik mod aktif (`ASK`/`PLAN`/`ACT`) + senarai alat sah apabila model tersalah guna alat.
- **Flagship Cloud-Hybrid `PocketCore-X1` (Tab Khas, Bukan Dropdown GGUF):**
  - **4 Fail Terasing:** `model_servers/server_PocketCore-X1.py` (kunci dalaman ditanam secara XOR terpecah, `User-Agent: PocketCore-X1-Client/1.0`, baca `logs_db/pocket_license.lic` secara **READ-ONLY** -> `X-Pocket-Lic` 24-hex), `model_presets/PocketCore-X1.json` (6 preset format `dict` dengan `thinking_mode`), `prompt_templates/PocketCore-X1.txt` (4 templat penuh: `LLM_GENERAL`, `LLM_CODING_AGENT`, `VLM_OCR_EXTRACT`, `VLM_SCENE_DETAIL`), `tool_parsers/PocketCore-X1.py`.
  - **Antaramuka (`index.html`, `style.css`, `app.js`):** Penukar 2-Tab di atas Panel 1 (`💾 USB Offline` | `⚡ PocketCore-X1`), kad `0 MB VRAM` tanpa paparan nombor lesen (`🛡️ Sambungan Disulitkan • Enjin Awan Rasmi`), mod prestasi `Seimbang (QAT)` / `Turbo (MTP)` / `VLM Full`, serta cadangan pintar untuk PC spek rendah (`<= 9 GB RAM` / tiada GPU).
  - **Cloudflare Worker (`https://pocketcore-x1-gate.braderdinstudio.workers.dev/`):** 1 Worker dikongsi merentas semua pendrive tanpa daftar ID satu-satu. Hanya **2 Secret wajib** (`HF_TOKEN`, `POCKETCORE_APP_SECRET`) + opsyenal `REVOKED_LIC_IDS` sebagai *kill-switch*. Keselamatan `HMAC-SHA256` + *anti-replay* 60s + *zero-copy SSE passthrough* (~0.5–1.5 ms CPU per permintaan; 0 ms CPU semasa menunggu I/O). Semua 4 serangan luar disekat (`404` / `401`).
  - **Penstriman SSE Masa Nyata (HF Space `braderdin007/mini-engine` commit `33aae520`):** Folder terasing `pocketcore_proxy/` (`POST /v1/pocketcore/chat/completions`) meminjam slot `GEMMA4_POOL_MANAGER` (`max_concurrent=3`, `max_queue=40`) dengan `release_worker` dalam `finally:`. Dilalukan melalui Worker `POST /v1/stream/chat` ke `build_cloud_stream_request()` dalam `server_PocketCore-X1.py`.
  - **Pengesahan Langsung:** `WIN PENDRIVE STREAM CHECK: PASS | signed = True`, `POCKETCORE-X1 USB LICENSE: USB_LICENSE_VERIFIED`, `Proses Berfikir (Langsung)` mengalir huruf demi huruf, **ASK** `33.94 tok/s` (`job_4299ea2a`), **PLAN** `24.17 tok/s` (`job_caf6da47`, `web_search` + `fetch_webpage`).
  - **Nota Prestasi MTP vs No-MTP:** `Turbo (MTP)` paling laju untuk koding/`ACT`/JSON/tool calling pada *temperature* rendah (`0.1–0.4`); `Seimbang (No-MTP)` lebih stabil untuk penulisan kreatif/*temperature* tinggi (`0.7–1.0`) atau beban ramai pengguna serentak.

---

## 5. Pelan Seterusnya (Roadmap)
1. **MCP Kedua (Dalam Talian):** Tambah **DeepWiki MCP** sebagai pasangan kepada Context7 untuk rujukan seni bina & kod repositori GitHub secara langsung.
2. **Peningkatan *Offline* Jangka Panjang:** Indeks kod AST menggunakan **Tree-sitter** supaya pemahaman kod pelbagai bahasa lebih tepat tanpa internet.
3. **4 Jurang Keselamatan Komersial (`app/security_gate.py` — Ditangguh):** (1) asingkan *keygen* supaya tidak boleh *self-activate* jika `pocket_license.lic` dipadam, (2) tutup pintasan `hardware_tag` kosong, (3) sahkan semula `binding_proof` ketika pelancaran semula, (4) ketatkan semakan `is_usb` Linux & buang `WSL-DEV-SANDBOX-001` pada binaan produksi.
4. **Kompilasi akhir & perlindungan USB:** Nuitka `.pyd`/`.so` (**tiada `.exe`**) ke atas semua kod Python & fail projek — **kecuali** 4 folder (`runtime/`, `models/`, `docs_offline/sources/`, `engines/`) serta fail data unik per-pendrive (`logs_db/pocket_license.lic`, `skills/skills.sqlite`).
5. **Pilihan lanjutan:** Penilaian semula model simpanan (`Qwen3.5-4B-MTP` / `Qwen3.5-0.8B-MTP`), ujian model `<= 7B` baharu, dan pakej ringan `pypdf` (~300 KB).

<!-- BENCHMARK_MTP_FINAL_20270103 -->
## Penanda Aras Akhir MTP `PocketCore-X1` (`draft_n_max`: 4 → 6 → 8 → 12 → 16)

- **Tarikh Ujian:** 2027-01-03 (melalui Cloudflare Worker `pocketcore-x1-gate.braderdinstudio.workers.dev/v1/stream/chat`, `variant=qat`, `n_ctx=32768`, `max_tokens=512`, `temp=0.2`, `enable_thinking=False`).
- **Pembaikan Penting pada HF Space (`braderdin007/mini-engine`):**
  1. Had `self.draft_n_max` baris 1040 dinaikkan `min(8)` → `min(16)` (commit `10c3f59f`) untuk membolehkan ujian sebenar sehingga `16`.
  2. Fungsi `Gemma4WorkerSlot.matches()` (baris 1115) & `acquire_worker()` (baris 1196) dibaiki supaya menyemak `draft_n_max` apabila `use_mtp=True`. Sebelum pembaikan ini, semua panggilan (`8`/`12`/`16`) berkongsi slot panas `draft=8` yang sama.
- **Keputusan Ujian Panas (slot terpisah disahkan melalui *cold start* `~4.4s–5.8s` setiap nilai):**

| `draft_n_max` | Bil. Ujian | Purata Masa | Purata `Wall` (Worker) | Purata `Server` | Draf Diterima / Dijana | Kadar Penerimaan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`draft = 4` (Pemenang)** | 2 | **6.58s** | **78.38 tok/s** | **90.32 tok/s** | `360–370 / 561–600` | **60.0%–66.0%** |
| `draft = 6` | 2 | 7.00s | 73.25 tok/s | 78.64 tok/s | `387–400 / 666–732` | 52.9%–60.1% |
| `draft = 8` | 4 | 7.08s | 72.87 tok/s | 85.28 tok/s | `400–408 / 818–878` | 45.6%–49.9% |
| `draft = 12` | 2 | 8.25s | 63.19 tok/s | 69.27 tok/s | `406–410 / 1,193–1,241` | 32.7%–34.4% |
| `draft = 16` | 2 | 8.88s | 57.72 tok/s | 63.72 tok/s | `418–420 / 1,427–1,447` | 28.9%–29.4% |

- **Keputusan Muktamad:** Gunakan **`draft_n_max = 4`** sebagai nilai *default* tunggal (selari dengan `DEFAULT_GEMMA4_DRAFT_N_MAX = 4`). Ia paling pantas, paling jimat CPU di bawah had `max_concurrent=3`, dan 100% *lossless* merentasi mod `ASK`, `PLAN`, dan `ACT`.
