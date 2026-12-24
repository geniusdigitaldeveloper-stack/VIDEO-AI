import json,sys;sys.path.insert(0,'yt')
from gambar import KOL,LUS
import grafik as GR
D=json.load(open('yt/scenes.json'));P=D['scenes'];r=lambda x:round(x,4);h=.25
END=P[-1]['t']+P[-1]['dur'];TOT=END+D['outro']
# jenis transition: L=cahaya bocor, S=sapuan cahaya, Z=zum+bloom (tukar babak)
Z={'07','K1','20','T1','27','K2','31','G178','G309','G321','K3','56','61','K4'};K=[];n=0
for s in P[1:]:
    if s['id'] in Z: K.append('Z')
    else: K.append('LSR'[n%3]);n+=1
v='';js=''
for i,s in enumerate(P):
    a=s['t']-h;b=s['t']+s['dur']+(h if i<len(P)-1 else .5)
    if s['id'] in LUS:
        k=s['id'];_,_,_,_,gx,gy,s0,s1=LUS[k];v+=f'<div class="sh clip" id="s{k}" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{6+i%2}"><img class="lt" id="{k}i" src="assets/{k}-1.jpg" alt=""/></div>\n'
        js+=f'T("{K[i-1]}","#s{P[i-1]["id"]}","#s{k}",{r(a)});tl.fromTo("#{k}i",{{x:{-gx},y:{-gy},scale:{s0}}},{{x:{gx},y:{gy},scale:{s1},duration:{r(b-a)},ease:"none"}},{r(a)});'
        continue
    if s['id'] in KOL:
        k=s['id'];v+=f'<div class="sh clip kol" id="s{k}" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{6+i%2}"><img class="lt" id="{k}l" src="assets/{k}-latar.jpg" alt=""/>'
        for q,(_,(x,y,w,hh,rt),_c) in enumerate(KOL[k]): v+=f'<div class="pf" id="{k}p{q}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;z-index:{9 if q==0 else q+1}"><img src="assets/{k}-{q}.jpg" alt=""/></div>'
        v+='</div>\n';js+=f'T("{K[i-1]}","#s{P[i-1]["id"]}","#s{k}",{r(a)});KL("{k}",{json.dumps([c[1][4] for c in KOL[k]])},{r(s["t"])},{r(s["dur"])},{json.dumps([[c[1][0]+c[1][2]/2-960,c[1][1]+c[1][3]/2-540] for c in KOL[k]])},{"true" if k=="K4" else "false"});'
        continue
    v+=f'<div class="sh" id="s{s["id"]}"><video id="v{s["id"]}" class="clip" src="assets/{s["id"]}.mp4" muted playsinline data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{i%2}"></video></div>\n'
    if i: js+=f'T("{K[i-1]}","#s{P[i-1]["id"]}","#s{s["id"]}",{r(a)});'
O=r(END-.25)
ih,ij=GR.intro(D['intro'],2);oh,oj=GR.outro(O,TOT,3)
html=f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><title>SUKYA 2026</title>
<script src="assets/gsap.min.js"></script>
<script src="assets/figura.js"></script>
<style>
@font-face{{font-family:"Barlow Condensed";font-weight:700;src:url(assets/barlow-condensed-latin-700-normal.woff2) format("woff2")}}
@font-face{{font-family:"Barlow Condensed";font-weight:800;src:url(assets/barlow-condensed-latin-800-normal.woff2) format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Barlow Condensed",sans-serif;font-weight:800;color:#fff}}
.sh{{position:absolute;inset:0;overflow:hidden;--p:140%;-webkit-mask-image:linear-gradient(100deg,#000 calc(var(--p) - 24%),transparent var(--p));mask-image:linear-gradient(100deg,#000 calc(var(--p) - 24%),transparent var(--p))}}
.sh video{{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}}
.fx{{position:absolute;inset:0;z-index:4;mix-blend-mode:screen;opacity:0;pointer-events:none}}
#leak{{width:2880px;left:-480px;background:radial-gradient(ellipse 620px 900px at 34% 40%,rgba(255,196,96,.95),rgba(255,120,36,.5) 45%,transparent 75%),radial-gradient(ellipse 420px 760px at 56% 70%,rgba(255,238,200,.9),rgba(255,160,64,.4) 50%,transparent 78%)}}
#streak{{width:900px;right:auto;left:0;top:-140px;bottom:-140px;background:linear-gradient(90deg,transparent,rgba(255,170,70,.35) 30%,rgba(255,244,214,.95) 50%,rgba(255,170,70,.35) 70%,transparent)}}
#bloom{{background:radial-gradient(ellipse 1300px 820px at 50% 50%,rgba(255,246,226,.95),rgba(255,184,92,.55) 45%,rgba(255,130,40,.12) 80%,transparent)}}
.lt{{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}}
.pf{{position:absolute;opacity:0;box-shadow:0 14px 34px rgba(0,0,0,.45);border:8px solid #fff;overflow:hidden;background:#fff}}
.pf img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
{GR.CSS}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOT)}" data-width="1920" data-height="1080">
{v}<div class="fx" id="leak"></div><div class="fx" id="streak"></div><div class="fx" id="bloom"></div>
<audio id="muzik" src="assets/muzik.wav" data-start="0" data-duration="{r(TOT)}" data-track-index="5" data-volume="1"></audio>
{ih}{oh}</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
gsap.set(".sh:not(#s{P[0]['id']})",{{opacity:0}});
function T(k,a,b,t){{const d=.5,e="sine.inOut";
 if(k=="L"){{tl.fromTo(b,{{opacity:0,scale:1.07}},{{opacity:1,scale:1,duration:d,ease:e}},t);tl.fromTo(a,{{scale:1}},{{scale:1.05,duration:d,ease:"sine.in",immediateRender:false}},t);
  tl.fromTo("#leak",{{x:-900,opacity:0}},{{x:0,opacity:1,duration:.32,ease:"sine.out",immediateRender:false}},t-.07);tl.to("#leak",{{x:900,opacity:0,duration:.42,ease:"sine.in"}},t+.25);}}
 if(k=="S"||k=="R"){{const L=k=="S";tl.set(b,{{opacity:1,"--p":"0%"}},t);tl.fromTo(b,{{"--p":"0%"}},{{"--p":"126%",duration:d,ease:"power1.inOut",immediateRender:false}},t);
  tl.fromTo(b,{{scale:1.06}},{{scale:1,duration:d+.1,ease:"sine.out",immediateRender:false}},t);
  tl.fromTo("#streak",{{x:-900,opacity:1,rotation:10}},{{x:2050,duration:d,ease:"power1.inOut",immediateRender:false}},t);tl.set("#streak",{{opacity:0}},t+d);
  if(!L){{tl.fromTo("#bloom",{{opacity:0}},{{opacity:.3,duration:.25,ease:"sine.out",immediateRender:false}},t);tl.to("#bloom",{{opacity:0,duration:.3,ease:"sine.in"}},t+.25);}}}}
 if(k=="Z"){{tl.fromTo(a,{{scale:1,filter:"blur(0px)"}},{{scale:1.28,filter:"blur(12px)",duration:d,ease:"power2.in",immediateRender:false}},t);
  tl.fromTo(b,{{opacity:0,scale:1.22,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:d+.1,ease:"power2.out"}},t+.04);
  tl.fromTo("#bloom",{{opacity:0}},{{opacity:.85,duration:.26,ease:"sine.in",immediateRender:false}},t);tl.to("#bloom",{{opacity:0,duration:.42,ease:"sine.out"}},t+.26);}}
 tl.set(a,{{opacity:0}},t+d);}}
// KOLAJ: setiap gambar muncul ikut rentak dari arah sendiri, bergerak perlahan, kemudian keluar satu-satu
function KL(k,rot,t,d,c,akhir){{const p="#"+k+"p",n=rot.length;
 tl.fromTo("#"+k+"l",{{scale:1.12}},{{scale:1.24,duration:d+.5,ease:"none"}},t-.25);
 rot.forEach((g,i)=>{{const m=Math.hypot(...c[i])||1,ux=c[i][0]/m,uy=c[i][1]/m,a=t+(i?.12+i*(akhir?.18:.25):0),z=i?.5:.55;
  tl.fromTo(p+i,{{opacity:0}},{{opacity:1,duration:.14,ease:"none"}},a);
  tl.fromTo(p+i,{{x:ux*620,y:uy*460,scale:.35,rotation:g*9}},{{x:0,y:0,scale:1,rotation:g,duration:z,ease:"back.out(1.35)"}},a);
  tl.fromTo(p+i+" img",{{scale:1.12}},{{scale:1,duration:akhir?1.9:d,ease:"sine.out"}},a);
  if(akhir&&i<2)return;
  const x=t+d-(akhir?2.05:.95)+(n-1-i)*.08;
  tl.to(p+i,{{x:-ux*60,y:-uy*40,scale:1.05,duration:.14,ease:"sine.out"}},x-.14);
  tl.to(p+i,{{x:ux*1500,y:uy*1050,scale:.8,rotation:-g*10,duration:.5,ease:"power2.in"}},x);
  tl.to(p+i,{{opacity:0,duration:.12,ease:"none"}},x+.4);}});
 if(akhir)[0,1].forEach(i=>{{tl.to(p+i,{{x:-c[i][0],y:-c[i][1]+(i?271:-271),scale:1.62,duration:.7,ease:"power3.inOut"}},t+d-1.75);tl.to(p+i+" img",{{scale:1.045,duration:1.4,ease:"none"}},t+d-1.05);}});}}
{js}
{ij}{oj}window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/yt/index.html','w').write(html);print('jumlah',r(TOT),'outro',r(END),'transition',dict((k,K.count(k)) for k in 'LSRZ'))
