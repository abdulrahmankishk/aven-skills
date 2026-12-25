#!/usr/bin/env python3
"""كارت عقار واحد 1080×1350: صورة + سعر + مواصفات + QR واتساب.

  python3 listing_card.py --photo p.jpg --title "شقة للبيع" --price 4200000 \
      --specs "التجمع الخامس · ١٨٠ م" --phone 201065637798 --out card
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from PIL import Image, ImageDraw
import qrcode
from lib.aven import (font, draw_rtl, wrap, cover, gradient, save, GREEN, GREEN_DARK,
                      SAND, INK, WHITE, GOLD, MUTED, money)
W, H = 1080, 1350


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--price", type=float, required=True)
    ap.add_argument("--specs", default="")
    ap.add_argument("--phone", default="")
    ap.add_argument("--out", default="card")
    a = ap.parse_args()

    img = Image.new("RGBA", (W, H), SAND + (255,))
    photo = cover(Image.open(a.photo), (W, 820), 0.45).convert("RGBA")
    photo.alpha_composite(gradient((W, 820), 0, 175))
    img.paste(photo.convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 760, W, 880], fill=GREEN)
    draw_rtl(d, (W - 40, 820), f"{money(a.price)} جنيه", font(70, "Black"), WHITE, anchor="rm")
    draw_rtl(d, (W - 50, 930), wrap(d, a.title, font(58, "Black"), W - 220), font(58, "Black"), INK)
    draw_rtl(d, (W - 50, 1075), wrap(d, a.specs, font(36, "Regular"), W - 240), font(36, "Regular"), MUTED)
    if a.phone:
        url = f"https://wa.me/{a.phone}?text=%D8%A7%D8%B3%D8%AA%D9%81%D8%B3%D8%A7%D8%B1"
        qr = qrcode.make(url).convert("RGB").resize((180, 180), Image.NEAREST)
        img.paste(qr, (55, 1120))
        draw_rtl(d, (W - 50, 1150), "امسح الكود", font(28, "Bold"), GREEN_DARK)
        draw_rtl(d, (W - 50, 1195), "أو كلمنا واتساب", font(26, "Regular"), MUTED)
    d.text((W - 50, 1275), "AVEN PROPERTIES", font=font(32, "Black"), fill=GREEN, anchor="ra")
    print(save(img, f"{a.out}.png"))


if __name__ == "__main__":
    main()
