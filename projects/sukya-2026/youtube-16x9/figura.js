/* Figura sukan: dilukis sendiri sebagai rangka bersendi (tulang + tebal), gaya siluet melengkung. Setiap titik = [x,y,jejari]. */
(function(){
const D=Math.PI/180,sin=Math.sin,cos=Math.cos,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
// T=badan (pinggul->bahu), L=anggota [atas badan?, titik], P=alatan, W=pose sedia sebelum aksi
const F=[
{n:'golf',c:'#33339a',h:[195,198,39],T:[[116,420,37],[128,350,38],[158,290,38],[170,262,32]],
 L:{a:[1,[[172,262,26],[122,216,20],[92,165,16],[95,118,9]]],b:[1,[[150,268,24],[82,236,22],[32,206,18],[52,158,17],[95,120,9]]],c:[0,[[108,415,33],[98,490,31],[82,590,22],[50,706,5]]],d:[0,[[124,415,32],[118,500,28],[158,590,24],[245,688,5]]]},
 P:[['a','l',[[95,118,6],[285,38,6]]],['a','l',[[284,38,8],[300,50,15]]]],W:{T:9,a:[34,20],b:[24,16],c:[4,0],d:[-5,4]}},
{n:'boling',c:'#e5009b',h:[400,73,40],T:[[202,232,42],[262,166,42],[322,112,34]],
 L:{a:[1,[[322,112,34],[268,62,24],[190,40,17],[125,62,12]]],b:[1,[[330,112,34],[357,190,24],[398,258,16],[460,307,4]]],c:[0,[[196,232,40],[176,312,32],[125,402,27],[40,479,6]]],d:[0,[[212,232,38],[280,308,29],[326,392,25],[371,485,6]]]},
 P:[['a','c',[108,93,41]]],W:{T:-10,a:[-88,-30],b:[-34,-18],c:[12,8],d:[-10,-6]}},
{n:'tenis',c:'#339a99',h:[295,187,30],T:[[160,298,38],[208,264,38],[250,238,32]],
 L:{a:[1,[[254,236,28],[228,192,18],[212,148,12],[217,104,7]]],b:[1,[[240,244,22],[186,226,19],[166,212,13],[208,178,9]]],c:[0,[[154,300,34],[139,390,21],[96,416,17],[31,452,5]]],d:[0,[[168,300,34],[234,336,27],[286,392,20],[331,443,5]]]},
 P:[['a','l',[[217,104,5],[270,70,5]]],['a','e',[299,51,34,31,7,-25]]],W:{T:-12,a:[-52,-46],b:[-16,20],c:[7,6],d:[-8,-6]}},
{n:'badminton',c:'#ff6600',h:[320,180,33],T:[[172,304,40],[222,262,38],[284,246,32]],
 L:{a:[1,[[288,246,31],[368,236,23],[428,206,17],[447,164,7]]],b:[1,[[302,262,20],[318,305,20],[354,300,18],[390,262,5]]],c:[0,[[166,306,36],[152,410,22],[98,440,18],[31,483,5]]],d:[0,[[188,302,36],[256,350,27],[312,420,21],[372,473,5]]]},
 P:[['a','l',[[456,192,5],[412,128,5]]],['a','e',[388,91,36,39,7,-20]],['*','s',[455,55]]],W:{T:-13,a:[-46,-62],b:[22,24],c:[8,6],d:[-10,-8]}},
{n:'hoki',c:'#cc0000',h:[257,69,30],T:[[140,214,37],[166,164,33],[205,126,31]],
 L:{a:[1,[[208,124,30],[266,166,20],[312,202,13],[345,226,5]]],b:[1,[[212,140,20],[220,186,15],[246,214,14],[292,227,6]]],c:[0,[[134,214,34],[104,288,26],[64,336,20],[18,370,5]]],d:[0,[[156,214,32],[224,262,21],[266,322,17],[309,370,5]]]},
 P:[['b','l',[[188,221,4],[400,232,5],[436,212,12],[458,172,15]]],['*','q',[388,350]]],W:{T:-10,a:[-30,-12],b:[-34,-14],c:[8,5],d:[-9,-6]}},
null,
{n:'papan salji',c:'#3333ee',h:[143,185,35],T:[[284,250,40],[246,212,44],[208,176,28]],
 L:{a:[1,[[214,176,32],[172,118,24],[110,76,17],[38,62,6]]],b:[1,[[226,168,26],[300,190,24],[352,240,13],[362,262,10]]],c:[0,[[288,256,34],[188,270,36]]],d:[0,[[300,328,22],[240,326,34],[182,328,35]]]},
 P:[['*','l',[[405,257,40],[267,404,40]]]],W:{T:10,a:[-42,-26],b:[0,0],c:[0,0],d:[0,0],R:-24,y:-46}},
{n:'ski',c:'#990099',h:[451,110,36],T:[[236,108,50],[292,92,37],[374,112,37]],
 L:{a:[1,[[378,120,33],[374,176,20],[430,206,15],[512,181,5]]],c:[0,[[238,116,50],[296,170,28],[340,196,24]]],d:[0,[[342,196,23],[300,240,20],[226,280,10]]]},
 P:[['*','l',[[32,202,6],[400,364,6],[440,376,6],[468,365,6]]]],W:{T:-13,a:[-24,-18],c:[0,0],d:[0,0],x:-90,y:-39}},
null,
{n:'lawan pedang',c:'#339a99',h:[209,100,28],T:[[136,262,28],[158,205,28],[176,155,29]],
 L:{a:[1,[[170,154,28],[114,160,16],[78,142,15],[82,83,4]]],b:[1,[[182,154,27],[232,180,17],[286,178,13],[322,164,6]]],c:[0,[[130,262,28],[88,330,25],[58,400,18],[43,465,5]]],d:[0,[[146,264,26],[204,316,20],[218,380,16],[237,460,4]]]},
 P:[['b','l',[[318,165,4],[456,32,1.4]]],['b','l',[[303,151,5],[316,162,9],[330,175,5]]]],W:{T:-12,a:[26,22],b:[-46,-30],c:[8,4],d:[-14,14]}},
{n:'karate',c:'#33339a',h:[139,92,34],T:[[130,272,34],[126,220,32],[116,166,35]],
 L:{a:[1,[[106,158,27],[52,176,18],[32,208,16],[81,257,5]]],b:[1,[[128,160,29],[184,166,19],[214,140,15],[218,78,4]]],c:[0,[[128,268,34],[226,262,30],[330,243,20],[445,237,5]]],d:[0,[[126,280,34],[92,342,32],[88,368,30],[168,365,19],[256,354,5]]]},
 W:{T:8,a:[-12,-20],b:[14,14],c:[46,46],d:[-6,-4],y:36}},
{n:'lompat jauh',c:'#3399cc',h:[411,82,30],T:[[242,186,42],[288,134,38],[346,120,29]],
 L:{a:[1,[[350,122,28],[400,144,18],[460,150,14],[531,139,5]]],c:[0,[[246,184,38],[334,200,26],[410,220,15],[475,241,4]]],d:[0,[[246,190,38],[340,230,22],[410,256,14],[481,288,4]]]},
 P:[['*','l',[[35,344,8],[453,344,8]]]],W:{T:-14,a:[-62,-16],c:[40,26],d:[52,30],x:-120,y:34}}];
const G1={n:'gusti',c:'#990099',h:[162,68,25],T:[[92,214,24],[108,165,25],[130,118,25]],
 L:{a:[1,[[132,114,21],[200,110,14],[236,90,11],[253,55,4]]],b:[1,[[136,126,20],[196,143,14],[240,138,10],[270,120,4]]],c:[0,[[88,212,23],[82,272,20],[50,330,15],[18,383,4]]],d:[0,[[104,214,22],[160,252,19],[172,300,16],[190,380,4]]]},W:{T:-11,a:[-22,-14],b:[-12,-10],c:[5,3],d:[-7,-5],x:-34}};
const G2={c:'#990099',h:[319,68,25],T:[[398,214,24],[386,165,25],[355,110,27]],
 L:{a:[1,[[350,108,22],[290,105,13],[240,95,9],[205,78,4]]],b:[1,[[350,128,22],[325,156,15],[297,146,11],[283,116,6]]],c:[0,[[400,212,23],[402,272,19],[430,330,15],[458,383,4]]],d:[0,[[384,214,22],[330,252,19],[322,300,16],[336,380,4]]]},W:{T:11,a:[22,14],b:[12,10],c:[-5,-3],d:[7,5],x:34}};
const rot=(p,o,a)=>{const c=cos(a),s=sin(a),x=p[0]-o[0],y=p[1]-o[1];return[o[0]+x*c-y*s,o[1]+x*s+y*c]};
// satu anggota tirus -> laluan (segi + bulatan, semua arah putaran sama)
function limb(g,p){const S=[],n=p.length;const at=i=>i<0?[2*p[0][0]-p[1][0],2*p[0][1]-p[1][1],p[0][2]]:i>=n?[2*p[n-1][0]-p[n-2][0],2*p[n-1][1]-p[n-2][1],p[n-1][2]]:p[i];
 for(let i=0;i<n-1;i++){const a=at(i-1),b=p[i],c=p[i+1],d=at(i+2),m=n==2?1:14;for(let k=0;k<m;k++){const t=k/m,q=j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t*t*t);S.push([q(0),q(1),b[2]+(c[2]-b[2])*t*t*(3-2*t)*.5+(c[2]-b[2])*t*.5])}}
 S.push(p[n-1]);
 for(let i=0;i<S.length;i++){const s=S[i];g.moveTo(s[0]+s[2],s[1]);g.arc(s[0],s[1],Math.max(.4,s[2]),0,7);if(i){const o=S[i-1],dx=s[0]-o[0],dy=s[1]-o[1],l=Math.hypot(dx,dy)||1,co=clamp((o[2]-s[2])/l,-1,1),si=Math.sqrt(1-co*co),ux=dx/l,uy=dy/l,a=[ux*co-uy*si,uy*co+ux*si],b=[ux*co+uy*si,uy*co-ux*si];
  g.moveTo(o[0]+b[0]*o[2],o[1]+b[1]*o[2]);g.lineTo(s[0]+b[0]*s[2],s[1]+b[1]*s[2]);g.lineTo(s[0]+a[0]*s[2],s[1]+a[1]*s[2]);g.lineTo(o[0]+a[0]*o[2],o[1]+a[1]*o[2]);g.closePath()}}}
// u: 1=sedia, 0=pose penuh, <0 = lajak; z: ayunan halus berterusan
function fig(g,f,u,z,t){
 const W=f.W,H=f.T[0],ta=(W.T*u+1.6*z)*D,R=(W.R||0)*u*D,off=[(W.x||0)*u,(W.y||0)*u];
 const w=p=>{const q=R?rot(p,H,R):p;return[q[0]+off[0],q[1]+off[1],p[2]]},tr=(p,on)=>{const q=on?rot(p,H,ta):p;return[q[0],q[1],p[2]]};
 const E={};g.beginPath();limb(g,f.T.map(p=>w(tr(p,1))));
 for(const k in f.L){const[on,p]=f.L[k],m=W[k]||[0,0],sg=k=='a'||k=='c'?1:-1,q=[tr(p[0],on)],base=on?ta:0;let th=base;
  for(let i=1;i<p.length;i++){const r=(i-1)/Math.max(1,p.length-2);th=base+(m[0]*u+m[1]*u*r+(on?sg*2.4*z*r:0))*D;const d=rot([p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]],[0,0],th),o=q[i-1];q.push([o[0]+d[0],o[1]+d[1],p[i][2]])}
  limb(g,q.map(w));E[k]={p0:p[p.length-1],q:q[q.length-1],a:th}}
 const h=w(tr(f.h,1));g.moveTo(h[0]+h[2],h[1]);g.arc(h[0],h[1],h[2],0,7);
 const st=[];(f.P||[]).forEach(([on,k,v])=>{const e=E[on],m=e?p=>{const d=rot([p[0]-e.p0[0],p[1]-e.p0[1]],[0,0],e.a);return w([e.q[0]+d[0],e.q[1]+d[1],p[2]])}:w;if(f.bola===0&&(k=='c'||k=='s'))return;
  if(k=='l')limb(g,v.map(p=>on=='*'&&(f.n=='lompat jauh')?p:m(p)));
  if(k=='c'){const c=m(v);g.moveTo(c[0]+c[2],c[1]);g.arc(c[0],c[1],c[2],0,7)}
  if(k=='e'){const c=m(v);st.push([c[0],c[1],v[2],v[3],v[4],v[5]*D+(e?e.a:0)])}
  if(k=='s'){const x=v[0]+(u>0?70*u:-26*z*.4),y=v[1]-(u>0?40*u:0);st.push(['s',x,y])}
  if(k=='q')st.push(['q',v[0]+(u>0?-10*u:6*z),v[1]])});
 g.fill();
 for(const s of st){if(s[0]=='s'){g.save();g.translate(s[1],s[2]);g.rotate(-.42);g.beginPath();g.moveTo(-14,-5);g.lineTo(16,-15);g.lineTo(16,15);g.lineTo(-14,5);g.closePath();g.moveTo(-10,0);g.arc(-16,0,6.5,0,7);g.fill();g.restore()}
  else if(s[0]=='q'){g.save();g.translate(s[1],s[2]);g.rotate(-.06);g.fillRect(-17,-8,34,16);g.restore()}
  else{g.beginPath();g.ellipse(s[0],s[1],s[2],s[3],s[5],0,7);g.lineWidth=s[4];g.stroke()}}
}
// --- pelari: kitaran larian 0.5s, w=1 berlari, w=0 pose asal ---
const TH=[30,0,-28,-24,14,60,62,44],SH=[12,22,14,74,112,96,48,16];
const cyc=(v,x)=>{x=((x%8)+8)%8;const i=Math.floor(x),t=x-i,a=v[(i+7)%8],b=v[i],c=v[(i+1)%8],d=v[(i+2)%8];return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t)};
const mix=(a,b,w)=>a+(b-a)*w,dir=a=>[sin(a*D),cos(a*D)];
function lari(g,t,w){
 const ph=t*16,near=[cyc(TH,ph),cyc(SH,ph)],far=[cyc(TH,ph+4),cyc(SH,ph+4)],s=cos((ph-6)/8*2*Math.PI),bob=-9*Math.abs(sin((ph-1.2)/8*2*Math.PI))*w;
 const H=[208,214+bob],leg=(a,k,r0)=>{const d=dir(a),e=dir(k),K=[H[0]+d[0]*94,H[1]+d[1]*94];return[[H[0],H[1],34],[K[0],K[1],25],[K[0]+e[0]*76,K[1]+e[1]*76,19],[K[0]+e[0]*146,K[1]+e[1]*146,5]]};
 const lean=mix(0,-7,w)*D,X=p=>{const q=rot([p[0],p[1]+bob],H,lean);return[q[0],q[1],p[2]]};
 const Sf=X([318,126]),Sb=X([292,116]),arm=(o,a,k,l)=>{const d=dir(a),e=dir(k),K=[o[0]+d[0]*66,o[1]+d[1]*66];return[[o[0],o[1],27],[K[0],K[1],18],[K[0]+e[0]*40,K[1]+e[1]*40,14],[K[0]+e[0]*l,K[1]+e[1]*l,4.5]]};
 const ua=x=>-14+54*x,fa=x=>ua(x)+76+14*x;
 g.beginPath();limb(g,[[208,214,38],[244,166,40],[306,122,32]].map(X));
 limb(g,leg(mix(70,near[0],w),mix(-38,near[0]-near[1],w)));limb(g,leg(mix(-24,far[0],w),mix(-57,far[0]-far[1],w)));
 limb(g,arm(Sf,mix(20,ua(-s),w),mix(100,fa(-s),w),90));limb(g,arm(Sb,mix(-97,ua(s),w),mix(-56,fa(s),w),94));
 const h=X([372,98]);g.moveTo(h[0]+31,h[1]);g.arc(h[0],h[1],31,0,7);g.fill();return arm(Sf,mix(20,ua(-s),w),mix(100,fa(-s),w),90)[3]}

const eo=x=>1-Math.pow(1-clamp(x,0,1),3),io=x=>{x=clamp(x,0,1);return x*x*x*(x*(6*x-15)+10)};
const [,BOL,TEN,BAD,,,,,,,,LJ]=F;[BOL,BAD].forEach(f=>f.bola=0);
LJ.W.y=-46;BOL.W={T:0,a:[-128,-16],b:[70,20],c:[0,0],d:[0,0]};
const BS={c:'#e4032e',h:[176,66,31],T:[[196,252,36],[180,200,34],[178,146,33]],
 L:{c:[0,[[202,254,34],[282,292,26],[350,326,17],[424,334,6]]],d:[0,[[190,254,33],[158,336,25],[172,410,18],[150,486,5]]],a:[1,[[186,144,27],[244,186,17],[298,166,14],[334,118,4.5]]],b:[1,[[170,144,27],[110,168,18],[66,216,14],[22,232,4.5]]]},W:{T:9,c:[74,40],d:[4,3],a:[24,10],b:[-34,-16]}};
const PT={c:'#990099',h:[262,86,31],T:[[176,272,37],[196,212,35],[228,150,33]],
 L:{a:[1,[[222,152,27],[164,190,18],[112,226,14],[62,262,6]]],b:[1,[[236,156,26],[288,196,17],[334,232,13],[372,240,5]]],c:[0,[[168,272,34],[128,360,25],[86,420,18],[34,480,5]]],d:[0,[[184,272,34],[256,330,26],[272,410,18],[318,484,5]]]},W:{T:-14,a:[-172,-10],b:[60,30],c:[4,4],d:[-8,-6]}};
const PP={c:'#1b8fe6',h:[236,96,31],T:[[160,288,37],[176,226,35],[204,164,33]],
 L:{a:[1,[[212,166,27],[280,186,18],[334,166,14],[372,134,7]]],b:[1,[[196,168,26],[142,214,18],[126,262,14],[168,292,5]]],c:[0,[[152,288,34],[124,376,24],[82,432,18],[32,482,5]]],d:[0,[[170,288,34],[242,344,26],[262,418,18],[312,484,5]]]},
 P:[['a','l',[[372,134,6],[388,118,6]]],['a','l',[[404,100,29],[408,96,29]]]],W:{T:-16,a:[74,34],b:[-20,-14],c:[6,4],d:[-10,-6]}};
const PN={c:'#00a551',h:[196,72,31],T:[[178,274,35],[180,206,33],[184,146,33]],
 L:{a:[1,[[192,142,26],[258,140,17],[316,136,13],[368,134,8]]],b:[1,[[174,146,27],[112,140,19],[84,128,16],[120,126,12],[214,134,7]]],c:[0,[[168,274,33],[136,366,25],[112,430,18],[84,486,5]]],d:[0,[[190,274,33],[232,364,25],[254,428,18],[292,484,5]]]},W:{T:0,a:[0,0],b:[-7,5],c:[0,0],d:[0,0]}};
const TT={c:'#ff6600',h:[98,92,31],T:[[132,318,37],[104,252,35],[96,176,33]],
 L:{a:[1,[[100,178,28],[158,222,18],[214,232,13],[266,232,8]]],b:[1,[[96,186,26],[128,236,17],[172,244,13],[206,236,8]]],c:[0,[[136,320,34],[222,352,25],[262,414,18],[318,482,6]]],d:[0,[[126,322,34],[170,392,25],[176,442,18],[222,486,6]]]},W:{T:-12,a:[-9,-9],b:[-9,-9],c:[0,0],d:[0,0],x:26}};
// dunia: satu stesen tiap 860px; lantai y=880; S = skala figura
const S=1.22,LT=880,ST=[BS,BOL,TEN,PT,BAD,PP,PN,LJ,'renang','tarik','lari'],X0=k=>300+k*900;
const KK=[[0,488],[0,486],[0,452],[0,484],[0,483],[0,485],[0,486],[0,352],[0,330],[0,486],[0,385]];
const W2=(k,p)=>[X0(k)+p[0]*S,LT+(p[1]-KK[k][1])*S];
// peristiwa bola: [masa, x, y, jenis bola SELEPAS, tinggi lengkung selepas]
const tip=(k,u)=>{const f=ST[k],e=tuju(f,u);return W2(k,e)};
function tuju(f,u){const W=f.W,ta=W.T*u*D,[on,p]=f.L.a,m=W.a;let q=rot(p[0],f.T[0],ta);for(let i=1;i<p.length;i++){const r=(i-1)/(p.length-2),d=rot([p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]],[0,0],ta+(m[0]*u+m[1]*u*r)*D);q=[q[0]+d[0],q[1]+d[1]]}return[q[0],q[1]]}
const TL=(x,y)=>[X0(9)+x,y],SIMPUL=TL(435,618);
const TR=6.25; // tolak: masa larian bermula
const EV=[[-.1,W2(0,[446,0])[0]+40,LT-32,'sepak',70],[.5,...W2(0,[446,322]),'sepak',250],[1,...tip(1,0),'pegang1',0],[1.45,...tip(1,1),'boling',0],[1.78,X0(1)+690,LT-46,'tenis',150],[2.25,...W2(2,[299,51]),'tenis',150],[2.75,...tip(3,0),'pegang3',0],[3.2,...tip(3,1),'petanque',215],[3.75,...W2(4,[388,91]),'bulu',150],[4.25,...W2(5,[412,92]),'pingpong',150],[4.75,...W2(6,[214,134]),'pegang6',0],[5.25,...W2(6,[214,134]),'panah',10],[5.75,...W2(7,[440,318]),'bola',250],[6.5,...W2(8,[486,262]),'bola',240],[7.25,...SIMPUL.map((v,i)=>i?v-34:v),'bola',230],[8,0,0,'lari',0]];
const LARI0=X0(9)+1290,lw=t=>io((t-7.7)/.3),rx=t=>{const x=t-7.7;return LARI0+(x<=0?0:x<.4?820*x*x/.8:820*(x-.2))}; // pelari sentiasa bergerak
const JEJ={sepak:32,boling:48,tenis:22,petanque:27,bulu:22,pingpong:19,panah:15,bola:27};
function pelTangan(t){const q=hand(t);return[rx(t)+(q[0]-240)*1.55,LT-10+(q[1]-372)*1.55]}
let _h;function hand(t){return _h(t)}
_h=t=>{const g={beginPath(){},moveTo(){},lineTo(){},arc(){},closePath(){},fill(){}};return lari(g,t,lw(t))};
{const h=pelTangan(8);EV[15][1]=h[0]+14;EV[15][2]=h[1]-14}
const strikeU=(t,h,d=.34)=>{const x=(t-h)/d;if(x<=-1)return 1;if(x<=0)return 1-(x+1)*(x+1);const y=t-h;return -(2/d/11)*Math.exp(-5.5*y)*sin(11*y)*.8};
const ayun=(t,a,r)=>{ // tangan terima di belakang (u=0), ayun ke depan (u=1), kekal lajak
 if(t<a)return -.10*(1-io((t-a+.4)/.4))*0;const x=(t-a)/(r-a);if(x<1){const y=clamp((x-.12)/.88,0,1);return y*y*(1.6-.6*y)-.05*sin(clamp(x/.3,0,1)*Math.PI)}const y=t-r;return 1+.16*(1-Math.exp(-7*y))};
function bolaPos(t){let i=0;while(i<EV.length-2&&t>=EV[i+1][0])i++;const a=EV[i],b=EV[i+1],x=clamp((t-a[0])/(b[0]-a[0]),0,1),j=a[3];
 if(j=='pegang1'||j=='pegang3'){const k=+j[6],u=ayun(t,a[0],b[0]),p=tip(k,u);return{x:p[0],y:p[1],j:k==1?'boling':'petanque',v:0,i,x01:x}}
 if(j=='pegang6'){const d=tarik6(t);return{x:a[1]-0,y:a[2],j:'panah',v:0,i,x01:x,d}}
 const px=mix(a[1],b[1],x),py=mix(a[2],b[2],x)-a[4]*4*x*(1-x);const e=.004,x2=Math.min(1,x+e),qx=mix(a[1],b[1],x2),qy=mix(a[2],b[2],x2)-a[4]*4*x2*(1-x2);
 return{x:px,y:py,j,ang:Math.atan2(qy-py,qx-px||1),i,x01:x}}
const tarik6=t=>t<4.75?0:t<5.25?io((t-4.75)/.4):0;
// kamera: ikut bola, dilicinkan (purata tetingkap) supaya tiada sentakan
const HX=t=>t<8?bolaPos(t).x:mix(EV[15][1],rx(t)+40,1);
function camX(t){let s=0,w=0;for(let i=-24;i<=24;i++){const k=1-Math.abs(i)/25,tt=clamp(t+i*.02,0,9.4);s+=k*k*(3-2*k)*HX(tt);w+=k*k*(3-2*k)}return Math.max(s/w,X0(0)+300)}
function bola(g,p,t,sk=1){g.save();g.translate(p.x,p.y);const r=JEJ[p.j]*sk,gol=p.x/r*.5;
 if(p.j=='bulu'){g.rotate(p.ang||0);g.fillStyle='#ff6600';g.beginPath();g.moveTo(6,-8);g.lineTo(-34,-23);g.lineTo(-34,23);g.lineTo(6,8);g.closePath();g.fill();g.strokeStyle='#fff';g.lineWidth=3;for(const y of[-9,0,9]){g.beginPath();g.moveTo(2,y*.4);g.lineTo(-34,y*1.5);g.stroke()}g.fillStyle='#10296f';g.beginPath();g.arc(8,0,11,0,7);g.fill()}
 else if(p.j=='panah'){g.rotate(p.ang||0);g.fillStyle=g.strokeStyle='#10296f';g.lineCap='round';g.lineWidth=8;const L=p.v===0?178*S:190;g.translate(p.v===0?0:-L/2,0);g.beginPath();g.moveTo(0,0);g.lineTo(L,0);g.stroke();g.beginPath();g.moveTo(L+30,0);g.lineTo(L-8,-15);g.lineTo(L-8,15);g.fill();g.fillStyle='#e4032e';g.beginPath();g.moveTo(26,0);g.lineTo(2,-15);g.lineTo(-20,-15);g.lineTo(-2,0);g.lineTo(-20,15);g.lineTo(2,15);g.fill()}
 else{const C={sepak:'#ffffff',boling:'#10296f',tenis:'#b9d300',petanque:'#8b98a8',pingpong:'#ff6600',bola:'#ffc629'}[p.j];g.fillStyle=C;g.beginPath();g.arc(0,0,r,0,7);g.fill();g.save();g.clip();g.rotate(gol);
  if(p.j=='sepak'){g.fillStyle='#10296f';const pent=(x,y,q,o)=>{g.beginPath();for(let i=0;i<5;i++)g.lineTo(x+q*cos(o+i*1.2566),y+q*sin(o+i*1.2566));g.closePath();g.fill()};pent(0,0,r*.4,0);for(let i=0;i<5;i++){const a=i*1.2566;pent(r*.98*cos(a),r*.98*sin(a),r*.36,a);g.strokeStyle='#10296f';g.lineWidth=2.6;g.beginPath();g.moveTo(r*.38*cos(a),r*.38*sin(a));g.lineTo(r*.8*cos(a),r*.8*sin(a));g.stroke()}}
  if(p.j=='boling'){g.fillStyle='#fff';for(const[x,y]of[[-9,-20],[8,-22],[1,-6]]){g.beginPath();g.arc(x,y,5,0,7);g.fill()}}
  if(p.j=='tenis'){g.strokeStyle='#fff';g.lineWidth=3.4;for(const s of[-1,1]){g.beginPath();g.arc(s*r*1.25,0,r*.92,0,7);g.stroke()}}
  if(p.j=='petanque'){g.strokeStyle='#e9eef4';g.lineWidth=3;for(const y of[-9,0,9]){g.beginPath();g.moveTo(-r,y);g.lineTo(r,y);g.stroke()}}
  if(p.j=='bola'){g.strokeStyle='#e4032e';g.lineWidth=6;g.beginPath();g.moveTo(-r,0);g.quadraticCurveTo(0,-13,r,0);g.stroke();g.strokeStyle='#1b8fe6';g.beginPath();g.moveTo(-r,9);g.quadraticCurveTo(0,20,r,9);g.stroke()}
  g.restore();if(p.j=='sepak'){g.strokeStyle='#10296f';g.lineWidth=4;g.beginPath();g.arc(0,0,r-1,0,7);g.stroke()}}
 g.restore()}
const cincin=(g,x,y,q,c,n=9)=>{if(q<0||q>.42)return;const k=q/.42,e=eo(k);g.save();g.strokeStyle=c;g.lineCap='round';g.lineWidth=9*(1-k);g.globalAlpha=1-k*k;for(let i=0;i<n;i++){const a=i/n*6.283+.3;g.beginPath();g.moveTo(x+(38+50*e)*cos(a),y+(38+50*e)*sin(a));g.lineTo(x+(48+104*e)*cos(a),y+(48+104*e)*sin(a));g.stroke()}g.restore()};
const at=(g,k,fn,dy=0)=>{g.save();g.translate(X0(k),LT-KK[k][1]*S+dy);g.scale(S,S);fn();g.restore()};
function pin(g,x,t){const q=t-1.78;for(let i=0;i<3;i++){const d=q>0?eo(q/.55):0,a=[.95,1.35,1.7][i]*d;g.save();g.translate(x+i*48+d*(26+i*16),LT-d*(1-d)*4*(60+40*i));g.rotate(a);g.fillStyle='#e4032e';g.beginPath();limb(g,[[0,-18,17],[0,-50,19],[0,-88,9],[0,-112,13]]);g.fill();g.fillStyle='#fff';g.fillRect(-9,-94,18,8);g.restore()}}
const ombak=(x,t,f)=>9*sin(x*.021+t*6+f);
function renang(g,t){const x=X0(8)-150,wx=780,y0=LT-88,maju=26*sin(t*5),pt=(p,o,a)=>{const q=rot(p,o,a);return[q[0],q[1],p[2]]};
 g.save();g.beginPath();g.moveTo(x-80,0);for(let i=0;i<=40;i++){const X=x-80+i*(wx+160)/40;g.lineTo(X,y0+ombak(X,t,0))}g.lineTo(x+wx+80,0);g.closePath();g.clip();
 g.translate(X0(8)+40+maju*.4,y0-272*S);g.scale(S,S);g.fillStyle='#3399cc';g.beginPath();limb(g,[[20,300,5],[90,300,17],[172,286,28],[240,280,33],[296,276,31]]);
 const sh=[296,268],a=(t*7.2+1.9)%(2*Math.PI);[[0,1],[Math.PI,1]].forEach(([o])=>{const th=a+o,bend=.75*Math.max(0,-sin(th+.5)),p=(l,q)=>[sh[0]+cos(q)*l,sh[1]+sin(q)*l],e=p(82,th-bend*.4);limb(g,[[sh[0],sh[1],26],[e[0],e[1],18],[e[0]+cos(th+bend)*44,e[1]+sin(th+bend)*44,14],[e[0]+cos(th+bend)*96,e[1]+sin(th+bend)*96,5]])});
 g.moveTo(366+29,250);g.arc(366,250+3*sin(t*9),29,0,7);g.fill();g.restore();
 ['#1b8fe6','#00a551','#ffc629'].forEach((c,k)=>{g.strokeStyle=c;g.lineWidth=13;g.lineCap='round';g.beginPath();for(let i=0;i<=60;i++){const X=x+k*40+i*(wx-k*80)/60;g[i?'lineTo':'moveTo'](X,y0+8+k*30+ombak(X,t,k*1.3))}g.stroke()});
 const q=t-6.5,s=EV[13];if(q>0&&q<.7){g.fillStyle='#1b8fe6';for(let i=0;i<9;i++){const vx=(i-4)*62,vy=-(430-Math.abs(i-4)*62);g.globalAlpha=1-q/.7;g.beginPath();g.arc(s[1]+vx*q,s[2]+vy*q+900*q*q,11*(1-q),0,7);g.fill()}g.globalAlpha=1}}
function tarik(g,t){const sc=1.0,hit=t-7.25,z=t<7.25?.5+.5*sin(t*11):.5+.5*sin(t*11),kn=SIMPUL,dip=hit>0?26*Math.exp(-5*hit)*sin(17*hit):0,gy=(p,s)=>LT+(p-486)*s;
 const col=['#ff6600','#e4032e','#990099','#1b8fe6'],ox=[-60,100,930,770];
 g.lineCap='round';g.strokeStyle='#8a5a2b';g.lineWidth=13;g.beginPath();g.moveTo(X0(9)-150,626);g.quadraticCurveTo(kn[0],626+dip*2,X0(9)+1020,626);g.stroke();
 for(let i=0;i<4;i++){g.save();g.translate(X0(9)+ox[i],gy(0,1.0)-0);g.scale(i>1?-1:1,1);g.translate(0,0);g.fillStyle=g.strokeStyle=col[i];fig(g,TT,.55*z*(i%2?1:.85),0,t);g.restore()}
 g.fillStyle='#e4032e';g.fillRect(kn[0]-9,600+dip,18,74)}
function busur(g,t){const p=tarik6(t),q=t-5.25,gt=q>0?13*Math.exp(-9*q)*sin(60*q):0;g.strokeStyle='#e4032e';g.lineCap='round';g.lineWidth=11;g.beginPath();g.moveTo(352-10*p,8+6*p);g.bezierCurveTo(404,44,366,96,384,134);g.bezierCurveTo(366,172,404,224,352-10*p,260-6*p);g.stroke();
 g.strokeStyle='#10296f';g.lineWidth=3.5;g.beginPath();g.moveTo(352-10*p,8+6*p);g.lineTo(q<0&&t>4.6?mix(352,214,io((t-4.6)/.15)):352+gt,134);g.lineTo(352-10*p,260-6*p);g.stroke()}
function intro(cv,t){const g=cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1920,1080);
 const run=(x,y,s,c,al,q)=>{g.save();g.globalAlpha=al;g.fillStyle=c;g.translate(x,y);g.scale(s,s);g.translate(-240,-372);lari(g,q,t<9.2?lw(q):1);g.restore()};
 if(t<9.2){const cx=camX(t);g.save();g.translate(960,930);g.scale(1.13,1.13);g.translate(-cx-90,-930);const L=cx-960+90-40,R=L+2000,vis=k=>X0(k)>L-1500&&X0(k)<R+200;
  // trek empat warna, bergerak ikut kamera
  ['#1b8fe6','#ffc629','#e4032e','#00a551'].forEach((c,i)=>{g.fillStyle=c;g.fillRect(L,LT+38+i*30,2100,14)});
  const P=t<8?bolaPos(t):null;
  for(let k=0;k<8;k++){if(!vis(k))continue;const f=ST[k];g.fillStyle=g.strokeStyle=f.c;let u=0;
   if(k==0)u=strikeU(t,.5);if(k==1)u=ayun(t,1,1.45);if(k==2)u=strikeU(t,2.25);if(k==3)u=ayun(t,2.75,3.2);if(k==4)u=strikeU(t,3.75);if(k==5)u=strikeU(t,4.25);if(k==6)u=t<5.25?1-tarik6(t):-.0;
   if(k==7){const q=(t-5.35)/.5;const j=clamp(q,0,1);u=t<5.35?1:1-io(j);const up=-150*Math.sin(clamp((t-5.4)/1.1,0,1)*Math.PI);
     g.save();g.fillStyle='#3399cc';g.beginPath();limb(g,[[X0(7)+20,LT-8,9],[X0(7)+540,LT-8,9]]);g.fill();g.restore();
     const P0=f.P;f.P=[];at(g,7,()=>fig(g,f,u,0,t),up*1.0-20);f.P=P0;continue}
   at(g,k,()=>{fig(g,f,u,0,t);if(k==6){busur(g,t)}});
   if(k==1)pin(g,EV[4][1]+20,t)}
  if(vis(8))renang(g,t);if(vis(9))tarik(g,t);
  if(t>6.6){const x=rx(t);[3,2,1].forEach(k=>lw(t)>.05&&run(rx(t-k*.045),LT-10,1.55,['','#1b8fe6','#ffc629','#e4032e'][k],.16*(4-k)*lw(t),t-k*.045));run(x,LT-10,1.55,'#00a551',1,t)}
  EV.forEach((e,i)=>{if(i&&i<15&&i!=3&&i!=7&&i!=2&&i!=6&&i!=10&&i!=11)cincin(g,e[1],e[2],t-e[0],['#ffc629','#e4032e','#1b8fe6','#00a551'][i%4])});
  if(P){if(P.v!==0){for(let k=7;k>0;k--){const q=t-k*.017,b=bolaPos(q);if(b.v===0||b.i!=P.i)continue;g.globalAlpha=.075*(8-k);g.fillStyle='#ffc629';g.beginPath();g.arc(b.x,b.y,JEJ[P.j]*(1-k*.08),0,7);g.fill()}g.globalAlpha=1}
   if(P.j=='panah'&&P.v===0){bola(g,{...P,y:P.y},t)}else bola(g,P,t)}
  if(t>=8){const h=pelTangan(t),q=clamp((t-8.66)/.42,0,1),sk=1+q*q*q*62;const hx=cx+90-0,x=mix(h[0]+14,cx+90-90,q),y=mix(h[1]-14,540,q)-120*sin(q*Math.PI);bola(g,{x,y,j:'bola'},t,sk*1);if(q>.55){g.globalAlpha=io((q-.55)/.45);g.fillStyle='#10296f';g.fillRect(L-50,-50,2200,1300);g.globalAlpha=1}}
  g.restore()}
 else if(t>=11.92){const x=mix(-420,375,eo((t-11.95)/.6));run(x,810,1.42,'#ffc629',1,t)}}
window.FIGURA={F,G1,G2,fig,lari,intro,BS,PT,PP,PN,TT};
})();
