import json,numpy as np,wave
w=wave.open('dl/audio16k.wav');a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
hop=160;E=np.array([np.sqrt((a[i:i+320]**2).mean()) for i in range(0,len(a)-320,hop)])
db=20*np.log10(E+1e-6)
thr=np.percentile(db,30)+12
print('thr',thr, np.percentile(db,[10,30,50,90]))
sp=db>thr
# islands
isl=[];i=0;n=len(sp)
while i<n:
    if sp[i]:
        j=i
        while j<n and sp[j]: j+=1
        isl.append([i*0.01,j*0.01]);i=j
    else:i+=1
# merge gaps<0.45
m=[]
for s,e in isl:
    if m and s-m[-1][1]<0.45: m[-1][1]=e
    else: m.append([s,e])
m=[x for x in m if x[1]-x[0]>0.12]
for x in m: print(f"{x[0]:.2f}-{x[1]:.2f}")
json.dump(m,open('islands.json','w'))
