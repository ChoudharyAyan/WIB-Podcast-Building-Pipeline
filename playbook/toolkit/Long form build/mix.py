import numpy as np, subprocess, sys
from scipy.io import wavfile
from film import UN
SR=48000; tot=sum(u.dur for u in UN); v=np.zeros(round(tot*SR),np.float32); t=0
for u in UN:
    sr,x=wavfile.read(f"edit/v_{u.take}.wav"); assert sr==SR; x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1)
    s=x[round(u.o0*SR):round(u.o1*SR)].copy(); s[:240]*=np.linspace(0,1,240); s[-480:]*=np.linspace(1,0,480); a=round((t+u.sh)*SR); s=s[:len(v)-a]; v[a:a+len(s)]=s; t+=u.dur
wavfile.write("assets/voice_raw.wav",SR,(np.clip(v,-1,1)*32767).astype(np.int16)); del v
V="highpass=f=70,acompressor=threshold=-36dB:ratio=10:attack=2:release=80:knee=6,volume=35.8dB,alimiter=limit=0.8:attack=1:release=25:level=false"
subprocess.run(["ffmpeg","-v","error","-y","-i","assets/voice_raw.wav","-af",V+",aresample=48000","-ac","2","assets/voice.wav"],check=True)
# music sits lower than in the teaser while he talks, and comes up on the chapter cards and the end screen
up=[]; t=0
for u in UN:
    if u.sh: up.append((t-.2,t+u.sh-.2))
    if u.tail: up.append((t+u.vend,t+u.dur))
    t+=u.dur
g="1+"+"+".join(f"0.5*clip((t-{a:.2f})*3,0,1)*clip(({b:.2f}-t)*3,0,1)" for a,b in up); M=sys.argv[1] if len(sys.argv)>1 else "-4"
fc=(f"[0]asplit[v][k];[1]volume={M}dB,equalizer=f=2200:t=q:w=0.8:g=-4,volume='{g}':eval=frame[m];[m][k]sidechaincompress=threshold=0.08:ratio=2.2:attack=20:release=260[md];"
 "[2]volume=-7dB,aformat=channel_layouts=stereo[s];[md][s]amix=2:normalize=0,asplit[b][b2];[v][b]amix=2:normalize=0,volume=-0.7dB,alimiter=limit=0.85:attack=1:release=40:level=false[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i","assets/voice.wav","-i","assets/music.wav","-i","assets/sfx.wav","-filter_complex",fc,"-map","[o]","-ar","48000","assets/mix.wav","-map","[b2]","-ar","48000","assets/bed.wav"],check=True)
for f in ("voice","bed","mix"):
    r=subprocess.run(["ffmpeg","-i",f"assets/{f}.wav","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; r=r[r.rindex("Summary"):]; print(f,[l.strip() for l in r.splitlines() if "I:" in l or "LRA:" in l or "Peak:" in l])
