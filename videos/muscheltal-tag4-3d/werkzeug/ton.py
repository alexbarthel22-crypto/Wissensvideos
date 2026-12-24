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
EI=1.80   # Einschlag
CO=WO('L10','weihnacht')
for a,b in((0,EI),(C['s1'],WO('LH','heute')-.02),(C['g1'],CO-.05),(C['c1'],WO('L11','überraschung')),(C['e3'],WO('L14','riesen'))):w[(t>=a)&(t<b)]=1
k=int(.12*SR);w=np.convolve(w,np.ones(k)/k,'same')[:,None];mu=mu*(1-w)+du_*w*1.15
for c in(EI,C['b0']+.62,C['w0'],WO('LH','heute'),CO,C['e2'],WO('L14','riesen')):put(anstieg(min(1.3,c)),c-min(1.3,c),1.);put(becken(2.6),c,1.1);put(pauke(1.4,46),c,1.)
put(pauke(1.5,46),0,1.)
for i in range(12):put(glocke([86,90,93,98][i%4],.9),CO+.02+i*.05,.35,np.sin(i)*.6)
for i,m in enumerate([62,69,74,78]):put(horn(m,1.2 if i==3 else .15),C['w0']-.42+i*.14,.8)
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
jubel(EI+.5,C['b0'],.8,22);jubel(C['b0']+.6,C['b1'],.7,20);[jubel(p,q,.7,20) for p,q in((WO('L6','zack'),C['b2']),(WO('L7','zack'),C['b3']),(C['b3']+.9,C['j1']))];jubel(C['w0'],C['w4'],.4,12);jubel(C['f1'],C['w1'],.6,16);jubel(C['w4'],C['s1'],.7,20);jubel(WO('LH','besonderen'),C['g1'],.6,16);jubel(CO,C['c1'],.6,16);jubel(C['e2'],C['e3'],1.,28)
math_sin=np.sin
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
def delf(at,g=1.):
    for j in range(5):quiek(at+j*.085,2100+300*(j%3),g)
wellen(0,C['w0'],.12)
# Döner im Anflug: fauchendes Feuer + fallender Pfeifton, wird lauter und tiefer
def feuer(d,g0,g1):k=int(d*SR);u=np.linspace(0,1,k);x=lp(rg.normal(0,1,k),900)+.35*bp(rg.normal(0,1,k),900,3800);return x*(1+.4*np.sin(2*np.pi*13*u*d+3*np.sin(2*np.pi*3.1*u*d)))*(g0+(g1-g0)*u**1.6)
s_=feuer(EI,.10,.62);put(s_,0,1.);k=int(EI*SR);u=np.linspace(0,1,k);put(np.sin(2*np.pi*np.cumsum(1500-950*u)/SR)*(.02+.075*u),0,1.)
for i in range(230):plopp(C['b0']+1.62+2.7*(i/230)**.62,420+45*(i%9),.34 if i<14 else .15)     # Kommentarflut
zisch(WO('L2','georg')-.08,1.);wumms(2.40,.8);wumms(2.58,.45)   # Georg landet und rollt ab
for i in range(3):plopp(C['j1']+.24+i*.30,620+90*i,1.);pling(C['j1']+.28+i*.30,.5)
for a,d_ in((C['f1']+.05,1.0),(C['f1']+1.15,.5)):put(horn(45,d_),a,.55);put(horn(52,d_),a,.35)   # Schiffshorn
for i in range(16):put(glocke([88,91,95,98,100,95][i%6],1.1),C['s1']+.1+i*.11,.30,math_sin(i)*.7)
pling(WO('LH','heute'),1.1);wumms(WO('LH','heute')+.35,1.);[put(glocke([84,88,91,96,100][i],1.),WO('LH','besonderen')+i*.07,.55) for i in range(5)]
# Einschlag: Wumms + Holzkrachen + matschiger Salat
wumms(EI,1.7);put(pauke(1.7,40),EI,1.2)
for o in range(9):k=int(.09*SR);put(bp(rg.normal(0,1,k),350+90*o,2600)*np.exp(-np.arange(k)/SR*55)*.5,EI+.012+rg.uniform(0,.28),.8,rg.uniform(-.6,.6))
for o in range(7):k=int(.16*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),260,1300)*np.sin(np.pi*tt/.16)**2*(1+np.sin(2*np.pi*38*tt))*.22,EI+.06+o*.07,1.)
for o in range(16):plopp(EI+.75+o*.10+rg.uniform(0,.05),240+30*(o%6),.45)
pling(WO('L2','echt'),.9)
for i in range(4):wumms(C['b0']+.62+.1*i,.75)
for i in range(10):plopp(C['b0']+1.3+i*.33,300+40*(i%5),.35)
for s,w_ in(('b1',WO('L6','zack')),('b2',WO('L7','zack')),('b3',C['b3']+.80)):
    wumms(C[s]+.30,1.2);zisch(w_,1.6);wumms(w_+.06,1.);pling(w_+.12,.9);plopp(C[s]+.14,600,1.);plopp(C[s]+.36,760,.8)
for w_ in(WO('L6','leitung'),WO('L7','neu'),WO('L8','salon')):wumms(w_,.7);pling(w_+.02,.8)
wuff(C['b3']+1.5,460,.55)
def kufe(at,g=1.):k=int(.42*SR);u=np.linspace(0,1,k);put(hp(rg.normal(0,1,k),3200)*np.sin(np.pi*u)**1.5*.05*g,at)
[kufe(C['w1']+i*.28,1.2) for i in range(4)];put(ein(bp(rg.normal(0,1,int(.95*SR)),500,4200)*.07,.1,.2),C['w3'])
for i in range(10):put(glocke([81,84,88,84,81,79,84,88][i%8],.5),C['w2']+i*.11,.5)
for i in range(int((C['s1']-C['w0'])*4.4)):
    for o in(0,.04):put(glocke(103+2*(i%2),.12),C['w0']+i/4.4+o,.18)                      # Schlittenglöckchen
for i in range(10):plopp(C['g1']+1.6+i*.09,260+22*i,.5);wumms(C['g1']+1.6+i*.09,.16)
zisch(C['g1']+2.55,1.8);pling(C['g1']+2.55,1.1)
for i in range(11):pling(CO-.40+i*.045,.30)
A1,A2,A3,A4=WO('L11','muschel-taler')-.55,WO('L11','unten')-.45,WO('L11','code')-.12,WO('L11','überraschung')-.05
for a in(A1,A2,A3):plopp(a+.05,560,1.)
plopp(A1+.6,900,.9);[plopp(A3+.5+i*.045,1000,.45) for i in range(10)];plopp(A4,900,.9);pling(A4+.1,1.1);[put(glocke([84,88,91,96,100][i],1.),A4+.15+i*.07,.6) for i in range(5)]
plopp(WO('L12','schreib')-.08,620,1.)
for a in(WO('L13','folgt'),WO('L13','zieh'),WO('L13','spiel')):plopp(a,600,.9)
pling(WO('L13','muscheltal'),.9)
for i in range(22):
    for o in(0,.04):put(glocke(103+2*(i%2),.12),C['e2']+i/4.4+o,.22)
# Schluss: das nächste Fauchen kommt näher und geht nahtlos in den Anfang über
d=DUR-C['e3']-.3;put(feuer(d,.0,.55),C['e3']+.3,1.);k=int(d*SR);u=np.linspace(0,1,k);put(np.sin(2*np.pi*np.cumsum(2100-600*u)/SR)*.05*u,C['e3']+.3)
# Feuerwerk: Pfeifen beim Aufstieg, dann tiefer runder Knall mit langem Nachhall (ohne Knistern), genau auf die sichtbaren Explosionen
_h=np.random.default_rng(9).normal(0,1,int(1.6*SR));_h=lp(_h,1100)*np.exp(-np.arange(len(_h))/SR*3.2);_h/=np.sqrt((_h**2).sum())
def rakete(at,pan=0.,g=1.,pf=True,b0=95):
    k=int(.62*SR);tt=np.arange(k)/SR;u=tt/tt[-1]
    if pf:put(np.sin(2*np.pi*np.cumsum(900+1500*u**1.4+18*np.sin(2*np.pi*11*tt))/SR)*np.sin(np.pi*u)**1.2*.030*g,at-.68,1,pan)
    k=int(.7*SR);tt=np.arange(k)/SR;x=np.sin(2*np.pi*np.cumsum(b0*(.55+1.1*np.exp(-tt*16)))/SR)*np.exp(-tt*6.5)+.8*np.sin(2*np.pi*np.cumsum(b0*2.1*(.6+.9*np.exp(-tt*20)))/SR)*np.exp(-tt*9)+.55*lp(rg.normal(0,1,k),750)*np.exp(-tt*16)
    x=x*np.minimum(1,tt*700);x=np.concatenate([x,np.zeros(int(1.2*SR))]);x=x+.85*fftconvolve(x,_h)[:len(x)];put(x/np.abs(x).max()*.42*g*env(len(x),.001,.5),at,1,pan)
for q in range(12):rakete(C['e2']+.4+.42*q,(((q*37)%60)-30)/50,.6,True,85+5*(q%5))
fx=np.stack([L,Rr],1)
vi=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.55*e)[:,None]
m=mu*du+fx*(.55+.45*du)*.9;fo=np.ones(N);k=int(.5*SR);fo[-int(.05*SR):]=np.linspace(1,0,int(.05*SR));m=np.tanh(m*fo[:,None]*.8)/.8;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
