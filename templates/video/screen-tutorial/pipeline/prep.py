import json,numpy as np,re,sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'proj/data.js'
E=json.load(open('edl.json'))
# recompute actual out times from frame counts
t=0
for o in E:
    n=round((o['src1']-o['src0'])/o['speed']*30); o['out0']=t; t+=n/30; o['out1']=t
TOTAL=t
json.dump(E,open('edl.json','w'),indent=0)
def maps(ts,allow_hook=True):
    r=[]
    for k,o in enumerate(E):
        if k==0 and not allow_hook: continue
        if o['src0']<=ts<o['src1']: r.append(o['out0']+(ts-o['src0'])/o['speed'])
    return r
def map1(ts,skiphook=True):
    r=maps(ts,not skiphook); return r[0] if r else None
# ---------- words
T=json.load(open('transcript.json'))
FIX={'prom':'prompt','IPI':'API','jemina':'Gemini','sesealah':'satu-satu','Yaitu':'Iaitu','pematah':'Permata','camar':'Camar','camar.':'Camar.','cloud.':'Claude.','cloud':'Claude','Itu':'Iaitu'}
EN={'template','template,','copywriting','copywriting.','copy','and','design','access','link','key','key.','error','automatic','automatic,','so','ok','just','download','paste','auto','-generate','prompt','apps'}
NOITAL_PROPER={'Claude','Code','Code.','Google','Drive','Drive,','Drive.','Facebook,','TikTok','WhatsApp.','Gemini','AI','API','Permata','Camar','Camar.','Claude.'}
words=[]
for s in T:
    for w in s['words']:
        tx=w['w'].strip()
        base=tx.rstrip('.,?!')
        if base in FIX: tx=FIX[base]+tx[len(base):]
        elif tx in FIX: tx=FIX[tx]
        words.append({'t':tx,'s':w['s'],'e':w['e']})
# merge hyphen pieces
mw=[]
for w in words:
    if w['t'].startswith('-') and mw: mw[-1]['t']+=w['t']; mw[-1]['e']=w['e']
    else: mw.append(dict(w))
# fix whisper stretched starts/ends
for w in mw: w['e']=min(w['e'],w['s']+0.9)
out=[]
for w in mw:
    best=None
    for k,o in enumerate(E):
        if k==0 or o['speed']!=1: continue
        ov=min(w['e'],o['src1'])-max(w['s'],o['src0'])
        if ov>0.12 and (best is None or ov>best[0]): best=(ov,k)
    for k,o in enumerate(E):
        if best and k==best[1]:
            s=o['out0']+(max(w['s'],o['src0'])-o['src0']); e=o['out0']+(min(w['e'],o['src1'])-o['src0'])
            if k==0: continue  # hook shows hook text instead
            low=re.sub(r'[^a-z\-]','',w['t'].lower())
            en = (w['t'].lower().rstrip('.,?!') in {x.rstrip('.,') for x in EN}) or low in {'auto-generate','siap-siap'}-{'siap-siap'}
            out.append({'t':w['t'],'s':round(s,3),'e':round(e,3),'en':bool(en)})
out.sort(key=lambda x:x['s'])
# capitalise first word & after period
cap=True
for w in out:
    if cap and w['t'][0].islower(): w['t']=w['t'][0].upper()+w['t'][1:]
    cap=w['t'].endswith(('.','?','!'))
# highlights: yellow = key benefit, red = important/action
HY=[('Claude','Code'),('Claude','Code.'),('siap-siap',),('auto-generate',),('automatic',),('automatic,',),('AI',),('Google','Drive'),('Google','Drive,'),('Google','Drive.')]
HR=[('API','key'),('API','key.'),('API','key,'),('error',)]
for i in range(len(out)):
    for pat,col in [(p,'y') for p in HY]+[(p,'r') for p in HR]:
        if all(i+j<len(out) and out[i+j]['t'].rstrip('.,')==pat[j].rstrip('.,') for j in range(len(pat))):
            for j in range(len(pat)): out[i+j].setdefault('h',col)
# lines: 2-4 words, break on punctuation / gaps
lines=[];cur=[]
for w in out:
    pair = cur and cur[-1].get('h') and w.get('h')==cur[-1].get('h') and cur[-1]['t'][-1] not in '.,?!'
    if cur and ((len(cur)>=4 and not pair) or len(cur)>=5 or w['s']-cur[-1]['e']>0.6 or cur[-1]['t'][-1] in '.?!' or (len(cur)>=2 and cur[-1]['t'][-1]==',')):
        lines.append(cur);cur=[]
    cur.append(w)
if cur: lines.append(cur)
ml=[]
for l in lines:
    if len(l)==1 and ml and len(ml[-1])<=4 and l[0]['s']-ml[-1][-1]['e']<0.8 and ml[-1][-1]['t'][-1] not in '.?!': ml[-1]+=l
    else: ml.append(l)
lines=ml
L=[]
for i,l in enumerate(lines):
    s=l[0]['s']-0.05; e=l[-1]['e']+0.35
    if i+1<len(lines): e=min(e,lines[i+1][0]['s']-0.05)
    L.append({'s':round(s,3),'e':round(e,3),'w':l})
# ---------- cursor track per output frame (30fps)
tr=json.load(open('track.json'))
xs=np.array([np.nan if r['x'] is None else r['x'] for r in tr],float); ys=np.array([np.nan if r['y'] is None else r['y'] for r in tr],float)
idx=np.arange(len(xs));ok=~np.isnan(xs)
xi=np.interp(idx,idx[ok],xs[ok]);yi=np.interp(idx,idx[ok],ys[ok])
nF=int(round(TOTAL*30))
cx=np.zeros(nF);cy=np.zeros(nF);vis=np.zeros(nF)
for f in range(nF):
    to=f/30
    for o in E:
        if o['out0']<=to<o['out1']:
            ts=o['src0']+(to-o['out0'])*o['speed'];break
    k=min(len(xi)-1,int(ts*30)); cx[f]=xi[k]; cy[f]=yi[k]
    # visible if a detection within 1.5s
    lo,hi=max(0,k-45),min(len(xs),k+45); vis[f]=1.0 if ok[lo:hi].any() else 0.0
# hotspot offset: arrow tip is top-left of the blob; pointer centre ~ +8,+10
cx+=6;cy+=8
# ---------- clicks
CL=[18.7,27.8,34.0,34.7,35.8,69.2,75.07,86.1,91.73,102.23,113.9,116.93,120.87,121.4,127.2,129.57,135.93,139.13,139.6,151.17,152.37]
clicks=[]
for c in CL:
    for k,o in enumerate(E):
        if o['src0']<=c<o['src1']:
            to=o['out0']+(c-o['src0'])/o['speed'];f=min(nF-1,int(to*30))
            clicks.append({'t':round(to,3),'x':float(cx[f]),'y':float(cy[f]),'hook':k==0})
clicks.sort(key=lambda c:c['t'])
# ---------- zoom envelope
FW,FH=1034,1554
env=np.zeros(nF)
for c in clicks:
    for f in range(nF):
        dt=f/30-c['t']
        if -0.9<=dt<=1.4:
            if dt<0: v=0.5-0.5*np.cos(np.pi*(dt+0.9)/0.9)
            elif dt<0.8: v=1
            else: v=0.5+0.5*np.cos(np.pi*(dt-0.8)/0.6)
            env[f]=max(env[f],v)
# smooth focus
def smooth(a,w):
    k=np.ones(w)/w; p=np.pad(a,(w//2,w-1-w//2),mode='edge'); return np.convolve(p,k,'valid')
fx=smooth(cx,15);fy=smooth(cy,15)
Z=1+0.5*env
# hook: cinematic push-in to 1.8 around hook click then release
hc=[c for c in clicks if c['hook']][0]
for f in range(nF):
    to=f/30
    if to<2.9:
        if to<=hc['t']: v=(to/hc['t'])**1.6
        elif to<hc['t']+0.9: v=1
        else: v=max(0,0.5+0.5*np.cos(np.pi*min(1,(to-hc['t']-0.9)/1.0)))
        Z[f]=1+0.85*v; fx[f]=hc['x'];fy[f]=hc['y']
tx=fx*(1-Z);ty=fy*(1-Z)
tx=np.clip(tx,FW*(1-Z),0);ty=np.clip(ty,FH*(1-Z),0)
# keyframes every 3 frames (10Hz)
kf=[[round(f/30,3),round(float(Z[f]),4),round(float(tx[f]),1),round(float(ty[f]),1),round(float(cx[f]),1),round(float(cy[f]),1),int(vis[f])] for f in range(0,nF,3)]
# ---------- steps (src time, label)
STEPS=[(13.3,'Prompt Claude Code'),(27.8,'Buka Aplikasi'),(35.8,'Templat Gambar'),(54.5,'Masukkan Gambar'),(69.2,'Google API Key'),(81.5,'Pilih Templat'),(91.73,'Jana Copywriting'),(113.9,'Claude API Key'),(120.87,'Alternatif Gemini'),(135.93,'Berita 5W1H'),(158.5,'Copy, Download & Paste')]
steps=[]
for i,(s,lab) in enumerate(STEPS):
    to=map1(s)
    if to is None: print('step unmapped',lab);continue
    steps.append({'n':len(steps)+1,'t':round(to,3),'label':lab})
for i,st in enumerate(steps):
    nxt=steps[i+1]['t'] if i+1<len(steps) else TOTAL
    st['d']=round(min(4.2,nxt-st['t']-0.2),3)
data={'total':round(TOTAL,3),'lines':L,'clicks':clicks,'kf':kf,'steps':steps,'fw':FW,'fh':FH}
open(OUT,'w').write('window.EDIT_DATA='+json.dumps(data,ensure_ascii=False)+';')
print('total',TOTAL,'lines',len(L),'clicks',len(clicks),'steps',[(s['n'],s['t'],s['label']) for s in steps])
for l in L[:40]: print(l['s'],l['e'],' '.join(('*'+w['t']+'*' if w['en'] else w['t'])+('['+w['h']+']' if 'h' in w else '') for w in l['w']))
