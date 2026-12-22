import numpy as np, subprocess, json, ton
from PIL import Image
lade=lambda n:Image.open(n).convert('RGBA'); M=[lade(f'q{i}.png') for i in range(6)]; B=[lade(f'w{i}.png') for i in range(6)]; L=lade('ql.png'); bg=[Image.open(f'tafel{i}.png').convert('RGB') for i in range(5)]
info=bg[0].crop((112,734,968,960)) 
x=np.fromfile('v2.pcm','<i2')/32768.; fps=30; N=int(len(x)/24000*fps); T=json.load(open('v2.json')); tb=[t for n,t in T if n=='brille'][0]; sig=[t for n,t in T if n=='sig']
d=lambda n:len(ton.lade(n))/24000; t1=sig[0]+len(ton.signatur())/24000+.12; t2=t1+d('s1.pcm')+.45; t3=t2+d('s2.pcm')+.4; G=[t1,t2-.1,t3-.1,tb-.1,sig[1]]
e=np.array([np.sqrt(np.mean(x[i*800:i*800+1100]**2)+1e-12) for i in range(N)]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)**.75; e[e<.12]=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-i','v2.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast','-c:a','aac','-b:a','160k','cappy-studio.mp4'],stdin=subprocess.PIPE); m=0
bo=lambda t,t0,k:np.sin(np.pi*(t-t0)/k) if 0<t-t0<k else 0
KB=[b.resize((720,1280),Image.LANCZOS) for b in bg]; sk=lambda im:im.resize((720,507),Image.LANCZOS); M=[sk(i) for i in M]; B=[sk(i) for i in B]; L=sk(L); info=KB[0].crop((80,495,640,636)); from PIL import ImageDraw; mk=Image.new('L',info.size,0); ImageDraw.Draw(mk).rounded_rectangle((0,0,559,170),19,fill=255); D=488
for i in range(N):
  t=i/fps; m+=(e[i]-m)*(.75 if e[i]>m else .5); q=int(round(m*5)); br=t>=tb-.02; im=(B if br else M)[q]; b=(t+1.1)%3.4
  if not br and .05<b<.16:
    im=im.copy(); r=(93,195,260,250); im.paste(L.crop(r),r[:2])
  hop=sum(bo(t,s,.17)*.6+bo(t,s+.18,.24) for s in sig); k=1+.004*np.sin(t*2.1)+.006*m+.028*hop
  o=im.transform(im.size,Image.AFFINE,(1,0,0,0,1/k,D-D/k),Image.BILINEAR); n=sum(t>=g for g in G); n=0 if n==5 else n; f=KB[n].copy(); f.paste(o,(0,0),o)
  f.paste(info,(80,495),mk); p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
