#!/usr/bin/env python3
"""ar_filler.py - كشف حشو الكلام المصري جوه الجُمل (إممم / آآ / يعني) مع التوقيت.

    python3 ar_filler.py transcript.srt
    python3 ar_filler.py transcript.srt --json

الفكرة: deadair.py بيمسك الكيو اللي كله حشو بس. الملف ده بيمسك الحشو اللي في نص الجملة،
وبيطلع تايم كود لكل واحدة عشان تقصها بإيدك في المونتاج. مفيش قص تلقائي.
"""
import json, re, sys

WORDS = ["إممم", "اممم", "إمم", "امم", "آآآ", "آآ", "ااا", "يعني", "بصراحة", "زي ما قلت"]

def parse_ts(s):
    s = s.strip().replace(",", "."); p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])

def load(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    if path.endswith(".json"):
        d = json.loads(raw); segs = d.get("segments", d if isinstance(d, list) else [])
        return [(float(s["start"]), float(s["end"]), (s.get("text") or "").strip()) for s in segs]
    cues, cur = [], None
    for line in raw.splitlines():
        m = re.match(r"\s*(\d[\d:.,]+)\s*-->\s*(\d[\d:.,]+)", line)
        if m: cur = [parse_ts(m.group(1)), parse_ts(m.group(2)), []]; cues.append(cur)
        elif cur is not None and line.strip() and not line.strip().isdigit(): cur[2].append(line.strip())
    return [(a, b, " ".join(t)) for a, b, t in cues if t]

def main():
    a = [x for x in sys.argv[1:] if x != "--json"]
    as_json = "--json" in sys.argv[1:]
    if not a: print(__doc__); sys.exit(1)
    raw_hits = []
    for s, e, t in load(a[0]):
        for w in sorted(WORDS, key=len, reverse=True):          # الأطول الأول
            for m in re.finditer(re.escape(w), t):
                raw_hits.append((s, e, m.start(), m.end(), w, t))
    hits, taken = [], []
    for s, e, a0, a1, w, t in raw_hits:                          # شيل التطابق المتداخل
        if any(s == ps and not (a1 <= pa0 or a0 >= pa1) for ps, pa0, pa1 in taken): continue
        taken.append((s, a0, a1))
        hits.append({"start": round(s, 2), "end": round(e, 2), "word": w, "cue": t[:60]})
    if as_json: print(json.dumps(hits, ensure_ascii=False, indent=1)); return
    if not hits: print("\n  مفيش حشو مصري في الترانسكريبت ده.\n"); return
    print(f"\n  {len(hits)} حشو في {len(set(h['cue'] for h in hits))} جملة\n")
    for h in hits: print(f"  {h['start']:>7.2f}s  «{h['word']}»   {h['cue']}")
    print("\n  دي مشاهد للمونتاج، مفيش قص تلقائي.\n")

if __name__ == "__main__": main()
