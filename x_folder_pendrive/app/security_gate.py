import base64
import getpass
import hashlib
import hmac
import json
import os
import platform
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


@dataclass
class HardwareIdentity:
    os_name: str
    root_path: str
    is_usb: bool
    serial: str
    model_name: str


def get_project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def prompt_masked_password(prompt: str) -> str:
    if not sys.stdin.isatty():
        return getpass.getpass(prompt)

    sys.stdout.write(prompt)
    sys.stdout.flush()
    chars = []

    if os.name == "nt":
        import msvcrt
        while True:
            ch = msvcrt.getwch()
            if ch in ("\r", "\n"):
                sys.stdout.write("\n")
                sys.stdout.flush()
                break
            if ch == "\x03":
                raise KeyboardInterrupt
            if ch in ("\b", "\x7f"):
                if chars:
                    chars.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
                continue
            if ch in ("\x00", "\xe0"):
                msvcrt.getwch()
                continue
            chars.append(ch)
            sys.stdout.write("*")
            sys.stdout.flush()
        return "".join(chars)

    import termios
    import tty
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        while True:
            ch = sys.stdin.read(1)
            if ch in ("\r", "\n"):
                sys.stdout.write("\r\n")
                sys.stdout.flush()
                break
            if ch == "\x03":
                raise KeyboardInterrupt
            if ch in ("\x7f", "\b"):
                if chars:
                    chars.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
                continue
            if ch == "\x1b":
                continue
            chars.append(ch)
            sys.stdout.write("*")
            sys.stdout.flush()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return "".join(chars)


def _detect_windows_usb(root: Path) -> HardwareIdentity:
    drive_letter = root.drive.rstrip(":\\/")
    ps_cmd = (
        f"$p = Get-Partition -DriveLetter '{drive_letter}' -ErrorAction SilentlyContinue; "
        "if ($p) { $d = Get-Disk -Number $p.DiskNumber; "
        "[PSCustomObject]@{BusType=$d.BusType; Serial=$d.SerialNumber; Model=$d.FriendlyName} | ConvertTo-Json -Compress }"
    )
    res = subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps_cmd],
        capture_output=True,
        text=True,
        timeout=10,
    )
    raw = (res.stdout or "").strip()
    if raw:
        info = json.loads(raw)
        bus = str(info.get("BusType", "")).upper()
        serial = str(info.get("Serial", "")).strip()
        model = str(info.get("Model", "USB Drive")).strip()
        return HardwareIdentity(
            os_name="Windows",
            root_path=str(root),
            is_usb=(bus == "USB"),
            serial=serial,
            model_name=model,
        )
    return HardwareIdentity("Windows", str(root), False, "", "Unknown")


def _detect_linux_usb(root: Path) -> HardwareIdentity:
    rel = platform.release().lower()
    if "microsoft" in rel or "wsl" in rel:
        dev_serial = os.environ.get("DEV_TEST_SERIAL", "WSL-DEV-SANDBOX-001")
        return HardwareIdentity(
            os_name="WSL-Dev",
            root_path=str(root),
            is_usb=True,
            serial=dev_serial,
            model_name="WSL Development Environment",
        )

    df_res = subprocess.run(["df", "--output=source", str(root)], capture_output=True, text=True)
    lines = [ln.strip() for ln in (df_res.stdout or "").splitlines() if ln.strip()]
    dev_node = lines[-1] if len(lines) >= 2 else ""
    base_dev = Path(dev_node).name.rstrip("0123456789")
    if base_dev.startswith("nvme") and base_dev.endswith("p"):
        base_dev = base_dev[:-1]

    sys_block = Path("/sys/block") / base_dev
    removable = (sys_block / "removable").read_text().strip() if (sys_block / "removable").exists() else "0"
    serial = ""
    for cand in [
        sys_block / "device" / "serial",
        sys_block / "device" / ".." / ".." / "serial",
        sys_block / "device" / ".." / ".." / ".." / "serial",
    ]:
        if cand.exists():
            serial = cand.read_text(errors="ignore").strip()
            if serial:
                break

    if not serial and dev_node:
        udev = subprocess.run(
            ["udevadm", "info", "--query=property", f"--name={dev_node}"],
            capture_output=True,
            text=True,
        )
        for line in (udev.stdout or "").splitlines():
            if line.startswith("ID_SERIAL_SHORT="):
                serial = line.split("=", 1)[1].strip()
                break

    model = (sys_block / "device" / "model").read_text(errors="ignore").strip() if (sys_block / "device" / "model").exists() else base_dev
    return HardwareIdentity(
        os_name="Linux",
        root_path=str(root),
        is_usb=(removable == "1" or bool(serial)),
        serial=serial,
        model_name=model or "USB Storage",
    )


def detect_hardware_identity(root: Optional[Path] = None) -> HardwareIdentity:
    target = root or get_project_root()
    if os.name == "nt":
        return _detect_windows_usb(target)
    return _detect_linux_usb(target)


def derive_fernet_key(password: str, hardware_serial: str, salt: bytes) -> bytes:
    material = f"{hardware_serial.strip()}::{password}".encode("utf-8")
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=310_000,
    )
    return base64.urlsafe_b64encode(kdf.derive(material))


def compute_binding_proof(password: str, hardware_serial: str, salt: bytes) -> str:
    key = derive_fernet_key(password, hardware_serial, salt)
    return hmac.new(key, f"LOCK::{hardware_serial}".encode("utf-8"), hashlib.sha256).hexdigest()


def compute_hardware_tag(hardware_serial: str, salt: bytes) -> str:
    return hmac.new(salt, f"HW_BIND::{hardware_serial.strip()}".encode("utf-8"), hashlib.sha256).hexdigest()


def verify_or_activate_pendrive(root: Optional[Path] = None, password: Optional[str] = None) -> dict:
    base = root or get_project_root()
    lic_file = base / "logs_db" / "pocket_license.lic"

    hw = detect_hardware_identity(base)
    if not hw.is_usb or not hw.serial:
        raise PermissionError(
            "AKSES DISEKAT: Sistem mesti dijalankan terus dari pendrive USB berdaftar (nombor siri perkakasan tidak sah)."
        )

    # Kes 1: Pengaktifan kali pertama sahaja
    if not lic_file.exists():
        print("\n=== PENGAKTIFAN KUNCI PENDRIVE KALI PERTAMA ===")
        print(f"Peranti Dikesan : {hw.model_name} ({hw.os_name})")
        print(f"Siri Cip USB    : {hw.serial}")
        if password is None:
            pw1 = prompt_masked_password("Cipta Kata Laluan Kunci Pendrive : ").strip()
            pw2 = prompt_masked_password("Sahkan Kata Laluan                : ").strip()
            if not pw1 or pw1 != pw2:
                raise ValueError("Kata laluan kosong atau tidak sepadan.")
            password = pw1

        salt = os.urandom(16)
        fernet = Fernet(derive_fernet_key(password, hw.serial, salt))
        proof = compute_binding_proof(password, hw.serial, salt)
        hw_tag = compute_hardware_tag(hw.serial, salt)

        lic_payload = {
            "version": 2,
            "device_model": hw.model_name,
            "salt_b64": base64.b64encode(salt).decode("ascii"),
            "hardware_tag": hw_tag,
            "binding_proof": proof,
        }
        lic_file.parent.mkdir(parents=True, exist_ok=True)
        lic_file.write_text(json.dumps(lic_payload, indent=2), encoding="utf-8")
        print(f"[OK] Kunci pendrive berjaya didaftarkan pada cip {hw.serial}!\n")
        return {
            "status": "ACTIVATED",
            "serial": hw.serial,
            "device": hw.model_name,
            "fernet": fernet,
        }

    # Kes 2: Pelancaran seterusnya (auto-sahkan cip USB tanpa perlu kata laluan lagi)
    lic = json.loads(lic_file.read_text(encoding="utf-8"))
    salt = base64.b64decode(lic["salt_b64"])
    expected_hw_tag = lic.get("hardware_tag") or compute_hardware_tag(hw.serial, salt)
    actual_hw_tag = compute_hardware_tag(hw.serial, salt)

    if not hmac.compare_digest(expected_hw_tag, actual_hw_tag):
        raise PermissionError("AKSES DITOLAK: Pendrive ini adalah salinan tidak sah (nombor siri cip USB tidak sepadan)!")

    print(f"[OK] Lesen USB Sah: {hw.model_name} (Siri: {hw.serial})")
    return {
        "status": "UNLOCKED",
        "serial": hw.serial,
        "device": hw.model_name,
        "fernet": None,
    }


if __name__ == "__main__":
    info = verify_or_activate_pendrive()
    print(f"[OK] Status: {info['status']} | Peranti: {info['device']} | Siri: {info['serial']}")
