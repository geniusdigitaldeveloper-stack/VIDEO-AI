import json,numpy as np,subprocess
isl=json.load(open('islands.json'))+[[176.05,177.0]]
track=json.load(open('track.json'))
REMOVE=[(28.07,30.40),(40.70,42.95),(132.40,134.75),(173.15,174.9)]
CLICKS=[(18.7,806,750),(27.8,None,None),(34.0,None,None),(34.7,None,None),(35.8,None,None),(69.2,None,None),(75.07,None,None),(86.1,None,None),(91.73,None,None),(102.23,None,None),(113.9,None,None),(116.93,None,None),(120.87,None,None),(121.4,None,None),(127.2,None,None),(129.57,None,None),(135.93,None,None),(139.13,None,None),(139.6,None,None),(151.17,None,None),(152.37,None,None)]
DUR=178.3
# keep mask at 10ms
N=int(DUR*100);keep=np.zeros(N,bool)
for s,e in isl: keep[max(0,int((s-0.10)*100)):min(N,int((e+0.16)*100))]=True
# fill short gaps
segs=[];i=0
while i<N:
    j=i
    while j<N and keep[j]==keep[i]: j+=1
    segs.append([keep[i],i/100,j/100]);i=j
xs=[t['x'] for t in track]
def activity(s,e):
    if any(s<=c[0]<=e for c in CLICKS): return True
    fr=[t for t in track[int(s*30):int(e*30)] if t['x'] is not None]
    if len(fr)<2: return False
    p=np.array([(t['x'],t['y']) for t in fr]);mv=np.abs(np.diff(p,axis=0)).sum()
    return mv>150
plan=[]
for k,(sp,s,e) in enumerate(segs):
    if sp: plan.append([s,e,1.0]);continue
    g=e-s
    if k==0: continue  # leading silence
    if g<=0.5: plan.append([s,e,1.0])
    elif activity(s,e): plan.append([s,e,2.0])
    else:
        plan.append([s,s+0.15,1.0]);plan.append([e-0.15,e,1.0])
# apply removals
def sub(plan,r0,r1):
    out=[]
    for s,e,v in plan:
        if e<=r0 or s>=r1: out.append([s,e,v])
        else:
            if s<r0: out.append([s,r0,v])
            if e>r1: out.append([r1,e,v])
    return out
for r in REMOVE: plan=sub(plan,*r)
# merge contiguous same speed
mp=[]
for s,e,v in plan:
    if e-s<0.02: continue
    if mp and abs(mp[-1][1]-s)<1e-6 and mp[-1][2]==v: mp[-1][1]=e
    else: mp.append([s,e,v])
HOOK=[27.15,30.05,1.0]
final=[HOOK]+mp
t=0;outsegs=[]
for s,e,v in final:
    d=(e-s)/v; outsegs.append({"src0":round(s,3),"src1":round(e,3),"speed":v,"out0":round(t,3),"out1":round(t+d,3)}); t+=d
print("output length",round(t,2),"segments",len(outsegs), "2x:",sum(1 for o in outsegs if o['speed']>1))
json.dump(outsegs,open('edl.json','w'),indent=0)
