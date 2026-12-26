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
for q in('k2','l1','m1','n1','n2','o1','p1','q1','q2'):zisch(C[q],.8)
# Hook: Schrei, Lichter an, Hütten hüpfen, Vögel weg
bumm(.02,1.1);schlag(.05,.8);becken_=becken(2.);put(becken_,.05,1.6);[pling(.20+.07*q,.35) for q in range(8)];[tapp(.45+.09*q,.7) for q in range(6)];TW=WO('H1','sie');bumm(TW,1.1);schlag(TW,.7);[wumms(TW+.34*q+.33,.45) for q in range(3)];flatter(.4,1.5,1.)
[(tapp(C['k2']+q/2.55+o,1.0),raschel(C['k2']+q/2.55+o,.09,.7)) for q in range(8) for o in(.0,.05,.20,.24)];[klatsch(C['k2']+.12+.13*q,.35) for q in range(5)];TG=WO('H2','geklaut');gong(TG,52,1.2);gong(TG+.02,58,1.1);fall(C['k2']+3.0,.5,.8)
for w in('keiner','verl','die'):q=WO('C1',w);bumm(q,.9);aus(q-.02);put(pauke(1.,44),q,.8)
for q in(.95,1.85,2.75,3.45):plopp(C['l1']+q-.62,620,.9);klatsch(C['l1']+q,.6);pling(C['l1']+q+.03,.75)
TB=WO('T6','wer');fall(TB-.45,.45,1.2);schlag(TB,1.5);bumm(TB,1.2);gong(TB+.02,51,1.2);[tapp(C['m1']+.10+.21*q,.45) for q in range(13)];[put(hp(rausch(.10,1200,5200),1500)*.10*np.hanning(int(.10*SR)),C['m1']+.35+.17*q,1.2) for q in range(14)]
spann(C['m2']+.9,43,.7);wuff(C['m2']+1.58,190,1.7);bumm(C['m2']+1.2,.6)
TA=WO('C2','auf')+.12;quietsch(TA,.9);plopp(TA+.30,260,1.7);[platsch(TA+.6+.35*q,.25) for q in range(3)];feder(WO('C2','iiih'),.8);klatsch(WO('C2','socke'),.8);[raschel(WO('S1b','unsch')+.05+.22*q,.12,1.) for q in range(7)];[(raschel(WO('S1b','eklig')+.10+.096*q,.11,2.0),klatsch(WO('S1b','eklig')+.12+.096*q,.28)) for q in range(7)];platsch(WO('S1b','eklig')+.2,.4)
T0=WO('S2','auf')-.05;schlag(C['n1']+.02,1.1);grollen(C['n1']+.2,T0,.7);motor(C['n1']+.25,T0,70,95,.8);motor(T0,T0+2.3,150,520,1.5);[tapp(T0+q,2.) for q in(.05,.16,.31)];zisch(T0+.70,2.4);zisch(T0+.86,1.4);[quietsch(T0+.75+.1*q,.8) for q in range(3)]
bumm(C['n2']+.02,1.);put(horn(57,1.2),C['n2']+.05,1.);put(horn(64,1.2),C['n2']+.05,.9);becken_=becken(1.6);put(becken_,C['n2'],1.2);wumms(C['n2']+.24,.9)
[(raschel(C['n3']+(q-.05)/1.25+.02,.30,2.2),tapp(C['n3']+(q-.05)/1.25+.02,1.1),quietsch(C['n3']+(q-.05)/1.25+.45,.45)) for q in range(3)];[tapp(C['n3']+.1+.08*q,.30) for q in range(16)];quietsch(C['n3']+.55,.9);quietsch(C['n3']+.72,.9);grille(C['n3']+.3,.9)
TM=WO('S3','vorsicht')-.05;motor(C['o1'],TM+.1,240,520,1.2);riss(TM,1.3);schlag(TM,1.3);bumm(TM+.03,.8);becken_=becken(2.);put(becken_,TM,1.3);[plopp(TM+.35+.12*q,300+40*(q%4),.55) for q in range(11)];put(anstieg(.9),TM-.95,1.2)
# Original-Sound „Huss huss huss“ (vom Nutzer): zwei nahtlose Runden, Tauben picken genau auf die Schläge
hu,hs=sf.read('assets/sfx/huss_solo.wav');hu=hu if hu.ndim==1 else hu.mean(1);assert hs==SR;hu=hu[int(.30*hs):int(2.24*hs)].copy();hu/=np.abs(hu).max();hu[:60]*=np.linspace(0,1,60);hu[-400:]*=np.linspace(1,0,400);HU0=C['o2']+.05
HS=[HU0+b+x for b in(0,.97) for x in(.07,.28,.48)];[knusper(h,.7) for h in HS];flatter(HS[5]+.05,C['p1']+.25,1.6)
[grille(C['p1']+.1+.62*q,.5) for q in range(8)];[plopp(C['p1']+.5+.9*q,300,.5) for q in range(3)];zauber(WO('S4','hängt')-.35,1.1);TH_=WO('S4','haken');bumm(TH_,1.);gong(TH_,59,1.1);gong(TH_+.02,64,1.);put(harfe(83,1.6),TH_+.05,1.4)
[wumms(C['p2']+.18+.475*q,.55) for q in range(6)];zauber(C['p2']+.1,.8);zauber(WO('C5','mama')-.05,.8);put(anstieg(1.0),C['p3']-.75,1.6);grollen(C['p3']-1.0,C['p3']+.35,1.2)
TX=C['p3']+.34;platsch(C['p3']+.10,1.6);klatsch(TX,1.6);wumms(TX,1.3);plopp(TX+.03,190,1.9);wumms(C['p3']+.92,.7);feder(C['p3']+.92,.7);TS=WO('S5','und')-.18;fall(TS-.95,.95,1.);riss(TS,1.7);[(schlag(TS+.10+.09*q,.55-.05*q),wumms(TS+.12+.09*q,.5)) for q in range(5)];[platsch(TS+x,.8) for x in(1.2,1.35,1.5)];schlag(TS,1.5);bumm(TS,1.7);[platsch(TS+q,1.2) for q in(.05,.25,.6,.82,.95,1.05)];[tapp(TS+.3+.09*q,.7) for q in range(9)]
for z,q in((.62,1),(1.55,2),(2.50,3)):plopp(C['q1']+z,360+90*q,1.3);pling(C['q1']+z+.06,.7);zisch(C['q1']+z,.6)
TK=WO('E1','schreib');schlag(TK,.7);[klatsch(TK+.25+.23*q,.5) for q in range(7)];put(anstieg(1.1),C['q1']+2.6,.9);pling(WO('E2','muscheltal'),1.3);[klatsch(C['q2']+.23*q,.8) for q in range(13)]
q=C['q3'];aus(q);[grille(q+x,.5) for x in(.2,.9,1.6,2.6)];spann(q+.2,40,.55);TF=[x['start'] for z in T['lines'] if z['id']=='G1' for x in z['words'] if x['display']=='finde'][0];[tapp(q+.35+.22*k,.35) for k in range(int((TF-q-.4)/.22))];quietsch(TF+.02,.7);bumm(TF,.8);put(pauke(1.3,42),TF+.62,1.1)

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
g=np.interp(t,[0,TG-.05,TG+.05,C['k3']-.05,C['k3'],C['l1']-.05,C['l1'],TB-.10,TB,C['m1'],TA-.3,TA-.2,C['n1'],C['n1']+.1,T0-.05,T0,C['n3']-.02,C['n3'],C['o1']-.05,C['o1'],C['o2']-.05,C['o2'],C['p1']-.05,C['p1'],WO('S4','da')-.2,WO('S4','da'),C['p3']-.02,C['p3']+.05,TS-.9,TS,C['q1']-.05,C['q1'],C['q3']-.05,C['q3']+.05,DUR],[1.,1.,.2,.1,.0,.0,1.,1.,.10,.55,.55,.2,.2,.1,.1,1.15,1.15,.0,.0,.85,.85,.0,.0,.45,.45,.30,.30,.15,.15,.0,.0,1.1,1.1,.05,.05])
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;i_=int(HU0*SR);m[i_:i_+len(hu)]+=.62*hu[:,None];fo=np.ones(N);k=int(.05*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
