#!/usr/bin/env bash
# ضغط فيديو لفيديو واتساب (720p، أقل من 16 ميجا في الغالب)
# الاستخدام: ./compress.sh in.mp4 out.mp4
set -euo pipefail
in="${1:?in}"; out="${2:-small.mp4}"
ffmpeg -y -i "$in" -vf "scale=-2:720" -c:v libx264 -crf 28 -preset slow \
 -maxrate 1800k -bufsize 3600k -c:a aac -b:a 96k -movflags +faststart "$out"
ls -lh "$out" | awk '{print $9, $5}'
