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
for q in('m2','l1','l2','l3','w1','w2','z1','z2','d1','c2','k1','n1','n2'):zisch(C[q],.75)
def rumpel(p,q,g=1.):   # Kugeln prasseln in der Glaskugel
    x=p
    while x<q:tapp(x,.55*g*rg.uniform(.6,1.2));plopp(x+.02,rg.uniform(600,1150),.22*g);x+=.052
def herz(at,g=1.):put(pauke(.9,46)[:int(.35*SR)],at,1.5*g);put(pauke(.7,40)[:int(.35*SR)],at+.24,1.2*g)
def explosion(at,g=1.):bumm(at,1.7*g);bumm(at+.09,1.2*g);schlag(at,1.5*g);k=int(2.6*SR);u=np.arange(k)/SR;put((lp(rg.normal(0,1,k),900)*np.exp(-u*1.5)*.85+bp(rg.normal(0,1,k),900,5000)*np.exp(-u*4.5)*.45)*g,at);[tapp(at+.5+.09*j+.05*rg.random(),1.1*g) for j in range(12)]
def jubel(t,g=1.):schlag(t,.9*g);bumm(t,1.1*g);zauber(t,1.4*g);put(becken(2.),t,1.*g);put(horn(60,.22),t,1.2*g);put(horn(64,.22),t+.17,1.2*g);put(horn(67,.22),t+.34,1.2*g);put(horn(72,1.),t+.51,1.3*g);[klatsch(t+.1+.13*j,.6*g) for j in range(12)]
def feuerwerk_(at,g=1.,p=0.):bumm(at,.5*g);put(hp(rausch(.8,1500,7000),2500)*np.exp(-np.arange(int(.8*SR))/SR*5)*.24*g,at+.03,1,p)
def ball(at,g=1.):k=int(.10*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(330*tt+16*(1-np.exp(-tt*60))))*np.exp(-tt*42)*.85*g+bp(rg.normal(0,1,k),900,4500)*np.exp(-tt*75)*.55*g,at)
def donner(at,g=1.):schlag(at,.7*g);bumm(at+.03,1.5*g);k=int(2.2*SR);u=np.arange(k)/SR;put(lp(rg.normal(0,1,k),240)*np.exp(-u*1.7)*(.7+.3*np.sin(u*19))*2.*g,at+.05);put(hp(rg.normal(0,1,int(.25*SR)),1800)*np.exp(-np.arange(int(.25*SR))/SR*16)*.45*g,at)
def tuer(at,g=1.,p=0.):wumms(at,.9*g);tapp(at+.02,1.5*g);k=int(.22*SR);tt=np.arange(k)/SR;put(bp(np.sign(np.sin(2*np.pi*(150+260*tt)*tt)),300,2600)*np.exp(-tt*12)*.16*g,at,1,p)
def knarz(p,q,g=1.):k=int((q-p)*SR);u=np.linspace(0,1,k);fr=62+55*np.sin(np.pi*u)+14*np.sin(u*31);put(bp(np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*(.5+.5*np.sin(u*47)**2),350,2800)*np.sin(np.pi*u)**.5*.30*g,p)
def regen(p,q,g=1.):put(ein(rausch(q-p,1200,9000),.2,.3)*.05*g,p)
def wind(p,q,g=1.):k=int((q-p)*SR);tt=np.arange(k)/SR;put((bp(rg.normal(0,1,k),250,1400)*(.6+.4*np.sin(tt*2.7))+.4*bp(rg.normal(0,1,k),1400,3200)*(.5+.5*np.sin(tt*1.9+1)))*env(k,.12,.25)*.11*g,p)
def flamme(at,g=1.):k=int(.6*SR);u=np.linspace(0,1,k);put((lp(rg.normal(0,1,k),500)*1.4+bp(rg.normal(0,1,k),600,2600)*.4)*np.sin(np.pi*u**.5)*.30*g,at)
# Hook: Ruck, Laterne schießt hoch, Pfoten strampeln
schlag(.0,1.0);bumm(.0,1.5);feder(.10,1.1);wind(.05,C['m1'],1.3);[quietsch(x,.7) for x in np.arange(.35,3.,.21)];knarz(.05,.7,1.);bumm(WO('H1','meine')-.03,1.1);bumm(WO('H1','mit')-.03,1.5);put(anstieg(.5),C['m1']-.45,1.)
# hoch über der Insel, deine Hütte
wind(C['m1'],C['m2'],.8);zauber(WO('M1','das')-.05,1.3);put(chor(66,2.4),WO('M1','das'),.9);pling(WO('M1','kostenlos'),1.);x=WO('M1','eigene')-.05;knarz(x-.02,x+.35,.7);pling(x+.05,1.2);jubel(x+.02,.7)
# Laternenfest
x=WO('L1','laternen')-.04;gong(x,66,1.);jubel(x,1.);put(chor(66,3.),x,1.);[flamme(C['l1']+.2+.22*j,.5) for j in range(7)];x=C['l2'];[raschel(x+.12+.12*j,.08,1.3) for j in range(8)];x=WO('L1','fliegen')-.05;flamme(x-.1,1.4);zauber(x,1.3);wind(x,C['l3']+.3,.7);x=WO('L1','nur')-.04;gong(x,69,1.);bumm(x,.8);[put(harfe(m,1.6),C['l3']+.1+.16*j,1.,(-1)**j*.5) for j,m in enumerate((78,81,85,88,90,93,97))]
# Wunschzettel, Kursänderung
wind(C['w1'],C['z1'],.7);x=WO('W1','dass')-.24;raschel(x,.35,2.2);feder(x+.10,.7);pling(WO('W1','alle'),1.2);[plopp(C['w2']+.12+.18*j,330-30*j,.9) for j in range(3)];x=WO('W1','fliegt')-.08;zisch(x+.1,1.5);wind(x,C['z1'],1.6);knarz(x,x+.6,.8)
# zehn springen ans Seil
wind(C['z1'],C['f1'],.7);AN=[.02,.22,WO('Z1','du')-.02,WO('Z1','du')+.17,WO('Z1','auch')+.08,WO('Z1','und')-.05,WO('Z1','und')+.12,WO('Z1','und')+.28,WO('Z1','und')+.44,WO('Z1','und')+.60]
for j,y in enumerate(AN):zisch(C['z1']*0+max(C['z1'],y if y>5 else C['z1']+y)+.02,.5);wumms((y if y>5 else C['z1']+y),1.);plopp((y if y>5 else C['z1']+y)+.05,360+45*j,1.3)
x=WO('Z1','zehn')-.03;bumm(x,1.4);feder(x+.05,.9);knarz(C['z2']+.3,C['d1']+.8,1.2);knarz(C['d1']+1.2,C['d1']+2.2,.8);x=WO('D1','döner')-.03;plopp(x,240,1.6);bumm(x,.8);[tapp(C['f1']-.62+.055*j,1.) for j in range(9)];aus(C['f1']-.42)
# Absturz und Landung
x=C['f1'];fall(x,1.35,2.6);wind(x,C['f2']+.05,2.2);[quietsch(x+.12*j,.6) for j in range(10)];x=C['f2']+.10;explosion(x,.75);[raschel(x+.05*j,.3,1.6) for j in range(6)];feder(x+.12,1.);x=WO('F2','pünktlich')-.10;[plopp(x-.16+.09*j,380+70*j,1.3) for j in range(6)];jubel(x+.05,.9)
# Silvester-Party mit Muschel-Raketen
q=C['s1'];jubel(q+.03,1.4)
for d,p in((.02,-.6),(.30,.6),(.62,0),(1.15,-.6),(1.5,.6),(2.0,-.2)):feuerwerk_(q+d,1.1,p);raschel(q+d+.35,.5,1.8)
for d,p in((.02,-.6),(.30,.6),(.62,0),(1.15,-.6),(1.5,.6),(2.0,-.2),(2.45,.6),(2.7,-.6),(3.1,.2),(3.5,-.6)):feuerwerk_(C['s2']+d,.9,p);raschel(C['s2']+d+.35,.5,1.4)
[klatsch(q+.1+.085*j,.6) for j in range(int((C['c1']-q)/.085))];gong(WO('S1','vom')-.03,69,1.);y=[x['start'] for z_ in T['lines'] if z_['id']=='S1' for x in z_['words'] if x['display'].startswith('12')][-1];gong(y,74,1.);[put(glocke(62,1.2),y+.02,.8)]
# Code am Himmel, eintippen
x=WO('C1','das')-.06;explosion(x,.55);[feuerwerk_(x+.09*j,.55,(-1)**j*.6) for j in range(7)];zauber(x+.25,1.5);jubel(x+.45,.8);[feuerwerk_(C['c1']+y_,.9,p) for y_,p in((.75,-.5),(.95,.5))]
for y in(WO('C1','antippen')+.14,WO('C1','eingeben')-.03,WO('C1','einlösen')+.12):tapp(y,1.4);plopp(y,620,1.2)
pling(WO('C1','muscheltal'),1.2);zisch(WO('C1','ganz')+.15,1.2);[tapp(WO('C1','eingeben')+.05+.04*j,.6) for j in range(12)];muenzen(WO('C1','einlösen')+.15,26,.6,1.1);zauber(WO('C1','einlösen')+.15,1.)
# Glückskeks: fällt, zittert, bricht, knuspert
x=WO('K1','glücks')-.06;fall(x-.45,.43,1.4);haus(x,1.);gong(x+.02,72,1.2);y=WO('K1','drin')-.02;[tapp(y-.34+.045*j,.7) for j in range(7)];[knusper(y+.03*j,2.) for j in range(3)];schlag(y,.8);zauber(y+.05,1.7);put(chor(69,1.6),y+.05,1.1);muenzen(y+.1,14,.6,1.);raschel(y+.08,.35,1.8);y=WO('K1','mmmh')-.02;zisch(y-.2,1.);[knusper(y+.05+.17*j,1.8) for j in range(4)]
# Nachbarn
x=WO('N1','nachbar')-.05;plopp(x,420,1.5);pling(x+.05,1.);x=WO('N1','markier')-.04;pling(x,1.3);[plopp(x+.12*j,480+80*j,.9) for j in range(4)];x=WO('N1','folgt')-.04;plopp(x,640,1.4);pling(x+.05,1.3);x=WO('N1','stehen')-.04;fall(x-.55,.53,1.4);haus(x,1.5);bumm(x,.9);knarz(x+.18,x+.5,.7);jubel(x+.15,1.1);[klatsch(x+.2+.1*j,.55) for j in range(9)]
# neue Laterne ... und los
q=C['e1'];[grille(x,.8) for x in(q+.3,q+.8,q+1.4,q+1.9)];flamme(q+.2,.8);[put(harfe(m,1.4),q+.1+.24*j,.7,(-1)**j*.4) for j,m in enumerate((86,81,78,74,79,76,73,69))];[tapp(DUR-.62+.07*j,.9) for j in range(8)];knarz(DUR-.6,DUR-.02,1.4);put(anstieg(.55),DUR-.55,1.4)

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
KG=[(0,1.1),(C['m1']-.05,1.1),(C['m1'],.9),(C['l1'],1.05),(C['w1'],.9),(C['z1'],1.05),(C['d1'],.75),(C['f1']-.42,.0),(C['f1'],1.),(C['f2'],.6),(C['s1'],1.2),(C['c1'],1.),(C['n1'],1.05),(C['e1'],.85),(DUR-.7,.7),(DUR-.02,1.)];g=np.interp(t,*zip(*KG))
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
lei=np.interp(t,[C['s1']-.05,C['s1']+.12,C['c1']-.25,C['c1']-.05],[1,.36,.36,1])[:,None];fx=fx*lei;mu=mu*(.45+.55*lei)   # Silvester-Datum gut verständlich
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;fo=np.ones(N);k=int(.012*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
