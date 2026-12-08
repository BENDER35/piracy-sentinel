#!/usr/bin/env bash
# Compila un ejecutable macOS con PyInstaller. Debe ejecutarse EN macOS.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
ARCH="$(uname -m)"
case "$ARCH" in
  x86_64) ARCH="x86_64" ;;
  arm64)  ARCH="arm64" ;;
esac
NAME="piracy-sentinel-${VERSION}-macos-${ARCH}"

PY="${PYTHON:-}"
if [ -z "$PY" ]; then
  if [ -x .venv/bin/python ]; then PY=".venv/bin/python"; else
    python3 -m venv .venv && PY=".venv/bin/python"
  fi
fi
"$PY" -m pip install --quiet --upgrade pyinstaller
"$PY" -m PyInstaller --clean --noconfirm --onefile \
  --name "$NAME" \
  --add-data "data/indicators.json:data" \
  --hidden-import sqlite3 \
  piracy_sentinel.py

mkdir -p dist
echo "Ejecutable: dist/$NAME"
"dist/$NAME" self-test
