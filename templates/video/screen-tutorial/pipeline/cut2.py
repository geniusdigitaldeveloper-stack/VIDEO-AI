import json,subprocess
E=json.load(open('edl.json'));L=[]
for k,o in enumerate(E):
    s,e,v=o['src0'],o['src1'],o['speed'];d=(e-s)/v
    vf=f"setpts=(PTS-STARTPTS)/{v},fps=30,eq=contrast=1.05:brightness=0.005:saturation=1.06:gamma=0.98,unsharp=5:5:0.35:5:5:0.0,format=yuv420p"
    af="asetpts=PTS-STARTPTS"+(f",atempo={v}" if v!=1 else "")
    if k==0: af+=",volume=enable='lt(t,0.88)':volume=0"
    af+=",afade=t=in:d=0.02,afade=t=out:st=%.3f:d=0.03"%max(0,d-0.03)
    fn=f"segs/s{k:02d}.mp4";L.append(fn)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-i","dl/raw.mp4","-t",str(e-s),"-vf",vf,"-af",af,"-frames:v",str(round(d*30)),"-c:v","libx264","-preset","fast","-crf","15","-c:a","pcm_s16le","-ar","48000","-ac","2",fn.replace('.mp4','.mov')],check=True)
open('segs/list.txt','w').write("".join(f"file 's{k:02d}.mov'\n" for k in range(len(E))))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","segs/list.txt","-c:v","copy","-af","highpass=f=80,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=9","-c:a","aac","-b:a","192k","-ar","48000","proj/assets/edited.mp4"],check=True)
