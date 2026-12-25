#!/usr/bin/env python3
"""سلّم تفاوض على السعر: ٣ عروض + سكريبت لكل واحد.
  python3 negotiate.py --asking 8500000 --size 320 --m2-market 24000 --floor 0.88
"""
import argparse
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--asking", type=float, required=True); ap.add_argument("--size", type=float, required=True)
    ap.add_argument("--m2-market", type=float, required=True); ap.add_argument("--floor", type=float, default=0.88)
    a = ap.parse_args()
    m2 = a.asking / a.size
    fair = a.m2_market * a.size
    print(f"سعر الطلب: {a.asking:,.0f} · المتر: {m2:,.0f} · السوق: {a.m2_market:,.0f}/م")
    print(f"السعر العادل: {fair:,.0f} · فرق الطلب عن السوق: {(m2/a.m2_market-1)*100:+.1f}%\n")
    for name, val in [("افتتاحية (أقل من العادل)", fair*0.94), ("الهدف", fair), ("حد أقصى", min(a.asking, fair*1.03))]:
        print(f"[{name}] {val:,.0f} جنيه · المتر {val/a.size:,.0f}")
    print(f"\n[خط الدفاع] لو نزل تحت {a.asking*a.floor:,.0f} يبقى فيه سبب مخفي، اسأل قبل ما توافق.")
    print("سكريبت: «الوحدة ميزتها كذا، والسوق النهاردة بيعمل كذا للمتر. أنا جبتلك رقم مبني على عروض فعلية، ومستعد أثبته بأوراق.»")
    print("قاعدة: متهبطش سعرك من غير مقابل (دفع أسرع، جدية، تنازل عن شرط).")
if __name__ == "__main__":
    main()
