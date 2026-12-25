#!/usr/bin/env python3
"""يخطط كاروسيل Aven و(اختياريًا) يرسمه.
  python3 plan.py --topic "أسعار النرجس" --points "المتر بـ26 ألف|٣ مشاريع جديدة|الفرق بين التشطيبات" --keyword سعر --render --photo ../../assets/test_room.jpg
"""
import argparse, json, subprocess, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def build(a):
    slides = [{"n": 1, "type": "cover", "headline": a.topic,
               "sub": a.hook or "بأرقام من عروض فعلية، مش إعلانات"}]
    for i, p in enumerate(a.points.split("|"), start=2):
        slides.append({"n": i, "type": "item", "label": f"السلايد {i} / {len(a.points.split('|'))+2}",
                       "headline": p.strip(), "sub": "رقم + سبب واحد بس"})
    slides.append({"n": len(slides)+1, "type": "cta", "headline": "تحب التقرير كامل؟",
                   "sub": f"ابعت «{a.keyword}» في الرسايل وأنا أبعتلك الأرقام.", "keyword": a.keyword})
    return slides

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", required=True); ap.add_argument("--points", required=True)
    ap.add_argument("--keyword", default="سعر"); ap.add_argument("--hook", default="")
    ap.add_argument("--render", action="store_true"); ap.add_argument("--photo", default=f"{ROOT}/assets/test_room.jpg")
    ap.add_argument("--price", type=float, default=0); ap.add_argument("--phone", default="")
    ap.add_argument("--out", default="carousel-aven"); a = ap.parse_args()
    slides = build(a)
    print(f"# خطة كاروسيل: {a.topic} ({len(slides)} سلايد)\n")
    for s in slides:
        print(f"**{s['n']}. {s['type']}** — {s['headline']}" + (f"\n   ↳ {s.get('sub','')}" if s.get("sub") else ""))
    open(f"{a.out}-plan.json", "w").write(json.dumps(slides, ensure_ascii=False, indent=1))
    print(f"\nالخطة اتحفظت: {a.out}-plan.json")
    if a.render:
        cmd = [sys.executable, f"{ROOT}/marketing/01-carousel-instagram/carousel.py", "--photo", a.photo,
               "--title", a.topic, "--bullets", "|".join(p.strip() for p in a.points.split("|")),
               "--name", a.out]
        if a.price: cmd += ["--price", str(a.price)]
        if a.phone: cmd += ["--phone", a.phone]
        print("بيرسم...", " ".join(cmd[-6:]))
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()
