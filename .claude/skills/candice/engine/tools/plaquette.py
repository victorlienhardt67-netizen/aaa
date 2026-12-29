"""plaquette.py out/plaquette.json -> out/plaquette.png : every visual, numbered, with the sentence it illustrates.
[{"img": "eddie.png", "titre": "Eddie", "phrase": "Eddie dans The Gentlemen", "t": "0:02"}, {"titre": "...", "manque": "photo a fournir"}]"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
J = json.load(open(sys.argv[1])); F = lambda s, i=0: ImageFont.truetype(f"public/fonts/InstrumentSerif-{'Italic' if i else 'Regular'}.ttf", s)
CW, CH, G = 380, 560, 30; n = 3; rows = (len(J) + n - 1) // n; im = Image.new('RGB', (n * CW + (n + 1) * G, 190 + rows * (CH + G)), '#EDE4D3'); d = ImageDraw.Draw(im); d.text((G, 40), 'Les visuels', font=F(110), fill='#1C1613')
def wrap(t, f, w):
    L = ['']
    for x in t.split():
        if d.textlength((L[-1] + ' ' + x).strip(), font=f) > w: L.append(x)
        else: L[-1] = (L[-1] + ' ' + x).strip()
    return L[:2]
for i, c in enumerate(J):
    x, y = G + i % n * (CW + G), 180 + i // n * (CH + G); d.rectangle((x, y, x + CW, y + 380), fill='#D8C9AE' if not c.get('manque') else '#E9B9A6')
    if c.get('img'):
        p = Image.open('public/img/' + c['img']).convert('RGBA'); p.thumbnail((CW - (30 if c['img'].endswith('png') else 0), 380 - (30 if c['img'].endswith('png') else 0))); im.paste(p, (x + (CW - p.width) // 2, y + (380 - p.height) // 2), p)
    else: [d.text((x + 20, y + 150 + 34 * k), l, font=F(32), fill='#7A2A16') for k, l in enumerate(wrap(c.get('manque', ''), F(32), CW - 40))]
    d.ellipse((x + 12, y + 12, x + 62, y + 62), fill='#1C1613'); d.text((x + 37, y + 36), str(i + 1), font=F(34), fill='#F4EFE6', anchor='mm'); d.text((x, y + 388), c['titre'], font=F(42), fill='#1C1613')
    d.text((x + CW, y + 398), c.get('t', ''), font=F(28), fill='#6B5B4C', anchor='ra'); [d.text((x, y + 440 + 32 * k), l, font=F(29, 1), fill='#4A3C30') for k, l in enumerate(wrap(c.get('phrase', ''), F(29, 1), CW))]
im.save('out/plaquette.png'); print('out/plaquette.png', im.size)
