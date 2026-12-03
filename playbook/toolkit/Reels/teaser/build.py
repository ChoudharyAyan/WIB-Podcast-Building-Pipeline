"""Builds index.html (and sfx.json, the sound effect cues) for the Ep03 teaser v3. Run: python3 build.py
Times are seconds on the 1.2x edit. The face pane is full width, or shrinks to a picture-in-picture over the agent screens."""
import json
DUR, VOICE = 49.2, 47.03
els, js, sfx = [], [], []
r = lambda x: round(x, 3)
def fmt(s):
    return s.replace("<v>", '<span class="v">').replace("</v>", "</span>").replace("<s>", '<span class="s">').replace("</s>", "</span>").replace("<i>", '<span class="ser">').replace("</i>", "</span>")
def clip(id, a, b, html, cls="", style="", tr=4):
    els.append(f'<div id="{id}" class="clip {cls}" style="{style}" data-start="{a}" data-duration="{r(b-a)}" data-track-index="{tr}"><div class="in">{html}</div></div>')
def ft(sel, f, t, at): js.append(f'tl.fromTo("{sel}",{{{f}}},{{{t}}},{r(at)});')
def to(sel, t, at): js.append(f'tl.to("{sel}",{{{t}}},{r(at)});')
def out(id, b, d=.14): to(f"#{id} .in", f'opacity:0,duration:{d},ease:"power2.in"', b-d-.01)
def s(name, t): sfx.append([name, r(t)])

# words that arrive one by one, on the beat of the voice
def words(id, a, b, y, ws, size=92, tr=5, x=60, w=960, align="center", cls=""):
    h = " ".join(f'<span class="w" id="{id}w{i}">{fmt(t)}</span>' for i, (t, _) in enumerate(ws))
    clip(id, a, b, h, "words "+cls, f"top:{y}px;left:{x}px;width:{w}px;font-size:{size}px;text-align:{align}", tr)
    for i, (_, t) in enumerate(ws):
        if t > 0: ft(f"#{id}w{i}", 'opacity:0,y:46,scale:0.8,rotation:-3', 'opacity:1,y:0,scale:1,rotation:0,duration:0.26,ease:"back.out(1.9)"', t-.04)
    out(id, b)
# giant word behind the speaker (inside the face pane)
beh = []
def behind(id, a, b, y, txt, size, cls="", first=False):
    beh.append(f'<div id="{id}" class="clip behind {cls}" style="top:{y}px;font-size:{size}px" data-start="{a}" data-duration="{r(b-a)}" data-track-index="11"><div class="in">{fmt(txt)}</div></div>')
    if not first:
        ft(f"#{id} .in", 'opacity:0,scale:1.35', 'opacity:1,scale:1,duration:0.32,ease:"expo.out"', a+.02); s("thud", a+.04)
    out(id, b, .1)

# section pill, always top left
def pill(id, a, b, txt, num=None):
    n = f'<b>{num}</b>' if num else ''
    clip(id, a, b, f'{n}<span>{txt}</span>', "pill", "", 9)
    if a > 0: ft(f"#{id} .in", 'opacity:0,x:-60', 'opacity:1,x:0,duration:0.35,ease:"power4.out"', a)
pill("p0", 0, 13.5, "For management consultants")
pill("p1", 13.55, 15.52, "Competitive landscape agent", "01")
pill("p2", 15.55, 23.55, "AI slop remover", "02")
pill("p3", 23.58, 32.78, "Meeting agent", "03")
pill("p4", 32.82, 36.58, "Staffing agent", "04")
pill("p5", 36.62, 42.4, "For management consultants")

# volt wipe between chapters
for i, t in enumerate((13.53, 15.53, 23.57, 32.8, 36.6)):
    clip(f"wp{i}", r(t-.22), r(t+.34), "", "wipe", "", 10)
    ft(f"#wp{i} .in", 'xPercent:-130', f'xPercent:130,duration:0.52,ease:"power2.inOut"', t-.21); s("whoosh", t)

# ---------- face pane: full or picture-in-picture
FULL = 'x:0,y:0,scale:1,opacity:1'
PIP = 'x:60,y:1190,scale:0.37,opacity:1'
def pane(t, st, d=.45):
    if st == "pip":
        to("#pane", f'{PIP},borderRadius:70,duration:{d},ease:"power3.inOut"', t); to("#fade,#dim,#tfade", f'opacity:0,duration:{d*.6}', t); to(".sh", f'x:-60,y:0,scale:1.1112,duration:{d},ease:"power3.inOut"', t); to("#pipring", f'opacity:1,duration:0.2', t+d*.6)
    elif st == "full":
        to("#pane", f'{FULL},borderRadius:0,duration:{d},ease:"power3.inOut"', t); to("#fade", f'opacity:1,duration:{d*.6}', t); to("#pipring", 'opacity:0,duration:0.1', t)
    else:
        to("#pane", f'opacity:0,duration:{d},ease:"power2.in"', t); to("#pipring", 'opacity:0,duration:0.1', t)
js.append(f'tl.set("#pane",{{{FULL},borderRadius:0}},0);tl.set("#pipring",{{opacity:0}},0);tl.set(".sh",{{x:0,y:120,scale:1}},0);')
def zoom(a, b, f, t): ft(".zm", f'scale:{f}', f'scale:{t},duration:{r(b-a)},ease:"none"', a)

# ---------- 0.0 hook
zoom(0, 2.45, 1.0, 1.04); zoom(2.46, 4.32, 1.0, 1.04)
behind("b0", 0, 1.68, 280, "Consultants", 172, first=True)
behind("b1", 1.70, 3.22, 262, "not using", 208)
behind("b2", 3.24, 4.32, 272, "<v><i>its best</i></v>", 196)
words("c0", 0, 1.72, 1330, [("are", .78), ("using", .86), ("<v>AI</v>", 1.08)], 118)
clip("gauge", 1.75, 4.32, '<div class="gl"><span>What AI can do for you</span></div><div class="gb"><div id="gf"></div><div id="gr"></div></div><div class="gk"><span class="s">What you use</span><span id="gk2" class="v">Still on the table</span></div>', "gauge", "", 5)
ft("#gauge .in", 'opacity:0,y:50', 'opacity:1,y:0,duration:0.35,ease:"power4.out"', 1.76)
ft("#gf", 'scaleX:0', 'scaleX:1,duration:0.6,ease:"power3.out"', 2.0)
ft("#gr", 'scaleX:0', 'scaleX:1,duration:0.7,ease:"power3.inOut"', 3.2); ft("#gk2", 'opacity:0', 'opacity:1,duration:0.3', 3.5); s("pop", 2.0); s("whoosh", 3.4)
out("gauge", 4.32)
# ---------- 4.33 who is talking
to("#dim", 'opacity:0,duration:0.2', 4.28); zoom(4.333, 7.36, 1.0, 1.045)
clip("name", 4.4, 7.36, '<div class="nn">Ayan Choudhary</div><div class="nr" id="nr1"><em>Past</em><span>Strategy consultant</span></div><div class="nr" id="nr2"><em class="s2">Current</em><span><mark id="mk1">AI product manager</mark></span></div>', "name", "", 5)
ft("#name .in", 'opacity:0,y:120,rotationX:-35', 'opacity:1,y:0,rotationX:0,duration:0.5,ease:"back.out(1.4)"', 4.42); s("whoosh", 4.5)
ft("#nr1", 'opacity:0,x:-40', 'opacity:1,x:0,duration:0.3,ease:"power3.out"', 5.34); s("pop", 5.36)
ft("#nr2", 'opacity:0,x:-40', 'opacity:1,x:0,duration:0.3,ease:"power3.out"', 6.3); s("pop", 6.34)
ft("#mk1", 'backgroundSize:"0% 100%"', 'backgroundSize:"100% 100%",duration:0.45,ease:"power2.inOut"', 6.55)
out("name", 7.36)
# ---------- 7.37 the poster
clip("poster", 7.34, 8.93, '<img id="pim" src="assets/poster.png" alt=""><div id="pring"></div>', "poster", "", 7)
ft("#poster .in", 'opacity:0,y:900,rotation:9,scale:0.7', 'opacity:1,y:0,rotation:0,scale:1,duration:0.42,ease:"power4.out"', 7.35); s("whoosh", 7.42); s("thud", 7.6)
to("#poster .in", 'scale:1.3,x:120,y:290,duration:0.55,ease:"power3.inOut"', 7.88)
ft("#pring", 'clipPath:"inset(0 100% 0 0)"', 'clipPath:"inset(0 0% 0 0)",duration:0.4,ease:"power2.inOut"', 8.2)
out("poster", 8.93, .16)
# ---------- 8.9 friends at the firms
zoom(8.9, 11.5, 1.06, 1.0); zoom(11.5, 13.5, 1.0, 1.05)
words("c3", 9.1, 11.9, 1300, [("Working", 9.2), ("with", 9.6), ("friends", 10.2), ("in", 10.5), ("<v><i>management consulting</i></v>", 10.72)], 82)
chips = ""
for i, (f, t) in enumerate((("bcg", 11.98), ("mckinsey", 12.58), ("accenture", 12.95), ("pwc", 13.12))):
    chips += f'<div class="chip" id="g{i}"><img src="assets/logos/{f}.svg" alt=""></div>'
    ft(f"#g{i}", f'opacity:0,y:120,rotation:{(-8,8,6,-6)[i]},scale:0.7', 'opacity:1,y:0,rotation:0,scale:1,duration:0.4,ease:"back.out(1.7)"', t); s("pop", t+.02)
clip("logos", 11.92, 13.52, chips, "logos", "", 5); out("logos", 13.52, .1)

# ---------- agent screens
def card(id, a, b, inner, x, y, w, h=None, tilt=14):
    clip(id, a, b, inner, "card", f"left:{x}px;top:{y}px;width:{w}px"+(f";height:{h}px" if h else ""), 4)
    ft(f"#{id} .in", f'opacity:0,y:160,rotationX:{tilt},scale:0.9', 'opacity:1,y:0,rotationX:0,scale:1,duration:0.5,ease:"power4.out"', a); out(id, b)
vids = []
def vcard(id, a, b, src, x, y, w, h, tilt=14):
    # the clip wrapper carries no time of its own: the video does
    els.append(f'<div id="{id}" class="vcard" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="in"><video id="{id}v" class="clip" src="assets/{src}.mp4" muted playsinline data-start="{a}" data-duration="{r(b-a)}" data-track-index="6"></video></div></div>')
    js.append(f'tl.set("#{id} .in",{{opacity:0}},0);')
    ft(f"#{id} .in", f'opacity:0,y:160,rotationX:{tilt},scale:0.9', 'opacity:1,y:0,rotationX:0,scale:1,duration:0.5,ease:"power4.out"', a+.01); out(id, b)
def title(id, a, b, txt, y=300, size=96):
    clip(id, a, b, fmt(txt), "title", f"top:{y}px;font-size:{size}px", 5)
    ft(f"#{id} .in", 'opacity:0,y:60,clipPath:"inset(0 0 100% 0)"', 'opacity:1,y:0,clipPath:"inset(-20% -5% -20% -5%)",duration:0.4,ease:"power4.out"', a+.03); out(id, b)
SX, SW = 500, 520   # text column beside the picture-in-picture

# 01
pane(13.40, "pip")
title("t1", 13.6, 15.5, "Competitive <v><i>landscape</i></v>", 320, 92)
card("k1", 13.66, 15.5, '<img src="assets/ui/l_desk.png" alt="">', 50, 480, 980)
card("k2", 14.45, 15.5, '<img src="assets/ui/l_map.png" alt="">', 330, 720, 700); s("pop", 14.5)
words("c4", 14.1, 15.5, 1330, [("Your market,", 14.2), ("<v>mapped</v>", 14.75)], 84, x=SX, w=SW, align="left")

# 02 the problem, then the walkthrough
title("t2", 15.62, 17.95, "AI slop <s>remover</s>", 300, 128)
card("k3", 15.7, 17.95, '<img src="assets/ui/s_slide.png" alt=""><div id="h1" class="hl"></div><div id="h2" class="hl"></div><div id="scan"></div>', 50, 480, 980)
ft("#scan", 'y:0,opacity:1', 'y:585,duration:1.0,ease:"power1.inOut"', 16.15); to("#scan", 'opacity:0,duration:0.1', 17.15); s("whoosh", 16.4)
ft("#h1", 'scaleX:0', 'scaleX:1,duration:0.25,ease:"power2.out"', 16.45); ft("#h2", 'scaleX:0', 'scaleX:1,duration:0.25,ease:"power2.out"', 16.62); s("tick", 16.45); s("tick", 16.62)
words("c5", 16.6, 17.95, 1300, [("Unproven", 16.75), ("<s>claim</s>", 16.95), ("caught", 17.3)], 92, x=SX, w=SW, align="left")
vcard("v2", 17.967, 23.55, "w_slop", 40, 300, 1000, 673)
to("#v2v", 'scale:1.18,duration:1.6,ease:"power2.inOut"', 20.4); to("#v2v", 'scale:1.0,duration:0.5,ease:"power2.inOut"', 22.3)
words("c6", 18.0, 21.95, 1195, [("Managers", 18.2), ("spend", 18.6), ("<s>hours</s>", 19.26), ("checking", 19.75), ("every slide", 20.5), ("<s><i>by hand</i></s>", 21.0)], 88, x=SX, w=SW, align="left")
st = ""
for i, (w_, t) in enumerate((("Fabricated", 22.16), ("Hallucinated", 22.80))):
    st += f'<div class="stamp" id="st{i}"><span>{w_}</span><i class="strike" id="sk{i}"></i></div>'
    ft(f"#st{i}", 'opacity:0,scale:1.7,rotation:-7', f'opacity:1,scale:1,rotation:{(-3,2)[i]},duration:0.24,ease:"power4.in"', t-.1); s("thud", t+.12)
    ft(f"#sk{i}", 'scaleX:0', 'scaleX:1,duration:0.2,ease:"power2.out"', t+.32); s("tick", t+.35)
clip("stamps", 22.0, 23.55, st, "stamps", "", 5); out("stamps", 23.55)
clip("find", 19.0, 23.55, '<b>9</b><span>findings flagged in the sample deck</span>', "find", "", 6)
ft("#find .in", 'opacity:0,scale:0.5', 'opacity:1,scale:1,duration:0.4,ease:"back.out(1.8)"', 19.05); s("pop", 19.1); out("find", 23.55)

# 03 problem, what if, payoff
title("t3", 23.65, 26.8, "After <v><i>every meeting</i></v>", 300, 112)
card("k4", 23.75, 25.35, '<img src="assets/ui/m_call.png" alt=""><div id="h3" class="hl volt"></div>', 90, 470, 900)
ft("#h3", 'scaleX:0', 'scaleX:1,duration:0.4,ease:"power2.out"', 24.2)
words("c7", 23.85, 25.35, 1320, [("You get the", 23.95), ("<v>summary</v>", 24.1)], 92, x=SX, w=SW, align="left"); s("pop", 24.12)
STEPS = ["Re-listen to the recording", "Split decisions from maybes", "Build the storyline in PowerPoint", "Rebuild the cost model in Excel"]
rows = ""
for i, t in enumerate(STEPS):
    rows += f'<div class="row" id="rw{i}"><span class="ck" id="ck{i}"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span><span class="rt">{t}</span><span class="tag" id="tg{i}">by hand</span></div>'
    ft(f"#rw{i}", 'opacity:0,x:120', 'opacity:1,x:0,duration:0.35,ease:"power4.out"', 25.4+i*.17); s("tick", 25.45+i*.17)
    ft(f"#ck{i}", 'backgroundColor:"rgba(212,255,58,0)",scale:1', 'backgroundColor:"rgba(212,255,58,1)",scale:1.12,duration:0.2,ease:"power2.out"', 28.45+i*.22)
    ft(f"#ck{i} svg", 'opacity:0,scale:0', 'opacity:1,scale:1,duration:0.2,ease:"back.out(2)"', 28.48+i*.22); s("pop", 28.48+i*.22)
    to(f"#tg{i}", 'opacity:0,duration:0.15', 28.45+i*.22)
clip("rows", 25.35, 29.6, rows, "rows", "", 5); out("rows", 29.6)
words("c8", 25.4, 26.8, 1320, [("The rest is", 25.5), ("<s>all manual</s>", 26.1)], 92, x=SX, w=SW, align="left")
pane(26.62, "off", .18)
to("#rows", 'y:560,duration:0.5,ease:"power3.inOut"', 26.8)
words("c9", 26.85, 29.6, 350, [("What if", 26.95), ("an", 27.95), ("<v><i>AI agent</i></v>", 28.1), ("did it all?", 28.75)], 150); s("whoosh", 26.95)
vcard("v3", 29.633, 32.78, "w_meet", 40, 560, 1000, 673)
words("c10", 29.7, 32.78, 300, [("A very good", 30.15), ("<v><i>starting point</i></v>", 30.9)], 112)
dk = ""
for i, (n, ic, t) in enumerate((("Your deck", "P", 31.7), ("Your workbook", "X", 32.25))):
    dk += f'<div class="doc d{i}" id="dc{i}"><b>{ic}</b><span>{n}</span></div>'
    ft(f"#dc{i}", 'opacity:0,y:120,scale:0.7', 'opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.8)"', t); s("pop", t+.02)
clip("docs", 31.6, 32.78, dk, "docs", "", 5); out("docs", 32.78)

# 04
js.append('tl.set("#pane",{x:0,y:0,scale:1,borderRadius:0,opacity:0},32.70);tl.set("#fade,#tfade",{opacity:1},32.70);tl.set(".sh",{x:0,y:120,scale:1},32.70);tl.set("#dim",{opacity:0.62},32.70);tl.set("#pane",{opacity:1},32.79);')
zoom(32.8, 34.73, 1.0, 1.06)
behind("b4", 33.28, 34.72, 270, "Staffing", 220)
words("c11", 34.0, 34.74, 1330, [("is a", 34.05), ("<s>big problem</s>", 34.3)], 124)
pane(34.62, "pip", .35)
vcard("v4", 34.733, 36.58, "w_staff", 40, 480, 1000, 600)
title("t4", 34.8, 36.58, "Land the <v><i>next best</i></v> project", 320, 84)
words("c12", 34.9, 36.58, 1300, [("Every lead,", 35.0), ("<v>matched</v>", 35.4), ("to your CV", 35.75)], 88, x=SX, w=SW, align="left")

# ---------- 36.6 close: four agents become your first one
pane(36.45, "off", .15)
tiles = ""
TL = [("01", "Landscape", "l_desk", 60, 740), ("02", "AI slop", "s_audit", 550, 740), ("03", "Meeting", "m_call", 60, 1120), ("04", "Staffing", "st_people", 550, 1120)]
for i, (n, nm, im, x, y) in enumerate(TL):
    tiles += f'<div class="tile" id="tl{i}" style="left:{x}px;top:{y}px"><div class="ti" style="background-image:url(assets/ui/{im}.png)"></div><div class="tn"><b>{n}</b>{nm}</div></div>'
    ft(f"#tl{i}", f'opacity:0,x:{(-500,500,-500,500)[i]},y:{(-200,-200,300,300)[i]},rotation:{(-14,12,10,-12)[i]}', 'opacity:1,x:0,y:0,rotation:0,duration:0.5,ease:"power4.out"', 36.75+i*.16); s("pop", 36.95+i*.16)
    to(f"#tl{i}", f'x:{540-235-x},y:{960-180-y},scale:0.2,rotation:{(-30,30,24,-24)[i]},opacity:0,duration:0.5,ease:"power3.in"', 39.85+i*.04)
clip("tiles", 36.65, 40.5, tiles, "tiles", "", 4)
words("c13", 36.7, 39.9, 320, [("Use these", 36.9), ("<v><i>four agents</i></v>", 37.48), ("in your job", 38.2)], 114); s("whoosh", 40.1)
clip("own", 40.2, 42.44, '<div id="halo"></div><div class="o1" id="o1">Build your own</div><div class="o2" id="o2">first agent</div><div id="ul"></div>', "own", "", 5)
ft("#halo", 'opacity:0,scale:0.1', 'opacity:1,scale:1,duration:0.5,ease:"expo.out"', 40.3); s("thud", 40.35); to("#halo", 'scale:1.25,duration:1.5,ease:"none"', 40.85)
ft("#o1", 'opacity:0,y:80,scale:0.85', 'opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.6)"', 40.5); s("pop", 40.6)
ft("#o2", 'opacity:0,scale:1.5,filter:"blur(14px)"', 'opacity:1,scale:1,filter:"blur(0px)",duration:0.35,ease:"expo.out"', 41.46); s("thud", 41.5)
ft("#ul", 'scaleX:0', 'scaleX:1,duration:0.4,ease:"power3.inOut"', 41.85); out("own", 42.44, .2)

# ---------- 42.43 back to him, and out
js.append('tl.set("#pane",{x:0,y:0,scale:1,borderRadius:0},42.2);tl.set("#fade,#tfade",{opacity:1},42.2);tl.set(".sh",{x:0,y:120,scale:1},42.2);tl.set("#dim",{opacity:0.62},42.2);')
to("#pane", 'opacity:1,duration:0.3,ease:"power2.out"', 42.3); zoom(42.433, 47.0, 1.0, 1.05)
words("c14", 42.6, 44.5, 1330, [("You'll", 42.95), ("get", 43.3), ("<v>lots of</v>", 43.75)], 118)
behind("b5", 44.5, 45.32, 235, "improvement", 158)
behind("b6", 45.34, 46.95, 205, "<v><i>efficiency</i></v>", 206)
words("c15", 45.5, 46.95, 1330, [("from your", 46.1), ("own", 46.35), ("<v>workflows</v>", 46.6)], 104)
clip("end", 46.67, DUR, '<img class="badge" id="e0" src="assets/brand/wib-badge-volt-800.png" alt=""><div class="e1" id="e1">AI agents for</div><div class="e2" id="e2">Management</div><div class="e3" id="e3">Consultants</div><div class="e4" id="e4">Full episode on YouTube</div><img class="wm" id="e5" src="assets/brand/wib-wordmark-paper.png" alt="">', "end", "", 8)
ft("#end .in", 'clipPath:"circle(0% at 50% 100%)"', 'clipPath:"circle(130% at 50% 100%)",duration:0.6,ease:"power3.inOut"', 46.68); s("whoosh", 46.85)
for i, t in enumerate((46.85, 46.95, 47.02, 47.1, 47.25, 47.35)):
    ft(f"#e{i}", f'opacity:0,y:50' + (',rotation:-8' if i == 3 else ''), f'opacity:1,y:0,duration:0.4,ease:"power4.out"' + (',rotation:-1.5' if i == 3 else ''), t)
s("pop", 47.3)

F = "".join(f"@font-face{{font-family:'{a}';src:url('assets/fonts/{b}.woff2') format('woff2');font-weight:{c};font-style:{d}}}" for a, b, c, d in (
    ("Inter", "Inter-500-normal", 500, "normal"), ("Inter", "Inter-700-normal", 700, "normal"), ("Inter", "Inter-900-normal", 900, "normal"),
    ("Instrument Serif", "InstrumentSerif-400-italic", 400, "italic"), ("JetBrains Mono", "JetBrainsMono-700-normal", 700, "normal")))
CSS = F + """
:root{--ink:#0E0E10;--paper:#F2EFE6;--volt:#D4FF3A;--signal:#FF5B2E}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--ink)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--ink);font-family:'Inter',sans-serif;color:var(--paper)}
#bg{position:absolute;inset:-90px;background-image:radial-gradient(900px 700px at 50% 35%,rgba(212,255,58,.10),transparent 70%),linear-gradient(rgba(242,239,230,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(242,239,230,.05) 1px,transparent 1px);background-size:auto,90px 90px,90px 90px}
#pane{position:absolute;left:0;top:0;width:1080px;height:1500px;overflow:hidden;transform-origin:0 0;z-index:3;background:var(--ink)}
#pipring{position:absolute;left:54px;top:1184px;width:412px;height:567px;border-radius:32px;border:6px solid var(--volt);z-index:4}
.zm{position:absolute;inset:0;transform-origin:50% 42%}
.sh{position:absolute;left:0;top:0;width:1080px;height:1350px;transform-origin:0 0}.sh video{position:absolute;left:0;top:0;width:1080px;height:1350px}
#tfade{position:absolute;left:0;right:0;top:0;height:470px;background:linear-gradient(var(--ink) 25%,rgba(14,14,16,.6) 52%,rgba(14,14,16,0))}
#dim{position:absolute;left:0;top:0;width:1080px;height:1500px;background:var(--ink);opacity:.62}
#fade{position:absolute;left:0;right:0;bottom:-2px;height:420px;background:linear-gradient(rgba(14,14,16,0),rgba(14,14,16,.85) 48%,var(--ink) 92%)}
.behind{position:absolute;left:0;width:1080px;text-align:center;font-weight:900;letter-spacing:-.05em;line-height:1;white-space:nowrap}
.v{color:var(--volt)}.s{color:var(--signal)}
.ser{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;letter-spacing:-.02em;font-size:1.16em;line-height:.9}
.pill{position:absolute;left:60px;top:190px;z-index:9}
.pill .in{display:inline-flex;align-items:center;gap:16px;background:var(--volt);color:var(--ink);border-radius:60px;padding:14px 28px;font-weight:700;font-size:36px;letter-spacing:-.02em}
.pill b{font-family:'JetBrains Mono',monospace;background:var(--ink);color:var(--volt);border-radius:30px;padding:4px 16px;font-size:30px;margin-left:-12px}
.wipe{position:absolute;inset:0;z-index:10}.wipe .in{width:1080px;height:1920px;background:linear-gradient(100deg,transparent 0 12%,var(--signal) 12% 22%,var(--volt) 22% 78%,var(--paper) 78% 88%,transparent 88%)}
.words{position:absolute;font-weight:900;letter-spacing:-.04em;line-height:1.04;z-index:6}.words .w{display:inline-block}
.gauge{position:absolute;left:80px;top:1300px;width:920px;z-index:6}
.gl{font-weight:900;font-size:60px;letter-spacing:-.035em;margin-bottom:24px}
.gb{display:flex;height:64px;border-radius:32px;background:#2a2a2e;overflow:hidden}
#gf{width:24%;background:var(--signal);transform-origin:0 50%}#gr{flex:1;transform-origin:0 50%;background:repeating-linear-gradient(115deg,var(--volt) 0 18px,#b4dc22 18px 36px)}
.gk{display:flex;justify-content:space-between;font-weight:700;font-size:40px;letter-spacing:-.02em;margin-top:20px}
.name{position:absolute;left:80px;top:1275px;width:920px;perspective:1200px;z-index:6}
.name .in{background:var(--paper);color:var(--ink);border-radius:34px;padding:34px 44px;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.nn{font-weight:900;font-size:86px;letter-spacing:-.045em;line-height:1;margin-bottom:18px}
.nr{display:flex;align-items:baseline;font-weight:700;font-size:46px;letter-spacing:-.025em;padding:12px 0;border-top:2px solid rgba(14,14,16,.14)}
.nr em{font-style:normal;font-size:38px;width:190px;color:#66645c}.nr em.s2{color:#c23a12}
mark{background:linear-gradient(var(--volt),var(--volt)) no-repeat 0 0/0% 100%;color:inherit;padding:2px 12px;margin-left:-12px}
.poster{position:absolute;inset:0;z-index:7}.poster .in{position:absolute;left:0;top:0;width:1080px;height:1920px;background:var(--ink)}
#pim{position:absolute;left:0;top:285px;width:1080px}
#pring{position:absolute;left:40px;top:628px;width:790px;height:268px;border:9px solid var(--volt);border-radius:36px;transform:rotate(-1.5deg)}
.logos{position:absolute;left:60px;top:1275px;width:960px;z-index:6}.logos .in{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.chip{height:160px;background:var(--paper);border-radius:26px;display:flex;align-items:center;justify-content:center;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.chip img{max-width:74%;max-height:66%;display:block}#g0 img{max-height:90%}
.card,.vcard{position:absolute;perspective:1600px;z-index:2}
.card .in,.vcard .in{position:relative;border-radius:26px;overflow:hidden;box-shadow:0 0 0 4px rgba(212,255,58,.85),0 40px 100px rgba(0,0,0,.65)}
.vcard .in{width:100%;height:100%;background:#f5f1ea}.card img{display:block;width:100%}
.vcard video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;transform-origin:30% 40%}#v4v{object-position:100% 0;top:-4%;height:112%}
.title{position:absolute;left:50px;width:980px;font-weight:900;letter-spacing:-.045em;line-height:1;z-index:3;text-align:center;white-space:nowrap}
.hl{position:absolute;mix-blend-mode:multiply;transform-origin:0 50%;background:rgba(255,91,46,.42);border-bottom:6px solid var(--signal)}
#h1{left:176px;top:100px;width:682px;height:48px}#h2{left:176px;top:150px;width:530px;height:36px}
.hl.volt{background:rgba(160,210,20,.38);border-color:#7fae00}#h3{left:80px;top:86px;width:400px;height:88px}
#scan{position:absolute;left:0;top:0;width:100%;height:10px;background:var(--volt);box-shadow:0 0 50px 22px rgba(212,255,58,.55)}
.stamps{position:absolute;left:500px;top:1290px;width:540px;z-index:6}
.stamp{position:relative;display:block;width:fit-content;font-weight:900;font-size:78px;letter-spacing:-.045em;line-height:1;color:var(--ink);background:var(--signal);padding:16px 26px 20px;margin-bottom:34px}
.strike{position:absolute;left:-14px;right:-14px;top:50%;height:9px;background:var(--paper);transform-origin:0 50%}
.find{position:absolute;left:500px;top:1005px;width:530px;z-index:6}.find .in{display:flex;align-items:center;gap:22px;background:var(--paper);color:var(--ink);border-radius:28px;padding:16px 28px;font-weight:700;font-size:35px;line-height:1.1;letter-spacing:-.02em}
.find b{font-weight:900;font-size:104px;line-height:.95;letter-spacing:-.05em;color:#c23a12}
.rows{position:absolute;left:60px;top:470px;width:960px;z-index:5}
.row{display:flex;align-items:center;gap:26px;background:#1b1b1f;border:2px solid rgba(242,239,230,.16);border-radius:26px;padding:26px 30px;margin-bottom:20px}
.ck{flex:none;width:58px;height:58px;border-radius:29px;border:4px solid rgba(242,239,230,.4)}.ck svg{display:block;width:100%;height:100%;fill:none;stroke:var(--ink);stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}
.rt{flex:1;font-weight:700;font-size:43px;letter-spacing:-.03em;white-space:nowrap}.tag{font-weight:700;font-size:30px;color:var(--ink);background:var(--signal);border-radius:20px;padding:6px 16px;white-space:nowrap}
.docs{position:absolute;left:40px;top:1290px;width:1000px;z-index:6}.docs .in{display:flex;gap:24px}
.doc{flex:1;display:flex;align-items:center;gap:22px;background:var(--paper);color:var(--ink);border-radius:28px;padding:26px;font-weight:900;font-size:48px;letter-spacing:-.035em;white-space:nowrap}
.doc b{width:80px;height:80px;border-radius:18px;display:grid;place-items:center;color:#fff;background:#c43e1c}.d1 b{background:#107c41}
.tiles{position:absolute;inset:0;z-index:4}.tiles .in{position:absolute;inset:0}
.tile{position:absolute;width:470px;height:360px;background:var(--paper);color:var(--ink);border-radius:30px;overflow:hidden;box-shadow:0 0 0 4px var(--volt),0 30px 80px rgba(0,0,0,.5)}
.ti{height:258px;background-size:cover;background-position:0 0}.tn{display:flex;align-items:center;gap:16px;padding:20px 24px;font-weight:900;font-size:46px;letter-spacing:-.035em;line-height:1.2}
.tn b{font-family:'JetBrains Mono',monospace;font-size:30px;background:var(--ink);color:var(--volt);border-radius:24px;padding:4px 14px}
.own{position:absolute;inset:0;z-index:5}.own .in{position:absolute;inset:0;text-align:center}
#halo{position:absolute;left:90px;top:470px;width:900px;height:900px;border-radius:450px;background:radial-gradient(rgba(212,255,58,.34),rgba(212,255,58,.08) 55%,transparent 70%)}
.o1{position:absolute;left:0;width:100%;top:720px;font-weight:900;font-size:138px;letter-spacing:-.05em;line-height:1}.o2{position:absolute;left:0;width:100%;top:860px;font-family:'Instrument Serif',serif;font-style:italic;font-size:252px;letter-spacing:-.03em;line-height:1;color:var(--volt)}
#ul{position:absolute;left:150px;top:1130px;width:780px;height:14px;background:var(--signal);transform-origin:0 50%;border-radius:7px}
.end{position:absolute;inset:0;z-index:8}.end .in{position:absolute;inset:0;background-color:var(--ink);background-image:linear-gradient(rgba(242,239,230,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(242,239,230,.05) 1px,transparent 1px);background-size:90px 90px;text-align:center}
.badge{position:absolute;left:420px;top:300px;width:260px;border-radius:50%}
.e1{position:absolute;left:0;width:100%;top:600px;font-weight:900;font-size:120px;letter-spacing:-.045em}.e2{position:absolute;left:0;width:100%;top:725px;font-family:'Instrument Serif',serif;font-style:italic;font-size:196px;line-height:1;color:var(--volt);letter-spacing:-.02em}
.e3{position:absolute;left:120px;width:840px;top:935px;background:var(--signal);color:var(--ink);font-weight:900;font-size:138px;letter-spacing:-.05em;line-height:1;padding:14px 0 24px}
.e4{position:absolute;left:250px;width:580px;top:1190px;background:var(--volt);color:var(--ink);font-weight:700;font-size:44px;border-radius:50px;padding:20px 0;letter-spacing:-.02em}.wm{position:absolute;left:330px;top:1360px;width:420px}
"""
def cut(id, a, d, src): return f'<video id="{id}" class="clip" src="assets/{src}.webm" muted playsinline data-start="{a}" data-duration="{d}" data-track-index="12"></video>'
html = f"""<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="bg"></div>
<div id="pane"><div class="zm"><div class="sh"><video id="face" class="clip" src="assets/face.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="0"></video></div></div>
<div id="dim"></div><div id="tfade"></div>
{chr(10).join(beh)}
<div class="zm" id="cuts"><div class="sh">{cut("cutA",0,4.333,"cut_hook")}{cut("cutB",32.8,2.0,"cut_staff")}{cut("cutC",42.433,4.6,"cut_close")}</div></div>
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
open("index.html", "w").write(html); json.dump(sorted(sfx, key=lambda q: q[1]), open("sfx.json", "w"))
print(len(els), "elements", len(sfx), "cues")
