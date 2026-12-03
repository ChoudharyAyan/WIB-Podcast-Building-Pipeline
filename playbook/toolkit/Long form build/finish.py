import subprocess,os,sys
from film import UN
L=[]
for u in UN:
    for i,(A,B) in enumerate(u.chunks()):
        p=f"pieces/p_{u.k}_{i}.mp4"; n=int(subprocess.run(["ffprobe","-v","error","-select_streams","v","-count_packets","-show_entries","stream=nb_read_packets","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(","))
        assert n==round((B-A)*30),(p,n,(B-A)*30); L.append(p)
open("pieces.txt","w").write("".join(f"file '{p}'\n" for p in L))
out="renders/WIB-__EP__-YouTube.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","pieces.txt","-i","assets/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-ar","48000","-movflags","+faststart","-shortest",out],check=True)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,nb_frames,duration,bit_rate,color_space:format=size,duration","-of","compact",out],capture_output=True,text=True).stdout)
