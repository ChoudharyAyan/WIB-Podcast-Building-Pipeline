"""Original soft rock bed for the Ep03 teaser, plus the small sound effects. No samples, so no licence question.
Guitars are plucked-string models through a soft amp, with bass, drums and organ. 97.7 BPM so the drums land on the poster (7.37 s).
Run: python make_music.py   (needs numpy and scipy)"""
import numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000; DUR=58.9; BAR=55.6/24; BEAT=BAR/4; N=int(DUR*SR); rng=np.random.default_rng(11)
hz=lambda m:440*2**((m-69)/12)
def filt(x,kind,f,o=2): return sosfilt(butter(o,np.array(f)/(SR/2),kind,output="sos"),x,axis=0)
def pluck(m,dur,bright=.5,g=.996):
    f=hz(m); P=SR/f-.5; n=int(dur*SR); D=int(P); fr=P-D
    ex=np.zeros(n); b=rng.uniform(-1,1,D); b=lfilter([1-(.75-bright*.6)],[1,-(.75-bright*.6)],b); b-=b.mean()
    k=max(1,int(D*.17)); b=b-np.roll(b,k)*.8; ex[:D]=b
    a=np.zeros(D+3); a[0]=1; a[D]-=g*.5*(1-fr); a[D+1]-=g*.5; a[D+2]-=g*.5*fr
    y=lfilter([1],a,ex); y[-int(.04*SR):]*=np.linspace(1,0,int(.04*SR)); return y/(np.abs(y).max()+1e-9)
def put(b,x,t,g=1.):
    i=int(t*SR)
    if i<0 or i>=len(b): return
    j=min(len(b),i+len(x)); b[i:j]+=g*x[:j-i]
def cab(x,drive): 
    x=np.tanh(x*drive)/np.tanh(drive) if drive>0 else x
    return filt(filt(x,"lowpass",4200,3),"highpass",110)
# D  A/C#  Bm  G   (open voicings)
CH=[[50,57,62,66,69],[49,57,61,64,69],[47,54,62,66,71],[43,55,59,62,67]]; RT=[38,33,35,31]
pick=np.zeros(N); sL=np.zeros(N); sR=np.zeros(N); lead=np.zeros(N); bass=np.zeros(N); dr=np.zeros(N); rm=np.zeros(N); org=np.zeros(N)
def kick():
    t=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*38))/SR)*np.exp(-t*12)+.25*np.exp(-t*400)
def snare():
    t=np.arange(int(.26*SR))/SR; n=filt(rng.standard_normal(len(t)),"highpass",1400)
    return .55*n*np.exp(-t*19)+.6*np.sin(2*np.pi*(185+40*np.exp(-t*60))*t)*np.exp(-t*24)
def hat(op=False):
    t=np.arange(int((.32 if op else .07)*SR))/SR; return filt(rng.standard_normal(len(t)),"highpass",7500)*np.exp(-t*(11 if op else 62))
def crash():
    t=np.arange(int(2.2*SR))/SR; return filt(rng.standard_normal(len(t)),"highpass",4200)*np.exp(-t*2.1)
K,S,C=kick(),snare(),crash()
bars=int(np.ceil(DUR/BAR))
for b in range(bars):
    t0=b*BAR; k4=3 if b==23 else b%4; c=CH[k4]; r=RT[k4]
    full=(b not in (6,16) and b<24); end=b>=24
    if b>=24: break
    # picked clean guitar, always
    for i,k in enumerate([0,2,3,4,3,2,4,3]): put(pick,pluck(c[k]+(12 if b>=12 and i%4==3 else 0),1.5,.45),t0+i*BEAT/2+rng.normal(0,.004),.5*(1 if i%2==0 else .8))
    if full:
        # two strummed guitars, panned, light crunch
        for tr,buf in ((0,sL),(1,sR)):
            for at,ln,v in ((0,1.4,1),(1.5,.45,.6),(2,.9,.85),(3,.45,.6),(3.5,.45,.7)):
                for s,m in enumerate(c): put(buf,pluck(m,ln*BEAT+.25,.6),t0+at*BEAT+s*.009+tr*.012+rng.normal(0,.003),.28*v)
        for at,v in ((0,1),(1.5,.7),(2,.95),(3.5,.6)): put(bass,pluck(r,BEAT*1.2,.15,.998),t0+at*BEAT,.9*v)
        for q in (0,1.75,2.5) if b%2 else (0,2,2.5): put(dr,K,t0+q*BEAT,.9)
        for q in (1,3): put(dr,S,t0+q*BEAT,.62); put(rm,S,t0+q*BEAT,.5)
        for i in range(8): put(dr,hat(i==7),t0+i*BEAT/2,.13 if i%2==0 else .085)
        if b%4==2:  # small fill into the next phrase
            pass
        if b%4==3: 
            for i,q in enumerate((3.25,3.5,3.75)): put(dr,S,t0+q*BEAT,.25+.12*i)
    else:
        if b in (6,16):
            put(dr,K,t0,.45); put(dr,K,t0+2*BEAT,.35)
            if b>=1:
                for i in range(4): put(dr,hat(),t0+i*BEAT,.07)
        put(bass,pluck(r,BAR*.95,.12,.999),t0,.6)
        if b in (6,16):
            for i in range(4): put(dr,S,t0+(3+i*.25)*BEAT,.2+.13*i)
    if b in (0,7,12,17): put(dr,C,t0,.32); put(rm,C,t0,.15)
    # organ pad
    t=np.arange(int(BAR*1.08*SR))/SR; e=np.minimum(1,t/.25)*np.minimum(1,(t[-1]-t)/.25)
    put(org,sum(np.sin(2*np.pi*hz(m+12)*t*(1+d))*a for m in c[1:4] for a,d in ((1,0),(.4,.0012)))*e,t0,.05)
# simple lead melody over the second half
mel=[(12,0,74,1.5),(12,1.5,73,.5),(12,2,69,2),(13,0,69,1),(13,1,71,1),(13,2,73,2),(14,0,74,1.5),(14,1.5,71,2.5),(15,0,71,1),(15,1,69,1),(15,2,67,2),(16,0,74,1.5),(16,1.5,76,.5),(16,2,78,2),(17,0,76,2),(17,2,73,2),(18,0,74,2),(18,2,71,2)]
mel+=[(b+8,q,m,l) for b,q,m,l in mel if b<16]
for b,q,m,l in mel: put(lead,pluck(m,l*BEAT+.6,.7,.998),(b*BAR+q*BEAT),.5)
# last chord rings out
tend=24*BAR
for s,m in enumerate([38,50,57,62,66,74]): put(sL,pluck(m,4,.5,.999),tend+s*.018,.3); put(sR,pluck(m,4,.5,.999),tend+s*.018+.01,.3)
put(dr,K,tend,.9); put(dr,C,tend,.3)
ir_t=np.arange(int(1.1*SR))/SR
def rev(x,seed): 
    q=np.random.default_rng(seed); ir=filt(q.standard_normal(len(ir_t))*np.exp(-ir_t*5),"lowpass",5000); ir/=np.sqrt((ir**2).sum()); return fftconvolve(x,ir)[:N]
pick=cab(pick,.5); sL=cab(sL,1.9); sR=cab(sR,2.1); lead=cab(lead,1.6); bass=filt(np.tanh(bass*1.2),"lowpass",900)
send=pick*.3+lead*.4+rm*.35+(sL+sR)*.08
L=pick*.75+sL*.62+sR*.12+lead*.40+bass*.55+dr*.62+org*.9+rev(send,1)*.5
Rr=pick*.55+sR*.62+sL*.12+lead*.48+bass*.55+dr*.62+org*.9+rev(send,2)*.5
m=np.stack([L,Rr],1); m=filt(m,"highpass",35); m=np.tanh(m/np.percentile(np.abs(m),99.7)*.8)
m[:int(.02*SR)]*=np.linspace(0,1,int(.02*SR))[:,None]; f=int(1.1*SR); m[-f:]*=np.linspace(1,0,f)[:,None]**1.4
wavfile.write("assets/music.wav",SR,(m*.8*32767).astype(np.int16))
# sound effects, on the same cues as the graphics
def whoosh(d=.38):
    t=np.arange(int(d*SR))/SR; x=rng.standard_normal(len(t)); e=np.sin(np.pi*(t/d)**1.6)**2
    return (filt(x,"bandpass",(500,2600))*(1-t/d)+filt(x,"bandpass",(1800,7000))*(t/d))*e
def pop():
    t=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*np.cumsum(420+700*np.exp(-t*55))/SR)*np.exp(-t*48)
def tick():
    t=np.arange(int(.03*SR))/SR; return filt(rng.standard_normal(len(t)),"highpass",3000)*np.exp(-t*190)
def thud():
    t=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*np.cumsum(42+70*np.exp(-t*18))/SR)*np.exp(-t*7)
def hop():
    d=.17; t=np.arange(int(d*SR))/SR; p=2*np.pi*np.cumsum(290+900*(t/d)**.8)/SR; return filt(np.tanh(2.2*np.sin(p)),'lowpass',2600)*np.minimum(1,t/.006)*(1-t/d)**1.2
import json
sfx=np.zeros(N); F=dict(whoosh=whoosh,pop=pop,tick=tick,thud=thud,hop=hop); G=dict(whoosh=.16,pop=.22,tick=.2,thud=.5,hop=.10)
for name,t in json.load(open("sfx.json")): put(sfx,F[name](),t-(.2 if name=="whoosh" else 0),G[name])
wavfile.write("assets/sfx.wav",SR,(np.clip(sfx,-1,1)*32767).astype(np.int16))
print("ok")
