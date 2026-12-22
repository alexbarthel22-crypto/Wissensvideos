import numpy as np, subprocess, sys, ton, setzen
from PIL import Image
R=24000; s=lambda k:np.zeros(int(R*k)); a=ton.signatur(); s1=ton.lade('s1.pcm'); s2=ton.lade('s2.pcm')
t1=.5+len(a)/R+.12; te1=t1+len(s1)/R; t2=te1+2.8; x=np.concatenate([s(.5),a,s(.12),s1,s(2.8),s2,s(.9)]); fps=30; N=int(len(x)/R*fps)
if sys.argv[1]=='ton': (np.clip(x*.9,-1,1)*32767).astype('<i2').tofile('film.pcm'); print(N); sys.exit()
e=np.array([np.sqrt(np.mean(x[i*800:i*800+1100]**2)+1e-12) for i in range(N)]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)**.75; e[e<.12]=0
ms=[];m=0
for i in range(N): m+=(e[i]-m)*(.75 if e[i]>m else .5); ms.append(m)
k0,n=int(sys.argv[1]),int(sys.argv[2]); A,B=N*k0//n,N*(k0+1)//n; q=720/1080
sk=lambda im:im.resize((720,round(im.height*q)),Image.LANCZOS)
M=[sk(Image.open(f'q{i}.png').convert('RGBA')) for i in range(6)]; Z=sk(Image.open('z0.png').convert('RGBA')); O=[sk(Image.open(f'tafel{i}.png').convert('RGBA')) for i in range(3)]; y0=round(592*q)
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 30 -i - -c:v libx264 -threads 1 -pix_fmt yuv420p -crf 20 -preset veryfast teil{k0}.mp4'.split(),stdin=subprocess.PIPE)
bo=lambda t,a,k:np.sin(np.pi*(t-a)/k) if 0<t-a<k else 0
for i in range(A,B):
  t=i/fps; m=ms[i]; g=int(round(m*5)); im=M[g]; kau=te1+.5<t<t2-.35
  if kau: im=M[1] if np.sin((t-te1)*19)>0 else M[0]
  b=(t+1.1)%3.4
  if .05<b<.16 and g<2: im=Z
  k=1+.004*np.sin(t*2.1)+.006*m+.028*(bo(t,.5,.17)*.6+bo(t,.68,.24))+(.004*np.sin((t-te1)*19) if kau else 0)
  f=setzen.szene(t).convert('RGB').resize((720,1280),Image.BILINEAR,reducing_gap=2).convert('RGBA'); f.alpha_composite(O[0 if t<t1 else 1 if t<t2-.1 else 2])
  o=im.transform(im.size,Image.AFFINE,(1,0,0,0,1/k,y0-y0/k),Image.BILINEAR).crop((0,0,720,y0)); f.alpha_composite(o); p.stdin.write(f.convert('RGB').tobytes())
p.stdin.close(); p.wait()
