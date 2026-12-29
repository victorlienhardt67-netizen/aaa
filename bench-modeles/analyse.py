import sys, subprocess, json, os, numpy as np
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
urls = [l.rstrip('\n').split('\t') for l in open('urls.tsv') if l.strip()]
import librosa
def pitch(path):
    y, sr = librosa.load(path, sr=16000)
    f0 = librosa.yin(y, fmin=70, fmax=400, sr=sr)
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    n = min(len(f0), len(rms)); f0, rms = f0[:n], rms[:n]
    v = f0[rms > np.percentile(rms, 60)]
    return float(np.median(v)) if len(v) else 0
res = {}
if os.path.exists('ingrid_ref.mp3'): res['ingrid_ref_hz'] = round(pitch('ingrid_ref.mp3'))
for idx, name, url in urls:
    mp4 = f"clips/{int(idx):02d}_{name}.mp4"
    if not os.path.exists(mp4):
        subprocess.run(["curl","-sf","-o",mp4,url])
    p = json.loads(sh("ffprobe","-v","error","-show_entries","stream=codec_type,width,height,r_frame_rate","-show_entries","format=duration","-of","json",mp4))
    v = [s for s in p["streams"] if s["codec_type"]=="video"][0]
    has_a = any(s["codec_type"]=="audio" for s in p["streams"])
    dur = float(p["format"]["duration"])
    os.makedirs("planches", exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",mp4,"-vf",f"fps=6/{dur},scale=-2:480,tile=6x1","-frames:v","1",f"planches/{int(idx):02d}_{name}.jpg"])
    r = {"res": f'{v["width"]}x{v["height"]}', "fps": v["r_frame_rate"], "dur": round(dur,2), "audio": has_a}
    if has_a:
        wav = mp4.replace(".mp4",".wav")
        subprocess.run(["ffmpeg","-v","error","-y","-i",mp4,"-ac","1","-ar","16000",wav])
        r["hz"] = round(pitch(wav))
    res[name] = r
    print(name, json.dumps(r, ensure_ascii=False), flush=True)
json.dump(res, open("resultats.json","w"), ensure_ascii=False, indent=1)
