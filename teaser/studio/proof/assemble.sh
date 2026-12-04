#!/usr/bin/env bash
# Conform the generated clips for the 14 s proof (Proof14), render it, and normalise loudness.
#   bash teaser/studio/proof/assemble.sh <batch-2 results dir> <output dir>
# Edit decisions, from inspecting batch 2 on 4 Dec 2026:
#   wall   v-wall-push   0.5-3.25 s
#   eye    f-eye-awaken  the whole 5.06 s gold-to-living change at 1.5x speed
#   relief f-ram-relief  frames 8-24 (the change happens in frames 12-16) slowed 2.5x, then held
#   ram    v-ram-wind    frames 0-28 only (his profile turns into view from frame 32), slowed 1.43x
set -euo pipefail
B2=${1:?results dir of batch 2}; OUT=${2:?output dir}
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
PUB="$ROOT/teaser/editing/remotion/public/proof"
mkdir -p "$PUB" "$OUT"
first() { ls "$B2/$1"/*.mp4 | head -1; }
V="minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,format=yuv420p"
enc() { ffmpeg -v error -y "$@" -an -c:v libx264 -crf 14 -preset slow; }
enc -i "$(first v-wall-push)" -vf "trim=start=0.5:duration=2.75,setpts=PTS-STARTPTS,$V" "$PUB/wall.mp4"
enc -i "$(first f-eye-awaken)" -vf "setpts=PTS/1.5,trim=duration=3.25,setpts=PTS-STARTPTS,$V" "$PUB/eye.mp4"
enc -i "$(first f-ram-relief)" -vf "trim=start_frame=8:end_frame=25,setpts=PTS-STARTPTS,setpts=2.5*PTS,$V,tpad=stop_mode=clone:stop_duration=1.4,trim=duration=3.75" "$PUB/relief.mp4"
enc -i "$(first v-ram-wind)" -vf "trim=end_frame=29,setpts=PTS-STARTPTS,setpts=1.43*PTS,$V,tpad=stop_mode=clone:stop_duration=0.4,trim=duration=2.75" "$PUB/ram.mp4"
python3 -I "$ROOT/teaser/studio/proof/make_sound.py" "$PUB/sound.wav"
python3 -I "$ROOT/teaser/typography/tools/lint_marathi.py" "$ROOT/teaser/typography/strings.mr.json"
(cd "$ROOT/teaser/editing/remotion" && npx remotion render Proof14 "$OUT/proof14_raw.mp4" --log=error)
ffmpeg -v error -y -i "$OUT/proof14_raw.mp4" -c:v copy -af "loudnorm=I=-14:TP=-1:LRA=11" -c:a aac -b:a 256k \
  -movflags +faststart "$OUT/ayodhya_proof_14s.mp4"
rm "$OUT/proof14_raw.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact "$OUT/ayodhya_proof_14s.mp4"
