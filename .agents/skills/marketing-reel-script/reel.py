#!/usr/bin/env python3
"""سكريبت ريل ٣٠ ثانية بكادرات (هوك → مشكلة → حل → دعوة).
  python3 reel.py --area النرجس --type فيلا --price 8500000 --hook price
"""
import argparse
HOOKS = {"price": "السعر ده في {area}… استنى تشوف المتر بكام",
         "space": "{size} متر في {area} — شوف الفرق",
         "ready": "الوحدة دي جاهزة النهاردة، مش بعد سنتين"}
BEATS = [("00:00-00:03", "هوك", "{hook}"),
         ("00:03-00:08", "المشكلة", "أغلب اللي بيدوّر في {area} بيقارن إعلانات مش مقارنة عادلة — مقاسات وتشطيبات مختلفة"),
         ("00:08-00:18", "الحل", "{type} {size} م · {rooms} غرف · سعر المتر {m2} جنيه — والأرقام دي من عروض فعلية في المنطقة"),
         ("00:18-00:25", "الإثبات", "ده تقرير أسعار {area} من {n} عرض — نفس المصدر اللي بستخدمه مع كل عميل"),
         ("00:25-00:30", "الدعوة", "ابعت «سعر» على واتساب وأنا أبعتلك الـ٣ وحدات الأقرب لميزانيتك")]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=True); ap.add_argument("--type", required=True)
    ap.add_argument("--size", type=float, required=True); ap.add_argument("--rooms", type=int, default=4)
    ap.add_argument("--price", type=float, required=True); ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--hook", default="price", choices=list(HOOKS))
    a = ap.parse_args()
    ctx = dict(area=a.area, type=a.type, size=f"{a.size:,.0f}", rooms=a.rooms,
               m2=f"{a.price/a.size:,.0f}", n=a.n)
    hook = HOOKS[a.hook].format(**ctx)
    print(f"# سكريبت ريل — {a.type} {a.size:,.0f}م في {a.area}\n")
    for t, beat, line in BEATS:
        print(f"[{t}] {beat} | {line.format(hook=hook, **ctx)}")
    print("\n## كادرات مقترحة\n1. واجهة العقار (٣ ثواني) · 2. صالة واسعة · 3. المطبخ · 4. غرفة رئيسية · 5. الشرفة/الحديقة\n## نص على الشاشة\n- 0-3: «{price:,.0f} جنيه»\n- 8-18: «سعر المتر {m2:,.0f} جنيه»".format(price=a.price, m2=a.price/a.size))

if __name__ == "__main__":
    main()
