import numpy as np, subprocess, glob
from film import *
def fr(p,t,n=1): 
    r=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(t,0):.4f}","-i",p,"-frames:v",str(n),"-vf","scale=320:180,format=gray","-f","rawvideo","-"],capture_output=True).stdout; return np.frombuffer(r,np.uint8).reshape(-1,180,320).astype(float)
for u,i,t in ((UN[0],0,9.0),(UN[3],2,200.0),(UN[4],2,240.0),(UN[5],2,205.0),(UN[5],2,222.0)):
    A,B=u.chunks()[i]; b=glob.glob(f"assets/v/{u.k}_{i}_b*.mp4")[0]; n=round(t*30); x=fr(b,n/30-A-.001+.002)[0]; s=round(u.src(n/30)*30); y=fr(RAW+u.take+".mp4",(s-6)/30+.002,13); d=[round(np.abs(x-z).mean(),2) for z in y]; print(u.k,t,"best offset frames",int(np.argmin(d))-6,min(d))
