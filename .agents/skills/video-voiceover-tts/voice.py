#!/usr/bin/env python3
"""تعليق صوتي عربي مجاني (edge-tts) + خفض الموسيقى تحته.

  python3 voice.py --text "فيلا للبيع في النرجس" --out vo.mp3
  python3 voice.py --text "..." --video clip.mp4 --music music.mp3 --out final.mp4
أصوات: ar-EG-ShakirNeural (راجل) · ar-EG-SalmaNeural (ست)
"""
import argparse, asyncio, os, subprocess
import edge_tts

VOICES = {"male": "ar-EG-ShakirNeural", "female": "ar-EG-SalmaNeural"}


def tts(text, voice, rate, out):
    async def run():
        c = edge_tts.Communicate(text, VOICES[voice], rate=rate)
        await c.save(out)
    asyncio.run(run())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--voice", default="male", choices=list(VOICES))
    ap.add_argument("--rate", default="+0%")
    ap.add_argument("--out", default="vo.mp3")
    ap.add_argument("--video")
    ap.add_argument("--music")
    a = ap.parse_args()
    tts(a.text, a.voice, a.rate, a.out)
    print(f"{a.out} · {os.path.getsize(a.out)//1024} KB")
    if a.video:
        final = a.out.rsplit(".", 1)[0] + "-final.mp4"
        if a.music:
            subprocess.run(["bash", "video/05-audio-ducking/duck.sh", a.video, a.music,
                            "/tmp/_duck.mp4"], check=True)
            subprocess.run(["ffmpeg", "-y", "-i", "/tmp/_duck.mp4", "-i", a.out,
                            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-shortest", final],
                           check=True, capture_output=True)
        else:
            subprocess.run(["ffmpeg", "-y", "-i", a.video, "-i", a.out, "-map", "0:v",
                            "-map", "1:a", "-c:v", "copy", "-shortest", final],
                           check=True, capture_output=True)
        print(final)


if __name__ == "__main__":
    main()
