#!/usr/bin/env python3
"""Montage Workflow Victor : transcription, découpe sur les paroles / la voix off, répliques des clips,
vidéos 100 % parlées, QA, preview, rendu final, SRT et zip.
Usage :
  python3 montage.py prod.json transcribe            # mots horodatés : pistes des versions + clips parlés (faster-whisper)
  python3 montage.py prod.json timeline V            # affiche la découpe de la version V
  python3 montage.py prod.json qa                    # clips manquants, figés, sans son ; mots des répliques vérifiés
  python3 montage.py prod.json hooks OUT.mp4         # preview des hooks à la suite (sans sous-titres)
  python3 montage.py prod.json build V OUT.mp4 [--subs] [--final]
  python3 montage.py prod.json deliver TITRE         # rendu final de toutes les versions + SRT + zip ≤ 380 Mio
Trois façons de monter une version (voir references/montage.md) :
  - piste (chanson / voix off) : "audio" = la piste, plans calés sur leurs ancres (mots de la piste) ;
  - piste + répliques : en plus, "voice" = plans dont la réplique du clip est gardée (duck / insert) ;
  - dialogue (drama, UGC) : pas de "audio" ; les clips s'enchaînent, chacun recoupé sur sa parole."""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
import numpy as np

P = json.load(open(sys.argv[1])); ROOT = os.path.dirname(os.path.abspath(sys.argv[1]))
FPS = P.get("fps", 24); T = P.get("iris_len", 0.26); H = T / 2
CLIPS = os.path.join(ROOT, P.get("clips", "clips")); TMP = os.path.join(ROOT, "tmp_m"); os.makedirs(TMP, exist_ok=True)
NUM = P.get("numbers", {"60": "soixante", "61": "soixante et un", "75": "soixante-quinze", "20": "vingt",
       "13": "treize", "3": "trois", "65": "soixante-cinq", "10000": "dix mille"})

def sh(cmd): subprocess.check_call(cmd)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
def norm(w):
    w = w.lower().strip().replace("’", "'")
    w = NUM.get(re.sub(r"[^\w]", "", w), w)
    return re.sub(r"[^\w' -]", "", w)
def song(v): return P["versions"][str(v)].get("audio")
def dialogue(v): return not P["versions"][str(v)].get("audio")   # version sans piste : clips parlés bout à bout
def has_audio(c):
    return bool(subprocess.run(["ffprobe","-v","error","-select_streams","a","-show_entries","stream=index","-of","csv=p=0",c],capture_output=True,text=True).stdout.strip())

# Plans où le perso parle à l'écran (clé "voice") : on garde le son du clip, à vitesse normale.
#   "duck"   : la chanson / voix off continue, baissée pendant la réplique (chanson : défaut)
#   "insert" : la piste s'arrête le temps de la réplique et reprend après (voix off : défaut)
#   "dialogue" : (automatique) plan parlé d'une version sans piste
VOICE = {k: (dict(v) if isinstance(v, dict) else {"mode": v}) for k, v in P.get("voice", {}).items()}
LINES = P.get("lines", {})   # texte exact de chaque réplique, par plan : sous-titres + contrôle des mots
DUCK = P.get("duck", 0.22); VGAIN = P.get("voice_gain", 1.0); FADE = 0.25; SILDB = P.get("silence_db", -35)
LEAD = P.get("lead", 0.25)   # dialogue : souffle gardé avant la première syllabe
DSTART = {}                  # dialogue : secondes coupées au début du clip (silence avant la parole)
def head_of(n): return HEAD.get(n, 0) if isinstance(HEAD, dict) else HEAD
def off(n): return head_of(n) + DSTART.get(n, 0.0)
def line_text(n): return (VOICE.get(n, {}).get("text") or LINES.get(n, "")).strip()
_SB = {}
def speech_bounds(n):
    """(début, fin) de la parole dans le clip, en secondes après le début utile ; None si pas de son ou pas de parole."""
    if n in _SB: return _SB[n]
    c = f"{CLIPS}/{n}.mp4"; h = head_of(n)
    if not os.path.exists(c) or not has_audio(c): _SB[n] = None; return None
    L = dur(c) - h
    r = subprocess.run(["ffmpeg","-v","info","-ss",f"{h:.3f}","-i",c,"-vn","-af",f"silencedetect=n={SILDB}dB:d=0.3","-f","null","-"],capture_output=True,text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    sil = [(a, en[i] if i < len(en) else L) for i, a in enumerate(st)]
    sound, t = [], 0.0
    for a, b in sil:
        if a - t > 0.05: sound.append((t, a))
        t = max(t, b)
    if L - t > 0.05: sound.append((t, L))
    _SB[n] = (sound[0][0], min(L, sound[-1][1] + 0.35)) if sound else None
    return _SB[n]
def speech_end(n):
    """Fin de la parole dans le clip (secondes après le début utile), d'après silencedetect."""
    sb = speech_bounds(n); return sb[1] if sb else dur(f"{CLIPS}/{n}.mp4") - head_of(n)

def speaking_names():
    """Plans dont la réplique est gardée : clé "voice" + tous les plans parlés des versions dialogue."""
    names = set(VOICE) | set(LINES)
    for v in P["versions"]:
        if dialogue(v): names |= {n for n, _ in P["versions"][v]["hook"] + P["body"]}
    return sorted(n for n in names if speech_bounds(n))

def transcribe():
    import soundfile as sf
    from faster_whisper import WhisperModel
    m = WhisperModel(P.get("whisper", "small"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    def run(src, out):
        wav = f"{TMP}/tr.wav"; sh(["ffmpeg","-v","error","-y","-i",src,"-vn","-ac","1","-ar","16000",wav])
        a, _ = sf.read(wav, dtype="float32")   # passer un tableau : faster-whisper/av plante sur le fichier
        segs, _ = m.transcribe(a, language=P.get("lang", "fr"), word_timestamps=True, beam_size=1)   # ~30 s par chanson de 2 min 40
        json.dump([[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words], open(out, "w"), ensure_ascii=False)
    for v in P["versions"]:
        if not dialogue(v): run(song(v), f"{ROOT}/words_{v}.json"); print("ok", v, flush=True)
    for n in speaking_names():   # mots de chaque réplique (temps depuis le début du clip)
        run(f"{CLIPS}/{n}.mp4", f"{ROOT}/words_clip_{n}.json"); print("ok clip", n, flush=True)

def words(v): return clean_words(json.load(open(f"{ROOT}/words_{v}.json")))
def clean_words(raw):
    m = []
    for s, e, t in raw:
        t = t.strip()
        if m and t[:1] in ("'", "-", "’"): m[-1][1] = e; m[-1][2] += t; continue
        if m and re.fullmatch(r"0{3}[.,?!]?", t) and re.fullmatch(r"\d+", m[-1][2]): m[-1][1] = e; m[-1][2] += "000"; continue
        if t in ("?", "!", ".", ","): continue
        m.append([s, e, t])
    return [(s, e, norm(t)) for s, e, t in m]

def find(W, anchor, i0):
    if anchor.startswith("@END:"):
        tgt = norm(anchor[5:]); best = None
        for i in range(i0, len(W)):
            if SequenceMatcher(None, W[i][2], tgt).ratio() > 0.7: best = i
        best = len(W) - 1 if best is None else best
        return best, W[best][1]
    a = " ".join(norm(t) for t in anchor.split()); best, bi = 0, None
    for i in range(i0, min(len(W), i0 + 80)):
        cand = " ".join(w[2] for w in W[i:i + len(a.split()) + 2])[:len(a)]
        r = SequenceMatcher(None, cand, a).ratio()
        if r > best: best, bi = r, i
    if bi is None or best < 0.55: raise SystemExit(f"ancre introuvable v?: « {anchor} » ({best:.2f}) — corriger l'ancre dans prod.json")
    return bi, W[bi][0]

def timeline(v): return plan(v)[0]
def total(v): return plan(v)[2]
_PLAN = {}
def plan(v):
    """Découpe + insertions : (timeline, [(t_piste, durée, plan)], durée totale)."""
    v = str(v)
    if v in _PLAN: return _PLAN[v]
    if dialogue(v):
        tl = timeline_dialogue(v); _PLAN[v] = (tl, [], tl[-1][2]); return _PLAN[v]
    tl0 = timeline0(v); sd = dur(song(v)); ins, shift, tl = [], 0.0, []
    for n, s, e in tl0:
        g = 0.0
        if VOICE.get(n, {}).get("mode") == "insert" and os.path.exists(f"{CLIPS}/{n}.mp4"):
            g = speech_end(n); ins.append((s, g, n))
        tl.append((n, s + shift, e + shift + g)); shift += g
    _PLAN[v] = (tl, ins, sd + shift); return _PLAN[v]
def shifted(v, t):
    return t + sum(g for t0, g, _ in plan(v)[1] if t >= t0 - 1e-3)

def timeline_dialogue(v):
    """Version sans piste : chaque clip parlé est recoupé sur sa parole (souffle avant, 0,35 s après) ;
    plan muet : durée donnée dans le 2e champ du plan, sinon 2,5 s (clé mute_len)."""
    t, out = 0.0, []
    for name, opt in P["versions"][str(v)]["hook"] + P["body"]:
        c = f"{CLIPS}/{name}.mp4"; sb = speech_bounds(name)
        if not os.path.exists(c): d = float(opt or 2.0)
        elif sb is None:
            DSTART[name] = 0.0; d = float(opt) if opt else min(dur(c) - head_of(name), P.get("mute_len", 2.5))
        else:
            DSTART[name] = max(0.0, sb[0] - LEAD); d = sb[1] - DSTART[name]
            if opt: d = max(d, float(opt))
            VOICE.setdefault(name, {"mode": "dialogue"})
        out.append((name, t, t + d)); t += d
    return out

def timeline0(v):
    W = words(v); sd = dur(song(v))
    shots = P["versions"][str(v)]["hook"] + P["body"]
    out, i = [], 0
    for name, anchor in shots:
        j, t = find(W, anchor, i); i = j + 1; out.append([name, t])
    out[0][1] = 0.0
    if sd - out[-1][1] < 1.6: out[-1][1] = max(out[-2][1] + 1.2, sd - 1.6)
    return [(n, t, out[k + 1][1] if k + 1 < len(out) else sd) for k, (n, t) in enumerate(out)]

MCACHE = f"{ROOT}/motion_cache.json"
MOT = {k: tuple(v) for k, v in json.load(open(MCACHE)).items()} if os.path.exists(MCACHE) else {}
def active_len(clip):   # analyse de mouvement, mise en cache disque (refaite seulement si le clip change)
    key = f"{clip}|{os.path.getmtime(clip):.0f}"
    if key in MOT: MOT[clip] = MOT[key]
    if clip not in MOT:
        raw = subprocess.run(["ffmpeg","-v","error","-i",clip,"-vf","scale=90:160,format=gray","-f","rawvideo","-"],capture_output=True).stdout
        f = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.int16); d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
        k = len(d)
        while k > 12 and d[k - 1] < 0.6: k -= 1
        MOT[clip] = MOT[key] = (max(1.0, (k + 1) / FPS), float(d.mean()))
        json.dump({k: v for k, v in MOT.items() if "|" in k}, open(MCACHE, "w"))
    return MOT[clip]

def qa():
    names = sorted({n for v in P["versions"] for n, _ in P["versions"][v]["hook"]} | {n for n, _ in P["body"]})
    talk = set(VOICE) | set(LINES)
    for n in names:
        c = f"{CLIPS}/{n}.mp4"
        if not os.path.exists(c): print(f"{n:8s} MANQUANT"); continue
        A, mean = active_len(c); L = dur(c)
        flag = "  <-- QUASI FIGÉ ? vérifier à l oeil (scène sombre = faux positif)" if mean < 1.0 else ("  <-- se fige à la fin" if L - A > 0.8 else "")
        print(f"{n:8s} {L:4.1f}s actif {A:4.1f}s mouvement {mean:5.2f}{flag}")
        if n in talk:   # réplique attendue : son présent, mots exacts, dite une seule fois
            if speech_bounds(n) is None: print(f"         <-- RÉPLIQUE ATTENDUE MAIS AUCUNE PAROLE"); continue
            wf = f"{ROOT}/words_clip_{n}.json"; tx = [norm(t) for t in line_text(n).split()]
            if not (os.path.exists(wf) and tx): print("         (mots non vérifiés : lancer transcribe et donner le texte)"); continue
            got = [w[2] for w in clean_words(json.load(open(wf)))]
            r_ = SequenceMatcher(None, tx, got, autojunk=False).ratio()
            fl = "  <-- RÉPLIQUE FAUSSE" if r_ < 0.8 else ""
            if len(got) > 1.3 * len(tx) + 1: fl += "  <-- MOTS EN TROP / RÉPÉTÉS"
            print(f"         mots {r_:.2f} ({len(got)}/{len(tx)}) « {' '.join(got)} »{fl}")

FIT = set(P.get("fit", [])); SPEED = P.get("speed", {}); HEAD = P.get("head", 0)
def seg(name, d, outp):
    c = f"{CLIPS}/{name}.mp4"; n = round(d * FPS)
    if not os.path.exists(c):
        src = ["-f","lavfi","-i",f"color=0x202020:s=720x1280:r={FPS}:d={d+1}"]; vf = "null"
    else:
        h = off(name)   # premières images parasites coupées (head) + silence coupé avant la parole (dialogue)
        L = dur(c) - h; A = active_len(c)[0] - h; src = ["-i", c]
        if name in FIT:
            vf = f"setpts=PTS*{d/L:.4f}" if d / L >= 0.6 else f"trim=start={max(0,L-d-0.05):.3f},setpts=PTS-STARTPTS"
        elif name in VOICE: vf = "null"   # réplique : jamais retimée (le son resterait décalé)
        elif name in SPEED: vf = f"setpts=PTS/{SPEED[name]}"
        elif d > A: vf = f"trim=end={A:.3f},setpts=PTS*{min(d/A, 1/0.75):.4f}"   # on ralentit la partie animée (max 0,75x)
        else: vf = "null"
        if h: vf = f"trim=start={h:.3f},setpts=PTS-STARTPTS," + vf
        vf += ",tpad=stop_mode=clone:stop_duration=3"
    vf += f",fps={FPS},scale=720:1280:flags=lanczos,setsar=1"
    sh(["ffmpeg","-v","error","-y",*src,"-vf",vf,"-frames:v",str(n),"-an","-c:v","libx264","-preset","ultrafast","-crf","10","-pix_fmt","yuv420p",outp])   # intermédiaire quasi sans perte, rapide

def maxrate():
    """Débit plafond pour que toutes les versions tiennent dans un zip de 380 Mio (limite d'envoi 400 Mio)."""
    total = sum(globals()["total"](v) for v in P["versions"])
    return min(3.9e6, 380 * 8 * 1048576 / total - 220e3)

def main_audio(v, tl):
    """Piste de la version : chanson / voix off, avec les insertions et les répliques des clips mélangées."""
    v = str(v); _, ins, tot = plan(v)
    vk = [(k, n, s, e) for k, (n, s, e) in enumerate(tl) if n in VOICE and speech_bounds(n)]
    src = song(v)
    if dialogue(v):   # fond : silence, ou nappe musicale basse (clé bed)
        src = f"{TMP}/base_{v}.wav"
        if P.get("bed"): sh(["ffmpeg","-v","error","-y","-stream_loop","-1","-i",P["bed"],"-t",f"{tot:.3f}","-af",f"volume={P.get('bed_volume', 0.12)}","-ar","48000","-ac","2",src])
        else: sh(["ffmpeg","-v","error","-y","-f","lavfi","-i",f"anullsrc=r=48000:cl=stereo:d={tot:.3f}",src])
    if not vk and not ins: return src
    out = f"{TMP}/audio_{v}.wav"; TR = P.get("trans", {}); iris = set(P.get("iris", []))
    fmt = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    fc, cuts, a0 = [], [], 0.0
    for t0, g, _ in ins: cuts.append((a0, t0, g)); a0 = t0
    cuts.append((a0, None, 0))
    parts = []
    for i, (a, b, g) in enumerate(cuts):
        fc.append(f"[0:a]{fmt},atrim=start={a:.3f}" + (f":end={b:.3f}" if b is not None else "") + f",asetpts=PTS-STARTPTS[p{i}]"); parts.append(f"[p{i}]")
        if g: fc.append(f"aevalsrc=0|0:s=48000:d={g:.3f},{fmt}[z{i}]"); parts.append(f"[z{i}]")
    fc.append(f"{''.join(parts)}concat=n={len(parts)}:v=0:a=1[m0]")
    env = "0"
    for k, n, s, e in vk:   # fenêtres de baisse (mode duck), avec rampes douces
        if VOICE[n].get("mode", "duck") != "duck": continue   # insert : piste déjà coupée ; dialogue : rien dessous
        a, b = s - FADE, e + FADE
        env = f"max({env},clip((t-{a:.3f})/{FADE},0,1)*clip(({b:.3f}-t)/{FADE},0,1))"
    fc.append(f"[m0]volume='1-{1-DUCK:.3f}*{env}':eval=frame[m]")
    inputs, mix = [], ["[m]"]
    for j, (k, n, s, e) in enumerate(vk):
        nm = tl[k][0]; dd = 0 if k == 0 else (T if nm in TR or nm in iris else 1 / FPS)
        st = max(0.0, s - dd / 2); L = e - st; h = off(n); se = speech_end(n) - DSTART.get(n, 0.0)
        if e - s > dur(f"{CLIPS}/{n}.mp4") - h + 0.3: print(f"  NOTE {n} : plan plus long que le clip, dernière image tenue {e-s-dur(f'{CLIPS}/{n}.mp4')+h:.1f}s", flush=True)
        if se > e - s + 0.05: print(f"  ATTENTION {n} : réplique coupée ({se:.1f}s de parole pour {e-s:.1f}s de plan) — passer en insert ou rallonger le plan", flush=True)
        inputs += ["-i", f"{CLIPS}/{n}.mp4"]
        fc.append(f"[{j+1}:a]{fmt},atrim=start={h:.3f}:end={h+L:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={max(0,L-0.08):.3f}:d=0.08,volume={VGAIN},adelay=delays={st*1000:.0f}:all=1[c{j}]")
        mix.append(f"[c{j}]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0,atrim=end={tot:.3f}[aout]")
    sh(["ffmpeg","-v","error","-y","-i",src,*inputs,"-filter_complex",";".join(fc),"-map","[aout]","-c:a","pcm_s16le",out])
    return out

def build(v, out, names=None, ass=None, final=False, preview=False):
    t0 = time.time(); tl = timeline(v)
    if names: tl = [t for t in tl if t[0] in names]
    end = tl[-1][2]; jobs = []
    for k, (n, s, e) in enumerate(tl):
        a = s - (H if k else 0); b = e + (H if k < len(tl) - 1 else 0)
        jobs.append((n, b - a, f"{TMP}/v{v}_{k:02d}.mp4"))
    for n, _, _ in jobs:
        if os.path.exists(f"{CLIPS}/{n}.mp4"): active_len(f"{CLIPS}/{n}.mp4")
    with ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(lambda j: seg(*j), jobs))
    files = [j[2] for j in jobs]
    fc, last = [], "0:v"; iris = set(P.get("iris", [])); TR = P.get("trans", {})
    for k in range(1, len(tl)):
        nm = tl[k][0]; tr, dd = (TR[nm], T) if nm in TR else ("circlecrop", T) if nm in iris else ("fade", 1 / FPS)
        fc.append(f"[{last}][{k}:v]xfade=transition={tr}:duration={dd:.4f}:offset={tl[k][1]-dd/2:.3f}[x{k}]"); last = f"x{k}"
    post = ("crop=w=iw-12:h=ih-20:x='6+2*sin(n*1.9)+1.5*sin(n*0.41)':y='10+2.5*sin(n*1.3)+2*cos(n*0.57)',scale=720:1280:flags=lanczos,"
            "eq=eval=frame:brightness='0.018*sin(n*2.3)+0.01*sin(n*0.7)'") if P.get("film_weave", True) else "null"
    if ass: post += f",ass={ass}"
    if preview: post += ",scale=360:640"
    fc.append(f"[{last}]{post}[vout]" if len(tl) > 1 else f"[0:v]{post}[vout]")
    enc = ["-preset","veryfast","-crf","22","-maxrate",f"{maxrate():.0f}","-bufsize","8M"] if final else ["-preset","ultrafast","-crf","26"]
    aud = main_audio(v, timeline(v))
    sh(["ffmpeg","-v","error","-y",*sum([["-i", f] for f in files], []),"-i",aud,"-filter_complex",";".join(fc),
        "-map","[vout]","-map",f"{len(files)}:a","-t",f"{end:.3f}","-c:v","libx264",*enc,
        "-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",out])
    print(f"v{v} -> {os.path.basename(out)} {time.time()-t0:.0f}s {os.path.getsize(out)/1048576:.0f} Mio", flush=True)

XL = P.get("subs_xl", False)
_FONT = {}
SUBW = (70, 6, 640) if XL else (46, 4, 600)   # taille, contour, largeur utile (720 - marges)
def text_w(t, size=None):
    """Largeur en px d'un sous-titre, mesurée avec la police que libass utilisera (fontconfig), contour compris."""
    size = size or SUBW[0]
    try:
        from PIL import ImageFont
        if size not in _FONT:
            path = subprocess.run(["fc-match", "-f", "%{file}", "Poppins:bold"], capture_output=True, text=True).stdout.strip()
            _FONT[size] = ImageFont.truetype(path, size) if path else None
        f = _FONT[size]; return (f.getlength(t) if f else 0.62 * size * len(t)) + 2 * SUBW[1]
    except Exception:
        return 0.62 * size * len(t) + 2 * SUBW[1]
def fit_text(t):
    """Un mot plus large que le cadre (mot composé allemand…) : taille réduite pour ce bloc seulement.
    Un bloc de plusieurs mots trop large passe sur deux lignes (libass), comme en FR : on n'y touche pas."""
    w = max(text_w(x) for x in t.split()) if t.split() else 0
    if w <= SUBW[2]: return t
    n = int(SUBW[0] * SUBW[2] / w); print(f"  sous-titre réduit à {n} px ({w:.0f} px de large) : {t}", flush=True)
    return "{\\fs%d}%s" % (n, t)
def tokens(txt):
    T_ = []
    for t in txt.replace("\n", " ").split():
        if T_ and t in ("?", "!", ":", "%", ";"): T_[-1] += " " + t
        else: T_.append(t)
    return T_
def chunks(T_):
    ch, cur = [], []
    for i, t in enumerate(T_):
        cur.append(i); s_ = " ".join(T_[j] for j in cur)
        pe = re.search(r"[.,?!:…\"]$", t); ne = i + 1 < len(T_) and re.search(r"[.,?!:…\"]$", T_[i + 1])
        mw, mc = (3, 17) if XL else (4, 22)
        if pe or ((len(cur) >= mw or len(s_) >= mc) and not (ne and len(cur) < mw + 1 and len(s_) < mc + 5)): ch.append(cur); cur = []
    if cur: ch.append(cur)
    return ch
def align(T_, W):
    """Temps (début, fin) de chaque mot du texte, d'après les mots transcrits W."""
    a = [norm(t).replace("-", " ") for t in T_]; b = [w[2].replace("-", " ") for w in W]
    sm = SequenceMatcher(None, a, b, autojunk=False); st = [None] * len(T_); en = [None] * len(T_)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace"):
            for k in range(i2 - i1):
                jj = j1 + min(j2 - j1 - 1, int(k * (j2 - j1) / (i2 - i1))); st[i1+k], en[i1+k] = W[jj][0], W[jj][1]
    known = [i for i in range(len(T_)) if st[i] is not None]
    for i in range(len(T_)):
        if st[i] is None:
            p = max([k for k in known if k < i], default=None); q = min([k for k in known if k > i], default=None)
            t0 = en[p] if p is not None else 0; t1 = st[q] if q is not None else t0 + .4; st[i] = t0 + (t1 - t0) * .3; en[i] = t0 + (t1 - t0) * .7
    return st, en

def subs(v, out):
    """Écrit le .ass de la version ; renvoie les sous-titres [(début, fin, texte)] pour le .srt."""
    E = []; sd = total(v)
    ts = lambda x: f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
    vw = [(n, s, e) for n, s, e in timeline(v) if n in VOICE and speech_bounds(n)]
    if not dialogue(v):   # paroles de la piste, calées mot à mot
        T_ = tokens(P["versions"][str(v)].get("hook_text", "") + " " + P.get("body_text", ""))
        st, en = align(T_, words(v)); ch = chunks(T_)
        st = [shifted(v, x) for x in st]; en = [shifted(v, x) for x in en]
        for c, g in enumerate(ch):
            s = st[g[0]]; nx = st[ch[c+1][0]] if c + 1 < len(ch) else sd; e = min(nx, en[g[-1]] + .7)
            if e - s < .35: e = min(nx, s + .35)
            if any(a <= s < b for _, a, b in vw): continue          # pas de paroles de la piste sous une réplique
            for _, a, b in vw:
                if s < a < e: e = a
            E.append((s, e, " ".join(T_[j] for j in g)))
    for n, a, b in vw:   # répliques des clips : texte de "lines" (ou "voice"), calé sur les mots du clip s'ils sont transcrits
        T_ = tokens(line_text(n))
        if not T_: continue
        o = off(n); sp = min(b - a, speech_end(n) - DSTART.get(n, 0.0)); wf = f"{ROOT}/words_clip_{n}.json"
        if os.path.exists(wf):
            W = [(x - o + a, y - o + a, t) for x, y, t in clean_words(json.load(open(wf)))]
            st, en = align(T_, W)
        else:   # sans transcription : réparti sur la durée de parole
            s0 = a + max(0.0, speech_bounds(n)[0] - DSTART.get(n, 0.0)); k = len(T_); w_ = max(0.3, a + sp - s0)
            st = [s0 + w_ * i / k for i in range(k)]; en = [s0 + w_ * (i + 1) / k for i in range(k)]
        ch = chunks(T_)
        for c, g in enumerate(ch):
            s = max(a, st[g[0]]); nx = st[ch[c+1][0]] if c + 1 < len(ch) else b; e = min(nx, en[g[-1]] + .5, b)
            if e - s < .35: e = min(b, s + .35)
            E.append((s, e, " ".join(T_[j] for j in g)))
    E.sort()
    L = [f"Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{fit_text(t)}" for s, e, t in E]
    hk = dict(P['versions'][str(v)]['hook']); hook_end = max([t[2] for t in timeline(v) if t[0] in hk], default=0)
    if P["versions"][str(v)].get("caption") and hook_end: L.append(f"Dialogue: 1,{ts(0)},{ts(hook_end)},Cap,,0,0,0,,{P['versions'][str(v)]['caption']}")
    if XL:   # cible 55 ans et plus : validé par Victor le 16/11 (petits ouvriers)
        st_ = "Poppins,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,2,40,40,300,1"
        cap = "Poppins,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,3,20,0,8,40,40,90,1"
    else:
        st_ = "Poppins,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,2,60,60,330,1"
        cap = "Poppins,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,3,14,0,8,60,60,95,1"
    open(out, "w").write("[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Sub,{st_}\nStyle: Cap,{cap}\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(L) + "\n")
    return E

def srt(E, out):
    f = lambda x: f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(round(x%1*1000)) % 1000:03d}"
    open(out, "w").write("".join(f"{i}\n{f(s)} --> {f(e)}\n{t}\n\n" for i, (s, e, t) in enumerate(E, 1)))

if __name__ == "__main__":
    cmd = sys.argv[2]
    if cmd == "transcribe": transcribe()
    elif cmd == "timeline":
        for n, s, e in timeline(sys.argv[3]): print(f"{n:8s} {s:7.2f} {e:7.2f} {e-s:5.2f}")
    elif cmd == "qa": qa()
    elif cmd == "hooks":
        parts = []
        for v in P["versions"]:
            o = f"{TMP}/hook{v}.mp4"; build(v, o, names=dict(P["versions"][v]["hook"]), preview=True); parts.append(o)
        open(f"{TMP}/h.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
        sh(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/h.txt","-c","copy",sys.argv[3]])
    elif cmd == "build":
        v = sys.argv[3]; ass = None
        if "--subs" in sys.argv: ass = f"{TMP}/subs_{v}.ass"; subs(v, ass)
        build(v, sys.argv[4], ass=ass, final="--final" in sys.argv, preview="--final" not in sys.argv)
    elif cmd == "deliver":
        title = sys.argv[3]; D = f"{ROOT}/{title}"; os.makedirs(f"{D}/SRT", exist_ok=True)
        burn = P.get("burn_subs", True)   # false : vidéos sans texte incrusté, sous-titres livrés en .srt seulement
        for v in P["versions"]:
            ass = f"{TMP}/subs_{v}.ass"; E = subs(v, ass); srt(E, f"{D}/SRT/HOOK_{v}_{title}.srt")
            build(v, f"{D}/HOOK_{v}_{title}.mp4", ass=ass if burn else None, final=True)
        z = f"{ROOT}/{title}.zip"
        if os.path.exists(z): os.remove(z)
        subprocess.check_call(["zip","-0","-rq",z,title], cwd=ROOT)
        mb = os.path.getsize(z) / 1048576
        print(f"ZIP {z} {mb:.0f} Mio" + ("  <-- DÉPASSE 400 Mio : baisser crf ou envoyer en 2 zips" if mb > 395 else ""))
