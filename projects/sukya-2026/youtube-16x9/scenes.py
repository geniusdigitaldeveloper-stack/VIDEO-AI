import json,pickle,numpy as np
X={x[0]:x for x in pickle.load(open('yt/motion.pkl','rb'))};L={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('land.tsv')}
# klip: (in, tempoh, zum, cx, cy); T1/T2/TB = video tambahan; K1-K4 = kolaj gambar
S=[('03',5.4,3,1.15,.565,.46),('07',6,6.5,1.15,.435,.55),('11',1.4,2.5,1.2,.5,.5),('12',0,2.5,1.2,.55,.45),('14',6.2,3,1.15,.52,.5),('16',0,2.5),('17',.25,2.5),('18',2.2,2.5),('K1',0,4),
('20',1.6,3,1.5,.47,.47),('23',5.5,2.5,1.25,.55,.4),('T1',.15,3),('T2',.35,2.5),('27',22.7,6),('K2',0,4),
('32',1.8,3),('33',3.4,3),('35',2,4),('36',12.9,3,1.5,.48,.55),('TB',.1,3),('42',1,3),('44',6.2,3),('46',15.6,2.5),('47',5.4,3),('48',23.6,2.5),('49',16.6,3),('50',8,3,1.2,.52,.52),('K3',0,4),
('56',.2,2.5),('57',3,3),('59',43,2.5,1.15,.5,.55),('61',8.6,2.5),('62',2.2,2.5),('K4',0,5)]
TAIL=36;P=[];f=0
XT=dict(T1=('T1.mp4','2026-12-20T11:59:49 +23s'),T2=('T2.mp4','2026-12-20T11:59:49 +32s'),TB=('TB.mp4','2026-12-21T11:01:30 (anggaran)'))
for s in S:
    k,a,d=s[:3];z,cx,cy=s[3:] if len(s)>3 else (1,.5,.5);n=round(d*60)
    if k in L:
        r=L[k];src=float(r[4]);fl,ms=r[2],r[1];a0=a;a=round(max(0,min(a,src-.08-d-TAIL/60)),2)
        if a!=a0 or a+d+TAIL/60>src-.05:print('laras',k,a0,'->',a,'sumber',src)
    elif k in XT: fl,ms=XT[k]
    else: fl,ms='',''
    P.append(dict(id=k,file=fl,masa=ms,src_in=a,dur=n/60,frames=n,start=f,t=f/60,z=z,cx=cx,cy=cy));f+=n
OUT=8.0;m=[p['masa'][:19] for p in P if p['masa']]
json.dump(dict(fps=60,saiz='1920x1080',bpm=120,transition=.5,outro=OUT,total=f/60+OUT,scenes=P),open('yt/scenes.json','w'),indent=1);print(len(P),'babak',f/60,'+',OUT,'=',f/60+OUT,'turutan ok:',m==sorted(m));print([(p['id'],p['t']) for p in P])
O={s['id']:s for s in json.load(open('yt/scenes_v2.json'))['scenes']}
print('perlu gred:',[p['id'] for p in P if p['file'] and (p['id'] not in O or p['frames']>O[p['id']]['frames'] or any(p[q]!=O[p['id']][q] for q in('src_in','z','cx','cy')))])
