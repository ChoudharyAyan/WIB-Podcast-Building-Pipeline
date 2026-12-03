"""python chunk.py <unit> <chunk no> [html|all]  -> index.html plus base and cutout clips for that piece"""
import sys,os,glob,shutil,subprocess,json
from film import *
SC=os.path.abspath("work/cut"); SEG=os.path.abspath("../shared/seg")
def prep(k,ci,media=True):
    u=next(x for x in UN if x.k==k); A,B=u.chunks()[ci]; cid=f"{k}_{ci}"; c=build(u,A,B,cid); os.makedirs("assets/v",exist_ok=True)
    be=min(B,u.vend); bn=f"v/{cid}_b{round(A*FPS)}_{round(be*FPS)}.mp4"
    if media and not os.path.exists("assets/"+bn): base(u,A,be,"assets/"+bn)
    cuts=[]
    for j,(a,b) in enumerate(sorted(c.cutv)):
        a=max(a,A); b=min(b,be); a=round(a*FPS)/FPS; b=round(b*FPS)/FPS; fa=round((a-A)*FPS); n=round((b-a)*FPS); out=f"v/{cid}_m{fa}_{n}.webm"; cuts.append((out,a,b))
        if media and not os.path.exists("assets/"+out):
            shutil.rmtree(SC,ignore_errors=True); os.makedirs(SC+"/i"); os.makedirs(SC+"/o")
            subprocess.run(["ffmpeg","-v","error","-i","assets/"+bn,"-vf",f"select='between(n,{fa},{fa+n-1})'","-fps_mode","passthrough","-start_number","1",SC+"/i/%04d.png"],check=True)
            subprocess.run([SEG,SC+"/i",SC+"/o"],check=True,stdout=subprocess.DEVNULL); shutil.rmtree(SC+"/i")
            subprocess.run(["ffmpeg","-v","error","-y","-framerate","30","-start_number","1","-i",SC+"/o/%04d.png","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-crf","22","-b:v","0","-row-mt","1","-cpu-used","5","-g","15","assets/"+out],check=True); shutil.rmtree(SC)
    open("index.html","w").write(page(c,(bn,A,be),cuts)); json.dump(sorted(c.sfx,key=lambda x:x[1]),open(f"edit/sfx_{cid}.json","w")); return u,A,B,c
if __name__=="__main__":
    u,A,B,c=prep(sys.argv[1],int(sys.argv[2])); print("ok",A,B,len(c.els),c.cutv)
    print(",".join(str(x) for s in u.f.scenes if s["t"]<B-.01 and s["e"]>A+.01 for x in ([round(max(s["t"],A)-A+(min(s["e"],B)-max(s["t"],A))*q,2) for q in ((.9,) if s["e"]-s["t"]<7 else (.45,.93))])))
    if 0: print(",".join(str(round(max(s["t"],A)-A+max(.3,(min(s["e"],B)-max(s["t"],A))*.86),2)) for s in u.f.scenes if s["t"]<B-.01 and s["e"]>A+.01))
