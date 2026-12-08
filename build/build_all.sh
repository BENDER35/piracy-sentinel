#!/usr/bin/env bash
# Compila todos los artefactos posibles desde Linux:
#  - Linux nativo (PyInstaller)
#  - Windows vía Docker (PyInstaller-windows)
#  - Paquete .pyz multiplataforma
# macOS debe compilarse en macOS o vía GitHub Actions.
set -uo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
mkdir -p dist

echo "==> Linux nativo"
./build/build_linux.sh || echo "[aviso] Falló la compilación Linux."

echo "==> Paquete Python multiplataforma (.pyz)"
./build/make_pyz.sh || echo "[aviso] Falló la creación del .pyz."

echo "==> Windows vía Docker"
if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  ./build/build_windows_docker.sh || echo "[aviso] Falló la compilación Windows en Docker."
else
  echo "[aviso] Docker no disponible; omitiendo Windows."
fi

if [ "$(uname -s)" = "Darwin" ]; then
  echo "==> macOS nativo"
  ./build/build_macos.sh || echo "[aviso] Falló la compilación macOS."
else
  echo "[info] macOS no se puede compilar desde $(uname -s). Use GitHub Actions (.github/workflows/release.yml)."
fi

echo "==> Empaquetando release"
./build/make_release_zip.sh
ls -lh dist/ || true
