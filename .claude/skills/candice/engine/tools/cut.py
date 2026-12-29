"""cut.py out/cuts.json  -> public/media/cut.mp4 (1080x1920, 30 fps, -14 LUFS) + src/edit/words.json (times of the cut video).
cuts.json: {"drop": [[first_word, last_word], ...], "drop_sec": [[a, b], ...], "fix": {"12": "Kendall", "13": ""}, "max_pause": 0.35, "crop_x": 0.5}
`fix` corrects spelling from the brief (one token per spoken word; "" merges the word into the previous one)."""
import json, subprocess, sys
import numpy as np
R = json.load(open('out/raw_words.json')); C = json.load(open(sys.argv[1])); W = R['words']; FPS = 30
drop = set(i for a, b in C.get('drop', []) for i in range(a, b + 1)); mp = C.get('max_pause', .35)
on = np.array([c == '1' for c in R['speech']]); n = len(on)
def snap(t, d):  # move a cut point to the nearest quiet moment, never into speech
    i = int(t * 100)
    for k in range(0, 14):
        j = i + d * k
        if 0 <= j < n and not on[j]: return j / 100
    return t
keep = []  # contiguous runs of kept words
for i, w in enumerate(W):
    if i in drop: continue
    if keep and keep[-1][1] == i - 1 and w['s'] - W[i - 1]['e'] <= mp: keep[-1][1] = i
    else: keep.append([i, i])
seg = []
for a, b in keep:
    lo = W[a - 1]['e'] if a else 0; hi = W[b + 1]['s'] if b + 1 < len(W) else R['dur']
    s = max(lo if a and a - 1 not in drop else lo, W[a]['s'] - .09); s = max(0, snap(s, -1) if s > lo else s)
    e = min(hi, W[b]['e'] + (.16 if W[b]['t'][-1:] in '.?!' else .10)); e = min(hi, snap(e, 1)) if e < hi else e
    seg.append([max(s, seg[-1][1] if seg else 0), min(e, R['dur'])])
for x, y in C.get('drop_sec', []):
    seg = [q for s, e in seg for q in ([[s, e]] if e <= x or s >= y else [[s, x], [y, e]]) if q[1] - q[0] > .05]
seg = [[round(s * FPS), round(e * FPS)] for s, e in seg]; seg = [q for q in seg if q[1] > q[0]]
out, t, at = [], 0, []; fix = C.get('fix', {})
for s, e in seg:
    for i, w in enumerate(W):
        if i in drop or not (s - 3 <= w['s'] * FPS < e): continue
        if fix.get(str(i)) == '' and out: out[-1]['e'] = round((t + min(e, w['e'] * FPS) - s) / FPS, 2); continue
        out.append(dict(t=fix.get(str(i), w['t']), s=round((t + max(0, w['s'] * FPS - s)) / FPS, 2), e=round((t + min(e, w['e'] * FPS) - s) / FPS, 2)))
    t += e - s; at.append(round(t / FPS, 2))
json.dump(at[:-1], open('src/edit/cuts.json', 'w'))
v = R['video']; f = [f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-ow)*{C.get('crop_x', .5)}:(ih-oh)/2,setsar=1,split={len(seg)}" + ''.join(f'[v{i}]' for i in range(len(seg))), f"[0:a]aresample=48000,asplit={len(seg)}" + ''.join(f'[a{i}]' for i in range(len(seg)))]
for i, (s, e) in enumerate(seg):
    d = (e - s) / FPS; f += [f'[v{i}]trim=start_frame={s}:end_frame={e},setpts=PTS-STARTPTS[x{i}]', f'[a{i}]atrim={s/FPS:.4f}:{e/FPS:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0,d-.018):.4f}:d=0.018[y{i}]']
f.append(''.join(f'[x{i}][y{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=1:a=1[v][a]')
open('out/cut.filter', 'w').write(';'.join(f + ['[a]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9[b]']))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-filter_complex_script', 'out/cut.filter', '-map', '[v]', '-map', '[b]', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-g', '15', '-pix_fmt', 'yuv420p', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', 'public/media/cut.mp4'], check=True)
json.dump(out, open('src/edit/words.json', 'w'), ensure_ascii=False, indent=0)
print(f"{R['dur']:.1f}s -> {t/FPS:.2f}s · {len(seg)} plans · {len(out)} mots"); print('COUPE :'); [print('  -', ' '.join(w['t'] for w in W[a:b + 1])) for a, b in C.get('drop', [])]
print('MOTS :', ' '.join(f"{w['t']}<{w['s']}>" for w in out))
