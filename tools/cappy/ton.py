import numpy as np
R=24000
def mjup(f0,f1,d=.17):
  n=int(R*d); t=np.arange(n)/R; k=t/d
  f=f0+(f1-f0)*np.sin(np.clip(k*1.25,0,1)*np.pi/2)**1.4; f*=1+.012*np.sin(2*np.pi*28*t); ph=2*np.pi*np.cumsum(f)/R; y=np.zeros(n)
  F2=2300-600*k   # i -> ue
  for h in range(1,14):
    fr=h*f; a=np.exp(-((fr-420)/330)**2)+.75*np.exp(-((fr-F2)/420)**2)+.25*np.exp(-((fr-3100)/600)**2)+.03/h
    y+=np.where(fr<11000,a,0)*np.sin(h*ph)
  m=np.sin(2*np.pi*np.cumsum(f*.5)/R)
  huelle=np.clip(t/.018,0,1)*np.clip((d-t)/.022,0,1)**.6
  y=y*np.clip((k-.12)/.18,0,1)+m*.5*np.clip((.3-k)/.2,0,1); y*=huelle
  pn=int(R*.03); p=np.random.default_rng(2).normal(0,1,pn)*np.exp(-np.arange(pn)/(R*.005)); p=np.convolve(p,np.ones(5)/5,'same')
  return np.concatenate([y/abs(y).max(),np.zeros(int(R*.012)),p/abs(p).max()*.16])
def signatur():
  y=np.concatenate([mjup(430,820,.15),np.zeros(int(R*.035)),mjup(560,1180,.19)]); e=np.concatenate([y,np.zeros(int(R*.12))])
  for ms,g in ((23,.18),(41,.10)): z=int(R*ms/1000); e[z:]+=y[np.arange(len(e)-z)%len(y)]*g*(np.arange(len(e)-z)<len(y))
  return e/abs(e).max()*.62
def lade(n):
  x=np.fromfile(n,'<i2')/32768.; i=np.where(abs(x)>.012)[0]; return x[max(0,i[0]-600):i[-1]+1800]
if __name__=='__main__':
  import json
  st=lambda s:np.zeros(int(R*s)); T=[]; X=[st(.5)]; pos=lambda:sum(map(len,X))/R
  T.append(('sig',pos())); X+=[signatur(),st(.12),lade('s1.pcm'),st(.45),lade('s2.pcm'),st(.4),lade('s3.pcm'),st(.35)]
  T.append(('brille',pos())); X+=[lade('s4.pcm'),st(.15)]; T.append(('sig',pos())); X+=[signatur(),st(1.1)]
  x=np.concatenate(X); (np.clip(x,-1,1)*32767).astype('<i2').tofile('v2.pcm'); json.dump(T,open('v2.json','w')); print(T,len(x)/R)
  (signatur()*32767).astype('<i2').tofile('mjuep.pcm')
