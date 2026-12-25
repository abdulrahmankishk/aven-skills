#!/usr/bin/env python3
"""تشيك ليست تصوير عقار بالعربي → PDF (HTML + WeasyPrint، عربي RTL سليم).
  python3 shotlist.py --type فيلا --out shotlist.pdf
"""
import argparse, os, tempfile
from weasyprint import HTML
FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
SHOTS = {
 "فيلا": ["واجهة العقار نهارًا (من غير شمس مباشرة)", "الصالة من أوسع زاوية", "الصالة من الزاوية المقابلة",
          "المطبخ نضيف وبدون حاجات شخصية", "الغرفة الرئيسية والماستر", "غرفتين تانيين", "الحمامات",
          "الحديقة أو المسبح", "٣ تفاصيل: تشطيب، إضاءة، مدخل", "فيديو رأسي ٣٠ ثانية: مدخل ← صالة ← مطبخ ← غرفة ← خروج"],
 "شقة": ["واجهة العمارة والمدخل", "الصالة من أوسع زاوية", "المطبخ", "الغرفة الرئيسية", "غرف تانية", "الحمام",
         "الشرفة والفيو", "٣ تفاصيل تشطيب", "فيديو رأسي ٣٠ ثانية: مدخل ← صالة ← مطبخ ← غرفة"],
}
HTML_T = """<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face {{ font-family: AvenAr; src: url('file://{font}'); font-weight: 400; }}
@font-face {{ font-family: AvenAr; src: url('file:///usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'); font-weight: 700; }}
@page {{ size: A4; margin: 18mm 16mm; }}
body {{ font-family: AvenAr; color: #1c1c1c; }}
h1 {{ font-size: 24pt; color: #0E5C3E; margin: 0 0 2mm; }}
.sub {{ color: #7a7a7a; font-size: 9pt; margin-bottom: 10mm; }}
ul {{ list-style: none; padding: 0; }}
li {{ font-size: 13pt; padding: 4mm 0; border-bottom: 1px solid #e6e0d4; }}
li:before {{ content: "☐"; color: #C6A15B; font-size: 15pt; margin-left: 4mm; }}
.foot {{ position: fixed; bottom: 0; left: 0; right: 0; color: #9a9a9a; font-size: 8pt; text-align: center; }}
</style></head><body>
<h1>كادرات تصوير — {type}</h1>
<div class="sub">Aven Properties · التجمع الخامس</div>
<ul>{items}</ul>
<div class="foot">بعد التصوير: python3 video/07-photo-fix/fix_photo.py in.jpg out.jpg</div>
</body></html>"""
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--type", default="شقة", choices=list(SHOTS))
    ap.add_argument("--out", default="shotlist.pdf"); a = ap.parse_args()
    ar = "٠١٢٣٤٥٦٧٨٩"
    num = lambda i: "".join(ar[int(d)] for d in str(i))
    items = "".join(f"<li>{num(i)}. {s}</li>" for i, s in enumerate(SHOTS[a.type], 1))
    html = HTML_T.format(font=FONT, type=a.type, items=items)
    HTML(string=html).write_pdf(a.out)
    print(a.out, "·", len(SHOTS[a.type]), "كادر")
if __name__ == "__main__":
    main()
