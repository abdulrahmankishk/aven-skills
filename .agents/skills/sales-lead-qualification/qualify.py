#!/usr/bin/env python3
"""ترتيب الليدز بالأولوية من CSV (area, budget, timeline, cash, viewed).
  python3 qualify.py leads.csv out.xlsx
درجة 0-100: الميزانية في النطاق + المنطقة + الجدية + الدفع كاش.
"""
import sys, pandas as pd
AREAS = {"النرجس", "الطلائع", "التسعين", "ميفيدا", "جاردينيا هايتس", "التجمع الخامس", "الرحاب", "مدينتي"}
TIMELINE = {"فورًا": 40, "شهر": 32, "٣ شهور": 22, "3 شهور": 22, "٦ شهور": 12, "6 شهور": 12, "مش متحدد": 5}

def score(r):
    s = 0
    if str(r.get("area", "")).strip() in AREAS: s += 25
    b = float(r.get("budget", 0) or 0)
    s += 25 if 3_000_000 <= b <= 12_000_000 else (12 if b > 0 else 0)
    s += TIMELINE.get(str(r.get("timeline", "")).strip(), 5)
    if str(r.get("cash", "")).strip() in ("كاش", "نقدي", "yes", "نعم"): s += 10
    v = r.get("viewed", 0)
    try: v = int(v)
    except Exception: v = 0
    s += 10 if 1 <= v <= 3 else (5 if v > 3 else 0)   # شاف كتير ومش بياخد قرار = أقل
    return min(s, 100)

def main():
    src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else "qualified.xlsx"
    df = pd.read_csv(src, engine="python", on_bad_lines="skip").fillna("")
    df["score"] = df.apply(score, axis=1)
    df["priority"] = pd.cut(df["score"], [-1, 40, 65, 101], labels=["بارد", "دافي", "ساخن"])
    df = df.sort_values("score", ascending=False)
    df.to_excel(out, index=False)
    print(df[["name", "area", "budget", "timeline", "score", "priority"]].to_string(index=False))
    print(f"\n{out} · ساخن: {(df['priority']=='ساخن').sum()} · دافي: {(df['priority']=='دافي').sum()} · بارد: {(df['priority']=='بارد').sum()}")

if __name__ == "__main__":
    main()
