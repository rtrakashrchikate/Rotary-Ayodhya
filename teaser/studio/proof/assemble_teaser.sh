#!/usr/bin/env bash
# Conform the benchmark media for the 30 s teaser (Teaser30), render it, and master loudness to -14 LUFS / -1 dBTP.
#   bash teaser/studio/proof/assemble_teaser.sh <B1 results dir> <B2 results dir> <output dir>
# Media stay out of git: public/teaser/ and the output dir are ignored (the repository is public).
set -euo pipefail
B1=${1:?results dir of batch 1}; B2=${2:?results dir of batch 2}; OUT=${3:?output dir}
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
PUB="$ROOT/teaser/editing/remotion/public/teaser"
mkdir -p "$PUB" "$OUT"; OUT=$(cd "$OUT" && pwd)
first() { ls "$1"/*.${2:-mp4} | head -1; }
V="minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,format=yuv420p"
enc() { ffmpeg -v error -y "$@" -an -c:v libx264 -crf 14 -preset slow; }
# clips (edit decisions: see assemble.sh for the proof; the wall is held longer here)
enc -i "$(first "$B2/v-wall-push")" -vf "trim=start=0.3:duration=4.05,setpts=PTS-STARTPTS,$V" "$PUB/wall.mp4"
enc -i "$(first "$B2/f-eye-awaken")" -vf "setpts=PTS/1.5,trim=duration=3.3,setpts=PTS-STARTPTS,$V" "$PUB/eye.mp4"
enc -i "$(first "$B2/f-ram-relief")" -vf "trim=start_frame=8:end_frame=25,setpts=PTS-STARTPTS,setpts=2.5*PTS,$V,tpad=stop_mode=clone:stop_duration=1.4,trim=duration=3.8" "$PUB/relief.mp4"
enc -i "$(first "$B2/v-ram-wind")" -vf "trim=end_frame=29,setpts=PTS-STARTPTS,setpts=1.43*PTS,$V,tpad=stop_mode=clone:stop_duration=0.4,trim=duration=2.75" "$PUB/ram.mp4"
enc -i "$(first "$B2/v-ram-river")" -vf "trim=start=0.4:duration=2.8,setpts=PTS-STARTPTS,$V" "$PUB/river.mp4"
# stills, upscaled once to the frame size
still() { ffmpeg -v error -y -i "$(first "$1" png)" -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5" "$PUB/$2"; }
still "$B1/z-sarayu-gold" sarayu_gold.png
still "$B1/e-sarayu-real" sarayu_real.png
still "$B1/e-ram-terrace" ram_terrace.png
still "$B1/z-wall-1" wall1.png
still "$B1/z-ram-back-4" ram_back4.png
still "$B1/z-eye-gold" eye_gold.png
# sound: synthesise, then two-pass loudness to -14 LUFS integrated, -1.5 dBTP
python3 -I "$ROOT/teaser/studio/proof/make_teaser_sound.py" "$OUT/sound_raw.wav"
M=$(ffmpeg -hide_banner -i "$OUT/sound_raw.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | python3 -I -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$OUT/sound_raw.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a pcm_s16le "$PUB/sound.wav"
rm "$OUT/sound_raw.wav"
python3 -I "$ROOT/teaser/typography/tools/lint_marathi.py" "$ROOT/teaser/typography/strings.mr.json"
(cd "$ROOT/teaser/editing/remotion" && npx remotion render Teaser30 "$OUT/teaser30_raw.mp4" --log=error)
ffmpeg -v error -y -i "$OUT/teaser30_raw.mp4" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$OUT/ayodhya_teaser_30s_9x16.mp4"
rm "$OUT/teaser30_raw.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact "$OUT/ayodhya_teaser_30s_9x16.mp4"
ffmpeg -hide_banner -i "$OUT/ayodhya_teaser_30s_9x16.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
