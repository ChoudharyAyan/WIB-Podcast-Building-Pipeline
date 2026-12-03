import mlx_whisper,os,json,sys
R=os.path.expanduser("__REPO__/episodes/__EPID__/edit/audio/")
for t in ("intro","a1","a2","a3","a4"):
    r=mlx_whisper.transcribe(R+t+"-host.wav",path_or_hf_repo=next((p for p in [os.path.expanduser("~/.cache/whisper-turbo-mlx")] if os.path.exists(p)),"mlx-community/whisper-large-v3-turbo"),language="en",word_timestamps=True,condition_on_previous_text=False,
      initial_prompt="Um, uh, so, uh, I- I mean, umm, like, er, the, the thing is, uh, right, uh, yeah.")
    w=[dict(w=x["word"].strip(),s=round(float(x["start"]),2),e=round(float(x["end"]),2),p=round(float(x["probability"]),2)) for s in r["segments"] for x in s["words"]]
    json.dump(w,open(f"edit/w_{t}.json","w")); print(t,len(w),sum(x["w"].lower().strip(".,-") in("uh","um","umm","er","ah","uhm") for x in w),flush=True)
