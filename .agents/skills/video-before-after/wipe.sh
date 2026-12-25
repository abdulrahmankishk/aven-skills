#!/usr/bin/env bash
# قبل/بعد: مسحة أفقية من النص لليمين بين صورتين (تخرج 1080×1350 للفيد)
# الاستخدام: ./wipe.sh before.jpg after.jpg out.mp4
set -euo pipefail
a="${1:?before}"; b="${2:?after}"; out="${3:-wipe.mp4}"
ffmpeg -y -loop 1 -i "$a" -loop 1 -i "$b" -filter_complex "\
[0:v]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,setsar=1[va];\
[1:v]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,setsar=1[vb];\
[vb][va]xfade=transition=wipeleft:duration=2:offset=1.5,format=yuv420p[v]" \
 -map "[v]" -t 5 -r 25 -c:v libx264 -crf 20 -preset veryfast "$out"
echo "$out"
