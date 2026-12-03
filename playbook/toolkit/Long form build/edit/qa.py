import mlx_whisper,os,sys,json
from scipy.io import wavfile
for t in sys.argv[1:]:
    r=mlx_whisper.transcribe(f"edit/v_{t}.wav",path_or_hf_repo=next((p for p in [os.path.expanduser("~/.cache/whisper-turbo-mlx")] if os.path.exists(p)),"mlx-community/whisper-large-v3-turbo"),language="en",word_timestamps=True,condition_on_previous_text=False,initial_prompt="Um, uh, so, uh, I- I mean, umm, like, er, the, the thing is, uh, right, uh, yeah.")
    w=[dict(w=x["word"].strip(),s=float(x["start"]),e=float(x["end"])) for s in r["segments"] for x in s["words"]]; json.dump(w,open(f"edit/q_{t}.json","w"))
    print("\n==",t); 
    for i in range(0,len(w),20): print(f"{w[i]['s']:.0f}:"," ".join(x["w"] for x in w[i:i+20]))
