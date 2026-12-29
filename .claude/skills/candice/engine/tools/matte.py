"""matte.py person 0-2.1,14.8-18.3   -> public/img/matte/NNNNN.webp : her, cut out frame by frame (only on the ranges used by <Behind>)
   matte.py cut photo.jpg name [x0,y0,x1,y1]  -> public/img/name.png : object or character cut-out (crop in fractions)"""
import cv2, numpy as np, onnxruntime as ort, os, sys, time
o = ort.SessionOptions(); o.intra_op_num_threads = os.cpu_count()
S = ort.InferenceSession('models/matte.onnx', o, providers=['CPUExecutionProvider']); n = S.get_inputs()[0].name
def alpha(f):
    x = cv2.cvtColor(cv2.resize(f, (1024, 1024), interpolation=cv2.INTER_AREA if max(f.shape) > 1024 else cv2.INTER_CUBIC), 4).astype('f4')
    y = S.run(None, {n: ((x - 128) / 256).transpose(2, 0, 1)[None]})[0].squeeze()
    return np.clip((cv2.resize(y, (f.shape[1], f.shape[0]), interpolation=cv2.INTER_CUBIC) - .08) / .84, 0, 1)
if sys.argv[1] == 'person':
    # one frame out of STEP goes through the network, the others are deduced from the motion (optical flow): twice as fast, same edges
    STEP = int(os.environ.get('STEP', 2)); budget = float(os.environ.get('BUDGET', 90)); t = time.time(); c = 0
    os.makedirs('public/img/matte', exist_ok=True); cap = cv2.VideoCapture('public/media/cut.mp4'); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    P = lambda i: f'public/img/matte/{i:05d}.webp'; G = lambda f: cv2.cvtColor(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), 6)
    def save(i, f, m): cv2.imwrite(P(i) + '.tmp.webp', np.dstack([f, (m * 255).astype('u1')]), [cv2.IMWRITE_WEBP_QUALITY, 88]); os.replace(P(i) + '.tmp.webp', P(i))
    def warp(src, dst, m):  # matte of src seen at dst
        w = cv2.resize(D.calc(G(dst), G(src), None), (1080, 1920)) * 2; y, x = np.mgrid[0:1920, 0:1080].astype('f4'); return cv2.remap(m, x + w[..., 0], y + w[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for r in sys.argv[2].split(','):
        a, b = [int(round(float(v) * 30)) for v in r.split('-')]; b = min(b, int(cap.get(7))); keys = sorted(set(range(a, b, STEP)) | {b - 1}); last = None
        for k in keys:
            lo = last[0] + 1 if last else a
            if all(os.path.exists(P(i)) for i in range(lo, k + 1)): last = (k, None, None); continue  # done earlier, reloaded below if needed
            if time.time() - t > budget: print(f'PAS FINI: relancer la meme commande (arrete a {k/30:.1f}s)'); sys.exit(3)
            cap.set(1, lo); F = [cap.read()[1] for _ in range(lo, k + 1)]; f = F[-1]; m = alpha(f)
            n8, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype('u1'))
            if n8 > 2: m = m * cv2.dilate((lab == 1 + st[1:, 4].argmax()).astype('u1'), np.ones((9, 9)))
            m[1000:] = np.maximum(m[1000:], np.maximum.accumulate(m[1000:], 0))  # lap, book, hands: solid, never see-through
            if last and last[1] is None:
                old = cv2.imread(P(last[0]), -1); cap.set(1, last[0]); last = (last[0], cap.read()[1], old[..., 3].astype('f4') / 255)
            if last: m = .75 * m + .25 * warp(last[1], f, last[2])  # steadies the edges
            for j, g in enumerate(F[:-1]): u = (lo + j - last[0]) / (k - last[0]); save(lo + j, g, (1 - u) * warp(last[1], g, last[2]) + u * warp(f, g, m)); c += 1
            save(k, f, m); last = (k, f, m); c += 1
    print(f'OK {c} images, {(time.time()-t)/max(1,c):.2f}s/image')
else:
    im = cv2.imread(sys.argv[2]); h, w = im.shape[:2]; a, b, c, d = [float(v) for v in (sys.argv[4] if len(sys.argv) > 4 else '0,0,1,1').split(',')]
    im = im[int(b * h):int(d * h), int(a * w):int(c * w)]; m = alpha(im); s = (m > .95).astype('f4')
    num = cv2.GaussianBlur(im.astype('f4') * s[..., None], (0, 0), 3); den = cv2.GaussianBlur(s, (0, 0), 3)[..., None]
    im2 = np.where(m[..., None] < .95, np.where(den > .02, num / np.maximum(den, 1e-3), im), im).clip(0, 255).astype('u1')
    ys, xs = np.where(m > .05); y0, y1, x0, x1 = max(ys.min() - 4, 0), ys.max() + 4, max(xs.min() - 4, 0), xs.max() + 4
    r = np.dstack([im2, (m * 255).astype('u1')])[y0:y1, x0:x1]; cv2.imwrite(f'public/img/{sys.argv[3]}.png', r); H, Wd = r.shape[:2]
    side = [k for k, v in dict(haut=m[0].max(), bas=m[-1].max(), gauche=m[:, 0].max(), droite=m[:, -1].max()).items() if v > .5]
    print(f'{sys.argv[3]}.png {Wd}x{H}' + (f'  BORDS COUPES: {", ".join(side)} -> placer ce bord hors cadre ou derriere un element' if side else ''))
