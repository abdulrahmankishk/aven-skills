import sys, math
from render import *

TR = load_tracks('tracks.json')
TC = load_tracks('tracks_c.json')
fi = lambda t: int(round(t * FPS))
trail_hist = []

# ======================= LIVE =======================
def live(d, k, t, to, dur, img):
    # intro title
    banner(d, t, 2.6, 4.0, None, 'تحليل تكتيكي | هدف فينيسيوس جونيور', 'الدقيقة 76  •  هجمة مرتدة')
    banner(d, t, 4.0, 5.95, 1, 'افتكاك الكرة', 'سوسيداد مندفع للهجوم… والمرتدة تبدأ من هنا')
    banner(d, t, 6.0, 8.8, 2, 'التحوّل السريع', 'فينيسيوس ينطلق نحو مساحة فارغة')
    banner(d, t, 8.85, 11.4, 3, 'عزل المواجهة 1 ضد 1', 'جري الزميل يسحب المدافع الثاني')
    banner(d, t, 11.45, 13.55, 4, 'الإنهاء', '3 مدافعين حوله… ويسدد قبل الانزلاق')

    vf = feet(TR, 'vini', k)
    # ---- winner
    wf = feet(TR, 'winner', k)
    a = env(t, 3.9, 5.9)
    if wf and a:
        (x, y), h = wf
        ground_ring(d, (x, y), h * 0.9, YEL, a, t)
        name_tag(d, head(TR, 'winner', k), 'افتكاك', YEL, a, 20, dy=-22)
    # ---- link winner -> vini
    a = env(t, 4.9, 5.95)
    if wf and vf and a:
        p, q = wf[0], vf[0]
        dashed_line(d, p, q, YEL, a, 3, offset=t * 60)
        arrow_head(d, p, q, YEL, a)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 16)
        pill(d, mid, 'انطلاقة فيني', YEL, a, 18)
    # ---- space box ahead of vini
    a = env(t, 6.9, 9.0, 0.4, 0.4)
    if vf and a:
        (x, y), h = vf
        g = ease((t - 6.9) / 0.6)
        poly = [(x - 50, y - 70), (x - 50 - 330 * g, y - 70), (x - 110 - 330 * g, y + 55), (x - 110, y + 55)]
        d.polygon(poly, fill=rgba((80, 255, 160), 0.16 * a), outline=rgba((80, 255, 160), 0.9 * a), width=3)
        pill(d, (x - 80 - 165 * g, y - 8), 'مساحة فارغة', (80, 255, 160), a * g, 20)
    # ---- trail + vini ring
    if vf:
        trail_hist.append(vf[0])
    a = env(t, 5.0, 13.5)
    if vf and a:
        pts = trail_hist[-18:]
        for i in range(1, len(pts)):
            d.line([pts[i - 1], pts[i]], fill=rgba(YEL, a * i / len(pts) * 0.8), width=4)
        (x, y), h = vf
        ground_ring(d, (x, y), h * 0.5, YEL, a, t)
        if env(t, 5.0, 9.2):
            name_tag(d, head(TR, 'vini', k), 'فينيسيوس', YEL, a * env(t, 5.0, 9.2), 20, dy=-22)
    # ---- zubeldia + distance
    zf = feet(TR, 'zub', k)
    a = env(t, 9.2, 13.1)
    if zf and a:
        (x, y), h = zf
        ground_ring(d, (x, y), h * 0.5, CYN, a, t, pulse=False, w=3)
        if env(t, 9.2, 11.4):
            name_tag(d, head(TR, 'zub', k), 'زوبيلديا', CYN, env(t, 9.2, 11.4), 18, dy=-20)
    a = env(t, 9.4, 11.5)
    if zf and vf and a:
        p, q = vf[0], zf[0]
        dashed_line(d, p, q, WHT, a, 3)
        m = meters(p, q, vf[1])
        pill(d, (min(p[0], q[0]) - 60, (p[1] + q[1]) / 2 - 10), f'{m:.0f} م', WHT, a, 20)
    # ---- teammate decoy
    mf = feet(TR, 'mate', k); mprev = feet(TR, 'mate', k - 8)
    a = env(t, 9.2, 12.2)
    if mf and a:
        (x, y), h = mf
        ground_ring(d, (x, y), h * 0.55, PNK, a, t, pulse=False, w=3)
        name_tag(d, head(TR, 'mate', k), 'يسحب المدافع', PNK, a, 18, dy=-20)
        if False:
            vx, vy = x - mprev[0][0], y - mprev[0][1]; L = math.hypot(vx, vy)
            if L > 4:
                q = (x + vx / L * 80, y + vy / L * 80)
                dashed_line(d, (x, y), q, PNK, a, 3, offset=t * 50); arrow_head(d, (x, y), q, PNK, a, 14)
    # ---- 3 defenders box
    a = env(t, 11.7, 13.15)
    ds = [feet(TR, n, k) for n in ('zub', 'd2', 'd3')]
    if all(ds) and vf and a:
        poly = [p[0] for p in ds]
        d.polygon(poly, fill=rgba(CYN, 0.15 * a), outline=rgba(CYN, a), width=3)
        for p in poly:
            d.line([vf[0], p], fill=rgba(CYN, 0.6 * a), width=2)
            ground_ring(d, p, 26, CYN, a, t, pulse=False, w=3)
        cx = sum(p[0] for p in poly) / 3; cy = min(p[1] for p in poly) - 70
        pill(d, (cx, cy), '3 ضد 1', CYN, a, 22)
    # ---- shot flash
    a = env(t, 13.15, 13.7, 0.05, 0.3)
    if vf and a:
        (x, y), h = vf
        r = 30 + 60 * ease((t - 13.15) / 0.5)
        d.ellipse([x - r, y - r * 0.4, x + r, y + r * 0.4], outline=rgba(RED, a), width=5)
        pill(d, (x, y - h - 30), 'تسديدة!', RED, a, 22, WHT)
    # ---- GOAL
    a = env(t, 13.85, 16.4, 0.2, 0.3)
    if a:
        s = 1 + 0.25 * (1 - ease((t - 13.85) / 0.35))
        f = font('900', int(110 * s))
        d.text((W / 2 + 4, H / 2 - 36 + 4), 'هدف!', font=f, fill=(0, 0, 0, int(160 * a)), anchor='mm', direction='rtl')
        d.text((W / 2, H / 2 - 36), 'هدف!', font=f, fill=rgba(YEL, a), anchor='mm', direction='rtl')
    lower(d, t, 14.1, 16.4, 'فينيسيوس جونيور — 10 ثواني من الافتكاك للشباك', RED)

# ======================= AERIAL REPLAY =======================
def aerial(d, k, t, to, dur, img):
    badge(d)
    banner(d, to, 0.1, dur - 0.1, None, 'الإعادة من فوق', 'شوف شكد المساحة فارغة خلف دفاع سوسيداد')
    lower(d, to, 3.0, dur - 0.1, 'فينيسيوس وزميله: 2 ضد 2 في نص ملعب شبه فارغ', CYN)

# ======================= CLOSE REPLAY (dribble) =======================
def cfeet(name, k, mul):
    b = TC[name].get(k)
    if b is None: return None
    x, y, w, h = b
    return (x + w / 2, y + h * mul), h * mul

def close1(d, k, t, to, dur, img):
    badge(d)
    banner(d, to, 0.1, dur - 0.1, None, 'لحظة الحسم', 'المواجهة مع زوبيلديا بالتصوير البطيء')
    vf = cfeet('cvini', k, 1.55); zf = cfeet('czub', k, 1.65)
    a = env(t, 58.5, 61.6)
    if vf and a:
        ground_ring(d, vf[0], 95, YEL, a, to)
        hb = TC['cvini'][k]; name_tag(d, (hb[0] + hb[2] / 2, hb[1] - 20), 'فينيسيوس', YEL, a, 24, dy=-10)
    if zf and a:
        ground_ring(d, zf[0], 90, CYN, a, to, pulse=False)
        hb = TC['czub'][k]; name_tag(d, (hb[0] + hb[2] / 2, hb[1] - 20), 'زوبيلديا', CYN, a, 24, dy=-10)
    a2 = env(t, 58.7, 61.0)
    if vf and zf and a2:
        p, q = vf[0], zf[0]
        dashed_line(d, p, q, WHT, a2, 4, offset=to * 40)
        m = meters(p, q, vf[1] * 1.0, k=1.6)
        pill(d, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 22), f'{m:.1f} م', WHT, a2, 24)
    b = TC['cball'].get(k)
    a3 = env(t, 58.7, 61.0)
    if b is not None and a3:
        x, y, w, h = b; cx, cy = x + w / 2, y + h / 2; r = max(w, h) / 2 + 10
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba(YEL, a3), width=4)
    lower(d, to, 0.4, dur * 0.6, 'المسافة تتقلص… وفينيسيوس يقرأ ثقل جسم المدافع', YEL)
    lower(d, to, dur * 0.6 + 0.1, dur - 0.1, 'لمسة للداخل قبل ما يوصل الانزلاق', YEL)

def close2(d, k, t, to, dur, img):
    badge(d)
    lower(d, to, 0.2, dur - 0.1, 'تسديدة زاحفة… والحارس ما لحك عليها', RED)

def behind(d, k, t, to, dur, img):
    badge(d)
    lower(d, to, 0.3, dur - 0.1, 'من خلف المرمى: الكرة تمر تحت الحارس', CYN)

# ======================= CELEBRATION + STATS =======================
STATS = [('10', 'ثواني', 'من الافتكاك للهدف'), ('35', 'متر تقريباً', 'حمل الكرة'),
         ('3', 'مدافعين', 'حوله لحظة التسديد'), ('0.25', 'xG تقديري', 'فرصة متوسطة')]
SUM = ['سوسيداد هاجم بأعداد وترك دفاعه مكشوف', 'مدريد حوّل الافتكاك لمرتدة بسرعة',
       'جري الزميل عزل فينيسيوس 1 ضد 1', 'التوقيت: سدد قبل وصول الانزلاق']

def celeb(d, k, t, to, dur, img):
    half = dur * 0.48
    # dark gradient at bottom/right for legibility
    a = env(to, 0.2, dur - 0.1, 0.5, 0.3)
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(95 * a)))
    a1 = env(to, 0.3, half, 0.4, 0.3)
    if a1:
        d.text((W - 60, 70), 'الهدف بالأرقام', font=font('900', 50), fill=rgba(YEL, a1), anchor='ra', direction='rtl')
        bw, gap = 260, 22; x0 = (W - (4 * bw + 3 * gap)) / 2
        for i, (n, u, s) in enumerate(STATS):
            ai = env(to, 0.45 + i * 0.18, half, 0.4, 0.3)
            x = W - x0 - (i + 1) * bw - i * gap; y = 430 + 40 * (1 - ai)
            d.rounded_rectangle([x, y, x + bw, y + 200], 18, fill=(8, 12, 22, int(225 * ai)))
            d.rectangle([x, y, x + bw, y + 7], fill=rgba(YEL, ai))
            d.text((x + bw / 2, y + 62), n, font=font('900', 72), fill=rgba(WHT, ai), anchor='mm')
            d.text((x + bw / 2, y + 125), u, font=font('700', 26), fill=rgba(YEL, ai), anchor='mm', direction='rtl')
            d.text((x + bw / 2, y + 165), s, font=font('400', 20), fill=rgba((200, 210, 225), ai), anchor='mm', direction='rtl')
        d.text((W - 60, 645), 'xG تقدير بصري — ليس رقماً رسمياً', font=font('400', 18), fill=rgba((170, 180, 195), a1), anchor='ra', direction='rtl')
    a2 = env(to, half + 0.1, dur - 0.1, 0.4, 0.3)
    if a2:
        d.rounded_rectangle([W - 760, 150, W - 40, 600], 22, fill=(8, 12, 22, int(215 * a2)))
        d.text((W - 75, 170), 'الخلاصة التكتيكية', font=font('900', 46), fill=rgba(YEL, a2), anchor='ra', direction='rtl')
        for i, s in enumerate(SUM):
            ai = env(to, half + 0.3 + i * 0.25, dur - 0.1, 0.35, 0.3)
            y = 270 + i * 78; x2 = W - 75 + 30 * (1 - ai)
            d.ellipse([x2 - 44, y + 4, x2, y + 48], fill=rgba(YEL, ai))
            d.text((x2 - 22, y + 26), str(i + 1), font=font('900', 26), fill=(10, 14, 24, int(255 * ai)), anchor='mm')
            d.text((x2 - 60, y), s, font=font('700', 30), fill=rgba(WHT, ai), anchor='ra', direction='rtl')

if __name__ == '__main__':
    os_ = __import__('os'); os_.makedirs('seg2', exist_ok=True)
    which = sys.argv[1:] or ['a', 'b', 'c', 'd', 'e', 'f']
    if 'a' in which: render('a_live', 2.6, 16.5, 1.0, live)
    if 'b' in which: render('b_aerial', 49.8, 57.8, 0.8, aerial)
    if 'c' in which: render('c_close1', 58.4, 61.7, 0.4, close1)
    if 'd' in which: render('d_close2', 61.7, 64.8, 0.5, close2)
    if 'e' in which: render('e_behind', 64.8, 69.8, 0.75, behind)
    if 'f' in which: render('f_celeb', 70.4, 75.0, 0.6, celeb)
