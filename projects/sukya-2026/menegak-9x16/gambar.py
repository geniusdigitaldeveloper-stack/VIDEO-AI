# Kolaj 9:16 daripada gambar baru. (gambar, (x,y,w,h,putar), (cx,cy,zum)) zum 1 = muat lebar/tinggi penuh
import sys,glob;sys.path.insert(0,'yt')
import numpy as np
from PIL import Image,ImageOps,ImageFilter,ImageEnhance
KOL={
'KA':[('g19',(50,330,980,1180,-1),(.5,.66,1))],
'KB':[('g15',(50,66,980,460,-.6),(.5,.62,1.0)),('g01',(50,548,980,300,.6),(.5,.712,1)),('g05',(50,870,478,350,-1),(.45,.74,1.0)),('g06',(552,870,478,350,1),(.45,.78,1.0)),('g03',(50,1242,980,290,.5),(.5,.705,1)),('g18',(50,1554,980,300,-.5),(.5,.712,1.0))],
'KC':[('g02',(50,70,980,640,-.8),(.5,.62,1)),('g08',(50,740,478,560,1),(.55,.68,1.0)),('g09',(552,740,478,560,-1),(.5,.68,1.15)),('g07',(50,1330,640,520,.8),(.5,.62,1)),('g14',(714,1330,316,520,-1),(.62,.66,1.5))],
'KD':[('g04',(50,900,980,880,-.8),(.5,.68,1)),('g13',(50,130,980,730,.9),(.5,.70,1.05))]}
def f(kk,i,n,c,q):
    from gambar_yt import cahaya
    w,h=c[2:4];im=ImageOps.exif_transpose(Image.open(glob.glob(f'mn/baru/{n}_*.jpg')[0])).convert('RGB');W,H=im.size
    cw=min(W,H*w/h)/q[2];ch=cw*h/w;x=min(max(q[0]*W-cw/2,0),W-cw);y=min(max(q[1]*H-ch/2,0),H-ch);S=1.35
    im=im.resize((round(w*S),round(h*S)),Image.LANCZOS,box=(x,y,x+cw,y+ch));mlm=kk=='KA'
    im=cahaya(im,0,'K1' if mlm else kk);Y=np.asarray(im.convert('L').resize((160,90)));med=np.percentile(Y,50)/255;hi=max(np.percentile(Y,99),1)
    g=np.clip(np.log(.36 if mlm else .45)/np.log(np.clip(med,.12,.85)),.7,1.06);u=np.clip(np.arange(256)/min(255,hi*1.02),0,1)**g;u=u+.35*(u-.5)*u*(1-u)
    im=im.point([int(np.clip(v,0,1)*255) for v in u]*3);im=ImageEnhance.Color(im).enhance(1.12);im=im.filter(ImageFilter.UnsharpMask(1.5,45,3))
    im.save(f'hf/mn/assets/{kk}-{i}.jpg',quality=93);print(kk,i,n,'skala %.2f'%(cw/w/1),end=' | ')
    if i==0:
        L=ImageOps.fit(im,(540,960)).filter(ImageFilter.GaussianBlur(26));ImageEnhance.Brightness(L).enhance(.5).save(f'hf/mn/assets/{kk}-latar.jpg',quality=90)
if __name__=='__main__':
    O=Image.new('RGB',(4*490,870))
    for a,(kk,L) in enumerate(KOL.items()):
        for i,v in enumerate(L):f(kk,i,*v)
        S=Image.open(f'hf/mn/assets/{kk}-latar.jpg').resize((1080,1920))
        for i,(k,(x,y,w,h,t),q) in enumerate(L):S.paste(ImageOps.expand(Image.open(f'hf/mn/assets/{kk}-{i}.jpg').resize((w-16,h-16)),8,'white'),(x,y))
        O.paste(S.resize((486,864)),(a*490,0))
    O.save('mn/kol.jpg',quality=90)
