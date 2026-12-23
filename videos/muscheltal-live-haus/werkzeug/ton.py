#!/usr/bin/env python3
"""Stimme auf die Filmschnitte legen + Filmmusik + Geräusche, alles im Code erzeugt.
Aufruf aus dem Projektordner (nach tts_de.py): python werkzeug/ton.py <musik.wav>"""
import json,sys,os
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;HIER=os.path.dirname(os.path.abspath(__file__));RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C={};q=0
for a,_,n_ in RE:C[a]=q/24;q+=n_
DUR=q/24;V='assets/voice/';T=json.load(open(V+'timings_roh.json'));n,sr=sf.read(V+'roh.wav');n=n if n.ndim==1 else n.mean(1);n=np.pad(n,(0,max(0,int(DUR*sr)-len(n))))[:int(DUR*sr)]

T['duration']=DUR;json.dump(T,open(V+'timings.json','w'),ensure_ascii=False,indent=1);sf.write(V+'narration.wav',np.clip(n,-1,1)*.84,sr)   # Luft nach oben, damit Stimme + Musik im Export nicht übersteuern
sys.path.insert(0,HIER)
def WO(l,w):return [x['start'] for z in T['lines'] if z['id']==l for x in z['words'] if x['display'].lower().strip('„“’').startswith(w)][0]
KR=C['h4']+3.79;FL=C['h4']+5.87;N=int(DUR*SR);t=np.arange(N)/SR;L=np.zeros(N);Rr=np.zeros(N);rg=np.random.default_rng(5)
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
# Partymusik
mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1);assert ms==SR,ms
mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.percentile(np.abs(mu),99.7)*.55
ru=np.ones(N);ru[t<1.0]=.35;ru[(t>=C['h4'])&(t<KR)]=.30;ru[(t>=14.9)&(t<KR)]=.06;ru[(t>=KR)&(t<FL)]=.05;k=int(.03*SR);mu=mu*np.convolve(ru,np.ones(k)/k,'same')[:,None]
for c in(C['h2'],C['h3'],C['h4'],FL):put(anstieg(min(1.,c)),c-min(1.,c),.9);put(becken(2.4),c,1.2);put(pauke(1.4,46),c,1.)
put(pauke(1.6,44),0,1.3);put(becken(1.6),0,1.2)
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
jubel(.1,C['h2'],.5,14);jubel(C['h2'],C['h3'],1.,26);jubel(FL,DUR,.9,24);wellen(0,DUR,.10)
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
def sirene(p,q,g):
    k=int((q-p)*SR);tt=np.arange(k)/SR;fr=780+330*np.sign(np.sin(2*np.pi*2.6*tt));ph=2*np.pi*np.cumsum(lp(fr,60))/SR;put(lp(np.tanh(2.2*np.sin(ph)),3200)*.085*g*env(k,.01,.25),p)
def bumm(at,g=1.):
    wumms(at,1.15*g);k=int(.35*SR);tt=np.arange(k)/SR;put((np.sin(2*np.pi*(95*tt-70*tt*tt))*np.exp(-tt*11)+.5*lp(rg.normal(0,1,k),1500)*np.exp(-tt*19))*.42*g,at)
def fallen(at,g=1.):k=int(.42*SR);tt=np.arange(k)/SR;u=tt/tt[-1];put(np.sin(2*np.pi*np.cumsum(1700-1150*u)/SR)*np.sin(np.pi*u)**.7*.045*g,at-.42)
def ding(at,g=1.):put(glocke(91,.25),at,.55*g);put(glocke(98,.35),at+.055,.55*g)
sirene(0,C['h2']-.5,.8);sirene(FL,DUR,.7)
for a in(.10,.35,.60,.82,1.02,1.22,1.42,1.60,1.76,1.92,2.10,2.26,2.40,2.55,2.70,2.85,3.0,3.18,3.35,3.5,3.65):bumm(a,.50)
for q in range(46):a=C['h2']+.1+q*.088;bumm(a,.30+.12*(q%3==0));q%3==0 and fallen(a,.5)
for z in json.load(open(HIER+'/karten.json')):ding(z[0],z[1]*(.55 if C['h2']<z[0]<C['h3'] else 1.))
zisch(WO('L3','rechts'),1.3)
for q in range(4):plopp(WO('L3','rechts')+.2+q*.32,620,.6)
put(horn(50,.30),WO('L4','gar')-.02,1.1);put(horn(49,.55),WO('L4','keinen')-.02,1.1)
def fallpfeife(p,q,g=1.):
    k=int((q-p)*SR);u=np.linspace(0,1,k);put(np.sin(2*np.pi*np.cumsum(1500-1050*u**1.3+14*np.sin(2*np.pi*7*u*(q-p)))/SR)*(.25+.75*u)*np.minimum(1,(1-u)*30)*.075*g,p)
ding(14.98,1.6);fallpfeife(KR-.62,KR,1.1);bumm(KR,1.7)
for i in range(6):k=int(.05*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),2600,5200)*np.exp(-tt*60)*.22,16.25+i*.28)   # Grillen: peinliche Stille
for a in(.0,.12,.22,.32,.42,.5,.6,.7,.82,.92,1.02,1.14,1.26,1.45,1.6,1.8,2.0):bumm(FL+a,.62)
pf=[]
import regie
for i in range(2,regie.N):                                                                                   # Cappys Pfoten: tapsen bei jeder Landung
    a,b=regie.roh(i-1),regie.roh(i)
    if a and b and a['hop']>.03 and regie.SHOT(i/24)!='h2' and b['hop']<=.03 and regie.SHOT((i-1)/24)==regie.SHOT(i/24):plopp(i/24,190,.55);wumms(i/24,.12+.2*min(1,a['hop']))
fx=np.stack([L,Rr],1)
vi=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.55*e)[:,None]
m=mu*du+fx*(.55+.45*du)*.9;fo=np.ones(N);k=int(.5*SR);fo[-k:]=np.linspace(1,.35,k);m=np.tanh(m*fo[:,None]*.8)/.8;sf.write('assets/music/film.wav',m*.79,SR);print('ok',DUR,np.abs(m).max())
