"""candice02: remove her burned-in captions (text = bright strokes that are NOT permanently there, lace is),
rebuild the wall behind the opening banner from a clean frame, add a 1.2 s boomerang tail, upscale to 1080x1920."""
import cv2, numpy as np, subprocess, sys
src, dst = sys.argv[1:3]
only = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
cap = cv2.VideoCapture(src); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
N = len(F); print(N, F[0].shape, flush=True)
Y0, Y1, X0, X1 = 815, 975, 150, 575
def text_core(f):
    b = f[Y0:Y1, X0:X1]; g = b.min(axis=2)
    m = ((g > 214) & (b.max(axis=2) - g < 32)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((2, 2), np.uint8)))
    o = np.zeros_like(m)
    for j in range(1, n):
        x, y, w, h, ar = st[j]
        if x + X0 < 204 or h > 58 or ar < 8 or (y + Y0 < 822 and x + X0 > 470): continue  # sleeve / shoulder lace, specks
        o[lab == j] = 1
    o[:, 246 - X0:380 - X0] |= m[:, 246 - X0:380 - X0]  # letters fused with the sleeve lace
    return o
raw = np.array([text_core(f) for f in F])
# letters touching the sleeve lace: thick strokes that are not there most of the time
EX = slice(200 - X0, 262 - X0)
edge = np.array([cv2.morphologyEx(((f[Y0:Y1, X0:X1].min(axis=2) > 222)).astype(np.uint8)[:, EX], cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)) for f in F])
ec = np.concatenate([np.zeros((1,) + edge.shape[1:], np.int32), np.cumsum(edge, 0, dtype=np.int32)])
for i in range(N):
    lo, hi = max(0, i - 120), min(N, i + 120); raw[i][:, EX] |= edge[i] & ((ec[hi] - ec[lo]) / (hi - lo) < .3).astype(np.uint8)
# hard cuts of the face-cam (cards / zooms) so the permanence window never crosses one
sm = [cv2.resize(f, (72, 128)).astype(np.int16) for f in F]
cuts = [0] + [i for i in range(1, N) if np.abs(sm[i] - sm[i - 1]).mean() > 9] + [N]
seg = np.zeros((N, 2), int)
for a, b in zip(cuts, cuts[1:]): seg[a:b] = (a, b)
print('cuts', [round(c / 30, 2) for c in cuts], flush=True)
plate = F[int(3.6 * 30)]
CAND = [F[int(t * 30)] for t in (3.4, 3.8, 4.2, 4.6, 7.4, 7.9, 12.2, 13.0, 14.0, 15.0, 16.0)]
best = {}
orb = cv2.ORB_create(3000)
def banner(i, f):
    if i >= int(1.97 * 30): return f
    mp = np.zeros(plate.shape[:2], np.uint8); mp[420:760, 520:] = 255; mp[430:720, :230] = 255
    mf = np.zeros_like(mp); mf[430:760, 470:] = 255; mf[430:740, :200] = 255
    a, da = orb.detectAndCompute(cv2.cvtColor(plate, 6), mp); b, db = orb.detectAndCompute(cv2.cvtColor(f, 6), mf)
    m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, True).match(da, db), key=lambda x: x.distance)[:150]
    A, inl = cv2.estimateAffinePartial2D(np.float32([a[x.queryIdx].pt for x in m]), np.float32([b[x.trainIdx].pt for x in m]), ransacReprojThreshold=2)
    w = cv2.warpAffine(plate, A, (720, 1280), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if only is not None: print(i, A.round(3).tolist(), int(inl.sum()))
    st = f[376:404, 190:480].astype(np.float32)
    def fit(P):
        W_ = cv2.warpAffine(P, A, (720, 1280), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        r = cv2.matchTemplate(W_[362:418, 172:498].astype(np.float32), st, cv2.TM_SQDIFF); v, _, (dx, dy), _ = cv2.minMaxLoc(r)
        return v, W_, dx - 18, dy - 14
    key = i < 29
    if key not in best: best[key] = min(range(len(CAND)), key=lambda q: fit(CAND[q])[0])
    v, W_, dx, dy = fit(CAND[best[key]])
    H_ = cv2.warpAffine(W_, np.float32([[1, 0, -dx], [0, 1, -dy]]), (720, 1280), borderMode=cv2.BORDER_REPLICATE)
    hm = np.zeros(plate.shape[:2], np.float32); hm[255:, 150:500] = 1; hm = cv2.GaussianBlur(hm, (0, 0), 10)[..., None]
    w = (w * (1 - hm) + H_ * hm).astype(np.uint8)
    # the overlay = where frame and rebuilt wall differ, above the hair
    M = np.zeros(plate.shape[:2], np.float32); M[:372] = 1; M[:418, 462:] = 1
    M = cv2.GaussianBlur(M, (0, 0), 3)[..., None]
    return (f * (1 - M) + w * M).astype(np.uint8)
# ---- donor-based repair: real knit copied from other frames, carried by optical flow measured AROUND the caption
WY0, WY1, WX0, WX1 = 720, 1070, 90, 670
def solid(i):
    a, b = seg[i]; m = raw[max(a, i - 6):min(b, i + 7)].max(0)
    if m.any():
        m = cv2.morphologyEx(cv2.dilate(m, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 21), np.uint8))
        m = cv2.dilate(m, np.ones((11, 11), np.uint8))
    o = np.zeros((WY1 - WY0, WX1 - WX0), np.uint8); o[Y0 - WY0:Y1 - WY0, X0 - WX0:X1 - WX0] = m
    return o
MASK = [solid(i) for i in range(N)]
def tight(i):
    a, b = seg[i]; m = cv2.dilate(raw[max(a, i - 2):min(b, i + 5)].max(0), np.ones((13, 11), np.uint8))
    o = np.zeros((WY1 - WY0, WX1 - WX0), np.uint8); o[Y0 - WY0:Y1 - WY0, X0 - WX0:X1 - WX0] = m
    return o
TM = [tight(i) for i in range(N)]
hand = F[int(12.5 * 30)][300:420, 20:200].astype(np.int16)
isface = np.array([np.abs(f[300:420, 20:200].astype(np.int16) - hand).mean() < 9 for f in F])
def zoomA(i):
    a, b = seg[i]
    if not (b <= 30 or 24.7 * 30 < a < 25 * 30): return None
    return AZ
AZ = np.float32([[1.231, 0, -80.6], [0, 1.231, -149.3]])
S = 6
def win(f): return f[WY0:WY1, WX0:WX1]
def small(x): return cv2.resize(x, ((WX1 - WX0) // S, (WY1 - WY0) // S), interpolation=cv2.INTER_AREA).astype(np.float32)
ids = np.where(isface)[0][::2]
def pool(A):
    if A is None: return np.array([small(win(F[j])) for j in ids]), np.array([small(TM[j] * 255) > 25 for j in ids])
    im, mk = [], []
    for j in ids:
        im.append(small(win(cv2.warpAffine(F[j], A, (720, 1280))))); full = np.zeros((1280, 720), np.uint8); full[WY0:WY1, WX0:WX1] = TM[j] * 255
        mk.append(small(win(cv2.warpAffine(full, A, (720, 1280)))) > 40)
    return np.array(im), np.array(mk)
P0, M0 = pool(None); PZ, MZ = pool(AZ); print('pool', P0.shape, flush=True)
CH = 14
donor = {}
def pick(c):
    i = min(N - 1, c * CH + CH // 2)
    A = zoomA(i); P, M = (P0, M0) if A is None else (PZ, MZ)
    m = small(MASK[i] * 255) > 40
    if not m.any(): return None
    w = (~m)[None] & ~M
    d = (((P - small(win(F[i]))) ** 2).sum(-1) * w).sum((1, 2)) / np.maximum(1, w.sum((1, 2)))
    res, left = [], m.copy()
    for _ in range(6):  # each next donor covers what the previous ones still hide
        if left.sum() < 3: break
        ov = (M & left).sum((1, 2)) / left.sum()
        q = int(np.argmin(d * .5 + 2500 * ov)); res.append(ids[q]); left &= cv2.dilate(M[q].astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    return tuple(res)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
import threading; tl = threading.local()
def colfill(im, mm):
    fill = im.copy()
    for x in np.where(mm.any(0))[0]:
        d = np.diff(np.concatenate([[0], (mm[:, x] > 0).astype(int), [0]]))
        for u0, u1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            t = np.linspace(0, 1, u1 - u0)[:, None]; fill[u0:u1, x] = im[max(0, u0 - 6):u0, x].mean(0) * (1 - t) + im[u1:u1 + 6, x].mean(0) * t
    return cv2.GaussianBlur(fill, (0, 0), sigmaX=4, sigmaY=1.5)
def one(i, j, cur, m, ca):
    A = zoomA(i)
    if A is None: D, dm = win(F[j]).astype(np.float32), TM[j]
    else:
        D = win(cv2.warpAffine(F[j], A, (720, 1280), flags=cv2.INTER_CUBIC)).astype(np.float32)
        full = np.zeros((1280, 720), np.uint8); full[WY0:WY1, WX0:WX1] = TM[j]; dm = win(cv2.warpAffine(full, A, (720, 1280), flags=cv2.INTER_NEAREST))
    da = np.where(dm[..., None] > 0, colfill(D, dm), D)
    fl = tl.d.calc(cv2.cvtColor(ca.astype(np.uint8), 6), cv2.cvtColor(da.astype(np.uint8), 6), None)
    w = 1 - cv2.dilate(np.maximum(m, dm), np.ones((7, 7), np.uint8)).astype(np.float32)
    bw = cv2.GaussianBlur(w, (0, 0), 12) + 1e-3
    fs = np.dstack([cv2.GaussianBlur(fl[..., q] * w, (0, 0), 12) / bw for q in (0, 1)])
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(np.float32)
    W = cv2.remap(D, xx + fs[..., 0], yy + fs[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    wm = cv2.remap(dm.astype(np.float32), xx + fs[..., 0], yy + fs[..., 1], cv2.INTER_LINEAR)
    ok = (1 - m) * (wm < .05); bo = cv2.GaussianBlur(ok.astype(np.float32), (0, 0), 12) + 1e-3
    df = np.clip(cur - W, -35, 35)
    corr = np.dstack([cv2.GaussianBlur(df[..., q] * ok, (0, 0), 12) / bo for q in range(3)])
    return W + corr, cv2.GaussianBlur((wm > .05).astype(np.float32), (0, 0), 1.5)[..., None]
def patch(i, js):
    if not hasattr(tl, 'd'): tl.d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    m = MASK[i]; cur = win(F[i]).astype(np.float32); cf = colfill(cur, m); ca = np.where(m[..., None] > 0, cf, cur)
    r = cf
    for j in reversed(js):
        W, h = one(i, j, cur, m, ca); r = W * (1 - h) + r * h
    return r
def clean(i):
    f = F[i].copy()
    if isface[i] or zoomA(i) is not None or i < 62:
        m = MASK[i]
        if m.any():
            c = i // CH; j = donor[c] if donor.get(c) is not None else next((donor[q] for q in (c - 1, c + 1) if donor.get(q) is not None), None)
            if j is not None:
                r = patch(i, j); o = i % CH
                j2 = donor.get(c + 1)
                if o >= CH - 5 and j2 is not None and seg[i][1] > (c + 1) * CH and j2 != j:
                    k = (o - (CH - 6)) / 6; r = r * (1 - k) + patch(i, j2) * k
                al = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)[..., None]
                f[WY0:WY1, WX0:WX1] = np.clip(win(f) * (1 - al) + r * al, 0, 255).astype(np.uint8)
    return banner(i, f)
need = range(0, N // CH + 1) if only is None else sorted({int(t * 30) // CH + q for t in only for q in (0, 1)})
for c in need: donor[c] = pick(c)
print('donors', len(donor), flush=True)
if only is not None:
    rows = [np.vstack([F[int(t * 30)], clean(int(t * 30))]) for t in only]
    cv2.imwrite(dst, np.hstack(rows)); sys.exit()
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "720x1280", "-r", "30", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a",
    "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.45", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", dst], stdin=subprocess.PIPE)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex:
    out = None
    for i0 in range(0, N, 64):
        for r in ex.map(clean, range(i0, min(N, i0 + 64))): ff.stdin.write(r.tobytes())
for i in range(N - 2, N - 40, -1): ff.stdin.write(clean(i).tobytes())
ff.stdin.close(); ff.wait()
