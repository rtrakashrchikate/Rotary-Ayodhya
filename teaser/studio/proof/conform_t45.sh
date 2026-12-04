#!/usr/bin/env bash
# Conform the production's own footage (teaser/reference-video, read-only) into graded 24 fps shots for Teaser45.
#   bash teaser/studio/proof/conform_t45.sh
# Output: teaser/editing/remotion/public/t45/*.mp4 (git-ignored: the repository is public).
# rv06 is cropped below its burnt-in credit header and above its contact strip; 60 fps sources give clean 2.5x slow motion.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
RV="$ROOT/teaser/reference-video"; P="$ROOT/teaser/editing/remotion/public/t45"; mkdir -p "$P"
GRADE="scale=1080:1522:flags=lanczos,unsharp=5:5:0.8:3:3:0.3,eq=contrast=1.12:saturation=1.1:gamma=0.94,colorbalance=rs=-0.05:gs=-0.01:bs=0.06:rh=0.07:gh=0.02:bh=-0.07,vignette=PI/5,noise=alls=8:allf=t+u,format=yuv420p"
# name source start duration(out) speed crop
shot() {
  local name=$1 src=$2 ss=$3 dur=$4 sp=$5 crop=$6
  local srcdur; srcdur=$(python3 -c "print($dur/$sp+0.1)")
  ffmpeg -v error -y -ss "$ss" -t "$srcdur" -i "$RV/$src" \
    -vf "crop=$crop,setpts=$sp*(PTS-STARTPTS),fps=24,$GRADE,trim=duration=$dur" -an -c:v libx264 -crf 15 -preset medium "$P/$name.mp4"
}
R6=rv06-stage-promo-with-producer-contact.mov; C6=464:654:0:112
shot c1 $R6 9.0  2.3 1   $C6     # palace in fire light, figure walks away
shot c2 $R6 57.1 2.7 2.5 $C6     # flames on stage, slow motion
shot c3 $R6 13.0 1.9 1   $C6     # Shri Ram, crowned
shot c4 $R6 21.0 1.9 1   $C6     # Ram and Lakshman with bows
shot c5 $R6 31.0 2.9 2.5 $C6     # Hanuman embraces Shri Ram, slow motion
shot m1 $R6 45.0 1.2 1   $C6
shot m2 $R6 67.2 1.1 1   $C6     # राम letters rain over the fire
shot m3 $R6 29.0 0.95 1  $C6
shot m4 $R6 48.2 0.9 1   $C6     # live percussion
shot m5 $R6 71.0 0.8 1   $C6
shot m6 $R6 51.0 0.8 1   $C6
shot m7 $R6 69.0 0.7 1   $C6
shot m8 $R6 66.0 0.75 1  $C6
shot w1 rv02-curtain-call-cast-on-stage.mov 41.0 2.7 1 464:654:0:89   # the whole company on stage
shot d1 rv04-ai-teaser-presenting-soon.mov 11.4 3.5 1 576:812:0:106   # Shri Ram walks toward the lit temple
shot e1 $R6 91.0 2.9 2.5 $C6     # Ram Darbar finale, slow motion
shot f1 $R6 93.6 2.0 1   $C6     # standing ovation
ls "$P"
