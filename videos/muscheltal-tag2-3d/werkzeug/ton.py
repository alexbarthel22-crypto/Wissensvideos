#!/usr/bin/env python3
"""Stimme auf die Filmschnitte legen + Filmmusik + Geräusche, alles im Code erzeugt.
Aufruf aus dem Projektordner (nach tts_de.py): python werkzeug/ton.py <musik.wav>"""
import json,sys,os
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;HIER=os.path.dirname(os.path.abspath(__file__));RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C={};q=0
for a,_,n_ in RE:C[a]=q/24;q+=n_
DUR=q/24;V='assets/voice/';T=json.load(open(V+'timings_roh.json'));n,sr=sf.read(V+'roh.wav');n=n if n.ndim==1 else n.mean(1);n=np.pad(n,(0,max(0,int(DUR*sr)-len(n))))[:int(DUR*sr)]
T['duration']=DUR;json.dump(T,open(V+'timings.json','w'),ensure_ascii=False,indent=1);sf.write(V+'narration.wav',n*.84,sr)   # Luft nach oben, damit Stimme + Musik im Export nicht übersteuern
def WO(l,w):return [x['start'] for z in T['lines'] if z['id']==l for x in z['words'] if x['display'].lower().startswith(w)][0]
N=int(DUR*SR);t=np.arange(N)/SR;L=np.zeros(N);Rr=np.zeros(N);rg=np.random.default_rng(5)
def put(s,at,g=1.,pan=0.):
    global L,Rr
    i=int(at*SR)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)];L[i:i+len(s)]+=s*g*(1-max(0,pan));Rr[i:i+len(s)]+=s*g*(1+min(0,pan))
bp=lambda s,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),s)
lp=lambda s,a,o=2:sosfilt(butter(o,a,'low',fs=SR,output='sos'),s)
hp=lambda s,a,o=2:sosfilt(butter(o,a,'high',fs=SR,output='sos'),s)
f=lambda m:440*2**((m-69)/12)
def env(n_,a,r):e=np.ones(n_);k=int(a*SR);e[:k]=np.linspace(0,1,k)**1.5;q=min(n_-k,int(r*SR));e[-q:]*=np.linspace(1,0,q)**1.5;return e
def strings(m,d,br=1.):
    k=int(d*SR);tt=np.arange(k)/SR;s=0
    for dt in(-.09,-.04,.03,.08):
        ph=2*np.pi*f(m+dt)*tt+.25*np.sin(2*np.pi*5.2*tt+dt*40)*np.minimum(1,tt)*.6;s=s+sum(np.sin(ph*h+dt*h)/h**(1.25) for h in range(1,9))
    return lp(s,1800*br+f(m))*.05*env(k,min(.35,d*.3),.4)
def horn(m,d):
    k=int(d*SR);tt=np.arange(k)/SR;e=env(k,.06,.3);ph=2*np.pi*f(m)*tt+.12*np.sin(2*np.pi*5*tt)*np.minimum(1,tt*2);return np.tanh(sum(np.sin(ph*h)*np.exp(-.28*h*(1.6-e)) for h in range(1,10))*.7)*.16*e
def chor(m,d):
    k=int(d*SR);tt=np.arange(k)/SR;s=0
    for dt in(-.12,.02,.11):ph=2*np.pi*f(m+dt)*tt+.35*np.sin(2*np.pi*4.8*tt+dt*30);s=s+sum(np.sin(ph*h)/h for h in range(1,12))
    return (bp(s,500,900)*1.2+bp(s,950,1350)*.8+lp(s,500)*.3)*.055*env(k,.4,.5)
def glocke(m,d=1.6):k=int(d*SR);tt=np.arange(k)/SR;return sum(a*np.sin(2*np.pi*f(m)*q*tt)*np.exp(-tt*r) for q,a,r in((1,1,3),(2.76,.45,5),(5.4,.22,9)))*.12
def harfe(m,d=1.3):k=int(d*SR);tt=np.arange(k)/SR;return sum(np.sin(2*np.pi*f(m)*h*tt)*np.exp(-tt*(2.6+h*1.4))/h for h in range(1,7))*.13*np.minimum(1,tt*400)
def pauke(v=1.,b=58):k=int(1.4*SR);tt=np.arange(k)/SR;return (np.sin(2*np.pi*(b*tt+18*(1-np.exp(-tt*18))/18))*np.exp(-tt*4.2)+.35*lp(rg.normal(0,1,k),900)*np.exp(-tt*28))*v*.6
def becken(d=2.5):k=int(d*SR);tt=np.arange(k)/SR;return hp(rg.normal(0,1,k),4200)*np.exp(-tt*2.1)*.08
def anstieg(d):k=int(d*SR);u=np.linspace(0,1,k);return hp(rg.normal(0,1,k),2500)*u**3*.16
# Partymusik (tools/make_music_tropical.py --xmas) und Dramaturgie: vor den Höhepunkten dumpf + Anstieg, dann voll
mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1);assert ms==SR,ms
mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.percentile(np.abs(mu),99.7)*.55
du_=np.stack([lp(mu[:,i],520) for i in(0,1)],1);w=np.zeros(N)
for a,b in((C['b1']+.1,C['b2']),(C['e1'],C['e1']+5.0)):w[(t>=a)&(t<b)]=1
k=int(.12*SR);w=np.convolve(w,np.ones(k)/k,'same')[:,None];mu=mu*(1-w)+du_*w*1.15
for c in(C['z2'],C['a1'],C['b2'],C['e1']+5.02,C['g2']+.75):put(anstieg(1.5),c-1.5,1.);put(becken(2.8),c,1.3);put(pauke(1.4,46),c,1.)
put(becken(),0,1.2);put(pauke(1.4,46),0,1.)
for i in range(18):put(glocke([86,90,93,98][i%4],.9),C['e1']+5.05+i*.05,.4,np.sin(i)*.6)
for i,m in enumerate([62,69,74,78]):put(horn(m,1.4 if i==3 else .16),C['g2']+.35+i*.14,1.2)
for i in range(4):put(glocke([81,85,88,93][i],1.2),C['d3']+4.88+i*.07,.8)
mu=mu+np.stack([L,Rr],1)
# Geräusche
L=np.zeros(N);Rr=np.zeros(N)
def rausch(d,a,b):return bp(rg.normal(0,1,int(d*SR)),a,b)
def ein(s,d1=.4,d2=.5):return s*env(len(s),d1,d2)
def wellen(p,q,g):s=rausch(q-p+.5,180,2400);tt=np.arange(len(s))/SR;put(ein(s*(.55+.45*np.sin(tt*2.1)**2)),p-.2,g)
def jubel(p,q,g,nn=26):
    """Menge: viele kurze Vokal-Rufe mit Formanten (kein Klatsch-Rauschen: klang wie Knistern)"""
    d=q-p
    for i in range(int(nn*d)):
        k=int(rg.uniform(.35,.9)*SR);tt=np.arange(k)/SR;u=tt/tt[-1];f0=rg.uniform(240,520);ph=2*np.pi*np.cumsum(f0*(1+.35*np.sin(np.pi*u**.7)+.02*np.sin(2*np.pi*6*tt)))/SR;v=sum(np.sin(ph*h)/h**.8 for h in range(1,9))+rg.normal(0,.35,k);fo=rg.choice([500,700,850]);v=bp(v,fo*.75,fo*1.3)+.6*bp(v,1100,1900)+.25*bp(v,2500,3400);put(v*np.sin(np.pi*u)**.8*.035*g,p+rg.uniform(-.2,d-.3),1,rg.uniform(-.9,.9))
jubel(C['z2'],C['a1'],.55,18);jubel(C['a1'],C['a3'],1.1,30);jubel(C['a3'],C['k1'],.7,18);jubel(C['a4'],C['b1'],.7,20);jubel(C['b2']+2.6,C['c1'],.5,14);jubel(C['f2'],C['g1'],.45,14);jubel(C['g2'],DUR,1.);jubel(WO('L7','job'),C['c2'],.6,16);jubel(WO('L8','job'),C['d1'],.6,16)
def platsch(at,g=1.):
    k=int(.9*SR);tt=np.arange(k)/SR;put((bp(rg.normal(0,1,k),350,5500)*np.exp(-tt*6)*np.minimum(1,tt*60)+.6*np.sin(2*np.pi*(150*tt-60*tt*tt))*np.exp(-tt*14))*.33*g,at)
def plopp(at,f0=500,g=1.):k=int(.14*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(f0*tt+f0*3*tt*tt))*np.exp(-tt*26)*.22*g,at)
def wuff(at,f0=430,g=1.):
    for o in(0,.19):k=int(.13*SR);tt=np.arange(k)/SR;u=tt/tt[-1];ph=2*np.pi*np.cumsum(f0*(1+.5*np.sin(np.pi*u)))/SR;put((bp(sum(np.sin(ph*h)/h for h in range(1,8)),500,2200)+.15*bp(rg.normal(0,1,k),800,3000))*np.sin(np.pi*u)**.6*.30*g,at+o)
def miau(at,g=1.):k=int(.55*SR);tt=np.arange(k)/SR;u=tt/tt[-1];ph=2*np.pi*np.cumsum(620*(1+.45*np.sin(np.pi*u**.6))-120*u)/SR;v=sum(np.sin(ph*h)/h for h in range(1,7));put((bp(v,700,1500)*np.sin(np.pi*u)+.4*bp(v,2000,3400)*u*(1-u)*3)*.20*g,at)
def quiek(at,f0=1500,g=1.):k=int(.10*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(f0*tt+f0*2*tt*tt))*np.sin(np.pi*tt/.10)*.10*g,at)
def pling(at,g=1.):put(glocke(88,.35),at,.9*g);put(glocke(93,1.2),at+.08,1.1*g)
def zisch(at,g=1.):k=int(.5*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),500,5000)*np.sin(np.pi*u)**2*.14*g,at-.27)
def wumms(at,g=1.):put(pauke(1.,62)[:int(.5*SR)],at,g);k=int(.12*SR);put(bp(rg.normal(0,1,k),300,2400)*np.exp(-np.arange(k)/SR*40)*.4,at,g)
for a,c in C.items():
    if c:zisch(c,.8)
platsch(C['k1']+.42,.9)
for q in range(9):platsch(C['k1']+.6+q*.12,.12)
for k_ in range(22):k=int(.02*SR);put(bp(rg.normal(0,1,k),1800,5200)*np.exp(-np.arange(k)/SR*220)*.22,C['k1']+.30+k_*.045)   # Rolle der Angel
for a,g_ in((.05,.7),(.28,.8),(.62,.8),(.70,.9),(.95,.8),(1.05,.9),(1.22,.7),(1.55,.8),(1.76,.7),(2.0,.7),(2.35,.5)):platsch(C['z1']+a,g_*.7)
def delf(at,g=1.):
    for j in range(5):quiek(at+j*.085,2100+300*(j%3),g)
delf(.25,.9);delf(1.35,.7);wellen(C['z1'],C['z2'],.22);wellen(C['k1'],C['a4'],.15)
# Hütten landen: drei einzelne genau auf „Hütte!“, dann der Hütten-Regen
for a in(.19,.89,2.19,2.69):wumms(C['z2']+a,.85);wumms(C['z2']+a+.22,.55);plopp(C['z2']+a+.40,380,.6);zisch(C['z2']+a-.05,.8)
for q in range(52):wumms(C['z2']+1.05+q*.088,.24+.09*(q%3));plopp(C['z2']+1.2+q*.088,360+40*(q%6),.22)
wellen(C['b1'],C['b2'],.16);wellen(C['e1'],C['s7'],.14)
wuff(C['a1']+1.7,460,.5);wuff(C['a3']+.6,470,.6)
for i,q in enumerate((0,.10,.20,.62,.66,.70,.74,.80,.85,.86,1.0)):platsch(C['b2']+.50+q*2.45,.42);wumms(C['b2']+.53+q*2.45,.75)
for z,kk in(('L5','sam'),('L7','wilma'),('L8','buddies')):plopp(WO(z,kk)-.05,430);plopp(WO(z,kk)+.03,620,.8)
for z,w_ in(('L6','bizeps'),('L7','job'),('L8','job')):pling(WO(z,w_)+.05,.9)
wuff(WO('L9','hunde')+.05,440,.75);miau(WO('L9','katzen')+.05,.8);quiek(WO('L9','hasen')+.1);quiek(WO('L9','hasen')+.25,1700);quiek(WO('L9','pinguine')+.1,700,1.4);quiek(WO('L9','pinguine')+.28,620,1.4)
for q in range(7):k=int(.10*SR);put(bp(rg.normal(0,1,k),700,3800)*np.sin(np.pi*np.linspace(0,1,k))*.13,C['d3']+4.1+q*.11)
wuff(C['d3']+4.95,440,.8);wuff(C['d3']+5.5,460,.5);wuff(C['e1']+5.35,440,.5)
for q in range(8):k=int(.06*SR);put(bp(rg.normal(0,1,k),250,1300)*np.exp(-np.arange(k)/SR*60)*.3,C['e1']+3.4+q*.19,.5+.06*q)
for q in range(26):put(glocke(rg.choice([98,100,103,105]),.25),C['e1']+5.1+rg.uniform(0,.9),.30,rg.uniform(-.7,.7))
# Feuerwerk: Pfeifen beim Aufstieg, dann tiefer runder Knall mit langem Nachhall (ohne Knistern), genau auf die sichtbaren Explosionen
_h=np.random.default_rng(9).normal(0,1,int(1.6*SR));_h=lp(_h,1100)*np.exp(-np.arange(len(_h))/SR*3.2);_h/=np.sqrt((_h**2).sum())
def rakete(at,pan=0.,g=1.,pf=True,b0=95):
    k=int(.62*SR);tt=np.arange(k)/SR;u=tt/tt[-1]
    if pf:put(np.sin(2*np.pi*np.cumsum(900+1500*u**1.4+18*np.sin(2*np.pi*11*tt))/SR)*np.sin(np.pi*u)**1.2*.030*g,at-.68,1,pan)
    k=int(.7*SR);tt=np.arange(k)/SR;x=np.sin(2*np.pi*np.cumsum(b0*(.55+1.1*np.exp(-tt*16)))/SR)*np.exp(-tt*6.5)+.8*np.sin(2*np.pi*np.cumsum(b0*2.1*(.6+.9*np.exp(-tt*20)))/SR)*np.exp(-tt*9)+.55*lp(rg.normal(0,1,k),750)*np.exp(-tt*16)
    x=x*np.minimum(1,tt*700);x=np.concatenate([x,np.zeros(int(1.2*SR))]);x=x+.85*fftconvolve(x,_h)[:len(x)];put(x/np.abs(x).max()*.42*g*env(len(x),.001,.5),at,1,pan)
for q,x_ in((.2,-15),(.75,15),(1.4,-19),(2.0,19),(2.7,-12),(3.2,12),(3.6,-17),(4.1,16),(4.6,-3)):rakete(C['a2']+q+.03,x_/32,.85,q>.7,88+x_%5*5)
for i,q in enumerate((.05,.6,1.15,1.7)):rakete(C['s7']+q,(-.45,.4,-.2,.3)[i],1.,i>0,85+7*i)
put(ein(rausch(2.7,300,1400)),C['f2'],.10);plopp(WO('L13','kommentiere')-.03,520);plopp(WO('L13','folg')-.03,600);plopp(WO('L13','zieh')-.03,680)
fx=np.stack([L,Rr],1)
vi=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.55*e)[:,None]
m=mu*du+fx*(.55+.45*du)*.9;fo=np.ones(N);k=int(.5*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.8)/.8;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
