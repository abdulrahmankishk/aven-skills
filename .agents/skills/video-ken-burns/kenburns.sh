#!/usr/bin/env bash
# صورة ثابتة → مقطع بحركة كاميرا (زوم بطيء) 1080×1920
# الاستخدام: ./kenburns.sh photo.jpg 8 out.mp4  (8 = عدد الثواني)
set -euo pipefail
img="${1:?photo}"; dur="${2:-8}"; out="${3:-kenburns.mp4}"
frames=$((dur*25))
ffmpeg -y -loop 1 -i "$img" -t "$dur" -filter_complex "\
scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,\
zoompan=z='min(zoom+0.0009,1.25)':d=$frames:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25,\
format=yuv420p" -c:v libx264 -crf 21 -preset veryfast -movflags +faststart "$out"
echo "$out"
