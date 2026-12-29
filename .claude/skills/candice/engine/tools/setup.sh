#!/usr/bin/env bash
# One-time setup in a fresh sandbox. Uses ONLY the npm and PyPI registries. Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p models/whisper models/chromium out public/img/matte
for c in node npm python3 ffmpeg; do command -v $c >/dev/null || { echo "MANQUE: $c"; exit 1; }; done
PIP="python3 -m pip install --quiet --disable-pip-version-check"
($PIP faster-whisper onnxruntime opencv-python-headless numpy pillow brotli || $PIP --break-system-packages faster-whisper onnxruntime opencv-python-headless numpy pillow brotli) >out/pip.log 2>&1 &
P1=$!
[ -d node_modules/remotion ] || npm install --no-audit --no-fund --silent >out/npm.log 2>&1 &
P2=$!
get() { mkdir -p models/dl/$2; [ -f models/dl/$2/ok ] || { curl -fsSL "https://registry.npmjs.org/$1/-/$3" | tar xz -C models/dl/$2 --strip-components=1 && touch models/dl/$2/ok; }; }
if [ ! -f models/ok ]; then
  W=@skillninja/shortmovie-telop-model-p
  for i in 0 1 2 3; do get $W$i w$i shortmovie-telop-model-p$i-1.0.0.tgz & done
  get @sparticuz/chromium chromium chromium-158.0.1.tgz &
  get @imgly/background-removal-node matte background-removal-node-1.4.5.tgz &
fi
wait $P1 || { tail -5 out/pip.log; echo "ECHEC pip"; exit 1; }
wait $P2 || { tail -5 out/npm.log; echo "ECHEC npm"; exit 1; }
wait
[ -f models/ok ] || python3 - <<'PY'
import brotli, glob, hashlib, io, json, os, shutil, tarfile
D = 'models/dl/'
for f in glob.glob(D + 'w0/*.json'):
    if not f.endswith('package.json'): shutil.copy(f, 'models/whisper/')
h = hashlib.sha256()
with open('models/whisper/model.bin', 'wb') as o:
    for i in range(4):
        b = open(f'{D}w{i}/model.bin.part{i}', 'rb').read(); h.update(b); o.write(b)
assert h.hexdigest() == 'ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73', 'modele de transcription corrompu'
m = D + 'matte/dist/'; r = json.load(open(m + 'resources.json'))['/models/medium']
open('models/matte.onnx', 'wb').write(b''.join(open(m + c['hash'], 'rb').read() for c in r['chunks']))
b = D + 'chromium/bin/'
open('models/chromium/chrome', 'wb').write(brotli.decompress(open(b + 'chromium.br', 'rb').read())); os.chmod('models/chromium/chrome', 0o755)
for t in ('al2023', 'swiftshader'): tarfile.open(fileobj=io.BytesIO(brotli.decompress(open(b + t + '.tar.br', 'rb').read()))).extractall('models/chromium', filter='data')
shutil.rmtree(D); open('models/ok', 'w').close()
PY
LD_LIBRARY_PATH=$PWD/models/chromium/lib models/chromium/chrome --version
echo "PRET · $(nproc) coeur(s) · $(free -g | awk '/Mem/{print $2}') Go · $(df -h . | awk 'NR==2{print $4}') libres"
