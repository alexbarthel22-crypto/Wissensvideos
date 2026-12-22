import numpy as np, subprocess, json, clip
from PIL import Image
S,W,H,OX,OY=clip.S,clip.W,clip.H,clip.OX,clip.OY; B=[clip.lade(f'b{i}.png') for i in range(6)]
x=np.fromfile('v2.pcm','<i2')/32768.; fps=30; N=int(len(x)/24000*fps); T=json.load(open('v2.json')); tb=[t for n,t in T if n=='brille'][0]; sig=[t for n,t in T if n=='sig']
e=np.array([np.sqrt(np.mean(x[int(i*800):int(i*800)+1100]**2)+1e-12) for i in range(N)]); e=np.clip(e/np.percentile(e[e>.01],92),0,1)**.75; e[e<.12]=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','v2.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast','-c:a','aac','-b:a','160k','cappy-persoenlichkeit.mp4'],stdin=subprocess.PIPE); m=0
def bogen(t,t0,d): k=(t-t0)/d; return np.sin(np.pi*k) if 0<k<1 else 0
for i in range(N):
  t=i/fps; m+=(e[i]-m)*(.75 if e[i]>m else .5); hop=sum(bogen(t,s,.17)*.6+bogen(t,s+.18,.24) for s in sig)+bogen(t,tb-.16,.3)*.8
  q=int(round(m*5)); im=(B if t>=tb-.02 else clip.M)[q]; b=(t+1.1)%3.4
  chill=13.9<t<15.4
  if t<tb-.02 and (.05<b<.19 or chill):
    l=1 if (.05<b<.13) else 0; l=0 if chill and l==0 else l; im=im.copy(); r=(int(.09*S),int(.18*S),int(.44*S),int(.315*S)); im.paste(clip.L[l].crop(r),r[:2])
  sy=1+.007*np.sin(t*2.2)+.012*m+.035*hop; h=round(S*sy); im=im.resize((S,h),Image.BILINEAR); f=clip.bg.copy(); f.alpha_composite(im,(OX,OY+S-h-int(34*hop))); p.stdin.write(f.convert('RGB').tobytes())
p.stdin.close(); p.wait()
