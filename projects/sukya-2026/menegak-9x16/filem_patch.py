t=open('tigad/proj/filem.js').read()
def s(a,b):
    global t;assert t.count(a)==1,(t.count(a),a[:70]);t=t.replace(a,b)
s("const W=1920,H=1080,","const W=1080,H=1920,")
# pelari: kamera lebih tinggi & rapat supaya 4 lorong memenuhi skrin menegak
s("susun=[[2.9,3.75],[.95,2.0],[-1.0,.1],[-2.9,-1.45]]","susun=[[1.75,2.55],[.65,1.45],[-.45,.35],[-1.5,-.9]]")
s("ZE+1.05;","ZE+.9;")
s("C.fov=mix(mix(33,30,q),39,p);","C.fov=mix(mix(59,55,q),61,p);")
s("cz=z0+mix(mix(-1.1,-.35,q),.95,p);","cz=z0+mix(mix(-.3,0,q),.25,p);")
s("C.position.set(mix(mix(-10.6,-9.7,q),-8.9,p)+sx*.5,mix(mix(2.3,1.75,q),1.12,p)+sy,cz+mix(mix(-2.2,-.4,q),-1.5,p)+sx);C.lookAt(0,mix(1.12,1.18,p)+sy*.5,cz+sx);","C.position.set(mix(mix(-9.6,-8.8,q),-8.2,p)+sx*.5,mix(mix(4.6,3.9,q),2.9,p)+sy,cz+mix(mix(-1.6,-.3,q),-1.1,p)+sx);C.lookAt(0,mix(1.25,1.5,p)+sy*.5,cz+sx);")
# tajuk disusun menegak
s("PerspectiveCamera(30,W/H,.1,300)","PerspectiveCamera(50,W/H,.1,300)");s(",13.5,-17);T.add(m)",",18,-17);T.add(m)");s("PlaneGeometry(5.5,46)","PlaneGeometry(5.5,60)");s("translate(0,-23,0);m.position.set((i","translate(0,-30,0);m.position.set((i")
s("hentam(K.san,t,a+.0,{tengah:1,st:.03});hentam(K.th,t,a+.38,{tengah:1,st:.05});hentam(K.ke,t,a+1.0,{st:.018,z:4,d:.4});hentam(K.ipoh,t,a+1.75,{st:.016,z:4,d:.4});hentam(K.tar,t,a+2.05,{st:.012,z:4,d:.4});garis(t,a+.75,-1.02,13,.0);jalur.forEach(({m,f},i)=>{m.position.y=f.position.y=-.70-i*.055});",
"hentam(K.san,t,a+.0,{tengah:1,st:.03});hentam(K.aya,t,a+.12,{tengah:1,st:.025});hentam(K.th,t,a+.38,{tengah:1,st:.05});hentam(K.ke,t,a+1.0,{st:.018,z:4,d:.4});hentam(K.ipoh,t,a+1.75,{st:.016,z:4,d:.4});hentam(K.tar,t,a+2.0,{st:.014,z:4,d:.4});hentam(K.tar2,t,a+2.2,{st:.014,z:4,d:.4});garis(t,a+.75,-1.45,7.2,.075);")
s("garis(t,b+.5,-2.3,10,.1)}}","garis(t,b+.5,-2.75,7.2,.11)}}")
s("hentam(K.tk,t,.45,{tengah:1,st:.035});garis(t,.85,-1.75,10,.1);","hentam(K.tk,t,.42,{tengah:1,st:.035});hentam(K.tk2,t,.62,{tengah:1,st:.035});garis(t,.95,-3.45,7.2,.11);")
s("hentam(K.akh,t,b,{tengah:1,st:.045,z:11,ry:.8});hentam(K.akt,t,b+.55,{tengah:1,st:.02,z:5});garis(t,b+.9,-1.75,11.5,.1)}}","hentam(K.akh,t,b,{tengah:1,st:.045,z:11,ry:.8});hentam(K.akh2,t,b+.25,{tengah:1,st:.05,z:11});hentam(K.akt,t,b+.75,{tengah:1,st:.02,z:5});garis(t,b+1.05,-3.35,7.2,.11)}}")
s("siap(f,t>9.4?1-ss((t-9.4)/.5):1,","siap(f,0,");s("siap(f,ss((t-.1)/.6),ss((t-7.3)/.6))","siap(f,0,ss((t-7.3)/.6))")
s("g.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,W*.62)","g.createRadialGradient(W/2,H/2,H*.34,W/2,H/2,H*.62)")
i=t.index(" add('san'");j=t.index("return[K.san.userData.w")
t=t.replace('mix(15.4,14,eo(q/2.4,2))','mix(16.4,15.2,eo(q/2.4,2))').replace('mix(15.4,13.9,eo(q/4.5,1.6))','mix(16.6,15.4,eo(q/4.5,1.6))').replace('mix(15.4,14.2,t/b)','mix(16.6,15.6,t/b)')
i=t.index(" add('san'");j=t.index('return[K.san.userData.w')
t=t[:i]+""" // muat(k,teks,lebar sasaran,tinggi maks,...): saiz huruf dikira supaya muat lebar skrin
 const muat=(k,s,w,hm,m,si,y,o={})=>{const u=font.charToGlyph('H').getMetrics().yMax;let a=0;for(const c of s)a+=font.charToGlyph(c).advanceWidth/u+(o.sp??.012);add(k,s,Math.min(hm,w/a),m,si,0,y,o)};
 muat('san','SUKAN',7.1,2.0,perak,sisi,4.75,{sp:.03});muat('aya','ANAK YATIM',7.2,2,perak,sisi,2.75);muat('th','2026',7,1.95,emas,sisiE,.35,{sp:.05});
 muat('ke','KALI KE-13',7,.86,emas,sisiE,-2.6,{dep:.2,sp:.05});muat('ipoh','IPOH, PERAK',7,.72,perak,sisi,-3.95,{dep:.2,sp:.04});muat('tar','19 HINGGA 22',7,.72,perak,sisi,-5.0,{dep:.2,sp:.04});muat('tar2','DISEMBER 2026',7,.72,perak,sisi,-6.0,{dep:.2,sp:.04});
 muat('suk','SUKYA',7.2,2.6,perak,sisi,1.75,{sp:.03});muat('th2','2026',7.2,2.3,emas,sisiE,-1.15,{sp:.06});
 muat('sek','SEKIAN,',6.4,1.6,perak,sisi,2.75,{sp:.04});muat('tk','TERIMA',7.1,2.1,emas,sisiE,.45,{sp:.03});muat('tk2','KASIH',7.1,2.1,emas,sisiE,-1.9,{sp:.03});
 muat('akh','SUKYA',7.2,2.6,perak,sisi,2.3,{sp:.03});muat('akh2','2026',7.2,2.3,emas,sisiE,-.6,{sp:.06});muat('akt','SUKAN ANAK YATIM 2026',7.2,.8,emas,sisiE,-2.55,{dep:.22,sp:.04});
 """+"return[K.san.userData.w,K.aya.userData.w,K.suk.userData.w,K.tar2.userData.w]};\n"
open('tigad/proj/filem_m.js','w').write(t)
