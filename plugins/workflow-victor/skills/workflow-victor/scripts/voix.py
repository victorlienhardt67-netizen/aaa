#!/usr/bin/env python3
"""Choix automatique d'une voix et contrôle de la voix d'un perso, sans oreille humaine.

L'IA ne peut pas écouter : elle juge une voix sur des mesures. Ce script les calcule et classe les propositions.

  python3 voix.py choisir --profil femme:55 [--texte "réplique exacte"] [--json sortie.json] prop1.mp3 prop2.wav prop3.wav
      Classe les propositions d'une voix pour un perso. Éliminatoire : texte faux (si transcription possible),
      extrait < 8 s. Notées : hauteur adaptée au profil, expressivité (variation de hauteur en demi-tons),
      dynamique (variation d'énergie), débit, pauses. La première du classement est retenue.

  python3 voix.py clips --ref extrait.mp3 [--json sortie.json] clip1.mp4 clip2.mp4 ...
      Voix d'un même perso dans plusieurs clips : hauteur de chaque clip comparée à la médiane des clips
      (écart > 2,5 demi-tons = à refaire) et à l'extrait de référence (écart > 4 demi-tons = à refaire).

Profil : femme|homme|enfant:âge (ex. femme:55, homme:40, enfant:8).
Transcription (faster-whisper, modèle "small") seulement si le module et le modèle sont disponibles ;
sinon les mots ne sont pas vérifiés et le JSON le dit (`mots: null`).
"""
import argparse, json, math, os, subprocess, sys, tempfile
import numpy as np

SR = 16000

def load(path):
    """Audio mono 16 kHz en float32, depuis n'importe quel fichier (mp3, wav, mp4…)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def pitch_track(y):
    """Hauteur (Hz) des trames voisées : yin sur les trames assez fortes, sans les sauts d'octave grossiers."""
    import librosa
    hop = 256
    f0 = librosa.yin(y, fmin=65, fmax=450, sr=SR, frame_length=1024, hop_length=hop)
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
    n = min(len(f0), len(rms)); f0, rms = f0[:n], rms[:n]
    voiced = rms > max(np.percentile(rms, 60), 1e-4)
    f = f0[voiced]
    if len(f) < 10: return np.array([]), rms
    med = np.median(f)
    f = f[(f > med / 1.8) & (f < med * 1.8)]   # écarte les erreurs d'octave
    return f, rms

def speech_stats(y):
    """Durée, part de pauses (silences > 0,25 s), dynamique d'énergie en dB sur la parole."""
    import librosa
    hop = 256
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
    db = 20 * np.log10(rms + 1e-6)
    thr = max(db.max() - 35, -60)
    sp = db > thr
    # pauses : suites de trames silencieuses de plus de 0,25 s, hors début et fin
    idx = np.where(sp)[0]
    if len(idx) == 0: return dict(duree=len(y) / SR, parole=0.0, pauses=1.0, dynamique_db=0.0)
    a, b = idx[0], idx[-1]
    inner = ~sp[a:b + 1]
    run, pauses = 0, 0
    for x in inner:
        if x: run += 1
        else:
            if run * hop / SR > 0.25: pauses += run
            run = 0
    parole = (b - a + 1) * hop / SR
    return dict(duree=len(y) / SR, parole=parole, pauses=pauses * hop / SR / parole if parole else 1.0,
                dynamique_db=float(np.std(db[a:b + 1][sp[a:b + 1]])))

_W = None
def transcribe(path, lang):
    global _W
    try:
        from faster_whisper import WhisperModel
        if _W is None: _W = WhisperModel(os.environ.get("WHISPER", "small"), device="cpu", compute_type="int8")
        segs, _ = _W.transcribe(load(path), language=lang, word_timestamps=True, beam_size=1)
        return [w.word.strip() for s in segs for w in s.words]
    except Exception as e:
        print(f"  (transcription impossible : {str(e)[:80]} — mots non vérifiés)", file=sys.stderr)
        return None

def norm(w):
    import re
    return re.sub(r"[^\w']", "", w.lower().replace("’", "'"))

def ratio(a, b):
    from difflib import SequenceMatcher
    return SequenceMatcher(None, [norm(x) for x in a if norm(x)], [norm(x) for x in b if norm(x)], autojunk=False).ratio()

# Hauteur médiane attendue (Hz) par profil : repères de la voix parlée, à affiner avec les voix validées.
RANGES = {"femme": [(0, 30, 185, 255), (30, 50, 170, 235), (50, 200, 155, 215)],
          "homme": [(0, 30, 100, 150), (30, 50, 92, 140), (50, 200, 82, 132)],
          "enfant": [(0, 200, 220, 330)]}

def expected(profil):
    sexe, _, age = profil.partition(":")
    age = float(age or 45)
    for lo, hi, a, b in RANGES[sexe]:
        if lo <= age < hi: return a, b
    raise SystemExit(f"profil inconnu : {profil}")

def band(x, lo, hi, soft):
    """1 dans [lo, hi], décroît linéairement jusqu'à 0 à `soft` de distance."""
    if lo <= x <= hi: return 1.0
    d = lo - x if x < lo else x - hi
    return max(0.0, 1 - d / soft)

def semitones(a, b): return 12 * math.log2(a / b)

def analyse(path, texte, lang):
    y = load(path)
    f, _ = pitch_track(y)
    st = speech_stats(y)
    r = dict(fichier=os.path.basename(path), **{k: round(v, 3) for k, v in st.items()})
    if len(f):
        r["hauteur_hz"] = round(float(np.median(f)), 1)
        st_ = 12 * np.log2(f / np.median(f))
        r["expressivite_dt"] = round(float(np.percentile(st_, 90) - np.percentile(st_, 10)), 2)
    else:
        r["hauteur_hz"] = None; r["expressivite_dt"] = 0.0
    mots = transcribe(path, lang) if texte is not None else None
    r["transcription"] = " ".join(mots) if mots else None
    r["debit_mots_s"] = round(len(mots) / st["parole"], 2) if mots and st["parole"] else None
    r["mots"] = round(ratio(texte.split(), mots), 3) if (mots is not None and texte) else None
    return r

def choisir(a):
    lo, hi = expected(a.profil)
    res = []
    for p in a.fichiers:
        r = analyse(p, a.texte, a.lang)   # sans --texte : pas de transcription (mots et débit non mesurés)
        why = []
        if r["duree"] < 8: why.append("extrait < 8 s")
        if r["mots"] is not None and r["mots"] < 0.9: why.append(f"texte faux ({r['mots']:.2f})")
        if r["hauteur_hz"] is None: why.append("pas de voix détectée")
        s = 0.0
        if r["hauteur_hz"]:
            s += 0.30 * band(r["hauteur_hz"], lo, hi, 30)
            s += 0.30 * band(r["expressivite_dt"], 5, 11, 3)      # < 3 dt : monocorde ; > 14 dt : instable
            s += 0.15 * band(r["dynamique_db"], 4, 9, 3)          # énergie qui varie : voix vivante
            s += 0.15 * (band(r["debit_mots_s"], 1.9, 3.2, 1.0) if r["debit_mots_s"] else 0.5)
            s += 0.10 * band(r["pauses"], 0.05, 0.35, 0.2)        # respirations, sans trous
        r["score"] = round(s, 3); r["elimine"] = "; ".join(why) or None
        r["profil_hz"] = [lo, hi]
        res.append(r)
    ok = sorted([r for r in res if not r["elimine"]], key=lambda r: -r["score"])
    out = dict(profil=a.profil, classement=ok + [r for r in res if r["elimine"]], choix=ok[0]["fichier"] if ok else None,
               mots_verifies=any(r["mots"] is not None for r in res))
    print(f"Profil {a.profil} : hauteur attendue {lo}-{hi} Hz")
    for r in out["classement"]:
        print(f"  {r['fichier']:28s} score {r['score']:.2f}  {r['hauteur_hz']} Hz  expr {r['expressivite_dt']} dt  dyn {r['dynamique_db']:.1f} dB"
              f"  débit {r['debit_mots_s']}  pauses {r['pauses']:.2f}  mots {r['mots']}" + (f"  ÉLIMINÉ : {r['elimine']}" if r["elimine"] else ""))
    print(f"CHOIX : {out['choix']}" if out["choix"] else "AUCUNE VOIX RETENUE : refaire 3 propositions")
    if a.json: json.dump(out, open(a.json, "w"), ensure_ascii=False, indent=1)

def clips(a):
    ref = None
    if a.ref:
        f, _ = pitch_track(load(a.ref)); ref = float(np.median(f)) if len(f) else None
    rows = []
    for p in a.fichiers:
        f, _ = pitch_track(load(p)); rows.append((os.path.basename(p), float(np.median(f)) if len(f) else None))
    vals = [h for _, h in rows if h]
    med = float(np.median(vals)) if vals else None
    out = dict(reference_hz=ref, mediane_clips_hz=med, clips=[])
    print(f"Référence {ref and round(ref)} Hz · médiane des clips {med and round(med)} Hz")
    for n, h in rows:
        flag = []
        if h is None: flag.append("aucune voix")
        else:
            if med and abs(semitones(h, med)) > 2.5: flag.append(f"s'écarte des autres clips ({semitones(h, med):+.1f} dt)")
            if ref and abs(semitones(h, ref)) > 4: flag.append(f"loin de l'extrait ({semitones(h, ref):+.1f} dt)")
        out["clips"].append(dict(clip=n, hauteur_hz=h and round(h, 1), a_refaire="; ".join(flag) or None))
        print(f"  {n:28s} {h and round(h)} Hz" + (f"  <-- À REFAIRE : {'; '.join(flag)}" if flag else "  ok"))
    if a.json: json.dump(out, open(a.json, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("choisir"); c.add_argument("--profil", required=True); c.add_argument("--texte")
    c.add_argument("--lang", default="fr"); c.add_argument("--json"); c.add_argument("fichiers", nargs="+")
    k = sp.add_parser("clips"); k.add_argument("--ref"); k.add_argument("--json"); k.add_argument("fichiers", nargs="+")
    a = ap.parse_args()
    choisir(a) if a.cmd == "choisir" else clips(a)
