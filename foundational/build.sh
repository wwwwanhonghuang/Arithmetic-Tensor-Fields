#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1797321600
export FORCE_SOURCE_DATE=1

echo "[1/5] LuaLaTeX pass 1..."
lualatex -interaction=nonstopmode -halt-on-error manuscript.tex > /dev/null

echo "[2/5] BibTeX pass..."
bibtex manuscript

echo "[3/5] LuaLaTeX pass 2..."
lualatex -interaction=nonstopmode -halt-on-error manuscript.tex > /dev/null

echo "[4/5] LuaLaTeX pass 3..."
lualatex -interaction=nonstopmode -halt-on-error manuscript.tex > /dev/null

echo "[5/5] LuaLaTeX pass 4 (final cross-reference and bit-identical seal)..."
lualatex -interaction=nonstopmode -halt-on-error manuscript.tex > /dev/null

cp manuscript.pdf "Arithmetic Tensor Fields.pdf"
echo "Build complete. Synced Arithmetic Tensor Fields.pdf ($(pdfinfo manuscript.pdf | awk '/Pages:/ {print $2}') pages)."
sha256sum manuscript.pdf "Arithmetic Tensor Fields.pdf"
