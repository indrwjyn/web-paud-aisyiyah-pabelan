#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Penggunaan: ./scripts/simpan.sh \"pesan commit yang jelas\""
  exit 1
fi

PESAN="$1"
BRANCH=$(git branch --show-current)

# Pastikan file .env tidak ikut ter-stage
if git ls-files --error-unmatch .env >/dev/null 2>&1; then
  echo "BAHAYA: File .env terdeteksi di indeks Git! Hapus dulu dengan: git rm --cached .env"
  exit 1
fi

echo "=== Status Perubahan ==="
git status --short

git add -A

if git diff --cached --quiet; then
  echo "Tidak ada perubahan baru untuk di-commit."
  exit 0
fi

git commit -m "$PESAN"
git push -u origin "$BRANCH"

echo "=== Berhasil commit & push ke origin/$BRANCH ==="