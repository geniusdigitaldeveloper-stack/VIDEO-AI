# Muzik epik asal: D minor -> E minor, 120 BPM, orkestra soundfont + impak sintetik
import mido,subprocess,numpy as np,random,json
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
from concurrent.futures import ThreadPoolExecutor
random.seed(7);np.random.seed(7);SR=48000;B=.5;TOT=json.load(open('yt/scenes.json'))['total'];HIT=TOT-4.5
N=[];add=lambda st,t,d,n,v:N.append((st,t+random.uniform(0,.008),d,int(n),int(max(1,min(127,v+random.uniform(-4,4))))))
C={'Dm':(38,[62,65,69]),'Bb':(34,[62,65,70]),'F':(41,[60,65,69]),'C':(36,[60,64,67]),'Gm':(43,[62,67,70]),'A':(33,[61,64,69]),'D':(38,[62,66,69])}
L1=['Dm','Bb','F','C'];L2=['Dm','Gm','Bb','C'];L3=['Bb','C','Dm','F']
M1=[(0,2,62),(2,1.5,69),(3.5,.5,67),(4,2,65),(6,1,62),(7,1,65),(8,2.5,72),(10.5,.5,69),(11,1,65),(12,3,67),(15,1,64)]
M2=[(0,2,69),(2,1.5,74),(3.5,.5,72),(4,2,70),(6,1,65),(7,1,70),(8,2,69),(10,1,72),(11,1,77),(12,3,76),(15,1,72)]
M3=[(0,2,74),(2,1,70),(3,1,74),(4,2,76),(6,1,72),(7,1,76),(8,3,77),(11,1,74),(12,2,72),(14,1,77),(15,1,81)]
# (mula s, tamat s, tahap 1-5, progresi, melodi, transpose)
SEC=[(0,4,2,L1,None,0),(4,8,3,L3,None,0),(8,14,4,L1,None,0),(14,22,3,L1,M1,0),(22,30,3,L2,M1,0),(30,38,4,L1,M1,0),(38,46,4,L2,M1,0),(46,52,4,L1,None,0),(52,60,5,L1,M2,0),(60,66,1,L2,None,0),(66,74,5,L1,M2,0),(74,78,4,L3,None,0),(78,86,3,L1,M1,0),(86,94,4,L1,M1,0),(94,102,5,L1,M2,2),(102,110,5,L3,M3,2)]
for a,b,l,pr,mel,tr in SEC:
    for k in range(int((b-a)/2)):
        t=a+k*2;ro,ch=C[pr[k%4]];ro+=tr;ch=[c+tr for c in ch];last=t+2>=b
        for c in ch: add('pad',t,2.02,c,46+l*7);add('pad',t,2.02,c-12,42+l*7)
        add('low',t,1.95,ro,62+l*9);add('low',t,1.95,ro+12,56+l*8)
        pat=[0,0,7,0,12,0,7,3 if pr[k%4] in('Dm','Gm') else 4]
        for i in range(8):                                   # ostinato
            v=(58+l*9)*(1.12 if i%4==0 else .92);n=ro+12+pat[i]
            add('ost',t+i*.25,.2,n+12,v);add('piz',t+i*.25,.2,n+12,v*.95)
            if l>=3: add('ost',t+i*.25,.19,n+24,v*.86)
            if l>=4:add('ost',t+i*.25+.125,.11,n+12,v*.7)
        if l==1:
            for i in range(8): add('harp',t+i*.25,.6,[ch[0],ch[1],ch[2],ch[0]+12,ch[1]+12,ch[0]+12,ch[2],ch[1]][i]+12,66)
        if l>=4:
            for c in ch: add('choir',t,2,c+(12 if l==5 else 0),58+l*8)
            for c in(ro+12,ro+19,ro+24): add('trom',t,1.5,c,60+l*10);
            for i in(0,3,6) if l==5 else(0,): add('trom',t+i*.25,.22,ro+24,72+l*9)
        # perkusi
        tk={1:[],2:[0,4],3:[0,3,4,6],4:[0,2,3,4,6,7],5:[0,1.5,2,3,4,5.5,6,7]}[l]
        for i in tk: v=(74+l*9)*(1.1 if i in(0,4) else .8);add('taiko',t+i*.25,.6,43 if i in(0,4) else 50,v);add('taiko',t+i*.25,.6,38,v*.8)
        if l>=2: add('timp',t,.9,ro+12 if ro<40 else ro,70+l*9)
        if l>=4: add('timp',t+1,.4,ro+12 if ro<40 else ro,68+l*7);add('kit',t,.5,36,70+l*8);add('kit',t+1,.5,36,58+l*8)
        if l==5:
            for i in range(16): add('kit',t+i*.125,.1,38,[78,34,44,34,70,34,48,40][i%8])
        if last and l>=2:
            for i in range(8): add('taiko',t+1+i*.125,.4,43+(i%3)*3,58+i*8);add('kit',t+1+i*.125,.1,38,36+i*9)
    if mel:
        for k in range(int((b-a)/8)):
            for q,d,n in mel:
                t=a+k*8+q*B;add('horn',t,d*B*.98,n+tr,92+l*5);add('horn',t,d*B*.98,n+tr-12,82+l*5)
                if l==5: add('trum',t,d*B*.95,n+tr,96);add('vln',t,d*B,n+tr+12,100)
                elif l>=4: add('vln',t,d*B,n+tr+12,84)
    if l>=3: add('kit',a,2,49,70+l*9)
# penutup: pukulan setiap rentak lalu pukulan akhir E major
for i in range(int(round((HIT-110)/B))):
    t=110+i*B;v=88+i*5;ro=36+[0,0,2,2,4,4][i%6]
    for n in(43,38):add('taiko',t,.8,n,v)
    add('timp',t,.5,ro+12,v);add('kit',t,.4,36,v)
    for c in(ro+12,ro+19,ro+24):add('trom',t,.3,c,v)
    for c in(ro+24,ro+28,ro+31):add('trum',t,.3,c,v-6);add('ost',t,.3,c+12,v)
    for j in range(4):add('kit',t+j*.125,.1,38,44+i*9+j*5);add('taiko',t+j*.125,.3,50,40+i*9)
for n in(28,40,52):add('low',HIT,4,n,124)
for n in(52,56,59,64,68,71,76):add('pad',HIT,4,n,112);add('choir',HIT,4,n+(12 if n<60 else 0),112)
for n in(52,59,64,68,71):add('horn',HIT,3.6,n,122);add('trom',HIT,3.4,n-12,118)
for n in(64,71,76,80):add('trum',HIT,3.2,n,116);add('vln',HIT,4,n+7 if n==80 else n+12,108)
for n in(43,38,50):add('taiko',HIT,2,n,127)
add('timp',HIT,2,40,127);add('kit',HIT,3,49,125);add('kit',HIT,3,57,122);add('kit',HIT,2,36,127);add('bell',HIT,4,64,96);add('bell',0,3,62,70);add('taiko',0,2,38,120);add('kit',0,3,49,92)
ST=dict(pad=(48,.62,.3),low=(43,.62,.18),ost=(48,.95,.16),piz=(45,.8,.16),harp=(46,.95,.34),choir=(52,.5,.42),trom=(57,.55,.26),horn=(60,.95,.32),trum=(61,.5,.28),vln=(48,.55,.32),taiko=(116,.45,.3),timp=(47,.6,.3),kit=(48,.6,.26),bell=(14,.35,.5))
def ren(s):
    pg,_,_=ST[s];mf=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();mf.tracks.append(tr);ch=9 if s=='kit' else 0
    tr.append(mido.MetaMessage('set_tempo',tempo=500000));tr.append(mido.Message('program_change',channel=ch,program=pg));tr.append(mido.Message('control_change',channel=ch,control=91,value=0));tr.append(mido.Message('control_change',channel=ch,control=93,value=0))
    ev=[]
    for x,t,d,n,v in N:
        if x==s: ev+=[(int(t*1920),1,n,v),(int((t+d)*1920),0,n,0)]
    p=0
    for t,on,n,v in sorted(ev): tr.append(mido.Message('note_on',channel=ch,note=n,velocity=v,time=t-p));p=t
    mf.save(f'yt/mz/{s}.mid');subprocess.run(['fluidsynth','-ni','-R','0','-C','0','-g','.5','-r',str(SR),'-F',f'yt/mz/{s}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'yt/mz/{s}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    a=wavfile.read(f'yt/mz/{s}.wav')[1].astype(np.float32)/32768;o=np.zeros((int((TOT+4)*SR),2),np.float32);a=a[:len(o)];o[:len(a)]=a;return o
with ThreadPoolExecutor(3) as e:R=dict(zip(ST,e.map(ren,ST)))
n=len(R['pad']);tt=np.arange(int(3.2*SR))/SR
ir=np.random.randn(len(tt),2)*np.exp(-tt/.62)[:,None];ir=sosfilt(butter(2,[180,6200],'band',fs=SR,output='sos'),ir,axis=0);ir=np.vstack([np.zeros((int(.022*SR),2)),ir]);ir/=np.sqrt((ir**2).sum(0))
dry=np.zeros((n,2));wet=np.zeros((n,2))
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x,axis=0)
for s,(pg,g,w) in ST.items():
    a=R[s];pk=np.sqrt((a[np.abs(a).max(1)>.004]**2).mean())+1e-6;a=a*(.075/pk) *g
    if s in('taiko','timp'):a=np.tanh(a*2.2)/1.5
    if s not in('taiko','timp','low','kit'):a=hp(a,110)
    dry+=a*(1-w*.5);wet+=a*w*1.5
# impak sub, riser
def boom(t,g):
    q=np.arange(int(1.9*SR))/SR;x=np.sin(2*np.pi*np.cumsum(34+44*np.exp(-q*9))/SR)*np.exp(-q*2.4)*g;i=int(t*SR);m=min(len(x),n-i);dry[i:i+m]+=x[:m,None]
def riser(t1,d,g):
    k=int(d*SR);q=np.linspace(0,1,k);z=np.random.randn(k,2);o=np.zeros_like(z)
    for j in range(8):
        f=300*2**(j*.62);s=slice(int(j*k/8),int((j+1)*k/8));o[s]=sosfilt(butter(2,[f,f*2.6],'band',fs=SR,output='sos'),z,axis=0)[s]
    i=int(t1*SR)-k;e=np.convolve(np.ones(400)/400,q**2.6,'same');wet[i:i+k]+=o*e[:,None]*g
for t,g in((0,.2),(9.1,.55),(12,.5),(13.5,.32),(32.5,.32),(36.5,.26),(51.5,.42),(55.5,.32),(66.5,.42),(79.5,.26),(89.5,.32),(94,.42),(105.5,.34),(110.5,.36),(HIT,.6)):boom(t,g)
for t,d,g in((9.1,1.1,.11),(12,1.2,.09),(13.5,.6,.08),(32.5,2,.06),(51.5,3,.09),(55.5,1.5,.06),(66.5,3.5,.1),(89.5,2,.06),(94,3,.1),(105.5,2,.07),(110.5,.7,.08),(HIT,2.8,.13)):riser(t,d,g)
# bunyi intro: tapak kaki pelari ikut langkah, desir setiap panel, pita & teks
def desir(t,d,g,ke=1):
    k=int(d*SR);u=np.linspace(0,1,k);z=np.random.randn(k);o=np.zeros(k)
    for j in range(10):
        f=500*2**(3.2*np.sin(np.pi*(j+.5)/10));s=slice(int(j*k/10),int((j+1)*k/10));o[s]=sosfilt(butter(2,[f,min(f*2,20000)],'band',fs=SR,output='sos'),z)[s]
    o*=np.sin(np.pi*u)**2*g;p=np.clip(.5+ke*(u-.5)*.9,0,1);i=max(0,int(t*SR));m_=min(k,n-i);st=np.stack([o*(1-p),o*p],1)[:m_];dry[i:i+m_]+=st;wet[i:i+m_]+=st*.4
def tap(t,y,g,pan=.5):
    i=int(t*SR);y=np.asarray(y)*g;st=np.stack([y*(1.3-.6*pan),y*(.7+.6*pan)],1);dry[i:i+len(y)]+=st;wet[i:i+len(y)]+=st*.3
_q=lambda d:np.arange(int(d*SR))/SR
def nada(f0,f1,d,k):q=_q(d);return np.sin(2*np.pi*(f1*q+(f0-f1)*(1-np.exp(-q*40))/40))*np.exp(-q*k)
def bising(lo,hi,d,k,at=0):
    q=_q(d);z=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),np.random.randn(len(q)))*np.exp(-q*k);return z*np.clip(q/at,0,1) if at else z
def petik(f,d,k): # tali busur
    q=_q(d);return sum(np.sin(2*np.pi*f*h*q)/h*np.exp(-q*k*h) for h in(1,2,3,4))
sepak=nada(190,62,.28,17)+.5*bising(400,2500,.28,60)
tap(.5,sepak,.55);tap(1,nada(150,80,.2,25)+.3*bising(300,1200,.2,50),.35)
tap(1.5,bising(90,320,.3,5,.08),.5)                                      # bola boling bergolek
for i,(d,f) in enumerate(((0,1150),(.018,1420),(.05,980),(.09,1650),(.14,1240),(.2,1050))):tap(1.78+d,nada(f*1.1,f,.16,38)+.4*bising(1500,6000,.16,70),.3*(1-i*.11),.6)
tap(2.25,nada(520,330,.2,26)+.6*bising(900,5000,.2,55),.5)                # tenis
tap(2.75,nada(1900,1750,.12,45),.16);tap(3.2,bising(500,2600,.3,9,.1),.18)
tap(3.75,nada(980,700,.12,45)+.9*bising(2000,8000,.12,60),.4)             # badminton
tap(4.25,nada(1750,1500,.09,60)+.3*bising(2500,7000,.09,90),.42);tap(4.5,nada(1500,1350,.07,75),.12)
tap(5.25,petik(118,.5,8)+.5*bising(1200,5000,.5,40),.3);tap(5.27,bising(1500,6000,.35,8,.05),.14) # anak panah
tap(5.75,nada(330,180,.22,20),.45);tap(6.5,bising(500,7000,.6,8,.02)+.5*nada(420,160,.6,14),.36)   # lantun, percikan air
tap(7.25,nada(360,200,.22,20),.45);tap(8,nada(300,190,.15,30),.3)
for i_ in range(5):tap(7.86+i_*.25 if i_<4 else 8.8,nada(120,80,.12,45)+.5*bising(700,3800,.12,70),.22,.5+.1*(-1)**i_)
for t_,d_,g_,k_ in((.5,.5,.35,1),(2.25,.5,.35,1),(3.2,.55,.35,1),(5.25,.5,.4,1),(7.25,.7,.35,1),(8.6,.6,.9,1),(10,.35,.45,1),(10.1,.35,.45,-1),(11.85,.5,.6,1),(13,.8,.9,1),(110.2,.8,.8,1),(HIT+1.6,1,.3,1)): desir(t_,d_,g_,k_)
# pukulan taiko sintetik: badan 150->82Hz + kulit
hit=[(t_,n_,v_) for s_,t_,d_,n_,v_ in N if s_=='taiko' and n_!=38]
q=np.arange(int(.45*SR))/SR
for t_,n_,v_ in hit:
    f0=82 if n_<=43 else 108;x=np.sin(2*np.pi*np.cumsum(f0+f0*.9*np.exp(-q*38))/SR)*np.exp(-q*8.5)
    z=sosfilt(butter(2,[900,5200],'band',fs=SR,output='sos'),np.random.randn(len(q)))*np.exp(-q*55)
    y=(x*.8+z*.9)*.17*(v_/110)**1.7;i=int(t_*SR);m=min(len(y),n-i);pn=.12*np.sin(t_*7)
    st=np.stack([y*(1-pn),y*(1+pn)],1)[:m];dry[i:i+m]+=st;wet[i:i+m]+=st*.55
mix=dry+np.stack([fftconvolve(wet[:,c],ir[:,c])[:n] for c in(0,1)],1)
mix=mix[:int(TOT*SR)];f=int(.9*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]**1.3;mix/=np.abs(mix).max()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','highpass=f=34,bass=g=-3.5:f=75,equalizer=f=300:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=.8:g=4,treble=g=6:f=6500,acompressor=threshold=-16dB:ratio=2.2:attack=18:release=180:makeup=1.6,volume=-1dB,alimiter=limit=0.8:attack=4:release=80:level=false','-c:a','pcm_s16le','hf/yt/assets/muzik.wav'],stdin=subprocess.PIPE);p.communicate(mix.astype(np.float32).tobytes())
