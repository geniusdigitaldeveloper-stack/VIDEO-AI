import json,struct,numpy as np,sys
from skimage.measure import marching_cubes
b=open('lib/Xbot.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];d=json.loads(b[20:20+n]);bi=b[28+n:]
sk=d['skins'][0];a=d['accessors'][sk['inverseBindMatrices']];bv=d['bufferViews'][a['bufferView']]
M=np.frombuffer(bi,np.float32,a['count']*16,bv.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,4,4).transpose(0,2,1)
names=[d['nodes'][j]['name'].replace('mixamorig:','').replace('mixamorig','') for j in sk['joints']];J={k:np.linalg.inv(m)[:3,3] for k,m in zip(names,M)};ID={k:i for i,k in enumerate(names)}
U=np.linalg.norm(J['Head']-J['Hips'])/.62 if 'x' in sys.argv else None
if len(sys.argv)>1 and sys.argv[1]=='lihat':
    for k in names:
        if not any(q in k for q in('Thumb','Index','Middle','Ring','Pinky')):print(k,J[k].round(3))
    print([ (m['name'],m['primitives'][0]['attributes'].keys()) for m in d['meshes']],[ (x.get('name'),x.get('scale'),x.get('rotation')) for x in d['nodes'] if 'mesh' in x or 'Armature' in x.get('name','')]);sys.exit()
V=np.array
h=.0105;lo=V([-.92,-.06,-.26]);hi=V([.92,1.86,.3]);g=[np.arange(lo[i],hi[i],h) for i in range(3)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32)
def cap(a,b,ra,rb,sc=(1,1,1)): # kon bulat (skala paksi utk badan leper)
    s=V(sc,np.float32);p=P*s;a=V(a)*s;b=V(b)*s;ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
def eli(c,r):
    q=(P-V(c))/V(r);k=np.linalg.norm(q,axis=-1);return (k-1)*min(r)
def sm(a,b,k): x=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*x-k*x*(1-x)
G={}
# jersi longgar sedikit, dada rata; seluar trek panjang; kasut
z=(1,1,1.62)
bj=sm(cap([-.085,1.40,-.03],[.085,1.40,-.03],.118,.118,z),cap([-.055,1.18,.0],[.055,1.18,.0],.102,.102,z),.09)
bj=sm(bj,cap([-.062,.97,.008],[.062,.97,.008],.103,.103,(1,1,1.32)),.09)
for s in(1,-1):bj=sm(bj,cap([s*.13,1.435,-.045],[s*.33,1.438,-.05],.068,.062),.05)
bj=np.maximum(bj,.905-P[...,1]);G['jersi']=bj
kl=eli([0,1.655,.022],[.079,.112,.098]);kl=sm(kl,cap([0,1.50,-.024],[0,1.60,-.008],.054,.050),.03);kl=sm(kl,eli([0,1.605,.055],[.05,.045,.05]),.03);kl=sm(kl,cap([0,1.648,.108],[0,1.632,.122],.012,.014),.018)
for s in(1,-1):
    l=sm(cap([s*.29,1.438,-.05],[s*.43,1.438,-.05],.046,.041),cap([s*.43,1.438,-.05],[s*.70,1.438,-.05],.042,.027),.03);l=sm(l,cap([s*.72,1.438,-.045],[s*.80,1.43,-.035],.034,.026,(1,1,1)),.02);kl=np.minimum(kl,l);kl=np.minimum(kl,eli([s*.081,1.655,.012],[.012,.028,.02]))
G['kulit']=kl
G['rambut']=np.maximum(eli([0,1.688,.002],[.092,.104,.108]),-(P[...,1]-1.655+ (P[...,2]-.0)*-.62))
sl=cap([-.05,.95,.008],[.05,.95,.008],.092,.092,(1,1,1.32))
for s in(1,-1):
    k=sm(cap([s*.082,.93,.006],[s*.083,.53,.012],.080,.066),cap([s*.083,.53,.01],[s*.082,.12,-.018],.068,.053),.05);sl=sm(sl,k,.05)
G['seluar']=np.maximum(sl,.085-P[...,1])
ks=np.full(sl.shape,9.,np.float32)
for s in(1,-1):
    k=sm(cap([s*.082,.03,-.045],[s*.084,.012,.13],.047,.043),cap([s*.082,.095,-.024],[s*.082,.05,-.02],.045,.05),.04);k=np.maximum(k,-.03-P[...,1]);ks=np.minimum(ks,k)
G['kasut']=ks
seg={'Hips':('Hips','Spine'),'Spine':('Spine','Spine1'),'Spine1':('Spine1','Spine2'),'Spine2':('Spine2','Neck'),'Neck':('Neck','Head'),'Head':('Head','HeadTop_End')}
for s in('Left','Right'):seg.update({s+'Shoulder':(s+'Shoulder',s+'Arm'),s+'Arm':(s+'Arm',s+'ForeArm'),s+'ForeArm':(s+'ForeArm',s+'Hand'),s+'UpLeg':(s+'UpLeg',s+'Leg'),s+'Leg':(s+'Leg',s+'Foot'),s+'Foot':(s+'Foot',s+'ToeBase'),s+'ToeBase':(s+'ToeBase',s+'ToeE')});J[s+'ToeE']=J[s+'Toe_End'];seg[s+'Hand']=(s+'Hand',s+'H2');J[s+'H2']=J[s+'Hand']*V([1.15,1,1])
E={'jersi':['Hips','Spine','Spine1','Spine2','LeftShoulder','RightShoulder','LeftArm','RightArm'],'kulit':['Neck','Head','Spine2','LeftArm','RightArm','LeftForeArm','RightForeArm','LeftHand','RightHand'],'rambut':['Head'],'seluar':['Hips','LeftUpLeg','RightUpLeg','LeftLeg','RightLeg'],'kasut':['LeftFoot','RightFoot','LeftToeBase','RightToeBase']}
out={};
for n_,f in G.items():
    v,t,nm,_=marching_cubes(f,0,spacing=(h,)*3);v=v+lo;nm=-nm if False else nm
    B=[];
    for k in E[n_]:
        a,b_=J[seg[k][0]],J[seg[k][1]];ab=b_-a;q=np.clip(((v-a)@ab)/(ab@ab),0,1);dd=np.linalg.norm(v-a-q[:,None]*ab,axis=1)
        if k.startswith('Left'):dd=dd+np.maximum(0,-v[:,0])*6
        if k.startswith('Right'):dd=dd+np.maximum(0,v[:,0])*6
        if n_=='jersi' and 'UpLeg' in k: dd=dd+.05
        B.append(dd)
    B=np.stack(B,1);sg=.028 if n_ in('jersi','seluar') else .016;w=np.exp(-(B-B.min(1,keepdims=True))/sg);o=np.argsort(-w,1)[:,:4]
    if o.shape[1]<4:o=np.pad(o,((0,0),(0,4-o.shape[1])))
    ww=np.take_along_axis(w,o,1);
    if B.shape[1]<4:ww[:,B.shape[1]:]=0
    ww/=ww.sum(1,keepdims=True);ids=V([ID[k] for k in E[n_]])[o]
    # normal keluar
    gr=np.stack(np.gradient(f,h),-1);ix=np.clip(((v-lo)/h).round().astype(int),0,V(f.shape)-1);nn=gr[ix[:,0],ix[:,1],ix[:,2]];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    c=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);
    if (c*nn[t[:,0]]).sum()<0:t=t[:,::-1]
    out[n_]=dict(p=v.round(4).ravel().tolist(),n=nn.round(3).ravel().tolist(),i=t.ravel().tolist(),s=ids.ravel().tolist(),w=ww.round(3).ravel().tolist());print(n_,len(v))
json.dump(out,open('lib/atlet.json','w'))
