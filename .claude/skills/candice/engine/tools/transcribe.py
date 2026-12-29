"""transcribe.py <video or a.mp4,b.mp4> [mots, noms, propres]  -> out/raw_words.json + out/transcript.txt (numbered, pauses and repetitions flagged)."""
import difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np
from faster_whisper import WhisperModel
os.makedirs('out', exist_ok=True); vid = sys.argv[1]
if ',' in vid:  # rush sent in several files: joined in the given order
    v = vid.split(','); n = len(v)
    F = ';'.join(f'[{i}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]' for i in range(n)) + ';' + ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + [x for f in v for x in ('-i', f)] + ['-filter_complex', F, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'aac', '-b:a', '256k', 'out/raw.mp4'], check=True); vid = 'out/raw.mp4'
hint = sys.argv[2] if len(sys.argv) > 2 else ''
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout, 'f4')
m = WhisperModel('models/whisper', device='cpu', compute_type='int8', cpu_threads=os.cpu_count())
# speech energy first: each take is transcribed ALONE, otherwise Whisper silently merges a false start with the good take
H = 160; rms = np.sqrt(np.convolve(a[:len(a) // H * H].reshape(-1, H).__pow__(2).mean(1), np.ones(5) / 5, 'same')); db = 20 * np.log10(rms + 1e-6)
floor, top = np.percentile(db, 5), np.percentile(db, 90); on = db > max(floor + .38 * (top - floor), top - 38)
runs = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j]: j += 1
        if runs and i - runs[-1][1] < 32: runs[-1][1] = j   # shorter than 0.32 s = same take
        else: runs.append([i, j])
        i = j
    i += 1
W = []
for r0, r1 in [r for r in runs if r[1] - r[0] >= 12]:
    lo = max(0, r0 - 12); hi = min(len(on), r1 + 15); x0 = len(W)
    seg, _ = m.transcribe(a[lo * H:hi * H], language='fr', word_timestamps=True, beam_size=5, condition_on_previous_text=False, initial_prompt=('Euh, bah, en fait, ' + hint + '.') if hint else 'Euh, bah, en fait.')
    for s in seg:
        if s.no_speech_prob > .8 and s.avg_logprob < -1: continue
        for x in s.words:
            t = x.word; e = round(min(hi, lo + float(x.end) * 100) / 100, 2)
            if len(W) > x0 and (not t.startswith(' ') or re.match(r"^\s*['’?!:;-]", t)): W[-1]['t'] += t.strip(); W[-1]['e'] = e
            else: W.append(dict(t=t.strip(), s=round(max(r0 - 4, lo + float(x.start) * 100) / 100, 2), e=e))
cov = np.zeros(len(on), bool)
for w in W: cov[max(0, int(w['s'] * 100) - 8):int(w['e'] * 100) + 8] = True
noise = []; i = 0; x = on & ~cov
while i < len(x):
    if x[i]:
        j = i
        while j < len(x) and x[j]: j += 1
        if j - i >= 12: noise.append([round(i / 100, 2), round(j / 100, 2)])
        i = j
    i += 1
os.makedirs('out', exist_ok=True)
json.dump(dict(video=vid, dur=len(a) / 16000, words=W, noise=noise, speech=''.join('1' if v else '0' for v in on)), open('out/raw_words.json', 'w'), ensure_ascii=False)
nz = lambda s: re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
rep = []; N = [nz(w['t']) for w in W]
for i in range(len(N) - 3):
    for j in range(i + 2, min(i + 45, len(N) - 3)):
        if difflib.SequenceMatcher(None, ' '.join(N[i:i + 4]), ' '.join(N[j:j + 4])).ratio() > .86:
            if not rep or i > rep[-1][0] + 4: rep.append((i, j))
            break
L = []; line = ''
for i, w in enumerate(W):
    if i and w['s'] - W[i - 1]['e'] > .3: L.append(line); line = f"   (pause {w['s'] - W[i - 1]['e']:.1f}s)  "
    line += f"[{i}]{w['t']} "
    if re.search(r'[.?!]$', w['t']): L.append(f"{line}   <{w['e']:.2f}s>"); line = ''
L.append(line)
out = '\n'.join(x for x in L if x.strip()) + '\n\nREPETITIONS PROBABLES (garder la derniere prise complete) :\n' + ('\n'.join(f"  [{i}] {' '.join(w['t'] for w in W[i:i+6])}   ~   [{j}] {' '.join(w['t'] for w in W[j:j+6])}" for i, j in rep) or '  aucune') + '\n\nSONS SANS MOT (hesitations possibles) :\n' + ('\n'.join(f'  {s}-{e}' for s, e in noise) or '  aucun')
open('out/transcript.txt', 'w').write(out); print(out)
