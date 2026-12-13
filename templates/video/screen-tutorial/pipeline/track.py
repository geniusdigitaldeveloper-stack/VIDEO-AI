import cv2,numpy as np,json
cap=cv2.VideoCapture('dl/raw.mp4'); fps=cap.get(5)
res=[];prev=None;i=0
while True:
    ok,f=cap.read()
    if not ok: break
    small=cv2.resize(f,(517,777),interpolation=cv2.INTER_AREA)
    hsv=cv2.cvtColor(small,cv2.COLOR_BGR2HSV)
    m=cv2.inRange(hsv,(31,170,190),(44,255,255))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    best=None
    for k in range(1,n):
        a=st[k,4]
        if 4<=a<=200 and st[k,2]<=20 and st[k,3]<=24:
            if best is None or a>best[0]: best=(a,st[k,0],st[k,1])
    g=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
    if best: # mask cursor area from diff
        x,y=best[1],best[2]; g=g.copy(); g[max(0,y-6):y+30,max(0,x-6):x+26]=0
    d=float(np.mean(cv2.absdiff(g,prev))) if prev is not None else 0
    prev=g
    res.append({"t":i/fps,"x":(int(best[1])*2 if best else None),"y":(int(best[2])*2 if best else None),"d":d})
    i+=1
json.dump(res,open('track.json','w'))
found=sum(1 for r in res if r['x'] is not None)
print(i,found)
