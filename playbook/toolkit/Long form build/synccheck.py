# does the sound in the finished file line up with the raw take at the moment the picture comes from?
import numpy as np, subprocess, sys
from film import *
from scipy.signal import correlate
F="renders/WIB-__EP__-YouTube.mp4"
def au(p,t,d,extra=""): 
    r=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.4f}","-t",f"{d}","-i",p,"-ac","1","-ar","8000","-af","highpass=f=120"+extra,"-f","s16le","-"],capture_output=True).stdout; return np.frombuffer(r,np.int16).astype(float)
t=0
for u in UN:
    out=[]
    # longest uncut stretches
    for a,b,c in sorted(u.P,key=lambda p:-(p[1]-p[0])):
        o=c/SP-u.o0+u.sh
        if o<u.sh or o+(b-a)/SP>u.vend: continue
        d=min(1.6,(b-a)/SP-.1); x=au(F,t+o+.05,d); y=au(RAW+u.take+".mp4",a+.05*SP,d*SP,",atempo=1.1")
        e=lambda z:(lambda q:q-q.mean())(np.abs(z)[:len(z)//40*40].reshape(-1,40).mean(1)); p,q=e(x),e(y); k=correlate(p,q,"full"); out.append((np.argmax(k)-(len(q)-1))*5)
        if len(out)==5: break
    print(u.k,"offset ms",out); t+=u.dur
