---
name: montage-ffmpeg-whatsapp-subtitles
description: 'FFmpeg 9:16 & WhatsApp recipes'
---

# FFmpeg Video Editing & WhatsApp Export Recipes

Use this skill for hands-on local video editing tasks with `ffmpeg` and `ffprobe`.

## 1. Probe Any Clip First
```bash
ffprobe -v error -show_entries format=duration,size,bit_rate \
  -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate \
  -show_entries stream_tags=rotate -of json input.mp4
```

## 2. Cut / Trim (Fast Accurate Re-encode)
```bash
ffmpeg -i input.mp4 -ss 00:00:03.500 -to 00:00:48.000 \
  -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart trimmed.mp4
```

## 3. Convert Horizontal (16:9) to Vertical Reel (9:16, 1080x1920)
Center-crop cleanly for Reels/TikTok/Shorts:
```bash
ffmpeg -i input.mp4 \
  -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920" \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k reel.mp4
```

## 4. Clean Voice Loudness (-14 LUFS for Social)
```bash
ffmpeg -i input.mp4 -c:v copy \
  -af "highpass=f=80,loudnorm=I=-14:TP=-1.0:LRA=11" \
  -c:a aac -b:a 128k normalized.mp4
```

## 5. Subtle Warm Real-Estate Color Polish
```bash
ffmpeg -i input.mp4 \
  -vf "eq=contrast=1.05:brightness=0.02:saturation=1.08,unsharp=5:5:0.4:5:5:0.0" \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy graded.mp4
```

## 6. Detect Silence Gaps (`>= 400ms` cut candidates)
```bash
ffmpeg -i input.mp4 -af silencedetect=noise=-32dB:d=0.4 -f null - 2>&1 | grep silence_
```

## 7. WhatsApp Compression (Target ~12–15 MB)
For a clip of duration `D` seconds, calculate video bitrate:
`target_kbps = int((14 * 8192) / D) - 96`
```bash
ffmpeg -i input.mp4 \
  -vf "scale='min(720,iw)':-2" \
  -c:v libx264 -preset medium -b:v 1500k -maxrate 1800k -bufsize 3000k \
  -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart whatsapp.mp4
```

## 8. Burn Subtitles (.srt / .ass)
```bash
ffmpeg -i input.mp4 -vf "subtitles=captions.srt:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2,MarginV=120'" \
  -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy captioned.mp4
```
> Note for Arabic RTL: test 3 seconds first to confirm ligature shaping and RTL ordering. If letters are disconnected, render transparent PNG caption frames with Pillow + `libraqm` and overlay them.
