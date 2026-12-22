# Nahtlose Bodentexturen (FFT-Rauschen ist von selbst kachelbar)
import numpy as np
from PIL import Image
N=512; rng=np.random.default_rng(5)
fx=np.fft.fftfreq(N)*N; KX,KY=np.meshgrid(fx,fx)
def rau(k0,b=1.,asp=1.,seed=0):
  r=np.random.default_rng(seed); K=np.hypot(KX/asp,KY*1.); f=np.exp(-((K-k0)/(k0*b+1e-6))**2); f[0,0]=0
  a=np.fft.ifft2(np.fft.fft2(r.normal(size=(N,N)))*f).real; return a/a.std()
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def speich(n,c): Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(n)
mix=lambda a,b,t:np.array(a)*(1-t[...,None])+np.array(b)*t[...,None]
# Gras: weiche Flecken + feine Halme
g=.5+.16*rau(5,.8,1,1)+.10*rau(14,.6,1,2); h=rau(70,.5,2.2,3); h2=rau(120,.4,2.0,4)
c=mix((.36,.62,.22),(.56,.79,.33),np.clip(g,0,1)); c*=(1+.055*h+.04*h2)[...,None]
sp=rau(48,.4,1.6,9); c=c*(1-.13*sm(1.6,2.4,sp)[...,None])+.10*sm(1.9,2.7,rau(60,.4,1.5,8))[...,None]*np.array((.8,1,.4)); speich('t/gras.png',c)
# Sand
g=.5+.2*rau(4,.8,1,11); rip=rau(16,.35,.35,12); k=rng.normal(size=(N,N)); 
c=mix((.93,.82,.58),(1.,.92,.72),np.clip(g,0,1)); c*=(1+.022*rip+.018*k+.02*rau(110,.5,1,13))[...,None]; speich('t/sand.png',c)
# Weg: heller Sandstein, Platten unregelmäßig (Voronoi, kachelbar)
gx,gy=np.meshgrid(np.arange(9),np.arange(9)); P=np.stack([(gx+.5+rng.uniform(-.32,.32,(9,9))+.5*(gy%2))*N/9%N,(gy+.5+rng.uniform(-.3,.3,(9,9)))*N/9%N],-1).reshape(-1,2); yy,xx=np.mgrid[0:N,0:N]; d1=np.full((N,N),1e9); d2=np.full((N,N),1e9); idx=np.zeros((N,N),int)
for i,(px,py) in enumerate(P):
  dx=np.abs(xx-px); dx=np.minimum(dx,N-dx); dy=np.abs(yy-py); dy=np.minimum(dy,N-dy); d=np.hypot(dx,dy*1.15); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idx=np.where(m,i,idx); d1=np.where(m,d,d1)
fu=sm(2,7,d2-d1+1.2*rau(30,.6,1,20)); to=rng.random(81)[idx]
c=mix((.90,.80,.60),(.99,.92,.77),to); c*=(1+.03*rau(40,.7,1,21)+.015*k)[...,None]; ka=sm(5,12,d2-d1)*(1-sm(12,22,d2-d1)); c=c+.03*ka[...,None]; c=np.array((.76,.62,.40))*(1-fu[...,None])+c*fu[...,None]; speich('t/weg.png',c)
# Wasser: weiches Türkis + Lichtnetz (zwei Ebenen, transparent)
c=mix((.06,.60,.70),(.11,.71,.77),np.clip(.5+.2*rau(3,.8,1,31),0,1)); c*=(1+.02*rau(20,.6,2,32))[...,None]; speich('t/wasser.png',c)
def netz(s,k): 
  a=rau(k,.45,1.5,s); b=rau(k,.45,1.5,s+1); q=np.minimum(np.abs(a),np.abs(b)*1.1); return sm(.16,.0,q)*(.6+.4*np.clip(.5+.4*rau(3,.8,1,s+2),0,1))
for n,s,k in(('netz1',41,6),('netz2',51,7)):
  a=netz(s,k); o=np.ones((N,N,4)); o[...,3]=a*.42; o[...,0]=.80; speich(f't/{n}.png',o)
# Marmorplatz
g=rau(5,.9,1,61); ad=sm(.14,.0,np.abs(rau(6,.7,1,62)))*.5; c=mix((.95,.92,.86),(.99,.97,.94),np.clip(.5+.3*g,0,1))-.09*ad[...,None]; speich('t/marmor.png',c)
o=Image.new('RGB',(1536,1024))
for i,n in enumerate(('gras','sand','weg','wasser','netz1','marmor')):
  m=Image.open(f't/{n}.png').convert('RGBA'); b=Image.open('t/wasser.png').convert('RGBA'); b.alpha_composite(m); o.paste(b,(i%3*512,i//3*512))
o.save('bt.png')
