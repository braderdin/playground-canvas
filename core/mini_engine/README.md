# `core/mini_engine/` — Rujukan Modul Hugging Face `mini-engine`

Folder ini mengandungi modul teras Python untuk berhubung dengan Space **`braderdin007/mini-engine`** (16 vCPU, ~96.86 GB RAM, ZeroGPU dimatikan) dalam repositori **`playground-canvas`**.

> **Nota penyelenggaraan:** Setiap kali fail baharu ditambah atau diubah dalam `core/mini_engine/`, kemas kini `README.md` ini supaya sentiasa menjadi rujukan tepat untuk sesi Gemini dan pembangun.

---

## Ringkasan Konfigurasi & Kunci Persekitaran

- **Akar projek (`PROJECT_ROOT`):** `/home/braderdin/playground-canvas` (`Path(__file__).resolve().parents[2]`).
- **Fail kunci tempatan:** `/home/braderdin/playground-canvas/.env.local`.
- **Keutamaan pembacaan kunci:** `os.getenv(...)` (GitHub Secrets / CI/CD) disemak dahulu, kemudian *fallback* ke `.env.local`.
- **Kunci disokong:**
  - Token Hugging Face: `SSE_HF_TOKEN`, `HF_TOKEN`, atau `HUGGINGFACE_HUB_TOKEN`
  - Pilihan override: `SSE_HF_SPACE_ID`, `SSE_HF_VAULT_REPO`, `SSE_HF_CF_TRIGGER`

---

## Senarai Fail Modul

### 1. `F01_hf_mini_space_guard.py`
**Peranan:** Pengurus sambungan Gradio Client, telemetri aset model, semakan kesihatan Space, dan penjaga keselamatan RAM.

- **Kelas utama:** `MiniEngineSpaceGuard`
- **Helper import:** `get_mini_space_guard()`, `check_mini_space_health()`, `unload_mini_space_ram()`
- **Inventori berdaftar:**
  - Vault utama: `braderdin007/qwen3.5-4b-vlm-gguf` (**26 aset** berdaftar)
  - Vault coder: `braderdin007/qwen2.5-coder-engine-gguf` + dataset `braderdin007/qwen2.5-coder-engine-dataset` (**6 aset**; jumlah keseluruhan **32 aset**)
- **Had penampan keselamatan:** `safe_min_free_ram_gb = 10.0`
- **Pilihan CLI:** `--dry-run`, `--health`, `--unload`
- **Keputusan ujian *live* (2026-12-23):**
  - `ok: true` (`12.2s`), 26/26 model utama sedia dalam cache
  - RAM bebas: `84.86 GB / 96.86 GB` (`ram_used_gb: 12.0`)
  - *Nota:* 5 model `coder_engine` tiada dalam cache Space buat masa ini (tidak menjejaskan F01/F02/F03).

### 2. `F02_hf_qwen35_llm_engine.py`
**Peranan:** Enjin teras LLM *single-turn* terasing (*stateless*) menggunakan model **`Qwen3.5-4B-UD-Q4_K_XL.gguf`**.

- **Kelas utama:** `MiniQwen35LLMEngine`
- **Helper import:** `get_mini_llm_engine()`, `mini_llm_generate()`, `build_f30_usage_meta_q35()`
- **Kaedah penting:** `generate_stateless()`, `generate_json_strict()`, `get_settings_summary()`
- **Endpoint & had:** `/llm_chat`, maksimum **15** panggilan serentak
- **Tetapan lalai:** `n_ctx = 16384`, `max_tokens = 6500`
- **Preset mood:** 6 preset BM (`M1_JSON_METADATA` hingga `M6_KREATIF_INSPIRASI`) + 3 preset rasmi (`Q35_INSTRUCT_GENERAL`, `Q35_THINKING_CODING`, `Q35_THINKING_GENERAL`)
- **Parameter dioptimumkan:** `repeat_penalty = 1.0–1.02`, `presence_penalty = 0.0–0.5`
- **Pilihan CLI:** `--dry-run`
- **Keputusan ujian *live* (2026-12-23):**
  - `ok: true`, jumlah `8.48s` (`queue_wait_s: 2.45s`, `infer_s: 1.654s`)
  - Penggunaan: `31 in / 22 out / 53 total tokens`, RAM `15.19 GiB (15.7%)`

### 3. `F03_hf_qwen35_vlm_auditor.py`
**Peranan:** Enjin VLM OCR & audit kualiti imej menggunakan **`Qwen3.5-4B-UD-Q4_K_XL.gguf` + projektor `mmproj-F16.gguf`**.

- **Kelas utama:** `MiniQwen35VLMAuditor`
- **Helper import:** `get_mini_vlm_auditor()`, `mini_vlm_audit_image()`
- **Kaedah penting:** `analyze_single_image()`, `audit_stock_image_quality()`, `get_settings_summary()`
- **Endpoint & had:** `/vlm_chat`, maksimum **15** panggilan serentak
- **Tetapan lalai:** `n_ctx = 8192`, `max_tokens = 2500`, imej `PNG`/`WEBP` *lossless* (`384px` lalai, `512px` maksimum untuk OCR tajam)
- **Pilihan CLI:** `--dry-run`
- **Keputusan ujian *live* (2026-12-23):**
  - `ok: true`, jumlah `6.14s` (`queue_wait_sec: 2.364s`, `infer_sec: 2.819s`)
  - Imej sampel `512x200` PNG (`4.71 KB`), RAM `18.89 GiB (19.5%)`
  - Ketepatan OCR: `PLAYGROUND CANVAS 2026` (tepat 100%)

---

## Folder Ujian Sementara
- Ujian dan laporan eksperimen modul ini diletakkan di `/home/braderdin/playground-canvas/temp/mini_engine_core_exp/`.
