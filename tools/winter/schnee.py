# Legt Schnee, Eiszapfen, Lichterketten und Weihnachtsdeko auf die fertigen Renderbilder (nach oben zeigende Flächen aus den Karten n/…)
import json,os,sys,math,zlib
import numpy as np
from PIL import Image,ImageColor
from scipy import ndimage as nd
B='../bau/'
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
SILV=os.environ.get('FEST')=='silvester'; XS='xv/' if SILV else 'xs/'   # FEST=silvester: Raketen, Sekt, Glücksschweine, Partyhüte statt Weihnachtsdeko
LICHT=[(255,196,40),(255,240,190),(255,95,190),(40,215,220),(255,170,30)] if SILV else [(255,60,45),(255,190,50),(60,225,95),(70,150,255),(255,95,190)]
TAUSCH={'tanne':('raketen',1.25),'pakete':('sekt',.95),'stange':('schwein',1.1),'schneemann':('schwein',1.15),'muetze':('hut',1.)} if SILV else {}
def rausch(h,w,s,seed): r=np.random.default_rng(seed); a=nd.gaussian_filter(r.normal(size=(h,w)),s); return a/(a.std()+1e-6)
def licht(bild,x,y,r,f):                      # leuchtende Birne mit weichem Schein (nur auf dem Bild)
  h,w=bild.shape[:2]; R=int(r*4)+2; x0,x1,y0,y1=max(0,int(x)-R),min(w,int(x)+R+1),max(0,int(y)-R),min(h,int(y)+R+1)
  if x0>=x1 or y0>=y1: return
  yy,xx=np.mgrid[y0:y1,x0:x1]; d=np.hypot(xx-x,yy-y)/r; g=np.exp(-(d/1.9)**2)*.55; k=np.clip((1.12-d)*r*.9,0,1); t=bild[y0:y1,x0:x1]; f=np.array(f,float)
  t[...,:3]+=(f-t[...,:3])*(g*(t[...,3]/255))[...,None]; hell=f+(255-f)*(np.exp(-(np.hypot(xx-x+r*.3,yy-y+r*.35)/(r*.55))**2)*.9)[...,None]
  t[...,:3]=t[...,:3]*(1-k[...,None])+hell*k[...,None]; t[...,3]=np.maximum(t[...,3],k*255)
def legen(bild,n,x,y,sk,mitte=False):         # Deko-Bild mit Fußpunkt auf (x,y), sk = Pixel je Modell-Einheit
  if SILV and n=='kranz': return
  n,gr=TAUSCH.get(n,(n,1.)); sk=sk*gr; m=Image.open(XS+n+'.png'); q=DEKO[n]; f=sk/q['sk']; m=m.resize((max(1,round(m.width*f)),max(1,round(m.height*f))),Image.LANCZOS); h,w=bild.shape[:2]
  px=round(x-m.width/2); px=min(max(px,2),w-m.width-2); py=round(y-m.height+q['fuss']*f); o=Image.new('RGBA',(w,h)); o.paste(m,(px,py)); a=np.asarray(o,float); k=a[...,3:4]/255; ka=bild[...,3:4]/255; aus=k+ka*(1-k)
  bild[...,:3]=np.where(aus>0,(a[...,:3]*k+bild[...,:3]*ka*(1-k))/np.maximum(aus,1e-6),0); bild[...,3:4]=aus*255
def beschneien(q,karte,seed,sk,staerke=1.,dick=.050,aus=(4,12,19),laub=.62):
  im=(np.asarray(Image.open(q).convert('RGBA'),float) if isinstance(q,str) else q).copy(); k=np.asarray(Image.open(karte).convert('RGBA'),float); h,w=im.shape[:2]
  da=k[...,3]>0; ny=np.where(da,k[...,0]/127.5-1,-1); mat=np.where(da,np.round(k[...,1]/2.55).astype(int),-1)
  r1=rausch(h,w,sk*.05,seed); r2=rausch(h,w,sk*.015,seed+1)
  s=sm(.30,.52,ny+.13*r1+.05*r2)*staerke
  for a in aus: s[mat==a]=0
  s=np.where(mat==9,sm(.52,.86,ny+.16*r1+.10*r2)*staerke*(laub+.3),s)
  s=np.clip(nd.gaussian_filter(s,.6),0,1)
  t=max(2,int(round(dick*sk)))
  gl=(mat==4)&(ny<.5)                         # Fenster leuchten warm
  if gl.any(): l=np.clip((im[...,:3]@np.array((.3,.59,.11)))/200,.45,1.1)[...,None]; im[...,:3]=np.where(gl[...,None],im[...,:3]*.22+np.array((255,200,96.))*l*.80,im[...,:3])
  ei=mat==12                                  # Wasser im Garten ist gefroren
  if ei.any(): l=np.clip((im[...,:3]@np.array((.3,.59,.11)))/165,.6,1.25)[...,None]; im[...,:3]=np.where(ei[...,None],im[...,:3]*.35+np.array((178,218,244.))*l*.65,im[...,:3])
  # Licht aus dem Original übernehmen (Schatten bleiben Schatten)
  L=im[...,:3]@np.array((.3,.59,.11)); g=s>.4; wg=nd.gaussian_filter(g.astype(float),sk*.03)+1e-4; Lg=nd.gaussian_filter(L*g,sk*.03)/wg; hell=np.ones((h,w))
  for m in np.unique(mat[g]) if g.any() else []:
    z=g&(mat==m); p=np.percentile(Lg[z],80); hell[z]=np.clip(Lg[z]/max(p,1),.45,1.06)
  hell=nd.gaussian_filter(hell,1.2); 
  # Schneekappe: Fläche t Pixel nach oben gezogen, unten leicht überhängend mit Zapfen
  hart=(s>.45)&(im[...,3]>90); dicke=np.zeros((h,w)); 
  for d in range(1,t+1):
    v=np.zeros_like(hart); v[:-d]=hart[d:]; dicke=np.where(v&~hart&(dicke==0),1-d/(t+1.),dicke)
  oben=dicke>0; 
  kante=np.zeros_like(hart); kante[1:]=hart[:-1]&~hart[1:]; zap=np.zeros((h,w)); r=np.random.default_rng(seed+5)
  lab,n=nd.label(kante,np.ones((3,3))); ue=max(1,int(sk*.018))
  for d in range(ue): v=np.zeros_like(hart); v[d:]=kante[:h-d] if d else kante; zap=np.maximum(zap,v*(1-.25*d/ue))
  ys,xs=np.nonzero(kante&np.isin(lab,[i+1 for i,c in enumerate(np.bincount(lab.ravel())[1:]) if c>sk*.16]))
  for y,x in zip(ys,xs):
    if x%max(3,int(sk*.045))==0 and r.random()<.42:
      l=int(sk*r.uniform(.04,.12)); 
      for d in range(l):
        b=int((1-d/l)*sk*.011+.5)
        if y+d<h: zap[y+d,max(0,x-b):x+b+1]=np.maximum(zap[y+d,max(0,x-b):x+b+1],.80-.35*d/l)
  zap*=(im[...,3]>120)&~hart
  tief=np.array((138,168,216.)); weiss=np.array((251,253,255.)); w1=np.clip((hell-.45)/.55,0,1)*(.80+.20*sm(.3,.95,ny))+.03*r2
  c=tief+(weiss-tief)*np.clip(w1,0,1)[...,None]
  a=s[...,None]; im[...,:3]=im[...,:3]*(1-a)+c*a
  z=zap[...,None]; im[...,:3]=im[...,:3]*(1-z)+np.array((214,232,252.))*z
  o=nd.gaussian_filter(oben.astype(float),.6)[...,None]*oben[...,None]; co=np.array((222,234,250.))+(np.array((255,255,255.))-np.array((222,234,250.)))*(1-dicke)[...,None]
  im[...,:3]=np.where(oben[...,None],im[...,:3]*(1-o)+co*o,im[...,:3]); im[...,3]=np.where(oben,np.maximum(im[...,3],o[...,0]*255),im[...,3])
  return im,mat,np.clip(np.maximum(s,np.maximum(zap,oben*1.)),0,1),ny
def kette(im,mat,sk,seed,dach=(2,6,7,24),lage=2):  # Lichterkette an den Dachkanten
  h,w=mat.shape; schritt=max(5,sk*.115); i=seed%5; r=max(1.5,sk*.026); D=np.isin(mat,dach); reihe=[]
  for x in np.arange(schritt/2,w,schritt):
    s=D[:,int(x)]; ys=np.nonzero(s[:-1]&~s[1:]&(mat[1:,int(x)]>=0))[0]; ys=[y for y in ys if s[max(0,y-int(sk*.07)):y+1].all()]
    for y in ys[-lage:]: reihe.append((x,y+r*.4))
  for n,(x,y) in enumerate(reihe): licht(im,x,y+abs(math.sin(n*1.3))*r*.7,r,LICHT[(i+n)%5])
def punkt(j,q): # Modellpunkt → Bildpunkt
  a=j.get('yaw',-.38); c,s=math.cos(a),math.sin(a); x,y,z=q; X=c*x-s*z; Z=s*x+c*z; nk=j.get('nk',.62); u=y*math.cos(nk)-Z*math.sin(nk); return j['w']/2+X*j['sk'],j['h']-j.get('fuss',j['h']/2)-u*j['sk']
def haus(j,nr,bild=None):
  n=j['aus'][:-4]; seed=zlib.crc32(n.encode())%99991; im,mat,s,ny=beschneien(B+n+'.png' if bild is None else bild,'n/'+n+'.png',seed,j['sk']); kette(im,mat,j['sk'],seed)
  m=np.asarray(Image.open(B+n+'.m.png').convert('RGBA'),float)[...,3].copy() if os.path.exists(B+n+'.m.png') else np.zeros(mat.shape); vor=im.copy()
  P=j['P']
  if j['obj']==30:
    fz=P[0] if P[8]>.5 else P[1]; x,y=punkt(j,(0,P[5]+.44,fz+.06)); legen(im,'kranz',x,y,j['sk']*.24)
    w,z=P[0]+.30,fz+.30; v=seed%7; se=-1 if seed%2 else 1
    if v<4: x,y=punkt(j,(se*w*.92,0,z)); legen(im,'tanne',x,y,j['sk']*(.44+.06*(seed%3)))
    if v in(2,3): x,y=punkt(j,(-se*w*.8,0,z+.05)); legen(im,'pakete',x,y,j['sk']*.55)
    if v in(4,5): x,y=punkt(j,(se*w*.88,0,z)); legen(im,'schneemann',x,y,j['sk']*.42)
    if v in(5,6): x,y=punkt(j,(-se*w*.85,0,z)); legen(im,'stange',x,y,j['sk']*.42)
  else:
    x,y=punkt(j,(-(j.get('br',1.4)*.62),0,.75)); legen(im,('tanne','schneemann','pakete')[nr%3],x,y,j['sk']*.42)
  neu=np.abs(im[...,:3]-vor[...,:3]).max(-1)>3; m*=(1-s); m[neu]=0
  return im,m
_d={os.path.basename(j['aus'])[:-4]:j for j in json.load(open('deko.json'))}
DEKO={n:dict(sk=j['sk'],fuss=j.get('fuss')) for n,j in _d.items()}
WEISS_HUT=('p','krabbe')
def hut(im,sk,d=0):                           # Weihnachtsmütze auf den Kopf
  a=im[...,3]>200; ys=np.nonzero(a.any(1))[0]; o=ys[0]; hh=ys[-1]-o; z=a[o:o+max(3,int(hh*.12))]; xs=np.nonzero(z.any(0))[0]; b=a[o+int(hh*.12)]; bx=np.nonzero(b)[0]; br=max(8,min(bx[-1]-bx[0]+1,hh*.55)); legen(im,'muetze',(bx[0]+bx[-1])/2,o+hh*.10,br/.66)
def ding(j):
  n=j['aus'][2:-4]; q=B+j['aus']; kt='n/'+j['aus']; sk=j['sk']; seed=zlib.crc32(n.encode())%9999
  if n.startswith('brunnen') or n.startswith('palme'): seed=11
  if n[0]=='p' and n[1:].isdigit():
    im=np.asarray(Image.open(q).convert('RGBA'),float).copy(); hut(im,sk); return im
  fest=n.startswith(('palme','busch','bank','laterne','schirm','brunnen','turm','steg','bruecke','rettung','inselchen','sandburg','segel','piraten','yacht','kran'))
  if not fest: return None
  im,mat,s,ny=beschneien(q,kt,seed,sk,.55 if n.startswith('schirm') else .8 if n.startswith(('segel','piraten','yacht','kran')) else 1.,laub=.50 if n.startswith('palme') else .62)
  if n.startswith('palme'):                   # Lichterkette um den Stamm
    ys=np.nonzero((mat==10).any(1))[0]
    if len(ys):
      y=ys[-1]-sk*.12; i=0
      while y>ys[0]+sk*.10:
        xs=np.nonzero(mat[int(y)]==10)[0]
        if len(xs)>3:
          for f in (.15,.5,.85): licht(im,xs[0]+(xs[-1]-xs[0])*f,y+(f-.5)*-sk*.09,max(1.6,sk*.040),LICHT[i%5]); i+=1
        y-=sk*.17
  if n=='busch':
    r=np.random.default_rng(3); yy,xx=np.nonzero((mat==9)&(ny<.75)&(ny>-.2)); 
    for i,k in enumerate(r.choice(len(yy),11,False)): licht(im,xx[k],yy[k],sk*.035,LICHT[i%5])
  if n=='laterne': x,y=punkt(j,(0,.62,.06)); legen(im,'kranz',x,y,sk*.42)
  if n in('turm','rettung','inselchen'): kette(im,mat,sk,seed,(2,6,7),2)
  if n.startswith('schirm'): kette(im,mat,sk,seed,(7,24,2),1)
  return im
def stadt(j,farbe,nr):
  a=np.asarray(Image.open(B+j['aus'][:-4]+'.m.png').convert('RGBA'),float)[...,3:4]/255; im=np.asarray(Image.open(B+j['aus']).convert('RGBA'),float).copy(); im[...,:3]*=1-a+a*np.array(ImageColor.getrgb(farbe))/255; return im
def deko():
  for n,j in _d.items():
    if not os.path.exists('x/'+n+'.png'): continue
    im,mat,s,ny=beschneien('x/'+n+'.png','n/x/'+n+'.png',7,j['sk'],{'tanne':.85,'kranz':.7,'pakete':.8,'stange':.7}.get(n,0),.035,aus=(90,91,92,93,94,95,99,46,47,10))
    if n=='tanne':                            # Kugeln aus der Karte leuchten lassen
      from scipy import ndimage as nd2
      for q in range(90,95):
        lab,c=nd.label(mat==q)
        for (y,x),g in zip(nd.center_of_mass(mat==q,lab,range(1,c+1)),np.bincount(lab.ravel())[1:]):
          if g>12: licht(im,x,y,j['sk']*.034,LICHT[q-90])
    Image.fromarray(np.clip(im,0,255).astype('uint8')).save(XS+n+'.png')
  if SILV:
    for n in ('raketen','sekt','schwein','zahl','hut','hutg'):      # reines Gelb wird wärmeres Gold
      a=np.asarray(Image.open('sx/'+n+'.png').convert('RGBA'),float).copy(); k=np.clip((np.minimum(a[...,0],a[...,1])-a[...,2]*1.6)/60,0,1)*(a[...,0]>a[...,1]*.95); a[...,1]*=1-.15*k; a[...,0]=np.minimum(255,a[...,0]*(1+.06*k)); Image.fromarray(a.astype('uint8')).save(XS+n+'.png')
if SILV: DEKO.update({os.path.basename(j['aus'])[:-4]:dict(sk=j['sk'],fuss=j['fuss']) for j in json.load(open('sdeko.json'))})
