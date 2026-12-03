import mlx_whisper,os,json
r=mlx_whisper.transcribe("assets/voice_raw.wav",path_or_hf_repo=next((p for p in [os.path.expanduser("~/.cache/whisper-turbo-mlx")] if os.path.exists(p)),"mlx-community/whisper-large-v3-turbo"),language="en",word_timestamps=True,condition_on_previous_text=False,initial_prompt="Um, uh, so, uh, I- I mean, umm, like, er, the, the thing is, uh, L1, L2, L3, AI slop.")
w=[[x["word"].strip(),round(float(x["start"]),2),round(float(x["end"]),2)] for s in r["segments"] for x in s["words"]]
json.dump(w,open("work/words.json","w")); print(" ".join(f"{a}|{b}" for a,b,c in w))
