import numpy as np,subprocess,sys,os
k,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); R=os.path.expanduser("__REPO__/episodes/__EPID__/raw/")
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",R+k+".mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
h=320;n=len(x)//h;d=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7);mx=np.percentile(d,95)
for i in range(0,n,50): print(f"{a+i*.02:7.2f} "+"".join(" .:-=+*#%@"[int(np.clip((v-mx+40)/4,0,9))] for v in d[i:i+50]))
