#!/usr/bin/env python3
"""HTML/CSS → فيديو عبر Chrome headless (بدون After Effects وبدون GPU).

الصفحة بتقرا ?t= (ثانية) وترسم الحالة عند اللحظة دي، والسكربت بيصوّر كل فريم
ويجمّعهم ffmpeg. دي نفس تقنية الـHUD في دليل SPATIAL CODE HUD.

  python3 render.py --html hud.html --out hud.mp4 --dur 4 --fps 25 --w 1920 --h 1080
  python3 render.py --html hud.html --out frame.png --t 1.5
"""
import argparse, os, subprocess, sys, tempfile, shutil

CHROME = shutil.which("google-chrome") or shutil.which("chromium")


def shot(html, t, out_png, w, h):
    url = f"file://{os.path.abspath(html)}?t={t:.3f}"
    cmd = [CHROME, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
           "--allow-file-access-from-files", "--force-device-scale-factor=1",
           f"--window-size={w},{h}", "--virtual-time-budget=2500",
           f"--screenshot={out_png}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not os.path.exists(out_png):
        raise SystemExit(f"فشل التصوير: {r.stderr[-400:]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--out", default="out.mp4")
    ap.add_argument("--dur", type=float, default=4)
    ap.add_argument("--fps", type=float, default=25)
    ap.add_argument("--w", type=int, default=1920)
    ap.add_argument("--h", type=int, default=1080)
    ap.add_argument("--t", type=float, default=None, help="فريم واحد بس عند الثانية دي")
    ap.add_argument("--audio", default=None)
    a = ap.parse_args()
    if not CHROME:
        raise SystemExit("مفيش Chrome — السكربت محتاج google-chrome أو chromium")
    if a.t is not None:
        shot(a.html, a.t, a.out, a.w, a.h)
        print(a.out)
        return
    tmp = tempfile.mkdtemp()
    n = int(a.dur * a.fps)
    for i in range(n):
        shot(a.html, i / a.fps, os.path.join(tmp, f"{i:05d}.png"), a.w, a.h)
        if i % 10 == 0:
            print(f"{i}/{n}", file=sys.stderr)
    cmd = ["ffmpeg", "-y", "-framerate", str(a.fps), "-i", os.path.join(tmp, "%05d.png")]
    if a.audio:
        cmd += ["-i", a.audio, "-c:a", "aac", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", a.out]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"{a.out} · {n} فريم · {os.path.getsize(a.out)//1024} KB")


if __name__ == "__main__":
    main()
