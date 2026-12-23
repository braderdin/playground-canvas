# `core/mini_engine/` — Rujukan Penuh Suite `F01`–`F10` (`braderdin007/mini-engine`)

Dokumen rujukan utama bagi semua modul Python dalam `core/mini_engine/` untuk repositori **`playground-canvas`**. Berhubung dengan Hugging Face Space **`braderdin007/mini-engine`** (16 vCPU, ~96.86 GB RAM, ZeroGPU dimatikan).

> **Nota penyelenggaraan:** Setiap kali fail baharu ditambah, diubah, atau dinamakan semula dalam `core/mini_engine/`, kemas kini `README.md` ini supaya sentiasa tepat untuk rujukan sesi Gemini dan pembangun.

---

## 1. Konfigurasi, Kunci Persekitaran & Keselamatan

- **Akar projek (`PROJECT_ROOT`):** `/home/braderdin/playground-canvas` (`Path(__file__).resolve().parents[2]`).
- **Fail kunci tempatan:** `/home/braderdin/playground-canvas/.env.local`.
- **Keutamaan pembacaan kunci:** `os.getenv` / `os.environ` (GitHub Actions Secrets / CI/CD) disemak dahulu, kemudian *fallback* ke `.env.local`. **Jangan cetak token mentah ke log atau chat.**
- **Kunci disokong:**
  - `F01`–`F03`: `SSE_HF_TOKEN`, `HF_TOKEN`, atau `HUGGINGFACE_HUB_TOKEN` (pilihan override: `SSE_HF_SPACE_ID`, `SSE_HF_VAULT_REPO`, `SSE_HF_CF_TRIGGER`).
  - `F04`–`F10`: `COHERE_HF_BASE_URL` dan `COHERE_HF_TOKEN` (klien `F08`–`F10` turut menyokong *fallback* token `SSE_HF_TOKEN` / `HF_TOKEN`).
- **Lokasi kod proksi HF Space (salinan tempatan):** `x-hf-space/mini-engine/`.

---

## 2. Suite Lokal Qwen3.5-4B (`F01`–`F03`)

### `F01_hf_mini_space_guard.py`
- **Peranan:** Pengurus sambungan Gradio Client, inventori 32 aset model (26 utama + 6 coder), semakan `/health`, `/unload`, dan penampan keselamatan RAM (`safe_min_free_ram_gb = 10.0`).
- **Kelas & helper:** `MiniEngineSpaceGuard`, `get_mini_space_guard()`, `check_mini_space_health()`, `unload_mini_space_ram()`.
- **CLI:** `--dry-run`, `--health`, `--unload`.
- **Ujian *live* (2026-12-23):** `ok: true` (`12.2s`), 26/26 model utama sedia, RAM bebas `84.86 GB / 96.86 GB`. *(5 model `coder_engine` tiada dalam cache Space buat masa ini; tidak menjejaskan F01–F10.)*

### `F02_hf_qwen35_llm_engine.py`
- **Peranan:** Enjin LLM *single-turn* terasing (`Qwen3.5-4B-UD-Q4_K_XL.gguf`, endpoint `/llm_chat`, maks 15 slot serentak, `n_ctx = 16384`, `max_tokens = 6500`).
- **Kelas & helper:** `MiniQwen35LLMEngine`, `get_mini_llm_engine()`, `mini_llm_generate()`, `build_f30_usage_meta_q35()`.
- **Preset:** 6 preset BM (`M1_JSON_METADATA`–`M6_KREATIF_INSPIRASI`) + 3 preset rasmi (`Q35_*`); `repeat_penalty = 1.0–1.02`, `presence_penalty = 0.0–0.5`.
- **Ujian *live* (2026-12-23):** `ok: true`, `8.48s` (`queue_wait_s: 2.45s`, `infer_s: 1.654s`), `31 in / 22 out / 53 total`, RAM `15.19 GiB (15.7%)`.

### `F03_hf_qwen35_vlm_auditor.py`
- **Peranan:** Enjin VLM OCR & audit kualiti imej (`Qwen3.5-4B-UD-Q4_K_XL.gguf` + `mmproj-F16.gguf`, endpoint `/vlm_chat`, maks 15 slot serentak, PNG/WEBP *lossless* `384px` lalai / `512px` OCR).
- **Kelas & helper:** `MiniQwen35VLMAuditor`, `get_mini_vlm_auditor()`, `mini_vlm_audit_image()`.
- **Ujian *live* (2026-12-23):** `ok: true`, `6.14s` (`queue_wait_sec: 2.364s`, `infer_sec: 2.819s`), `512x200` PNG (`4.71 KB`), RAM `18.89 GiB (19.5%)`, OCR tepat: `PLAYGROUND CANVAS 2026`.

---

## 3. Suite Cohere API v2 Zero-CPU Proxy (`F04`–`F10`)

Semua inferens Cohere menggunakan **0% CPU & 0 GPU** pada Space melalui pusingan **kunci Cohere API dinamik** (disahkan *live* **51 kunci** pada 2026-12-23; dikesan automatik oleh proksi dan sentiasa berkembang) disokong Upstash Redis (`REDIS_COHERE_KEY_JSON`, TTL sesi 7 hari, delay `1.0s`, cooldown `150s` / `86400s`). Medan status Redis pada `/cohere/status` ialah `redis_ping_ok`.

- **Endpoint OpenAI-compat:** `https://braderdin007-mini-engine.hf.space/v1` (`/v1/chat/completions`, `/v1/models`).
- **Endpoint Native Cohere (akar Space):** `/cohere/status`, `/cohere/chat`, `/cohere/embed`, `/cohere/rerank`, `/cohere/parse`, `/cohere/transcribe`, `/help`.
- **Pembahagian bahasa:** Backend `F04`–`F10` **100% Bahasa Inggeris**; terjemahan akhir ke Bahasa Melayu diuruskan oleh `F02` (`Qwen 3.5 4B`). Jangan guna `F10` untuk audio/lagu BM atau Indonesia.
- **Memori sesi & Auto-Compaction (`/cohere/chat` sahaja):** Hantar `session_id` (1 mesej baharu per pusingan; TTL 7 hari, maks 200 mesej, kekal 14 mesej terkini). Ambang mampatan: `F04` = `175K`, `F05` = `85K`, `F06` = `10K`.

| Fail | Nama Asal | Model ID | Had / Ciri Utama | Parameter `thinking` | Peranan |
| --- | --- | --- | --- | --- | --- |
| `F04_hf_cohere_north_mini_code_client.py` | `F30` | `north-mini-code-1.0` | `256K` ctx / `64000` max out | Boleh togol (`True`/`False`) | Penjanaan kod, debug, patch EN, *tool-calling* (`tool_choice` tak disokong) |
| `F05_hf_cohere_command_a_plus_client.py` | `F31` | `command-a-plus-05-2026` | 218B MoE, Teks + Vision, `128K` / `64000` | **Wajib `enabled`** | Penaakulan berat, dokumen kompleks & vision ketepatan tinggi |
| `F06_hf_cohere_aya_vision_32b_client.py` | `F32` | `c4ai-aya-vision-32b` | 32B, Teks + Vision, `16K` / `4096` | **Dilarang hantar** | Bacaan imej pantas, kapsyen & VQA rutin |
| `F07_hf_cohere_embed_v5_client.py` | `F33` | `embed-v5.0-pro` / `fast` | `128K` ctx, dims `256..2048`, teks/imej/campuran | Tiada | Indeks semantik multimodal (jangan campur dengan `Qwen3-Embedding-0.6B`) |
| `F08_hf_cohere_rerank_v5_client.py` | `F34` | `rerank-v5.0-pro` / `fast` | `32,768` ctx, `relevant_spans` | Tiada | Penyusunan semula hasil carian (RAG) & petikan tepat |
| `F09_hf_cohere_parse_v5_client.py` | `F35` | `parse-v5.1` | 2.3B, imej sahaja (`20 MB` / `50 MP`), `markdown` / `blocks` | Tiada | Ekstrak jadual HTML, borang, resit & *bounding box* |
| `F10_hf_cohere_transcribe_v2_client.py` | `F36` | `cohere-transcribe-2.0` / `nano` | Audio maks `25 MB`, 14 bahasa (**tiada BM/ID**), *word timestamps* | Tiada | ASR audio EN, LRC/cap masa perkataan & QA lirik |

---

*Status ujian live `F04`–`F10` (2026-12-23):* **7/7 lulus** daripada `file:.env.local` (`51 kunci`, `Redis OK: True`, `cooldown: []`, pusingan `key #10`–`#17`).

## 4. Gotcha Penting
1. **Akhiran `/v1` pada `COHERE_HF_BASE_URL`:** Klien native (`/cohere/*`) mesti menanggalkan akhiran `/v1` sebelum membuat panggilan.
2. **Jangan campur ruang vektor:** Vektor `F07` (`embed-v5.0-*`) tidak serasi dengan `Qwen3-Embedding-0.6B`.
3. **Had `max_tokens`:** Siling output Cohere ialah `64000` (`65536` akan mencetuskan `TOO_MANY_TOKENS`).
4. **Sifat `thinking`:** `F04` boleh togol; `F05` wajib `enabled`; `F06` gagal HTTP 400 jika `thinking` dihantar.
5. **Upload HF Space:** Sentiasa guna `huggingface_hub` `HfApi.create_commit` (jangan guna `git push`).
6. **Guard wajib Space:** `@spaces.GPU(duration=10)` dan `gpu_probe_slot()` dalam `app.py` jangan disentuh.

---

## 5. Folder Ujian Sementara
- Ujian dan laporan eksperimen modul ini diletakkan di `/home/braderdin/playground-canvas/temp/mini_engine_core_exp/`.
