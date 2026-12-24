import json
D=json.load(open('plan/scenes.json'));P=D['scenes'];r=lambda t:round(round(t*30)/30,4);TOT=r(D['total']);T={s['id']:r(s['t']) for s in P}
v=''.join(f'<video id="v{s["id"]}" class="clip shot" src="assets/{s["id"]}.mp4" muted playsinline data-start="{r(s["t"])}" data-duration="{round(r(s["t"]+s["dur"])-r(s["t"]),4)}" data-track-index="0"></video>\n' for s in P)
end=r(P[-1]['t']+P[-1]['dur'])
LB=[('01','Malam pembukaan',2.6),('07','Pahang',1.8),('19','Olahraga',2.4),('24','Tarik tali',2.4),('28','Badminton',2.2),('31','Karom',2.2),('34','Badminton',2.2),('42','Dam',2.2),('47','Ping pong',2.2),('50','Dam',1.3),('51','Majlis penutup',2.4)]
l='';js=''
for i,(k,t,d) in enumerate(LB):
    a=r(T[k]+.1);e=r(a+d)
    l+=f'<div id="lb{i}" class="clip lab" data-start="{a}" data-duration="{round(e-a,4)}" data-track-index="2"><div class="bar"></div><div class="slab"><span>{t}</span></div></div>\n'
    js+=f'lab("#lb{i}",{a},{e});'
to=r(T['O4']-.1);te=T['01']
html=f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><title>SUKYA 2026</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Barlow Condensed";font-weight:700;src:url(assets/barlow-condensed-latin-700-normal.woff2) format("woff2")}}
@font-face{{font-family:"Barlow Condensed";font-weight:800;src:url(assets/barlow-condensed-latin-800-normal.woff2) format("woff2")}}
:root{{--merah:#9e1c20;--emas:#a97a2b}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Barlow Condensed",sans-serif;font-weight:800;color:#fff}}
.shot{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.lab{{position:absolute;left:64px;top:236px;height:92px;display:flex;z-index:5}}
.lab .bar{{width:14px;height:92px;background:var(--emas)}}
.lab .slab{{height:92px;background:var(--merah);padding:0 34px 0 26px;overflow:hidden;display:flex;align-items:center}}
.lab span{{font-size:62px;line-height:1;text-transform:uppercase;white-space:nowrap;display:block}}
#title{{position:absolute;left:64px;top:230px;width:952px;z-index:6}}
#title .ln{{overflow:hidden;height:236px}}
#title .ln b{{display:block;font-weight:800;font-size:290px;line-height:236px;text-shadow:0 4px 26px rgba(20,6,6,.55)}}
#title .sub{{display:inline-block;margin-top:14px;background:var(--merah);border-left:14px solid var(--emas);font-size:74px;line-height:1;padding:14px 30px 16px 26px;text-transform:uppercase}}
#end{{position:absolute;inset:0;z-index:8}}
#p1,#p2,#p3{{position:absolute;inset:0}}#p1{{background:var(--emas)}}#p2{{background:var(--merah)}}#p3{{background:#fff}}
#card{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:70px;padding-bottom:90px}}
#card .ev{{overflow:hidden;height:190px}}
#card .ev b{{display:block;color:var(--merah);font-size:212px;line-height:190px;font-weight:800;white-space:nowrap}}
#card .rule{{width:760px;height:12px;background:var(--emas)}}
#card img{{width:760px;height:auto;display:block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1080" data-height="1920">
{v}<audio id="bunyi" src="assets/bunyi-asal.wav" data-start="0" data-duration="{TOT}" data-track-index="1" data-volume="1"></audio>
<div id="title" class="clip" data-start="{to}" data-duration="{round(te-to,4)}" data-track-index="2"><div class="ln"><b id="t1">SUKYA</b></div><div class="ln"><b id="t2">2026</b></div><div class="sub" id="t3">Sukan Anak Yatim</div></div>
{l}<div id="end" class="clip" data-start="{r(end-.33)}" data-duration="{round(TOT-r(end-.33),4)}" data-track-index="3"><div id="p1"></div><div id="p2"></div><div id="p3"></div>
<div id="card"><div class="ev"><b id="e1">SUKYA 2026</b></div><div class="rule" id="e2"></div><img id="e3" src="assets/logo-camar.png" alt="CAMAR"/></div></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
function lab(id,a,e){{
 tl.fromTo(id+" .bar",{{scaleY:0}},{{scaleY:1,duration:.16,ease:"power3.out",transformOrigin:"50% 100%"}},a);
 tl.fromTo(id+" .slab",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.3,ease:"power4.out"}},a+.08);
 tl.fromTo(id+" span",{{x:-60}},{{x:0,duration:.36,ease:"power4.out"}},a+.08);
 tl.to(id,{{x:-1100,duration:.24,ease:"power3.in"}},e-.24);}}
const o={to};
tl.fromTo("#t1",{{x:-1000}},{{x:0,duration:.3,ease:"power4.out"}},o);
tl.fromTo("#t2",{{x:1000}},{{x:0,duration:.3,ease:"power4.out"}},o+.12);
tl.fromTo("#t3",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:.28,ease:"power4.out"}},o+.32);
{js}
const e={r(end-.33)};
["#p1","#p2","#p3"].forEach((p,i)=>tl.fromTo(p,{{yPercent:101}},{{yPercent:0,duration:.42,ease:"power3.inOut"}},e+i*.09));
tl.fromTo("#e1",{{yPercent:110}},{{yPercent:0,duration:.4,ease:"power4.out"}},e+.55);
tl.fromTo("#e2",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power3.inOut"}},e+.7);
tl.fromTo("#e3",{{opacity:0,scale:.94}},{{opacity:1,scale:1,duration:.5,ease:"power2.out"}},e+.85);
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/sukya/index.html','w').write(html);print(TOT,end)
