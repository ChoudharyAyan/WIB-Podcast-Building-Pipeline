#version 300 es
precision highp float;
// Small platform-game style figure of Ayan: big head, short body, sneakers
out vec4 O; uniform vec2 R; uniform float T;
uniform vec4 HD;  // head yaw, pitch, roll, bob
uniform vec4 EY;  // blink, gazeX, gazeY, brow
uniform vec2 MO;  // open, smile
uniform vec3 HR,HL,KR,KL,TR,TL; // hands, knees, toes(ankles)
uniform vec3 PP;  // prop type (0,1 magnifier,2 gavel), prop angle, body yaw
uniform vec2 LN;  // torso lean x, z
#define PI 3.14159265
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float ell(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float cap2(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float cap(vec3 p,vec3 a,vec3 b,float r){return cap2(p,a,b,r,r);}
float rbox(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
vec2 mn(vec2 a,vec2 b){return a.x<b.x?a:b;}
// 1 skin 2 hair 3 eye 4 brow 5 frame 6 shirt 7 jeans 8 shoe 9 sole 10 collar 11 wood 12 metal 13 glass 14 nose 15 placket
vec3 bodySp(vec3 p){p.xz=rot(PP.z)*p.xz;return p;}
vec3 toHead(vec3 p){p-=vec3(LN.x,-.50+HD.w,LN.y);p.xy=rot(HD.z)*p.xy;p.yz=rot(HD.y)*p.yz;p.xz=rot(HD.x)*p.xz;p.y-=.50;return p;}
float skull(vec3 p){vec3 q=p;q.x=abs(q.x);float d=ell(p-vec3(0,.04,0),vec3(.62,.57,.56));d=smin(d,ell(p-vec3(0,-.23,.06),vec3(.49,.36,.45)),.22);d=smin(d,length(q-vec3(.27,-.20,.27))-.24,.16);return d;}
vec2 headMap(vec3 p){
  vec3 q=p;q.x=abs(q.x); vec2 r=vec2(skull(p),1.);
  float ear=ell(q-vec3(.625,-.05,-.02),vec3(.085,.135,.075)); ear=smax(ear,-ell(q-vec3(.68,-.045,.05),vec3(.045,.08,.05)),.03); r.x=smin(r.x,ear,.04);
  r=mn(r,vec2(ell(p-vec3(0,-.125,.585),vec3(.092,.078,.085)),14.));
  float ey=mix(.108,.012,EY.x); r=mn(r,vec2(ell(q-vec3(.205,.02-.02*EY.x,.512),vec3(.074,ey,.052)),3.));
  float by=.212+.05*EY.w; float br=cap2(q,vec3(.115,by+.028-.05*max(-EY.w,0.),.560),vec3(.215,by+.046,.540),.024,.030); br=smin(br,cap2(q,vec3(.215,by+.046,.540),vec3(.325,by+.0,.475),.030,.014),.02); r=mn(r,vec2(br,4.));
  // moustache and goatee as soft volume
  float mo=cap2(q,vec3(.012,-.222,.555),vec3(.10,-.232,.540),.021,.024); mo=smin(mo,cap2(q,vec3(.10,-.232,.540),vec3(.168,-.268,.495),.024,.008),.02); r=mn(r,vec2(mo,4.));
  // hair: cap plus a soft swept quiff made of a few big rounded locks
  float c=ell(p-vec3(0,.10,-.055),vec3(.675,.630,.620)); c=smax(c,-ell(p-vec3(.03,-.12,.60),vec3(.565,.51,.42)),.07); c=smax(c,-(p.y+.12+.42*smoothstep(-.05,.36,p.z)-.0),.06);
  float h=c; vec3 p0=p; p.y=p.y/.93+.012;
  h=smin(h,cap2(p,vec3(-.40,.50,.26),vec3(.02,.665,.33),.135,.185),.10);
  h=smin(h,cap2(p,vec3(.02,.665,.33),vec3(.42,.545,.22),.185,.125),.09);
  h=smin(h,cap2(p,vec3(.42,.545,.22),vec3(.585,.36,.16),.125,.060),.07);
  h=smin(h,cap2(p,vec3(-.40,.50,.26),vec3(-.57,.30,.17),.135,.060),.07);
  h=smin(h,cap2(p,vec3(-.30,.66,.02),vec3(.22,.735,.04),.160,.185),.09);
  h=smin(h,cap2(p,vec3(.22,.735,.04),vec3(.52,.52,-.06),.185,.130),.09);
  h=smin(h,ell(p-vec3(0,.44,-.33),vec3(.58,.36,.36)),.12);
  h=smin(h,cap2(p,vec3(-.10,.70,.44),vec3(-.30,.50,.505),.085,.030),.05);
  h+=.010*sin(p.x*21.+p.y*13.+sin(p.z*8.)*1.5)*smoothstep(.30,.55,p.y);
  r=mn(r,vec2(h*.86,2.)); p=p0;
  // glasses
  vec3 g=q-vec3(.212,.012,0.); float gz=p.z-(.638-.28*q.x*q.x); vec2 bx=abs(g.xy)-vec2(.160,.128)+.062; float rr=length(max(bx,0.))+min(max(bx.x,bx.y),0.)-.062;
  float fr=length(vec2(rr,gz))-.0165; fr=min(fr,cap(q,vec3(0,.052,.640),vec3(.055,.045,.636),.0165)); fr=min(fr,cap(q,vec3(.372,.055,.60),vec3(.615,.045,.02),.0155)); r=mn(r,vec2(fr*.9,5.));
  return r;}
float hand(vec3 p,float sd){p.x*=sd;float d=ell(p,vec3(.098,.105,.088));d=smin(d,cap2(p,vec3(-.06,.0,.03),vec3(-.108,.065,.06),.036,.032),.03);return d;}
vec2 map(vec3 P){
  vec3 p=bodySp(P); vec3 hp=toHead(p); float bd=length(hp-vec3(0,.1,0))-1.02; vec2 r=vec2(bd+.1,0.); if(bd<.1) r=headMap(hp);
  vec3 b=p; b.xz-=LN*smoothstep(-1.15,-.5,p.y); vec3 q=b;q.x=abs(q.x);
  r=mn(r,vec2(cap(b,vec3(0,-.45,0),vec3(0,-.62,0),.13),1.));
  float t=ell(b-vec3(0,-.86,0),vec3(.305,.33,.245)); t=smin(t,ell(b-vec3(0,-1.02,.0),vec3(.300,.22,.250)),.10); t=smin(t,cap(q,vec3(.10,-.655,0),vec3(.235,-.70,0),.105),.08);
  // arms: shoulder, elbow, hand
  for(int s=0;s<2;s++){ float sd=s==0?1.:-1.; vec3 S=vec3(sd*.265,-.715,0.),W=s==0?HR:HL; vec3 m=(S+W)*.5; float L=length(W-S); float bend=sqrt(max(.065-.25*L*L,.0012)); vec3 el=m+normalize(vec3(sd*.75,-.65,-.25))*bend;
    float a=smin(cap2(b,S,el,.100,.088),cap2(b,el,mix(el,W,.72),.088,.084),.04); t=smin(t,a,.035); vec3 wr=mix(el,W,.72); r=mn(r,vec2(smin(cap(b,wr,W,.052),hand(b-W-normalize(W-el)*.045,sd),.03),1.)); }
  r=mn(r,vec2(t,6.));
  r=mn(r,vec2(max(abs(b.x)-.026,max(t-.012,-b.z)),15.));
  // collar
  vec3 f=q-vec3(.098,-.600,.185); f.xy=rot(-.55)*f.xy; f.yz=rot(.55)*f.yz; r=mn(r,vec2(rbox(f,vec3(.072,.052,.018),.016),10.));
  // legs
  float pv=ell(b-vec3(0,-1.14,0.),vec3(.275,.15,.235)); for(int s=0;s<2;s++){ float sd=s==0?1.:-1.; vec3 H=vec3(sd*.135,-1.16,.02),K=s==0?KR:KL,A=s==0?TR:TL; float l=smin(cap2(p,H,K,.135,.118),cap2(p,K,mix(K,A,.86),.118,.110),.05); pv=smin(pv,l,.06);
    vec3 d=normalize(A-K); vec3 fz=normalize(vec3(sd*.18,0.,1.)-d*dot(vec3(sd*.18,0.,1.),d)); vec3 o=p-A-fz*.06; vec3 lx=normalize(cross(-d,fz)); vec3 u=vec3(dot(o,lx),dot(o,-d),dot(o,fz));
    float sh=ell(u-vec3(0,.015,.01),vec3(.120,.112,.190)); sh=smax(sh,-(u.y+.055),.02); r=mn(r,vec2(sh,8.)); r=mn(r,vec2(max(ell(u-vec3(0,-.02,.012),vec3(.130,.12,.200)),abs(u.y+.070)-.026),9.)); }
  r=mn(r,vec2(pv,7.));
  // props in the right hand
  if(PP.x>.5){ vec3 o=b-HR-vec3(0,0,.07); o.xy=rot(PP.y)*o.xy;
    if(PP.x<1.5){ r=mn(r,vec2(cap(o,vec3(0,-.08,0),vec3(0,.16,0),.030),11.)); vec3 c=o-vec3(0,.34,0); r=mn(r,vec2(length(vec2(length(c.xy)-.165,c.z))-.028,12.)); }
    else { r=mn(r,vec2(cap(o,vec3(0,-.10,0),vec3(0,.34,0),.028),11.)); vec3 c=o-vec3(0,.40,0); float hd=max(length(c.yz)-.105,abs(c.x)-.185)-.012; r=mn(r,vec2(hd,11.)); r=mn(r,vec2(max(length(c.yz)-.125,abs(abs(c.x)-.12)-.020)-.005,12.)); } }
  return r;}
vec3 nrm(vec3 p){vec2 e=vec2(.0012,-.0012);return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);}
float shd(vec3 o,vec3 d){float r=1.,t=.03;for(int i=0;i<32;i++){float h=map(o+d*t).x;r=min(r,7.*h/t);t+=clamp(h,.02,.14);if(r<.003||t>3.)break;}r=clamp(r,0.,1.);return r*r*(3.-2.*r);}
float aoc(vec3 p,vec3 n){float a=0.,s=1.;for(int i=1;i<6;i++){float h=.04*float(i);a+=(h-map(p+n*h).x)*s;s*=.72;}return clamp(1.-1.6*a,0.,1.);}
float spc(vec3 n,vec3 v,vec3 l,float g){return pow(max(dot(n,normalize(v+l)),0.),g);}
vec3 shade(vec3 P,vec3 rd,float id){
  vec3 n=nrm(P),v=-rd,p=bodySp(P),h=toHead(p); vec3 q=h;q.x=abs(q.x); vec3 al=vec3(.5); float gl=24.,ks=.12,sss=0.;
  if(id<1.5||id>13.5&&id<14.5){ al=vec3(.60,.315,.175); sss=1.; ks=.10;
    if(skull(h)<.06){
      if(id>13.) al=vec3(.63,.295,.165);
      al=mix(al,vec3(.72,.26,.155),smoothstep(.17,.02,length((q.xy-vec2(.335,-.155))*vec2(.85,1.1)))*.42*step(0.,h.z));
      // short beard along the jaw, goatee under the lip
      float jaw=smoothstep(-.20,-.36,h.y-.36*smoothstep(.30,.58,q.x)); float mouthGap=smoothstep(.135,.185,length((h.xy-vec2(0,-.295))*vec2(.80,1.25)));
      float bdv=jaw*mix(1.,mouthGap,step(0.,h.z))*smoothstep(-.35,-.1,h.z); al=mix(al,vec3(.085,.050,.036),bdv*.80); float gt=smoothstep(.215,.165,length((h.xy-vec2(0,-.47))*vec2(.85,1.15)))*mouthGap*step(0.,h.z); al=mix(al,vec3(.030,.020,.017),gt*.86);
      float soul=smoothstep(.040,.022,length((h.xy-vec2(0,-.410))*vec2(.8,1.)))*step(0.,h.z); al=mix(al,vec3(.05,.03,.02),soul*.6*0.);
      if(h.z>.1&&id<1.5){ vec2 m=h.xy-vec2(0,-.305); float w=.098+.030*MO.y; float yt=MO.y*2.4*m.x*m.x-.004; float u=1.-(m.x*m.x)/(w*w); float yb=yt-.014-MO.x*.125*sqrt(max(u,0.)); float aa=.005;
        float in1=smoothstep(-aa,aa,w-abs(m.x))*smoothstep(-aa,aa,yt+.004-m.y)*smoothstep(-aa,aa,m.y-yb); vec3 mc=vec3(.10,.012,.012); if(MO.x>.12){ mc=mix(mc,vec3(.95,.92,.86),smoothstep(-aa,aa,m.y-(yt-.030))); mc=mix(mc,vec3(.62,.12,.11),smoothstep(-aa,aa,(yb+.032)-m.y)*step(.35,MO.x)); } al=mix(al,mc,in1); if(in1>.5) sss=0.; } }
  } else if(id<2.5){ al=vec3(.020,.0155,.0165); gl=26.; ks=.20; }
  else if(id<3.5){ al=vec3(.016,.010,.008); gl=120.; ks=.9; vec2 e=vec2(h.x-sign(h.x)*.205,h.y-.02); vec2 g=vec2(EY.y,EY.z)*.03; float k=(1.-EY.x); al=mix(al,vec3(.13,.06,.03),smoothstep(.02,-.08,e.y)*k*.8); al=mix(al,vec3(2.4),k*smoothstep(.026,.020,length(e-vec2(.022,.042)-g))); al=mix(al,vec3(1.1),k*smoothstep(.013,.009,length(e-vec2(-.024,-.035)-g))); }
  else if(id<4.5){ al=vec3(.020,.0145,.013); ks=.05; }
  else if(id<5.5){ al=vec3(.16,.165,.18); gl=60.; ks=.5; }
  else if(id<6.5||id>9.5&&id<10.5||id>14.5){ // plaid shirt, same as the one on camera
    al=vec3(.030,.050,.062); vec2 u=vec2(p.x,p.y); if(abs(p.x)>.30) u=vec2(p.x*.7+p.y*.7,p.y*.7-p.x*.7); if(id>9.5&&id<10.5){u=rot(.5)*u;al*=1.5;} vec2 g=abs(fract(u*6.2)-.5); float ln=max(smoothstep(.055,.025,g.x),smoothstep(.055,.025,g.y)); vec2 g2=abs(fract(u*6.2+.5)-.5); al+=vec3(.012,.022,.028)*(smoothstep(.17,.13,g2.x)+smoothstep(.17,.13,g2.y)); al=mix(al,vec3(.30,.34,.30),ln*.55); ks=.03; if(id>14.5) al*=1.25; }
  else if(id<7.5){ al=vec3(.070,.125,.27); ks=.05; }
  else if(id<8.5){ al=vec3(.62,.95,.055); ks=.25; gl=40.; }
  else if(id<9.5){ al=vec3(.92,.90,.85); ks=.1; }
  else if(id<11.5){ al=vec3(.34,.135,.045); ks=.35; gl=50.; }
  else { al=vec3(.80,.50,.10); ks=.8; gl=70.; }
  vec3 L1=normalize(vec3(.50,.80,.95)),L2=normalize(vec3(-.9,.20,.6)),L3=normalize(vec3(-.8,.55,-.65)),L4=normalize(vec3(.9,.35,-.6));
  float s1=mix(.30,1.,shd(P+n*.012,L1)),ao=aoc(P,n); float nl=dot(n,L1);
  vec3 dif=max(vec3(nl),0.)*s1; if(sss>0.){vec3 w=vec3(.45,.22,.15);dif=mix(dif,max((vec3(nl)+w)/(1.+w),0.)*mix(vec3(s1),vec3(1.),vec3(.35,.12,.08)),.9);}
  vec3 c=al*dif*vec3(1.,.95,.87)*2.3; c+=al*max(dot(n,L2)*.55+.45,0.)*vec3(.62,.70,.90)*.75*ao; c+=al*(.55+.45*n.y)*vec3(.85,.88,.95)*.65*ao; c+=al*(.5-.5*n.y)*vec3(.6,.45,.35)*.35*ao;
  c+=vec3(1.,.96,.9)*spc(n,v,L1,gl)*ks*s1+vec3(.75,.85,1.)*spc(n,v,L2,gl)*ks*.35*ao;
  float fr=pow(1.-max(dot(n,v),0.),2.5); c+=vec3(.83,1.,.23)*max(dot(n,L3),0.)*(.10+.95*fr)*.60*ao; c+=vec3(1.,.86,.70)*max(dot(n,L4),0.)*(.10+.95*fr)*.60*ao; c+=vec3(.5,.55,.65)*fr*.10*ao;
  return c;}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec4 trace(vec2 uv){ vec3 ro=vec3(0.,-.10,8.5),ta=vec3(0.,-.46,0.); vec3 f=normalize(ta-ro),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f); vec3 rd=normalize(f*5.35+uv.x*r+uv.y*u); float t=6.6; vec2 m=vec2(0); bool hit=false;
  for(int i=0;i<120;i++){m=map(ro+rd*t);if(m.x<.0005*t*.3){hit=true;break;}t+=m.x*.85;if(t>10.5)break;}
  if(!hit) return vec4(0); vec3 c=shade(ro+rd*t,rd,m.y);
  c=aces(c*.62); return vec4(pow(c,vec3(1./2.2)),1.);}
void main(){vec4 s=vec4(0);for(int i=0;i<2;i++)for(int j=0;j<2;j++){vec2 o=(vec2(i,j)+.5)/2.-.5;s+=trace((2.*(gl_FragCoord.xy+o)-R)/R.y);}O=s/4.;}
