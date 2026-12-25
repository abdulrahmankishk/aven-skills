#!/usr/bin/env python3
"""يبني SRT من كيوز JSON ويدمجه في الفيديو (سبتايتل محروق).

  python3 subs.py --cues cues.json --video in.mp4 --out out.mp4
  cues.json: [{"start":"00:00:01.000","end":"00:00:04.000","text":"النص"}]
"""
import argparse, json, os, subprocess, tempfile
import pysubs2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", default="subtitled.mp4")
    ap.add_argument("--size", type=int, default=26)
    a = ap.parse_args()
    def to_ms(t):
        p = [float(x) for x in t.replace(",", ".").split(":")]
        while len(p) < 3:
            p.insert(0, 0)
        return int(((p[0] * 60 + p[1]) * 60 + p[2]) * 1000)

    subs = pysubs2.SSAFile()
    for c in json.load(open(a.cues)):
        subs.append(pysubs2.SSAEvent(start=to_ms(c["start"]), end=to_ms(c["end"]),
                                     text=c["text"]))
    tmp = tempfile.mktemp(suffix=".ass")
    subs.save(tmp, format_="ass")
    style = (f"FontName=Noto Kufi Arabic,FontSize={a.size},PrimaryColour=&H00FFFFFF,"
             "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60")
    # نعيد التنسيق لأن pysubs2 بيحط ستايل افتراضي صغير
    txt = open(tmp).read().replace("Style: Default,", "Style: Default," + style + ",", 1)
    open(tmp, "w").write(txt)
    subprocess.run(["ffmpeg", "-y", "-i", a.video,
                    "-vf", f"subtitles={tmp}", "-c:a", "copy", a.out],
                   check=True, capture_output=True)
    print(f"{a.out} · {os.path.getsize(a.out)//1024} KB")


if __name__ == "__main__":
    main()
