import re
from film import UN
import json
t=0; cues=[]; ch=[]; names={"intro":"Intro","over":"Four stages of every agent","a1":"Landscape agent","a2":"AI slop detector","a3":"Meeting action agent","a4":"Staffing agent"}
FX=[(r"\bChaudhry\b","Choudhary"),(r"What I Build\b","What I Built"),(r"steer commiting","steering committee"),(r"Mama Earth","Mamaearth"),(r"AI slope","AI slop"),(r"open opus 5\.5","Opus 5.5"),(r"gpt sol","GPT Sol"),(r"pitch book","PitchBook"),(r"brave API'?s","Brave APIs"),(r"Brave APIs","Brave APIs"),(r"\bG2 atlas","G2, Atlas"),
 (r"\b(ai)\b","AI"),(r"\bi\b","I"),(r"\bi've\b","I've"),(r"\bllm\b","LLM"),(r"\bl([123])\b",r"L\1"),(r"\bppt\b","PPT"),(r"\bpdf\b","PDF"),(r"\bcv\b","CV"),(r"\bhr\b","HR"),(r"\bdm\b","DM"),(r"\bbd\b","BD"),(r"steer call","steerco call"),(r"multi agentic","multi-agentic"),(r"a particular model or AI","a particular model or AI")]
def txt(ws):
    s=" ".join(w["w"].strip() for w in ws); s=re.sub(r"\s+([-.,?!'])(?=\w)",r"\1",s); s=re.sub(r"\s+([.,?!])",r"\1",s)
    for a,b in FX: s=re.sub(a,b,s)
    return s
for u in UN:
    ch.append((t,names[u.k]))
    if u.k=="a4": ch.append((t+next(c["t"] for c in u.f.scenes if c["a"]=="So to wrap"),"Build your own first agent"))
    W_=u.f.w; n=[x["w"].strip().lower().strip(".,'") for x in W_]
    for i in range(len(W_)):
        for a,b in ((("i","build","podcast"),(None,"Built",None)),(("steer","commiting"),("steering","committee")),(("recent","api's"),("Resend","APIs.")),(("forester",),("Forrester,",)),(("mama","earth"),("Mamaearth.",""))):
            if tuple(n[i:i+len(a)])==a:
                for k,x in enumerate(b):
                    if x is not None: W_[i+k]["w"]=x
        if i==0 or (W_[i-1]["w"].strip() or W_[i-2]["w"].strip())[-1:] in ".?!": W_[i]["w"]=W_[i]["w"].strip()[:1].upper()+W_[i]["w"].strip()[1:]
    cur=[]
    def flush():
        global cur
        if cur: cues.append([t+u.sh+cur[0]["s"],t+u.sh+cur[-1]["e"],txt(cur)]); cur=[]
    for w in u.f.w:
        glue=w["w"].strip()[:1] in "-." 
        if cur and not glue and (len(txt(cur))+len(w["w"])>72 or w["s"]-cur[-1]["e"]>.6 or (len(txt(cur))>30 and re.search(r"[.?!]$",cur[-1]["w"].strip()))): flush()
        cur.append(w)
    flush(); t+=u.dur
for a,b in zip(cues,cues[1:]): a[1]=min(a[1]+.25,b[0]-.02)
def ts(x): x=max(x,0); return f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(round(x%1*1000))%1000:03}"
def wrap(s):
    if len(s)<=40: return s
    m=len(s)//2; i=min((k for k,c in enumerate(s) if c==" "),key=lambda k:abs(k-m)); return s[:i]+"\n"+s[i+1:]
open("WIB-__EP__-YouTube.srt","w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{wrap(s)}\n" for i,(a,b,s) in enumerate(cues)))
d="AI agents for management consultants\n\n"+"\n".join(f"{int(a//60)}:{int(a%60):02} {n}" for a,n in ch)+"\n"
open("description.txt","w").write(d); print(d,len(cues)); print("\n".join(s for _,_,s in cues))
