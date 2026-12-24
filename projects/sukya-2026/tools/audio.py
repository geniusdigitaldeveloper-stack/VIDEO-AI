import json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('plan/scenes.json'));P=D['scenes'];SR=48000;X=.09;TOT=round(D['total']*30)/30
def get(f,a,d):
    pre=max(0,-a);a=max(0,a)
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{a:.4f}','-t',f'{d-pre:.4f}','-i','raw/'+f,'-vn','-ac','2','-ar',str(SR),'-af','highpass=f=80','-f','f32le','-'],capture_output=True).stdout
    v=np.frombuffer(p,np.float32).reshape(-1,2);n=int(d*SR);o=np.zeros((n,2),np.float32);k=int(pre*SR);v=v[:n-k];o[k:k+len(v)]=v;return o
def tgt(s):
    i=s['id'];c=s['clip']
    if i in('27',):return -16
    if i[0]=='O':return -17.5
    if i=='E1':return -18
    if 51<=c<=63:return -25
    if i in('05','06','07','17','23','25','35'):return -19
    return -21
def f(s):
    a=get(s['file'],s['src_in']-X,s['dur']+2*X);r=20*np.log10(np.sqrt((a**2).mean())+1e-7)
    g=float(np.clip(tgt(s)-r,-24,17));return a*10**(g/20),round(r),round(g)
S=P+[dict(id='END',clip=0,file='IMG_4487.MOV',src_in=1.0,dur=TOT-P[-1]['t']-P[-1]['dur'],t=P[-1]['t']+P[-1]['dur'])]
with ThreadPoolExecutor(4) as e:R=list(e.map(f,S))
R[-1]=(R[-1][0]*np.linspace(1,0,len(R[-1][0]))[:,None]**1.4*10**(0/20),)+R[-1][1:]
M=np.zeros((int(TOT*SR)+SR,2),np.float32)
for s,(a,r,g) in zip(S,R):
    n=int(2*X*SR);w=np.ones(len(a),np.float32);q=np.sin(np.linspace(0,np.pi/2,n));w[:n]=q;w[-n:]=q[::-1]
    i=int((round(s['t']*30)/30-X)*SR);a=a*w[:,None]
    if i<0:a=a[-i:];i=0
    M[i:i+len(a)]+=a
M=M[:int(TOT*SR)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','acompressor=threshold=-14dB:ratio=2.5:attack=8:release=160,volume=2dB,alimiter=limit=0.72:level=false','hf/sukya/assets/bunyi-asal.wav'],stdin=subprocess.PIPE);p.communicate(M.astype(np.float32).tobytes())
print([(s['id'],r,g) for s,(a,r,g) in zip(S,R) if g>=15])
