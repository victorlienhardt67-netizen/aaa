"""Original score for candice02 (no samples to clear): FluidR3 GM instruments played by code.
One key, three moods that follow the three characters: jazz club (Eddie), bare bass + snaps (Carmy), piano + strings (Kendall)."""
import mido, random, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
out, tmp = sys.argv[1:3]; random.seed(4)
BAR = 29.55 / 12; TPB = 480; bpm = 4 * 60 / BAR
mid = mido.MidiFile(ticks_per_beat=TPB); ev = []
CH = dict(bass=0, rhodes=1, vibes=2, piano=3, strings=4, cello=5, drums=9)
PR = dict(bass=32, rhodes=4, vibes=11, piano=0, strings=48, cello=42, drums=40)
def n(ch, bar, beat, pitch, dur, vel):
    t = (bar * 4 + beat) * TPB + random.randint(-6, 9)
    v = max(1, min(127, int(vel + random.randint(-5, 5))))
    ev.append((max(0, int(t)), mido.Message('note_on', channel=CH[ch], note=pitch, velocity=v)))
    ev.append((int(t + dur * TPB), mido.Message('note_off', channel=CH[ch], note=pitch, velocity=0)))
sw = lambda b: b + (0.16 if abs(b % 1 - .5) < .01 else 0)
# D minor: Dm9 | G13 | Bbmaj7 | A7b9
CHD = [([53, 57, 60, 64], 38), ([53, 57, 59, 64], 43), ([50, 57, 60, 65], 34), ([49, 55, 58, 65], 33)]
WALK = [[38, 41, 45, 48, 45, 41], [43, 47, 50, 53, 50, 47], [34, 38, 41, 45, 41, 38], [33, 37, 40, 43, 40, 37]]
BARS = 34
for b in range(BARS):
    c, root = CHD[b % 4]; w = WALK[b % 4]
    act = 0 if b < 12 else 1 if b < 21 else 2 if b < 33 else 3
    if act == 3:
        n('bass', b, 0, 38, 3, 84); n('rhodes', b, 0, 53, 4, 62)
        for p in (57, 60, 64, 69): n('rhodes', b, .02, p, 4, 58)
        n('vibes', b, 0, 81, 3, 60); n('vibes', b, .5, 88, 3, 46); continue
    # bass
    if act == 0:
        for bt, p, d in [(0, w[0], .9), (sw(1.5), w[1], .4), (2, w[2], .8), (3, w[3], .5), (sw(3.5), w[4], .4)]: n('bass', b, bt, p, d, 92)
    elif act == 1:
        for bt, p, d in [(0, w[0], .7), (.75, w[0] + 12, .2), (sw(1.5), w[0], .35), (2.75, w[2], .3), (sw(3.5), w[1], .4)]: n('bass', b, bt, p, d, 96)
    else:
        n('bass', b, 0, w[0], 1.8, 82); n('bass', b, 2.5, w[2], 1.2, 74)
    # comping
    if act == 0:
        for bt, d in ([(sw(.5), 1.2), (2.5, .5)] if b % 2 == 0 else [(0, .4), (sw(1.5), 1.6)]):
            for p in c: n('rhodes', b, bt, p, d, 60)
        if b >= 2:
            mel = {0: [(1, 77, .5), (sw(1.5), 76, .5), (2, 72, 1.5)], 1: [(sw(2.5), 74, .5), (3, 77, .8)], 2: [(0, 81, 1), (sw(1.5), 77, .5), (2, 74, 1.6)], 3: [(sw(.5), 73, .5), (1, 76, .5), (2, 70, 1.5)]}[b % 4]
            if b % 8 != 7:
                for bt, p, d in mel: n('vibes', b, bt, p, d, 54)
    elif act == 1:
        if b % 2 == 0:
            for p in c[1:]: n('rhodes', b, sw(1.5), p, .25, 52)
        if b % 4 == 3: n('vibes', b, 2, 82, 1, 44)
    else:
        arp = [c[0], c[1], c[2], c[3], c[2] + 12, c[3], c[2], c[1]]
        for k, p in enumerate(arp): n('piano', b, k * .5, p + 12, .8, 58 if k % 4 else 66)
        for p in (c[1], c[3]): n('strings', b, 0, p, 3.9, 46)
        if b % 2 == 0: n('cello', b, 0, root + 12 if root < 40 else root, 3.8, 50)
        if b % 4 in (1, 3): n('piano', b, 3, 86 - (b % 4), 1, 44)
    # drums : brushes, snaps on 2 & 4
    if b % 12 != 11 or act != 0:
        if act == 0:
            for k in range(4): n("drums", b, k, 42, .1, 30)
            for k in (1, 3): n("drums", b, sw(k + .5), 42, .1, 24); n('drums', b, k, 39, .2, 40); n('drums', b, k, 38, .2, 34)
            n('drums', b, 0, 36, .3, 52); n('drums', b, sw(2.5), 36, .3, 40)
        elif act == 1:
            for k in (1, 3): n('drums', b, k, 39, .2, 56); n('drums', b, k, 37, .2, 40)
            n('drums', b, 0, 36, .3, 64); n('drums', b, sw(2.5), 36, .3, 52)
            for k in range(8): n('drums', b, sw(k * .5), 42, .1, 24)
        else:
            n('drums', b, 0, 36, .3, 58); n('drums', b, 2.5, 36, .3, 44)
            for k in (1, 3): n('drums', b, k, 37, .2, 44)
            for k in range(8): n('drums', b, k * .5, 42, .1, 22 if k % 2 else 28)
    else:
        for k in range(4): n('drums', b, 3 + k * .25, 38, .2, 34 + k * 8)
tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=int(mido.bpm2tempo(bpm))))
for k, ch in CH.items(): tr.append(mido.Message('program_change', channel=ch, program=PR[k]))
for k, v in dict(bass=112, rhodes=92, vibes=78, piano=84, strings=62, cello=70, drums=96).items(): tr.append(mido.Message('control_change', channel=CH[k], control=7, value=v))
for k, v in dict(rhodes=46, vibes=88, piano=74, strings=40, cello=84).items(): tr.append(mido.Message('control_change', channel=CH[k], control=10, value=v))
last = 0
for t, m in sorted(ev, key=lambda e: e[0]): tr.append(m.copy(time=t - last)); last = t
mid.save(tmp + '/score.mid')
subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', '48000', '-o', 'synth.reverb.room-size=0.45', '-o', 'synth.reverb.level=0.35', '-F', tmp + '/score.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', tmp + '/score.mid'], check=True)
a, sr = sf.read(tmp + '/score.wav'); a = a[:int(sr * 84.4)]
a = sosfilt(butter(2, 45, 'hp', fs=sr, output='sos'), a, axis=0); a = sosfilt(butter(1, 9000, 'lp', fs=sr, output='sos'), a, axis=0)
a = np.tanh(a / np.abs(a).max() * 1.7); a *= .8 / np.abs(a).max()
k = int(.9 * sr); a[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5
sf.write(out, a, sr); print('music', len(a) / sr, 'bpm', round(bpm, 1))
