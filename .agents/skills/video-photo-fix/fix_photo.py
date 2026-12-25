#!/usr/bin/env python3
"""تحسين صور عقارات: توازن أبيض، تباين، تصحيح منظور بـ4 نقط، سماء.

  python3 fix_photo.py in.jpg out.jpg                # تحسين تلقائي
  python3 fix_photo.py in.jpg out.jpg --quad "x1,y1,x2,y2,x3,y3,x4,y4"
  python3 fix_photo.py in.jpg out.jpg --sky "#9CC7E8"  # تدرّج سماوي فوق خط الأفق
"""
import argparse
import cv2
import numpy as np


def gray_world(img):
    b, g, r = cv2.split(img.astype(np.float32))
    mb, mg, mr = b.mean(), g.mean(), r.mean()
    m = (mb + mg + mr) / 3
    img = cv2.merge([b * m / max(mb, 1), g * m / max(mg, 1), r * m / max(mr, 1)])
    return np.clip(img, 0, 255).astype(np.uint8)


def enhance(img, clip=2.0):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=clip, tileGridSize=(8, 8)).apply(l)
    return cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)


def rectify(img, quad):
    pts = np.array(quad, dtype=np.float32).reshape(4, 2)
    w = int(max(np.linalg.norm(pts[0] - pts[1]), np.linalg.norm(pts[2] - pts[3])))
    h = int(max(np.linalg.norm(pts[0] - pts[3]), np.linalg.norm(pts[1] - pts[2])))
    dst = np.array([[0, 0], [w, 0], [w, h], [0, h]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(pts, dst)
    return cv2.warpPerspective(img, M, (w, h))


def sky(img, hexcolor="#9CC7E8", horizon=0.32):
    h, w = img.shape[:2]
    hy = int(h * horizon)
    hexcolor = hexcolor.lstrip("#")
    c = np.array([int(hexcolor[i:i + 2], 16) for i in (4, 2, 0)], dtype=np.float32)
    out = img.copy().astype(np.float32)
    for y in range(hy):
        t = y / max(1, hy)
        mask = 1.0 - t
        out[y] = out[y] * (1 - mask * 0.55) + c * (mask * 0.55)
    return np.clip(out, 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--quad")
    ap.add_argument("--sky")
    ap.add_argument("--no-wb", action="store_true")
    a = ap.parse_args()
    img = cv2.imread(a.src)
    if img is None:
        raise SystemExit(f"مش قادر أقرا {a.src}")
    if a.quad:
        img = rectify(img, [float(x) for x in a.quad.split(",")])
    if not a.no_wb:
        img = gray_world(img)
    img = enhance(img)
    if a.sky:
        img = sky(img, a.sky)
    cv2.imwrite(a.out, img, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(f"{a.out} · {img.shape[1]}×{img.shape[0]}")


if __name__ == "__main__":
    main()
