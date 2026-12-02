"""Original music for an episode, generated from code so there is no licence question (decided 2026-12-02).

    uv run python scripts/make_music.py episodes/wib-003/music

Writes bed.mp3 (a soft 88 BPM loop, about 44 s, seamless, low-passed to sit under speech, -20 LUFS)
and sting.mp3 (15 s at 120 BPM on the sting's beat grid, fades out, -20 LUFS). Seeded, so re-runs match.
"""
import numpy as np, subprocess, sys
from pathlib import Path
SR=48000
rng=np.random.default_rng(7)
def midi(n): return 440*2**((n-69)/12)
def env(n, a, d, s, r, sus_len):
    a,d,r=int(a*SR),int(d*SR),int(r*SR); sl=max(0,int(sus_len*SR)-a-d)
    return np.concatenate([np.linspace(0,1,a,False),np.linspace(1,s,d,False),np.full(sl,s),np.linspace(s,0,r)])
def tone(f, dur, kind="pad", amp=1.0):
    if kind=="pad":
        e=env(0,0.8,0.5,0.8,1.2,dur); t=np.arange(len(e))/SR
        x=sum(np.sin(2*np.pi*f*(1+dt)*t+rng.random()*6) for dt in (-0.004,0,0.0035))/3
        x+=0.25*np.sin(2*np.pi*2*f*t)
    elif kind=="ep":  # electric piano: decaying sine + bell partial
        e=env(0,0.005,0.6,0.25,0.5,dur); t=np.arange(len(e))/SR
        x=np.sin(2*np.pi*f*t+0.8*np.exp(-t*6)*np.sin(2*np.pi*f*t))+0.2*np.sin(2*np.pi*4*f*t)*np.exp(-t*9)
    elif kind=="pluck":
        e=env(0,0.003,0.18,0.0,0.05,dur); t=np.arange(len(e))/SR
        x=np.sign(np.sin(2*np.pi*f*t))*0.3+np.sin(2*np.pi*f*t)*0.7
        x=np.convolve(x,np.ones(6)/6,"same")
    elif kind=="bass":
        e=env(0,0.005,0.15,0.7,0.08,dur); t=np.arange(len(e))/SR
        x=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)
    return amp*x*e
def kick(amp=1.0):
    t=np.arange(int(0.35*SR))/SR; f=50+90*np.exp(-t*30)
    return amp*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat(amp=1.0,l=0.05):
    n=rng.standard_normal(int(l*SR)); n=np.diff(n,prepend=0); return amp*n*np.exp(-np.arange(len(n))/SR*70)
def clap(amp=1.0):
    n=rng.standard_normal(int(0.2*SR)); n=np.convolve(n,[1,-0.6],"same"); t=np.arange(len(n))/SR
    e=np.exp(-t*25)+0.6*np.exp(-np.maximum(0,t-0.012)*30)*(t>0.012)
    return amp*n*e*0.5
def add(buf, x, at):
    i=int(at*SR); j=min(len(buf),i+len(x)); buf[i:j]+=x[:j-i]
def reverb(x, wet=0.25):
    ir_len=int(1.6*SR); t=np.arange(ir_len)/SR
    ir=rng.standard_normal(ir_len)*np.exp(-t*3.2); ir[0]=0
    y=np.fft.irfft(np.fft.rfft(x,len(x)+ir_len)*np.fft.rfft(ir,len(x)+ir_len))[:len(x)+ir_len]
    y=np.pad(y,(0,max(0,len(x)+ir_len-len(y))))
    y/=np.abs(y).max()+1e-9
    return y, ir_len

CH=[[48,55,59,64],[45,52,55,60],[41,48,52,57],[43,50,55,59]]  # Cmaj7 Am7 Fmaj7 G
ROOT=[36,33,29,31]
def bed():
    bpm=88; beat=60/bpm; bar=4*beat; L=len(CH)*2*bar*2   # 16 bars
    n=int(L*SR); buf=np.zeros(n)
    for k in range(16):
        c=CH[(k//2)%4]; t0=k*bar
        if k%2==0:
            for m in c: add(buf, tone(midi(m+12),2*bar,"pad",0.10), t0)
            add(buf, tone(midi(ROOT[(k//2)%4]),2*bar*0.95,"bass",0.16), t0)
        arp=[c[0]+12,c[2]+12,c[1]+24,c[3]+12,c[2]+12,c[1]+24,c[3]+12,c[2]+12]
        for i,m in enumerate(arp): add(buf, tone(midi(m),beat*0.9,"ep",0.07), t0+i*beat/2)
        for b in range(4):
            add(buf,kick(0.22 if b in (0,2) else 0.0),t0+b*beat)
            add(buf,hat(0.012),t0+b*beat+beat/2)
            pass
    # seamless loop: wrap the reverb tail to the start
    wet,irl=reverb(buf); full=np.concatenate([buf,np.zeros(irl)])*0.8+wet*0.25*np.abs(buf).max()
    out=full[:n].copy(); out[:irl]+=full[n:n+irl]
    return out
def sting():
    bpm=120; beat=0.5; n=int(15*SR); buf=np.zeros(n)
    prog=[0,1,2,3,0,1,2,3]
    for bar in range(8):
        t0=bar*2.0; c=CH[prog[bar]]
        if t0>=15: break
        for b in range(4):
            tb=t0+b*beat
            if tb>14.5: break
            add(buf,kick(0.55),tb)
            if b in (1,3): add(buf,clap(0.35),tb)
            for h in (0.25,): add(buf,hat(0.08),tb+h)
            add(buf,tone(midi(ROOT[prog[bar]]+12),beat*0.8,"bass",0.28),tb)
        pat=[c[0]+24,c[2]+24,c[3]+24,c[1]+36,c[3]+24,c[2]+24,c[1]+36,c[2]+24]
        for i,m in enumerate(pat):
            if t0+i*0.25<14.8: add(buf,tone(midi(m),0.3,"pluck",0.16),t0+i*0.25)
        for m in c: add(buf,tone(midi(m+12),2.0,"pad",0.06),t0)
    wet,irl=reverb(buf); buf=buf+0.15*wet[:n]*np.abs(buf).max()
    f=np.ones(n); fo=int(2.5*SR); f[-fo:]=np.linspace(1,0,fo)**1.5; fi=int(0.02*SR); f[:fi]=np.linspace(0,1,fi)
    return buf*f
def write(x,path,af="loudnorm=I=-20:TP=-2:LRA=7"):
    x=x/np.abs(x).max()*0.9
    st=np.stack([x,np.roll(x,int(0.011*SR))*0.98],1).astype(np.float32)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af",af,"-ar","48000","-b:a","256k",path],stdin=subprocess.PIPE)
    p.communicate(st.tobytes())
if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    write(bed(), str(out / "bed.mp3"), "lowpass=f=4500,highpass=f=40,loudnorm=I=-20:TP=-2:LRA=7")
    write(sting(), str(out / "sting.mp3"))
    print("wrote", out / "bed.mp3", out / "sting.mp3")
