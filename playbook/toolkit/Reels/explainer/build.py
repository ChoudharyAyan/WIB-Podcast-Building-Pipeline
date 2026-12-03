"""AI slop remover reel, 1x speed. Builds index.html and sfx.json. Run: python3 build.py"""
import json,math
DUR=58.9
els,js,sfx,beh=[],[],[],[]
r=lambda x:round(x,3)
def fmt(s):
    for a,b in (("v","v"),("s","s"),("i","ser")): s=s.replace(f"<{a}>",f'<span class="{b}">').replace(f"</{a}>","</span>")
    return s
def clip(id,a,b,html,cls="",style="",tr=4): els.append(f'<div id="{id}" class="clip {cls}" style="{style}" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{tr}"><div class="in">{html}</div></div>')
def ft(sel,f,t,at): js.append(f'tl.fromTo("{sel}",{{{f}}},{{{t}}},{r(at)});')
def ftn(sel,f,t,at): js.append(f'tl.fromTo("{sel}",{{{f}}},{{{t},immediateRender:false}},{r(at)});')
def to(sel,t,at): js.append(f'tl.to("{sel}",{{{t}}},{r(at)});')
def out(id,b,d=.14): to(f"#{id} .in",f'opacity:0,duration:{d},ease:"power2.in"',b-d-.01)
def s(n,t): sfx.append([n,r(t)])
def words(id,a,b,y,ws,size=92,x=60,w=960,align="center",cls=""):
    h=" ".join(f'<span class="w" id="{id}w{i}">{fmt(t)}</span>' if t!="/" else "<br>" for i,(t,_) in enumerate(ws))
    clip(id,a,b,h,"words "+cls,f"top:{y}px;left:{x}px;width:{w}px;font-size:{size}px;text-align:{align}",5)
    for i,(q,t) in enumerate(ws):
        if t>a+.02 and q!="/": ft(f"#{id}w{i}",'opacity:0,y:46,scale:0.8,rotation:-3','opacity:1,y:0,scale:1,rotation:0,duration:0.28,ease:"back.out(1.9)"',t-.05)
    out(id,b)
def behind(id,a,b,y,txt,size,cls=""):
    beh.append(f'<div id="{id}" class="clip behind {cls}" style="top:{y}px;font-size:{size}px" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="11"><div class="in">{fmt(txt)}</div></div>')
    ft(f"#{id} .in",'opacity:0,scale:1.35','opacity:1,scale:1,duration:0.34,ease:"expo.out"',a+.02); s("thud",a+.04); out(id,b,.1)
def pill(id,a,b,txt):
    clip(id,a,b,f'<span>{txt}</span>',"pill","",9)
    if a>0: ft(f"#{id} .in",'opacity:0,x:-60','opacity:1,x:0,duration:0.35,ease:"power4.out"',a)
def wipe(i,t):
    clip(f"wp{i}",t-.22,t+.34,"","wipe","",10); ft(f"#wp{i} .in",'xPercent:-130','xPercent:130,duration:0.52,ease:"power2.inOut"',t-.21); s("whoosh",t)
def wipe(i,t):
    clip(f"wp{i}",t-.22,t+.34,"","wipe","",10); ft(f"#wp{i} .in",'xPercent:-130','xPercent:130,duration:0.52,ease:"power2.inOut"',t-.21); s("whoosh",t)
# face pane
FULL='x:0,y:0,scale:1,opacity:1'; PIP='x:60,y:1190,scale:0.37,opacity:1'
def pane(t,st,d=.45):
    if st=="pip":
        to("#pane",f'{PIP},borderRadius:70,duration:{d},ease:"power3.inOut"',t); to("#fade,#dim,#tfade",f'opacity:0,duration:{d*.6}',t); to(".sh",f'x:-60,y:0,scale:1.1112,duration:{d},ease:"power3.inOut"',t); to("#pipring",'opacity:1,duration:0.2',t+d*.6)
    elif st=="full":
        to("#pane",f'{FULL},borderRadius:0,duration:{d},ease:"power3.inOut"',t); to("#fade,#tfade",f'opacity:1,duration:{d*.6}',t); to("#dim",f'opacity:.62,duration:{d*.6}',t); to(".sh",f'x:0,y:120,scale:1,duration:{d},ease:"power3.inOut"',t); to("#pipring",'opacity:0,duration:0.1',t)
def cutfull(t): js.append(f'tl.set("#pane",{{x:0,y:0,scale:1,borderRadius:0,opacity:1}},{t});tl.set("#fade,#tfade",{{opacity:1}},{t});tl.set(".sh",{{x:0,y:120,scale:1}},{t});tl.set("#dim",{{opacity:0.62}},{t});tl.set("#pipring",{{opacity:0}},{t});')
js.append(f'tl.set("#pane",{{{FULL},borderRadius:0}},0);tl.set("#pipring",{{opacity:0}},0);tl.set(".sh",{{x:0,y:120,scale:1}},0);')
def zoom(a,b,f,t): ft(".zm",f'scale:{f}',f'scale:{t},duration:{r(b-a)},ease:"none"',a)

# ---------- 0 hook: slop phrases float behind him and get struck out
zoom(0,3.2,1.0,1.06)
PH=[("Best-in-class service",40,300,-7),("Seamless journey",600,250,6),("Holistic approach",-30,640,5),("Unlock transformative value",640,600,-5)]
for i,(t,x,y,ro) in enumerate(PH):
    beh.append(f'<div id="ph{i}" class="clip ph" style="left:{x}px;top:{y}px" data-start="0" data-duration="3.22" data-track-index="{13+i}"><div class="in" id="pi{i}">{t}<i id="px{i}"></i></div></div>')
    js.append(f'tl.set("#pi{i}",{{rotation:{ro}}},0);'); a=.42+i*.2
    ft(f"#px{i}",'scaleX:0','scaleX:1,duration:0.2,ease:"power3.out"',a); s("tick",a+.04)
    to(f"#pi{i}",f'y:{1100-y*.3},x:{(-90,70,-60,80)[i]},rotation:{ro*6},opacity:0,duration:0.75,ease:"power2.in"',1.15+i*.16)
words("h1",0,1.5,1235,[("Removing",0),("/",0),("<s><i>hallucinations</i></s>",0),("/",0),("and",.42),("<s>AI slop</s>",.6)],124)
words("h2",1.5,3.16,1245,[("should be your",1.55),("/",0),("<v>priority</v>",0)],112)
js.append('tl.set("#h2w2",{opacity:0},0);tl.fromTo("#h2w2",{scale:0,opacity:0},{opacity:1,scale:2.1,transformOrigin:"50% 0%",duration:0.35,ease:"back.out(1.6)",immediateRender:false},2.1);'); s("thud",2.2)

# ---------- 3.2 sample AI slop video, he talks in the corner
wipe(0,3.2); pane(3.08,"pip",.3)
SL='''<div class="sc a" id="sa"><div class="sw" id="swa"><u></u><b></b></div><div class="k1" id="sa1">UNLOCK</div><div class="k1" id="sa2">TRANSFORMATIVE</div><div class="k2" id="sa3">value</div></div>
<div class="sc b" id="sb"><div class="orb o1x" id="ob1"></div><div class="orb o2x" id="ob2"></div><div class="gl" id="sbg"><span class="spk" id="spk">&#10022;</span><div class="k3" id="sb1">Best-in-class</div><div class="k4" id="sb2">service</div></div></div>
<div class="sc c" id="sc"><div class="beam" id="beam"></div><div class="dot" id="dot"></div><div class="k1 lt" id="sc1">HOLISTIC</div><div class="k2" id="sc2">approach</div></div>
<div class="sc d" id="sd"><div class="orb o1x" id="ob3"></div><div class="k5" id="sd0">Your</div><div class="k6" id="sd1">seamless journey</div><div class="path"><i id="pl"></i><em id="n1"></em><em id="n2"></em><em id="n3"></em></div></div>'''
clip("slop",3.2,9.72,f'<div class="ph1" id="phone">{SL}<div class="prog"><i id="prg"></i></div></div><div class="lab" id="lab">Sample AI video</div>',"slop","",4)
ft("#phone",'y:500,rotation:8,scale:.8','y:0,rotation:0,scale:1,duration:0.5,ease:"power4.out"',3.2); ft("#lab",'opacity:0,scale:.6','opacity:1,scale:1,duration:0.3,ease:"back.out(1.8)"',3.62); s("pop",3.65)
ft("#prg",'scaleX:0','scaleX:1,duration:6.3,ease:"none"',3.2)
A,B,C,D=3.2,4.95,6.45,8.0
js.append(f'tl.set("#sb,#sc,#sd",{{opacity:0}},0);tl.set("#sb",{{opacity:1}},{B});tl.set("#sc",{{opacity:1}},{C});tl.set("#sd",{{opacity:1}},{D});')
ft("#swa",'rotation:34','rotation:-30,duration:0.8,ease:"sine.inOut"',A+.1); to("#swa",'rotation:30,duration:0.85,ease:"sine.inOut"',A+.9)
for i,(q,d) in enumerate((("#sa1",.1),("#sa2",.3),("#sa3",.7))): ft(q,'clipPath:"inset(-20% 0% -20% 100%)"','clipPath:"inset(-20% 0% -20% 0%)",duration:0.4,ease:"power2.out"',A+d)
ft("#ob1",'x:-60,y:0','x:80,y:60,duration:1.5,ease:"sine.inOut"',B); ft("#ob2",'x:60,y:0','x:-70,y:-70,duration:1.5,ease:"sine.inOut"',B); ft("#sbg",'scale:.7,opacity:0,rotationY:40','scale:1,opacity:1,rotationY:0,duration:0.5,ease:"power4.out"',B+.05); ft("#spk",'rotation:0,scale:.4','rotation:180,scale:1.15,duration:1.2,ease:"power2.out"',B+.1); ft("#sb1",'y:40,opacity:0','y:0,opacity:1,duration:0.35,ease:"power3.out"',B+.3); ft("#sb2",'y:40,opacity:0','y:0,opacity:1,duration:0.35,ease:"power3.out"',B+.5); s("whoosh",B)
ft("#beam",'rotation:-24','rotation:22,duration:1.5,ease:"sine.inOut"',C); ft("#sc1",'opacity:.12','opacity:1,duration:0.4',C+.3); ft("#sc2",'opacity:0','opacity:1,duration:0.4',C+.75); s("whoosh",C)
ft("#sd0",'opacity:0,y:40','opacity:1,y:0,duration:0.3,ease:"power3.out"',D+.05); ft("#sd1",'opacity:0,y:40','opacity:1,y:0,duration:0.35,ease:"power3.out"',D+.2); ft("#pl",'scaleX:0','scaleX:1,duration:1.0,ease:"power1.inOut"',D+.35); s("whoosh",D)
for i in range(3): ft(f"#n{i+1}",'scale:0','scale:1,duration:0.25,ease:"back.out(2)"',D+.35+i*.45)


import json as _j
pill("p0",0,13.38,"For management consultants")
def bg(id,a,b,top,html,cls=""):
    clip(id,a,b,html,"board "+cls,f"top:{top}px",4)
# ---------- 9.4 the same words on a client slide, little Ayan hops onto the title bar
BT=9.45
SLD='<div class="bar"><b>P</b>Beauty operations review.pptx</div><div class="pg"><div class="zin" id="zin%s"><div class="st1">The pilot <span id="drv%s">drove</span> a reduction in customer churn</div><div class="st2"><span class="hx" id="hx1%s">Unlock transformative value</span> and a <span class="hx" id="hx2%s">seamless journey</span></div><div class="ch"><div class="cb" style="left:40px;height:232px"><b id="v1%s">8%%</b><span>April</span></div><div class="cb" style="left:480px;height:145px"><b id="v2%s">5%%</b><span>June</span></div></div>%s</div></div>'
sl=lambda k,x="":SLD%((k,)*6+(x,))
bg("bdA",BT,13.46,560,sl("A"))
ft("#bdA .in",'opacity:0,y:220,scale:.55,rotation:-6','opacity:1,y:0,scale:1,rotation:0,duration:0.5,ease:"power4.out"',BT); s("whoosh",BT+.05)
to("#phone",'scale:.5,y:-260,x:-120,opacity:0,duration:0.35,ease:"power3.in"',9.36); to("#lab",'opacity:0,duration:0.15',9.36)
words("c1",9.5,13.3,300,[("Just as evident",9.6),("/",0),("in <v>your</v>",9.85),("<v><i>decks</i></v>",10.1)],100,60,720,"left")
to("#bdA .in",'y:9,duration:0.07,ease:"power2.out"',10.5); to("#bdA .in",'y:0,duration:0.3,ease:"back.out(3)"',10.58)
for h,t in (("#hx1A",10.9),("#hx2A",11.15)): ft(h,'backgroundSize:"0% 100%"','backgroundSize:"100% 100%",duration:0.4,ease:"power2.inOut"',t); s("tick",t+.05)
words("c2",11.1,13.3,1290,[("Looks",11.15),("very good",11.5),("/",0),("<s>on the surface</s>",12.4)],92,500,540,"left")
to("#bdA",'opacity:0,duration:0.16',13.28)
# ---------- 13.4 name it
pane(13.28,"full",.34); zoom(13.43,15.95,1.0,1.06); s("whoosh",13.4)
words("c3",13.5,15.95,1330,[("This is what we call",13.6)],92); behind("b1",15.02,15.95,165,"<s>AI slop</s>",250)
# ---------- 16.0 the agent has an LLM inside, his face
js.append('tl.fromTo(".zm",{scale:1.14},{scale:1.20,duration:4.3,ease:"none",immediateRender:false},16.0);'); s("tick",16.02)
words("d1",16.0,18.5,1330,[("The agent",16.2),("/",0),("<v>I have built</v>",16.75)],118)
words("d2",18.5,20.22,1330,[("has one of the",18.5),("/",0),("bigger models",18.95)],100)
behind("b2",19.15,20.25,165,"<v>LLM</v>",300)
# ---------- 20.3 LLM as a judge: the hammer stamps each claim
wipe(1,20.33); js.append('tl.set(".zm",{scale:1},20.32);'); pane(20.2,"pip",.3)
CL=[("Churn fell from 8% to 5%","No source",21.5),("The pilot drove the drop","Not proven",22.5),("Seamless journey","Empty words",24.02)]
cl="".join(f'<div class="cl" id="cl{i}"><span>{a}</span><b id="sp{i}">{b}</b></div>' for i,(a,b,_) in enumerate(CL))
bg("bdB",20.3,27.06,560,f'<div class="bar ev"><b>E</b>Evals</div><div class="pgc">{cl}</div>',"tall")
ft("#bdB .in",'opacity:0,y:200','opacity:1,y:0,duration:0.4,ease:"power4.out"',20.34)
for i,(_,_,t) in enumerate(CL):
    ft(f"#cl{i}",'opacity:0,x:80','opacity:1,x:0,duration:0.35,ease:"power4.out"',20.55+i*.1)
    ft(f"#sp{i}",'opacity:0,scale:2.2,rotation:-16','opacity:1,scale:1,rotation:-4,duration:0.16,ease:"power4.in"',t-.03); s("thud",t+.1); s("tick",t+.1)
    to("#bdB .in",'y:11,duration:0.05',t+.02); to("#bdB .in",'y:0,duration:0.28,ease:"back.out(4)"',t+.08)
words("lj1",22.95,25.05,1300,[("LLM as",23.1),("/",0),("<v><i>a judge</i></v>",23.8)],136,500,540,"left")
words("lj2",25.1,26.95,1300,[("An internal",25.12),("/",0),("<v>evals engine</v>",25.65)],90,500,540,"left")
# ---------- 27.0 three levels, shown once on the slide
bg("bdC",27.0,31.98,560,sl("C",'<svg class="ov" viewBox="0 0 940 520"><ellipse id="cirC" cx="261" cy="62" rx="64" ry="34"/></svg>'))
ft("#bdC .in",'opacity:0,scale:.92','opacity:1,scale:1,duration:0.3,ease:"power3.out"',27.0); s("whoosh",27.05)
js.append('tl.set("#cirC",{opacity:0},0);')
for h in ("#hx1C","#hx2C"): ft(h,'backgroundSize:"0% 100%"','backgroundSize:"100% 100%",duration:0.3,ease:"power2.inOut"',28.1)
ft("#v2C",'color:"#16244d"','color:"#FF5B2E",duration:0.2',28.8); ft("#v1C",'color:"#16244d"','color:"#FF5B2E",duration:0.2',28.8)
js.append('tl.set("#cirC",{opacity:1},29.28);'); ft("#cirC",'strokeDashoffset:330','strokeDashoffset:0,duration:0.45,ease:"power2.inOut"',29.3)
for t in (28.1,28.8,29.3): s("pop",t)
for h in ("#v1C","#v2C"): ft(h,'scale:1','scale:1.35,duration:0.3,ease:"back.out(2.5)"',28.8)
words("f1",27.9,31.9,1290,[("Wording",28.1),("/",0),("Evidence",28.8),("/",0),("<v>Reasoning</v>",29.3)],100,500,540,"left")
# ---------- 32.0 hallucinated items, his face
wipe(2,31.98); js.append('tl.set("#pipring",{opacity:0},31.9);'); cutfull(31.97); zoom(31.98,35.0,1.0,1.06); js.append('tl.fromTo(".zm",{scale:1.12},{scale:1.18,duration:3.3,ease:"none",immediateRender:false},35.03);')
behind("b3",33.05,34.95,205,"<s><i>Hallucinated</i></s>",178)
words("g1",35.05,38.2,1330,[("<s>No</s> sourcing",36.1),("/",0),("<s>No</s> grounding",36.95)],118)
# ---------- 38.3 agents that work together, little Ayan hops between them
wipe(3,38.3); js.append('tl.set("#pane",{opacity:0},38.3);')
AG=[("Meeting agent",60,560,38.5,'<path d="M4 7h16v10H11l-4 4v-4H4z"/>'),("Slide reviewer",570,560,38.62,'<path d="M4 5h16v11H4zM12 16v4M8 20h8M8 12l3-3 2 2 3-3"/>'),("Landscape agent",60,880,46.3,'<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>'),("Staffing agent",570,880,46.55,'<path d="M8 11a3 3 0 100-6 3 3 0 000 6zM2 20c0-4 3-6 6-6s6 2 6 6M17 11a2.5 2.5 0 100-5M16 14c3 0 6 2 6 6"/>')]
for i,(n,x,y,t,ic) in enumerate(AG):
    clip(f"ag{i}",t,52.1,f'<div class="cap"></div><svg viewBox="0 0 24 24">{ic}</svg><span>{n}</span>',"ag",f"left:{x}px;top:{y}px",4)
    ft(f"#ag{i} .in",'opacity:0,y:120,scale:.8','opacity:1,y:0,scale:1,duration:0.42,ease:"back.out(1.6)"',t); s("pop",t+.05)
for i,t in ((0,39.2),(1,41.5),(1,45.4)):
    to(f"#ag{i} .in",'y:12,duration:0.06',t); to(f"#ag{i} .in",'y:0,duration:0.32,ease:"back.out(4)"',t+.07); s("thud",t+.1)
to("#ag0 .cap",'backgroundColor:"#D4FF3A",duration:0.15',39.22); to("#ag1 .cap",'backgroundColor:"#D4FF3A",duration:0.15',41.52)
els.append('<svg id="lk" class="clip lk" data-start="42.4" data-duration="9.7" data-track-index="3" viewBox="0 0 1080 1920"><path id="k0" d="M490 675H590"/><path id="k1" d="M285 780V890"/><path id="k2" d="M795 780V890"/><path id="k3" d="M490 1000H590"/><path id="k4" d="M470 770L610 900"/><path id="k5" d="M610 770L470 900"/><circle class="pk" id="q0" r="15"/><circle class="pk" id="q1" r="15"/><circle class="pk" id="q2" r="15"/><circle class="pk" id="q3" r="15"/></svg>')
ft("#k0",'strokeDashoffset:200','strokeDashoffset:0,duration:0.4,ease:"power2.out"',42.75); s("tick",42.8)
for i in range(1,6): ft(f"#k{i}",'strokeDashoffset:200','strokeDashoffset:0,duration:0.4,ease:"power2.out"',46.8+i*.07)
js.append('tl.set(".pk",{opacity:0},0);')
PK=[(490,675,590,675),(285,780,285,890),(795,890,795,780),(590,1000,490,1000)]
def pk(i,t,d=.5): a,b,c,e_=PK[i]; js.append(f'tl.set("#q{i}",{{opacity:1}},{t});tl.fromTo("#q{i}",{{x:{a},y:{b}}},{{x:{c},y:{e_},duration:{d},ease:"sine.inOut",immediateRender:false}},{t});tl.set("#q{i}",{{opacity:0}},{r(t+d)});')
for t in (43.2,43.9,44.6): pk(0,t)
for n in range(5):
    for i in range(4): pk(i,round(48.9+n*.6+i*.08,2),.48)
for t in (49.0,50.1,51.2): s("tick",t)
words("h3",38.6,42.2,1240,[("Combine",39.5),("/",0),("<v>this agent</v>",40.0)],118)
words("h4",42.6,48.1,1230,[("A",43.8),("<v><i>multi-agent</i></v>",43.95),("/",0),("framework",45.0)],136)
js.append(f'tl.set("#pane",{{x:60,y:1190,scale:0.37,borderRadius:70}},48.2);tl.set("#fade,#dim,#tfade",{{opacity:0}},48.2);tl.set(".sh",{{x:-60,y:0,scale:1.1112}},48.2);tl.set(".zm",{{scale:1}},48.2);')
js.append('tl.fromTo("#pane",{opacity:0,y:1330},{opacity:1,y:1190,duration:0.35,ease:"power4.out",immediateRender:false},48.25);tl.set("#pipring",{opacity:1},48.58);'); s("pop",48.3)
words("h5",49.8,51.95,1300,[("They talk to",50.2),("/",0),("<v>each other</v>",51.15)],92,500,540,"left")
# ---------- 52.0 close, his face
wipe(4,52.0); js.append('tl.set("#pipring",{opacity:0},51.98);'); cutfull(51.99); zoom(52.0,55.6,1.0,1.06)
behind("b4",52.05,55.6,140,"A very good",104); behind("b5",52.65,55.6,235,"<v><i>starting point</i></v>",176)
words("j1",53.5,55.55,1330,[("to review",53.9),("/",0),("<v>your slides</v>",54.35)],120)
# ---------- 55.6 WIB ending
clip("end",55.6,DUR,'<img class="badge" id="e0" src="assets/brand/wib-badge-volt-800.png" alt=""><div class="e1" id="e1">Watch the full</div><div class="e2" id="e2">Episode 3</div><div class="e3" id="e3">on YouTube</div><div class="flr" id="flr"></div>',"end","",7)
wipe(5,55.6)
for i,t in enumerate((55.48,55.54,55.6,55.78)): ft(f"#e{i}",'opacity:0,y:50'+(',rotation:-8' if i==3 else ''),'opacity:1,y:0,duration:0.4,ease:"power4.out"'+(',rotation:-1.5' if i==3 else ''),t)
ft("#flr",'scaleX:0','scaleX:1,duration:0.4,ease:"power3.out"',55.8); s("thud",56.55)
# ---------- little Ayan: position from avatar/path.json, written as steps while he is moving
H=_j.load(open("avatar/path.json")); T0=H["T0"]
els.append(f'<div id="hero"><video id="hv" class="clip" src="assets/hero.webm" muted playsinline data-start="{T0}" data-duration="{r(DUR-T0)}" data-track-index="8"></video></div>')
last=None; vis=[(9.9,13.36),(20.46,31.97),(38.74,51.99),(55.97,DUR+1)]; js.append('tl.set("#hero",{opacity:0},0);')
for a,b in vis: js.append(f'tl.set("#hero",{{opacity:1}},{a});'+(f'tl.set("#hero",{{opacity:0}},{b});' if b<DUR else ''))
for i,(x,y,an,k,q) in enumerate(H["P"]):
    cur=(round(x-240,1),round(y-an,1),an,round(k*(1-q*.6),4),round(k*(1+q),4))
    if last and all(abs(a-b)<.0012 if j>2 else abs(a-b)<.15 for j,(a,b) in enumerate(zip(cur,last))): continue
    last=cur; js.append(f'tl.set("#hero",{{x:{cur[0]},y:{cur[1]},transformOrigin:"240px {cur[2]:.1f}px",scaleX:{cur[3]},scaleY:{cur[4]}}},{r(T0+i/30)});')
for t in (9.98,20.45,38.75,40.98,45.0,56.0): s("hop",t)
for t in (10.5,20.85): s("pop",t)
F="".join(f"@font-face{{font-family:'{a}';src:url('assets/fonts/{b}.woff2') format('woff2');font-weight:{c};font-style:{d}}}" for a,b,c,d in (("Inter","Inter-500-normal",500,"normal"),("Inter","Inter-700-normal",700,"normal"),("Inter","Inter-900-normal",900,"normal"),("Instrument Serif","InstrumentSerif-400-italic",400,"italic"),("JetBrains Mono","JetBrainsMono-700-normal",700,"normal")))
src=open("../teaser/build.py").read(); base=src[src.index('CSS = F + """')+13:src.index('def cut(id')]; base=base[:base.rindex('"""')]
CSS=F+base+"""
.words br{content:"";display:block}
.ph{position:absolute}.ph .in{position:relative;background:var(--paper);color:var(--ink);font-weight:900;font-size:52px;letter-spacing:-.035em;line-height:1.02;border-radius:24px;padding:26px 34px;width:430px;box-shadow:0 26px 60px rgba(0,0,0,.5)}
.ph i{position:absolute;left:14px;right:14px;top:50%;height:12px;background:var(--signal);transform-origin:0 50%;border-radius:6px}
.slop{position:absolute;inset:0;z-index:2}.slop .in{position:absolute;inset:0}
.ph1{position:absolute;left:300px;top:330px;width:700px;height:1170px;border-radius:60px;overflow:hidden;box-shadow:0 0 0 10px #26262b,0 0 0 14px rgba(242,239,230,.25),0 50px 120px rgba(0,0,0,.7);background:#eee6d6}
.lab{position:absolute;left:560px;top:1540px;background:var(--signal);color:var(--ink);font-weight:900;font-size:42px;letter-spacing:-.03em;border-radius:20px;padding:14px 26px 18px;white-space:nowrap}
.prog{position:absolute;left:30px;right:30px;bottom:28px;height:7px;border-radius:4px;background:rgba(127,127,127,.35)}.prog i{display:block;height:100%;background:#fff;transform-origin:0 50%;border-radius:4px}
.sc{position:absolute;inset:0;overflow:hidden;text-align:center}
.sc.a{background:radial-gradient(circle at 50% 45%,#f4ecdc,#dfd4bd)}.sc.c{background:#15151a}
.sc.b,.sc.d{background:linear-gradient(160deg,#4b1fd6,#8b3df0 45%,#e35bd0)}
.sw{position:absolute;left:350px;top:-40px;width:0;height:660px;transform-origin:0 0}.sw u{position:absolute;left:-2px;top:0;width:4px;height:620px;background:#1a1a1a}.sw b{position:absolute;left:-42px;top:600px;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffb08a,#f2571f 55%,#b93407);box-shadow:0 0 60px rgba(242,87,31,.5)}
.k1{position:relative;top:420px;font-weight:900;font-size:76px;letter-spacing:-.05em;line-height:1.02;color:#17161a}.sc.a .k1{top:672px;font-size:68px}.sc.a .k2{top:660px;left:20px}.k1.lt{color:#f5efe2;top:470px;font-size:108px}.k2{position:relative;top:410px;font-family:'Instrument Serif',serif;font-style:italic;font-size:170px;line-height:1;color:#f2571f}.sc.c .k2{top:450px}
.orb{position:absolute;border-radius:50%;filter:blur(40px)}.o1x{left:-80px;top:120px;width:420px;height:420px;background:#39c6ff;opacity:.75}.o2x{right:-90px;bottom:160px;width:460px;height:460px;background:#ff8ad8;opacity:.8}
.gl{position:absolute;left:70px;top:360px;width:560px;height:430px;border-radius:50px;background:rgba(255,255,255,.2);border:3px solid rgba(255,255,255,.5);color:#fff}.spk{display:block;font-size:110px;line-height:1.3}.k3{font-weight:900;font-size:78px;letter-spacing:-.045em}.k4{font-weight:500;font-size:78px;letter-spacing:-.04em}
.beam{position:absolute;left:350px;top:150px;width:0;height:0;transform-origin:0 0}.beam:before{content:"";position:absolute;left:-330px;top:0;width:660px;height:1100px;background:linear-gradient(rgba(255,170,120,.55),rgba(255,240,220,.06));clip-path:polygon(50% 0,100% 100%,0 100%)}.dot{position:absolute;left:310px;top:112px;width:80px;height:80px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffc5a6,#f2571f 60%);box-shadow:0 0 80px rgba(242,87,31,.9)}
.k5{position:relative;top:400px;font-weight:500;font-size:74px;color:#fff}.k6{position:relative;top:400px;font-weight:900;font-size:112px;letter-spacing:-.05em;line-height:.98;color:#fff;padding:0 40px}.path{position:absolute;left:110px;top:820px;width:480px;height:40px}.path i{position:absolute;left:0;top:16px;width:480px;height:8px;background:#fff;transform-origin:0 50%}.path em{position:absolute;top:-4px;width:48px;height:48px;border-radius:50%;background:#fff;box-shadow:0 0 30px #fff}.path em:nth-of-type(1){left:-20px}.path em:nth-of-type(2){left:216px}.path em:nth-of-type(3){left:452px}
.board{position:absolute;left:50px;top:480px;width:980px;height:630px;z-index:2}.board .in{position:absolute;inset:0;border-radius:28px;overflow:hidden;box-shadow:0 0 0 4px rgba(212,255,58,.85),0 40px 100px rgba(0,0,0,.65);background:#fff}
.bar{height:76px;background:#c43e1c;color:#fff;font-weight:700;font-size:32px;letter-spacing:-.02em;display:flex;align-items:center;padding:0 26px;position:relative;z-index:3}.bar b{font-size:24px;border:3px solid #fff;border-radius:8px;width:40px;height:40px;display:grid;place-items:center;margin-right:18px}.bar em{margin-left:auto;font-style:normal;font-weight:500;font-size:26px;opacity:.85}
.pg{position:absolute;left:0;top:76px;width:980px;height:554px;overflow:hidden;background:#fff}.zin{position:absolute;left:20px;top:10px;width:940px;height:530px;transform-origin:0 0}
.st1{position:absolute;left:30px;top:34px;font-weight:900;font-size:43px;letter-spacing:-.045em;color:#16244d;white-space:nowrap}.st2{position:absolute;left:30px;top:98px;font-weight:500;font-size:37px;letter-spacing:-.025em;color:#4a4a5c;white-space:nowrap}
.hx{background:linear-gradient(rgba(255,91,46,.45),rgba(255,91,46,.45)) no-repeat 0 0/0% 100%;padding:2px 4px;border-radius:4px}
.ch{position:absolute;left:30px;top:165px;width:880px;height:290px;border-bottom:4px solid #c9ccda}.cb{position:absolute;bottom:0;width:220px;background:#3d5d9c;border-radius:6px 6px 0 0}.cb b{position:absolute;left:0;width:100%;top:-50px;text-align:center;font-weight:900;font-size:40px;color:#16244d}.cb span{position:absolute;left:0;width:100%;bottom:-48px;text-align:center;font-weight:500;font-size:28px;color:#4a4a5c}
.ov{position:absolute;left:0;top:0;width:940px;height:520px;fill:none;stroke:#FF5B2E;stroke-width:7;stroke-linecap:round}#cir{stroke-dasharray:330}#q1,#q2{stroke-dasharray:420}
.src{position:absolute;background:var(--signal);color:var(--ink);font-weight:900;font-size:40px;letter-spacing:-.03em;border-radius:16px;padding:10px 22px 14px}
#scan{left:-20px;width:980px;height:9px;top:10px}
.shw{position:absolute;left:50px;top:480px;width:980px;height:630px;border-radius:28px;overflow:hidden;z-index:3}#shine{position:absolute;left:0;top:-40px;width:230px;height:720px;transform:skewX(-18deg);background:linear-gradient(90deg,rgba(255,255,255,0),rgba(212,255,58,.55),rgba(255,255,255,0))}
#av{position:absolute;left:-36px;top:1130px;width:640px;height:700px;z-index:5}#disc{position:absolute;left:80px;top:170px;width:500px;height:500px;border-radius:50%;background:var(--volt);box-shadow:0 0 90px rgba(212,255,58,.28)}
#avc{position:absolute;left:0;top:-80px;width:660px;height:750px;clip-path:path("M0 0H660V500H580A250 250 0 0 1 80 500H0Z")}#avv{position:absolute;left:10px;top:30px;width:640px;height:747px}
.lad{position:absolute;left:580px;top:1170px;width:365px;z-index:6}.lv{display:flex;align-items:center;gap:20px;background:#1b1b1f;border:4px solid rgba(242,239,230,.2);border-radius:26px;padding:20px 22px;margin-bottom:22px;font-weight:900;font-size:46px;letter-spacing:-.04em;transform-origin:0 50%}.lv b{font-family:'JetBrains Mono',monospace;font-size:44px;color:var(--volt)}
.tag{position:absolute;z-index:6;background:none;padding:0}.tag .in{background:var(--signal);color:var(--ink);font-weight:900;font-size:58px;letter-spacing:-.045em;line-height:1;padding:12px 24px 17px;white-space:nowrap;box-shadow:0 20px 50px rgba(0,0,0,.3)}
.mag{position:absolute;left:112px;top:611px;width:280px;height:280px;z-index:6}.mag svg{width:280px;fill:rgba(212,255,58,.16);stroke:var(--ink);stroke-width:15;stroke-linecap:round;filter:drop-shadow(0 14px 22px rgba(0,0,0,.35))}
.lg{position:absolute;left:150px;top:350px;width:780px;z-index:4}.nd{background:var(--paper);color:var(--ink);border-radius:34px;padding:34px 44px 40px;text-align:center;box-shadow:0 30px 80px rgba(0,0,0,.5)}.nd em{display:block;font-style:normal;font-weight:700;font-size:36px;color:#66645c;letter-spacing:-.02em;margin-bottom:8px}.nd span{font-weight:900;font-size:84px;letter-spacing:-.05em;line-height:1}
.arr{display:block;width:120px;margin:12px auto;fill:none;stroke:var(--volt);stroke-width:15;stroke-linecap:round;stroke-linejoin:round}#ar1{stroke-dasharray:160}.qm{position:absolute;left:480px;top:196px;width:180px;height:180px;border-radius:50%;background:var(--signal);color:var(--ink);font-weight:900;font-size:140px;line-height:176px;text-align:center;letter-spacing:-.05em}
#dm{left:40px;top:370px;width:1000px;height:673px}#dz{position:absolute;inset:0;transform-origin:0 0}#rg{position:absolute;left:272px;top:108px;width:230px;height:102px;border:8px solid var(--volt);border-radius:18px;opacity:0}
.four{position:absolute;left:610px;top:1190px;width:440px;z-index:6}.four b{display:block;font-weight:900;font-size:260px;letter-spacing:-.07em;line-height:.85;color:var(--signal)}.four span{display:block;font-weight:900;font-size:64px;letter-spacing:-.045em;line-height:1.02;margin-top:26px}
.end .badge{left:430px;top:200px;width:220px}.end .e1{top:450px;font-size:104px}.end .e2{top:555px;font-size:230px}.end .e3{top:810px;left:170px;width:740px;font-size:126px}
.board{left:50px;top:560px;height:594px}.pg{height:518px}
.hx{color:#33334a}
.bar.ev{background:var(--volt);color:var(--ink)}.bar.ev b{border-color:var(--ink)}
.pgc{position:absolute;left:0;right:0;top:76px;bottom:0;background:var(--paper);padding:26px 34px}
.cl{position:relative;height:138px;margin-bottom:20px;border-radius:22px;background:#fff;color:var(--ink);display:flex;align-items:center;padding:0 30px;font-weight:700;font-size:44px;letter-spacing:-.035em;box-shadow:0 6px 20px rgba(0,0,0,.08)}
.cl b{position:absolute;right:22px;top:34px;background:var(--signal);font-weight:900;font-size:46px;letter-spacing:-.04em;border-radius:16px;padding:8px 22px 13px;white-space:nowrap;line-height:1.1}
.tr{position:absolute;left:470px;top:660px;display:none}
.ag{position:absolute;width:450px;height:230px}.ag .in{position:absolute;inset:0;background:#1b1b1f;border:4px solid rgba(242,239,230,.22);border-radius:30px;overflow:hidden;text-align:center}.ag .cap{height:26px;background:#4a4a52}.ag svg{width:84px;height:84px;margin-top:22px;fill:none;stroke:var(--volt);stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}.ag span{display:block;font-weight:900;font-size:46px;letter-spacing:-.04em;margin-top:4px}
.lk{position:absolute;left:0;top:0;width:1080px;height:1920px;fill:none;stroke:var(--volt);stroke-width:8;stroke-linecap:round}.lk path{stroke-dasharray:200}.pk{fill:var(--signal);stroke:none}
#hero{position:absolute;left:0;top:0;width:480px;height:600px;z-index:9;transform-origin:240px 452px}#hv{position:absolute;left:0;top:0;width:480px;height:600px}
.flr{position:absolute;left:340px;top:1560px;width:400px;height:12px;border-radius:6px;background:var(--volt)}
"""
to("#dz",'scale:1.7,x:-175,y:-84,duration:0.6,ease:"power3.inOut"',37.3); js.append('tl.set("#dz",{scale:1.98,x:0,y:-78},38.53);tl.set("#rg",{opacity:0},38.53);'); to("#dz",'scale:2.06,duration:1.3,ease:"none"',38.54); s("whoosh",38.6)
0 and ft("#rg",'opacity:0,scale:1.4','opacity:1,scale:1,duration:0.3,ease:"back.out(1.6)"',37.95)
def cut(id,a,d,src): return f'<video id="{id}" class="clip" src="assets/{src}.webm" muted playsinline data-start="{a}" data-duration="{d}" data-track-index="12"></video>'
html=f"""<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="bg"></div>
<div id="pane"><div class="zm"><div class="sh"><video id="face" class="clip" src="assets/face.mp4" muted playsinline data-start="0" data-duration="55.63" data-track-index="0"></video></div></div>
<div id="dim"></div><div id="tfade"></div>
{chr(10).join(beh)}
<div class="zm" id="cuts"><div class="sh">{cut("cutA",0,3.2,"cut_hook")}{cut("cutB",13.4,2.56,"cut_slop")}{cut("cutD",16.0,4.3,"cut_llm")}{cut("cutE",31.9,6.36,"cut_hall")}{cut("cutC",52.0,3.6,"cut_close")}</div></div>
<div id="fade"></div></div>
<div id="pipring"></div>
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="1" data-volume="1"></audio>
{chr(10).join(els)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#bg",{{y:0}},{{y:80,duration:{DUR},ease:"none"}},0);
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script></body></html>"""
open("index.html","w").write(html); json.dump(sorted(sfx,key=lambda q:q[1]),open("sfx.json","w")); print(len(els),"elements",len(sfx),"cues")
