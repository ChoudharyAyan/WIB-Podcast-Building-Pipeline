import json,subprocess,sys,os,math
import numpy as np
from kit import *; import story
RAW=os.path.expanduser("__REPO__/episodes/__EPID__/raw/"); SP=1.1; FPS=30
# raw times that show the desktop, a transition or a stray app: hold this frame instead
HOLD={"a1":[(0,1.2,1.2),(28.4,32.9,28.3),(71.6,74.0,71.5),(91.9,93.8,93.8),(278.2,280.5,278.1)],"a2":[(43.25,44.3,44.3),(51.2,52.5,51.1),(256.4,259.2,256.3)],
 "a3":[(71.05,72.2,72.2),(290.2,292.5,290.1)],"a4":[(13.1,15.7,15.7),(275.9,279.1,275.8)],"intro":[]}
FACE={"intro":[(0,99)],"a1":[(74.0,91.9),(280.5,999)],"a2":[(0,43.25),(259.2,999)],"a3":[(0,71.05),(292.5,999)],"a4":[(0,13.1),(279.1,999)]}
class Unit:
    def __init__(u,d):
        u.d=d; u.k=d["k"]; T=d["take"]; W_=json.load(open(f"edit/t_{T}.json")); E=json.load(open(f"edit/edl_{T}.json")); u.P=E["pieces"]
        n=[norm(x["w"]) for x in W_]
        def fi(p): 
            q=[norm(x) for x in p.split()]; return next(i for i in range(len(n)) if n[i:i+len(q)]==q)
        i0=fi(d["a"]) if d["a"] else 0; i1=fi(d["b"]) if d["b"] else len(W_)
        # cut between the units in the middle of the pause
        u.o0=0.0 if not i0 else round((W_[i0-1]["e"]+W_[i0]["s"])/2*FPS)/FPS; u.o1=E["dur"] if i1==len(W_) else round((W_[i1-1]["e"]+W_[i1]["s"])/2*FPS)/FPS
        u.sh=story.SLATE if d["slate"] else 0.0; u.tail=story.END if u.k=="a4" else 0.0
        u.n=math.ceil((u.sh+u.o1-u.o0+u.tail)*FPS); u.dur=u.n/FPS; u.vend=u.sh+u.o1-u.o0
        ws=[dict(w=x["w"],s=x["s"]-u.o0,e=x["e"]-u.o0) for x in W_[i0:i1]]
        f=u.f=Film(ws,u.sh,None,u.vend); d["fn"](f); f.close(); 
        if u.sh: f.scenes[0]["t"]=u.sh-.5
        u.take=T
        fr=[u.face(u.src(t/FPS)) for t in range(u.n)]; f.sw=[k/FPS for k in range(1,u.n) if fr[k]!=fr[k-1]]; f.isface=lambda t:fr[min(int(t*FPS),u.n-1)]
        for c in f.scenes: c["t"]=round(c["t"]*FPS)/FPS; c["e"]=round(c["e"]*FPS)/FPS
        # scene edges that sit right next to a camera/page switch move onto it
        for s in f.sw:
            for k,c in enumerate(f.scenes):
                if k and 0<abs(c["t"]-s)<.7: c["t"]=s; f.scenes[k-1]["e"]=s
        u.face_at=fr
    def src(u,t):
        o=(min(max(t-u.sh,.06 if u.sh else 0),u.o1-u.o0-.02)+u.o0)*SP
        for k,(a,b,c) in enumerate(u.P):
            if o<c+(b-a) or k==len(u.P)-1: s=a+max(o-c,0); break
        s=min(s,u.P[-1][1])
        for a,b,h in HOLD[u.take]:
            if a<=s<b: return h
        return s
    def face(u,s): return any(a<=s<b for a,b in FACE[u.take])
    def chunks(u,mx=85):
        ts=[c["t"] for c in u.f.scenes]; cut=[0.0]; n=max(1,round(u.dur/mx))
        for k in range(1,n): 
            x=min((t for t in ts if t>cut[-1]+20),key=lambda t:abs(t-u.dur*k/n)); cut.append(x)
        return list(zip(cut,cut[1:]+[u.dur]))
UN=[Unit(d) for d in story.UNITS]
def base(u,A,B,out):
    """conform the raw take to the tight cut"""
    idx=[round(u.src(n/FPS)*FPS) for n in range(round(A*FPS),round(B*FPS))]
    for k in range(1,len(idx)): idx[k]=max(idx[k],idx[k-1])
    f0=idx[0]; W,H_=1920,1080; sz=W*H_*3//2
    d=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{max(f0-.5,0)/FPS:.4f}","-i",RAW+u.take+".mp4","-frames:v",str(idx[-1]-f0+1),"-an","-vf","fps=30,format=yuv420p","-f","rawvideo","-"],stdout=subprocess.PIPE)
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","yuv420p","-s","1920x1080","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-g","15","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",out],stdin=subprocess.PIPE)
    cur=f0-1; buf=None
    for i in idx:
        while cur<i:
            b=d.stdout.read(sz)
            if len(b)<sz: cur=10**9; break
            buf=b; cur+=1
        e.stdin.write(buf)
    e.stdin.close(); e.wait(); d.stdout.close(); d.kill()
def build(u,A,B,cid):
    c=Comp(u.f,A,B,u.d["ac"]); p=u.d["pill"]; s0=u.sh
    pl=[(c_["t"],u.vend,"","Episode 03") for c_ in u.f.scenes if c_["a"]=="but can be used"] if u.k=="intro" else [(s0 if s0 else .0,u.vend,u.d.get("num",""),p)]
    if u.k=="a4":
        w=next(x["t"] for x in u.f.scenes if x["a"]=="So to wrap"); pl=[(s0,w,"04",p),(w,u.vend,"","Wrap up")]
    draw(c,pl,None); extra=""
    if u.sh and A==0: slate(c,0,u.sh,*u.d["slate"])
    if u.tail and B>u.vend:
        c.add("endc",u.vend-.35,u.dur,'<img id="e0" src="assets/brand/wib-badge-volt-800.png" alt=""><div id="e1">AI agents for</div><div id="e2">management</div><div id="e3">Consultants</div><div id="e4">Subscribe</div><img id="e5" src="assets/brand/wib-wordmark-paper.png" alt=""><div class="slot" id="e6"><span>Watch next</span></div><div class="slot" id="e7"><span>Latest episode</span></div>',"endc","",12)
        t=u.vend-.35; c.ft("#endc .in",'clipPath:"circle(0% at 30% 45%)"','clipPath:"circle(130% at 30% 45%)",duration:0.8,ease:"power3.inOut"',t)
        for k in range(8): c.ft(f"#e{k}",f'opacity:0,y:60','opacity:1,y:0,duration:0.45,ease:"power3.out"',t+.45+k*.13)
        c.ft("#e4",'scale:1','scale:1.07,duration:0.5,yoyo:true,repeat:7,ease:"sine.inOut"',t+3); c.s_("whoosh",t+.2); c.s_("thud",t+1)
    return c
if __name__=="__main__":
    tot=0
    for u in UN:
        print(u.k,"start",round(tot,2),"dur",round(u.dur,2),"scenes",len(u.f.scenes),"switch",[round(x,1) for x in u.f.sw],"chunks",[(round(a,1),round(b,1)) for a,b in u.chunks()]); tot+=u.dur
        for c in u.f.scenes:
            d=c["e"]-c["t"]; fa=[u.face_at[min(int(x*FPS),u.n-1)] for x in (c["t"]+.1,c["e"]-.1)]; bad=""
            if d<1.1: bad+=" SHORT"
            if d>9.5: bad+=" LONG"
            if c["view"]!="K" and (fa[0]!=fa[1]): bad+=" SWITCH-INSIDE"
            if c["view"]!="K" and (c["view"] in("F","F2","RF","LF","PIP"))!=fa[0]: bad+=" VIEW/SRC"
            if bad: print("  ",round(c["t"],1),round(d,1),c["view"],c["a"],bad)
    print("total",round(tot/60,2),"min")
