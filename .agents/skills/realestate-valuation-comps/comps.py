#!/usr/bin/env python3
"""تسعير بالمقارنة: يقارن عقار بسعر المتر في منطقته ويطلع نطاق سعر مقترح.

  python3 comps.py listings.csv --area النرجس --size 300 --type فيلا
"""
import argparse
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--area", required=True)
    ap.add_argument("--size", type=float, required=True)
    ap.add_argument("--type", default=None)
    ap.add_argument("--adjust", type=float, default=0.0,
                    help="تعديل يدوي على سعر المتر (٪) للحالة/التشطيب")
    a = ap.parse_args()
    df = pd.read_csv(a.csv, engine="python", on_bad_lines="skip")
    df["price_m2"] = df["price"] / df["size"]
    sub = df[df["area"] == a.area]
    if a.type:
        sub = sub[sub["type"] == a.type]
    if len(sub) < 2:
        print(f"مقارنات قليلة في {a.area} ({len(sub)}) — النتيجة تقديرية جدًا")
    if sub.empty:
        raise SystemExit("مفيش مقارنات — وسّع النطاق لمنطقة مجاورة")
    lo, mid, hi = (sub["price_m2"].quantile(.25), sub["price_m2"].median(),
                   sub["price_m2"].quantile(.75))
    f = 1 + a.adjust / 100
    print(f"مقارنات: {len(sub)} · سعر المتر: أقل {lo:,.0f} · وسيط {mid:,.0f} · أعلى {hi:,.0f}")
    print(f"النطاق المقترح للمساحة {a.size:,.0f} م: "
          f"{lo*a.size*f:,.0f} — {hi*a.size*f:,.0f} جنيه (الوسيط {mid*a.size*f:,.0f})")


if __name__ == "__main__":
    main()
