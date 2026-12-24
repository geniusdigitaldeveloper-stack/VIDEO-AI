import json,sys;sys.path.insert(0,'yt')
from gambar import KOL
D=json.load(open('yt/scenes.json'));P=D['scenes'];r=lambda x:round(x,4);h=.25
END=P[-1]['t']+P[-1]['dur'];TOT=END+D['outro']
# jenis transition: L=cahaya bocor, S=sapuan cahaya, Z=zum+bloom (tukar babak)
Z={'07','K1','20','T1','27','K2','32','35','TB','42','47','K3','56','61','K4'};K=[];n=0
for s in P[1:]:
    if s['id'] in Z: K.append('Z')
    else: K.append('LSR'[n%3]);n+=1
v='';js=''
for i,s in enumerate(P):
    a=0 if i==0 else s['t']-h;b=s['t']+s['dur']+(h if i<len(P)-1 else .5)
    if s['id'] in KOL:
        k=s['id'];v+=f'<div class="sh clip kol" id="s{k}" data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{6+i%2}"><img class="lt" id="{k}l" src="assets/{k}-latar.jpg" alt=""/>'
        for q,(_,(x,y,w,hh,rt),_c) in enumerate(KOL[k]): v+=f'<div class="pf" id="{k}p{q}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;z-index:{9 if q==0 else q+1}"><img src="assets/{k}-{q}.jpg" alt=""/></div>'
        v+='</div>\n';js+=f'T("{K[i-1]}","#s{P[i-1]["id"]}","#s{k}",{r(a)});KL("{k}",{json.dumps([c[1][4] for c in KOL[k]])},{r(s["t"])},{r(s["dur"])},{json.dumps([[c[1][0]+c[1][2]/2-960,c[1][1]+c[1][3]/2-540] for c in KOL[k]])},{"true" if k=="K4" else "false"});'
        continue
    v+=f'<div class="sh" id="s{s["id"]}"><video id="v{s["id"]}" class="clip" src="assets/{s["id"]}.mp4" muted playsinline data-start="{r(a)}" data-duration="{r(b-a)}" data-track-index="{i%2}"></video></div>\n'
    if i: js+=f'T("{K[i-1]}","#s{P[i-1]["id"]}","#s{s["id"]}",{r(a)});'
IC=dict(
lari='<g fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M57 31 46 56"/><path d="M57 32 72 44 86 36"/><path d="M55 32 37 34 28 48"/><path d="M46 56 64 66 60 90"/><path d="M46 56 36 74 14 75"/></g><circle cx="65" cy="15" r="9" fill="currentColor"/>',
tali='<g fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M24 38 14 62 24 86"/><path d="M14 62 4 84"/><path d="M24 40 40 48"/><path d="M76 38 86 62 76 86"/><path d="M86 62 96 84"/><path d="M76 40 60 48"/><path d="M34 48H66" stroke-width="5"/></g><circle cx="26" cy="24" r="8" fill="currentColor"/><circle cx="74" cy="24" r="8" fill="currentColor"/><path d="M44 48H56L50 66Z" fill="currentColor"/>',
bulu='<g transform="rotate(38 50 50)"><path d="M36 74H64V80A14 14 0 0 1 36 80Z" fill="currentColor"/><g fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M38 70 20 16"/><path d="M46 70 40 8"/><path d="M54 70 60 8"/><path d="M62 70 80 16"/><path d="M20 16 40 8 60 8 80 16"/><path d="M29 44H71"/></g></g>',
karom='<g fill="none" stroke="currentColor" stroke-width="7"><rect x="8" y="8" width="84" height="84" rx="9"/><circle cx="50" cy="50" r="17"/></g><g fill="currentColor"><circle cx="50" cy="50" r="6"/><circle cx="24" cy="24" r="7"/><circle cx="76" cy="24" r="7"/><circle cx="24" cy="76" r="7"/><circle cx="76" cy="76" r="7"/></g>',
dam='<rect x="8" y="8" width="84" height="84" rx="9" fill="none" stroke="currentColor" stroke-width="7"/><path fill="currentColor" d="M12 12H31V31H12ZM50 12H69V31H50ZM31 31H50V50H31ZM69 31H88V50H69ZM12 50H31V69H12ZM50 50H69V69H50ZM31 69H50V88H31ZM69 69H88V88H69Z"/>',
pong='<circle cx="40" cy="40" r="30" fill="currentColor"/><path d="M62 62 84 86" stroke="currentColor" stroke-width="15" stroke-linecap="round"/><circle cx="84" cy="22" r="9" fill="currentColor"/>')
svg=lambda k,c='',i='':f'<svg {f"id={chr(34)}{i}{chr(34)}" if i else ""} class="{c}" viewBox="0 0 100 100">{IC[k]}</svg>'
N=list(IC);big=''.join(svg(k,'big',f'b{i}') for i,k in enumerate(N));row=''.join(f'<div class="med" id="m{i}">{svg(k)}</div>' for i,k in enumerate(N))
lanes=''.join(f'<div class="lane" id="ln{i}" style="top:{i*180-2}px;background:{c}"></div>' for i,c in enumerate(['#a97a2b','#9e1c20','#c9973f','#8a1519','#a97a2b','#9e1c20']))
trk=''.join(f'<rect class="trk" id="k{i}" x="{20+i*30}" y="{20+i*30}" width="{1460-i*60}" height="{640-i*60}" rx="{320-i*30}" pathLength="100"/>' for i in range(5))
O=r(END-.25)
html=f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><title>SUKYA 2026</title>
<script src="assets/gsap.min.js"></script>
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
#title{{position:absolute;right:84px;top:56px;z-index:6;overflow:hidden}}
#title b{{display:block;font-size:210px;line-height:200px;white-space:nowrap;text-shadow:0 4px 24px rgba(20,6,6,.7)}}
.lt{{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}}
.pf{{position:absolute;opacity:0;box-shadow:0 14px 34px rgba(0,0,0,.45);border:8px solid #fff;overflow:hidden;background:#fff}}
.pf img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#outro{{position:absolute;inset:0;z-index:8;overflow:hidden}}
.lane{{position:absolute;left:-400px;width:2720px;height:184px}}
#bg{{position:absolute;inset:0;background:radial-gradient(ellipse 1300px 900px at 50% 42%,#b3252a,#8a1519 60%,#5e0c10)}}
#ph1{{position:absolute;inset:0}}
#ph1 .w{{position:absolute;left:130px;overflow:hidden;white-space:nowrap}}
#ph1 .w b{{display:block;font-weight:800}}
#w1{{top:212px;height:210px}}#w1 b{{font-size:252px;line-height:210px}}
#w2{{top:430px;height:210px}}#w2 b{{font-size:252px;line-height:210px}}
#w3{{top:648px;height:210px}}#w3 b{{font-size:252px;line-height:210px;color:#e9bd68}}
#disc{{position:absolute;left:1340px;top:305px;width:460px;height:460px;border-radius:50%;background:#fff;color:#9e1c20}}
#ring{{position:absolute;left:1295px;top:260px;width:550px;height:550px;overflow:visible}}

.big{{position:absolute;left:95px;top:95px;width:270px;height:270px;opacity:0}}
#ph2{{position:absolute;inset:0;opacity:0}}
#oval{{position:absolute;left:210px;top:60px;width:1500px;height:680px;overflow:visible}}
.trk{{fill:none;stroke:#fff;stroke-width:5;stroke-dasharray:100}}
#run{{fill:none;stroke:#ffe2a4;stroke-width:16;stroke-linecap:round;stroke-dasharray:7 93;filter:drop-shadow(0 0 14px #ffc75e)}}
#sk{{position:absolute;left:0;right:0;top:196px;display:flex;justify-content:center;height:262px;overflow:hidden}}
#sk b,#shine b{{font-size:316px;line-height:262px;display:block;letter-spacing:6px}}
#yr{{position:absolute;left:0;right:0;top:452px;height:140px;overflow:hidden;text-align:center}}
#yr b{{display:block;font-size:168px;line-height:140px;color:#e9bd68;letter-spacing:22px;text-indent:22px}}
#say{{position:absolute;left:0;right:0;top:772px;text-align:center;font-size:96px;line-height:96px;letter-spacing:8px;white-space:nowrap}}
#row{{position:absolute;left:0;right:0;top:900px;display:flex;justify-content:center;gap:52px}}
.med{{width:112px;height:112px;border-radius:50%;background:#fff;color:#9e1c20;padding:24px}}.med svg{{display:block;width:64px;height:64px}}
#shine{{position:absolute;left:0;right:0;top:196px;height:262px;display:flex;justify-content:center;--q:-30%;color:#ffd88a;-webkit-mask-image:linear-gradient(105deg,transparent calc(var(--q) - 9%),#000 var(--q),transparent calc(var(--q) + 9%));mask-image:linear-gradient(105deg,transparent calc(var(--q) - 9%),#000 var(--q),transparent calc(var(--q) + 9%))}}
#flash{{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#fff,#ffe1a6 40%,rgba(255,190,90,.0) 85%);opacity:0}}
#black{{position:absolute;inset:0;background:#000;opacity:0}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOT)}" data-width="1920" data-height="1080">
{v}<div class="fx" id="leak"></div><div class="fx" id="streak"></div><div class="fx" id="bloom"></div>
<audio id="muzik" src="assets/muzik.wav" data-start="0" data-duration="{r(TOT)}" data-track-index="5" data-volume="1"></audio>
<div id="title" class="clip" data-start="0" data-duration="{r(P[0]['dur']-.1)}" data-track-index="2"><b id="t1">SUKYA 2026</b></div>
<div id="outro" class="clip" data-start="{O}" data-duration="{r(TOT-O)}" data-track-index="3">
<div id="lanes">{lanes}</div><div id="bg"></div>
<div id="ph1"><div class="w" id="w1"><b>SUKAN</b></div><div class="w" id="w2"><b>ANAK YATIM</b></div><div class="w" id="w3"><b>2026</b></div>
<svg id="ring" viewBox="0 0 640 640"><circle id="rg" cx="320" cy="320" r="300" fill="none" stroke="#e9bd68" stroke-width="14" pathLength="100" stroke-dasharray="100"/></svg><div id="disc">{big}</div></div>
<div id="ph2"><svg id="oval" viewBox="0 0 1500 680">{trk}<rect id="run" x="65" y="65" width="1370" height="550" rx="275" pathLength="100"/></svg>
<div id="sk">{''.join(f'<b class="c">{c}</b>' for c in 'SUKYA')}</div><div id="shine">{''.join(f'<b>{c}</b>' for c in 'SUKYA')}</div><div id="yr"><b>2026</b></div>
<div id="say">SUKAN ANAK YATIM 2026</div><div id="row">{row}</div></div>
<div id="flash"></div><div id="black"></div></div>
</div>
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
tl.fromTo("#t1",{{yPercent:105}},{{yPercent:0,duration:.5,ease:"power4.out"}},.2);
tl.to("#t1",{{yPercent:-105,duration:.3,ease:"power3.in"}},{r(P[0]['dur']-.45)});
{js}
// OUTRO
const o={O};
tl.fromTo(".lane",{{x:-2900,skewX:-24}},{{x:0,skewX:-24,duration:.42,stagger:.035,ease:"power3.out"}},o);
tl.fromTo("#bg",{{opacity:0}},{{opacity:1,duration:.3}},o+.42);
const g=o+.75;
["#w1 b","#w2 b","#w3 b"].forEach((w,i)=>tl.fromTo(w,{{yPercent:104,skewX:-12}},{{yPercent:0,skewX:0,duration:.4,ease:"power4.out"}},g-.1+i*.5));
tl.fromTo("#disc",{{scale:0}},{{scale:1,duration:.45,ease:"back.out(1.6)"}},g-.15);
tl.fromTo("#rg",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:2.7,ease:"none"}},g);
for(let i=0;i<6;i++){{const t=g+i*.5;tl.fromTo("#b"+i,{{opacity:0,x:-190,rotation:-18}},{{opacity:1,x:0,rotation:0,duration:.2,ease:"power3.out"}},t);if(i<5)tl.to("#b"+i,{{opacity:0,x:190,rotation:14,duration:.14,ease:"power2.in"}},t+.38);
 if(i)tl.fromTo("#disc",{{scale:1.07}},{{scale:1,duration:.3,ease:"power2.out",immediateRender:false}},t);}}
const q=o+3.75;
tl.to("#flash",{{opacity:1,duration:.12,ease:"power2.in"}},q-.12);tl.set("#ph1",{{opacity:0}},q);tl.set("#ph2",{{opacity:1}},q);tl.to("#flash",{{opacity:0,duration:.6,ease:"power2.out"}},q);
tl.fromTo("#ph2",{{scale:1.08}},{{scale:1,duration:1.1,ease:"power3.out"}},q);
for(let i=0;i<5;i++)tl.fromTo("#k"+i,{{strokeDashoffset:i%2?-100:100}},{{strokeDashoffset:0,duration:.9,ease:"power2.inOut"}},q+i*.05);
tl.fromTo("#run",{{strokeDashoffset:0}},{{strokeDashoffset:-200,duration:3.7,ease:"power1.out"}},q+.3);
tl.fromTo("#sk .c",{{yPercent:i=>i%2?-104:104}},{{yPercent:0,duration:.5,stagger:.06,ease:"power4.out"}},q);
tl.fromTo("#yr b",{{yPercent:104}},{{yPercent:0,duration:.45,ease:"power4.out"}},q+.5);
tl.fromTo("#say",{{clipPath:"inset(0 50% 0 50%)"}},{{clipPath:"inset(0 0% 0 0%)",duration:.6,ease:"power3.out"}},q+1);
for(let i=0;i<6;i++)tl.fromTo("#m"+i,{{scale:0,y:60}},{{scale:1,y:0,duration:.4,ease:"back.out(1.7)"}},q+1.25+i*.08);
tl.fromTo("#shine",{{"--q":"-20%"}},{{"--q":"125%",duration:1.1,ease:"sine.inOut"}},q+2);
tl.to("#black",{{opacity:1,duration:.5,ease:"sine.in"}},{r(TOT-.55)});
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/yt/index.html','w').write(html);print('jumlah',r(TOT),'outro',r(END),'transition',dict((k,K.count(k)) for k in 'LSRZ'))
