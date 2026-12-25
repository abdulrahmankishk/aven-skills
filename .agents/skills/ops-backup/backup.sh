#!/usr/bin/env bash
# نسخة احتياطية مضغوطة للمكتبة والمخرجات، مع الاحتفاظ بآخر 7 نسخ
set -euo pipefail
SRC="${1:-/downloads/skills-library}"
DEST="${2:-/downloads/backups}"
mkdir -p "$DEST"
stamp=$(date +%Y%m%d-%H%M)
tar -czf "$DEST/skills-library-$stamp.tar.gz" -C "$(dirname "$SRC")" "$(basename "$SRC")" 2>/dev/null
ls -t "$DEST"/skills-library-*.tar.gz | tail -n +8 | xargs -r rm --
echo "$DEST/skills-library-$stamp.tar.gz"
