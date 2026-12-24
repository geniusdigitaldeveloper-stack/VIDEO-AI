# Gambar kolaj: potong ikut ruang, cerahkan, tajamkan. k=nombor gambar, (x,y,w,h,putar), (cx,cy,zum)
import json,os
import numpy as np
from PIL import Image,ImageOps,ImageFilter,ImageEnhance
import pillow_heif;pillow_heif.register_heif_opener()
from multiprocessing import Pool
KOL={
'K1':[(59,(64,56,1090,612,-1),(.5,.45,1)),(76,(1206,60,648,440,1.2),(.48,.55,1.12)),(17,(1206,556,648,468,-1.1),(.45,.55,1.05)),(13,(64,724,520,300,1),(.48,.5,1)),(53,(636,724,520,300,-.9),(.52,.52,1.5))],
'K2':[(136,(64,56,1186,600,-.7),(.4,.45,1.12)),(126,(1306,56,550,284,1),(.5,.5,1.1)),(146,(1306,372,550,284,-.9),(.5,.45,1.25)),(85,(64,704,560,320,1),(.5,.45,1)),(114,(676,704,574,320,-.9),(.5,.45,1.05)),(97,(1306,704,550,320,1),(.5,.6,1.02))],
'K3':[(169,(766,56,1090,612,.9),(.5,.5,1)),(151,(64,60,652,440,-1.1),(.5,.52,1)),(184,(64,556,652,468,1),(.5,.55,1)),(176,(764,724,520,300,-1),(.35,.6,1.25)),(186,(1336,724,520,300,1),(.52,.55,1.55))],
'K4':[(206,(56,48,1210,352,0),(.5,.357,1.15)),(202,(56,428,1210,352,0),(.485,.377,1.18)),(296,(1306,48,558,474,1),(.5,.62,1.12)),(290,(1306,558,558,474,-1),(.46,.6,1.08)),(293,(56,812,590,220,.8),(.5,.555,1)),(268,(676,812,590,220,-.8),(.44,.6,1.45))]}
# shot umum satu skrin: (gambar, cx, cy, zum, gerak x, gerak y, skala mula, skala akhir)
LUS={'G95':(95,.5,.5,1.1,-22,0,1.12,1.04),'G105':(105,.5,.55,1.06,26,0,1.04,1.13),'G178':(178,.5,.4,1.22,0,-8,1.02,1.12),'G309':(309,.5,.55,1.05,24,0,1.06,1.06),'G321':(321,.5,.62,1.04,0,-10,1.13,1.03),'G256':(256,.5,.5,1.1,0,8,1.03,1.13)}
LUAR={206:(.34,.62),202:(.34,.62)}  # terlampau terang: rendahkan langit, angkat muka
import cv2
def cahaya(im,k,kk):
    a=np.asarray(im).astype(np.float32)/255;Y=a@np.float32([.299,.587,.114]);H,W=Y.shape
    s=cv2.resize(Y,(240,max(8,240*H//W)),interpolation=cv2.INTER_AREA);b=cv2.bilateralFilter(s,0,.22,9);b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)
    st,_=LUAR.get(k,(.2,0));tg=.36 if kk=='K1' else .43
    r=np.clip((tg/np.clip(b,.06,1))**st,.7 if k in LUAR else .84,1.75);a=a*r[...,None]
    a=np.where(a>.8,.8+.2*np.tanh((a-.8)/.2),a);return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
R=json.load(open('img/meta.json'))
def f(a):
    kk,i,k,c,q=a;w,h=c[2:4];r=R[k];im=ImageOps.exif_transpose(Image.open(r['p'])).convert('RGB');W,H=im.size
    cw=min(W,H*w/h)/q[2];ch=cw*h/w;x=min(max(q[0]*W-cw/2,0),W-cw);y=min(max(q[1]*H-ch/2,0),H-ch);S=1.7 if k in LUAR else 1.35
    im=im.resize((round(w*S),round(h*S)),Image.LANCZOS,box=(x,y,x+cw,y+ch))
    im=cahaya(im,k,kk);Y=np.asarray(im.convert('L').resize((160,90)));med=np.percentile(Y,50)/255;hi=max(np.percentile(Y,99),1)
    g=np.clip(np.log(.44 if kk!='K1' else .4)/np.log(np.clip(med,.12,.85)),.66,1.06);u=np.clip(np.arange(256)/min(255,hi*1.02),0,1)**g;u=u+.35*(u-.5)*u*(1-u)
    im=im.point([int(np.clip(v,0,1)*255) for v in u]*3);im=ImageEnhance.Color(im).enhance(1.14);im=im.filter(ImageFilter.UnsharpMask(1.6,60,3))
    im.save(f'hf/yt/assets/{kk}-{i}.jpg',quality=93)
    if i==0: b=im.resize((960,540)).filter(ImageFilter.GaussianBlur(26));ImageEnhance.Brightness(b).enhance(.5).save(f'hf/yt/assets/{kk}-latar.jpg',quality=90)
    return f'{kk}-{i} gambar {k} {r["n"][:14]} skala {cw/(w*S):.2f}'
def lus(kv):
    kk,(k,cx,cy,z,*_)=kv;f((kk,1,k,(0,0,1920/1.35*1.12,1080/1.35*1.12),(cx,cy,z)));return kk
if __name__=='__main__':
    with Pool(2) as p:p.map(lus,LUS.items())
    with Pool(2) as p:print(*p.map(f,[(kk,i,*v) for kk,L in KOL.items() for i,v in enumerate(L)]),sep='\n')
    for kk,L in KOL.items():
        S=Image.open(f'hf/yt/assets/{kk}-latar.jpg').resize((1920,1080))
        for i,(k,(x,y,w,h,t),q) in enumerate(L):S.paste(Image.open(f'hf/yt/assets/{kk}-{i}.jpg').resize((w,h)),(x,y))
        S.resize((960,540)).save(f'img/{kk}.png')
