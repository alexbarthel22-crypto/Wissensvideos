import re,os
s=open('tex.py').read(); s=s[:s.index('# Gras:')]; exec(s)
A='/home/user/tiktok-/live/seite/bilder/'; Z=A[:-1]+'-winter/'
lade=lambda n:np.asarray(Image.open(A+n+'.webp').convert('RGB').resize((N,N)),float)/255
def sp(n,c): Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(Z+n+'.webp',quality=90)
# Schneefläche: weiche Wehen mit Licht von links oben, Glitzer
hoehe=rau(4,.7,1.3,1)+.35*rau(12,.5,1.2,2)+.06*rau(60,.5,1,3); l=np.roll(hoehe,3,1)-np.roll(hoehe,-3,1)+np.roll(hoehe,3,0)-np.roll(hoehe,-3,0); l=-l/l.std()
schnee=mix((.80,.875,.965),(.985,.992,1.),np.clip(.66+.16*l,0,1)); gl=rau(150,.3,1,8); schnee=schnee+.10*sm(2.6,3.4,gl)[...,None]
gras=lade('gras')*np.array((.80,.92,.85)); k=sm(1.55,2.3,rau(9,.7,1,5)+.35*rau(70,.5,2,6)); sp('gras',schnee*(1-.50*k[...,None])+gras*.50*k[...,None])
sand=lade('sand')*np.array((.95,.97,1.05)); k=sm(-.9,.5,rau(5,.8,1.4,21)+.3*rau(30,.6,1,22)); sp('sand',sand*(1-.82*k[...,None])+schnee*.82*k[...,None])
weg=lade('weg'); g=weg.mean(-1,keepdims=True); weg=(weg*.40+g*np.array((.94,.98,1.07))*.60)*.70+.26*np.array((.86,.93,1.02)); k=sm(-.45,.75,rau(7,.8,1,31)+.4*rau(40,.6,1,32)); sp('weg',weg*(1-.82*k[...,None])+schnee*.82*k[...,None])
m=lade('marmor')*np.array((.93,.965,1.02)); k=sm(.5,1.4,rau(5,.8,1,41)+.3*rau(40,.6,1,42)); sp('marmor',m*(1-.7*k[...,None])+schnee*.7*k[...,None])
w=lade('wasser'); sp('wasser',w*np.array((.95,.86,.98))+np.array((.05,.02,.05)))
for n in range(5): # eigene Inseln: Grün wird Schnee, Sand bekommt Reif
  im=np.asarray(Image.open(f'{A}i/i{n}.webp').convert('RGBA'),float)/255; r,g,b=im[...,0],im[...,1],im[...,2]; L=im[...,:3]@np.array((.3,.59,.11)); gr=np.clip((g-np.maximum(r,b))*7,0,1); H,W=L.shape; t=np.tile(schnee,(2,2,1))[:H,:W]; f=np.clip(L/(np.percentile(L[gr>.5],60) if (gr>.5).any() else .6),.6,1.08)[...,None]
  sa=np.clip((r-b)*4,0,1)*(1-gr)*(r>.5); q=np.tile(k,(2,2))[:H,:W]; c=im[...,:3]*(1-gr[...,None])+t*f*gr[...,None]; a=(sa*(.45+.35*q))[...,None]; c=c*(1-a)+t*np.clip(L/.8,.7,1.05)[...,None]*a
  Image.fromarray((np.clip(np.dstack([c,im[...,3]]),0,1)*255).astype('uint8')).save(f'{Z}i/i{n}.webp',quality=88)
