#!/usr/bin/env bash
# صور + موسيقى → فيديو 9:16 (كل صورة 3 ثواني مع حركة بسيطة)
# الاستخدام: ./slideshow.sh "img1.jpg img2.jpg img3.jpg" music.mp3 out.mp4
set -euo pipefail
imgs="${1:?images}"; music="${2:-}"; out="${3:-slideshow.mp4}"
args=(); n=0
for f in $imgs; do args+=(-loop 1 -t 3 -i "$f"); n=$((n+1)); done
fc=""; for i in $(seq 0 $((n-1))); do fc+="[$i:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v$i];"; done
fc+=""; for i in $(seq 0 $((n-1))); do fc+="[v$i]"; done
fc+="concat=n=$n:v=1:a=0,format=yuv420p[v]"
if [ -n "$music" ]; then
  ffmpeg -y "${args[@]}" -i "$music" -filter_complex "$fc" -map "[v]" -map "$n:a" \
    -c:v libx264 -crf 22 -preset veryfast -c:a aac -b:a 128k -shortest "$out"
else
  ffmpeg -y "${args[@]}" -filter_complex "$fc" -map "[v]" \
    -c:v libx264 -crf 22 -preset veryfast "$out"
fi
echo "$out"
