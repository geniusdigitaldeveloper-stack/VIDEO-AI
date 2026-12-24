# Intro & outro SUKYA: piktogram manusia gaya sukan, warna biru/kuning/merah/hijau atas biru tua
import json,numpy as np
from scipy.interpolate import CubicSpline
B,Y,R,G,W='#1b8fe6','#ffc629','#e4032e','#00a551','#ffffff';WR=[B,Y,R,G]
r=lambda x:round(float(x),3)
CSS=f'''
@font-face{{font-family:"BCI";font-weight:900;font-style:italic;src:url(assets/barlow-condensed-latin-900-italic.woff2) format("woff2")}}
@font-face{{font-family:"BCI";font-weight:800;font-style:italic;src:url(assets/barlow-condensed-latin-800-italic.woff2) format("woff2")}}
#intro,#outro{{position:absolute;inset:0;z-index:8;overflow:hidden;font-family:"BCI";font-style:italic;font-weight:900}}
.biru{{position:absolute;inset:0;background:radial-gradient(ellipse 1500px 1000px at 50% 38%,#1c47ad,#10296f 58%,#091846)}}
.lr{{position:absolute;left:-200px;width:2320px;height:22px}}
.sr{{position:absolute;height:8px;border-radius:4px;background:#fff}}
.lari{{position:absolute;overflow:visible}}
.pn{{position:absolute;top:-40px;height:1160px;width:560px;overflow:hidden}}.pn svg{{position:absolute;left:280px;top:50%;width:360px;height:360px;margin:-190px 0 0 -180px;overflow:visible}}
.rb{{position:absolute;left:-500px;width:2920px;height:278px}}
.br{{position:absolute;left:0;right:0;text-align:center;white-space:nowrap;overflow:hidden}}.br b{{display:inline-block;padding:0 30px;font-weight:900}}
.st{{position:absolute;height:16px}}
.tp{{position:absolute;height:112px;display:flex;align-items:center;justify-content:center;font-size:84px;line-height:112px;white-space:nowrap}}
'''
def reben(p): return ''.join(f'<div class="rb {p}" id="{p}{i}" style="top:{i*270-4}px;background:{c}"></div>' for i,c in enumerate(WR))
def garis(p,top): return ''.join(f'<div class="lr {p}" id="{p}{i}" style="top:{top+i*46}px;background:{c}"></div>' for i,c in enumerate(WR))
def lebar(p,x,y,w): return ''.join(f'<div class="st {p}" style="left:{x+i*(w/4)}px;top:{y}px;width:{w/4+1}px;background:{c}"></div>' for i,c in enumerate(WR))
def intro(D,trk):
    h=f"""<div id="intro" class="clip" data-start="0" data-duration="{r(D+.45)}" data-track-index="{trk}"><div id="iw"><div id="putih" style="position:absolute;inset:0;background:#fff"></div>
<div id="kad"><div class="biru"></div>
<div class="br" style="top:150px;height:240px;font-size:236px;line-height:240px"><b id="k1">SUKAN ANAK YATIM</b></div>
<div class="br" style="top:392px;height:250px;font-size:270px;line-height:250px;color:{Y}"><b id="k2">2026</b></div>
<div class="tp" id="k3" style="left:660px;top:668px;width:600px;background:{R}">KALI KE-13</div>
<div class="tp" id="k4" style="left:232px;top:818px;width:460px;background:{W};color:#10296f">IPOH, PERAK</div>
<div class="tp" id="k5" style="left:714px;top:818px;width:974px;background:{B}">19 HINGGA 22 DISEMBER 2026</div></div>
<div id="lg"><div class="biru"></div>{garis('gm',888)}
<div class="br" style="left:640px;right:60px;top:180px;height:380px;font-size:450px;line-height:380px;text-align:left"><b id="l1">SUKYA</b></div>
<div class="br" style="left:640px;right:60px;top:556px;height:290px;font-size:346px;line-height:290px;color:{Y};text-align:left"><b id="l2">2026</b></div></div>
<canvas id="fg" width="1920" height="1080" style="position:absolute;inset:0"></canvas>
<div id="kl" style="position:absolute;inset:0;background:#fff;opacity:0"></div></div>{reben('ra')}</div>
"""
    j='gsap.set("#kad,#lg",{autoAlpha:0});gsap.set(".tp",{skewX:-10});gsap.set(".rb",{x:-3400,skewX:-20});\n'
    # kanvas figura dipandu terus oleh masa garis masa: tepat pada setiap bingkai 60 fps
    j+=f'const fgv=document.getElementById("fg"),fp={{_t:0,get t(){{return this._t}},set t(v){{this._t=v;FIGURA.intro(fgv,v)}}}};FIGURA.intro(fgv,0);tl.fromTo(fp,{{t:0}},{{t:{D},duration:{D},ease:"none"}},0);'
    j+='tl.set("#kad",{autoAlpha:1},9.1);'
    j+='tl.fromTo("#k1",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},9.2);tl.fromTo("#k2",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},9.45);'
    j+='tl.fromTo("#k3",{scaleX:0},{scaleX:1,duration:.32,ease:"power3.out"},9.75);tl.fromTo("#k4",{x:-1300},{x:0,duration:.42,ease:"power4.out"},10);tl.fromTo("#k5",{x:1500},{x:0,duration:.42,ease:"power4.out"},10.1);tl.fromTo("#kad",{scale:1},{scale:1.035,duration:2.9,ease:"none"},9.1);'
    j+='tl.to("#kl",{opacity:1,duration:.1,ease:"power2.in"},11.9);tl.set("#kad",{autoAlpha:0},12);tl.set("#lg",{autoAlpha:1},12);tl.to("#kl",{opacity:0,duration:.4,ease:"power2.out"},12);'
    j+='tl.fromTo("#l1",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},12.02);tl.fromTo("#l2",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},12.25);tl.fromTo(".gm",{scaleX:0,transformOrigin:"0 50%"},{scaleX:1,duration:.55,stagger:.06,ease:"power3.out"},12);'
    D0=D-.42
    j+=f'tl.fromTo(".ra",{{x:-3400}},{{x:0,duration:.38,stagger:.03,ease:"power3.out"}},{r(D0)});tl.set("#iw",{{autoAlpha:0}},{r(D)});tl.to(".ra",{{x:3400,duration:.42,stagger:.03,ease:"power3.in"}},{r(D-.06)});\n'
    return h,j
def outro(o,T,trk):
    h=f'''<div id="outro" class="clip" data-start="{r(o)}" data-duration="{r(T-o)}" data-track-index="{trk}">{reben('rc')}<div id="ow"><div class="biru"></div>
<div id="tk"><div class="br" style="top:300px;height:200px;font-size:196px;line-height:200px"><b id="t1">SEKIAN,</b></div><div class="br" style="top:484px;height:270px;font-size:290px;line-height:270px;color:{Y}"><b id="t2">TERIMA KASIH</b></div>{lebar('ts',560,790,800)}</div>
<div id="ak">{garis('ga',62)}{garis('gb',858)}
<div class="br" style="top:252px;height:330px;font-size:372px;line-height:330px"><b id="a1">SUKYA <span style="color:{Y}">2026</span></b></div>
<div class="br" style="top:602px;height:150px;font-size:142px;line-height:150px"><b id="a2">SUKAN ANAK YATIM 2026</b></div>
<div class="kilat" id="kt"></div></div>
<div id="kf" style="position:absolute;inset:0;background:#fff;opacity:0"></div><div id="black" style="position:absolute;inset:0;background:#000;opacity:0"></div></div></div>
'''
    q=T-4.5
    j=f'gsap.set("#ow,#ak",{{autoAlpha:0}});gsap.set(".ts",{{skewX:-20}});tl.fromTo(".rc",{{x:-3400}},{{x:0,duration:.38,stagger:.03,ease:"power3.out"}},{r(o)});tl.set("#ow",{{autoAlpha:1}},{r(o+.5)});tl.set(".rc",{{zIndex:5}},{r(o)});tl.to(".rc",{{x:3400,duration:.42,stagger:.03,ease:"power3.in"}},{r(o+.45)});'
    a=o+.75
    j+=f'tl.fromTo("#t1",{{yPercent:106}},{{yPercent:0,duration:.42,ease:"power4.out"}},{r(a)});tl.fromTo("#t2",{{yPercent:106}},{{yPercent:0,duration:.45,ease:"power4.out"}},{r(a+.25)});tl.fromTo(".ts",{{scaleX:0,transformOrigin:"0 50%"}},{{scaleX:1,duration:.2,stagger:.12,ease:"power2.out"}},{r(a+.5)});tl.fromTo("#tk",{{scale:1}},{{scale:1.05,duration:{r(q-a)},ease:"none"}},{r(a)});'
    j+=f'tl.to("#kf",{{opacity:1,duration:.12,ease:"power2.in"}},{r(q-.12)});tl.set("#tk",{{autoAlpha:0}},{r(q)});tl.set("#ak",{{autoAlpha:1}},{r(q)});tl.to("#kf",{{opacity:0,duration:.5,ease:"power2.out"}},{r(q)});'
    j+=f'tl.fromTo("#a1",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"power4.out"}},{r(q)});tl.fromTo(".ga",{{x:2400}},{{x:0,duration:.6,stagger:.06,ease:"power3.out"}},{r(q+.1)});tl.fromTo(".gb",{{x:-2400}},{{x:0,duration:.6,stagger:.06,ease:"power3.out"}},{r(q+.1)});tl.fromTo("#a2",{{yPercent:106}},{{yPercent:0,duration:.45,ease:"power4.out"}},{r(q+.5)});tl.fromTo("#ak",{{scale:1}},{{scale:1.04,duration:4.4,ease:"none"}},{r(q)});'
    j+=f'tl.fromTo("#kt",{{x:-900}},{{x:2300,duration:1.1,ease:"sine.inOut"}},{r(q+1.6)});tl.to("#black",{{opacity:1,duration:.5,ease:"sine.in"}},{r(T-.55)});\n'
    return h,j
CSS+='.kilat{position:absolute;left:0;top:200px;width:260px;height:600px;transform:skewX(-20deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);mix-blend-mode:overlay}'
CSS+='#iw,#kad,#lg,#ow,#tk,#ak{position:absolute;inset:0}'
