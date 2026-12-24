import json,pickle,numpy as np
X={x[0]:x for x in pickle.load(open('yt/motion.pkl','rb'))};L={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('land.tsv')}
# klip: in, tempoh, zum, cx, cy
S={3:(5.4,3.2,1.15,.565,.46),7:(6,6.6,1.15,.435,.55),11:(1.4,2.4,1.2,.5,.5),12:(0,2.6,1.2,.55,.45),14:(6.2,3,1.15,.52,.5),15:(2.6,2.4),16:(0,2.4),17:(.25,2.5),18:(2.2,2.8),
20:(1.6,3.2,1.5,.47,.47),23:(5.5,2.3,1.25,.55,.4),24:(5.8,3,1.2,.5,.55),25:(6.6,3,1.2,.5,.55),26:(.1,2.4),27:(22.7,5.5),31:(.5,2.6),32:(1.8,3),33:(3.4,3),35:(2,3.8),36:(12.9,2.8,1.5,.48,.55),
42:(1,2.8),43:(3.8,2.6),44:(6.2,3),45:(27.2,2.6),46:(15.6,2.4),47:(5.4,3),48:(23.6,2.4),49:(16.6,3),50:(8,2.6,1.2,.52,.52),54:(3.4,2.4),56:(.2,2.6),57:(3,2.8),58:(15.2,2.4,1.3,.6,.6),59:(43,3,1.15,.5,.55),61:(8.6,2.8),62:(2.2,3.6)}
BEAT=.5;TR=30;TAIL=36;P=[];f=0
for c in sorted(S):
    a,d,z,cx,cy=(list(S[c])+[1,.5,.5][len(S[c])-2:])[:5];r=L[f'{c:02d}'];d=max(2.5,round(d/BEAT)*BEAT);n=round(d*60);src=float(r[4])
    a=round(max(0,min(a,src-.08-d-TAIL/60)),2);M=X[r[0]][3];sp=np.hypot(M[:,0],M[:,1])[int(a*15):int((a+d+.5)*15)]
    if a+d+TAIL/60>src-.05: print('PENDEK sumber',c,a,d,src)
    P.append(dict(id=f'{c:02d}',clip=c,file=r[2],masa=r[1],src_in=a,dur=n/60,frames=n,start=f,t=f/60,z=z,cx=cx,cy=cy,laju=round(float(sp.mean()),1)));f+=n
    if sp.mean()>5.5 or sp.max()>12:print('semak',c,a,sp.mean().round(1),sp.max().round(1))
OUT=8.0
json.dump(dict(fps=60,saiz='1920x1080',bpm=120,transition=TR/60,outro=OUT,total=f/60+OUT,scenes=P),open('yt/scenes.json','w'),indent=1);print(len(P),'shot',f/60,'+ outro',OUT,'=',f/60+OUT,'; turutan ok:',[p['masa'] for p in P]==sorted(p['masa'] for p in P))
print([(p['id'],p['src_in'],p['dur']) for p in P])
