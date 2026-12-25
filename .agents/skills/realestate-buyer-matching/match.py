#!/usr/bin/env python3
"""مطابقة طلب مشتري بوحدات متاحة → أفضل ٥ + إكسل.
  python3 match.py buyers.csv listings.csv out.xlsx
"""
import sys, pandas as pd
def score(b, l):
    s = 0
    if str(b["area"]).strip() in str(l["area"]): s += 40
    if b["budget"] and l["price"] <= b["budget"]: s += 30
    elif b["budget"] and l["price"] <= b["budget"] * 1.1: s += 15
    if b["size_min"] <= l["size"] <= b["size_max"]: s += 20
    elif b["size_min"] * 0.9 <= l["size"] <= b["size_max"] * 1.1: s += 10
    if b["rooms"] and l["rooms"] >= b["rooms"]: s += 10
    return min(s, 100)
def main():
    buyers = pd.read_csv(sys.argv[1]); listings = pd.read_csv(sys.argv[2])
    out = sys.argv[3] if len(sys.argv) > 3 else "matches.xlsx"
    rows = []
    for _, b in buyers.iterrows():
        scored = listings.copy()
        scored["score"] = scored.apply(lambda l: score(b, l), axis=1)
        top = scored.sort_values("score", ascending=False).head(5)
        for _, l in top.iterrows():
            rows.append({"buyer": b["name"], "ref": l["ref"], "area": l["area"], "type": l["type"],
                         "size": l["size"], "price": l["price"], "m2": round(l["price"] / l["size"]),
                         "score": l["score"], "concern": "" if l["score"] >= 70 else "سعر/مساحة مش مطابق تمامًا"})
        print(f"{b['name']}: أفضل {top.iloc[0]['ref']} بدرجة {top.iloc[0]['score']}")
    pd.DataFrame(rows).to_excel(out, index=False)
    print(f"\n{out} · {len(rows)} صف")
if __name__ == "__main__":
    main()
