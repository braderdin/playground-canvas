#!/usr/bin/env python3
# ==============================================================================
# PROJEK: PLAYGROUND-CANVAS - AUDIT PERSEKITARAN MESIN ANDROID INSTABOX (A00)
# LOKASI: /home/braderdin/playground-canvas/x_instabox/ibx-adb-engine/A00_check_android_env.py
# ENV   : BRADERDIN_IBX_ADB_API_KEY (dibaca dari os.environ atau .env.local)
# OUTPUT: Paparan diagnostik + laporan JSON di x_instabox/ibx-adb-engine/android_env_audit.json
# ==============================================================================

from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"
OUT_DIR = Path(__file__).resolve().parent
KEY_ENV = "BRADERDIN_IBX_ADB_API_KEY"
IBX_BASE_URL = "https://api.instabox.sh"


def load_api_key() -> str:
    val = os.environ.get(KEY_ENV, "").strip()
    if val:
        return val
    if ENV_LOCAL_PATH.exists():
        for raw in ENV_LOCAL_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                if k.strip() == KEY_ENV:
                    return v.strip().strip('"').strip("'")
    raise RuntimeError(f"{KEY_ENV} tidak ditemui dalam env atau {ENV_LOCAL_PATH}")


def mask_secret(secret: str) -> str:
    if not secret:
        return "(kosong)"
    return "***" if len(secret) <= 6 else f"{secret[:6]}...({len(secret)} aksara)"


def ibx_request(method: str, path: str, api_key: str, payload: Optional[Dict[str, Any]] = None, timeout: int = 45) -> Any:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "X-API-Key": api_key,
        "Accept": "application/json",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{IBX_BASE_URL}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"InstaBox HTTP {e.code} {path}: {body[:500]}") from e


def exec_remote(api_key: str, machine_id: str, command: str, timeout_seconds: int = 45) -> Dict[str, Any]:
    return ibx_request(
        "POST",
        f"/v1/machines/{machine_id}/exec",
        api_key,
        payload={"cmd": command, "timeoutSeconds": timeout_seconds},
        timeout=timeout_seconds + 15,
    )


def check_local_wsl_tools() -> Dict[str, Any]:
    adb_bin = shutil.which("adb")
    adb_ver = ""
    if adb_bin:
        try:
            cp = subprocess.run([adb_bin, "version"], capture_output=True, text=True, timeout=10)
            adb_ver = (cp.stdout or cp.stderr).strip().splitlines()[0] if (cp.stdout or cp.stderr) else ""
        except Exception as exc:
            adb_ver = f"ralat: {exc}"

    py_pkgs: Dict[str, str] = {}
    for pkg in ("uiautomator2", "adbutils", "PIL", "cv2", "requests", "fastapi", "uvicorn"):
        try:
            mod = __import__(pkg)
            py_pkgs[pkg] = getattr(mod, "__version__", "terpasang")
        except ImportError:
            py_pkgs[pkg] = "TIADA"

    return {
        "adb_path": adb_bin or "TIADA",
        "adb_version": adb_ver or "TIADA",
        "python_packages": py_pkgs,
    }


def main() -> int:
    api_key = load_api_key()
    print(f"[1/4] Kunci dimuatkan: {KEY_ENV} = {mask_secret(api_key)}")

    raw_machines = ibx_request("GET", "/v1/machines", api_key, timeout=30)
    machines: List[Dict[str, Any]] = (
        raw_machines
        if isinstance(raw_machines, list)
        else (raw_machines.get("machines") or raw_machines.get("items") or raw_machines.get("data") or [])
    )

    print(f"[2/4] Jumlah mesin dijumpai pada akaun ini: {len(machines)}")
    for idx, m in enumerate(machines, 1):
        print(
            f"      #{idx} name={m.get('name')} | id={m.get('id')} | state={m.get('state')} | "
            f"os={m.get('os') or m.get('image') or m.get('snapshot') or '-'}"
        )

    # Pilih mesin Android atau mesin aktif pertama jika hanya 1 mesin wujud
    target = next(
        (
            m for m in machines
            if any(k in str(m.get("name", "")).lower() or k in str(m.get("os", "")).lower() for k in ("droid", "android", "adb"))
        ),
        machines[0] if machines else None,
    )
    if not target:
        raise RuntimeError("Tiada sebarang mesin ditemui pada akaun InstaBox ini.")

    mid = str(target["id"])
    mname = str(target.get("name") or mid)
    print(f"\n[3/4] Menjalankan audit mendalam ke atas mesin: {mname} ({mid}) ...")

    ports_info = ibx_request("GET", f"/v1/machines/{mid}/ports", api_key, timeout=30)

    audit_shell = r"""
echo "=== IDENTITI & OS ANDROID ==="
uname -a 2>/dev/null || true
id 2>/dev/null || true
echo "brand=$(getprop ro.product.brand 2>/dev/null)"
echo "model=$(getprop ro.product.model 2>/dev/null)"
echo "android_release=$(getprop ro.build.version.release 2>/dev/null)"
echo "sdk=$(getprop ro.build.version.sdk 2>/dev/null)"
echo "abi_list=$(getprop ro.product.cpu.abilist 2>/dev/null)"
echo "abi_primary=$(getprop ro.product.cpu.abi 2>/dev/null)"
echo "houdini=$(getprop ro.dalvik.vm.native.bridge 2>/dev/null)"

echo -e "\n=== CPU, MEMORI & STORAN ==="
nproc 2>/dev/null || grep -c ^processor /proc/cpuinfo 2>/dev/null || true
free -h 2>/dev/null || cat /proc/meminfo | head -n 5
df -h / /data /sdcard 2>/dev/null || df -h

echo -e "\n=== STATUS ADB & RANGKAIAN ==="
echo "adb_tcp_port=$(getprop service.adb.tcp.port 2>/dev/null)"
echo "persist_adb_port=$(getprop persist.adb.tcp.port 2>/dev/null)"
ps -ef 2>/dev/null | grep -E "adbd|sshd|python" | grep -v grep || ps -A 2>/dev/null | grep -E "adbd|sshd|python" || true
ip -4 addr show 2>/dev/null | grep inet || ifconfig 2>/dev/null | grep "inet " || true

echo -e "\n=== ALAT & BINARI TERSEDIA ==="
for bin in pm am input screencap uiautomator settings content curl wget python3 pip3 toybox busybox su sshd; do
    p=$(command -v "$bin" 2>/dev/null || true)
    if [ -n "$p" ]; then
        echo "ADA   : $bin -> $p"
    else
        echo "TIADA : $bin"
    fi
done

echo -e "\n=== SENARAI PAKEJ PENGGUNA (3RD PARTY APPS) ==="
pm list packages -3 2>/dev/null || echo "(pm list packages -3 tidak dapat dijalankan dari shell ini)"

echo -e "\n=== PAKEJ SISTEM PENTING (WEBVIEW / PLAY / CHROME / FILES) ==="
pm list packages 2>/dev/null | grep -E "webview|chrome|vending|gms|documentsui|settings|browser" || true
"""
    exec_res = exec_remote(api_key, mid, audit_shell, timeout_seconds=45)
    stdout_txt = (exec_res.get("stdout") or "").strip()
    stderr_txt = (exec_res.get("stderr") or "").strip()

    print("\n" + stdout_txt)
    if stderr_txt:
        print("\n=== STDERR ===")
        print(stderr_txt)

    local_wsl = check_local_wsl_tools()
    print("\n=== SEMAKAN ALAT WSL TEMPATAN ===")
    print(json.dumps(local_wsl, indent=2))

    report = {
        "audited_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "machine": target,
        "ports": ports_info,
        "remote_exit_code": exec_res.get("exitCode"),
        "remote_stdout": stdout_txt,
        "remote_stderr": stderr_txt,
        "local_wsl": local_wsl,
    }
    report_path = OUT_DIR / "android_env_audit.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[4/4] Laporan audit penuh disimpan di: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
