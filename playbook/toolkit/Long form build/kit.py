"""Scene kit for the Ep03 YouTube video (1920x1080). story.py says what happens on which words; this draws it."""
import json, re, html as H
r3=lambda x: round(x,3)
AC={"intro":"#D4FF3A","over":"#D4FF3A","a1":"#D4FF3A","a2":"#FF6B3D","a3":"#6FC3FF","a4":"#C3A6FF"}
CROP=(94,106,1732,974)           # the browser page inside the raw screen recording
def norm(s): return re.sub(r"[^a-z0-9]","",s.lower())
def fmt(s):
    for k,c in (("v","v"),("s","s"),("i","ser"),("d","dm")): s=s.replace(f"<{k}>",f'<span class="{c}">').replace(f"</{k}>","</span>")
    return s
class Film:
    def __init__(s,words,shift,cls,dur):
        s.w=words; s.n=[norm(x["w"]) for x in words]; s.shift=shift; s.cls=cls; s.dur=dur
        s.cur=0; s.scenes=[]; s.cuts=[]
    def find(s,phrase,i0,i1=None):
        p=[norm(x) for x in phrase.split() if norm(x)]; i1=len(s.n) if i1 is None else i1
        for i in range(i0,max(i0,i1-len(p)+1)):
            if all(s.n[i+k].startswith(p[k]) if k==len(p)-1 else s.n[i+k]==p[k] for k in range(len(p))): return i
        return None
    def S(s,anchor,view,*els,**kw):
        i=s.find(anchor,s.cur)
        if i is None: raise SystemExit(f"anchor not found: {anchor!r} after {' '.join(x['w'] for x in s.w[s.cur:s.cur+12])!r}")
        s.cur=i+1; s.scenes.append(dict(i=i,t=s.w[i]["s"]+s.shift-.06,view=view,els=els,kw=kw,a=anchor))
    def close(s):
        for k,c in enumerate(s.scenes):
            n=s.scenes[k+1] if k+1<len(s.scenes) else None
            c["e"]=n["t"] if n else s.dur; c["j"]=n["i"] if n else len(s.w)
        s.scenes[0]["t"]=s.scenes[0]["t"] if s.shift else 0.0
class Comp:
    """one HyperFrames page covering [A,B) of a chapter"""
    def __init__(s,film,A,B,accent): s.f=film; s.A=A; s.B=B; s.ac=accent; s.els=[]; s.beh=[]; s.js=[]; s.sfx=[]; s.n=0; s.vids=[]; s.cutv=[]
    def id(s,p="e"): s.n+=1; return f"{p}{s.n}"
    def add(s,id,a,b,h,cls="",style="",tr=4,beh=False):
        a=max(a-s.A,0); b=min(b-s.A,s.B-s.A)
        (s.beh if beh else s.els).append(f'<div id="{id}" class="clip {cls}" style="{style}" data-start="{r3(a)}" data-duration="{r3(b-a)}" data-track-index="{tr}"><div class="in">{h}</div></div>')
    def ft(s,sel,f,t,at): s.js.append(f'tl.fromTo("{sel}",{{{f}}},{{{t}}},{r3(max(at-s.A,0))});')
    def to(s,sel,t,at): s.js.append(f'tl.to("{sel}",{{{t}}},{r3(max(at-s.A,0))});')
    def set(s,sel,t,at): s.js.append(f'tl.set("{sel}",{{{t}}},{r3(max(at-s.A,0))});')
    def out(s,id,b,d=.14): s.to(f"#{id} .in",f'opacity:0,duration:{d},ease:"power2.in"',b-d-.01)
    def s_(s,n,t): s.sfx.append([n,r3(t)])
# ---- when does this element's word get said
def when(c,sc,text,prev,step=.24):
    if "@" in text: text,a=text.split("@",1)
    else: a=re.sub(r"<[^>]+>","",text)
    if a.startswith("+"): return text,prev+float(a)
    f=c.f; ps=a.split(); 
    for m in range(len(ps),0,-1):
        i=f.find(" ".join(ps[:m]),sc["i"],min(sc["j"]+1,len(f.n)))
        if i is not None:
            t=f.w[i]["s"]+f.shift-.05
            if t>=prev-.01: return text,t
    return text,max(prev+step,sc["t"]+.15)
def items(c,sc,txts,step=.24):
    o=[]; p=sc["t"]-.2
    for k,x in enumerate(txts): t,p=when(c,sc,x,p,step); p=min(p,sc["t"]+1.1) if not k else p; p=min(p,sc["e"]-(1.0 if sc["e"]-sc["t"]>2.6 else .45)); o.append((t,max(p,sc["t"]+.12)))
    return o
# ---- elements: each returns f(c,sc)
POS={"L":("left:100px;width:820px;text-align:left",540,.5),"R":("left:1345px;width:530px;text-align:left",0,0),"U":("left:60px;width:1800px;text-align:center",978,.5),
     "B":("left:60px;width:1800px;text-align:center",925,.5),"C":("left:110px;width:1700px;text-align:center",540,.5),"T":("left:110px;width:1700px;text-align:center",245,.5),"LR":("left:1010px;width:820px;text-align:left",540,.5)}
def W(txt,pos="U",size=None,y=None,until=None):
    def f(c,sc):
        st,yy,an=POS[pos]; st=st.replace("1345","60") if sc["view"]=="PSL" else st; Y=y if y is not None else (yy if pos!="R" else 170); sz=size or {"L":118,"R":74,"U":90,"B":84,"C":156,"T":104,"LR":118}[pos]
        id=c.id("w"); toks=[]; 
        for li,line in enumerate(txt.split("/")) if "</" not in txt else enumerate(re.split(r"(?<!<)/",txt)):
            for tk in line.split("|"): 
                if tk.strip(): toks.append((li,tk.strip()))
        it=items(c,sc,[t for _,t in toks]); h=""; last=0
        if pos in "UB":      # on one line the words must not leave a hole waiting for the next one
            for k in range(len(it)-2,-1,-1): it[k]=(it[k][0],max(it[k][1],it[k+1][1]-.45))
            d=max(0,it[0][1]-(sc["t"]+.9)); it=[(x,max(sc["t"]+.12,y-d)) for x,y in it]
        else:
            for k in range(1,len(it)): it[k]=(it[k][0],min(it[k][1],it[k-1][1]+1.3))
        for k,((li,_),(t,at)) in enumerate(zip(toks,it)):
            if li!=last: h+="<br>"; last=li
            h+=f'<span class="w" id="{id}_{k}">{fmt(t)}</span> '
            c.ft(f"#{id}_{k}",'opacity:0,y:46,scale:0.82,rotation:-2','opacity:1,y:0,scale:1,rotation:0,duration:0.26,ease:"back.out(1.8)"',at)
        tf="transform:translateY(-50%)" if an else ""
        c.add(id,sc["t"],sc["e"],f'<div class="wr">{h}</div>',"words "+("shade" if pos=="U" else ""),f"{st};top:{Y}px;font-size:{sz}px;{tf}",5); c.out(id,sc["e"])
        c.s_("pop",it[-1][1])
        if pos=="U": c.ft(f"#{id} .wr",'opacity:0','opacity:1,duration:0.12',it[0][1]-.06)
    return f
def BEH(txt,size=250,y=118):
    def f(c,sc):
        t,at=when(c,sc,txt,sc["t"]-.2); at=max(min(at,sc["e"]-1.7),sc["t"]+.05); id=c.id("b"); e=min(sc["e"],at+3.6)
        c.add(id,at,e,fmt(t),"behind",f"top:{y}px;font-size:{size}px",11,beh=True)
        if at>.05: c.ft(f"#{id} .in",'opacity:0,scale:1.3','opacity:1,scale:1,duration:0.32,ease:"expo.out"',at); c.s_("thud",at+.03)
        c.out(id,e,.12); c.to("#dim",'opacity:0.6,duration:0.25',at-.05); c.to("#dim",'opacity:0,duration:0.2',e-.2); c.to(".pill .in",'opacity:0,duration:0.15',at-.1); c.to(".pill .in",'opacity:1,duration:0.2',e); c.cutv.append((r3(at-.1 if at>.2 else at),r3(e)))
    return f
def LIST(items_,kind="tick",pos="R",y=None,size=None):
    def f(c,sc):
        it=items(c,sc,items_); id=c.id("l"); h=""
        ic={"tick":'<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',"cross":'<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'}
        for k,(t,at) in enumerate(it):
            h+=f'<div class="li {kind}" id="{id}_{k}"><span class="ic">{ic.get(kind,str(k+1))}</span><span>{fmt(t)}</span></div>'
            c.ft(f"#{id}_{k}",'opacity:0,x:90','opacity:1,x:0,duration:0.35,ease:"power4.out"',at); c.s_("tick" if kind=="cross" else "pop",at)
        x,w,sz={"R":(1345,530,44),"L":(100,830,60),"LR":(1010,830,60),"C":(360,1200,64)}[pos]; x=60 if pos=="R" and sc["view"]=="PSL" else x; Y=y if y is not None else 540
        tf="" if pos=="R" else "transform:translateY(-50%)"
        c.add(id,sc["t"],sc["e"],h,"list",f"left:{x}px;width:{w}px;top:{225 if pos=='R' and y is None else Y}px;font-size:{size or sz}px;{tf}",5); c.out(id,sc["e"])
    return f
def IMG(src,x,y,w,hl=None,at=None,scan=False):
    def f(c,sc):
        id=c.id("k"); t=sc["t"] if at is None else when(c,sc,"x@"+at,sc["t"])[1]
        h=f'<img src="assets/ui/{src}.png" alt="">'
        for k,(a,b,ww,hh) in enumerate(hl or []):
            h+=f'<div class="hl" id="{id}h{k}" style="left:{a}%;top:{b}%;width:{ww}%;height:{hh}%"></div>'; c.ft(f"#{id}h{k}",'scaleX:0','scaleX:1,duration:0.35,ease:"power2.out"',t+.8+k*.3); c.s_("tick",t+.8+k*.3)
        if scan: h+=f'<div class="scan" id="{id}s"></div>'; c.ft(f"#{id}s",'top:"0%",opacity:1','top:"100%",duration:1.3,ease:"power1.inOut"',t+.35); c.to(f"#{id}s",'opacity:0,duration:0.1',t+1.6)
        c.add(id,t,sc["e"],h,"card",f"left:{x}px;top:{y}px;width:{w}px",4); c.ft(f"#{id} .in",'opacity:0,y:130,rotationX:12,scale:0.92','opacity:1,y:0,rotationX:0,scale:1,duration:0.5,ease:"power4.out"',t); c.out(id,sc["e"])
        c.s_("whoosh",t+.05)
    return f
def STAT(num,label,pos="L",suffix=""):
    def f(c,sc):
        id=c.id("s"); t,at=when(c,sc,"x@"+label.split("@")[1],sc["t"]) if "@" in label else ("",sc["t"]+.1)
        st,_,_=POS[pos]; c.add(id,sc["t"],sc["e"],f'<div class="sn" id="{id}n">{num}</div><div class="sl">{fmt(label.split("@")[0])}</div>',"stat",st+";top:540px;transform:translateY(-50%)",5)
        c.ft(f"#{id}n",'opacity:0,scale:1.5','opacity:1,scale:1,duration:0.35,ease:"expo.out"',sc["t"]+.08); c.s_("thud",sc["t"]+.1)
        c.ft(f"#{id} .sl",'opacity:0,y:40','opacity:1,y:0,duration:0.35,ease:"power3.out"',at); c.out(id,sc["e"])
    return f
def CHIPS(txts,y=860,size=56,logos=False):
    def f(c,sc):
        it=items(c,sc,txts); id=c.id("c"); h=""
        for k,(t,at) in enumerate(it):
            h+=f'<span class="ch" id="{id}_{k}">{fmt(t)}</span>'; c.ft(f"#{id}_{k}",f'opacity:0,y:90,rotation:{(-6,5)[k%2]},scale:0.7','opacity:1,y:0,rotation:0,scale:1,duration:0.36,ease:"back.out(1.7)"',at); c.s_("pop",at)
        c.add(id,sc["t"],sc["e"],h,"chips",f"left:60px;width:1800px;top:{y}px;font-size:{size}px;transform:translateY(-50%)",5); c.out(id,sc["e"])
    return f
def DOCS(ds,y=610,head=None):
    COL={"P":"#c43e1c","X":"#107c41","W":"#185abd","@":"#5f4bd8","D":"#6b2d3e"}
    def f(c,sc):
        it=items(c,sc,[d[1] for d in ds],.35); id=c.id("d"); h=""
        for k,((ic,_),(t,at)) in enumerate(zip(ds,it)):
            h+=f'<div class="doc" id="{id}_{k}"><b style="background:{COL[ic]}">{ic}</b><i></i><i></i><i class="sh"></i><span>{fmt(t)}</span></div>'
            c.ft(f"#{id}_{k}",f'opacity:0,y:400,rotation:{(-12,8,14)[k%3]}',f'opacity:1,y:0,rotation:{(-2,0,2)[k%3]},duration:0.5,ease:"back.out(1.3)"',at); c.s_("whoosh",at+.1); c.s_("pop",at+.22)
        c.add(id,sc["t"],sc["e"],h,"docs",f"top:{y}px",5); c.out(id,sc["e"])
    return f
def CMP(a,b,la="",lb="",bad=None):
    """two contrast cards; bad = index of the one that gets crossed out"""
    def f(c,sc):
        it=items(c,sc,[a,b],.6); it[1]=(it[1][0],min(it[1][1],max(it[0][1]+1.8,sc["e"]-2.6))); id=c.id("q"); h=""
        for k,((t,at),l) in enumerate(zip(it,(la,lb))):
            h+=f'<div class="cq {"bad" if bad==k or (bad is None and k==0) else "good"}" id="{id}_{k}"><em>{l}</em><span><mark id="{id}u{k}">{fmt(t)}</mark></span></div>'
            c.ft(f"#{id}_{k}",f'opacity:0,x:{(-400,400)[k]},rotation:{(-8,8)[k]}',f'opacity:1,x:0,rotation:{(-1.5,1.5)[k]},duration:0.5,ease:"power4.out"',at); c.s_("whoosh",at+.1)
            if bad==k: c.ft(f"#{id}u{k}",'backgroundSize:"0% 14px"','backgroundSize:"100% 14px",duration:0.4,ease:"power2.out"',min(at+1.0,sc["e"]-.5)); c.s_("tick",min(at+1.0,sc["e"]-.5))
        c.add(id,sc["t"],sc["e"],h,"cmp","",5); c.out(id,sc["e"])
    return f
def FLOW(ns,join="arrow",y=540,hot=None):
    def f(c,sc):
        it=items(c,sc,ns,.5); id=c.id("f"); h=""
        for k,(t,at) in enumerate(it):
            if k:
                j=join if isinstance(join,str) else join[k-1]
                h+=f'<div class="ar" id="{id}a{k}">'+({"arrow":'<svg viewBox="0 0 90 40"><path d="M4 20h72M60 5l18 15-18 15"/></svg>',"plus":"+","eq":"="}[j])+'</div>'; c.ft(f"#{id}a{k}",'opacity:0,scale:0.3','opacity:1,scale:1,duration:0.3,ease:"back.out(2)"',at-.12)
            h+=f'<div class="nd {"hot" if hot==k else ""}" id="{id}_{k}">{fmt(t)}</div>'; c.ft(f"#{id}_{k}",'opacity:0,y:120,scale:0.8','opacity:1,y:0,scale:1,duration:0.42,ease:"back.out(1.5)"',at); c.s_("pop",at)
        c.add(id,sc["t"],sc["e"],h,"flow",f"top:{y}px",5); c.out(id,sc["e"])
    return f
def PIPE(ts,big=True):
    """the four stages plus you; ts = anchor for each stage"""
    N=[("Ingestion","Get the data"),("Processing","Clean and extract"),("Intelligence","Where the LLM sits"),("Delivery","The output"),("You","Review everything")]
    def f(c,sc):
        it=items(c,sc,["x@"+t for t in ts],.6); id=c.id("p"); h=""
        for k,(n,d) in enumerate(N[:len(ts)]):
            at=it[k][1]; h+=f'<div class="st {"you" if k==4 else ""}" id="{id}_{k}"><em>{k+1}</em><b>{n}</b>'+(f'<span>{d}</span>' if big else "")+'</div>'
            if big: c.ft(f"#{id}_{k}",'opacity:0,y:260,rotation:6','opacity:1,y:0,rotation:0,duration:0.5,ease:"back.out(1.4)"',at)
            else:
                c.ft(f"#{id}_{k}",'opacity:0.28','opacity:1,duration:0.2',at)
            c.ft(f"#{id}_{k} em",'scale:1','scale:1.35,duration:0.18,yoyo:true,repeat:1',at+.2); c.s_("whoosh" if big else "pop",at+.05)
        if big:
            h+=f'<div class="ln" id="{id}l"></div>'; c.ft(f"#{id}l",'scaleX:0',f'scaleX:1,duration:{r3(max(1,it[-1][1]-it[0][1]))},ease:"none"',it[0][1]+.3)
        c.add(id,sc["t"],sc["e"],h,"pipe "+("big" if big else "small"),"",5); c.out(id,sc["e"])
    return f
def LEVELS(rows):
    def f(c,sc):
        it=items(c,sc,[r[1] for r in rows],.8); id=c.id("v"); h=""
        for k,((l,_,d),(t,at)) in enumerate(zip(rows,it)):
            h+=f'<div class="lv n{k}" id="{id}_{k}"><b>{l}</b><span>{fmt(t)}</span><em>{d}</em></div>'; c.ft(f"#{id}_{k}",'opacity:0,x:-700','opacity:1,x:0,duration:0.5,ease:"power4.out"',at); c.s_("whoosh",at+.1)
            if k: c.to(f"#{id}_{k-1}",'opacity:0.45,duration:0.3',at)
        for k in range(len(rows)): c.to(f"#{id}_{k}",'opacity:1,duration:0.2',sc["e"]-.75)
        c.add(id,sc["t"],sc["e"],h,"lvs","",5); c.out(id,sc["e"])
    return f
def ROWS(txts,flip=None):
    """manual steps; when flip (anchor) is said they get ticked"""
    def f(c,sc):
        it=items(c,sc,txts,.5); id=c.id("r"); h=""; fl=when(c,sc,"x@"+flip,sc["t"])[1] if flip else None
        for k,(t,at) in enumerate(it):
            h+=f'<div class="row" id="{id}_{k}"><span class="ck" id="{id}c{k}"><svg viewBox="0 0 24 24" id="{id}v{k}"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span><span class="rt">{fmt(t)}</span><span class="tag" id="{id}t{k}">by hand</span></div>'
            if not sc["kw"].get("held"): c.ft(f"#{id}_{k}",'opacity:0,x:200','opacity:1,x:0,duration:0.4,ease:"power4.out"',at); c.s_("tick",at)
            c.ft(f"#{id}v{k}",'opacity:0,scale:0',f'opacity:{1 if fl else 0},scale:1,duration:0.2,ease:"back.out(2)"',(fl or sc["e"]-.3)+k*.25)
            if fl: c.to(f"#{id}c{k}",'backgroundColor:"#D4FF3A",duration:0.15',fl+k*.25); c.to(f"#{id}t{k}",'opacity:0,duration:0.15',fl+k*.25); c.s_("pop",fl+k*.25)
        c.add(id,sc["t"],sc["e"],h,"rows",f"top:{sc['kw'].get('ry',330)}px",5); c.out(id,sc["e"])
    return f
def STAMPS(txts,x=1180,y=330):
    def f(c,sc):
        it=items(c,sc,txts,.6); id=c.id("x"); h=""
        for k,(t,at) in enumerate(it):
            h+=f'<div class="stamp" id="{id}_{k}"><span>{t}</span></div>'; c.ft(f"#{id}_{k}",'opacity:0,scale:1.8,rotation:-8',f'opacity:1,scale:1,rotation:{(-3,2)[k%2]},duration:0.24,ease:"power4.in"',at); c.s_("thud",at+.22)
        c.add(id,sc["t"],sc["e"],h,"stamps",f"left:{x}px;top:{y}px",6); c.out(id,sc["e"])
    return f
def NAME():
    def f(c,sc):
        t0=sc["t"]; id=c.id("n"); a=when(c,sc,"x@strategy consultant",t0)[1]; b=when(c,sc,"x@AI product",t0)[1]
        c.add(id,t0,sc["e"],f'<div class="nn">Ayan Choudhary</div><div class="nr" id="{id}a"><em>Past</em><span>Strategy consultant</span></div><div class="nr" id="{id}b"><em class="s2">Current</em><span><mark>AI product manager</mark></span></div>',"name","",5)
        c.ft(f"#{id} .in",'opacity:0,x:-300,rotation:-4','opacity:1,x:0,rotation:0,duration:0.5,ease:"back.out(1.3)"',t0+.15); c.ft(f"#{id}a",'opacity:0,x:-40','opacity:1,x:0,duration:0.3',a); c.ft(f"#{id}b",'opacity:0,x:-40','opacity:1,x:0,duration:0.3',b)
        c.ft(f"#{id} mark",'backgroundSize:"0% 100%"','backgroundSize:"100% 100%",duration:0.45',b+.2); c.s_("whoosh",t0+.2); c.s_("pop",a); c.s_("pop",b); c.out(id,sc["e"])
    return f
def POSTER(ring=None):
    def f(c,sc):
        id=c.id("o"); t=sc["t"]; rg=min(when(c,sc,"x@"+ring,t)[1],sc["e"]-2.1)
        c.add(id,t,sc["e"],f'<div class="pz" id="{id}z"><img src="assets/poster.png" alt=""><div class="ring" id="{id}r"></div></div><div class="pt" id="{id}t"><img src="assets/brand/wib-wordmark-paper.png" alt=""><b>Episode 03</b><span>For <i>management</i></span><u>Consultants</u></div>',"poster","",6)
        c.ft(f"#{id}z",'opacity:0,y:900,rotation:14','opacity:1,y:0,rotation:3,duration:0.6,ease:"power4.out"',t+.02); c.to(f"#{id}z",'rotation:1,scale:1.04,duration:3.5,ease:"none"',t+.65); c.s_("whoosh",t+.1); c.s_("thud",t+.45)
        c.ft(f"#{id}t>img",'opacity:0,y:40','opacity:1,y:0,duration:0.4',t+.35); c.ft(f"#{id}t>b",'opacity:0,y:40','opacity:1,y:0,duration:0.4',t+.5)
        c.ft(f"#{id}t>span",'opacity:0,y:60','opacity:1,y:0,duration:0.4,ease:"power4.out"',rg); c.ft(f"#{id}t>u",'opacity:0,scale:1.5,rotation:-8','opacity:1,scale:1,rotation:-2,duration:0.35,ease:"power4.out"',rg+.35); c.s_("thud",rg+.4)
        c.ft(f"#{id}r",'clipPath:"inset(0 100% 0 0)"','clipPath:"inset(0 0% 0 0)",duration:0.5',rg+.3); c.out(id,sc["e"])
    return f
def TILES(anch=None,hy=None):
    T=[("01","Landscape","l_desk"),("02","AI slop","s_audit"),("03","Meeting action","m_call"),("04","Staffing","st_people")]
    def f(c,sc):
        id=c.id("g"); h=""; it=items(c,sc,["x@"+a for a in anch],.2) if anch else [("",sc["t"]+.15+k*.16) for k in range(4)]
        for k,((n,nm,im),(_,at)) in enumerate(zip(T,it)):
            h+=f'<div class="tile" id="{id}_{k}"><div class="ti" style="background-image:url(assets/ui/{im}.png)"></div><div class="tn"><b>{n}</b>{nm}</div></div>'
            c.ft(f"#{id}_{k}",f'opacity:0,y:{(500,-500)[k%2]},rotation:{(-12,10)[k%2]}','opacity:1,y:0,rotation:0,duration:0.5,ease:"power4.out"',at); c.s_("whoosh",at+.1); c.s_("pop",at+.3)
        c.add(id,sc["t"],sc["e"],h,"tiles",f"top:{hy or 480}px",4); c.out(id,sc["e"])
    return f
def OWN():
    def f(c,sc):
        id=c.id("z"); a=sc["t"]+.45; b=sc["t"]+1.35
        c.add(id,sc["t"],sc["e"],f'<div class="halo" id="{id}h"></div><div class="o1" id="{id}1">Build your own</div><div class="o2" id="{id}2">first agent</div><div class="ul" id="{id}u"></div>',"own","",5)
        c.ft(f"#{id}h",'opacity:0,scale:0.1','opacity:1,scale:1,duration:0.9,ease:"expo.out"',sc["t"]+.05); c.ft(f"#{id}1",'opacity:0,y:80,scale:0.85','opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.6)"',a); c.ft(f"#{id}2",'opacity:0,scale:1.5,filter:"blur(14px)"','opacity:1,scale:1,filter:"blur(0px)",duration:0.35,ease:"expo.out"',b); c.ft(f"#{id}u",'scaleX:0','scaleX:1,duration:0.4',b+.35); c.s_("thud",b+.05); c.out(id,sc["e"])
    return f
# ---------- where the camera or the page sits: (source rect in raw pixels) -> (place on screen), corner radius
def VIEW(v,face):
    if v[0]=="Z" and not face: f,x,y=map(float,v[1:].split(",")); px,py,pw,ph=CROP; return ((px+x*pw,py+y*ph,f*pw,f*ph),(60,225,1230,691.7),26,1.04,1)
    """returns src,dst,radius,drift(scale at end),ring"""
    px,py,pw,ph=CROP; P=lambda a,b,w,h:(px+a*pw,py+b*ph,w*pw,h*ph)
    if face:
        return {"F":((0,0,1920,1080),(0,0,1920,1080),0,1.045,0),"F2":((170,20,1580,888.75),(0,0,1920,1080),0,1.04,0),
          "F3":((0,0,1800,1012.5),(0,0,1920,1080),0,1.02,0),"RF":((515,50,830,900),(990,90,870,943.4),44,1.03,1),"LF":((515,50,830,900),(60,140,811.6,880),44,1.03,1),
          "PIP":((430,110,1000,690),(1345,700,515,355.4),30,1.02,1),"K":None}[v if v in("F","F2","F3","RF","LF","PIP","K") else "F"]
    return {"PS":(P(0,0,1,1),(60,225,1230,691.7),26,1.0,1),"PSL":(P(0,0,1,1),(630,225,1230,691.7),26,1.0,1),"PB":(P(0,.085,1,.70),(120,132,1680,661.4),30,1.0,1),"K":None}[v if v in("PSL","PB","K") else "PS"]
def xf(src,dst,rad,z=1.0):
    sx,sy,sw,sh=src; dx,dy,dw,dh=dst; k=dw/sw; k2=k*z; cx,cy=dx+dw/2,dy+dh*.42; scx,scy=sx+sw/2,sy+sh*.42
    return f"x:{r3(cx-scx*k2)},y:{r3(cy-scy*k2)},scale:{round(k2,5)}", f'clipPath:"inset({r3(dy)}px {r3(1920-dx-dw)}px {r3(1080-dy-dh)}px {r3(dx)}px round {rad}px)"'
def draw(c,pill,prog):
    f=c.f; prev=None
    js=c.js
    for sc in f.scenes:
        if sc["e"]<=c.A+.001 or sc["t"]>=c.B-.001: continue
        t=sc["t"]; segs=[(max(t,0),sc["e"])]
        # the recording may switch between camera and page inside a scene
        cut=[x for x in f.sw if t+.02<x<sc["e"]-.02]; pts=[t]+cut+[sc["e"]]
        for a,b in zip(pts[:-1],pts[1:]):
            face=f.isface((a+b)/2); vw=sc["view"]; vw="F3" if vw=="F2" and not any(e.__qualname__.startswith("BEH") for e in sc["els"]) else vw; V=VIEW(vw,face)
            if V is None:
                c.to("#pane",'opacity:0,duration:0.18',a) if prev else c.set("#pane",'opacity:0',a); c.set("#ring",'opacity:0',a); prev=None; continue
            src,dst,rad,z,ring=V; x0,cl=xf(src,dst,rad); x1,_=xf(src,dst,rad,z); d=b-a
            if sc["view"] in("F","F2") and face and cut and a>t: pass
            if prev and prev[0]==face and prev[1]!=V and not(prev[1][4]==0 and V[4]==0):
                c.set("#ring",'opacity:0',a); c.to(".xf",f'{x0},duration:0.45,ease:"power3.inOut"',a); c.to("#pane",f'{cl},duration:0.45,ease:"power3.inOut"',a); lead=.46; c.s_("whoosh",a+.1)
            else:
                c.set(".xf",x0,a); c.set("#pane",cl,a); lead=0
                if not prev: 
                    if a>0.05: c.ft("#pane",'opacity:0','opacity:1,duration:0.22',a+.01)
                    else: c.set("#pane",'opacity:1',a)
            if z!=1 and d>lead+.4: c.to(".xf",f'{x1},duration:{r3(d-lead-.02)},ease:"none"',a+lead)
            if ring:
                dx,dy,dw,dh=dst; c.set("#ring",f'left:{r3(dx-5)},top:{r3(dy-5)},width:{r3(dw+10)},height:{r3(dh+10)},borderRadius:{rad+5}',a+lead); c.to("#ring",'opacity:1,duration:0.15',a+lead)
            else: c.set("#ring",'opacity:0',a)
            prev=(face,V)
        for e in sc["els"]: e(c,sc)
        if sc["kw"].get("wipe") and t>c.A+.3:
            w=c.id("wp"); c.els.append(f'<div id="{w}" class="clip wipe" data-start="{r3(t-.3-c.A)}" data-duration="0.65" data-track-index="13"><div class="in"></div></div>'); c.ft(f"#{w} .in",'xPercent:-130','xPercent:130,duration:0.6,ease:"power2.inOut"',t-.28); c.s_("whoosh",t-.1)
    # persistent label
    for k,(a,b,num,txt) in enumerate(pill):
        if b<=c.A or a>=c.B: continue
        n=f"<b>{num}</b>" if num else ""; c.add(f"pill{k}",max(a,c.A),min(b,c.B),f"{n}<span>{txt}</span>","pill","",9)
        if a>=c.A and a>0: c.ft(f"#pill{k} .in",'opacity:0,x:-80','opacity:1,x:0,duration:0.4,ease:"power4.out"',a)
def slate(c,a,b,num,title,line):
    c.add("slate",a,b,f'<div class="sg" id="sg"></div><div class="sb" id="sb">{num}</div><div class="s1" id="s1">{title}</div><div class="s2l" id="s2">{line}</div><img id="s3" src="assets/brand/wib-wordmark-paper.png" alt="">',"slate","",10)
    c.ft("#sb",'opacity:0,x:-500','opacity:1,x:0,duration:0.55,ease:"power4.out"',a+.02); c.ft("#s1",'opacity:0,y:120,clipPath:"inset(0 0 100% 0)"','opacity:1,y:0,clipPath:"inset(-20% -5% -20% -5%)",duration:0.5,ease:"power4.out"',a+.3); c.ft("#s2",'opacity:0,y:50','opacity:1,y:0,duration:0.4,ease:"power3.out"',a+.65); c.ft("#s3",'opacity:0','opacity:1,duration:0.4',a+.8)
    c.ft("#sg",'scaleX:0','scaleX:1,duration:0.45,ease:"power3.out"',a-.03); c.to("#slate .in",'yPercent:-100,duration:0.45,ease:"power4.inOut"',b-.46); c.s_("thud",a+.15); c.s_("whoosh",a+.1); c.s_("whoosh",b-.2)
CSS=open("kit.css").read()
def page(c,base,cuts,extra=""):
    D=int(round((c.B-c.A)*30)/30*1000)/1000
    cv="".join(f'<video id="cut{k}" class="clip" src="assets/{n}" muted playsinline data-start="{r3(a-c.A)}" data-duration="{r3(b-a)}" data-track-index="12"></video>' for k,(n,a,b) in enumerate(cuts))
    bv=f'<video id="base" class="clip" src="assets/{base[0]}" muted playsinline data-start="{r3(base[1]-c.A)}" data-duration="{r3(base[2]-base[1])}" data-track-index="0"></video>'
    return f"""<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>:root{{--ac:{c.ac}}}{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
<div id="bg"></div><div id="pane"><div class="xf">{bv}</div><div id="dim"></div>{chr(10).join(c.beh)}<div class="xf">{cv}</div></div><div id="ring"></div>
{chr(10).join(c.els)}{extra}</div>
<script>const tl=gsap.timeline({{paused:true}});tl.fromTo("#bg",{{y:0}},{{y:80,duration:{D},ease:"none"}},0);tl.set("#dim",{{opacity:0}},0);tl.set("#ring",{{opacity:0}},0);
{chr(10).join(c.js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>"""
