import mlx_whisper,os,subprocess,numpy as np
R="__BASE__/__EP__/Raw recordings/"
F={"in":"Intro opening","h1":"Intro for Insta hooks","h2":"Intro 2 for Insta hooks","a2":"Agent 02 - AI Slop Detector","a3":"Agent 03 - Meeting Action Agent","a4":"Agent 04 and Closing"}
C=[("h2",2,10),("h2",19.5,31.5),("in",13.3,27.5),("h1",3,9),("h1",9.4,21),("h1",21,32.2),("h1",32.4,44.2),("a2",223,252),("a2",319,349),("a3",18,50),("a3",62,98.5),("a3",109,127),("a3",217,245),("a3",363,390),("a4",115,138),("a4",200,232),("a4",240,261),("a4",260,279),("a4",279,322)]
for k,a,b in C:
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",R+F[k]+".mp4","-map","0:a:0","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32)
    r=mlx_whisper.transcribe(x,path_or_hf_repo=next((p for p in [os.path.expanduser("~/.cache/whisper-turbo-mlx")] if os.path.exists(p)),"mlx-community/whisper-large-v3-turbo"),word_timestamps=True,language="en",initial_prompt="Um, uh, so, I- I mean, uh, like, you know, the the agent, umm.",condition_on_previous_text=False)
    print(f"\n[{k} {a}-{b}]",' '.join(f"{w['word'].strip()}{'?' if w['probability']<.45 else ''}@{w['start']+a:.2f}" for s in r['segments'] for w in s['words']),flush=True)
