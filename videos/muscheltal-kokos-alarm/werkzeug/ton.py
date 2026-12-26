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
def rausch(d,a,b):return bp(rg.normal(0,1,int(d*SR)),a,b)
def ein(s,d1=.4,d2=.5):return s*env(len(s),d1,d2)
def wellen(p,q,g):s=rausch(q-p+.5,180,2400);tt=np.arange(len(s))/SR;put(ein(s*(.55+.45*np.sin(tt*2.1)**2)),p-.2,g)
def grille(at,g=1.):   # Grillenzirpen
    for j in range(3):k=int(.045*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*4300*tt)*np.sin(np.pi*tt/.045)*.028*g,at+j*.07,1,.5*np.sin(at*3))
def feder(at,g=1.):k=int(.55*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(180*tt+22*np.sin(2*np.pi*13*tt)*np.exp(-tt*5)/6))*np.exp(-tt*6)*.30*g,at)
def grollen(p,q,g=1.):k=int((q-p)*SR);u=np.linspace(0,1,k);put(lp(rg.normal(0,1,k),130)*np.sin(np.pi*u)**.7*2.2*g,p)
def tapp(at,g=1.):k=int(.07*SR);put(lp(rg.normal(0,1,k),700)*np.exp(-np.arange(k)/SR*60)*.5*g,at)
def raschel(at,d=.3,g=1.):k=int(d*SR);u=np.linspace(0,1,k);put(hp(rg.normal(0,1,k),2600)*np.sin(np.pi*u)*(.5+.5*np.sin(2*np.pi*22*u*d))*.09*g,at)
def gong(at,m,g=1.):put(glocke(m,2.),at,1.4*g)
def haus(at,g=1.):wumms(at,1.5*g);put(pauke(1.4,46),at,g);feder(at+.06,.8*g);[tapp(at+.35+.05*j+rg.uniform(0,.03),.35*g) for j in range(14)]
def schlag(at,g=1.):wumms(at,1.5*g);k=int(.35*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),500,7000)*np.exp(-tt*22)*.55*g,at);put(sum(np.sin(2*np.pi*q*tt)*np.exp(-tt*r) for q,r in((210,18),(383,26),(640,34)))*.22*g,at)
def klatsch(at,g=1.):
    for j in range(5):k=int(.09*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),900,4200)*np.exp(-tt*55)*.20*g,at+rg.uniform(0,.018),1,rg.uniform(-.7,.7))
def muenzen(at,m,d,g=1.):
    for _ in range(m):put(glocke(rg.integers(93,106),.35)*.55,at+rg.uniform(0,d),g*rg.uniform(.3,1.),rg.uniform(-.8,.8))
def gurr(at,g=1.):k=int(.75*SR);tt=np.arange(k)/SR;u=tt/tt[-1];ph=2*np.pi*np.cumsum(330+40*np.sin(np.pi*u)+18*np.sin(2*np.pi*24*tt))/SR;put(lp(np.sin(ph)+.4*np.sin(2*ph),1500)*(.55+.45*np.sin(2*np.pi*24*tt))*np.sin(np.pi*u)**.7*.26*g,at)
def klingel(at,g=1.):put(glocke(88,.9),at,1.1*g);put(glocke(84,1.2),at+.24,1.1*g)
def knusper(at,g=1.):
    for j in range(4):k=int(.03*SR);put(hp(rg.normal(0,1,k),1500)*np.exp(-np.arange(k)/SR*110)*.30*g,at+j*.014)
def fall(at,d=.5,g=1.):k=int(d*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(1500*tt-900*tt*tt/d*.8))*env(k,.04,.1)*.07*g,at)
def aus(at):k=int(.8*SR);tt=np.arange(k)/SR;ph=2*np.pi*np.cumsum(420*np.exp(-tt*3.2)+30)/SR;put(lp(np.sign(np.sin(ph))*.5+np.sin(ph),900)*np.exp(-tt*2.5)*.24,at);tapp(at,1.6)
def bumm(at,g=1.):   # tiefer Kino-Einschlag
    k=int(1.5*SR);tt=np.arange(k)/SR;put((np.sin(2*np.pi*(44*tt+30*(1-np.exp(-tt*9))/9))*np.exp(-tt*2.6)+.25*lp(rg.normal(0,1,k),500)*np.exp(-tt*9))*.75*g,at)
def quietsch(at,g=1.):k=int(.09*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(900*tt+2600*tt*tt))*np.sin(np.pi*tt/.09)*.12*g,at)
def wieher(at,d=1.1,g=1.,f0=950):   # Einhorn wiehert: zitternd abfallender Ton
    k=int(d*SR);tt=np.arange(k)/SR;u=tt/d;ph=2*np.pi*np.cumsum(f0*(1.25-.65*u)*(1+.10*np.sin(2*np.pi*(15-5*u)*tt)))/SR;v=sum(np.sin(ph*h)/h**.9 for h in range(1,9));put((bp(v,700,2600)+.5*bp(v,2600,5200))*(.65+.35*np.sin(2*np.pi*(15-5*u)*tt))*np.sin(np.pi*np.minimum(1,u*1.02))**.45*.26*g,at)
def zauber(at,g=1.):[put(harfe(m,1.),at+.045*j,1.1*g,(-1)**j*.4) for j,m in enumerate((76,79,83,86,88,91))]
def hammer(at,g=1.):tapp(at,.9*g);k=int(.12*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*1180*tt)*np.exp(-tt*45)*.09*g,at)
def foehn(p,q,g=1.):k=int((q-p)*SR);tt=np.arange(k)/SR;put((bp(rg.normal(0,1,k),400,3800)*.10+.03*np.sin(2*np.pi*230*tt))*env(k,.12,.15)*g,p)
def flatter(p,q,g=1.):   # Flügelschläge
    x=p
    while x<q:k=int(.10*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),300,1800)*np.sin(np.pi*u)*.16*g,x);x+=.12
wellen(0,DUR,.05)
def feuer(p,q,g=1.):put(ein(rausch(q-p,90,1400)*(.6+.4*np.sin(np.arange(int((q-p)*SR))/SR*2*np.pi*17)),.03,.05),p,g)
def knall(at,g=1.):
    k=int(1.8*SR);u=np.arange(k)/SR;put(np.tanh((lp(rg.normal(0,1,k),2600)*np.exp(-u*3.8)*2.4+np.sin(2*np.pi*(38*u+34*(1-np.exp(-u*8))/8))*np.exp(-u*2.3)*1.5)*1.6)*.85,at,1.1*g);schlag(at,1.4*g);bumm(at,1.3*g);[knusper(at+q,1.*g) for q in(.05,.13,.22)]
def sirene(p,q,g=1.):   # heulender Alarm, ein Heuler je Puls des roten Rahmens
    k=int((q-p)*SR);u=np.arange(k)/SR;w=(u/.56)%1;fr=620+520*np.sin(np.pi*w)**.8;ph=2*np.pi*np.cumsum(fr)/SR;v=sum(np.sin(ph*h)/h**.8 for h in range(1,8));put(np.tanh(bp(v,500,3400)*.9)*env(k,.01,.12)*.26*g,p)
TE=.62;KL=(1.15,1.55,1.95);sirene(0,1.12,.75);sirene(1.12,C['h2']+.45,.26);fall(0,TE,2.4);put(ein(rausch(TE,200,1800),.05,.05),0,.55);knall(TE,.80)
for z in KL:fall(z-.45,.45,1.1);knall(z,.26)
[tapp(.35+.085*q,.6) for q in range(26)];put(ein(rausch(.7,150,1600),.5,.05),C['h2']-.70,.8);fall(C['h2']-.70,.7,2.);knall(C['h2'],1.0);[tapp(C['h2']+.35+rg.uniform(0,.5),.8) for _ in range(12)]
TT=WO('A2','tür');TN=WO('A2','deinem');raschel(TT-.40,.4,1.4);quietsch(TT,1.3);wumms(TT+.20,1.);zauber(TT+.05,1.2);wumms(TT+.62,.8);hammer(TN+.19,1.8);wumms(TN+.20,1.2);feder(TN+.22,.5)
for q,z in enumerate((.02,.30,.52,.72,.86,1.0,1.12,1.24,1.34,1.44)):z+=C['h3'];g_=1. if q<3 else .55;fall(z-.28,.28,.9*g_);wumms(z,1.3*g_);feder(z+.05,.4*g_);q<3 and hammer(z+.35,1.2)
TF=WO('C1','folg');[tapp(C['h4']+.06*k,.7) for k in range(12)];feder(TF-.44,1.);schlag(TF,1.);plopp(TF,760,2.4);klingel(TF+.03,1.1);zauber(TF+.05,1.3);[klatsch(TF+.2+.21*q,.6) for q in range(3)]
[grille(C['h5']+.05+.45*q,.9) for q in range(4)]
for z in(.10,.26,.48,.64,.86,1.02,1.24,1.40):hammer(C['h5']+z,1.7)
TA=WO('C3','steht')-.12;TW=WO('C3','hütte');[quiek(C['h6']+.10+.13*q,2100+250*(q%3),.8) for q in range(6)];quietsch(TA,1.2);wumms(TA+.13,1.);zauber(TA+.1,1.1);wumms(TA+.55,.8);feder(TW,.8);zauber(TW,1.3);[klatsch(TW+.05+.2*q,.7) for q in range(3)]
TG=WO('D1','folg');[wumms(TG+.035*k-.02,.7) for k in range(7)];bumm(TG,1.);klatsch(TG+.4,.7);klatsch(TG+.62,.7);sirene(TG,DUR,.55);put(ein(rausch(.62,150,1600),.4,.05),DUR-.62,.9);fall(DUR-.62,.62,2.4)
fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
g=np.interp(t,[0,DUR],[1.,1.])
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.70*e)[:,None]
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;fo=np.ones(N);k=int(.05*SR);fo[-k:]=np.linspace(1,0,k);frei=1-.45*np.maximum(*[np.interp(t,[z-.08,z-.02,z+.35,z+.5],[0,1,1,0]) for z in(TF,TG)]);m=m*frei[:,None];st_=np.ones(N)
for a,b,v in[(l['start'],l['end'],{'S9':.46,'A1':.44,'B1':.70}[l['id']]) for l in T['lines'] if l['id'] in('S9','A1','B1')]:st_=np.minimum(st_,np.interp(t,[a-.05,a,b,b+.06],[1,v,v,1]))
m=m*lp(st_,12,1)[:,None];m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
