#!/bin/zsh
# snap.sh out.png t1,t2,... : contact sheet of frames
npx --yes hyperframes@0.10.9 snapshot --at $2 >/dev/null 2>&1
d=$(ls -td .hyperframes/artifacts/snapshots/*/ | head -1)
ls $d | head -40
n=$(ls $d/frame-*.png | wc -l | tr -d ' ')
ffmpeg -v error -y -pattern_type glob -i "$d/frame-*.png" -vf "scale=400:-2,tile=${3:-6}x$(( (n + ${3:-6} - 1) / ${3:-6} )):padding=6" -frames:v 1 $1
