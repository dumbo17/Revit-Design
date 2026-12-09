#!/usr/bin/env bash
# Menggabungkan design/00-fondasi.md + semua design/fitur-*.md menjadi build/design.md.
# Fitur baru ikut otomatis selama nama berkasnya mengikuti pola fitur-NN-nama.md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/build/design.md"
mkdir -p "$ROOT/build"

shopt -s nullglob
FITUR=("$ROOT"/design/fitur-*.md)   # glob bash sudah terurut; nomor dua digit menjaga urutan

{
  cat "$ROOT/design/00-fondasi.md"
  printf '\n\n---\n\n# Lampiran: Desain per fitur\n'
  for f in "${FITUR[@]}"; do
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
for f in "${FITUR[@]}"; do echo "  + $(basename "$f")"; done
