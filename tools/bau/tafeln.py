# Tafeln, Knöpfe, Schilder, Wimpel für alle Einblendungen (Höhenfeld + Licht → 9-teilig dehnbar). Ausgabe: live/seite/bilder/u/*.webp + tafeln.js
import numpy as np, json, os, sys
from PIL import Image
Z=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../live/seite/bilder'); os.makedirs(Z+'/u',exist_ok=True); S=3
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def hx(c): return np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
F=dict(weiss='#fff4de',pink='#ff5c98',orange='#ff9130',tuerkis='#22b9a6',gruen='#54b457',lila='#9a62e0',gold='#ffc62e',blau='#3d93ea',braun='#a56a38',rot='#ee4a42',gelb='#ffe06a',rosa='#ffa0c4',mint='#86e6d0',silber='#aebccd',dunkel='#2c2146')
M={}
def netz(w,h): y,x=np.mgrid[0:h*S,0:w*S]; return (x+.5)/S,(y+.5)/S
def sdf(x,y,cx,cy,hw,hh,r): qx=abs(x-cx)-hw+r; qy=abs(y-cy)-hh+r; return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def licht(h,al,gl=1.,rau=40,occ=None):          # Höhenfeld (Pixel) → beleuchtete Farbe
  gy,gx=np.gradient(h,1/S); n=np.stack([-gx,-gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
  L=np.array([-.42,-.66,.62]); L/=np.linalg.norm(L); d=np.clip(n@L,0,1); H=L+np.array([0,0,1]); H/=np.linalg.norm(H); s=np.clip(n@H,0,1)
  oben=np.clip(-n[...,1],0,1); unten=np.clip(n[...,1],0,1)
  c=al*(.46+.78*d+.10*oben)[...,None]*(1-.16*unten[...,None])+al*np.array([.10,.05,.02])*unten[...,None]*1.2
  if occ is not None: c*=occ[...,None]
  return c+(gl*(.55*s**rau+.10*s**8))[...,None]
def aus(n,c,a,ecke=None,rand=0,q=92):
  o=np.dstack([np.clip(c,0,1)*a[...,None],a]); H,W=a.shape; o=o.reshape(H//S,S,W//S,S,4).mean((1,3)); A=o[...,3:]; o[...,:3]=np.where(A>1e-4,o[...,:3]/np.maximum(A,1e-4),0)
  Image.fromarray((np.clip(o,0,1)*255+.5).astype('uint8')).save(f'{Z}/u/{n}.webp',quality=q,method=6,exact=True); M[n]=[W//S,H//S,ecke or 0,rand]
def ueber(c,a,c2,a2): A=a+a2*(1-a); return (c*a[...,None]+c2*(a2*(1-a))[...,None])/np.maximum(A,1e-5)[...,None],A
kan=lambda d:np.clip(.5-d*S/1.6,0,1)
rng=np.random.default_rng(4)
def faser(d,k=1.):                               # Holzmaserung längs der Leiste (hängt nur vom Randabstand ab → dehnbar)
  f=sum(a*np.sin(d*w+p) for a,w,p in((.5,1.9,.3),(.3,3.7,1.1),(.25,6.1,2.),(.18,9.7,.4))); return f*k
def schatten(x,y,cx,cy,hw,hh,r,dy,b,st): return st*(1-sm(-b,b,sdf(x,y,cx,cy+dy,hw,hh,r)))
def tafel(n,farbe,G=184,R=30,rand=16,hb=12,gl=1.):   # Holzrahmen + gewölbte Lackfläche
  x,y=netz(G,G); c0=G/2; hw=G/2-rand; d=sdf(x,y,c0,c0-3,hw,hw,R); di=d+hb
  ho=np.sqrt(np.clip(1-((d+hb/2)/(hb/2+.6))**2,0,1))*5.2; fl=4.4*(1-np.exp(np.minimum(di,0)/7.)); fa=hx(farbe); w=hx('#c98a4e')*(1+.10*faser(d))[...,None]
  inn=(1-sm(-.5,.5,di)); v=((y-rand)/(G-2*rand))[...,None]; lack=fa*(1.05-(.05 if n[2:]=='weiss' else .13)*v)
  cR=licht(ho,w,.55,26); occ=.62+.38*sm(0,9,-di); cI=licht(fl,lack,gl,60,occ); glanz=.20*gl*(1-sm(-16,-5,di)*0-sm(-13,-7,di))*(1-sm(.10,.42,v[...,0]))
  cI+=glanz[...,None]*(1-inn[...,None]*0); c=cR*(1-inn[...,None])+cI*inn[...,None]; a=kan(d); c*=(1-.30*np.exp(-(di/1.3)**2))[...,None]
  sh=schatten(x,y,c0,c0-3,hw,hw,R,8,9,.42); c,a=ueber(c,a,np.zeros_like(c)+np.array([.13,.06,.02]),sh); aus(n,c,a,rand+R+14,rand)
def pille(n,farbe,G=88,R=26,rand=10,gl=1.,tief=6.,kante=True):       # glänzender Knopf / Balkenfüllung
  x,y=netz(G,G); c0=G/2; hw=G/2-rand; d=sdf(x,y,c0,c0-2,hw,hw,R); fa=hx(farbe); fl=tief*np.sqrt(np.clip(1-(1+np.maximum(d,-11)/11)**2,0,1)); v=(y-rand)/(G-2*rand)
  c=licht(fl,fa*(1.08-.2*v)[...,None],gl,46); c+=(.34*gl*(1-sm(-10,-5,d))*(1-sm(.16,.44,v)))[...,None]; 
  if kante: c*=(1-.42*sm(-2.6,-.2,d))[...,None]
  a=kan(d); sh=schatten(x,y,c0,c0-2,hw,hw,R,5,6,.38); c,a=ueber(c,a,np.zeros_like(c)+np.array([.13,.06,.02]),sh); aus(n,c,a,rand+R+2,rand)
def rinne(n,G=88,R=26,rand=10):
  x,y=netz(G,G); c0=G/2; hw=G/2-rand; d=sdf(x,y,c0,c0,hw,hw,R); fl=-5*np.sqrt(np.clip(1-(1+np.maximum(d,-9)/9)**2,0,1)); v=(y-rand)/(G-2*rand)
  c=licht(fl,np.ones(d.shape+(1,))*hx('#d9b98c'),.1,20); c*=(.74+.26*sm(0,.5,v))[...,None]; a=kan(d); c,a=ueber(c,a,np.ones_like(c),.5*kan(sdf(x,y,c0,c0+1.6,hw,hw,R))); aus(n,c,a,rand+R+2,rand)
def rund(n,farbe,G=96,ring='#ffcf4a'):           # runder Knopf mit Ring für Nummern, Buchstaben, Symbole
  x,y=netz(G,G); c0=G/2; r=np.hypot(x-c0,y-c0+2); R=G/2-8; d=r-R; rb=7; ho=np.sqrt(np.clip(1-((d+rb/2)/(rb/2+.4))**2,0,1))*4; di=d+rb; fl=7*np.sqrt(np.clip(1-(r/(R-rb+.1))**2,0,1)); inn=1-sm(-.4,.4,di)
  c=licht(ho,np.ones(d.shape+(1,))*hx(ring),.9,30)*(1-inn[...,None])+licht(fl,hx(farbe)*(1.06-.16*y/G)[...,None],.9,50,.7+.3*sm(0,6,-di))*inn[...,None]
  c+=(.30*inn*np.exp(-(((x-c0)/(R*.55))**2+((y-c0+R*.52)/(R*.22))**2)**2))[...,None]; a=kan(d); sh=.4*(1-sm(-5,6,np.hypot(x-c0,y-c0-3)-R)); c,a=ueber(c,a,np.zeros_like(c)+np.array([.13,.06,.02]),sh); aus(n,c,a)
def neon(n,G=200,R=26,rand=30):                  # Cappys Textbox: dunkles Glas mit leuchtender Neonröhre
  x,y=netz(G,G); c0=G/2; hw=G/2-rand; d=sdf(x,y,c0,c0,hw,hw,R); v=((y-rand)/(G-2*rand))[...,None]; g=hx('#2a2154')*(1-v)+hx('#120d2a')*v
  g=g+(.10*np.exp(np.minimum(d,0)/16))[...,None]*hx('#ff5fae')*2.2+(.05*(1-sm(.0,.32,v[...,0]))*(1-sm(-12,-8,d)))[...,None]; ro=np.exp(-(d/2.1)**2); ke=np.exp(-(d/1.0)**2); gl=np.exp(-np.maximum(d,0)/8.5)*.62*(1-sm(14,28,d))
  c=g*(1-ro[...,None])+(hx('#ff62b0')*(1-ke[...,None])+np.array([1,.90,.97])*ke[...,None])*ro[...,None]; a=np.maximum(kan(d),ro); c,a=ueber(c,a,np.zeros_like(c)+hx('#ff62b0'),gl); aus(n,c,a,rand+R+22,rand)
def leiste():                                    # Holzleiste unter dem Studio
  x,y=netz(1080,72); r=rng.normal(size=(24,)); w=0
  for i in range(14): w=w+.5/(1+i*.35)*np.sin(y*(.35+i*.31)+r[i]*6+1.1*np.sin(x*(.004+.0011*i)+r[i+8]*5))
  h=58; v=y/h; ho=4*np.sqrt(np.clip(1-(np.maximum(abs(y-h/2)-h/2+7,0)/7)**2,0,1))+.10*w; al=hx('#c5874c')*(1+.075*w)[...,None]; 
  for ax,ay,s in((214,33,1.),(742,22,.8),(958,40,.9)): q=np.hypot((x-ax)/2.4,y-ay)/s; al=al*(1-.34*np.exp(-(q/4)**2)-.07*np.sin(q*1.5)*np.exp(-q/9))[...,None]
  c=licht(ho,al,.35,22); a=(y<h)*1.; 
  for nx in(26,1054): q=np.hypot(x-nx,y-h/2); k=1-sm(8,9,q); c=c*(1-.3*np.exp(-(np.maximum(q-9,0)/3)**2))[...,None]; c=c*(1-k[...,None])+licht(5*np.sqrt(np.clip(1-(q/9)**2,0,1)),np.ones(q.shape+(1,))*hx('#ffcf4a'),1,30)*k[...,None]
  c,a=ueber(c,a,np.zeros_like(c)+np.array([.12,.05,.01]),.42*(1-sm(h-2,h+13,y))); aus('leiste',c,a)
def wimpel(n,farbe,W=286,H=112):                 # Stoffwimpel mit Falten, Saum und goldener Spitze
  x,y=netz(W,H); x0,x1=8,W-8; m=(x0+x1)/2; u=(x-x0)/(x1-x0); sp=66+30*(1-abs(2*u-1)); d=np.maximum(np.maximum(x0-x,x-x1),(y-sp)*.96); fa=hx(farbe)
  t=y/96; ho=2.6*t**.8*np.sin(u*17+.8*np.sin(y*.05))+1.4*np.sin(u*7+1)*t; web=.012*np.sin(x*3.1)*np.sin(y*3.1); al=fa*(1.04+web-.10*t)[...,None]; saum=np.exp(-((d+7)/.8)**2); al=al*(1-.28*saum*(np.sin((x+y)*1.5)>-.2))[...,None]
  gold=sm(-4.6,-3.8,d)*sm(6,30,y); al=al*(1-gold[...,None])+hx('#ffd65c')*gold[...,None]; c=licht(ho,al,.16,14); c*=(1-.40*(1-sm(0,14,y)))[...,None]; a=kan(d)
  sh=.34*(1-sm(-3,7,np.maximum(np.maximum(x0+3-x,x-x1-3),(y-sp-6)*.96))); c,a=ueber(c,a,np.zeros_like(c)+np.array([.13,.06,.02]),sh); aus(n,c,a)
for n,f in F.items(): tafel('t_'+n,f,gl=.45 if n=='weiss' else 1.); pille('k_'+n,f,gl=.5 if n=='weiss' else 1.)
for n in('gold','weiss','pink','blau','tuerkis','lila'): rund('r_'+n,F[n],ring='#ffcf4a' if n!='gold' else '#fff1c9')
tafel('n_weiss','#fffaf0',G=84,R=13,rand=8,hb=4.5,gl=.3); tafel('n_gold','#ffcb3a',G=84,R=13,rand=8,hb=4.5,gl=.7)
rinne('rinne'); neon('neon'); leiste()
for n,f in(('gold','#eeb022'),('silber','#93a6bd'),('bronze','#cf7f42')): wimpel('w_'+n,f)
open(Z+'/tafeln.js','w').write('window.TAFELN='+json.dumps(M,separators=(',',':'))+';\n'); print(len(M))
