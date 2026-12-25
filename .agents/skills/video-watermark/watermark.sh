#!/usr/bin/env bash
# ووترمارك نصي بهوية Aven في الركن (شفافية 45%)
# الاستخدام: ./watermark.sh in.mp4 out.mp4 "AVEN PROPERTIES"
set -euo pipefail
in="${1:?in}"; out="${2:-wm.mp4}"; txt="${3:-AVEN PROPERTIES}"
ffmpeg -y -i "$in" -vf "drawtext=text='$txt':fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:fontsize=h/28:fontcolor=white@0.45:x=w-tw-40:y=h-th-40:shadowcolor=black@0.35:shadowx=2:shadowy=2" \
 -c:v libx264 -crf 21 -preset veryfast -c:a copy "$out"
echo "$out"
