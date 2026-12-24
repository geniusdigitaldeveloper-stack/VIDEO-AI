import json,pickle,numpy as np
X={x[0]:x for x in pickle.load(open('yt/motion.pkl','rb'))};L={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('land.tsv')}
# klip: (in, tempoh, zum, cx, cy); T1/T2/TB = video tambahan; K1-K4 = kolaj gambar
S=[('03',5.4,3,1.15,.565,.46),('07',6,5.5,1.15,.435,.55),('14',6.2,2.5,1.15,.52,.5),('15',2.6,2),('16',0,2),('17',.25,2),('18',2.2,2),('K1',0,4),
('20',1.42,2.5,1.5,.47,.47),('G95',0,2),('23',5.5,2.5,1.25,.55,.4),('G105',0,2),('T1',.15,3),('T2',.35,3),('27',22.7,4.5),('K2',0,4),
('31',.5,2),('32',1.8,2.5),('33',3.4,2.5),('G178',0,2),('35',2,3),('36',12.9,2.5,1.5,.48,.55),('TB',.1,3),('41',6,2.5),('G309',0,2),('42',1,2),('44',6.2,2),('G321',0,2),('47',5.32,2.5),('48',23.6,2),('50',8,2,1.2,.52,.52),('K3',0,4),
('56',.2,2),('G256',0,2),('57',3,2),('59',43,2,1.15,.5,.55),('61',8.32,2),('62',2.2,2),('K4',0,5)]
TAIL=36;INTRO=8.0;P=[];f=round(INTRO*60)
XT=dict(T1=('T1.mp4','2026-12-20T11:59:49 +23s'),T2=('T2.mp4','2026-12-20T11:59:49 +32s'),TB=('TB.mp4','2026-12-21T11:01:30 (anggaran)'))
GM=dict(G95='2026-12-20T10:14:52',G105='2026-12-20T11:02:39',G178='2026-12-21T10:27:48',G256='2026-12-22T12:18:38')
for s in S:
    k,a,d=s[:3];z,cx,cy=s[3:] if len(s)>3 else (1,.5,.5);n=round(d*60)
    if k in L:
        r=L[k];src=float(r[4]);fl,ms=r[2],r[1];a0=a;a=round(max(0,min(a,src-.08-d-TAIL/60)),2)
        if a!=a0 or a+d+TAIL/60>src-.05:print('laras',k,a0,'->',a,'sumber',src)
    elif k in XT: fl,ms=XT[k]
    else: fl,ms='',GM.get(k,'')
    P.append(dict(id=k,file=fl,masa=ms,src_in=a,dur=n/60,frames=n,start=f,t=f/60,z=z,cx=cx,cy=cy));f+=n
OUT=8.0;m=[p['masa'][:19] for p in P if p['masa']]
json.dump(dict(fps=60,saiz='1920x1080',bpm=120,transition=.5,intro=INTRO,outro=OUT,total=f/60+OUT,scenes=P),open('yt/scenes.json','w'),indent=1);print(len(P),'babak tamat',f/60,'+',OUT,'=',f/60+OUT,'turutan ok:',m==sorted(m));print([(p['id'],p['t']) for p in P])
import cv2,os
def ada(k):
    f=f'hf/yt/assets/{k}.mp4';return int(cv2.VideoCapture(f).get(7)) if os.path.exists(f) else 0
print('perlu gred:',[(p['id'],ada(p['id']),p['frames']+TAIL) for p in P if p['file'] and ada(p['id'])<p['frames']+TAIL])
