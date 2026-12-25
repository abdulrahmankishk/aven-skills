import cv2, json, sys
FPS = 25
cap = cv2.VideoCapture('input.mp4')
frames = {}
a, b = int(float(sys.argv[1]) * FPS), int(float(sys.argv[2]) * FPS)
i = 0
while True:
    ok, f = cap.read()
    if not ok or i > b: break
    if i >= a: frames[i] = f
    i += 1

def make_tracker():
    # CSRT مش موجود في opencv 5.x العادي؛ نختار أول متتبع متاح
    for name in ('TrackerCSRT_create', 'TrackerMIL_create', 'TrackerNano_create'):
        fn = getattr(cv2, name, None)
        if fn is not None:
            return fn(), name
    if hasattr(cv2, 'TrackerCSRT'):
        return cv2.TrackerCSRT.create(), 'TrackerCSRT'
    raise RuntimeError('مفيش متتبع متاح في نسخة OpenCV دي')


def track(init_idx, box, lo, hi):
    res = {}
    for direction, rng in ((1, range(init_idx, hi + 1)), (-1, range(init_idx, lo - 1, -1))):
        tr, _name = make_tracker()
        tr.init(frames[init_idx], tuple(box))
        for k in rng:
            if k == init_idx:
                res[k] = list(box); continue
            ok, bb = tr.update(frames[k])
            res[k] = [round(v, 1) for v in bb] if ok else None
    return res

T = json.load(open(sys.argv[3]))
out = {}
for name, t in T.items():
    idx = int(round(t['t'] * FPS))
    out[name] = track(idx, t['box'], int(t['lo'] * FPS), int(t['hi'] * FPS))
    print(name, 'done', file=sys.stderr)
json.dump(out, open(sys.argv[4], 'w'))
