"""mix.py -> out/mix.wav : her voice (untouched) + music that changes mood with the sections + a few SFX, from src/edit/audio.json.
moods: jazz (elegant, playful) · nu (bare bass and snaps) · piano (soft, strings). sfx: swish swish2 paper shutter tick thud rise."""
import json, subprocess
import numpy as np
SR = 48000; J = json.load(open('src/edit/audio.json'))
rd = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2).copy()
v = rd('public/media/cut.mp4'); n = len(v) + int(.8 * SR); mix = np.zeros((n, 2), 'f4'); mix[:len(v)] += v
rms = lambda x: 20 * np.log10(np.sqrt((x[np.abs(x).max(1) > .01] ** 2).mean()) + 1e-9)
BAR = 29.55 / 12; b = lambda t: int(round(t / BAR)); m = np.zeros((n + 10 * SR, 2), 'f4'); sec = J.get('music', [])
endbar = max(1, int(n / SR / BAR - .55)) # last bar: a held chord
for i, s in enumerate(sec):
    a = b(s['from']); z = b(sec[i + 1]['from']) if i + 1 < len(sec) else endbar; L = rd(f"public/audio/{s['mood']}.ogg"); k = a
    while k < z:
        bars = min(8, z - k); x = L[:int(bars * BAR * SR)].copy(); p = int(k * BAR * SR); f = 480; x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]; m[p:p + len(x)] += x[:len(m) - p]; k += bars
if sec: e = rd('public/audio/fin.ogg'); p = int(endbar * BAR * SR); m[p:p + len(e)] += e[:len(m) - p]
m = m[:n]
if sec:
    m *= 10 ** ((rms(v) + J.get('musicDb', -15) - rms(m)) / 20); m[-int(.7 * SR):] *= np.linspace(1, 0, int(.7 * SR))[:, None]; mix += m
for s in J.get('sfx', []):
    x = rd(f"public/audio/{s['name']}.ogg") * s.get('vol', .25); p = int(s['at'] * SR); x = x[:max(0, n - p)]; mix[p:p + len(x)] += x
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'alimiter=limit=0.84:level=false', 'out/mix.wav'], input=mix.astype('f4').tobytes(), check=True); print(f'mix {n/SR:.1f}s')
