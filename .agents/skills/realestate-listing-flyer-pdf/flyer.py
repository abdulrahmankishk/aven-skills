#!/usr/bin/env python3
"""بروشور عقار PDF (A4) عربي من HTML — للمطبوعات والواتساب.

  python3 flyer.py --photo p.jpg --title "فيلا" --price 8500000 --out flyer.pdf
"""
import argparse, base64, os, sys
from weasyprint import HTML

FONT_DIR = "/usr/share/fonts/truetype/noto"

HTML_T = """
<html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
@font-face {{ font-family: Kufi; src: url(file://{kufi}); }}
@font-face {{ font-family: Sans; src: url(file://{sans}); }}
@page {{ size: A4; margin: 0; }}
body {{ margin:0; font-family: Sans; color:#16201C; }}
.hero {{ position:relative; height:120mm; overflow:hidden; }}
.hero img {{ width:100%; height:120mm; object-fit:cover; }}
.badge {{ position:absolute; top:10mm; right:10mm; background:#0E5C3E; color:#fff;
          padding:3mm 6mm; border-radius:3mm; font-family:Kufi; font-size:11pt; }}
.price {{ position:absolute; bottom:0; left:0; right:0; background:#0E5C3E;
          color:#fff; padding:6mm 10mm; font-family:Kufi; font-size:24pt; }}
.body {{ padding:10mm 12mm; }}
h1 {{ font-family:Kufi; font-size:26pt; margin:0 0 4mm; }}
.specs {{ font-size:13pt; color:#5C6660; line-height:2; }}
.cta {{ margin-top:8mm; border-top:1px solid #C6A15B; padding-top:6mm;
        display:flex; justify-content:space-between; font-size:12pt; }}
.brand {{ font-family:Kufi; color:#0E5C3E; font-size:16pt; }}
</style></head><body>
<div class="hero"><img src="data:image/jpeg;base64,{img}"><div class="badge">AVEN PROPERTIES</div>
<div class="price">{price} جنيه</div></div>
<div class="body"><h1>{title}</h1><div class="specs">{specs}</div>
<div class="cta"><div class="brand">Aven Properties</div><div>{phone}</div></div></div>
</body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--price", default="")
    ap.add_argument("--specs", default="")
    ap.add_argument("--phone", default="")
    ap.add_argument("--out", default="flyer.pdf")
    a = ap.parse_args()
    img = base64.b64encode(open(a.photo, "rb").read()).decode()
    html = HTML_T.format(kufi=f"{FONT_DIR}/NotoKufiArabic-Bold.ttf",
                         sans=f"{FONT_DIR}/NotoSansArabic-Regular.ttf",
                         img=img, title=a.title, price=a.price,
                         specs=a.specs.replace("·", "<br>"), phone=a.phone)
    HTML(string=html).write_pdf(a.out)
    print(f"{a.out} · {os.path.getsize(a.out)//1024} KB")


if __name__ == "__main__":
    main()
