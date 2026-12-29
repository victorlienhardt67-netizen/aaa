"""Small, dry, tactile SFX synthesised from noise: swish, shutter, paper, tick, thud, rise."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter, sosfilt
sr = 48000; O = sys.argv[1]; R = np.random.default_rng(3)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'bp', fs=sr, output='sos'), x)
def sweep(d, f0, f1, q=.5, peak=.45):
    n = int(d * sr); x = R.normal(0, 1, n); y = np.zeros(n); B = 512
    for s in range(0, n, B // 2):
        t = s / n; f = f0 * (f1 / f0) ** t; seg = x[max(0, s - B):s + B]; w = np.hanning(len(seg)); s0 = max(0, s - B)
        y[s0:s0 + len(seg)] += bp(seg, f * (1 - q / 2), min(f * (1 + q), 20000), 1) * w
    t = np.linspace(0, 1, n); e = np.where(t < peak, (t / peak) ** 2.2, ((1 - t) / (1 - peak)) ** 2.4); return y * e
def save(name, y, g=.7, pan=0):
    y = y / np.abs(y).max() * g; k = 96; y[:k] *= np.linspace(0, 1, k); y[-480:] *= np.linspace(1, 0, 480)
    if pan: 
        p = np.linspace(-pan, pan, len(y)); st = np.stack([y * np.sqrt((1 - p) / 2), y * np.sqrt((1 + p) / 2)], 1) * 1.3
    else: st = np.stack([y, y], 1)
    sf.write(f'{O}/{name}.wav', st, sr)
save('swish', sweep(.42, 700, 3600), .6, .5)
save('swish2', sweep(.55, 3200, 600, .7, .35), .55, -.5)
def click(f, d, a=1): n = int(d * sr); t = np.arange(n) / sr; return (np.sin(2 * np.pi * f * t) * .4 + bp(R.normal(0, 1, n), f, min(f * 3, 18000)) * 1.0) * np.exp(-t / (d / 6)) * a
n = int(.2 * sr); y = np.zeros(n); 
for t0, f, a in ((0, 2600, 1), (.012, 1400, .7), (.075, 2100, .8), (.088, 1100, .5)): c = click(f, .05, a); i = int(t0 * sr); y[i:i + len(c)] += c
save('shutter', y, .6)
n = int(.34 * sr); t = np.arange(n) / sr; g = np.repeat(R.uniform(.2, 1, n // 240 + 1), 240)[:n]
save('paper', bp(R.normal(0, 1, n), 1800, 9000) * g * np.sin(np.pi * t / t[-1]) ** 1.4, .45, .3)
save('tick', click(3400, .045), .4)
n = int(.3 * sr); t = np.arange(n) / sr; save('thud', np.sin(2 * np.pi * (62 + 50 * np.exp(-t * 40)) * t) * np.exp(-t * 16) + bp(R.normal(0, 1, n), 200, 900) * np.exp(-t * 50) * .25, .7)
save('rise', sweep(.9, 300, 2600, .4, .85), .5)
