import subprocess,numpy as np,json,sys
R="__BASE__/__EP__/Raw recordings/"
F={"in":"Intro opening","h1":"Intro for Insta hooks","h2":"Intro 2 for Insta hooks","a2":"Agent 02 - AI Slop Detector","a3":"Agent 03 - Meeting Action Agent","a4":"Agent 04 and Closing"}
X={"in":438,"h1":590,"h2":590,"a3":560,"a4":513}
SPEED=1.2; FPS=30
P=[("hook","h2",20.36,24.44),("hook","h2",25.06,26.66),
("intro","in",13.78,18.12),("intro","in",21.36,23.56),
("bcg","h2",2.86,9.12),
("a1","h1",9.84,12.55),
("a2","h1",21.50,23.80),("a2","h1",24.40,25.22),("a2","h1",32.78,34.72),("a2","h1",35.44,40.46),
("a3","a3",29.88,31.22),("a3","a3",35.46,38.62),("a3","a3",109.40,110.12),("a3","a3",110.62,113.88),("a3","a3",236.02,240.12),
("a4","h1",55.30,58.12),("a4","a3",371.06,373.53),
("close","a4",268.41,271.24),("close","a4",272.84,278.42),("close","a4",298.22,304.46)]
SR=48000
def aud(k,a,b):
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{a:.4f}","-t",f"{b-a:.4f}","-i",R+F[k]+".mp4","-map","0:a:0","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).copy()
out=[]
for sec,k,a,b in P:
    x=aud(k,a,b); h=int(.01*SR); n=len(x)//h
    db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7)
    db=np.convolve(db,np.ones(3)/3,"same"); pk=np.percentile(db,92); sil=db<pk-27
    runs=[];i=0
    while i<n:
        if sil[i]:
            j=i
            while j<n and sil[j]: j+=1
            runs.append((i,j)); i=j
        else: i+=1
    cur=0.0;subs=[];L=n*.01
    for i,j in runs:
        s,e=i*.01,j*.01
        if s<=0.02: cur=max(0,e-.05); continue
        if e>=L-.02: L=min(L,s+.16); continue
        if e-s>.24: subs.append((cur,s+.07)); cur=e-.06
    subs.append((cur,L))
    for s,e in subs:
        # whole frames after speed change so picture and sound never drift
        fr=max(2,round((e-s)/SPEED*FPS)); out.append((sec,k,a+s,a+s+fr*SPEED/FPS,fr))
tf=0;edl=[];au=[]
for sec,k,s,e,fr in out:
    x=aud(k,s,e); m=int(.006*SR); x[:m]*=np.linspace(0,1,m); x[-m:]*=np.linspace(1,0,m)
    want=int(round((e-s)*SR)); x=np.pad(x,(0,max(0,want-len(x))))[:want]; au.append(x)
    edl.append(dict(sec=sec,src=k,a=round(s,3),b=round(e,3),t=round(tf/FPS,3),d=round(fr/FPS,3),fr=fr)); tf+=fr
y=np.concatenate(au)
p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",f"atempo={SPEED}","-c:a","pcm_s24le","voice_raw.wav"],input=y.astype(np.float32).tobytes(),check=True)
json.dump(edl,open("edl.json","w"),indent=1)
print("total",tf/FPS); 
last=None
for q in edl:
    print(q['sec'],q['src'],q['a'],q['b'],'->',q['t'],q['d'])
if len(sys.argv)>1:
    # video: one pass per piece, concat via pipe of raw frames
    enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","yuv420p","-s","1080x1350","-r","30","-i","-","-c:v","libx264","-crf","17","-preset","medium","-g","15","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","face.mp4"],stdin=subprocess.PIPE)
    sz=1080*1350*3//2
    for q in edl:
        x=X[q['src']]
        raw=subprocess.run(["ffmpeg","-v","error","-ss",str(q['a']),"-t",str(q['b']-q['a']+.2),"-i",R+F[q['src']]+".mp4","-vf",f"setpts=(PTS-STARTPTS)/{SPEED},fps=30,crop=864:1080:{x}:0,scale=1080:1350:flags=lanczos,format=yuv420p","-frames:v",str(q['fr']),"-f","rawvideo","-"],capture_output=True).stdout
        k=len(raw)//sz; enc.stdin.write(raw)
        if k<q['fr']: print("short",q,k); enc.stdin.write(raw[-sz:]*(q["fr"]-k))
    enc.stdin.close(); enc.wait()
