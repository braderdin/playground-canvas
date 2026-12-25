#!/usr/bin/env bash
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

PY_BIN="$SCRIPT_DIR/runtime/python_linux/python/bin/python3"
if [ ! -x "$PY_BIN" ]; then
    echo "[RALAT] runtime/python_linux/python/bin/python3 tidak ditemui!"
    exit 1
fi

echo "========================================================"
echo "  AI POCKET LAB - OFFLINE PORTABLE ENGINE (LINUX)"
echo "========================================================"

(
  sleep 3
  if command -v xdg-open >/dev/null 2>&1; then
    xdg-open "http://127.0.0.1:18080" >/dev/null 2>&1 || true
  fi
) &

exec "$PY_BIN" "$SCRIPT_DIR/app/server.py"
