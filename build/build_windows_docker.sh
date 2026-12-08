#!/usr/bin/env bash
# Compila el .exe de Windows usando la imagen Docker de PyInstaller-Windows.
# Requiere Docker en ejecución.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
NAME="piracy-sentinel-${VERSION}-windows-x86_64"
mkdir -p dist

# La imagen usa Python 3.7/3.8 y Wine internamente. Montamos el proyecto y
# ejecutamos PyInstaller dentro del contenedor.
docker run --rm \
  -v "$PWD:/src" \
  -w /src \
  cdrx/pyinstaller-windows:python3 \
  "pip install --quiet 'pyinstaller==5.13.2' && \
   pyinstaller --clean --noconfirm --onefile \
     --name '$NAME' \
     --add-data 'data/indicators.json;data' \
     --hidden-import sqlite3 \
     piracy_sentinel.py && \
   cp 'dist/$NAME.exe' /src/dist/ 2>/dev/null || true"

echo "Esperado: dist/${NAME}.exe"
ls -lh dist/*.exe 2>/dev/null || echo "[aviso] No se generó el .exe"
