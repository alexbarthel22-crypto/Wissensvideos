import numpy as np, subprocess, ton
from PIL import Image
R=24000; r=lambda n:np.fromfile(n,'<i2')/32768.; s=lambda k:np.zeros(int(R*k)); c=lambda x,a,b:x[int(a*R):int(b*R)]
e1=r('e1.pcm'); e1=np.concatenate([c(e1,0,2.),c(e1,3.,5.),c(e1,6.2,10.8)]); e2=r('e2.pcm'); e3=r('e3.pcm')
a1=.4; a2=a1+len(e1)/R+.5; a3=a2+len(e2)/R+.6; x=np.concatenate([s(.4),e1,s(.5),e2,s(.6),e3,s(.8)]); (np.clip(x*.9,-1,1)*32767).astype('<i2').tofile('m.pcm')
G=[(a1,1),(a1+4.55,2),(a1+5.6,3),(a2-.1,4),(a3+.3,5),(a3+3.3,6),(a3+5.75,7)]
W=720; H=1280; q=W/1080; h=round(620*q); sk=lambda n:Image.open(n).convert('RGBA').resize((W,h),Image.LANCZOS)
M=[sk(f'q{i}.png') for i in range(6)]; Z={0:sk('z0.png'),2:sk('z2.png'),3:sk('z3.png')}; HB=sk('h0.png'); K=[Image.open(f'tafel{i}.png').convert('RGB').resize((W,H),Image.LANCZOS) for i in range(8)]
y0=round(592*q); unten=[k.crop((0,y0,W,y0+90)) for k in K]; fps=30; N=int(len(x)/R*fps)
e=np.array([np.sqrt(np.mean(x[i*800:i*800+1100]**2)+1e-12) for i in range(N)]); e=np.clip(e/np.percentile(e[e>.01],90),0,1)**.75; e[e<.12]=0
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -f s16le -ar 24000 -ac 1 -i m.pcm -c:v libx264 -pix_fmt yuv420p -crf 19 -preset veryfast -c:a aac -b:a 160k cappy-macken.mp4'.split(),stdin=subprocess.PIPE)
bo=lambda t,a,k:np.sin(np.pi*(t-a)/k) if 0<t-a<k else 0
m=0; nies=a1+4.6; hick=(a2+1.85,a2+4.2); schlaf=(a3+2.85,a3+5.75)
for i in range(N):
  t=i/fps; m+=(e[i]-m)*(.75 if e[i]>m else .5); g=int(round(m*5)); im=M[g]; b=(t+1.1)%3.4; k=1+.004*np.sin(t*2.1)+.006*m; sh=0
  if .05<b<.16: im=Z[0] if g<2 else Z[2]
  if a1+2.2<t<nies: v=min(1,(t-a1-2.2)/2.4); im=Z[2] if t>nies-.9 else M[max(g,2)]; k+=.035*v; sh=-.02*v         # Anlauf
  if nies<=t<nies+.75: im=Z[3] if t<nies+.4 else Z[0]; k-=.09*np.exp(-(t-nies)*5); sh=.05*np.exp(-(t-nies)*5)*np.cos((t-nies)*38)
  for hk in hick: k+=.05*bo(t,hk,.2); im=M[4] if 0<t-hk<.14 else im
  if a3<t<a3+.8: im=Z[2]
  if a3+1.9<t<schlaf[0]: im=HB if g<2 else M[g]
  if schlaf[0]<t<schlaf[1]: u=t-schlaf[0]; im=Z[0]; v=min(1,u/1.2); k-=.05*v-.012*np.sin(u*3); sh=.03*v
  k+=.06*bo(t,schlaf[1],.3); D=y0
  o=im.transform(im.size,Image.AFFINE,(1,sh,-sh*D,0,1/k,D-D/k),Image.BILINEAR)
  n=0
  for a,j in G: n=j if t>=a else n
  f=K[n].copy(); f.paste(o,(0,0),o); f.paste(unten[n].crop((0,0,W,39)),(0,y0)); p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(N/fps,nies,hick,schlaf)
