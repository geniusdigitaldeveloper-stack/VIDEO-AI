import cv2,json,numpy as np
r=json.load(open('track.json'));fps=30;n=len(r)
xs=[x['x'] for x in r];ys=[x['y'] for x in r]
last=None
for i in range(n):
    if xs[i] is not None: last=(xs[i],ys[i],i)
    elif last and i-last[2]<=45: xs[i],ys[i]=last[0],last[1]
cap=cv2.VideoCapture('dl/raw.mp4')
G=[]
while True:
    ok,f=cap.read()
    if not ok:break
    G.append(cv2.cvtColor(cv2.resize(f,(517,777),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32))
out=[];i=6
while i<n-4:
    if xs[i] is None: i+=1;continue
    pts=np.array([(xs[k],ys[k]) for k in range(i-5,i+1) if xs[k] is not None])
    if len(pts)<4 or np.ptp(pts,axis=0).max()>8: i+=1;continue
    cx,cy=xs[i]//2,ys[i]//2
    x0,x1=max(0,cx-90),min(517,cx+90);y0,y1=max(0,cy-90),min(777,cy+90)
    a=G[i][y0:y1,x0:x1].copy();b=G[i+3][y0:y1,x0:x1].copy()
    # mask cursor
    for im in(a,b): im[max(0,cy-y0-8):cy-y0+16,max(0,cx-x0-8):cx-x0+14]=0
    ld=float(np.mean(np.abs(a-b)))
    if ld>3.0:
        A=G[i][:, :];B=G[i+3]
        (sx,sy),resp=cv2.phaseCorrelate(a,b)
        scroll = (abs(sy)>2 and resp>0.25)
        gd=float(np.mean(np.abs(G[i]-G[i+3])))
        if not scroll:
            out.append((round(i/fps,2),xs[i],ys[i],round(ld,1),round(gd,1),round(sy,1),round(resp,2)))
            i+=12;continue
    i+=1
for o in out: print(o)
print(len(out))
json.dump(out,open('clicks.json','w'))
