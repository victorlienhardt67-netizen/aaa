"""check.py -> refuses an edit that leaves the validated art direction. Must print OK before any final render."""
import difflib, json, os, re, sys, unicodedata
from PIL import ImageFont
P = open('src/edit/plan.tsx').read(); S = open('src/edit/scenes.tsx').read(); W = json.load(open('src/edit/words.json')); E = []; A = []
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
end = float(re.search(r'end:\s*([\d.]+)', P).group(1)); body = P[P.index('scenes:'):]
sc = [(m.group(1), float(m.group(2)), body[m.start():]) for m in re.finditer(r'kind:\s*"(fc|md)",(?:\s*capY:\s*\d+,)?\s*from:\s*([\d.]+)', body)]
sc = [(k, t, b[:b.index('kind:', 5)] if 'kind:' in b[5:] else b) for k, t, b in sc]
if not sc: sys.exit('ERREUR: aucune scene lue')
if [t for _, t, _ in sc] != sorted(t for _, t, _ in sc): E.append('scenes dans le desordre')
for r, why in ((r'fontFamily:(?!\s*(?:SERIF|"InstrumentSerif"))', 'autre police que Instrument Serif'), (r'\bspring\(|bounce|elastic', 'rebond interdit'), (r'fontWeight:\s*[5-9]\d\d', 'graisse interdite'), (r'borderRadius:\s*(999|9999)', 'pastille de texte interdite')):
    if re.search(r, S): E.append(why)
used = re.findall(r'<S\.(\w+)', P)
for u in {u for u in used if used.count(u) > 1}: E.append(f'scene {u} utilisee deux fois : chaque idee est unique')
if sc[0][0] == 'fc' and not re.search(r'behind=|behind:|over:', sc[0][2]): E.append('hook sans effet dans la premiere scene')
fx = [t for k, t, b in sc if k == 'md' or 'behind:' in b or 'over:' in b] + [end]
for a, b in zip(fx, fx[1:]):
    n = next((x for x in sc if x[1] > a), None); s = n[1] if n else a
    if b - s > 4.5 and n and n[0] == 'fc' and 'behind:' not in n[2] and 'over:' not in n[2]: E.append(f'{b-s:.1f}s sans effet a partir de {s:.1f}s (max 4.5)')
for k, t, b in sc:
    nx = next((x[1] for x in sc if x[1] > t), end)
    if k == 'md' and nx - t > 4.2: A.append(f'plein ecran de {nx-t:.1f}s a {t:.1f}s : on perd Candice, verifier')
    if k == 'fc' and nx - t > .8 and 'caps: []' in b: E.append(f'face camera sans sous-titres a {t:.1f}s')
    for m in re.finditer(r'\{\s*from:\s*([\d.]+),\s*big:\s*"([^"]*)"', b):
        c = float(m.group(1)); i = next((j for j, w in enumerate(W) if w['s'] >= c - .06), None); tok = m.group(2).split()
        if i is None: E.append(f'sous-titre hors video a {c}'); continue
        said = W[i:i + len(tok)]
        if difflib.SequenceMatcher(None, nz(''.join(tok)), nz(''.join(w['t'] for w in said))).ratio() < .72: E.append(f'sous-titre decale a {c}s : ecrit "{m.group(2)}" / dit "{" ".join(w["t"] for w in said)}"')
        if len(m.group(2)) > 46: E.append(f'sous-titre trop long a {c}s')
if end > 15 and end / len(sc) > 3: E.append(f'rythme trop lent : un plan toutes les {end/len(sc):.1f}s (video validee 2.3, max 3)')
for u in used:
    if not re.search(rf'export const {u}\b', S): E.append(f'scene {u} absente de scenes.tsx')
for f in set(re.findall(r'"([\w./-]+\.(?:png|jpe?g|webp))"', S)):
    if not os.path.exists('public/img/' + f): E.append(f'image absente : {f}')
for m in re.finditer(r'<Behind from=\{([\d.]+)\} to=\{([\d.]+)\}', S):
    a, b = [round(float(v) * 30) for v in m.groups()]; miss = [i for i in range(a, b) if not os.path.exists(f'public/img/matte/{i:05d}.webp')]
    if miss: E.append(f'detourage manquant {miss[0]/30:.1f}-{(miss[-1]+1)/30:.1f}s : tools/matte.py person {m.group(1)}-{m.group(2)}')
for m in re.finditer(r'<T ([^>]*?)size=\{(\d+)\}([^>]*)>([^<{]+)<', S):
    t = m.group(4).strip(); it = re.search(r'\bit\b', m.group(1) + m.group(3)); z = int(m.group(2))
    wd = ImageFont.truetype(f"public/fonts/InstrumentSerif-{'Italic' if it else 'Regular'}.ttf", 200).getlength(t) * z / 200 - .02 * z * len(t)
    if wd > 1045: E.append(f'texte trop large ({wd:.0f}px, max 1045) : "{t}" en {z}')
print('\n'.join('A VERIFIER: ' + a for a in A)); print('\n'.join('ERREUR: ' + e for e in E) or f'OK · {len(sc)} scenes · {len(used)} idees'); sys.exit(bool(E))
