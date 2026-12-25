#!/usr/bin/env bash
# تشغيل اليوميّات محليًا (بدون سيرفر): تقرير أسعار + ملخص أخبار + نسخة احتياطية
set -euo pipefail
LIB="/downloads/skills-library"
cd "$LIB"
echo "== 1) ملخص السوق"; python3 research/03-market-digest/feeds.py --out output/digest.md || true
echo "== 2) نسخة احتياطية"; bash ops/03-backup/backup.sh || true
echo "== تم. للتشغيل اليومي في كرون:"
echo "0 8 * * * /bin/bash $LIB/automation/02-local-cron/run_daily.sh >> /tmp/aven-daily.log 2>&1"
