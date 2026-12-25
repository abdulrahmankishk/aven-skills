#!/usr/bin/env python3
"""كابشن عربي بستايل Aven من بيانات عقار واحد.
  python3 caption.py --area النرجس --type فيلا --size 320 --rooms 4 --price 8500000 --angle price
"""
import argparse
ANGLES = {
 "price": "السعر أقل من السوق في {area} 👇",
 "ready": "جاهزة للاستلام في {area} — ومش محتاجة أي شغل 👇",
 "invest": "لو بتدوّر على استثمار في {area}، الأرقام دي تهمك 👇",
 "space": "مساحة {size} م في {area} بسعر المتر ده؟ 👇",
}
HASH = {"النرجس": ["#النرجس", "#التجمع_الخامس"], "الطلائع": ["#الطلائع", "#التجمع_الخامس"],
        "التسعين": ["#التسعين", "#التجمع_الخامس"], "ميفيدا": ["#ميفيدا", "#التجمع_الخامس"],
        "جاردينيا هايتس": ["#جاردينيا_هايتس", "#التجمع_الخامس"]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True); ap.add_argument("--type", required=True)
    ap.add_argument("--size", type=float, required=True); ap.add_argument("--rooms", type=int, default=0)
    ap.add_argument("--price", type=float, required=True); ap.add_argument("--angle", default="price",
                    choices=list(ANGLES)); ap.add_argument("--phone", default="")
    a = ap.parse_args()
    m2 = a.price / a.size
    hook = ANGLES[a.angle].format(area=a.area, size=f"{a.size:,.0f}")
    lines = [hook, "",
             f"• {a.type} {a.size:,.0f} م" + (f" · {a.rooms} غرف" if a.rooms else ""),
             f"• {a.area} · التجمع الخامس",
             f"• سعر المتر: {m2:,.0f} جنيه",
             f"• السعر: {a.price:,.0f} جنيه", ""]
    if a.phone:
        lines.append(f"كلمني على {a.phone} — أو ابعت «سعر» وأنا أبعتلك التفاصيل.")
    tags = HASH.get(a.area, ["#التجمع_الخامس"]) + ["#عقارات_مصر", "#شقق_للبيع" if a.type == "شقة" else "#فيلا_للبيع"]
    print("\n".join(lines) + "\n" + " ".join(tags[:5]))

if __name__ == "__main__":
    main()
