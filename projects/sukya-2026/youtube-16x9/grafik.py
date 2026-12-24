# Intro & outro SUKYA: piktogram manusia gaya sukan, warna biru/kuning/merah/hijau atas biru tua
import json,numpy as np
from scipy.interpolate import CubicSpline
B,Y,R,G,W='#1b8fe6','#ffc629','#e4032e','#00a551','#ffffff';WR=[B,Y,R,G]
r=lambda x:round(float(x),3)
# --- pelari: rangka bersendi, satu kitaran = 0.5s ---
def spl(v,n=16):
    x=np.arange(len(v)+1);c=CubicSpline(x,list(v)+[v[0]],bc_type='periodic');return [r(q) for q in c(np.linspace(0,len(v),n+1))]
TH=[-30,0,28,24,-14,-60,-62,-44];SH=[12,22,14,74,112,96,48,16];roll=lambda a,k:a[k:]+a[:k]
ARM=[-(0.85*q)-14 for q in roll(TH,0)];FO=[-88-18*np.cos(2*np.pi*(i-1)/8) for i in range(8)]
bob=[0,5,0,-9,0,5,0,-9]
KIT={'pd':TH,'bd':SH,'pj':roll(TH,4),'bj':roll(SH,4),'ld':[q for q in ARM],'hd':FO,'lj':roll(ARM,4),'hj':roll(FO,4)}
def limb(i,a,b,x,y,l1,l2,w,col,kaki,gar=''):
    u=lambda d:f'<path class="u" d="{d}" style="stroke:{gar};stroke-width:{w+18}px"/>' if gar else ''
    f=f'<path d="M0 {l2}h{26}" />' if kaki else ''
    return f'<g transform="translate({x} {y})"><g id="{i}{a}">{u(f"M0 8V{l1}")}<path d="M0 0V{l1}"/><g transform="translate(0 {l1})"><g id="{i}{b}">{u(f"M0 0V{l2}")}<path d="M0 0V{l1 if False else l2}"/><path d="M0 {-l1*.0}V0"/>{f}</g></g></g></g>'.replace('<path','<path stroke="%s" stroke-width="%d"'%(col,w))
def pelari(i,c1=W,c2='#9fd0f7'):
    return f'''<svg class="lari" id="{i}" viewBox="-190 -270 380 540"><g id="{i}bob" fill="none" stroke-linecap="round" stroke-linejoin="round">
{limb(i,'lj','hj',20,-128,70,64,30,c2,0)}{limb(i,'pj','bj',-22,20,96,96,38,c2,1)}
{limb(i,'pd','bd',-14,20,96,96,38,c1,1)}<path d="M20 -122 -14 14" stroke="{c1}" stroke-width="62"/><circle cx="58" cy="-206" r="37" fill="{c1}"/>
{limb(i,'ld','hd',18,-124,72,66,30,c1,0,'#16398f')}</g></svg>'''
def larijs(i,a,b):
    n=max(1,int(np.ceil((b-a)/.5)));o=''
    for k,v in KIT.items():
        s=spl(v);o+=f'tl.fromTo("#{i}{k}",{{rotation:{s[0]},svgOrigin:"0 0"}},{{keyframes:{json.dumps([dict(rotation=q) for q in s[1:]])},ease:"none",duration:.5,repeat:{n-1}}},{a});'
    s=spl(bob);return o+f'tl.fromTo("#{i}bob",{{y:{s[0]}}},{{keyframes:{json.dumps([dict(y=q) for q in s[1:]])},ease:"none",duration:.5,repeat:{n-1}}},{a});\n'
# --- piktogram statik ---
def pik(paths,h,extra=''): return f'<svg viewBox="0 0 220 220"><g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">'+''.join(f'<path d="{d}" stroke-width="{w}"/>' for d,w in paths)+f'</g><circle cx="{h[0]}" cy="{h[1]}" r="17" fill="#fff"/>{extra}</svg>'
PK=[pik([('M120 72 92 122',30),('M122 70 158 62 190 42',14),('M116 70 84 54 60 74',14),('M94 124 142 128 184 112',18),('M92 126 132 154 176 150',18)],(140,40)),
pik([('M96 84 92 134',30),('M98 80 128 70 138 38',14),('M94 80 62 68 48 42',14),('M94 136 126 162 120 202',18),('M90 136 62 166 28 176',18),('M138 38 150 22',7)],(98,50),'<ellipse cx="163" cy="10" rx="13" ry="18" transform="rotate(40 163 10)" fill="none" stroke="#fff" stroke-width="6"/><circle cx="202" cy="34" r="6" fill="#fff"/>'),
pik([('M66 84 92 134',30),('M66 82 102 100 138 92',14),('M94 136 134 148 170 182',18),('M92 138 112 170 146 200',18),('M8 116 214 78',8)],(54,52)),
pik([('M92 82 88 134',30),('M94 82 124 106 150 84',14),('M90 82 60 104 72 130',14),('M90 136 124 160 124 202',18),('M86 136 56 164 40 202',18),('M150 84 158 76',8)],(90,48),'<circle cx="168" cy="64" r="17" fill="#fff"/><circle cx="204" cy="48" r="8" fill="#fff"/>')]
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
rng=np.random.RandomState(5)
SR=[(int(rng.randint(120,760)),int(rng.randint(160,420)),r(rng.uniform(0,1.1)),r(rng.uniform(.28,.42))) for _ in range(16)]
def intro(D,trk):
    h=f'''<div id="intro" class="clip" data-start="0" data-duration="{r(D+.45)}" data-track-index="{trk}"><div id="iw"><div class="biru"></div>
{''.join(f'<div class="sr" id="sr{i}" style="top:{y}px;left:0;width:{w}px"></div>' for i,(y,w,_,_) in enumerate(SR))}{garis('gl',842)}
<div id="lp" style="position:absolute;left:700px;top:112px;width:520px;height:740px">{pelari('pA').replace('class="lari"','class="lari" style="width:520px;height:740px;left:0;top:0"')}</div>
{''.join(f'<div class="pn" id="pn{i}" style="left:{-90+i*500}px;width:{560 if i<3 else 800}px;background:{WR[i]}">{PK[i] if i!=1 else PK[i].replace("#fff","#10296f")}</div>' for i in range(4))}
<div id="kad"><div class="biru"></div>
<div class="br" style="top:150px;height:240px;font-size:236px;line-height:240px"><b id="k1">SUKAN ANAK YATIM</b></div>
<div class="br" style="top:392px;height:250px;font-size:270px;line-height:250px;color:{Y}"><b id="k2">2026</b></div>
<div class="tp" id="k3" style="left:660px;top:668px;width:600px;background:{R}">KALI KE-13</div>
<div class="tp" id="k4" style="left:232px;top:818px;width:460px;background:{W};color:#10296f">IPOH, PERAK</div>
<div class="tp" id="k5" style="left:714px;top:818px;width:974px;background:{B}">19 HINGGA 22 DISEMBER 2026</div></div>
<div id="lg"><div class="biru"></div>{garis('gm',888)}
<div id="lq" style="position:absolute;left:130px;top:150px;width:490px;height:697px">{pelari('pB',Y,'#e9a100').replace('class="lari"','class="lari" style="width:490px;height:697px;left:0;top:0"')}</div>
<div class="br" style="left:640px;right:60px;top:180px;height:380px;font-size:450px;line-height:380px;text-align:left"><b id="l1">SUKYA</b></div>
<div class="br" style="left:640px;right:60px;top:556px;height:290px;font-size:346px;line-height:290px;color:{Y};text-align:left"><b id="l2">2026</b></div></div>
<div id="kl" style="position:absolute;inset:0;background:#fff;opacity:0"></div></div>{reben('ra')}</div>
'''
    j='gsap.set("#kad,#lg",{autoAlpha:0});gsap.set(".pn",{skewX:-8,yPercent:104});gsap.set(".tp",{skewX:-10});gsap.set(".rb",{x:-3400,skewX:-20});\n'
    j+='tl.fromTo(".gl",{scaleX:0,transformOrigin:"0 50%"},{scaleX:1,duration:.6,stagger:.07,ease:"power3.out"},0);'
    for i,(y,w,a,d) in enumerate(SR): j+=f'tl.fromTo("#sr{i}",{{x:2100,opacity:.5}},{{x:-900,opacity:.5,duration:{d},ease:"none",repeat:{int((1.7-a)/d)}}},{a});'
    j+='tl.fromTo("#lp",{x:-1500},{x:0,duration:1.05,ease:"power2.out"},.05);tl.to("#lp",{x:60,duration:.9,ease:"none"},1.1);'+larijs('pA',0,2.5)
    for i in range(4): t=1.5+i*.5;j+=f'tl.to("#pn{i}",{{yPercent:0,duration:.34,ease:"power4.out"}},{t-.04});tl.fromTo("#pn{i} svg",{{scale:.3,rotation:-14}},{{scale:1,rotation:0,duration:.42,ease:"back.out(1.8)"}},{t});tl.to("#pn{i} svg",{{scale:1.07,duration:{r(3.6-t-.42)},ease:"none"}},{r(t+.42)});'
    j+='tl.to(".pn",{yPercent:-106,duration:.36,stagger:.04,ease:"power3.in"},3.58);tl.set("#kad",{autoAlpha:1},3.56);tl.set("#lp,.gl,.sr",{autoAlpha:0},3.56);'
    j+='tl.fromTo("#k1",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},3.95);tl.fromTo("#k2",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},4.2);'
    j+='tl.fromTo("#k3",{scaleX:0},{scaleX:1,duration:.32,ease:"power3.out"},4.5);tl.fromTo("#k4",{x:-1300},{x:0,duration:.42,ease:"power4.out"},4.9);tl.fromTo("#k5",{x:1500},{x:0,duration:.42,ease:"power4.out"},5);tl.fromTo("#kad",{scale:1},{scale:1.035,duration:2.4,ease:"none"},3.95);'
    j+='tl.to("#kl",{opacity:1,duration:.1,ease:"power2.in"},6.4);tl.set("#kad",{autoAlpha:0},6.5);tl.set("#lg",{autoAlpha:1},6.5);tl.to("#kl",{opacity:0,duration:.4,ease:"power2.out"},6.5);'
    j+='tl.fromTo("#lq",{x:-900},{x:0,duration:.6,ease:"power3.out"},6.45);tl.fromTo("#l1",{xPercent:70,opacity:0},{xPercent:0,opacity:1,duration:.42,ease:"power4.out"},6.52);tl.fromTo("#l2",{yPercent:106},{yPercent:0,duration:.42,ease:"power4.out"},6.75);tl.fromTo(".gm",{scaleX:0,transformOrigin:"0 50%"},{scaleX:1,duration:.55,stagger:.06,ease:"power3.out"},6.5);'+larijs('pB',6.45,D+.05)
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
