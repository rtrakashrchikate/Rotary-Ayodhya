#!/usr/bin/env bash
# Conform the production's own footage for Teaser v3 (title-sequence teaser): full-frame 9:16 shots, each in
# colour and/or in the "living gold relief" treatment (stage footage turned to antique gold).
#   bash teaser/studio/proof/conform_t3.sh
# Sources are read-only (teaser/reference-video). Output: teaser/editing/remotion/public/t3/ (git-ignored).
# rv06 cut points (scene detection, 4 Dec): 4.77 13.37 15.15 20.50 22.57 30.58 32.05 45.13 46.53 48.15 49.52
# 51.10 52.93 57.03 58.98 65.65 67.28 69.00 70.67 72.30 ... 89.78: every shot below stays inside one segment.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../../.." && pwd)
RV="$ROOT/teaser/reference-video"; P="$ROOT/teaser/editing/remotion/public/t3"; mkdir -p "$P"
R6="$RV/rv06-stage-promo-with-producer-contact.mov"
COL="scale=1080:1920:flags=lanczos,unsharp=5:5:0.9:3:3:0.4,eq=contrast=1.12:saturation=1.12:gamma=0.95,colorbalance=rs=0.03:bs=-0.04:rh=0.06:bh=-0.08,vignette=PI/5,noise=alls=7:allf=t+u,format=yuv420p"
GOLD="scale=1080:1920:flags=lanczos,format=gray,eq=contrast=1.35:gamma=0.85,convolution='-1 -1 0 -1 1 1 0 1 1:-1 -1 0 -1 1 1 0 1 1:-1 -1 0 -1 1 1 0 1 1:-1 -1 0 -1 1 1 0 1 1',format=rgb24,curves=r='0/0 0.25/0.22 0.5/0.62 0.8/0.95 1/1':g='0/0 0.25/0.12 0.5/0.42 0.8/0.78 1/0.95':b='0/0 0.25/0.03 0.5/0.14 0.8/0.42 1/0.75',vignette=PI/4,noise=alls=6:allf=t+u,format=yuv420p"
# name start duration(out) speed look x-offset(0-96 within the 464 px frame)
shot() {
  local name=$1 ss=$2 dur=$3 sp=$4 look=$5 x=${6:-48}
  local g; [ "$look" = gold ] && g=$GOLD || g=$COL
  local srcdur; srcdur=$(python3 -c "print($dur/$sp+0.05)")
  ffmpeg -v error -y -ss "$ss" -t "$srcdur" -i "$R6" \
    -vf "crop=368:654:$x:112,setpts=$sp*(PTS-STARTPTS),fps=24,$g,trim=duration=$dur" -an -c:v libx264 -crf 15 -preset medium "$P/$name.mp4"
}
# hook (colour, hard cuts)
shot h1 57.20 0.45 1 col           # flames
shot h2 30.70 0.45 1 col 40        # Hanuman embraces Shri Ram
shot h3 13.45 0.45 1 col 60        # Shri Ram, crowned
shot h4 67.40 0.55 1 col           # राम over the fire
# credits on living gold
shot g1 8.50  4.0 1.6 gold         # palace in fire light
shot g2 30.62 3.7 2.8 gold 40      # Hanuman embraces Shri Ram
shot g3 57.10 3.7 2.5 gold         # flames
shot g4 21.35 3.7 3.2 gold         # Ram and Lakshman with bows
shot g5 13.42 3.7 2.2 gold 60      # Shri Ram, crowned
shot g6 67.32 3.7 2.2 gold         # राम over the fire
# gold to life: the same shot in both looks
shot l_gold 91.0 3.6 2.0 gold      # Ram Darbar
shot l_col  91.0 3.6 2.0 col
# colour montage on the drums
shot m1 45.20 0.6  1 col
shot m2 48.20 0.55 1 col
shot m3 51.20 0.55 1 col
shot m4 65.70 0.55 1 col
shot m5 69.10 0.55 1 col
shot m6 70.75 0.6  1 col
ls "$P" | tr '\n' ' '; echo
