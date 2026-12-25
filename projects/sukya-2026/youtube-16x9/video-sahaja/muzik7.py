# Muzik versi video sahaja (86 s): "Terminus" - Scott Buckley (CC BY 4.0), dipadankan ke 120 BPM + hentaman sendiri
import subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
np.random.seed(3);SR=48000;TOT=86.0;n=int((TOT+3)*SR)
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','lagu/sb_terminus.mp3','-af',f'rubberband=tempo={120/114}:transients=crisp:pitchq=quality','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
P0=.0401*114/120
o=np.zeros((n,2));X=lambda x:np.clip(x,0,1)
def seg(b,t,a,z,fi,fo,g):  # rentak b lagu jatuh pada t; dengar dari a hingga z
    s=P0+b*.5-t;i0=int((a-fi)*SR);i1=int((z+fo)*SR);i0=max(i0,0,int(-s*SR)+1);T=np.arange(i0,i1)/SR;j=np.arange(i0,i1)+int(s*SR);k=j<len(y);T,j=T[k],j[k]
    e=np.sin(X((T-a+fi)/max(fi,1e-3))*np.pi/2)*np.cos(X((T-z)/max(fo,1e-3))*np.pi/2);o[i0:i0+len(j)]+=y[j]*(e*g(T))[:,None]
db=lambda x:10**(x/20)
seg(49,4,0,10,.05,.30,lambda T:db(np.interp(T,[0,2,3.7,4,10],[4,4,2,3.5,3.5])))
G=lambda T:db(np.interp(T,[10,26.5,44,62,78],[.5,0,-.3,-.6,-.4]))
seg(181,10,10,61.96,.02,.08,G)
seg(285+56,62,62,78,.04,.25,G)  # langkau 56 rentak (14 bar) di titik nada paling serupa
seg(469,81,78,TOT+.5,.05,.1,lambda T:db(np.interp(T,[78,80.8,81,86],[-2.5,-2,1,3])))
dry=np.zeros((n,2));wet=np.zeros((n,2))
def put(b,t,x,g,pan=0,w=.5):
    i=int(t*SR);m=min(len(x),n-i);s=np.stack([x*(1-pan),x*(1+pan)],1)[:m]*g;dry[i:i+m]+=s;wet[i:i+m]+=s*w
Q=lambda d:np.arange(int(d*SR))/SR
def tapis(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def boom(t,g):
    q=Q(2.4);put(0,t,np.sin(2*np.pi*np.cumsum(36+58*np.exp(-q*11))/SR)*np.exp(-q*2.1)+.5*tapis(np.random.randn(len(q)),120,2600)*np.exp(-q*13),g,w=.5)
def taiko(t,g,f=74,pan=0):
    q=Q(.7);put(0,t,np.sin(2*np.pi*np.cumsum(f+f*.9*np.exp(-q*34))/SR)*np.exp(-q*7)+.8*tapis(np.random.randn(len(q)),500,4200)*np.exp(-q*48),g,pan,.55)
def desir(t,d,g):  # naik ke arah t
    q=np.linspace(0,1,int(d*SR));z=np.random.randn(len(q));x=np.zeros(len(q));L=len(q)
    for j in range(10):
        f=260*2**(j*.55);w=np.clip(1-abs(q*9-j),0,1);x+=tapis(z,f,min(f*2.3,20000))*w
    put(0,t-d,x*q**2.4*np.clip((1-q)*60,0,1),g,w=.3)
def simbal(t,g,d=2.6):
    q=Q(d);x=sosfilt(butter(2,4200,'high',fs=SR,output='sos'),np.random.randn(len(q)))*np.exp(-q*2.1);put(0,t,x,g,.12,.4)
# larian 0-2s: tapak kaki sekata; pecut 2-4s: taiko dan tapak makin laju
boom(.05,.42);desir(.3,.28,.10)
q=Q(.09);ts=.12
while ts<3.95:
    k=round(ts*10);p=np.clip((ts-2)/.5,0,1);put(0,ts,tapis(np.random.randn(len(q)),240,2600)*np.exp(-q*60),.20+.10*p,.25*(-1)**k,.3);ts+=1/(2*(1.55+1.0*p))
for t,g in((.5,.34),(1,.40),(1.5,.44),(1.75,.36)):taiko(t,g,70)
boom(2,.72);simbal(2,.07);desir(2,.9,.20);desir(4,1.9,.46)
for k in range(8):taiko(2+k*.25,.42+.03*k,[78,98][k%2],.15*(-1)**k)
for k in range(8):taiko(3+k*.125,.28+.035*k,112,.3*(-1)**k)
desir(8,1.2,.28);desir(10,1.0,.28);desir(78,1.2,.22);desir(81,1.6,.30)
for t,g in((4,1.1),(8,1.0),(10,.62),(78,.62),(81,1.05)):boom(t,g);taiko(t,.55*g,62);simbal(t,.13*g)
for t,g in((4.38,.5),(5,.38),(5.75,.36),(6.05,.36),(8.3,.55),(78.45,.4),(81.55,.45)):taiko(t,g,70)
# hentaman sederhana pada setiap pertukaran babak
for t in(13,29,34,40,44,51,62,68):boom(t,.42);taiko(t,.34,66);desir(t,1.3,.13);simbal(t,.05)
ir=np.random.randn(int(2.2*SR),2)*np.exp(-np.arange(int(2.2*SR))/SR*2.9)[:,None];ir=sosfilt(butter(2,[180,6500],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
w=np.stack([fftconvolve(wet[:,c],ir[:,c])[:n] for c in(0,1)],1)
def hidup(x):return np.tanh(x)
fx=(np.tanh(dry*1.1)*.42+w*.30)
# lagu merendah sekejap setiap kali hentaman besar supaya hentaman jelas
T=np.arange(n)/SR;dk=np.ones(n)
for t in(4,8,81):dk*=1-.28*np.exp(-np.maximum(T-t,0)*7)*(T>=t)
mix=o*dk[:,None]*1.0+fx;mix=mix[:int(TOT*SR)];f=int(1.0*SR);mix[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None];mix/=max(1,np.abs(mix).max()/.98)*1.0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','highpass=f=28,equalizer=f=280:t=q:w=1:g=-1.5,acompressor=threshold=-12dB:ratio=1.6:attack=30:release=250:makeup=1.1,volume=2.7dB,alimiter=limit=0.8:attack=4:release=90:level=false','-c:a','pcm_s16le','hf/yt/assets/muzik.wav'],stdin=subprocess.PIPE);p.communicate(mix.astype(np.float32).tobytes())
