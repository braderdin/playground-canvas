# Rujukan Utama: Instabox Android 14 (Redroid) & Pixel OG Engine

Dokumen ini merakamkan keseluruhan seni bina sistem, penemuan teknikal, konfigurasi identiti **Google Pixel XL (`marlin` / Pixel OG)**, serta skrip operasi teruji bagi persekitaran Android 14 di atas mesin awan Instabox (`braderdin-adb-engine`). Gunakan fail ini sebagai konteks rujukan pantas apabila memulakan sesi sembang baharu bersama Gemini atau mengautomasikan tugasan melalui WSL Ubuntu.

---

## 1. Ringkasan Infrastruktur & Persekitaran

| Komponen | Nilai / Konfigurasi Teruji |
| :--- | :--- |
| **Mesin Hos Instabox** | `braderdin-adb-engine` (ID: `m_agrkr3plb6ev32e7bldvopkdqq`) |
| **Enjin Android** | Docker `redroid/redroid:14.0.0-latest` (`x86_64`, SDK 34, Resolusi `720x1280`) |
| **Mod Grafik** | `androidboot.redroid_gpu_mode=guest` (CPU *Software Rendering*) |
| **Sambungan ADB** | `127.0.0.1:5555` (`emulator-5554` di dalam hos Instabox) |
| **Paparan Skrin Web** | `scrcpy` ke `DISPLAY=:1` (Tab **Computer** papan pemuka Instabox) |
| **Storan Kekal Android** | Docker Volume `instabox-android-data` -> `/data` (`/var/lib/docker/volumes/instabox-android-data/_data`) |
| **Laluan Kerja WSL** | `/home/braderdin/playground-canvas/x_instabox/ibx-adb-engine/` (Python `venv`) |
| **Laluan Kerja Hos Instabox** | `/data/home/ibx-adb-engine/` (APK, *staging* muat naik) & `/data/home/redroid-pixel-build/` (binaan imej) |

### Imej Sandaran Docker Tempatan (Hos Instabox)
* `docker.io/redroid/redroid:14.0.0-orig` — Imej bersih asal Redroid 14 tanpa GApps.
* `docker.io/redroid/redroid:14.0.0-gapps-backup` — Imej Redroid 14 + MindTheGapps sebelum pengubahsuaian identiti Pixel.
* `docker.io/redroid/redroid:14.0.0-latest` — **Imej aktif semasa** (Redroid 14 + MindTheGapps `x86_64` + Identiti Pixel OG `marlin`).

---

## 2. Penemuan Teknikal & Kekangan Sistem

1. **Keserasian ROM (`x86_64` vs `arm64`):**
   * Fail `.zip` ROM telefon pintar biasa (seperti PixelExperience/PixelOS `arm64`) **tidak boleh** di-*flash* terus ke kontena ini kerana ia memerlukan kernel dan pemacu `redroid_gpu_mode=guest` (`x86_64`).
   * Penyelesaian rasmi yang berjaya ialah menyuntik **MindTheGapps 14.0.0 `x86_64`** (sumber: `MustardChef/MindTheGapps-14.0.0-x86_64`) ke lapisan `/system` imej Docker.
2. **Syarat Kelayakan *Unlimited Backup* Google Photos (Pixel OG):**
   * Identiti model baharu seperti `Pixel 8 Pro` (`husky`) tidak mendapat kuota percuma tanpa had.
   * Untuk mengaktifkan sandaran percuma tanpa had pada Google Photos (*"5 photos backed up"* tanpa memakan kuota 15 GB), identiti sistem mesti ditetapkan sebagai **Google Pixel XL (`marlin`)** berserta fail ciri `/system/product/etc/sysconfig/pixel_experience.xml` yang **hanya** mengandungi bendera generasi asal (`PIXEL_EXPERIENCE`, `GOOGLE_BUILD`, `GOOGLE_EXPERIENCE`, `NEXUS_PRELOAD`) dan **mengecualikan** bendera `PIXEL_2021_EXPERIENCE` ke atas.
3. **Sijil Peranti Google (`GSF android_id`):**
   * Nilai **GSF `android_id`** kontena ini ialah **`3787023700825436733`** (disimpan dalam `/data/data/com.google.android.gsf/databases/gservices.db`).
   * ID ini telah didaftarkan di `https://www.google.com/android/uncertified/` menggunakan akaun Google ujian, membolehkan log masuk penuh pada **Google Play Store**, **Google Play Games**, dan **Google Photos**.
4. **Had Muatan API `exec` Instabox (`65536` bait):**
   * Panggilan `exec_remote` pada API Instabox menolak muatan arahan melebihi **64 KB** (`HTTP 400: cmd is longer than 65536 bytes`).
   * Semua penghantaran fail gambar atau `.apk` dari WSL mesti dipecahkan kepada ketulan **36 KB** (`CHUNK_SIZE = 36 * 1024`) sebelum dicantum semula di `/data/home/ibx-adb-engine/upload_staging/`.
5. **Laluan Pemantauan Auto-Backup Google Photos:**
   * Google Photos hanya memantau folder **`/sdcard/DCIM/Camera/`** (`/storage/emulated/0/DCIM/Camera/`) secara lalai.
   * Selepas `adb push`, pengimbas media (`MEDIA_SCANNER_SCAN_FILE` / `scan_volume`) mesti dicetuskan supaya gambar terus dikesan tanpa perlu *reboot*.
6. **Status *Root* & *Games*:**
   * Akses *root* tersedia melalui `adb` (`su` di `/system/xbin/su` dan `docker exec` sebagai `root`).
   * *Games* 2D, kasual, strategi, dan *Play Games* berjalan lancar, manakala permainan 3D berat atau yang mewajibkan *Play Integrity Strong* perkakasan mempunyai had pada enjin grafik CPU awan.

---

## 3. Aplikasi & Alat Terpasang di dalam Android

* **Perkhidmatan Google Teras:** Google Play Services (`com.google.android.gms`), Google Play Store (`com.android.vending`), Google Services Framework (`com.google.android.gsf`), Google Play Games (`com.google.android.play.games`), Google Photos (`com.google.android.apps.photos`).
* **Antaramuka & Utiliti:** Pelancar Pixel OG / Lawnchair (`PixelOGLauncher.apk`), `ADBKeyBoard` (`com.android.adbkeyboard/.AdbIME`), `F-Droid`, dan `Material Files`.

---

## 4. Arahan Operasi Pantas (WSL Ubuntu)

Semua arahan di bawah dijalankan dari direktori `/home/braderdin/playground-canvas` selepas mengaktifkan `source venv/bin/activate` menggunakan modul sedia ada `x_instabox/ibx-adb-engine/A00_check_android_env.py`.

### A. Hidupkan Semula Paparan Skrin Android (`scrcpy` ke Tab Computer)
Jika tetingkap Android hilang selepas mesin *restart*:
```bash
cd /home/braderdin/playground-canvas && source venv/bin/activate && python3 - <<'PY'
import importlib.util
spec = importlib.util.spec_from_file_location("a00", "x_instabox/ibx-adb-engine/A00_check_android_env.py")
a00 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a00)
cmd = """
adb connect 127.0.0.1:5555 >/dev/null 2>&1 || true
pkill -x scrcpy 2>/dev/null || true
DISPLAY=:1 nohup scrcpy -s emulator-5554 --window-title "Google Pixel XL (Pixel OG)" --window-x 40 --window-y 40 --window-width 420 --window-height 760 >/tmp/scrcpy.log 2>&1 &
sleep 2 && pgrep -ax scrcpy
"""
print(a00.exec_remote(a00.load_api_key(), "m_agrkr3plb6ev32e7bldvopkdqq", cmd)["stdout"])
PY
```

### B. Hantar Gambar Pukal dari WSL ke `/sdcard/DCIM/Camera/` (Auto-Backup Photos)
Tukar nilai `SRC_DIR` kepada folder gambar di WSL anda:
```bash
cd /home/braderdin/playground-canvas && source venv/bin/activate && python3 - <<'PY'
import base64, importlib.util, shlex
from pathlib import Path

SRC_DIR = Path("/home/braderdin/playground-canvas/temp/image/compressed_for_gemini")
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".heic"}
images = sorted([p for p in SRC_DIR.iterdir() if p.is_file() and p.suffix.lower() in EXTS])

spec = importlib.util.spec_from_file_location("a00", "x_instabox/ibx-adb-engine/A00_check_android_env.py")
a00 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a00)
key, mid = a00.load_api_key(), "m_agrkr3plb6ev32e7bldvopkdqq"
stage_dir = "/data/home/ibx-adb-engine/upload_staging/batch_upload"

a00.exec_remote(key, mid, f"rm -rf {shlex.quote(stage_dir)} && mkdir -p {shlex.quote(stage_dir)}")
CHUNK = 36 * 1024
for img in images:
    raw = img.read_bytes()
    rpath = f"{stage_dir}/{img.name}"
    for i in range(0, len(raw), CHUNK):
        b64 = base64.b64encode(raw[i:i+CHUNK]).decode("ascii")
        mode = "wb" if i == 0 else "ab"
        py = f"import base64; open({rpath!r}, {mode!r}).write(base64.b64decode({b64!r}))"
        a00.exec_remote(key, mid, f"python3 -c {shlex.quote(py)}")
    print(f"[OK] {img.name}")

push_cmd = f"""set -e
adb connect 127.0.0.1:5555 >/dev/null 2>&1 || true
adb -s emulator-5554 shell "mkdir -p /sdcard/DCIM/Camera"
for f in {shlex.quote(stage_dir)}/*; do
    [ -f "$f" ] && adb -s emulator-5554 push "$f" "/sdcard/DCIM/Camera/$(basename "$f")"
done
adb -s emulator-5554 shell "
content call --uri content://media/external/file --method scan_volume --arg external_primary >/dev/null 2>&1 || true
monkey -p com.google.android.apps.photos -c android.intent.category.LAUNCHER 1 >/dev/null 2>&1 || true
"
"""
print(a00.exec_remote(key, mid, push_cmd, timeout_seconds=90)["stdout"])
PY
```

### C. Semak Status Kesihatan Sistem & Identiti Pixel OG
```bash
cd /home/braderdin/playground-canvas && source venv/bin/activate && python3 - <<'PY'
import importlib.util
spec = importlib.util.spec_from_file_location("a00", "x_instabox/ibx-adb-engine/A00_check_android_env.py")
a00 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a00)
cmd = """
adb connect 127.0.0.1:5555 >/dev/null 2>&1 || true
adb -s emulator-5554 shell "
echo model=\$(getprop ro.product.model) device=\$(getprop ro.product.device) tags=\$(getprop ro.build.tags)
pm list features | grep -iE 'pixel|nexus'
ls -lh /storage/emulated/0/DCIM/Camera/ | tail -n 10
"
"""
print(a00.exec_remote(a00.load_api_key(), "m_agrkr3plb6ev32e7bldvopkdqq", cmd)["stdout"])
PY
```

---

## 5. Nota Keselamatan & Amalan Terbaik

* **Gunakan Akaun Google Ujian:** Kekalkan penggunaan akaun Google khas ujian untuk eksperimen sandaran Pixel OG dan elakkan muat naik puluhan gigabait secara mendadak dalam satu masa.
* **Simpan *Snapshot* Selepas Perubahan Besar:** Setiap kali selesai memasang *games* penting atau mengubah konfigurasi sistem, klik **Save snapshot** di papan pemuka Instabox.
* **Mulakan Sesi Gemini Baharu dengan Pantas:** Pada chat baharu nanti, cukup arahkan Gemini untuk membaca fail `/home/braderdin/playground-canvas/x_instabox/ibx-adb-engine/README_PIXEL_OG_ENGINE.md` terlebih dahulu supaya ia terus memahami keseluruhan konteks mesin anda tanpa perlu mengulang siasatan awal.