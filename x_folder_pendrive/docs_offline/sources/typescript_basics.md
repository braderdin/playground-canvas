# TypeScript Asas untuk Pelajar
## Jenis Data, Interface & Union Types
- Gunakan `interface` atau `type` untuk mentakrifkan bentuk objek API dan parameter fungsi dengan jelas.
- Contoh: `type AgentMode = "ask" | "plan" | "act";` memastikan hanya nilai sah diterima semasa kompilasi.
- Gunakan `unknown` berbanding `any` apabila menerima data JSON luar, kemudian sahkan jenisnya menggunakan *type guard*.
