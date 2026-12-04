#!/usr/bin/env bash
# Render Teaser45: conform shots (conform_t45.sh, once), synthesise and master the score, lint Marathi, render.
#   bash teaser/studio/proof/render_t45.sh <output dir>
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../../.." && pwd); OUT=${1:?output dir}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
P="$ROOT/teaser/editing/remotion/public/t45"
[ -f "$P/f1.mp4" ] || bash "$ROOT/teaser/studio/proof/conform_t45.sh"
python3 -I "$ROOT/teaser/studio/proof/make_t45_sound.py" "$OUT/raw.wav"
M=$(ffmpeg -hide_banner -i "$OUT/raw.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$OUT/raw.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a pcm_s16le "$P/sound.wav"
rm "$OUT/raw.wav"
python3 -I "$ROOT/teaser/typography/tools/lint_marathi.py" "$ROOT/teaser/typography/strings.mr.json"
(cd "$ROOT/teaser/editing/remotion" && npx remotion render Teaser45 "$OUT/t45_raw.mp4" --log=error --crf=16)
ffmpeg -v error -y -i "$OUT/t45_raw.mp4" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$OUT/ayodhya_teaser_45s_9x16.mp4"
rm "$OUT/t45_raw.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact "$OUT/ayodhya_teaser_45s_9x16.mp4"
ffmpeg -hide_banner -i "$OUT/ayodhya_teaser_45s_9x16.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
