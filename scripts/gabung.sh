#!/usr/bin/env bash
# Menggabungkan design/00-fondasi.md + design/fitur-*.md menjadi build/design.md
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/build/design.md"
mkdir -p "$ROOT/build"

{
  cat "$ROOT/design/00-fondasi.md"
  printf '\n\n---\n\n# Lampiran: Desain per fitur\n'
  for f in $(ls "$ROOT"/design/fitur-*.md | sort); do
    printf '\n\n---\n\n'
    # Turunkan semua judul satu level (di luar blok kode)
    awk '
      /^```/ { inblock = !inblock; print; next }
      !inblock && /^#{1,5} / { print "#" $0; next }
      { print }
    ' "$f"
  done
} > "$OUT"

echo "Selesai: $OUT"
