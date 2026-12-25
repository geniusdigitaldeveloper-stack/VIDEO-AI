# Intro & outro sinematik 3D (dijana oleh tigad/filem.js) dimasukkan sebagai klip video
r=lambda x:round(float(x),3)
CSS="""
#intro,#outro{position:absolute;inset:0;z-index:8;overflow:hidden}
#intro video,#outro video{position:absolute;inset:0;width:1080px;height:1920px}
#kilat{position:absolute;inset:0;z-index:9;background:#fff;opacity:0;pointer-events:none}
"""
def intro(D,trk):
    h=f'''<div id="intro"><video id="vi" class="clip" src="assets/intro.mp4" muted playsinline data-start="0" data-duration="{r(D)}" data-track-index="{trk}"></video></div><div id="kilat"></div>'''
    j=f'''tl.set("#kilat",{{opacity:1}},{r(D-.034)});tl.set("#intro",{{opacity:0}},{r(D)});tl.to("#kilat",{{opacity:0,duration:.7,ease:"power2.out"}},{r(D)});'''
    return h,j
def outro(o,T,trk):
    a=r(o+.25) # klip bermula tepat pada rentak
    h=f'''<div id="outro"><video id="vo" class="clip" src="assets/outro.mp4" muted playsinline data-start="{a}" data-duration="{r(T-a)}" data-track-index="{trk}"></video></div>'''
    j=f'''gsap.set("#outro",{{opacity:0}});tl.fromTo("#kilat",{{opacity:0}},{{opacity:1,duration:.24,ease:"power2.in",immediateRender:false}},{r(a-.25)});tl.set("#outro",{{opacity:1}},{a});tl.set("#kilat",{{opacity:0}},{r(a+.02)});'''
    return h,j
