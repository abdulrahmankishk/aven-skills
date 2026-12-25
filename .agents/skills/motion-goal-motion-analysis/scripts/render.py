import cv2, json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1280, 720, 25
import os
FONT = os.path.expanduser('~/fonts/Cairo-%s.ttf')
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT % w, s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

YEL = (255, 212, 0); CYN = (80, 220, 255); RED = (255, 70, 70); PNK = (255, 140, 200); WHT = (255, 255, 255)

# ---------------- tracks ----------------
def load_tracks(path):
    raw = json.load(open(path)); out = {}
    for n, d in raw.items():
        ks = sorted(int(k) for k, v in d.items() if v)
        arr = np.array([d[str(k)] for k in ks], float)
        # smooth (centered moving average, window 7)
        sm = arr.copy()
        for i in range(len(arr)):
            lo, hi = max(0, i - 3), min(len(arr), i + 4)
            sm[i] = arr[lo:hi].mean(0)
        out[n] = {k: sm[i] for i, k in enumerate(ks)}
    return out

def feet(tr, name, k):
    b = tr[name].get(k)
    if b is None: return None
    x, y, w, h = b
    return (x + w / 2, y + h), h

def head(tr, name, k):
    b = tr[name].get(k)
    return (b[0] + b[2] / 2, b[1]) if b is not None else None

# ---------------- drawing helpers ----------------
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def env(t, a, b, fi=0.3, fo=0.25):
    """visibility 0..1 for window [a,b]"""
    if t < a or t > b: return 0
    return min(ease((t - a) / fi), ease((b - t) / fo))

def rgba(c, a): return (c[0], c[1], c[2], int(255 * max(0, min(1, a))))

def ground_ring(d, c, r, col, a, t, pulse=True, w=4):
    if a <= 0: return
    x, y = c
    rr = r * (0.6 + 0.4 * a)
    d.ellipse([x - rr, y - rr * 0.38, x + rr, y + rr * 0.38], fill=rgba(col, 0.22 * a), outline=rgba(col, a), width=w)
    if pulse:
        p = (t * 1.6) % 1
        r2 = rr * (1 + 0.6 * p)
        d.ellipse([x - r2, y - r2 * 0.38, x + r2, y + r2 * 0.38], outline=rgba(col, a * (1 - p) * 0.8), width=2)

def name_tag(d, c, text, col, a, size=22, dy=-34):
    if a <= 0: return
    f = font('700', size); x, y = c[0], c[1] + dy - 10 * (1 - a)
    bb = d.textbbox((0, 0), text, font=f, direction='rtl'); tw = bb[2] - bb[0]
    d.rounded_rectangle([x - tw / 2 - 12, y - 18, x + tw / 2 + 12, y + 16], 9, fill=(8, 12, 22, int(210 * a)), outline=rgba(col, a), width=2)
    d.text((x, y), text, font=f, fill=rgba(col, a), anchor='mm', direction='rtl')
    d.line([(x, y + 16), (x, y + 26)], fill=rgba(col, a), width=2)

def dashed_line(d, p, q, col, a, w=3, dash=12, gap=8, offset=0):
    L = math.dist(p, q)
    if L < 1: return
    ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    s = -offset % (dash + gap) - (dash + gap)
    while s < L:
        s0, s1 = max(0, s), min(L, s + dash)
        if s1 > s0:
            d.line([(p[0] + ux * s0, p[1] + uy * s0), (p[0] + ux * s1, p[1] + uy * s1)], fill=rgba(col, a), width=w)
        s += dash + gap

def arrow_head(d, p, q, col, a, size=16):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    pts = [q, (q[0] - size * math.cos(ang - .45), q[1] - size * math.sin(ang - .45)),
           (q[0] - size * math.cos(ang + .45), q[1] - size * math.sin(ang + .45))]
    d.polygon(pts, fill=rgba(col, a))

def pill(d, c, text, col, a, size=22, txtcol=None):
    if a <= 0: return
    f = font('900', size)
    bb = d.textbbox((0, 0), text, font=f, direction='rtl'); tw = bb[2] - bb[0]
    x, y = c
    d.rounded_rectangle([x - tw / 2 - 12, y - 17, x + tw / 2 + 12, y + 17], 17, fill=rgba(col, 0.92 * a))
    d.text((x, y), text, font=f, fill=rgba(txtcol or (10, 14, 24), a), anchor='mm', direction='rtl')

def meters(p, q, h, k=2.5):
    s = 1.85 / h
    return math.hypot((q[0] - p[0]) * s, (q[1] - p[1]) * s * k)

def banner(d, t, a_t, b_t, num, title, sub, col=YEL):
    a = env(t, a_t, b_t, 0.35, 0.3)
    if a <= 0: return
    slide = (1 - ease((t - a_t) / 0.35)) * 60
    ft, fs, fn = font('900', 34), font('400', 22), font('900', 36)
    x2 = W - 36 + slide
    tw = max(d.textbbox((0, 0), title, font=ft, direction='rtl')[2], d.textbbox((0, 0), sub, font=fs, direction='rtl')[2] if sub else 0)
    wid = tw + (118 if num else 60)
    hgt = 104 if sub else 66
    d.rounded_rectangle([x2 - wid, 26, x2, 26 + hgt], 16, fill=(8, 12, 22, int(225 * a)))
    d.rectangle([x2 - 7, 26, x2, 26 + hgt], fill=rgba(col, a))
    tx = x2 - 28
    if num:
        d.ellipse([x2 - 84, 26 + hgt / 2 - 29, x2 - 26, 26 + hgt / 2 + 29], fill=rgba(col, a))
        d.text((x2 - 55, 26 + hgt / 2), str(num), font=fn, fill=(10, 14, 24, int(255 * a)), anchor='mm')
        tx = x2 - 100
    d.text((tx, 30), title, font=ft, fill=rgba(WHT, a), anchor='ra', direction='rtl')
    if sub: d.text((tx, 80), sub, font=fs, fill=rgba((205, 215, 230), a), anchor='ra', direction='rtl')

def lower(d, t, a_t, b_t, text, col=YEL, size=30):
    a = env(t, a_t, b_t, 0.3, 0.3)
    if a <= 0: return
    f = font('700', size)
    tw = d.textbbox((0, 0), text, font=f, direction='rtl')[2]
    x2 = W - 36; y1 = H - 104 + 20 * (1 - a)
    d.rounded_rectangle([x2 - tw - 60, y1, x2, y1 + 58], 12, fill=(8, 12, 22, int(215 * a)))
    d.rectangle([x2 - 7, y1, x2, y1 + 58], fill=rgba(col, a))
    d.text((x2 - 26, y1 + 4), text, font=f, fill=rgba(WHT, a), anchor='ra', direction='rtl')

def badge(d, text='إعادة', col=RED):
    f = font('900', 24)
    d.rounded_rectangle([36, 140, 156, 182], 10, fill=rgba(col, 0.92))
    d.text((96, 160), text, font=f, fill=WHT, anchor='mm', direction='rtl')

# ---------------- segment renderer ----------------
def render(name, src_a, src_b, speed, draw_fn, extra_dur=0):
    cap = cv2.VideoCapture('input.mp4')
    start_f = int(round(src_a * FPS)); end_f = int(round(src_b * FPS))
    cap.set(cv2.CAP_PROP_POS_FRAMES, start_f)
    src = []
    for k in range(start_f, end_f):
        ok, f = cap.read()
        if not ok: break
        src.append((k, f))
    n_out = int(round(len(src) / speed))
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', f'seg2/{name}_v.mp4'], stdin=subprocess.PIPE)
    for j in range(n_out):
        k, f = src[min(len(src) - 1, int(j * speed))]
        t_src = (start_f + j * speed) / FPS       # source time (float)
        t_out = j / FPS
        img = Image.fromarray(cv2.cvtColor(cv2.resize(f, (W, H)), cv2.COLOR_BGR2RGB)).convert('RGBA')
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        draw_fn(d, k, t_src, t_out, n_out / FPS, img)
        out = Image.alpha_composite(img, lay).convert('RGB')
        # segment fade in/out
        fa = min(1, t_out / 0.2, (n_out / FPS - t_out) / 0.2)
        arr = np.asarray(out)
        if fa < 1: arr = (arr * max(0, fa)).astype(np.uint8)
        p.stdin.write(arr.tobytes())
    p.stdin.close(); p.wait()
    # audio
    dur = n_out / FPS
    at = f'atempo={speed}' if speed >= 0.5 else f'atempo=0.5,atempo={speed/0.5}'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(src_a), '-t', str(src_b - src_a), '-i', 'input.mp4', '-i', f'seg2/{name}_v.mp4',
                    '-filter_complex', f'[0:a]asetpts=PTS-STARTPTS,{at},afade=in:d=0.2,afade=out:st={dur-0.25}:d=0.25,apad[a]',
                    '-map', '1:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-t', str(dur), f'seg2/{name}.mp4'], check=True)
    print(name, 'ok', dur)
