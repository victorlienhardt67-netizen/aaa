#!/usr/bin/env bash
# render.sh still 1.2 4.5 9    -> out/still.png  (quick look at given seconds)
# render.sh preview            -> out/sheet_N.png (small render, 2 images per second)
# render.sh final              -> out/video.mp4  (1080x1920, under 29 MB)   render.sh final hq -> no size limit
# Long renders go in chunks and stop after $BUDGET seconds (default 100): "PAS FINI" = run the same command again.
set -euo pipefail
cd "$(dirname "$0")/.."; B=$PWD/models/chromium; export LD_LIBRARY_PATH=$B/lib; T0=$SECONDS; BUDGET=${BUDGET:-100}
R="--browser-executable=$B/chrome --log=error --concurrency=${CONC:-$(nproc)}"; mkdir -p out
bundle() { H=$(find src public -type f ! -path 'public/img/matte/*' -printf '%p%s%T@' | sort | md5sum | cut -c1-12)-$(ls -l --time-style=+%s public/img/matte 2>/dev/null | md5sum | cut -c1-6); [ -d out/b_$H ] || { rm -rf out/b_*; npx remotion bundle src/index.ts --out-dir=out/b_$H --log=error >/dev/null; }; BU=out/b_$H; }
chunks() { # dir scale crf
  D=$1/$H; mkdir -p $D; N=$(python3 -c "import re;print(int(float(re.search(r'end:\s*([\d.]+)',open('src/edit/plan.tsx').read()).group(1))*30+.5)+24)"); C=${CHUNK:-90}; LAST=0
  for ((a=0;a<N;a+=C)); do b=$((a+C-1)); ((b>=N)) && b=$((N-1)); f=$D/$(printf %05d $a).mp4
    [ -f $f ] && continue
    ((SECONDS-T0+LAST>BUDGET)) && { echo "PAS FINI: $((a*100/N))% — relancer la meme commande"; exit 3; }
    s=$SECONDS; npx remotion render $BU Reel $D/tmp.mp4 --frames=$a-$b --muted --scale=$2 --crf=$3 $R >/dev/null; mv $D/tmp.mp4 $f; LAST=$((SECONDS-s)); done
  for f in $D/*.mp4; do echo "file '$PWD/$f'"; done > $1/list.txt; }
bundle
case $1 in
still) shift; i=0; L=(); for t in "$@"; do npx remotion still $BU Reel out/s_$i.png --frame=$(python3 -c "print(round($t*30))") --scale=.5 --browser-executable=$B/chrome --log=error; L+=(-i out/s_$i.png); i=$((i+1)); done
  if ((i>1)); then ffmpeg -v error -y "${L[@]}" -filter_complex hstack=$i out/still.png; else mv out/s_0.png out/still.png; fi; rm -f out/s_*.png; echo out/still.png;;
preview) chunks out/pre .4 28; rm -f out/sheet_*; ffmpeg -v error -y -f concat -safe 0 -i out/pre/list.txt -vf "fps=2,scale=250:-1,tile=8x3:padding=4" out/sheet_%d.png; ls out/sheet_*; echo "24 images par planche, 0.5 s entre deux images";;
final) python3 tools/check.py; chunks out/fin 1 14; python3 tools/mix.py
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/mix.wav); V="scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709"
  if [ "${2:-}" = hq ]; then Q="-crf 17"; else K=$(python3 -c "print(min(9000,int(28*8192/$DUR-170)))"); Q="-b:v ${K}k -maxrate $((K*2))k -bufsize $((K*3))k"; fi
  ffmpeg -v error -y -f concat -safe 0 -i out/fin/list.txt -i out/mix.wav -map 0:v -map 1:a -vf "$V" -c:v libx264 -preset medium $Q -c:a aac -b:a 160k -shortest -movflags +faststart out/video.mp4; ls -la out/video.mp4;;
esac
