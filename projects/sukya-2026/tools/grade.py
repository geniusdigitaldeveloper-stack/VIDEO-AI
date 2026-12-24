import json,subprocess,sys,numpy as np,cv2,os
from multiprocessing import Pool
cv2.setNumThreads(1)
P=json.load(open('plan/scenes.json'))['scenes'];ST={x[0]:x for x in json.load(open('plan/stats.json'))}
FPS=30;W,H=1080,1920
PATH={'35':[(0,.18),(.7,.15),(1.1,.14),(1.9,.34),(2.4,.5),(3,.5)],'O3':[(0,.17),(.7,.14)],'23':[(0,.25),(.2,.27),(.5,.30),(.9,.38),(1.3,.53),(1.5,.64),(1.7,.75),(1.8,.8)],'02':[(0,.72),(.4,.67),(.8,.65),(1.0,.59),(1.2,.56),(1.4,.49),(1.6,.42)],'47':[(0,.16),(.6,.18),(.8,.21),(1.2,.31),(1.4,.41),(1.6,.5),(1.8,.58)],'48':[(0,.8),(.8,.75),(1.4,.76)],'O2':[(0,.52),(.35,.62),(.7,.74)]}
def cx(s,t):
    p=PATH.get(s['id']) or [(0,s['cx'][0]),(s['dur'],s['cx'][1])]
    return float(np.interp(t,[a for a,_ in p],[b for _,b in p]))
def params(s):
    _,mean,p5,med,p95,w,frac=ST[s['id']]
    n=s['clip'];night=n<=18
    g=np.ones(3)
    if w[0]:
        w=np.array(w,float);m=w.mean();k=.65 if 28<=n<=41 else .45
        g=np.clip((m/w)**k,.9,1.12)
    bp=np.clip(p5*.28,0,16);tgt=(124 if night else 138)
    x=np.clip((med-bp)/(255-bp),.15,.85);gam=np.clip(np.log(tgt/255)/np.log(x),.68,1.05)
    return g,bp,gam,night
def mk(s):
    g,bp,gam,night=params(s);i=np.arange(256,dtype=np.float32);L=[]
    for c in range(3):
        v=np.clip((i*g[c]-bp)/(255-bp),0,1)**gam
        L.append(np.clip(v*255,0,255))
    lut=np.stack(L,1).astype(np.uint8)[:,::-1] # BGR
    x=i/255; k=.42
    sc=np.clip(x+k*(x-.5)*x*(1-x)*2.0,0,1)     # S-curve
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);r=((xx/W-.5)**2*1.1+(yy/H-.47)**2*1.25)
    vig=np.clip(1-.42*np.clip(r-.12,0,1),.8,1).astype(np.float32)
    return lut.reshape(1,256,3),(sc*255).astype(np.float32),vig,night
def grade(im,K,up):
    lut,sc,vig,night=K
    if up: im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
    im=cv2.LUT(im,lut);yc=cv2.cvtColor(im,cv2.COLOR_BGR2YCrCb).astype(np.float32);Y=yc[...,0]
    sm=cv2.resize(Y,(W//8,H//8),interpolation=cv2.INTER_AREA)
    base=cv2.resize(cv2.GaussianBlur(sm,(0,0),14),(W,H),interpolation=cv2.INTER_LINEAR)/255
    mid=cv2.resize(cv2.GaussianBlur(sm,(0,0),3.2),(W,H),interpolation=cv2.INTER_LINEAR)
    # angkat bayang, tahan highlight
    sh=np.clip((.50-base)/.50,0,1)*np.clip(Y/42,0,1);hi=np.clip((base-.58)/.42,0,1)
    r=1+(.42 if night else .62)*sh-.17*hi
    Y1=Y*r+.17*(Y-mid)*np.clip(1.2-np.abs(Y-128)/128,0,1)
    f1=cv2.GaussianBlur(Y,(0,0),1.4);f2=cv2.GaussianBlur(Y,(0,0),3.0)
    d=(Y-f1)*.85+(f1-f2)*.40;th=2.2 if night else 1.4
    d=np.sign(d)*np.maximum(np.abs(d)-th,0);d=np.clip(d,-18,18)
    Y1=np.clip(Y1,0,255);Y1=np.interp(Y1.ravel(),np.arange(256),sc).reshape(H,W).astype(np.float32)
    Y1=np.clip((Y1+d)*vig,0,255)
    cr=yc[...,1]-128;cb=yc[...,2]-128;c=np.sqrt(cr*cr+cb*cb)
    skin=np.clip(1-np.abs(cr-20)/18,0,1)*np.clip(1-np.abs(cb+18)/20,0,1)
    q=(1+.30*np.clip(1-c/75,0,1))*(1-.12*skin)*np.clip((Y1+30)/(Y*1.0+30),.8,1.25)**.6
    yc[...,0]=Y1;yc[...,1]=128+cr*q;yc[...,2]=128+cb*q
    return cv2.cvtColor(np.clip(yc,0,255).astype(np.uint8),cv2.COLOR_YCrCb2BGR)
def reader(s,ss,d):
    big=s['file'][:4]!='IMG_';h=H if big else 1080
    w=int(round(h*16/9)) if s['file'].find('PAR-0014')<0 else int(round(h*2688/1520));w-=w%2
    dn='hqdn3d=2.2:2:5:5' if s['clip']<=18 else 'hqdn3d=1:1:2.5:2.5'
    return w,h,subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i','raw/'+s['file'],'-t',f'{d:.3f}','-an','-vf',f'fps={FPS},{dn},scale={w}:{h}:flags=lanczos,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
def crop(fr,w,h,c):
    cw=int(round(h*9/16));cw+=cw%2;x=int(round(np.clip(c*w-cw/2,0,w-cw)));return fr[:,x:x+cw]
def run(s):
    out=f'hf/sukya/assets/{s["id"]}.mp4';n=round((s['t']+s['dur'])*FPS)-round(s['t']*FPS)
    K=mk(s);w,h,p=reader(s,s['src_in'],s['dur']+.4)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-g','15','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    last=None
    for i in range(n+2):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3: last=grade(crop(np.frombuffer(b,np.uint8).reshape(h,w,3),w,h,cx(s,i/FPS)),K,h!=H)
        if last is None: return s['id']+' KOSONG'
        e.stdin.write(last.tobytes())
    p.stdout.close();p.terminate();e.stdin.close();e.wait();return None
def test(s):
    m=s['dur']*.5;w,h,p=reader(s,s['src_in']+m,.2);b=p.stdout.read(w*h*3);p.kill()
    c=crop(np.frombuffer(b,np.uint8).reshape(h,w,3),w,h,cx(s,m));a=cv2.resize(c,(W,H),interpolation=cv2.INTER_LANCZOS4)
    g=grade(c,mk(s),h!=H);cv2.imwrite(f'gt/{s["id"]}_full.jpg',np.hstack([a,g]))
    t=cv2.resize(np.hstack([a,g]),(432,384),interpolation=cv2.INTER_AREA);cv2.putText(t,s['id'],(6,28),0,.9,(0,255,255),2);cv2.imwrite(f'gt/{s["id"]}.png',t)
if __name__=='__main__':
    ids=sys.argv[2:];L=[s for s in P if not ids or s['id'] in ids]
    os.makedirs('gt',exist_ok=True);os.makedirs('hf/sukya/assets',exist_ok=True)
    with Pool(4) as q:
        for r in q.imap_unordered(test if sys.argv[1]=='test' else run,L):
            if r: print(r)
    if sys.argv[1]=='test':
        T=[cv2.imread(f'gt/{s["id"]}.png') for s in L];T+=[np.zeros_like(T[0])]*(-len(T)%4)
        cv2.imwrite('gt/sheet.png',np.vstack([np.hstack(T[i:i+4]) for i in range(0,len(T),4)]))
