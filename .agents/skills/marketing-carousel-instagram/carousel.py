#!/usr/bin/env python3
"""مولّد كاروسيل إنستجرام 1080×1350 بهوية Aven.

  python3 carousel.py --photo p.jpg --title "فيلا للبيع" --price 8500000 \
      --bullets "النرجس|٤ غرف|٣ حمام" --phone 201000000000 --name demo
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from PIL import Image, ImageDraw
from lib.aven import (font, font_en, draw_rtl, wrap, cover, gradient, brand_bar, save,
                      GREEN, GREEN_DARK, SAND, INK, WHITE, GOLD, MUTED, money)

W, H = 1080, 1350


def cover_slide(photo, title, price, area):
    img = cover(Image.open(photo), (W, H)).convert("RGBA")
    img.alpha_composite(gradient((W, H), 60, 235))
    d = ImageDraw.Draw(img)
    d.rectangle([W - 90, 130, W - 72, 300], fill=GOLD)
    draw_rtl(d, (W - 120, 140), "AVEN", font_en(34, "Bold"), GOLD)
    draw_rtl(d, (W - 120, 190), "PROPERTIES", font_en(22, "Regular"), WHITE)
    draw_rtl(d, (W - 100, 560), wrap(d, title, font(80, "Black"), W - 220), font(80, "Black"), WHITE)
    draw_rtl(d, (W - 100, 800), area, font(42, "Regular"), (232, 232, 232))
    draw_rtl(d, (W - 100, 980), f"{money(price)} جنيه", font(76, "Black"), GOLD)
    draw_rtl(d, (W - 100, 1100), "اسحب", font(32, "Regular"), (215, 215, 215))
    return brand_bar(img)


def bullet_slide(i, total, bullets, title):
    img = Image.new("RGBA", (W, H), GREEN_DARK + (255,))
    d = ImageDraw.Draw(img)
    d.ellipse([W - 330, -330, W + 210, 210], fill=GREEN + (255,))
    d.rectangle([W - 190, 96, W - 100, 104], fill=GOLD)
    draw_rtl(d, (W - 100, 130), title, font(54, "Bold"), SAND)
    n = max(len(bullets), 1)
    top, bottom = 400, H - 300
    step = min(210, (bottom - top) // n) if n > 1 else 0
    y = top
    for b in bullets:
        d.ellipse([W - 116, y + 26, W - 96, y + 46], fill=GOLD)
        draw_rtl(d, (W - 156, y), wrap(d, b, font(60, "Bold"), W - 340), font(60, "Bold"), WHITE)
        y += step
    draw_rtl(d, (W - 100, H - 190), f"{i}/{total}", font_en(40, "Bold"), GOLD)
    return brand_bar(img)


def cta_slide(phone, note):
    img = Image.new("RGBA", (W, H), SAND + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 18], fill=GREEN)
    draw_rtl(d, (W // 2, 340), "للمعاينة والاستفسار", font(54, "Bold"), GREEN_DARK, anchor="ma")
    draw_rtl(d, (W // 2, 500), phone, font(92, "Black"), INK, anchor="ma")
    draw_rtl(d, (W // 2, 680), wrap(d, note, font(38, "Regular"), W - 220), font(38, "Regular"), MUTED, anchor="ma")
    draw_rtl(d, (W // 2, 1130), "AVEN PROPERTIES", font_en(60, "Black"), GREEN, anchor="ma")
    draw_rtl(d, (W // 2, 1225), "التجمع الخامس - بلازا مول - مكتب 209", font(32, "Regular"), MUTED, anchor="ma")
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec")
    ap.add_argument("--photo")
    ap.add_argument("--title")
    ap.add_argument("--area", default="التجمع الخامس")
    ap.add_argument("--price", type=float)
    ap.add_argument("--bullets", default="")
    ap.add_argument("--phone", default="")
    ap.add_argument("--note", default="معاينة فورية - استشارة مجانية")
    ap.add_argument("--name", default="carousel")
    a = ap.parse_args()
    if a.spec:
        s = json.load(open(a.spec))
    else:
        s = {"photo": a.photo, "title": a.title, "area": a.area, "price": a.price,
             "bullets": [b.strip() for b in a.bullets.split("|") if b.strip()],
             "phone": a.phone, "note": a.note, "name": a.name}
    out = [save(cover_slide(s["photo"], s["title"], s["price"], s.get("area", "")), f"{s['name']}-1.png")]
    bul = s.get("bullets") or []
    per = 4 if len(bul) <= 4 else max(3, (len(bul) + 1) // 2)
    chunks = [bul[i:i + per] for i in range(0, len(bul), per)] or [[]]
    total = len(chunks) + 2
    for n, ch in enumerate(chunks, start=2):
        out.append(save(bullet_slide(n, total, ch, "المواصفات"), f"{s['name']}-{n}.png"))
    out.append(save(cta_slide(s.get("phone", ""), s.get("note", "")), f"{s['name']}-{total}.png"))
    print("\n".join(out))


if __name__ == "__main__":
    main()
