#!/bin/zsh
# voice master, music ducked under it, sound effects; lands near -10.4 LUFS
set -e
__REPO__/.venv/bin/python -I make_music.py
V="highpass=f=70,acompressor=threshold=-36dB:ratio=10:attack=2:release=80:knee=6,volume=35.8dB,alimiter=limit=0.8:attack=1:release=25:level=false"
ffmpeg -v error -y -i assets/voice_raw.wav -af "$V,aresample=48000,apad,atrim=0:49.2" -ac 2 assets/voice.wav
M=${1:--1.5}
ffmpeg -v error -y -i assets/voice.wav -i assets/music.wav -i assets/sfx.wav -filter_complex "[0]asplit[v][k];[1]volume=${M}dB,equalizer=f=2200:t=q:w=0.8:g=-4,volume='if(gt(t,46.95),min(1.5,1+(t-46.95)*2),1)':eval=frame[m];[m][k]sidechaincompress=threshold=0.08:ratio=2.2:attack=20:release=260[md];[2]volume=-5dB,aformat=channel_layouts=stereo[s];[md][s]amix=2:normalize=0,asplit[b][b2];[v][b]amix=2:normalize=0,volume=-0.7dB,alimiter=limit=0.85:attack=1:release=40:level=false[o]" -map "[o]" -ar 48000 assets/mix.wav -map "[b2]" -ar 48000 assets/bed.wav
ffmpeg -i assets/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
for f in voice bed; do echo $f; ffmpeg -i assets/$f.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1; done
