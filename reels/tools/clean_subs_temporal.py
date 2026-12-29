# Remove burned-in subtitles by TEMPORAL fill: each text pixel takes the value of the same pixel in the
# nearest frame (±2 s) where it was not covered by text; only what is never uncovered is inpainted.
# Much cleaner than spatial inpaint when the text touches hands/skin (no smears). Static camera only.
# Usage: CLEAN_T=140 CLEAN_D=13 python3 -I clean_subs_temporal.py src.mp4 dst.mp4 y0 y1 x0 x1
import cv2, numpy as np, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clean_subs import text_mask

src, dst = sys.argv[1], sys.argv[2]
Y0, Y1, X0, X1 = (int(v) for v in sys.argv[3:7])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
n = len(frames)
bands = np.stack([f[Y0:Y1, X0:X1] for f in frames])
masks = np.stack([text_mask(b) > 0 for b in bands])
out = bands.copy()
todo = masks.copy()
R = int(fps * 2)
for d in range(1, R + 1):
    for s in (d, -d):
        if not todo.any():
            break
        idx = np.arange(n)
        j = np.clip(idx + s, 0, n - 1)
        valid = (idx + s >= 0) & (idx + s < n)
        take = todo & ~masks[j] & valid[:, None, None]
        out[take] = bands[j][take]
        todo &= ~take
print("unfilled px:", int(todo.sum()))
w = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{frames[0].shape[1]}x{frames[0].shape[0]}", "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", dst], stdin=subprocess.PIPE)
for i, f in enumerate(frames):
    b = out[i]
    if todo[i].any():
        b = cv2.inpaint(b, todo[i].astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
    # soften the seams of the filled pixels
    m = cv2.GaussianBlur(masks[i].astype(np.float32), (0, 0), 1.5)[..., None]
    f[Y0:Y1, X0:X1] = (b * m + f[Y0:Y1, X0:X1] * (1 - m) * (1 - masks[i][..., None]) + b * (1 - m) * masks[i][..., None]).astype(np.uint8)
    w.stdin.write(f.tobytes())
w.stdin.close(); w.wait()
