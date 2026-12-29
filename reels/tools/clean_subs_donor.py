# Spatial subtitle cleaning (clean_subs.py) + a clean DONOR frame for a time range: inside [t0, t1] the
# text pixels are copied from the donor frame (same place, no text) instead of inpainted — no smears on
# hands/skin when the subject barely moves (e.g. a hook with clasped hands).
# Usage: CLEAN_T=140 CLEAN_D=13 python3 -I clean_subs_donor.py src dst y0 y1 x0 x1 donor_s t0 t1
import cv2, numpy as np, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clean_subs import text_mask

src, dst = sys.argv[1], sys.argv[2]
Y0, Y1, X0, X1 = (int(v) for v in sys.argv[3:7])
DON, T0, T1 = (float(v) for v in sys.argv[7:10])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
W, H = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cap.set(cv2.CAP_PROP_POS_FRAMES, int(DON * fps)); _, donor = cap.read(); donor = donor[Y0:Y1, X0:X1].copy()
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
w = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", dst], stdin=subprocess.PIPE)
i = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    band = f[Y0:Y1, X0:X1]
    m = text_mask(band)
    if m.any():
        if T0 <= i / fps <= T1:
            a = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7), np.uint8)).astype(np.float32) / 255, (0, 0), 3)[..., None]
            f[Y0:Y1, X0:X1] = (donor * a + band * (1 - a)).astype(np.uint8)
        else:
            f[Y0:Y1, X0:X1] = cv2.inpaint(band, m, 6, cv2.INPAINT_TELEA)
    w.stdin.write(f.tobytes())
    i += 1
w.stdin.close(); w.wait()
