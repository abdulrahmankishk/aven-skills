#!/usr/bin/env python3
"""يطلع البيان بفورم Aven (النقطة الخضراء).
  python3 format.py --type شقة --area النرجس --size 180 --rooms 3 --baths 2 --price 4200000 --phone 01065637798
"""
import argparse
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True); ap.add_argument("--area", required=True)
    ap.add_argument("--size", type=float, required=True); ap.add_argument("--rooms", type=int, default=0)
    ap.add_argument("--baths", type=int, default=0); ap.add_argument("--price", type=float, required=True)
    ap.add_argument("--extra", default=""); ap.add_argument("--phone", required=True)
    a = ap.parse_args()
    out = [f"🟢 {a.type} {a.area}", f"• المساحة: {a.size:,.0f} م"]
    if a.rooms: out.append(f"• الغرف: {a.rooms}")
    if a.baths: out.append(f"• الحمامات: {a.baths}")
    if a.extra: out.append(f"• {a.extra}")
    out += [f"• السعر: {a.price:,.0f} جنيه", f"• للتواصل: {a.phone}"]
    print("\n".join(out))
if __name__ == "__main__":
    main()
