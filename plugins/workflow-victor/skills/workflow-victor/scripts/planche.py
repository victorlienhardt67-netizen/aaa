#!/usr/bin/env python3
"""Planches d'images pour que l'IA *voie* ce qu'elle a produit (contrôle visuel, choix du casting).

  python3 planche.py bandes [--n 5] [--debut] --out qa/ clips/H1a.mp4 clips/V02.mp4 ...
      Une bande par clip : n images réparties de la première à la dernière (0, 25, 50, 75, 100 % pour n=5),
      chaque image marquée de son temps. --debut ajoute 4 images par seconde sur la première seconde et demie
      (plans parlés : bouche avant la réplique, première image parasite). Sortie : qa/{id}.jpg

  python3 planche.py options --titre "Claire" --out casting_claire.jpg opt1.png opt2.png opt3.png
      Les options côte à côte, numérotées 1, 2, 3… (numéros ajoutés ici, jamais générés dans l'image).

  python3 planche.py grille [--cols 4] --out frames.jpg H1a.png H1b.png ...
      Planche de frames étiquetées par leur nom de fichier (id du plan), dans l'ordre donné.

Lire chaque planche avec l'outil de lecture d'images : c'est le contrôle visuel du skill (references/qa.md).
"""
import argparse, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 270, 480   # une vignette 9:16

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
              "/System/Library/Fonts/Supplemental/Arial Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def label(im, text, size=22, pos="tl"):
    d = ImageDraw.Draw(im); f = font(size)
    x0, y0, x1, y1 = d.textbbox((0, 0), text, font=f); w, h = x1 - x0 + 12, y1 - y0 + 10
    x = 4 if pos[1] == "l" else (im.width - w) // 2
    y = 4 if pos[0] == "t" else im.height - h - 4
    d.rectangle([x, y, x + w, y + h], fill=(0, 0, 0)); d.text((x + 6, y + 3 - y0), text, font=f, fill=(255, 255, 0))
    return im

def fit(im):
    im = im.convert("RGB"); r = min(W / im.width, H / im.height)
    im = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    bg = Image.new("RGB", (W, H), (40, 40, 40)); bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return bg

def duration(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def frame(p, t, tmp):
    out = os.path.join(tmp, f"f_{t:.3f}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t):.3f}", "-i", p, "-frames:v", "1", out], check=True)
    if not os.path.exists(out):   # dernière image : reculer un peu
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", p, "-frames:v", "1", out], check=True)
    return Image.open(out)

def row(ims, gap=4):
    out = Image.new("RGB", (len(ims) * (W + gap) - gap, H), (255, 255, 255))
    for i, im in enumerate(ims): out.paste(im, (i * (W + gap), 0))
    return out

def bandes(a):
    os.makedirs(a.out, exist_ok=True)
    for p in a.fichiers:
        L = duration(p); n = max(2, a.n)
        ts = [min(L - 0.05, L * i / (n - 1)) for i in range(n)]
        if a.debut: ts = sorted(set([round(x * 0.25, 2) for x in range(7) if x * 0.25 < L]) | set(ts))
        with tempfile.TemporaryDirectory() as tmp:
            ims = [label(fit(frame(p, t, tmp)), f"{t:.2f}s") for t in ts]
        name = os.path.splitext(os.path.basename(p))[0]
        img = row(ims); img = label(img, name, 26, "bl"); out = os.path.join(a.out, f"{name}.jpg")
        img.save(out, quality=85); print(out)

def options(a):
    ims = [label(fit(Image.open(p)), str(i + 1), 44) for i, p in enumerate(a.fichiers)]
    img = row(ims, 8)
    if a.titre:
        top = Image.new("RGB", (img.width, 56), (255, 255, 255)); ImageDraw.Draw(top).text((10, 10), a.titre, font=font(32), fill=(0, 0, 0))
        full = Image.new("RGB", (img.width, img.height + 56), (255, 255, 255)); full.paste(top, (0, 0)); full.paste(img, (0, 56)); img = full
    img.save(a.out, quality=88); print(a.out)

def grille(a):
    ims = [label(fit(Image.open(p)), os.path.splitext(os.path.basename(p))[0]) for p in a.fichiers]
    rows = [row(ims[i:i + a.cols]) for i in range(0, len(ims), a.cols)]
    out = Image.new("RGB", (max(r.width for r in rows), len(rows) * (H + 4) - 4), (255, 255, 255))
    for i, r in enumerate(rows): out.paste(r, (0, i * (H + 4)))
    out.save(a.out, quality=85); print(a.out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("bandes"); b.add_argument("--n", type=int, default=5); b.add_argument("--debut", action="store_true")
    b.add_argument("--out", default="qa"); b.add_argument("fichiers", nargs="+")
    o = sp.add_parser("options"); o.add_argument("--titre"); o.add_argument("--out", required=True); o.add_argument("fichiers", nargs="+")
    g = sp.add_parser("grille"); g.add_argument("--cols", type=int, default=4); g.add_argument("--out", required=True); g.add_argument("fichiers", nargs="+")
    a = ap.parse_args(); {"bandes": bandes, "options": options, "grille": grille}[a.cmd](a)
