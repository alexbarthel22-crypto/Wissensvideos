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
def flatter(p,q,g=1.):
    x=p
    while x<q:k=int(.10*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),300,1800)*np.sin(np.pi*u)*.16*g,x);x+=.12
def motor(p,q,f0,f1,g=1.,pa=0.,pb=0.):   # getunter Roller: heulender Elektromotor mit Fehlzündungen
    k=int((q-p)*SR);u=np.linspace(0,1,k);tt=np.arange(k)/SR;ph=2*np.pi*np.cumsum(f0+(f1-f0)*u**.6+6*np.sin(tt*50))/SR;s=(np.sign(np.sin(ph))*.35+np.sin(ph*2)*.5+np.sin(ph*3.01)*.3);s=lp(s,2600)*env(k,.06,.20)*.20*g+bp(rg.normal(0,1,k),200,1500)*.05*g*env(k,.05,.2);put(s,p,1.,pa)
def tucker(p,q,g=1.):   # Cappys Roller schafft es kaum
    x=p
    while x<q:k=int(.055*SR);tt=np.arange(k)/SR;put(lp(np.sign(np.sin(2*np.pi*95*tt)),900)*np.exp(-tt*45)*.35*g,x);x+=.115
def riss(at,g=1.):put(pauke(1.,70),at,g);k=int(.9*SR);u=np.arange(k)/SR;put(bp(rg.normal(0,1,k),300,5000)*np.exp(-u*5)*(.6+.4*np.sign(np.sin(2*np.pi*31*u)))*.6*g,at)
def spann(at,m=45,g=1.):[put(strings(m+q,1.6)*.8,at,g) for q in(0,1,6)]
def ruelps(at,g=1.):k=int(.5*SR);tt=np.arange(k)/SR;put(lp(np.sign(np.sin(2*np.pi*(78+14*np.sin(tt*19))*tt)),700)*env(k,.04,.15)*.35*g,at)
wellen(0,DUR,.04)
def sirene(p,q,g=1.,f0=520,f1=1020,takt=1.1):   # auf- und abheulende Alarmsirene mit Gleichklang-Oktave
    k=int((q-p)*SR);tt=np.arange(k)/SR;u=(tt%takt)/takt;fr=f0+(f1-f0)*np.where(u<.62,(u/.62)**.7,((1-u)/.38)**.8);ph=2*np.pi*np.cumsum(fr)/SR;x=np.tanh((np.sin(ph)+.45*np.sin(2*ph)+.3*np.sin(3*ph)+.3*np.sin(ph*1.006))*1.4);put(bp(x,350,4200)*env(k,.01,.25)*.17*g,p)
def hupe(at,g=1.):k=int(.42*SR);tt=np.arange(k)/SR;put(bp(sum(np.sign(np.sin(2*np.pi*q*tt)) for q in(196,247,294)),180,2600)*env(k,.01,.05)*.085*g,at)
def shake(p,q,g=1.):
    x=p
    while x<q:raschel(x,.055,1.7*g);x+=.105
def trommel(p,q,g=1.):
    x=p
    while x<q:raschel(x,.10,1.1*g);tapp(x+.03,.35*g);x+=.13
for q in('b1','c1','d1','e1','e2','f1','g1','h1','h2','i1','i2'):zisch(C[q],.85)
w1=lambda l,k:[x['start'] for z in T['lines'] if z['id']==l for x in z['words']][k]
# Hook: Aufprall auf dem Knopf, Sirene, Lampen, Menschenwelle
schlag(.0,1.5);bumm(.0,1.6);plopp(.02,150,1.6);sirene(.10,C['a2']+.1,1.25);sirene(C['a2']+.1,C['a3'],.85);sirene(C['a3'],C['b1']-.05,.30);T2=w1('H1',1);bumm(T2,1.3);schlag(T2,.9);[hupe(T2+.10+.5*q,.8) for q in range(2)];[wumms(.38+.13*q,.35) for q in range(4)]
[tapp(C['a2']+.075*q,.55+.25*np.sin(q)) for q in range(int((C['b1']-C['a2'])/.075))];TA=WO('H2','ausser');bumm(TA,1.2);[(plopp(TA-.35+.11*q,260+60*(q%5),.6),tapp(TA-.3+.11*q,.9)) for q in range(12)];hupe(C['a2']+.35,.8);hupe(C['a2']+2.1,.8);feder(WO('C1','nick'),.8)
b1=C['b1'];[platsch(b1+x+.98,1.3) for x in(.35,1.35,WO('T7','ausge')-b1-.25)];[platsch(b1+x,.7) for x in(.25,1.9)];[quiek(b1+x,1700,1.1) for x in(.4,.55,2.4,2.55)];zisch(b1+1.6,1.3);zisch(b1+2.,1.3);[klatsch(b1+.22*q,.45) for q in range(15)]
def zack(t,g=1.):schlag(t,1.0*g);bumm(t,.9*g);zauber(t+.02,1.1*g);put(becken(1.4),t,.9*g)
zack(WO('W1','zack'));shake(WO('W1','zack')+.15,C['c2'],1.);[klatsch(WO('W1','erf')+.12*q,.6) for q in range(5)];k=int(.55*SR);put(bp(rg.normal(0,1,k),900,3800)*np.linspace(.3,1,k)*.10,C['c2']+.35);put(glocke(91,.7),C['c2']+.92,1.3);shake(WO('C2','gesch')-.1,C['d1']-.05,1.1)
TZ=WO('W2','zack');zack(TZ);[plopp(TZ+.02+.07*q,330+34*q,1.) for q in range(11)];feder(TZ+.95,.6);feder(TZ+1.5,.5)
TF=WO('E1','folgen');[tapp(C['e1']+.11*q,.6) for q in range(int((TF-.45-C['e1'])/.11))];klatsch(TF,1.3);pling(TF+.03,1.5);[grille(C['e2']+x,1.4) for x in(.0,.35)];put(harfe(74,1.2),C['e2']+.05,1.);T_1=C['e3']+.16;T_2=WO('E1','deine')-.12;fall(T_1-.2,.4,1.);haus(T_1+.24,1.05);haus(T_2+.24,1.15);pling(T_2+.6,1.1)
TA=WO('A1','alle');[(platsch(TA-.30+.78*q+.10*j,.45),zisch(TA-.1+.78*q+.10*j,.3),klatsch(TA+.48+.78*q+.10*j,.5)) for q in range(4) for j in range(0,6,2)];pling(WO('A1','zählt')+.1,1.)
q=C['f2'];TK=WO('A2','kosm');put(chor(57,3.6),q+.2,1.3);put(chor(64,3.2),q+.6,1.2);platsch(TK-.45,1.3);bumm(TK,1.);[put(harfe(m,1.8),TK-.2+.13*j,1.1,(-1)**j*.5) for j,m in enumerate((69,76,81,83,88,93,95,100))];platsch(C['g1']-.35,.7)
TL=WO('P1','leer');gong(TL,45,1.4);[tapp(TL+.55+.055*j,.5) for j in range(14)];put(horn(60,.5),WO('P1','gesucht'),1.2);put(horn(67,1.),WO('P1','gesucht')+.28,1.2);TB=WO('P1','bürger')-.12;TE=w1('P1',9)-.35;[(flatter(x-.05,x+.2,1.),wumms(x+.22,1.1)) for x in(TB,TE)]
feder(C['g2']+.02,1.);pling(WO('C5','was')+.05,1.);F_=WO('P1b','fast');aus(F_);put(glocke(70,1.),F_+.15,1.6);quietsch(F_+.05,.8)
TP=WO('P2','palast-fest');gong(WO('P2','wann'),57,1.);[(fall(TP-.45+.21*j,.35,.5),bumm(TP-.05+.21*j,.42),put(hp(rausch(.7,1500,7000),2500)*np.exp(-np.arange(int(.7*SR))/SR*6)*.20,TP+.21*j,1,(-1)**j*.5)) for j in range(6)]
TS=WO('P2','seltenen')-.45;platsch(TS+.1,1.8);bumm(TS+.1,.9);zauber(TS+.5,1.3);platsch(TS+1.4,1.5)
TA=WO('P3','ausge');trommel(C['h2']+.02,TA,1.2);put(anstieg(.6),TA-.6,1.1);zack(TA,.85);klingel(TA+.35,1.1);[klatsch(WO('P3','unter')+.15*q,.55) for q in range(10)]
i1=C['i1'];TL=WO('B1','leucht');[raschel(i1+.45+.085*q,.05,1.5) for q in range(int((TL+.4-i1-.45)/.085))];bumm(TL,.9);pling(TL+.05,1.2);TS=WO('B1','schreib');[(klatsch(TS+.13+.15*q,.9),tapp(TS+.13+.15*q,1.)) for q in range(6)]
zauber(C['i2']+.02,1.3);put(anstieg(.5),C['i2']-.2,.8);bumm(C['i2']+.42,1.);pling(WO('B2','muscheltal'),1.4);[klatsch(C['i2']+.21*q,.8) for q in range(int((C['j1']-C['i2'])/.21))]
q=C['j1'];aus(q);[grille(q+x,.9) for x in(.3,1.0,1.7)];[tapp(q+.12+.2*k,.5) for k in range(5)];spann(q+1.3,45,.6);put(anstieg(.7),DUR-.75,1.6);fall(DUR-.36,.34,1.2)

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
KG=[(0,1.),(C['a3']-.05,1.),(C['a3'],.25),(C['b1']-.05,.25),(C['b1'],1.05),(C['e2']-.03,.95),(C['e2'],.12),(C['e3']-.03,.12),(C['e3']+.35,1.05),(C['f2']-.05,1.),(C['f2'],.22),(C['g1']-.05,.22),(C['g1'],.6),(WO('P1','leer')-.03,.6),(WO('P1','leer'),.0),(WO('P1','gesucht')-.03,.0),(WO('P1','gesucht')+.3,.8),(C['g2']-.05,.8),(C['g2'],.7),(F_-.04,.7),(F_,.0),(C['h1']-.05,.0),(C['h1'],1.1),(C['j1']-.05,1.1),(C['j1']+.05,.05),(DUR,.05)];g=np.interp(t,*zip(*KG))
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;fo=np.ones(N);k=int(.012*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
