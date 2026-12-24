# Dokumentasi Akhir: `ibx-qwen2b-engine` (6 Model)

**Status:** Selesai & stabil (Fasa 5 disahkan pada `2026-12-24`)  
**Keputusan:** **KEKALKAN semua 6 model** (`safe_headroom: true`, baki RAM terendah `2.20 GB / 7.84 GB`).

---

## 1. Spesifikasi Mesin & Konfigurasi Pelayan

| Perkara | Nilai |
| :--- | :--- |
| Mesin InstaBox | `ibx-qwen2b-engine` (`m_agrj4mmmyfl2jxvvue6napre5i`) |
| Sumber | `4 vCPU AMD EPYC` (AVX-512), `7.84 GiB` RAM, `4.0 GiB` swap, `20 GiB /data` (`8.5G` guna, `12G` baki) |
| URL Peribadi (HTTPS) | `https://8000-agrj4mmmyfl2jxvvue6napre5i.instabox.tech` |
| Backup OpenAI-Compatible | `https://8000-agrj4mmmyfl2jxvvue6napre5i.instabox.tech/v1` |
| Pemboleh Ubah `.env.local` | `IBX_PORT_URL`, `IBX_OPENAI_BASE_URL`, `IBX_OPENAI_API_KEY` |
| Direktori Pelayan | `/data/home/ibx-qwen2b-engine/` (`app.py`, `bin/{llama-server, qwen-tts, qwen-codec, tts-server}`) |
| Direktori Model | `/data/home/models/` |

**Tetapan Utama (`app.py`):**
- `n_ctx`: `8192` | `max_tokens`: `4096`
- `max_llm_concurrent`: `10` | `max_vlm_concurrent`: `5`
- `idle_unload_seconds`: `1800.0` (30 minit)
- `stateless_reset`: `true` | `strip_think_default`: `true` | `safe_min_free_gb`: `1.0`

**Preset Aktif:**
`OFFICIAL_TEXT_NT`, `OFFICIAL_VL_NT`, `OFFICIAL_TEXT_THINK`, `OFFICIAL_VL_CODE_THINK`, `LOW_045_SUMMARY`, `LOW_030_CODE_EDIT`, `LOW_015_JSON_STRUCT`, `ZERO_000_OCR_STRICT`.

---

## 2. Senarai Model, Daemon & Modul Klien

| Modul Klien (`core/ibx_qwen2b/`) | Model GGUF | Daemon / Port | `n_ctx` / `parallel` | Nota |
| :--- | :--- | :--- | :--- | :--- |
| `A01_ibx_qwen35_2b_llm.py` | `Qwen3.5-2B-Q4_K_M.gguf` (`1.2G`) | `qwen35_2b` (`8081`) | `8192` / `10` | `kv_type=q8_0`, mod non-thinking disyorkan |
| `A02_ibx_qwen35_2b_vlm.py` | `Qwen3.5-2B-Q4_K_M.gguf` + `mmproj-F16.gguf` (`638M`) | `qwen35_2b` (`8081`) | `8192` / `5` (sem) | Kongsi daemon LLM; PNG lossless `384`/`512`/`0` |
| `A03_ibx_qwen3_embed_06b.py` | `Qwen3-Embedding-0.6B-Q8_0.gguf` (`610M`) | `qwen3_embed` (`8082`) | `4096` / `2` | 1024-dim (MRL `32–1024`) |
| `A04_ibx_qwen3_rerank_06b.py` | `qwen3-reranker-0.6b-q8_0.gguf` (`610M`) | `qwen3_rerank` (`8083`) | `4096` / `2` | Skor kaitan dokumen |
| `A05_ibx_qwen3_guard_06b.py` | `Qwen3Guard-Gen-0.6B.Q4_K_M.gguf` (`484 MB`) | `qwen3_guard` (`8084`) | `4096` / `2` | Mod `prompt` & `response` (`Safe`/`Controversial`/`Unsafe`) |
| `A06_ibx_qwen3_tts_06b.py` | `qwen-talker-0.6b-customvoice-Q4_K_M.gguf` (`605 MB`) + `qwen-tokenizer-12hz-Q8_0.gguf` (`291 MB`) | Subprocess `qwen-tts` (`TTS_LOCK` FIFO) | — | WAV `24 kHz` mono; **0 GB RAM kekal** selepas siap |

**Sumber Model (disinkronkan melalui `x_tools/Z99_ibx_sync_hf_models.py`):**
- `unsloth/Qwen3.5-2B-GGUF`
- `Qwen/Qwen3-Embedding-0.6B-GGUF`
- `ggml-org/Qwen3-Reranker-0.6B-Q8_0-GGUF`
- `mradermacher/Qwen3Guard-Gen-0.6B-GGUF`
- `Serveurperso/Qwen3-TTS-GGUF` (menggunakan `ServeurpersoCom/qwentts.cpp`, commit `f7e9ad5`)

---

## 3. Laluan Endpoint API

- **Khusus:** `GET /health`, `POST /llm_chat`, `POST /vlm_chat`, `POST /embed`, `POST /rerank`, `POST /guard`, `POST /tts`, `POST /unload`
- **Backup OpenAI-Compatible:** `GET /v1/models`, `POST /v1/chat/completions`, `POST /v1/embeddings`, `POST /v1/audio/speech`
- **Pengesahan:** Hantar pengepala `Authorization: Bearer <IBX_OPENAI_API_KEY>` (jangan cetak nilai token mentah).

---

## 4. Keputusan Ujian Fasa 5 (6 Model & RAM)

**Fail laporan:** `temp/instabox_exp/ibx_qwen2b_full6_ram_report_20261224_173915.json`

| Metrik | Keputusan |
| :--- | :--- |
| Warm-up bergilir 6 model | **`6/6` lulus** |
| Burst serentak campur (`5 LLM + 2 VLM + 2 EMBED + 2 RERANK + 2 GUARD + 1 TTS`) | **`14/14` lulus** (`54.41s`) |
| RAM asas (baseline) | `0.74 GB / 7.84 GB` (baki `7.10 GB`) |
| RAM steady-state (4 daemon aktif) | `3.80 GB / 7.84 GB` (selepas burst: `3.83 GB`) |
| RAM puncak (semasa burst + `TTS` subprocess) | **`5.64 GB / 7.84 GB`** (baki terendah **`2.20 GB`**) |
| Swap percuma semasa burst | `3.80 GB / 4.00 GB` |
| RAM selepas `POST /unload` | **`0.77 GB / 7.84 GB`** (baki `7.07 GB`, `swap_free: 3.90 GB`) |

### Perbandingan Prestasi Solo vs Burst 14-Request

| Langkah | RAM Selepas Muat | Solo (`wall_sec` / kelajuan) | Burst 14-Request (`wall_sec` / kelajuan) |
| :--- | :--- | :--- | :--- |
| `A01_LLM` | `2.30 GB` (`+1.56 GB`) | `4.78s` (`37.0 t/s`) | `52.26–54.40s` (`2.3–13.9 t/s`) |
| `A02_VLM` | `2.35 GB` (`+0.05 GB`) | `2.41s` (`36.4 t/s`) | `50.66–50.95s` |
| `A03_EMBED` | `2.83 GB` (`+0.48 GB`) | `2.68s` (`0.06s` infer) | `12.37–21.95s` |
| `A04_RERANK` | `3.30 GB` (`+0.47 GB`) | `3.32s` (`0.42s` infer) | `21.00–35.65s` |
| `A05_GUARD` | `3.80 GB` (`+0.50 GB`) | `3.63s` (`0.79s` infer) | `44.79–46.08s` |
| `A06_TTS` | `3.79 GB` (`-0.01 GB`) | `11.72s` (`9.26s` infer, `4.24s` audio, `rtf=2.18`) | `50.32s` (`48.03s` infer, `2.6s` audio, `rtf=18.76`) |

---

## 5. Rujukan Benchmark 4-Model Terdahulu

**Fail laporan:** `temp/instabox_exp/ibx_qwen2b_stress_benchmark_20261224_163841.json` (`204.43s`)
- `llm_solo_ok`: `10/10` (`30.27 tok/s`) | `vlm_solo_ok`: `10/10` (`34.4 tok/s`) | `json_valid_rate`: `6/6`
- `llm_10x_concurrent`: `10/10` (`13.49s`, `agg_tps=32.7`) | `llm_12x_fifo_overflow`: `12/12` (`14.28s`, `max_q=6.41s`)
- `vlm_5x_concurrent_512px`: `5/5` (`20.75s`)

---

## 6. Amalan & Had Operasi

1. **Gunakan `Qwen3.5-2B` pada mod non-thinking** (`OFFICIAL_TEXT_THINK` boleh guna habis bajet token sebelum menutup `</think>`).
2. **Fokus Bahasa Inggeris dengan sumber rujukan (grounded):** Pengetahuan dunia Bahasa Melayu agak terhad pada model `2B`.
3. **Elakkan tembak `TTS` serentak dengan batch berat `LLM/VLM`:** Walaupun RAM kekal selamat (`2.20 GB` percuma), `4 vCPU` akan berebut kuasa pengiraan (`rtf` naik dari `2.18` ke `18.76`).
4. **Gunakan `from core.ibx_qwen2b import ...`** bila memanggil modul dari skrip luar supaya analisis statik Pylance dan runtime Python kedua-duanya bersih.
5. **Pelepasan memori automatik:** `idle_unload_seconds=1800.0` atau panggil `POST /unload` untuk mengembalikan RAM ke ~`0.77 GB`.
