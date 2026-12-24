import json
D=json.load(open('yt/scenes.json'));P=D['scenes'];r=lambda f:round(f/60,4)
end=P[-1]['start']+P[-1]['frames'];TOT=end+round(D['kad']*60)
v=''.join(f'<video id="v{s["id"]}" class="clip shot" src="assets/{s["id"]}.mp4" muted playsinline data-start="{r(s["start"])}" data-duration="{r(s["frames"])}" data-track-index="0"></video>\n' for s in P)
te=r(P[0]['frames']);e=r(end-34)
html=f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/><title>SUKYA 2026</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Barlow Condensed";font-weight:800;src:url(assets/barlow-condensed-latin-800-normal.woff2) format("woff2")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Barlow Condensed",sans-serif;font-weight:800;color:#fff}}
.shot{{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}}
#title{{position:absolute;right:84px;top:56px;z-index:6;overflow:hidden}}
#title b{{display:block;font-size:210px;line-height:200px;white-space:nowrap;text-shadow:0 4px 24px rgba(20,6,6,.7)}}
#end{{position:absolute;inset:0;z-index:8}}
#p1,#p2,#p3{{position:absolute;inset:0}}#p1{{background:#a97a2b}}#p2{{background:#9e1c20}}#p3{{background:#fff}}
#card{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:90px}}
#card img{{width:620px;height:auto;display:block}}
#card .rule{{width:10px;height:470px;background:#a97a2b}}
#card .ev{{overflow:hidden}}
#card .ev b{{display:block;color:#9e1c20;font-size:270px;line-height:236px;white-space:nowrap}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOT)}" data-width="1920" data-height="1080">
{v}<audio id="bunyi" src="assets/bunyi-asal.wav" data-start="0" data-duration="{r(TOT)}" data-track-index="1" data-volume="1"></audio>
<div id="title" class="clip" data-start="0" data-duration="{te}" data-track-index="2"><b id="t1">SUKYA 2026</b></div>
<div id="end" class="clip" data-start="{e}" data-duration="{round(r(TOT)-e,4)}" data-track-index="3"><div id="p1"></div><div id="p2"></div><div id="p3"></div>
<div id="card"><img id="e3" src="assets/logo-camar.png" alt="CAMAR"/><div class="rule" id="e2"></div><div class="ev"><b id="e1">SUKYA<br/>2026</b></div></div></div>
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}}),e={e};
tl.fromTo("#t1",{{yPercent:105}},{{yPercent:0,duration:.5,ease:"power4.out"}},.25);
["#p1","#p2","#p3"].forEach((p,i)=>tl.fromTo(p,{{xPercent:-101}},{{xPercent:0,duration:.5,ease:"power3.inOut"}},e+i*.1));
tl.fromTo("#e3",{{opacity:0,scale:.95}},{{opacity:1,scale:1,duration:.5,ease:"power2.out"}},e+.6);
tl.fromTo("#e2",{{scaleY:0}},{{scaleY:1,duration:.45,ease:"power3.inOut"}},e+.75);
tl.fromTo("#e1",{{xPercent:-102}},{{xPercent:0,duration:.5,ease:"power4.out"}},e+.9);
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/yt/index.html','w').write(html);print(r(TOT),r(end))
