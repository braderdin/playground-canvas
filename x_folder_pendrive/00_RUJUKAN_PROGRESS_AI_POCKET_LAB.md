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
