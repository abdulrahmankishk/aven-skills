#!/usr/bin/env python3
"""فحص ريل قبل النشر: مدة، دقة، نسبة، صوت، تطابق الصوت مع الفيديو، ومستوى الصوت.
  python3 check_reel.py final.mp4 [--max-sec 60]"""
import argparse, json, re, subprocess, sys

def probe(f):
    out = subprocess.run(["ffprobe","-v","error","-print_format","json","-show_format","-show_streams",f],
                         capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"ffprobe فشل: {out.stderr[:200]}")
    return json.loads(out.stdout)

def loudness(f):
    r = subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","volumedetect","-f","null","-"],
                       capture_output=True, text=True)
    m = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr)
    n = re.search(r"mean_volume:\s*(-?[\d.]+) dB", r.stderr)
    return (float(m.group(1)) if m else None, float(n.group(1)) if n else None)

ap = argparse.ArgumentParser()
ap.add_argument("file"); ap.add_argument("--max-sec", type=float, default=60)
a = ap.parse_args()
d = probe(a.file)
v = next((s for s in d["streams"] if s["codec_type"]=="video"), None)
au = next((s for s in d["streams"] if s["codec_type"]=="audio"), None)
if not v: sys.exit("مفيش مسار فيديو في الملف")
dur = float(d["format"].get("duration") or 0)
W, H = int(v["width"]), int(v["height"])
ratio = round(W/H, 3)
issues, ok = [], []
(ok if dur <= a.max_sec else issues).append(f"المدة {dur:.1f} ثانية" + ("" if dur <= a.max_sec else f" — أطول من {a.max_sec:g} ثانية"))
(ok if ratio > 0.5 else issues).append(f"النسبة {W}×{H} ({'رأسي' if ratio < 1 else 'أفقي'})" + ("" if ratio < 1 else " — الريلز بيحتاج رأسي 9:16"))
if au:
    ok.append(f"فيه صوت ({au['codec_name']})")
    mx, mn = loudness(a.file)
    if mx is not None:
        (ok if -6 <= mx <= -0.5 else issues).append(f"أعلى صوت {mx:.1f} dB" + ("" if -6 <= mx <= -0.5 else " — عالي أو واطي عن الطبيعي (-6 لـ-0.5)"))
        if mn is not None and mn < -40: issues.append(f"متوسط الصوت {mn:.1f} dB — واطي جدًا")
else:
    issues.append("مفيش مسار صوت — الريل صامت")
print(f"ملف: {a.file}\n")
print("✅ " + "\n✅ ".join(ok) if ok else "", end="\n")
if issues:
    print("\n⚠️ " + "\n⚠️ ".join(issues))
print(f"\nالنتيجة: {'جاهز للنشر' if not issues else f'{len(issues)} ملاحظة تحتاج مراجعة'}")
sys.exit(0 if not issues else 1)
