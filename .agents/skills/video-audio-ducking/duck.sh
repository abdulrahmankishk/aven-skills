#!/usr/bin/env bash
# خفض الموسيقى تلقائيًا تحت الكلام (sidechain compress)
# الاستخدام: ./duck.sh voice.mp4 music.mp3 out.mp4
set -euo pipefail
voice="${1:?voice}"; music="${2:?music}"; out="${3:-ducked.mp4}"
ffmpeg -y -i "$voice" -stream_loop -1 -i "$music" -filter_complex "\
[1:a]volume=0.35[mus];\
[mus][0:a]sidechaincompress=threshold=0.06:ratio=8:attack=5:release=350[duck];\
[0:a][duck]amix=inputs=2:duration=first:dropout_transition=2[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest "$out"
echo "$out"
