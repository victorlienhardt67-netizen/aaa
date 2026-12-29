"""Matte Candice on a few time ranges -> alpha PNG sequences, so type and images can live BEHIND her.
usage: matte.py model.onnx video outdir a-b,c-d (seconds)"""
import cv2, numpy as np, onnxruntime as ort, os, sys
mdl, vid, out, rng = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
o = ort.SessionOptions(); o.intra_op_num_threads = 4; S = ort.InferenceSession(mdl, o, providers=['CPUExecutionProvider']); nm = S.get_inputs()[0].name
cap = cv2.VideoCapture(vid)
for r in rng.split(','):
    a, b = [int(round(float(x) * 30)) for x in r.split('-')]; cap.set(cv2.CAP_PROP_POS_FRAMES, a); prev = None
    for i in range(a, b):
        ok, f = cap.read()
        x = cv2.cvtColor(cv2.resize(f, (1024, 1024), interpolation=cv2.INTER_AREA), 4) / 255. - .5
        y = S.run(None, {nm: x.transpose(2, 0, 1)[None].astype('f4')})[0].squeeze(); y = (y - y.min()) / (y.max() - y.min() + 1e-6)
        m = np.clip((cv2.resize(y, (1080, 1920), interpolation=cv2.INTER_CUBIC) - .12) / .76, 0, 1)
        n, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype('u1')); 
        if n > 2: m *= cv2.dilate((lab == 1 + st[1:, 4].argmax()).astype('u1'), np.ones((9, 9)))
        m = m if prev is None else .7 * m + .3 * prev; prev = m
        cv2.imwrite(f'{out}/{i:05d}.webp', np.dstack([f, (m * 255).astype('u1')]), [cv2.IMWRITE_WEBP_QUALITY, 88])
    print(r, flush=True)
