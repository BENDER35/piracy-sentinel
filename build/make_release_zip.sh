#!/usr/bin/env bash
# Empaqueta el código fuente, documentación y binarios en un ZIP de release.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
OUT="dist/piracy-sentinel-${VERSION}-release.zip"
mkdir -p dist

if command -v zip >/dev/null 2>&1; then
  rm -f "$OUT"
  zip -r -q "$OUT" \
    piracy_sentinel.py \
    data \
    docs \
    tests \
    build \
    scripts \
    README.md README.es.md README.en.md README.ast.md README.ca.md README.an.md \
    GUIA_DIDACTICA.es.md GUIA_DIDACTICA.en.md GUIA_DIDACTICA.ast.md \
    GUIA_DIDACTICA.ca.md GUIA_DIDACTICA.an.md \
    LICENSE .gitignore pyproject.toml \
    -x "*/__pycache__/*" "*.pyc" ".git/*"
  # Añade los binarios ya compilados, si existen.
  for f in dist/piracy-sentinel-*; do
    case "$f" in
      *release.zip) ;;
      *) [ -f "$f" ] && zip -j -q "$OUT" "$f" ;;
    esac
  done
  echo "Release: $OUT"
  ls -lh "$OUT"
else
  echo "[error] 'zip' no está disponible. Instálelo o use GitHub Actions." >&2
  exit 1
fi
