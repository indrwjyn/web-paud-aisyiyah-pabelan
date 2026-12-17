#!/usr/bin/env bash
set -euo pipefail

BRANCH=$(git branch --show-current)

echo "=== Sinkronisasi Awal Sesi (Branch: $BRANCH) ==="

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "Peringatan: Ada perubahan yang belum di-commit. Commit atau stash dulu sebelum pull."
  git status --short
  exit 1
fi

git fetch origin

if git show-ref --verify --quiet "refs/remotes/origin/$BRANCH"; then
  echo "Menarik update terbaru dari origin/$BRANCH..."
  git pull --rebase origin "$BRANCH"
else
  echo "Branch '$BRANCH' belum ada di remote. Melewati git pull."
fi

if [ "$BRANCH" != "main" ] && git show-ref --verify --quiet "refs/remotes/origin/main"; then
  echo "Info: Jika butuh update terbaru dari main, jalankan: git rebase origin/main"
fi

echo "Selesai! Siap mulai ngoding."