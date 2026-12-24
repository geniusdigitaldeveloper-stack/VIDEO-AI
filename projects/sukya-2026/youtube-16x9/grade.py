import json,subprocess,sys,numpy as np,cv2,os,time
from multiprocessing import Pool
cv2.setNumThreads(1)
FPS=60;W,H=1920,1080
ST={x[0]:x for x in json.load(open('plan/stats.json'))}
def params(n):
    _,mean,p5,med,p95,w,fr=ST[f'{n:02d}'];night=n<=18;g=np.ones(3)
    if w[0]:
        w=np.array(w,float);g=np.clip((w.mean()/w)**(.65 if 28<=n<=41 else .45),.9,1.12)
    bp=np.clip(p5*.28,0,16);t=124 if night else 138
    x=np.clip((med-bp)/(255-bp),.15,.85);return g,bp,np.clip(np.log(t/255)/np.log(x),.68,1.05),night
def mk(n):
    g,bp,gam,night=params(n);i=np.arange(256,dtype=np.float32)
    lut=np.stack([np.clip(np.clip((i*g[c]-bp)/(255-bp),0,1)**gam*255,0,255) for c in(2,1,0)],1).astype(np.uint8).reshape(1,256,3)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=(xx/W-.5)**2*1.1+(yy/H-.48)**2*1.1
    return lut,np.clip(1-.34*np.clip(r-.14,0,1),.86,1).astype(np.float32),night
def up(a): return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
def grade(im,K):
    lut,vig,night=K;yc=cv2.cvtColor(cv2.LUT(im,lut),cv2.COLOR_BGR2YCrCb);Yu,cr,cb=cv2.split(yc);Y=Yu.astype(np.float32)
    sm=cv2.resize(Y,(W//8,H//8),interpolation=cv2.INTER_AREA)
    b=cv2.GaussianBlur(sm,(0,0),14)/255;mid=cv2.GaussianBlur(sm,(0,0),3.2)
    r=1+(.42 if night else .62)*np.clip((.5-b)/.5,0,1)*np.clip(sm/42,0,1)-.17*np.clip((b-.58)/.42,0,1)
    Y1=cv2.multiply(Y,up(r.astype(np.float32)));Y1=cv2.addWeighted(Y1,1.12,up(mid),-.12,0)
    f1=cv2.GaussianBlur(Y,(0,0),1.1);f2=cv2.GaussianBlur(Y,(0,0),2.4)
    d=cv2.addWeighted(cv2.subtract(Y,f1),.75,cv2.subtract(f1,f2),.38,0);th=2.0 if night else 1.2
    d=np.clip(cv2.subtract(cv2.max(d,th),cv2.max(-d,th)),-16,16)
    x=np.clip(Y1,0,255)*(1/255);x+=.84*(x-.5)*x*(1-x);Y1=np.clip((x*255+d)*vig,0,255)
    s=(W//2,H//2);y0=cv2.resize(Y,s);y1=cv2.resize(Y1,s);R=cv2.resize(cr,s).astype(np.float32)-128;B=cv2.resize(cb,s).astype(np.float32)-128
    c=cv2.magnitude(R,B);skin=np.clip(1-np.abs(R-20)/18,0,1)*np.clip(1-np.abs(B+18)/20,0,1)
    q=up(((1+.28*np.clip(1-c/75,0,1))*(1-.12*skin)*np.clip((y1+30)/(y0+30),.8,1.25)**.6).astype(np.float32))
    cr=(cr.astype(np.float32)-128)*q+128;cb=(cb.astype(np.float32)-128)*q+128
    return cv2.cvtColor(cv2.merge([Y1.astype(np.uint8),np.clip(cr,0,255).astype(np.uint8),np.clip(cb,0,255).astype(np.uint8)]),cv2.COLOR_YCrCb2BGR)
def run(s):
    n=s['clip'];k=f'{n:02d}';out=f'hf/yt/assets/{k}.mp4';N=s['frames']+36;d=N/FPS+.3;pre=min(.5,s['src_in']);a=s['src_in']-pre
    inp=['ffmpeg','-v','error','-y','-ss',f'{a:.4f}','-t',f'{d+pre+.5:.3f}','-i','raw/'+s['file'],'-an']
    dn='hqdn3d=2:1.8:4:4' if n<=18 else 'hqdn3d=1:1:2.5:2.5';z=s['z'];zw,zh=int(W*z)//2*2,int(H*z)//2*2;px,py=[int(np.clip(c*q-o/2,0,q-o))//2*2 for c,q,o in((s['cx'],zw,W),(s['cy'],zh,H))];sc=f'fps={FPS},scale={zw}:{zh}:flags=lanczos'
    trf=f'yt/{k}.trf'
    subprocess.run(inp+['-vf',f'{sc},vidstabdetect=shakiness=7:accuracy=12:stepsize=6:result={trf}','-f','null','-'],check=True,stderr=subprocess.DEVNULL)
    vf=f'{sc},vidstabtransform=input={trf}:smoothing={s.get("smooth",45)}:maxshift=90:maxangle=0.04:optzoom=1:zoom=1:interpol=bicubic:crop=keep,crop={W}:{H}:{px}:{py},{dn},format=bgr24'
    p=subprocess.Popen(inp+['-vf',vf,'-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','16','-g','30','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    K=mk(n);sk=int(round(pre*FPS));w=0;last=None;sz=W*H*3
    for i in range(sk+N):
        b=p.stdout.read(sz)
        if len(b)==sz:
            if i<sk: continue
            last=grade(np.frombuffer(b,np.uint8).reshape(H,W,3),K).tobytes()
        if last is None: continue
        e.stdin.write(last);w+=1
    p.kill();e.stdin.close();e.wait();return k,w,s['frames']
if __name__=='__main__':
    os.makedirs('hf/yt/assets',exist_ok=True);L=json.load(open('yt/scenes.json'))['scenes'];ids=sys.argv[1:]
    L=[s for s in L if not ids or f"{s['clip']:02d}" in ids]
    with Pool(4) as q:
        for r in q.imap_unordered(run,L): print(*r,'' if r[1]>=r[2] else 'PENDEK',flush=True)
