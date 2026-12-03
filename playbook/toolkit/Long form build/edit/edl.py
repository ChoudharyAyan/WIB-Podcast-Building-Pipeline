"""Tight cut of each take: drop the listed words (fumbles, restarts, fillers), shorten every pause, 1.1x.
Writes edit/edl_<take>.json (pieces in source seconds), edit/t_<take>.json (words with output times), edit/v_<take>.wav (raw voice, sped up)."""
import json, subprocess, sys, numpy as np, os
from scipy.io import wavfile
RAW=os.path.expanduser("__REPO__/episodes/__EPID__/raw/"); SR=48000; SPEED=1.1; KEEP=.19
END={"intro":46.6,"a1":340.6,"a2":349.3,"a3":390.6,"a4":322.9}
DROP={ # word index ranges, inclusive
"intro":[(92,112)],
"a1":[(0,1),(145,147),(245,252),(436,437),(524,525),(619,622),(691,695),(824,825)],
"a2":[(238,239),(252,252),(363,363),(397,398),(509,509),(525,525),(561,561),(633,642)],
"a3":[(13,13),(17,17),(25,25),(58,58),(250,277),(312,314),(395,397),(608,609),(617,618),(689,689),(697,697),(702,704),(742,750),(760,763),(952,952)],
"a4":[(39,39),(43,45),(117,127),(203,205),(208,208),(226,227),(247,247),(264,267),(404,404),(504,504),(520,521),(554,555),(566,567),(602,602),(617,617),(700,701)]}
EXTRA=json.load(open("edit/extra.json")) if os.path.exists("edit/extra.json") else {}  # extra source-second cuts found when checking
tot=0
for t in ("intro","a1","a2","a3","a4"):
    W=json.load(open(f"edit/w_{t}.json"))
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"voices/{t}.wav" if os.path.exists(f"voices/{t}.wav") else RAW+t+".mp4","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32); h=480
    f=len(x)//h; rms=20*np.log10(np.sqrt((x[:f*h].reshape(f,h)**2).mean(1))+1e-7); rms=np.convolve(rms,np.ones(3)/3,"same")
    sp=np.percentile(rms,85); thr=sp-24; 
    def snap(a,b):  # quietest 10 ms between a and b
        i,j=int(a*100),max(int(a*100)+1,int(b*100)); return (i+int(np.argmin(rms[i:j])))/100
    keep=np.zeros(f,bool); keep[int((W[0]["s"]-.1)*100):int(END[t]*100)]=True
    for a,b in DROP[t]:
        s=W[a]["s"]; e=W[b]["e"]; ps=W[a-1]["e"] if a else 0; ne=W[b+1]["s"]
        s0=snap(min(ps,s)-.06,max(ps,s)+.06) if a else 0; e0=snap(min(e,ne)-.06,max(e,ne)+.08)
        keep[int(s0*100):int(e0*100)]=False
    for a,b in EXTRA.get(t,[]): keep[int(a*100):int(b*100)]=False
    # shorten silence
    q=(rms<thr); i=0; k=int(KEEP*100)
    while i<f:
        if q[i]:
            j=i
            while j<f and q[j]: j+=1
            if j-i>k+4: keep[i+int(k*.55):j-int(k*.45)]=False
            i=j
        else: i+=1
    P=[]; i=0
    while i<f:
        if keep[i]:
            j=i
            while j<f and keep[j]: j+=1
            if j-i>=4: P.append([i/100,j/100])
            i=j
        else: i+=1
    fa=int(.006*SR); out=[]; acc=0; T=[]
    for a,b in P:
        y=x[int(a*SR):int(b*SR)].copy(); r=np.linspace(0,1,fa); y[:fa]*=r; y[-fa:]*=r[::-1]; out.append(y); T.append([a,b,acc]); acc+=len(y)/SR
    y=np.concatenate(out); 
    p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",f"atempo={SPEED}","-c:a","pcm_s16le",f"edit/v_{t}.wav"],input=y.astype(np.float32).tobytes())
    def mp(s):
        for a,b,c in T:
            if s<a: return c/SPEED
            if s<=b: return (c+s-a)/SPEED
        return acc/SPEED
    dr={i for a,b in DROP[t] for i in range(a,b+1)}
    json.dump([dict(w=w["w"],s=round(mp(w["s"]+(.0)),3),e=round(mp(w["e"]),3),src=w["s"]) for i,w in enumerate(W) if i not in dr],open(f"edit/t_{t}.json","w"))
    json.dump(dict(pieces=T,dur=acc/SPEED),open(f"edit/edl_{t}.json","w"))
    print(t,f"{END[t]-W[0]['s']:.0f}s -> {acc/SPEED:.1f}s",len(P),"pieces thr",round(thr)); tot+=acc/SPEED
print("total",round(tot),f"{int(tot//60)}:{int(tot%60):02d}")
