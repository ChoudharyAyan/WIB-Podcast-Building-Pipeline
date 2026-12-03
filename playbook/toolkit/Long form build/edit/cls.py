# what the raw shows over time: face / page (browser crop, black left edge) / desk (whole desktop)
import subprocess,numpy as np,os,json
R=os.path.expanduser("__REPO__/episodes/__EPID__/raw/"); out={}
for t in("intro","a1","a2","a3","a4"):
    b=subprocess.run(["ffmpeg","-v","error","-i",R+t+".mp4","-vf","fps=15,scale=192:108","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,108,192,3).astype(int)
    wall=a[:,30:60,150:158].mean((1,2,3)); left=a[:,40:100,0:7].mean((1,2,3)); dock=a[:,101:106,40:150].std((1,2,3)); top=a[:,0:2,60:130].mean((1,2))
    blue=top[:,2]-top[:,0]
    L=["face" if left[i]>60 and wall[i]>90 else ("desk" if blue[i]>15 else "page") for i in range(len(a))]
    runs=[]; 
    for i,c in enumerate(L):
        if not runs or runs[-1][2]!=c: runs.append([i/15,i/15,c])
        runs[-1][1]=(i+1)/15
    out[t]=runs; print(t,[(round(x,2),round(y,2),c) for x,y,c in runs])
json.dump(out,open("edit/cls.json","w"))
