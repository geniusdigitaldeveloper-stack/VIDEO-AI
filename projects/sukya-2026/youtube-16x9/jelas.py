# Jelaskan TB (848x464) -> 1920x1080 guna model SRVGG x4, campur 65% model + 35% lanczos supaya kekal semula jadi
import torch,torch.nn as nn,torch.nn.functional as F,numpy as np,cv2,sys,time,os
class M(nn.Module):
    def __init__(s,f=64,n=32):
        super().__init__();b=[nn.Conv2d(3,f,3,1,1),nn.PReLU(f)]
        for _ in range(n):b+=[nn.Conv2d(f,f,3,1,1),nn.PReLU(f)]
        s.body=nn.ModuleList(b+[nn.Conv2d(f,48,3,1,1)])
    def forward(s,x):
        o=x
        for l in s.body:o=l(o)
        return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
m=M();m.load_state_dict(torch.load('srm/g.pth',map_location='cpu',weights_only=True)['params']);m.eval();torch.set_num_threads(int(sys.argv[3]) if len(sys.argv)>3 else 4)
m=m.to(memory_format=torch.channels_last);a,b=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('srm/f',exist_ok=True)
c=cv2.VideoCapture('baru/tambah.mp4');c.set(1,a)
with torch.inference_mode():
    for i in range(a,b):
        ok,f=c.read();f=f[:,12:836];t=time.time()
        if os.path.exists(f'srm/f/{i}.png'):continue
        x=torch.from_numpy(f[:,:,::-1].copy()).permute(2,0,1)[None].float().div(255).to(memory_format=torch.channels_last)
        y=(m(x)[0].clamp(0,1)*255).byte().permute(1,2,0).numpy()[:,:,::-1]
        y=cv2.addWeighted(cv2.resize(y,(1920,1080),interpolation=cv2.INTER_AREA),.65,cv2.resize(f,(1920,1080),interpolation=cv2.INTER_LANCZOS4),.35,0)
        cv2.imwrite(f'srm/f/{i}.png',y,[16,1]);print(i,'%.1f'%(time.time()-t),flush=True)
