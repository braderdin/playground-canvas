# `core/qwen_turbo/` — Rujukan Modul `H01` & `H02` (`braderdin007/qwen-turbo-engine`)

Dokumen rujukan utama bagi enjin otak **Qwen4-35B-A3B** dalam repositori **`playground-canvas`**. Berhubung dengan Hugging Face Space **`braderdin007/qwen-turbo-engine`** (16 vCPU, `96.86 GiB` / `104 GB SI` RAM, ZeroGPU dimatikan, `llama-server` binaan sumber `cmake-source-build`).

> **Nota penyelenggaraan:** Setiap kali fail baharu ditambah atau diubah dalam `core/qwen_turbo/`, kemas kini `README.md` ini supaya sentiasa tepat untuk rujukan sesi Gemini dan pembangun.

---

## 1. Konfigurasi Space, Model & Kunci Persekitaran

- **Akar projek (`PROJECT_ROOT`):** `/home/braderdin/playground-canvas` (`Path(__file__).resolve().parents[2]`).
- **Fail kunci tempatan:** `/home/braderdin/playground-canvas/.env.local`.
- **Keutamaan pembacaan kunci (`_load_env_token`):** `os.environ` / GitHub Actions Secrets diberi keutamaan (`os.environ.setdefault` tidak menimpa nilai persekitaran sedia ada).
- **Override Space ID:** `QWEN_TURBO_SPACE_ID` (lalai: `braderdin007/qwen-turbo-engine`).
- **Salinan kod HF Space tempatan:** `x-hf-space/qwen-turbo-engine/` (`app.py`, `requirements.txt`).
- **4 model disahkan dalam cache Space (`/tmp/qwen_turbo_cache`):**
  1. `UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf` (`22,568.06 MB`)
  2. `UD-Q4_K_M/mmproj-BF16.gguf` (`861.0 MB`)
  3. `engram/Qwen4-35B-A3B-engram-Q8_0.gguf_file` (`20,752.42 MB`)
  4. `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf` (`1,913.84 MB`)
- **Flag `llama-server` aktif:** `--ple`, `--load-mode mmap`, `--lazy-mode on`, `-ot`, `--spec-type draft-mtp`, `-md`, `-ctk/-ctv`, `flash_attn`, `-np 10`, `reasoning_flag`, `mmproj_flag`.
- **Auto-unload melahu:** `idle_unload_seconds = 3600.0` (1 jam).
- **Kapasiti konteks:** `n_ctx_total = 262144` dibahagi `10` slot selari (`~26,214` token/slot).

---

## 2. Senarai Fail Modul

### `H01_hf_qwen4_35b_a3b_llm_engine.py` *(asal: `D15`)*
- **Peranan:** Enjin teras LLM `Qwen4-35B-A3B` (endpoint `/llm_chat`, 10 slot serentak, `max_tokens` lalai `8192`).
- **Kelas & helper:** `QwenTurboSpaceClient`, `get_qwen_turbo_client()`, `Qwen4LLMEngine`, `get_qwen4_llm_engine()`, `qwen4_llm_generate()`.
- **Kaedah penting:** `generate_stateless()`, `generate_messages()`, `generate_json_strict()`, `translate_or_rewrite_bm()`, `get_health()`, `unload_idle()`, `get_settings_summary()`.
- **Utiliti eksport:** `extract_thinking_and_clean_text()`, `parse_clean_json_payload()`, `build_usage_and_meta()` (gaya `F04`/`F05`), `summarize_timings()`, `resolve_sampling_config()`.
- **Penanda fungsi `#`:** `H01_01_TETAPAN_LALAI_DAN_PRESET_SAMPLING_QWEN4`, `H01_02_KLIEN_SPACE_QWEN_TURBO_DAN_ENV`, `H01_03_PEMBERSIH_TEKS_JSON_DAN_METRIK_MTP`, `H01_04_KELAS_ENJIN_QWEN4_LLM`, `H01_05_SINGLETON_DAN_HELPER_IMPORT`.
- **6 preset sampling:** `Q4_THINKING_OFFICIAL`, `Q4_NON_THINKING_OFFICIAL`, `Q4_LOW_050_BALANCED`, `Q4_LOW_035_BM_CLEAN`, `Q4_LOW_020_ANALISIS`, `Q4_LOW_010_STRICT_JSON` (`presence_penalty` dilaras rendah `0.0–0.5` elak *language mixing*).
- **CLI:** `--dry-run`, `--health`.

### `H02_hf_qwen4_35b_a3b_vlm_auditor.py` *(asal: `D16`)*
- **Peranan:** Enjin VLM OCR & audit kualiti imej `Qwen4-35B-A3B + mmproj-BF16` (endpoint `/vlm_chat`, 10 slot serentak, PNG/WEBP *lossless*).
- **Kebergantungan:** Mengimport preset dan utiliti terus daripada `core.qwen_turbo.H01_hf_qwen4_35b_a3b_llm_engine`.
- **Kelas & helper:** `Qwen4VLMAuditor`, `get_qwen4_vlm_auditor()`, `qwen4_vlm_audit_image()`.
- **Kaedah penting:** `analyze_single_image()`, `audit_stock_image_quality()`, `get_settings_summary()`.
- **Penanda fungsi `#`:** `H02_01_TETAPAN_LALAI_VLM_QWEN4`, `H02_02_PEMPROSESAN_IMEJ_VLM_PINTAR`, `H02_03_KELAS_ENJIN_VLM_AUDITOR_QWEN4`, `H02_04_SINGLETON_DAN_HELPER_IMPORT`.
- **Preset dimensi imej:** `FAST_384` (`384px`), `BALANCED_512` (`512px`), `OCR_768` (`768px`, lalai), `ULTRA_1280` (`1280px`). Tetapkan `enhance_ocr=False` bila menilai tona warna latar asal.
- **CLI:** `--dry-run`, `--image`.

---

## 3. Keputusan Penanda Aras *Live* (2026-12-23 / 2026-12-24)

### A. *Cold-Start* vs *Warm* (Tunggal)
- **`H01` *cold-start* (`0.91 → 41.56 GiB` RAM):** `119.17s` (`queue_wait_s: 108.147s` muat naik ~45 GB ke subproses `llama-server` + `n_ctx 262144`, `infer_s: 7.282s`). *Normal — jauh bawah had timeout `420s`.*
- **`H02` *warm* (PNG `512x200`):** `3.73s` (`queue_wait_sec: 0.0s`, `infer_sec: 2.835s`, `21.55 tok/s decode`, MTP `75.0%`, OCR tepat: `QWEN4 TURBO CANVAS 2026`).

### B. *Thinking Mode Sweep* (`H01`, *warm*, `reasoning_effort="high"`)
| `max_tokens` | Elapsed (ms) | Infer (ms) | Thinking (ch) | Decode tok/s | MTP % |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100 | 13,981.3 | 10,260.0 | 454 | 11.75 | 51.8% |
| 200 | 16,469.6 | 15,659.0 | 800 | 13.98 | 64.4% |
| 500 | 46,836.6 | 46,004.0 | 2,115 | 11.14 | 35.5% |
| 1000 | 93,616.2 | 92,795.0 | 4,096 | 10.95 | 38.7% |
| 5000 | 511,470.8 | 510,306.0 | 18,259 | 9.83 | 36.8% |

### C. Ujian Tekanan `10x` Serentak (*warm*)
- **`10x` LLM (`H01`, *non-thinking*):** **10/10 OK**, jumlah batch **`21,061.9 ms`**, `queue_ms = 0.0`, RAM mendatar **`41.07 GiB`**.
- **`10x` VLM OCR (`H02`, `BALANCED_512` PNG):** **10/10 OK**, **10/10 OCR tepat**, jumlah batch **`29,311.0 ms`**, MTP **`75.0%`**, RAM mendatar **`43.02 GiB`**.

---

## 4. Panduan Penggunaan Projek Sebenar
- Guna `reasoning_effort="high"` (elak `xhigh` untuk tugasan rutin).
- Siling `max_tokens` boleh ditetapkan tinggi (`5000`) sebagai ruang keselamatan, tetapi hadkan panjang output dalam *prompt* (biasanya **500–1000 aksara**) supaya masa respons kekal pantas.
- Laporan ujian penuh disimpan di `/home/braderdin/playground-canvas/temp/qwen_turbo_core_exp/h01_h02_warm_bench.json`.
