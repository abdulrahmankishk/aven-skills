#!/usr/bin/env bash
# أفقي 16:9 → ريلز 9:16 بخلفية مموّهة (1080×1920)
# الاستخدام: ./reel.sh input.mp4 output.mp4
set -euo pipefail
in="${1:?input}"; out="${2:-reel.mp4}"
ffmpeg -y -i "$in" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.12[bg];\
[0:v]scale=1080:-2[fg];\
[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]" \
 -map "[v]" -map 0:a? -c:v libx264 -crf 21 -preset veryfast -c:a aac -b:a 128k -movflags +faststart "$out"
echo "$out"
