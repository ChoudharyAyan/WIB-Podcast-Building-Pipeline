"""Original soft rock for the full episode: same band, key and tempo as the teaser. No samples, so no licence question.
Each chapter is its own take, stretched under 1% so the band lands on every chapter card."""
import re,sys,json,numpy as np
from scipy.io import wavfile
src=open("../Reels/teaser/make_music.py").read()
exec(src[:src.index("# D  A/C#")].replace("DUR=49.2","DUR=1"))        # the instruments
exec(src[src.index("def kick"):src.index("bars=int")])
BAR0=7.37/3
PR={"A":([[50,57,62,66,69],[49,57,61,64,69],[47,54,62,66,71],[43,55,59,62,67]],[38,33,35,31]),
    "B":([[43,55,59,62,67],[42,54,57,62,66],[40,55,59,64,67],[45,57,61,64,69]],[31,30,28,33]),
    "C":([[47,54,62,66,71],[43,55,59,62,67],[50,57,62,66,69],[45,57,61,64,69]],[35,31,38,33])}
PAT=[[0,2,3,4,3,2,4,3],[0,3,2,4,3,4,2,3],[0,2,4,3,2,3,4,2]]
# sections: (bars, feel, chords).  F full band, M groove without strums, L picking only, S band with lead line
FORM={"intro":[(3,"M","A"),(5,"F","A"),(99,"M","A")],"over":[(8,"L","B"),(8,"M","B"),(99,"F","A")],
 "a":[(4,"F","A"),(8,"M","A"),(8,"L","B"),(8,"M","C"),(4,"F","C"),(8,"L","A"),(8,"M","B"),(8,"S","A"),(8,"L","C"),(8,"M","A"),(8,"L","B"),(8,"M","C"),(8,"F","A"),(99,"M","B")],
 "b":[(4,"F","C"),(8,"L","C"),(8,"M","A"),(8,"M","B"),(4,"S","A"),(8,"L","B"),(8,"M","C"),(8,"F","A"),(8,"L","A"),(8,"M","B"),(8,"L","C"),(8,"M","A"),(8,"S","A"),(99,"M","C")],
 "end":[(4,"F","B"),(8,"M","A"),(8,"L","C"),(8,"M","B"),(8,"L","A"),(8,"F","C"),(8,"M","A"),(8,"L","B"),(8,"M","C"),(6,"M","A"),(10,"S","A"),(99,"F","A")]}
MEL=[(0,0,74,1.5),(0,1.5,73,.5),(0,2,69,2),(1,0,69,1),(1,1,71,1),(1,2,73,2),(2,0,74,1.5),(2,1.5,71,2.5),(3,0,71,1),(3,1,69,1),(3,2,67,2)]
def take(dur,form,seed,last=False):
    global rng; rng=np.random.default_rng(seed)
    bars=round(dur/BAR0); BAR=dur/bars; BEAT=BAR/4; N=int((dur+2.5)*SR); z=lambda:np.zeros(N,np.float32)
    pick,sL,sR,lead,bass,dr,rm,org=[z() for _ in range(8)]; pl=[]
    for n,f,p in FORM[form]: pl+=[(f,p,i,n) for i in range(n)]
    cache={}
    def P(m,d,b=.5,g=.996):       # a few takes of every note, so it still sounds played
        k=(round(m),round(d,2),b,g,int(rng.integers(3)))
        if k not in cache: cache[k]=pluck(m,d,b,g).astype(np.float32)
        return cache[k]
    for b in range(bars):
        f,p,i,n=pl[b]; t0=b*BAR; CH_,RT_=PR[p]; c=CH_[i%4]; r=RT_[i%4]; nxt=pl[b+1][0] if b+1<bars else "F"; endb=b==bars-1
        pat=PAT[(i//4+seed)%3]
        if last and endb: break
        for q,k in enumerate(pat): put(pick,P(c[k]+(12 if f in"FS" and q%4==3 else 0),1.5,.45),t0+q*BEAT/2+rng.normal(0,.004),.5*(1 if q%2==0 else .8))
        if f in "FS":
            for tr,buf in ((0,sL),(1,sR)):
                for at,ln,v in ((0,1.4,1),(1.5,.45,.6),(2,.9,.85),(3,.45,.6),(3.5,.45,.7)):
                    for s,m in enumerate(c): put(buf,P(m,ln*BEAT+.25,.6),t0+at*BEAT+s*.009+tr*.012+rng.normal(0,.003),.28*v)
        if f in "FSM":
            g=1 if f!="M" else .62
            for at,v in ((0,1),(1.5,.7),(2,.95),(3.5,.6)): put(bass,P(r,BEAT*1.2,.15,.998),t0+at*BEAT,.9*v*(1 if f!="M" else .85))
            for q in (0,1.75,2.5) if b%2 else (0,2,2.5): put(dr,K,t0+q*BEAT,.9*g)
            for q in (1,3): put(dr,S,t0+q*BEAT,.62*g*(1 if f!="M" else .7)); put(rm,S,t0+q*BEAT,.5*g)
            for q in range(8): put(dr,hat(q==7 and f!="M"),t0+q*BEAT/2,(.13 if q%2==0 else .085)*g)
        else:
            put(bass,P(r,BAR*.95,.12,.999),t0,.55)
            if i>=n//2: put(dr,K,t0,.35); put(dr,K,t0+2*BEAT,.28); [put(dr,hat(),t0+q*BEAT,.05) for q in range(4)]
        if (i==n-1 and nxt in "FS") or (endb and not last): [put(dr,S,t0+(3+q*.25)*BEAT,.16+.12*q) for q in range(4)]
        if i==0 and f in "FS": put(dr,C,t0,.3); put(rm,C,t0,.14)
        if f=="S":
            for bb,q,m,l in MEL:
                if bb==i%4: put(lead,P(m,l*BEAT+.6,.7,.998),t0+q*BEAT,.45)
        tt=np.arange(int(BAR*1.08*SR))/SR; e=np.minimum(1,tt/.25)*np.minimum(1,(tt[-1]-tt)/.25)
        put(org,sum(np.sin(2*np.pi*hz(m+12)*tt*(1+d))*a for m in c[1:4] for a,d in ((1,0),(.4,.0012)))*e,t0,.05 if f!="L" else .065)
    if last:
        te=(bars-1)*BAR
        for s,m in enumerate([38,50,57,62,66,74]): put(sL,pluck(m,4,.5,.999),te+s*.018,.3); put(sR,pluck(m,4,.5,.999),te+s*.018+.01,.3)
        put(dr,K,te,.9); put(dr,C,te,.3)
    t=np.arange(int(1.1*SR))/SR
    def rev(x,sd):
        q=np.random.default_rng(sd); ir=filt(q.standard_normal(len(t))*np.exp(-t*5),"lowpass",5000); ir/=np.sqrt((ir**2).sum()); from scipy.signal import oaconvolve; return oaconvolve(x,ir.astype(np.float32))[:N].astype(np.float32)
    f4=lambda x:x.astype(np.float32)
    pick=f4(cab(pick,.5)); sL=f4(cab(sL,1.9)); sR=f4(cab(sR,2.1)); lead=f4(cab(lead,1.6)); bass=f4(filt(np.tanh(bass*1.2),"lowpass",900))
    send=pick*.3+lead*.4+rm*.35+(sL+sR)*.08
    L=pick*.75+sL*.62+sR*.12+lead*.40+bass*.55+dr*.62+org*.9+rev(send,1)*.5
    R=pick*.55+sR*.62+sL*.12+lead*.48+bass*.55+dr*.62+org*.9+rev(send,2)*.5
    m=f4(filt(np.stack([L,R],1),"highpass",35)); return np.tanh(m/np.percentile(np.abs(m[::7]),99.7)*.8).astype(np.float32)
if __name__=="__main__":
    from film import UN
    tot=sum(u.dur for u in UN); full=np.zeros((int(tot*SR)+SR*4,2),np.float32); t=0
    for k,(u,f) in enumerate(zip(UN,("intro","over","a","b","a","end"))):
        x=take(u.dur,f,11+k,last=k==5); a=round(t*SR); e=min(len(full),a+len(x)); 
        if k: x[:240]*=np.linspace(0,1,240)[:,None]
        full[a:e]+=x[:e-a]; t+=u.dur; print(u.k,round(t,2),flush=True)
    full=full[:int(tot*SR)]; n=int(1.6*SR); full[-n:]*=np.linspace(1,0,n)[:,None]**1.4
    wavfile.write("assets/music.wav",SR,(np.clip(full*.8,-1,1)*32767).astype(np.int16))
    # effects
    exec(src[src.index("def whoosh"):src.index("import json\nsfx")])
    rng=np.random.default_rng(5); F=dict(whoosh=whoosh,pop=pop,tick=tick,thud=thud); G=dict(whoosh=.16,pop=.2,tick=.18,thud=.5); s=np.zeros(len(full),np.float32); t=0; n=0
    for u in UN:
        last={}
        for i,_ in enumerate(u.chunks()):
            for name,x in json.load(open(f"edit/sfx_{u.k}_{i}.json")):
                if x-last.get(name,-9)<.09: continue
                last[name]=x; put(s,F[name](),t+x-(.2 if name=="whoosh" else 0),G[name]); n+=1
        t+=u.dur
    wavfile.write("assets/sfx.wav",SR,(np.clip(s,-1,1)*32767).astype(np.int16)); print("ok",n,"effects",tot)
