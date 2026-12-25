# Panduan Konsep LLM, VLM & Kuantisasi GGUF
## Parameter Utama Inferens
- **Context Window (`ctx_size`):** Jumlah keseluruhan token yang boleh diingati dalam satu sesi (System Prompt + Skema Alat + Sejarah + Jawapan).
- **Max Tokens (`max_tokens`):** Had maksimum token baharu yang dijana dalam satu panggilan langkah tunggal.
- **Kuantisasi (`Q4_K_M`, `UD-Q4_K_XL`):** Memampatkan pemberat model 16-bit kepada ~4-bit supaya model 2B–4B boleh dimuatkan ke dalam laptop 8GB RAM dengan kehilangan ketepatan yang minimum.
- **VLM (`mmproj`):** Pengekod visual yang menukar imej kepada token visual sebelum diproses bersama teks oleh model bahasa.
