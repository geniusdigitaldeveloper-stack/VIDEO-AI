# T3: IMG_4550 saat 28.45-32.7, potong 16:9 lebar penuh; bingkai ikut kepala dengan lancar (subpiksel)
import cv2,numpy as np,subprocess
from scipy.interpolate import PchipInterpolator as PC
A,Z=28.45,32.7
y=PC([28.4,28.95,29.45,29.95,30.45,30.95,31.45,31.95,32.8],[865,815,690,580,525,525,605,695,730])
p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(A),'-t',str(Z-A),'-i','raw/IMG_4550.MOV','-an','-vf','fps=60','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','12','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','raw/T3.mp4'],stdin=subprocess.PIPE)
i=0;s=1920/1080;K=np.exp(-.5*(np.arange(-14,15)/6)**2);K/=K.sum()
while 1:
    b=p.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3:break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3);t=A+i/60;yy=float((y(np.clip(t+np.arange(-14,15)/60,28.4,32.8))*K).sum())
    e.stdin.write(cv2.warpAffine(f,np.float32([[s,0,0],[0,s,-yy*s]]),(1920,1080),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes());i+=1
e.stdin.close();e.wait();print(i)
