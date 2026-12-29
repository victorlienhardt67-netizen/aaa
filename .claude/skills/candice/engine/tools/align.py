"""align.py out/brief.txt -> compares the brief with everything she said; writes out/cuts.json (draft) and prints the decisions to review.
For each sentence of the brief: every take found, the one kept (complete first, then the latest). The rest is listed, Claude decides."""
import difflib, json, re, sys, unicodedata
R = json.load(open('out/raw_words.json')); W = R['words']; B = open(sys.argv[1]).read()
nz = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower().replace('œ', 'oe')).encode('ascii', 'ignore').decode())
N = [nz(w['t']) for w in W]; FILL = {'euh', 'euhm', 'hum', 'hein', 'bah', 'ben', 'bon', 'voila', 'enfin', 'genre', 'quoi'}
NUM = dict(zip('1 2 3 4 5 6 7 8 9 10'.split(), 'un deux trois quatre cinq six sept huit neuf dix'.split()))
# spelling of the brief wins: a word heard almost like a word of the brief is that word
V = {}
for x in re.findall(r"[^\s]+", B):
    c = x.strip('.,;:!?…«»"()*'); V.setdefault(nz(c), c)
fix = {}
for i, x in enumerate(N):
    y = NUM.get(x, x)
    if y not in V and len(y) > 4: y = next(iter(difflib.get_close_matches(y, [v for v in V if len(v) > 4], 1, .8)), y)
    if y != x and y in V:
        tail = re.search(r'[.,;:!?…]*$', W[i]['t']).group(); c = V[y]; fix[str(i)] = (c if W[i]['t'][:1].isupper() or c[1:] != c[1:].lower() else c[:1].lower() + c[1:] if not c[:1].isupper() else c) + tail
    N[i] = y
sent = [s.strip() for s in re.split(r'(?<=[.!?…])\s+|\n+', B) if len(s.split()) >= 3]
keep, lose, miss = set(), set(), []
say = lambda a, b: ' '.join(w['t'] for w in W[a:b + 1])
print('PHRASES DU BRIEF')
for s in sent:
    q = [nz(x) for x in re.split(r"\s+", s)]; q = [x for x in q if x]; n = len(q); Q = set(q); C = []
    for i in range(len(N)):
        if N[i] not in Q: continue
        for ln in {max(3, int(n * .35)), max(3, int(n * .5)), max(3, int(n * .75)), n, n + 2, int(n * 1.3) + 1}:
            j = min(len(N), i + ln)
            while j > i + 1 and N[j - 1] not in Q: j -= 1
            r = difflib.SequenceMatcher(None, q, N[i:j], autojunk=False).ratio()
            if r > .42: C.append((r, i, j - 1))
    T = []
    for c in sorted(C, reverse=True):
        if all(c[2] < t[1] or c[1] > t[2] for t in T): T.append(c)
    if not T: miss.append(s); print(f'  ABSENTE   « {s} »'); continue
    T = [t for t in T if t[2] - t[1] >= 2 or t[0] > .8] or T
    top = max(t[0] for t in T); ok = max((t for t in T if t[0] >= top - .1), key=lambda t: t[1]); keep |= set(range(ok[1], ok[2] + 1))
    print(f'  « {s} »')
    for t in sorted(T, key=lambda t: t[1]):
        k = t is ok
        if not k and t[0] > .5: lose |= set(range(t[1], t[2] + 1))
        print(f"     {'GARDE ' if k else 'coupe ' if t[0] > .5 else 'proche'} {t[0]:.2f} [{t[1]}-{t[2]}] {W[t[1]]['s']:.1f}s  {say(t[1], t[2])}")
lose -= keep
rest = [i for i in range(len(W)) if i not in keep and i not in lose]
def runs(x):
    o = []
    for i in sorted(x):
        if o and o[-1][1] == i - 1: o[-1][1] = i
        else: o.append([i, i])
    return o
print('\nHORS BRIEF, a juger (garder si c\'est une vraie idee ou une liaison naturelle, sinon ajouter a drop) :')
for a, b in runs(rest): print(f'  [{a}-{b}] {W[a]["s"]:.1f}s  {say(a, b)}')
f = [i for i in keep if N[i] in FILL and N[i] not in {nz(x) for x in B.split()}]
print('\nTICS dans les prises gardees :', ', '.join(f'[{i}]{W[i]["t"]}' for i in sorted(f)) or 'aucun')
json.dump(dict(drop=runs(lose), drop_sec=[], fix=fix, max_pause=.35), open('out/cuts.json', 'w'), ensure_ascii=False)
print('\nORTHOGRAPHE reprise du brief :', ', '.join(f'{W[int(k)]["t"]} -> {v}' for k, v in fix.items()) or 'rien')
print(f'\nout/cuts.json ecrit : {len(lose)} mots deja coupes. Completer drop (hors brief, tics) et fix (orthographe du brief).' + (f' {len(miss)} phrase(s) du brief jamais dites : le signaler.' if miss else ''))
