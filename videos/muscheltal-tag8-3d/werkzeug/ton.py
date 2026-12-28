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
w1=lambda l,k:[x['start'] for z in T['lines'] if z['id']==l for x in z['words']][k]
ENDE=lambda l:[x['end'] for z in T['lines'] if z['id']==l for x in z['words']][-1]
for q in('b1','b5','c1','c4','d2','d3','e1','e2','e3','f1','f2'):zisch(C[q],.85)
def rumpel(p,q,g=1.):   # Kugeln prasseln in der Glaskugel
    x=p
    while x<q:tapp(x,.55*g*rg.uniform(.6,1.2));plopp(x+.02,rg.uniform(600,1150),.22*g);x+=.052
def herz(at,g=1.):put(pauke(.9,46)[:int(.35*SR)],at,1.5*g);put(pauke(.7,40)[:int(.35*SR)],at+.24,1.2*g)
def explosion(at,g=1.):bumm(at,1.7*g);bumm(at+.09,1.2*g);schlag(at,1.5*g);k=int(2.6*SR);u=np.arange(k)/SR;put((lp(rg.normal(0,1,k),900)*np.exp(-u*1.5)*.85+bp(rg.normal(0,1,k),900,5000)*np.exp(-u*4.5)*.45)*g,at);[tapp(at+.5+.09*j+.05*rg.random(),1.1*g) for j in range(12)]
# Hook
gong(.0,45,1.3);bumm(.0,1.5);schlag(.0,1.1);put(chor(57,2.9),.0,1.2);put(chor(64,2.8),.05,1.1);put(horn(60,.35),.02,1.2);put(horn(67,.9),.40,1.2);[klatsch(.25+.16*q,.6) for q in range(9)];TG=1.34;zisch(TG-.05,1.6);fall(TG+.25,1.2,1.2);put(anstieg(1.1),C['a2']-1.1,1.6)
q=C['a2'];explosion(q,1.);TM=WO('H2','heute')-.45;grollen(TM,TM+1.,1.4);[tapp(TM+.08*j,.8) for j in range(11)];bumm(TM+.85,1.2);put(horn(60,.4),TM+.5,1.1);put(horn(65,.4),TM+.72,1.1);put(horn(69,1.2),TM+.94,1.2);zauber(TM+.95,1.2);rumpel(TM+.8,C['a3'],.7)
q=C['a3'];aus(q);quietsch(WO('C1','knopf')-.1,.8);plopp(WO('C1','knopf'),300,1.1);put(glocke(93,.3),WO('C1','knopf')+.05,.9)
q=C['i1'];put(chor(60,1.9),q,.9);put(horn(67,.8),q+.05,.8);zauber(q+.1,1.);wellen(q,C['i2'],.10);TI=WO('I1','eigene')-.02;fall(TI-.5,.45,1.);haus(TI,1.3);zauber(TI+.15,1.);[klatsch(TI+.15+.15*j,.6) for j in range(6)];zisch(C['i2'],.7)
TH=WO('L1','hebel');TK=WO('L1','krone');rumpel(C['b1'],TH,.55);zauber(TK,1.2);pling(TK,1.);k=int(.35*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),300,2600)*np.sign(np.sin(2*np.pi*38*tt))*.22,TH+.02);wumms(TH+.36,1.5);rumpel(TH+.36,C['b2'],1.2);put(anstieg(.7),C['b2']-.7,1.)
# Spannung: Licht aus, Herzschlag, rollende Kugel
q=C['b2'];aus(q);[herz(x,.85+.10*j) for j,x in enumerate(np.arange(q+.15,C['b4']+.30,.62))];TE=WO('L2','eins');k=int((TE+.1-q)*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),180,1100)*(.55+.45*np.sin(2*np.pi*np.cumsum(11-7*u)/SR))*env(k,.2,.15)*.30,q+.05);spann(q+.1,41,.55);spann(q+1.6,43,.7);spann(C['b3'],45,.8);tapp(TE+.02,1.2);[put(glocke(96,.10),TE+.12+.13*j,.35*(.8**j)) for j in range(6)]
TS=WO('L3','sofie');q=C['b4'];fall(q+.34,.40,.8);klatsch(q+.76,1.2);wumms(q+.76,1.3);put(anstieg(.45),TS-.45,1.)
def jubel(t,g=1.):schlag(t,.9*g);bumm(t,1.1*g);zauber(t,1.4*g);put(becken(2.),t,1.*g);put(horn(60,.22),t,1.2*g);put(horn(64,.22),t+.17,1.2*g);put(horn(67,.22),t+.34,1.2*g);put(horn(72,1.),t+.51,1.3*g);[klatsch(t+.1+.13*j,.6*g) for j in range(12)]
jubel(TS-.04);fall(TS+.35,.25,.6);pling(TS+.62,1.4);[klatsch(C['b5']+.17*j,.5) for j in range(int((C['c1']-C['b5'])/.17))];pling(WO('L4','eine')+.05,1.);klingel(WO('L4','bitte'),1.)
# Maschine klemmt
TK=WO('P1','klemmt')-.12;rumpel(C['c1'],TK,.9);k=int(.8*SR);tt=np.arange(k)/SR;put(bp(np.sign(np.sin(2*np.pi*(92-30*tt)*tt)),200,2400)*np.exp(-tt*1.6)*.5,TK);[put(glocke(rg.integers(88,100),.18),TK+.1+.09*j,.8) for j in range(9)];[tapp(TK+.06*j,1.1) for j in range(24)];k=int(1.6*SR);put(hp(rg.normal(0,1,k),3000)*env(k,.05,.6)*.10,TK+.05)
TT=WO('C3','das')+.34;zisch(TT-.12,1.2);schlag(TT+.08,1.6);bumm(TT+.08,1.6);put(glocke(50,1.2),TT+.09,1.4)
q=C['c3'];TX=WO('P2','lucia')-.05;fall(q,TX-q,1.);k=int((TX-q)*SR);put(hp(rg.normal(0,1,k),900)*np.linspace(.4,1,k)*.22,q);jubel(TX,1.1);bumm(TX,1.4)
def feuerwerk_(at,g=1.,p=0.):bumm(at,.5*g);put(hp(rausch(.8,1500,7000),2500)*np.exp(-np.arange(int(.8*SR))/SR*5)*.24*g,at+.03,1,p)
[feuerwerk_(TX+a,1.1,p) for a,p in((.1,-.6),(.35,.6),(.6,-.5),(.85,.5))];TF=WO('P3','palast-f')-.05;[tapp(x,.9) for x in np.arange(C['c4'],TF,.10)];gong(TF,64,1.3);[feuerwerk_(TF+a,.8,p) for a,p in((-.05,-.6),(.18,.6),(.5,-.2),(.9,.5),(1.3,-.6),(1.7,.3),(2.2,-.4))];klingel(WO('P3','melde'),1.)
# Palm Court
q=C['d1'];TP=WO('T1','tennis')-.10;[(wumms(q+.42+(TP+.2-q)*j/26,.42),tapp(q+.42+(TP+.2-q)*j/26,.9)) for j in range(26)];zisch(q+.1,1.);feder(TP+.30,1.);jubel(TP+.35,.7);[put(glocke(84+j*3,.4),TP+.35+.07*j,.7) for j in range(4)]
def ball(at,g=1.):k=int(.10*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(330*tt+16*(1-np.exp(-tt*60))))*np.exp(-tt*42)*.85*g+bp(rg.normal(0,1,k),900,4500)*np.exp(-tt*75)*.55*g,at)
zisch(C['d2']+.80,1.);ball(C['d2']+.98,1.5);[(ball(C['d3']+s,1.4),tapp(C['d3']+s+.3,.6)) for s in(.42,1.20,1.98) if C['d3']+s<C['d4']];TR=WO('T2','rekord')-.05;pling(TR,1.4);[klatsch(TR+.13*j,.6) for j in range(6)]
# Flutlicht aus, Señor Smash
q=C['d4'];[(schlag(q+a,.55),aus(q+a) if a>.9 else put(glocke(38,.5),q+a,.8)) for a in(.18,.42,.68,.94)];[grille(q+x,.9) for x in(1.15,1.6,2.1)];spann(q+1.,38,.8);TSS=WO('T3','smash')-.05;TJ=WO('T3','seit')-.05;TU=WO('T3','unge')-.42;[bumm(x,.85) for x in(C['d5']+.05,C['d5']+.5,TSS)];put(chor(45,5.),C['d5'],1.3);put(chor(46,2.2),TJ+.4,1.);put(glocke(100,.6),TSS+.14,1.);put(glocke(100,.6),TJ+1.02,.9);[herz(x,.8) for x in np.arange(TJ+.2,TU-.4,.62)];ball(TU-.62,.5);put(anstieg(.6),TU-.6,1.4);ball(TU,2.4);schlag(TU,1.6);bumm(TU,1.7);zisch(TU+.03,1.8);riss(C['d6']-.12,1.)
q=C['d6'];k=int(1.7*SR);put(hp(rg.normal(0,1,k),2600)*np.exp(-np.arange(k)/SR*1.3)*.13,q);[tapp(q+.2+.31*j,.35) for j in range(5)];q=C['d7'];[schlag(q+.10+.05*j,.5) for j in range(4)];[ball(q+x,g_) for x,g_ in((.62,1.2),(1.02,.8),(1.27,.5))];k=int(1.3*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),150,900)*(1-u)*.14,q+1.27);[put(harfe(m,1.6),q+1.+.16*j,.7) for j,m in enumerate((69,72,76,80))]
[klatsch(C['e1']+.21*j,.8) for j in range(9)];[put(glocke(m,.5),C['e2']+.2+.12*j,.9) for j,m in enumerate((88,91,95))];[(wuff(C['e3']+x,f0,1.),raschel(C['e3']+x,.1,1.)) for x,f0 in((.12,470),(.5,560),(.8,430),(1.1,620),(1.5,520))];[quiek(C['e3']+x,1500,.8) for x in(.35,1.25)]
TN=WO('E1','neben')-.05;TZ=WO('E1','ziehen')+.27;feder(C['f1']+.3,.8);zauber(TN,1.1);fall(TZ-.5,.45,1.);haus(TZ,1.4);jubel(TZ+.05,.8);pling(WO('E1','markier'),1.4);[tapp(C['f2']+.075*j,.7) for j in range(int((C['f3']-C['f2'])/.075))];[klatsch(C['f2']+.2*j,.7) for j in range(12)];pling(WO('E2','muscheltal'),1.5)
q=C['f3'];feder(q+.05,.6);TLK=q+1.02;fall(TLK,.6,.6);zauber(TLK,1.3);zisch(TLK+.05,1.2);[tapp(TLK+.22+.09*j,.8) for j in range(8)];[klatsch(q+.16*j,.45) for j in range(int((DUR-q)/.16))];put(anstieg(1.3),DUR-1.3,1.9);put(chor(57,1.4),DUR-1.4,1.1);[tapp(DUR-.6+.075*j,.5+.12*j) for j in range(8)]   # Anlauf direkt in die Hook

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
KG=[(0,.85),(C['a2']-.05,.85),(C['a2'],1.05),(C['a3']-.05,1.05),(C['a3'],.12),(C['i1']-.05,.12),(C['i1'],1.05),(C['b2']-.05,1.05),(C['b2'],.0),(TS-.05,.0),(TS,1.2),(TK-.05,1.),(TK,.10),(C['c3'],.10),(TX-.05,.10),(TX,1.2),(C['d4'],1.1),(C['d4']+.95,.0),(C['e1']-.05,.0),(C['e1']+.05,1.1),(C['f3'],1.1),(DUR-.02,.95)];g=np.interp(t,*zip(*KG))
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;fo=np.ones(N);k=int(.012*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
