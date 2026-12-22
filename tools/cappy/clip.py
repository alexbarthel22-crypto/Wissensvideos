import numpy as np, subprocess, sys
from PIL import Image, ImageFilter, ImageDraw
S=760; W,H=900,960
def lade(n): return Image.open(n).convert('RGBA').resize((S,S),Image.LANCZOS)
def prem(im):
  a=np.asarray(im).astype(float); return a
M=[lade(f'm{i}.png') for i in range(6)]; L=[lade('l1.png'),lade('l2.png')]
# Hintergrund: Abendstrand, weich
yy,xx=np.mgrid[0:H,0:W]; k=yy/H
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return np.array(a)*(1-t)+np.array(b)*t
bg=mix((92,190,226),(255,214,170),k/.5)
sonne=np.exp(-((xx-690)**2+(yy-300)**2)/9000.)[...,None]; bg=bg*(1-.75*sonne)+np.array((255,240,200))*.75*sonne
meer=mix((38,160,190),(126,222,214),(k-.50)/.17); bg=np.where((k>.50)[...,None],meer,bg)
gl=(np.sin(yy*.9+np.sin(xx*.05)*2)*np.sin(xx*.11+yy*.4)>.82)&(k>.505)&(k<.66); bg[gl]=bg[gl]*.4+np.array((255,246,220))*.6
uf=.67+.012*np.sin(xx*.012)+.004*np.sin(xx*.05); sand=mix((240,208,150),(214,170,108),(k-.67)/.33); rng=np.random.default_rng(1); sand+=rng.normal(0,5,(H,W,1))
bg=np.where((k>uf)[...,None],sand,bg); sch=(np.abs(k-uf)<.006); bg[sch]=250
bg=Image.fromarray(np.clip(bg,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6)).convert('RGBA')
sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); d.ellipse((190,790,730,880),fill=(90,55,25,150)); d.ellipse((210,815,460,882),fill=(70,40,20,120)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
OX,OY=60,180
def cappy(mund,lid,t,sprung=0):
  im=M[mund]
  if lid:
    im=im.copy(); b=(int(.09*S),int(.18*S),int(.44*S),int(.315*S)); im.paste(L[lid-1].crop(b),b[:2])
  sy=1+.007*np.sin(t*2.2)+.012*sprung; h=round(S*sy); im=im.resize((S,h),Image.BICUBIC)
  f=bg.copy(); f.alpha_composite(im,(OX,OY+S-h)); return f.convert('RGB')
if __name__=='__main__':
  if sys.argv[1]=='bild':
    a=cappy(0,0,0); b=cappy(4,0,0); M[0]=lade('br.png'); c=cappy(0,0,0)
    o=Image.new('RGB',(W*3,H)); [o.paste(x,(i*W,0)) for i,x in enumerate((a,b,c))]; o.save('cappy-figur.png'); a.save('cappy-einzeln.png')
  else:
    x=np.fromfile('v.pcm','<i2').astype(float)/32768; fps=30; n=len(x)/24000; N=int((n+1.0)*fps)
    e=np.array([np.sqrt(np.mean(x[max(0,int((i/fps-.5)*24000)):max(1,int((i/fps-.5)*24000)+1100)]**2)+1e-12) if i/fps>=.5 and i/fps-.5<n-.05 else 0 for i in range(N)])
    e=np.clip(e/np.percentile(e[e>0.001],92),0,1)**.75; m=0; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-itsoffset','0.5','-f','s16le','-ar','24000','-ac','1','-i','v.pcm','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','fast','-c:a','aac','-b:a','128k','cappy-spricht.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
      m+=(e[i]-m)*(.75 if e[i]>m else .5); t=i/fps; b=(t+1.1)%3.4; lid=2 if .05<b<.13 else 1 if b<.19 else 0
      p.stdin.write(cappy(int(round(m*5)),lid,t,m).tobytes())
    p.stdin.close(); p.wait()
