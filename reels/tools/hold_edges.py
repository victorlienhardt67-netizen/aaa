"""Hold the first/last clean frame around each usable face-cam range, so 8-frame dissolves never reveal the cards of the original edit.
usage: hold_edges.py in.mp4 out.mp4 matte_dir a-b,c-d   (seconds)"""
import cv2, os, shutil, subprocess, sys
src, dst, mdir, rng = sys.argv[1:5]; PAD = 12
R = [(int(round(float(a) * 30)) + 1, int(round(float(b) * 30)) - 2) for a, b in (r.split('-') for r in rng.split(','))]
R[0] = (0, R[0][1]); cap = cv2.VideoCapture(src); N = int(cap.get(7)); R[-1] = (R[-1][0], N - 1)
sub = {}
for a, b in R:
    for k in range(1, PAD + 1):
        if a - k >= 0: sub.setdefault(a - k, a)
        if b + k < N: sub[b + k] = b
clean = lambda i: any(a <= i <= b for a, b in R)
sub = {k: v for k, v in sub.items() if not clean(k)}
keep = {}
for i in range(N):
    ok, f = cap.read()
    if i in sub.values(): keep[i] = f
cap = cv2.VideoCapture(src)
p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i {src} -map 0:v -map 1:a -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p -g 15 -c:a copy {dst}'.split(), stdin=subprocess.PIPE)
for i in range(N):
    ok, f = cap.read(); p.stdin.write((keep[sub[i]] if i in sub else f).tobytes())
p.stdin.close(); p.wait()
for k, v in sub.items():
    s, d = f'{mdir}/{v:05d}.webp', f'{mdir}/{k:05d}.webp'
    if os.path.exists(d) and os.path.exists(s): shutil.copy(s, d)
print('held', len(sub), 'frames')
