import numpy as np,json,wave
SR=48000
D=json.load(open('edl.json'));TOT=D[-1]['out1']
OUTRO=5.6; L=TOT+OUTRO+0.5; N=int(L*SR)
rng=np.random.default_rng(7)
t=np.arange(N)/SR
def note(f): return 440*2**((f-69)/12)
# --- calm instrumental: 84 bpm, progression Fmaj9 - Am7 - Dm9 - Bbmaj7 (in F)
bpm=84;beat=60/bpm;bar=4*beat
prog=[[53,57,60,64,67],[45,52,55,60,64],[50,57,60,64,65],[46,53,57,62,65]]
mus=np.zeros((N,2))
def env_adsr(n,a,r):
    e=np.ones(n); na=min(n//2,int(a*SR)); nr=min(n//2,int(r*SR))
    e[:na]=np.linspace(0,1,na); e[-nr:]*=np.linspace(1,0,nr); return e
nb=int(L/bar)+1
for b in range(nb):
    ch=prog[b%4]; s0=int(b*bar*SR); n=int(bar*SR*1.15)
    if s0>=N: break
    n=min(n,N-s0); tt=np.arange(n)/SR; e=env_adsr(n,1.2,1.4)
    pad=np.zeros(n)
    for k,m in enumerate(ch[1:]):
        f=note(m)
        for det in(-0.08,0.08):
            pad+=np.sin(2*np.pi*f*(1+det/100)*tt+k)*0.5+0.12*np.sin(2*np.pi*2*f*tt)
    pad*=e*0.035
    bass=np.sin(2*np.pi*note(ch[0]-12)*tt)*np.exp(-tt*0.9)*0.09
    mus[s0:s0+n,0]+=pad*1.0+bass; mus[s0:s0+n,1]+=pad*0.9+bass
    # e-piano arpeggio, 8th notes
    arp=[ch[1],ch[2],ch[3],ch[4],ch[3],ch[2],ch[4]+12-12,ch[2]]
    for i,m in enumerate(arp):
        st=s0+int(i*beat/2*SR); nn=int(1.6*SR)
        if st>=N: break
        nn=min(nn,N-st); u=np.arange(nn)/SR; f=note(m+12)
        tone=np.sin(2*np.pi*f*u+0.6*np.sin(2*np.pi*f*u)*np.exp(-u*6))*np.exp(-u*3.2)*0.045*(0.8+0.2*rng.random())
        pan=0.35+0.3*(i%2)
        mus[st:st+nn,0]+=tone*(1-pan);mus[st:st+nn,1]+=tone*pan
    # soft shaker on off-beats
    for i in range(8):
        st=s0+int((i+0.5)*beat/2*SR); nn=int(0.06*SR)
        if st+nn>=N: break
        sh=rng.standard_normal(nn)*np.exp(-np.arange(nn)/SR*60)*0.012
        sh=np.diff(np.concatenate([[0],sh]))
        mus[st:st+nn]+=sh[:,None]
# simple reverb: feedback delays
def reverb(x,dl=(0.031,0.047,0.071,0.093),g=0.45):
    y=x.copy()
    for d in dl:
        k=int(d*SR); z=np.zeros_like(x)
        for rep in range(6):
            off=k*(rep+1)
            if off>=len(x): break
            z[off:]+=x[:-off]*(g**(rep+1))
        y+=z*0.25
    return y
mus[:,0]=reverb(mus[:,0]);mus[:,1]=reverb(mus[:,1],dl=(0.037,0.053,0.067,0.101))
# fade in/out
fi=int(1.5*SR);mus[:fi]*=np.linspace(0,1,fi)[:,None]
fo=int(3.5*SR);mus[-fo:]*=np.linspace(1,0,fo)[:,None]
# --- ducking from voice envelope
v=np.fromfile('voice.f32',dtype=np.float32)
hop=480;ve=np.array([np.sqrt((v[i:i+hop]**2).mean()) for i in range(0,len(v)-hop,hop)])
vd=20*np.log10(ve+1e-6); active=(vd>-38).astype(float)
# attack 50ms, release 400ms
g=np.zeros_like(active);cur=0
for i,a in enumerate(active):
    cur = cur+(a-cur)*(0.6 if a>cur else 0.025); g[i]=cur
gain=10**((-10*g)/20)  # duck by 10 dB under voice
gfull=np.ones(N); gi=np.interp(np.arange(N),np.arange(len(gain))*hop,gain,right=1.0); gfull=gi
mus*=gfull[:,None]
# music base level: target ~ -30 LUFS-ish under -16 voice
mus*=0.75
# --- SFX
sfx=np.zeros((N,2))
def put(sig,at,vol=1.0,pan=0.5):
    s=int(at*SR); e=min(N,s+len(sig)); sig=sig[:e-s]
    sfx[s:e,0]+=sig*vol*(1-pan)*2*0.5+sig*vol*0.5*(1-abs(pan-0.5)); sfx[s:e,1]+=sig*vol*pan*2*0.5+sig*vol*0.5*(1-abs(pan-0.5))
def click():
    n=int(0.05*SR);u=np.arange(n)/SR
    s=np.sin(2*np.pi*2400*u)*np.exp(-u*180)*0.5+rng.standard_normal(n)*np.exp(-u*400)*0.25
    s+=np.sin(2*np.pi*900*u)*np.exp(-u*120)*0.3
    return s
def impact():
    n=int(1.6*SR);u=np.arange(n)/SR
    f=55+90*np.exp(-u*14)
    boom=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*3.5)*0.8
    noise=rng.standard_normal(n); 
    # lowpassed noise
    lp=np.convolve(noise,np.ones(40)/40,'same')*np.exp(-u*6)*0.8
    s=boom+lp; return s/np.abs(s).max()*0.7
def whoosh(d=0.7,up=True):
    n=int(d*SR);u=np.arange(n)/SR
    noise=rng.standard_normal(n)
    w=int(30); sm=np.convolve(noise,np.ones(w)/w,'same')
    hp=noise-sm
    env=np.sin(np.pi*u/d)**2
    mix=(sm*0.6+hp*0.15*(u/d if up else 1-u/d))*env
    return mix/np.abs(mix).max()*0.35
def pop():
    n=int(0.18*SR);u=np.arange(n)/SR
    f=500+900*u/0.18
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*28)*0.5
    return s
def chime():
    n=int(2.5*SR);u=np.arange(n)/SR;s=np.zeros(n)
    for i,m in enumerate([77,81,84,89]):
        st=int(i*0.09*SR); uu=u[:n-st]
        s[st:]+=np.sin(2*np.pi*note(m)*uu)*np.exp(-uu*2.2)*0.18
    return s
data=open('proj/data.js').read(); data=json.loads(data[data.index('=')+1:-1])
for c in data['clicks']:
    if c['hook']: continue
    put(click(),c['t'],0.55)
hk=[c for c in data['clicks'] if c['hook']][0]
put(whoosh(0.65),hk['t']-0.62,0.6)
put(impact(),hk['t'],0.75)
put(click(),hk['t'],0.5)
# step callout pops (soft)
for st in data['steps']: put(pop(),st['t']+0.05,0.18)
# subtle whoosh at zoom-ins (each click)
for c in data['clicks']:
    if not c['hook']: put(whoosh(0.5),c['t']-0.6,0.12)
# logo pops at 0.4 and 100s, outro whoosh+chime
for base in (0.35,100.0):
    put(pop(),base,0.3)
put(whoosh(0.9),TOT-0.2,0.45); put(chime(),TOT+0.9,0.5)
bed=mus+sfx
bed=np.clip(bed,-0.98,0.98)
w=wave.open('proj/assets/bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((bed*32767).astype(np.int16).tobytes());w.close()
print('bed len',L)
