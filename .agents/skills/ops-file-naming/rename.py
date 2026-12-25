#!/usr/bin/env python3
"""تسمية ملفات العقار بستاندرد Aven. تجربة بدون تنفيذ افتراضيًا.
  python3 rename.py --dir ./photos --area النرجس --type فيلا --size 320 --price 8500000 [--apply]
"""
import argparse, os, re
MAP = {"النرجس": "narges", "الطلائع": "talaea", "التسعين": "90", "ميفيدا": "mivida",
       "جاردينيا هايتس": "gardinia", "الرحاب": "rehab", "مدينتي": "madinaty", "شقة": "apt", "فيلا": "villa"}
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True); ap.add_argument("--area", required=True); ap.add_argument("--type", required=True)
    ap.add_argument("--size", type=int, required=True); ap.add_argument("--price", type=int, required=True)
    ap.add_argument("--apply", action="store_true"); a = ap.parse_args()
    area = MAP.get(a.area, re.sub(r"\W+", "", a.area)); typ = MAP.get(a.type, "unit")
    base = f"{area}-{typ}-{a.size}m-{a.price//1000}k"
    files = sorted(f for f in os.listdir(a.dir) if f.lower().endswith((".jpg", ".jpeg", ".png", ".mp4", ".heic")))
    for i, f in enumerate(files, 1):
        ext = os.path.splitext(f)[1].lower()
        print(f"{f}  →  {base}-{i:02d}{ext}")
        if a.apply: os.rename(os.path.join(a.dir, f), os.path.join(a.dir, f"{base}-{i:02d}{ext}"))
    print(f"\n{len(files)} ملف · " + ("اتنفّذ" if a.apply else "تجربة بس، زوّد --apply للتنفيذ"))
if __name__ == "__main__":
    main()
