"""Cuts Ayan's lines at 1x: shortens long pauses only, never changes the speed. Writes work/edl.json, work/words.json, assets/voice_raw.wav; 'video' also writes assets/face.mp4"""
import numpy as np,subprocess,json,sys,os
R=os.path.expanduser("__REPO__/episodes/__EPID__/raw/"); W={t:json.load(open(f"../../Long form build/edit/w_{t}.json")) for t in("a1","a2","a3")}
SR=48000; FPS=30; X={"a1":500,"a2":500,"a3":500}
# section, take, first word, last word, optional manual start/end seconds, max pause
P=json.load(open("work/picks.json"))
def aud(k,a,b):
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{a:.4f}","-t",f"{b-a:.4f}","-i",R+k+".mp4","-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).copy()
def rms(x,h=480):
    n=len(x)//h; d=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7); return np.convolve(d,np.ones(3)/3,"same")
out=[]
for p in P:
    k=p["k"]; a,b=p["s"],p["e"]
    d=rms(aud(k,a,b)); sil=d<np.percentile(d,92)-27; n=len(d); cur=0.; L=n*.01; i=0; subs=[]; mx=p.get("pause",.30)
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            s,e=i*.01,j*.01
            if s<=.02: cur=max(0,e-.06)
            elif e>=L-.02: L=min(L,s+.18)
            elif e-s>mx+.04: subs.append((cur,s+mx*.55)); cur=e-mx*.45
            i=j
        else: i+=1
    subs.append((cur,L))
    for c in p.get("cut",[]):  # source-second holes
        ns=[]
        for s,e in subs:
            c0,c1=c[0]-a,c[1]-a
            if c1<=s or c0>=e: ns.append((s,e)); continue
            if c0>s+.03: ns.append((s,c0))
            if c1<e-.03: ns.append((c1,e))
        subs=ns
    for q,(s,e) in enumerate(subs):
        fr=max(2,round((e-s)*FPS)); out.append((p["sec"],k,a+s,a+s+fr/FPS,fr))
    if p.get("hold"): out.append((p["sec"]+"_hold",k,None,None,round(p["hold"]*FPS)))
tf=0; edl=[]; au=[]; words=[]
for sec,k,s,e,fr in out:
    if s is None: au.append(np.zeros(fr*SR//FPS,np.float32)); edl.append(dict(sec=sec,src=None,t=round(tf/FPS,3),d=round(fr/FPS,3),fr=fr)); tf+=fr; continue
    w=fr*SR//FPS; x=aud(k,s,e+.05)[:w]; x=np.pad(x,(0,w-len(x))); m=int(.008*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m); au.append(x)
    edl.append(dict(sec=sec,src=k,a=round(s,3),b=round(e,3),t=round(tf/FPS,3),d=round(fr/FPS,3),fr=fr)); tf+=fr
y=np.concatenate(au); subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-c:a","pcm_s24le","assets/voice_raw.wav"],input=y.tobytes(),check=True)
json.dump(edl,open("work/edl.json","w"),indent=1); print("total",round(tf/FPS,2))
last=None
for q in edl: print(q)
if len(sys.argv)>1:
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","yuv420p","-s","1080x1350","-r","30","-i","-","-c:v","libx264","-crf","17","-preset","medium","-g","15","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","assets/face.mp4"],stdin=subprocess.PIPE); sz=1080*1350*3//2; prev=None
    for q in edl:
        raw=b""
        if q["src"]: raw=subprocess.run(["ffmpeg","-v","error","-ss",str(q['a']),"-t",str(q['b']-q['a']+.2),"-i",R+q['src']+".mp4","-vf",f"fps=30,crop=864:1080:{X[q['src']]}:0,scale=1080:1350:flags=lanczos,format=yuv420p","-frames:v",str(q['fr']),"-f","rawvideo","-"],capture_output=True).stdout
        k=len(raw)//sz; 
        if k: prev=raw[-sz:]
        enc.stdin.write(raw+prev*(q["fr"]-k))
    enc.stdin.close(); enc.wait()
