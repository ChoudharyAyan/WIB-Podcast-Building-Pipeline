import json,sys,os
ex=json.load(open("edit/extra.json")) if os.path.exists("edit/extra.json") else {}
for t in sys.argv[1:]:
    d=json.load(open(f"edit/edl_{t}.json"))["pieces"]; q=json.load(open(f"edit/q_{t}.json")); n=0
    def src(o):
        c=o*1.1
        for a,b,k in d:
            if k<=c<=k+b-a: return a+c-k
    for i,w in enumerate(q):
        if w["w"].lower().strip(".,-") in("uh","um","umm","er","uhm"):
            a,b=src(w["s"]+.01),src(w["e"]-.01); 
            if a and b and .06<b-a<1.6: ex.setdefault(t,[]).append([round(a,2),round(b,2)]); n+=1; print(t,q[i-1]["w"],w["w"],q[i+1]["w"],round(w["e"]-w["s"],2))
json.dump(ex,open("edit/extra.json","w"))
