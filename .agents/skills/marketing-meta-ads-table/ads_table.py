#!/usr/bin/env python3
"""تقرير إعلانات ميتا من ملف CSV مُصدَّر من Ads Manager → جدول عربي + ملخص وتوصيات.
  python3 ads_table.py export.csv --currency EGP --days 7
بيدوّر على الأعمدة الشائعة عربي/إنجليزي وبيتجاهل أي عمود ناقص."""
import argparse, csv, re, sys

ALIASES = {
    "campaign": ["campaign name", "اسم الحملة", "الحملة", "campaign"],
    "status":   ["status", "الحالة", "حالة الحملة"],
    "spend":    ["amount spent", "spend", "المبلغ المنفق", "المصروف", "الصرف"],
    "impr":     ["impressions", "الظهور", "مرات الظهور"],
    "reach":    ["reach", "الوصول"],
    "clicks":   ["clicks", "النقرات", "عدد النقرات"],
    "ctr":      ["ctr", "نسبة النقر إلى الظهور", "نسبة النقر"],
    "cpc":      ["cpc", "تكلفة النقرة"],
    "results":  ["results", "النتائج"],
    "cpr":      ["cost per result", "تكلفة النتيجة", "تكلفة كل نتيجة"],
}

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def pick(fieldnames, key):
    low = {norm(f): f for f in fieldnames}
    for a in ALIASES[key]:
        if norm(a) in low:
            return low[norm(a)]
    return None

def num(v):
    if v is None: return None
    s = str(v).strip().replace(",", "").replace("%", "").replace("\u00a0", "")
    if s in ("", "-", "—", "--"): return None
    try: return float(s)
    except ValueError: return None

def money(x, cur):
    return f"{x:,.2f} {cur}" if x is not None else "—"

def ints(x):
    return f"{int(round(x)):,}" if x is not None else "—"

def status_icon(s):
    t = norm(s)
    if any(k in t for k in ("active", "نشط", "مستمر")): return "🟢 نشطة"
    if any(k in t for k in ("paused", "متوقف", "موقوف")): return "⏸️ متوقفة"
    if any(k in t for k in ("error", "issue", "مشكلة", "خطأ", "rejected", "مرفوض")): return "⚠️ فيها مشكلة"
    return s or "—"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--currency", default="EGP")
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("الملف فاضي")
    fn = rows[0].keys()
    c = {k: pick(fn, k) for k in ALIASES}
    if not c["campaign"]:
        sys.exit(f"مش لاقي عمود اسم الحملة. الأعمدة الموجودة: {list(fn)}")
    data = []
    for r in rows:
        d = {k: (r.get(col) if col else None) for k, col in c.items()}
        spend = num(d["spend"]) or 0.0
        res = num(d["results"])
        cpr = num(d["cpr"]) or ((spend / res) if res else None)
        data.append(dict(name=d["campaign"], status=status_icon(d["status"]),
                         spend=spend, impr=num(d["impr"]), reach=num(d["reach"]),
                         clicks=num(d["clicks"]), ctr=num(d["ctr"]), cpc=num(d["cpc"]),
                         results=res, cpr=cpr))
    data.sort(key=lambda x: x["spend"], reverse=True)
    print(f"## تقرير إعلانات ميتا — آخر {a.days} يوم\n")
    print("| الحملة | الحالة | الصرف | الظهور | الوصول | النقرات | CTR | CPC | النتائج | تكلفة النتيجة |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for d in data:
        ctr = f"{d['ctr']:.2f}%" if d["ctr"] is not None else "—"
        cpc = money(d["cpc"], a.currency)
        res = ints(d["results"])
        cpr = money(d["cpr"], a.currency)
        print(f"| {d['name']} | {d['status']} | {money(d['spend'],a.currency)} | {ints(d['impr'])} | "
              f"{ints(d['reach'])} | {ints(d['clicks'])} | {ctr} | {cpc} | {res} | {cpr} |")
    tot_spend = sum(d["spend"] for d in data)
    tot_res = sum(d["results"] or 0 for d in data)
    def s(key): 
        vals = [d[key] for d in data if d[key] is not None]
        return sum(vals) if vals else None
    print(f"| **المجموع** | — | **{money(tot_spend,a.currency)}** | {ints(s('impr'))} | — | "
          f"{ints(s('clicks'))} | — | — | {ints(tot_res)} | {money(tot_spend/tot_res if tot_res else None,a.currency)} |")
    print()
    print("### ملخص")
    print(f"- إجمالي الصرف: {money(tot_spend,a.currency)} — إجمالي النتائج: {ints(tot_res)} — "
          f"متوسط تكلفة النتيجة: {money(tot_spend/tot_res if tot_res else None,a.currency)}")
    scored = [d for d in data if d["cpr"] and d["results"]]
    if scored:
        best = min(scored, key=lambda d: d["cpr"]); worst = max(scored, key=lambda d: d["cpr"])
        print(f"- 🏆 أفضل حملة: **{best['name']}** — تكلفة النتيجة {money(best['cpr'],a.currency)}")
        print(f"- 📉 أضعف حملة: **{worst['name']}** — تكلفة النتيجة {money(worst['cpr'],a.currency)}")
    print("\n### توصيات")
    tips = []
    for d in data:
        if d["ctr"] is not None and d["ctr"] < 1.0 and d["spend"] > 0:
            tips.append(f"- «{d['name']}»: CTR واطي ({d['ctr']:.2f}%) — الإعلان نفسه محتاج صورة/هوك جديد قبل زيادة الميزانية.")
        if d["cpr"] and scored and d["cpr"] > 1.5 * min(x["cpr"] for x in scored):
            tips.append(f"- «{d['name']}»: تكلفة النتيجة أغلى ٥٠٪+ من الأفضل — جرّب تنقل جزء من ميزانيتها.")
    print("\n".join(tips[:3]) if tips else "- مفيش إشارات سلبية واضحة في الأرقام دي.")

if __name__ == "__main__":
    main()
