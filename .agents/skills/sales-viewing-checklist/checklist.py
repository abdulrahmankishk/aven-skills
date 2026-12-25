#!/usr/bin/env python3
"""تشيك ليست معاينة قبل/أثناء/بعد → PDF عربي.
  python3 checklist.py --out viewing.pdf
"""
import argparse
from weasyprint import HTML
FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
SEC = {"قبل المعاينة": ["أكدت الميعاد مع العميل والمالك في نفس اليوم", "معايا كارت الوحدة والصور",
        "عرفت سعر المتر السوقي في المنطقة", "الوحدة فاضية ومفتوحة (أو المفتاح معايا)", "الطريق والزمن محسوب"],
       "في المعاينة": ["قسّت الصالة والغرفة الرئيسية", "بصّيت على التسليك والسباكة تحت الحوض", "جربت الحنفيات والكهرباء",
        "شوفت الشقة نهارًا (إضاءة طبيعية)", "سألت الجيران أو الأمن عن الصيانة والمصاريف", "صورت ٣ تفاصيل ناقصة"],
       "بعد المعاينة": ["بعت ملخص مكتوب بالوحدة والسعر في نفس اليوم", "حددت الخطوة الجاية بميعاد",
        "سجلت ملاحظات العميل في الـCRM", "لو رفض، سجلت السبب بالحرف"]}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="viewing.pdf"); a = ap.parse_args()
    ar = "٠١٢٣٤٥٦٧٨٩"
    body = ""
    for sec, items in SEC.items():
        body += f"<h2>{sec}</h2><ul>"
        for i, it in enumerate(items, 1):
            body += f"<li>{''.join(ar[int(d)] for d in str(i))}. {it}</li>"
        body += "</ul>"
    html = f"""<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face {{ font-family: AvenAr; src: url('file://{FONT}'); font-weight: 400; }}
@font-face {{ font-family: AvenAr; src: url('file:///usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'); font-weight: 700; }}
@page {{ size: A4; margin: 16mm; }} body {{ font-family: AvenAr; }}
h1 {{ color:#0E5C3E; font-size:22pt; margin:0 0 1mm; }} h2 {{ color:#0E5C3E; font-size:14pt; margin:8mm 0 2mm; }}
.sub {{ color:#7a7a7a; font-size:9pt; margin-bottom:6mm; }}
ul {{ list-style:none; padding:0; }} li {{ font-size:12pt; padding:3mm 0; border-bottom:1px solid #eee6d8; }}
li:before {{ content:"☐"; color:#C6A15B; margin-left:4mm; font-size:14pt; }}
</style></head><body><h1>تشيك ليست المعاينة</h1>
<div class="sub">Aven Properties · التجمع الخامس · الوحدة: .................... · التاريخ: ....................</div>
{body}</body></html>"""
    HTML(string=html).write_pdf(a.out); print(a.out)
if __name__ == "__main__":
    main()
