#!/usr/bin/env python3
"""HUD نص عربي بيتفك تشفيره (ستايل SPATIAL CODE HUD) — نسخة مجانية بـPillow + ffmpeg.

بيرسم طبقة شفافة 1920×1080 فيها الكلام وهو بيتفك تشفير (خط كهرماني بيمشي من اليمين
للشمال + رموز عشوائية على الشمال)، وبعدين يركبها على الفيديو.

  python3 hud_text.py --cues cues.json --video in.mp4 --out out.mp4
  python3 hud_text.py --cues cues.json --video in.mp4 --out out.mp4 --preview 60

cues.json: [{"text":"فيلا في النرجس","start":0.5,"end":3.0,"label":"▸ INPUT.STREAM ── 01"}]
"""
import argparse, json, os, random, subprocess, sys, tempfile
sys.path.insert(0, "/downloads/skills-library")
from PIL import Image, ImageDraw, ImageFont
from lib.aven import font as aven_font

AMBER = (255, 177, 74, 255)
ORANGE = (255, 122, 26, 255)
WHITE = (255, 255, 255, 255)
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
GLYPHS = "▚░▓#%&/\\|<>[]{}=+*01"


def fit_size(d, text, max_w, start=116, minimum=56):
    s = start
    while s > minimum:
        f = aven_font(s, "Bold")
        w = d.textbbox((0, 0), text, font=f, direction="rtl", language="ar")[2]
        if w <= max_w:
            return f, w
        s -= 4
    f = aven_font(minimum, "Bold")
    return f, d.textbbox((0, 0), text, font=f, direction="rtl", language="ar")[2]


def draw_scramble(d, x0, x1, y, h, seed):
    rnd = random.Random(seed)
    fm = ImageFont.truetype(MONO, int(h * 0.62))
    x = x0
    while x < x1:
        ch = rnd.choice(GLYPHS)
        col = AMBER if rnd.random() > 0.25 else (255, 255, 255, 90)
        d.text((x, y + h * 0.18), ch, font=fm, fill=col)
        x += int(h * 0.52)


def frame_at(t, cues, W, H, fps):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    seed = int(t * fps)
    for c in cues:
        if not (c["start"] <= t <= c["end"] + 0.35):
            continue
        dur_in = 0.45
        dur_out = 0.30
        prog_in = min(1.0, max(0.0, (t - c["start"]) / dur_in))
        prog_out = min(1.0, max(0.0, (t - (c["end"] - dur_out)) / dur_out))
        if t > c["end"]:
            continue
        f, tw = fit_size(d, c["text"], 830)
        lh = int(f.size * 1.5)
        y = c.get("y", 420)
        x_right = W - 70
        # منحنى سريع في الأول (expo-out)
        rev = int(tw * (1 - (1 - prog_in) ** 3))
        if prog_out > 0:
            rev = int(rev * (1 - prog_out ** 2))
        # النص الحقيقي على طبقة منفصلة
        line = Image.new("RGBA", (tw + 8, lh), (0, 0, 0, 0))
        ld = ImageDraw.Draw(line)
        ld.text((tw, 0), c["text"], font=f, fill=WHITE, anchor="ra",
                direction="rtl", language="ar")
        mask = Image.new("L", line.size, 0)
        ImageDraw.Draw(mask).rectangle([line.size[0] - rev, 0, line.size[0], lh], fill=255)
        img.alpha_composite(Image.composite(line, Image.new("RGBA", line.size, (0, 0, 0, 0)), mask),
                            (x_right - tw, y))
        if rev < tw:
            draw_scramble(d, x_right - tw, x_right - rev, y, lh, seed)
            d.rectangle([x_right - rev - 3, y + 6, x_right - rev, y + lh - 6], fill=ORANGE)
        if c.get("label"):
            fm = ImageFont.truetype(MONO, 20)
            shown = c["label"][: max(0, int(len(c["label"]) * min(1, prog_in * 1.6)))]
            d.text((x_right, y + lh + 14), shown, font=fm, fill=(255, 177, 74, 200), anchor="ra")
            if int(t * 2) % 2 == 0:
                wpx = d.textbbox((0, 0), shown, font=fm)[2]
                d.rectangle([x_right - wpx - 12, y + lh + 14, x_right - wpx - 6, y + lh + 36],
                            fill=(255, 177, 74, 220))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", required=True)
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", default="hud.mp4")
    ap.add_argument("--fps", type=float, default=25)
    ap.add_argument("--preview", type=float, default=None,
                    help="ثانية معينة تطلع صورة PNG بدل الفيديو (للمراجعة)")
    a = ap.parse_args()
    cues = json.load(open(a.cues))
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=width,height,duration",
                            "-of", "csv=p=0", a.video], capture_output=True, text=True)
    parts = probe.stdout.strip().split(",")
    W, H = int(parts[0]), int(parts[1])
    dur = float(parts[2]) if len(parts) > 2 and parts[2] else 10.0
    if a.preview is not None:
        f = frame_at(a.preview, cues, W, H, a.fps)
        bg = Image.new("RGBA", (W, H), (12, 12, 12, 255))
        bg.alpha_composite(f)
        bg.convert("RGB").save(a.out)
        print(a.out)
        return
    tmp = tempfile.mkdtemp()
    n = int(dur * a.fps)
    for i in range(n):
        frame_at(i / a.fps, cues, W, H, a.fps).save(os.path.join(tmp, f"{i:05d}.png"))
    subprocess.run(["ffmpeg", "-y", "-i", a.video, "-framerate", str(a.fps),
                    "-i", os.path.join(tmp, "%05d.png"),
                    "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto",
                    "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                    "-c:a", "copy", a.out], check=True, capture_output=True)
    print(f"{a.out} · {n} فريم · {os.path.getsize(a.out)//1024} KB")


if __name__ == "__main__":
    main()
