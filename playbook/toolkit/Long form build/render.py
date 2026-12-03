"""render every piece; finished pieces are skipped. Optional args: piece ids to (re)do"""
import sys,os,subprocess,shutil,time,glob,json
from chunk import prep
from film import UN
import tempfile; C=tempfile.gettempdir()+f"/hyperframes-extract-cache-{os.getuid()}"; os.makedirs(C,exist_ok=True); os.makedirs("pieces",exist_ok=True)
only=sys.argv[1:]
for u in UN:
    for i,(A,B) in enumerate(u.chunks()):
        cid=f"{u.k}_{i}"; out=f"pieces/p_{cid}.mp4"
        if only and cid not in only: continue
        cnt=lambda p:int(subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(","))
        if os.path.exists(out) and not only and cnt(out)==round((B-A)*30): continue
        t=time.time(); old=set(os.listdir(C)); prep(u.k,i); tmp=f"pieces/tmp_{cid}.mp4"
        if os.path.exists(tmp): os.remove(tmp)
        r=subprocess.run(["npx","--yes","hyperframes@0.10.9","render","-q","delivery","-o",tmp],capture_output=True,text=True)
        if r.returncode or not os.path.exists(tmp): print(cid,"FAILED",r.stdout[-800:],r.stderr[-800:],flush=True); sys.exit(1)
        n=int(subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",tmp],capture_output=True,text=True).stdout.strip().strip(",")); want=round((B-A)*30)
        os.replace(tmp,out); print(cid,"frames",n,"want",want,"MB",os.path.getsize(out)//10**6,"sec",round(time.time()-t),"free GB",round(shutil.disk_usage(".").free/1e9,1),flush=True)
        ps=subprocess.run(["ps","-axo","command"],capture_output=True,text=True).stdout; others=str(sum("hyperframes" in l and " render " in l for l in ps.splitlines()))
        if others=="0":
            for d in set(os.listdir(C))-old: shutil.rmtree(os.path.join(C,d))
print("all done",flush=True)
