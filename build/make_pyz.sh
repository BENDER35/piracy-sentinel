#!/usr/bin/env bash
# Crea un paquete .pyz ejecutable en cualquier sistema con Python 3.8+.
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${VERSION:-1.0.0}"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

cp piracy_sentinel.py "$STAGE/__main__.py"
mkdir -p "$STAGE/data"
cp data/indicators.json "$STAGE/data/indicators.json"

mkdir -p dist
OUT="dist/piracy_sentinel-${VERSION}.pyz"
python3 -m zipapp "$STAGE" --python "/usr/bin/env python3" --output "$OUT" --compress
chmod +x "$OUT"
echo "Paquete: $OUT"
python3 "$OUT" self-test | tail -2
