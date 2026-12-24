import subprocess,numpy as np,cv2,pickle
from multiprocessing import Pool
cv2.setNumThreads(1)
R=[l.rstrip('\n').split('\t') for l in open('land.tsv')]
FPS=15
def f(r):
    n,_,fn,s,d=r;d=float(d)
    p=subprocess.run(['ffmpeg','-v','error','-skip_frame','default','-i','raw/'+fn,'-t','48','-vf',f'fps={FPS},scale=480:270,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    v=np.frombuffer(p,np.uint8).reshape(-1,270,480);M=[];S=[]
    for i in range(len(v)):
        S.append(cv2.Laplacian(v[i],cv2.CV_32F).std()/(v[i].std()+8))
        if i==0:continue
        a=cv2.goodFeaturesToTrack(v[i-1],160,.01,8);t=(9,9,0)
        if a is not None and len(a)>8:
            b,st,_=cv2.calcOpticalFlowPyrLK(v[i-1],v[i],a,None,winSize=(21,21),maxLevel=3);ok=st.ravel()==1
            if ok.sum()>8:
                A,_=cv2.estimateAffinePartial2D(a[ok],b[ok],ransacReprojThreshold=2)
                if A is not None:
                    c=A@np.array([240,135,1])-[240,135];t=(c[0],c[1],np.hypot(A[0,0],A[1,0])-1)
        M.append(t)
    M=np.array(M)*[FPS/480*100,FPS/480*100,FPS*100] # % lebar/s
    return n,s,d,M,np.array(S)
if __name__=='__main__':
    with Pool(4) as q:X=q.map(f,R,chunksize=1)
    pickle.dump(X,open('yt/motion.pkl','wb'))
    for n,s,d,M,S in X:
        sp=np.hypot(M[:,0],M[:,1]);jr=np.r_[0,np.hypot(np.diff(M[:,0]),np.diff(M[:,1]))]
        o=[]
        for L in (2.5,3.5):
            k=int(L*FPS)
            if len(sp)<k: o.append('-');continue
            c=[(sp[i:i+k].mean()+.8*jr[i:i+k].mean()+.5*np.percentile(sp[i:i+k],95),i) for i in range(0,len(sp)-k+1,3)]
            b,i=min(c);o.append(f'{L}s@{i/FPS:.1f} laju{sp[i:i+k].mean():.1f} maks{sp[i:i+k].max():.0f} goyang{jr[i:i+k].mean():.1f} tajam{S[i:i+k].mean()/np.percentile(S,90):.2f}')
        print(n,s,f'{d:.0f}s | semua laju{sp.mean():.0f} |',' | '.join(o))
