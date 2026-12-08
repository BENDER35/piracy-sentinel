#!/usr/bin/env bash
# Compila un ejecutable Linux portable con PyInstaller.
# Por defecto usa Docker (ubuntu:22.04) para enlazar contra una glibc antigua
# y evitar instrucciones AVX2 que fallan en CPUs antiguas.
# Si Docker no está disponible, compila en un entorno virtual local.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
ARCH="$(uname -m)"
case "$ARCH" in
  x86_64|amd64) ARCH="x86_64" ;;
  aarch64|arm64) ARCH="arm64" ;;
esac
NAME="piracy-sentinel-${VERSION}-linux-${ARCH}"

if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  echo "==> Compilando en contenedor ubuntu:22.04 (portable)"
  HOST_UID="$(id -u)"
  HOST_GID="$(id -g)"
  docker run --rm -v "$PWD:/src" -w /src \
    -e HOST_UID="$HOST_UID" -e HOST_GID="$HOST_GID" \
    ubuntu:22.04 bash -lc "
    apt-get update -qq &&
    DEBIAN_FRONTEND=noninteractive apt-get install -y -qq python3 python3-pip binutils >/dev/null &&
    python3 -m pip install -q --upgrade 'pyinstaller==6.11.1' &&
    python3 -m PyInstaller --clean --noconfirm --onefile \
      --name '$NAME' \
      --add-data 'data/indicators.json:data' \
      --hidden-import sqlite3 \
      piracy_sentinel.py &&
    chown -R \"\$HOST_UID:\$HOST_GID\" dist build
  "
else
  echo "==> Docker no disponible; compilando localmente"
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
fi

echo "Ejecutable: dist/$NAME"
"dist/$NAME" self-test
