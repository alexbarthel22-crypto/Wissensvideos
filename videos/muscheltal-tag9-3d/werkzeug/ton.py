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
for q in('b1','k1','b2','q1','c1','c3','d1','d2','d3','f1','f2','g2','h1','h2'):zisch(C[q],.85)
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
# Hook: Lichter aus, zack zack zack
for j,x in enumerate((.02,.13,.24,.35,.46)):[(schlag(x+d,.55+.08*j),put(glocke(50-3*j,.22),x+d,.9)) for d in(0,.045)]
aus(.48);TA=WO('H1','wo');bumm(TA-.02,1.4);wumms(TA-.02,1.3);feder(.14,.9);bumm(WO('H1','alle')-.02,1.5);schlag(WO('H1','alle')-.02,.8);bumm(WO('H1','hin'),1.2);[grille(x,1.) for x in(2.72,2.95)];put(anstieg(.6),C['b1']-.55,1.2)
for q in range(10):x=WO('A1','zehn')+.04+.135*q if q<9 else WO('A1','leer')-.02;tuer(x,.85 if q<9 else 1.4,-.5 if q%2==0 else .5);pling(x+.05,.40)
[tapp(x,.8) for x in np.arange(C['b1']+.1,C['k1'],.115)]
# Vermissten-Brett: Zettel klatschen an, zwei Taler
q=C['k1'];[(tapp(q+.23+.085*j,1.3),raschel(q+.12+.085*j,.10,.8)) for j in range(10)];[tapp(q+.05+.12*j,.5) for j in range(6)];gong(WO('B1','vermi')-.03,64,.9);zisch(WO('B1','vermi')+.1,1.);x=WO('B1','beide')-.04;[(pling(x+.16*j,1.3),muenzen(x+.16*j,8,.35,1.)) for j in(0,1)];zauber(x+.2,.9)
x=WO('A2','beste')-.03;knarz(x-.42,x-.02,.9);haus(x+.15,.9);pling(x+.12,.8);[grille(C['b2']+1.75+y,1.) for y in(0,.16)]
q=C['b3'];TG=WO('A3','ein')-.02;k=int(.9*SR);put(lp(rg.normal(0,1,k),420)*np.linspace(1,.2,k)*.9,q);[tapp(q+.02+.13*j,.5*(.85**j)) for j in range(6)];[raschel(q+x,.12,.8) for x in(.62,.85,1.1)];zauber(TG,1.5);pling(WO('A3','golden'),1.1);put(chor(62,1.6),TG,.8)
# Gewitter und Señor Smash
q=C['c1'];regen(q,C['c3']-.05,1.);[donner(x,1.15) for x in(q+.02,WO('S1','smash')-.06,WO('S1','motiv')-.03)];put(chor(45,3.),q,1.2);put(glocke(100,.6),WO('S1','smash')+.06,.9)
for z in(.60,1.30,2.0):ball(C['c2']+z,2.);schlag(C['c2']+z,1.1);zisch(C['c2']+z+.18,1.7);C['c2']+z+.25<C['c3'] and wumms(C['c2']+z+.25,1.2)
donner(C['c2']+.60,.7);donner(C['c2']+2.0,.25);x=WO('S2','fünf')-.05;fall(x-.35,.33,1.);haus(x,1.2);jubel(x+.05,1.);[plopp(x+.12+.09*j,420+90*j,1.) for j in range(5)];[klatsch(x+.3+.13*j,.6) for j in range(12)]
# Lana, Schatten, Palast
q=C['d1'];zisch(q+.62,1.5);klatsch(q+.78,2.6);wumms(q+.78,1.1);pling(q+.9,.8);miau(q+1.45,.9);x=WO('V1','er');regen(C['d2'],C['d3'],.8);grollen(C['d2'],C['d3'],1.);bumm(x+.3,.9);put(glocke(100,.5),x+.32,.8);[herz(y,.8) for y in(C['d2']+.2,C['d2']+.85,C['d2']+1.5)]
donner(C['d3']+.02,.8);x=WO('P0','palast');zauber(x-.05,.9);q=C['e1'];knarz(q-.1,q+.8,1.2);[tapp(q+.35+.19*j,.9) for j in range(3)]
q=C['e2'];tapp(q-.10,2.);explosion(q+.02,.55);jubel(q+.03,1.4);[feuerwerk_(q+a_,.7,p) for a_,p in((.05,-.7),(.05,.7),(.6,-.5),(1.,.6))];[klatsch(q+.1+.075*j,.7) for j in range(int((C['f1']-q)/.075))];k=int(1.2*SR);tt=np.arange(k)/SR
[put(bp(sum(np.sin(2*np.pi*np.cumsum(f0*(1+.25*np.sin(np.pi*tt/1.2)))/SR*h)/h for h in range(1,5)),500,3500)*np.sin(np.pi*tt/1.2)*.035,q+.05+d,1,p) for f0,d,p in((420,0,-.6),(510,.06,.5),(600,.12,-.2),(680,.02,.7),(470,.15,.2))]
# Plakat, Sticker, Karpfen
x=WO('F1','entsch')-.05;zisch(x+.05,1.);k=int(.62*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),700,4200)*(.6+.4*np.sin(2*np.pi*34*u))*np.sin(np.pi*u)**.6*.26,x);feder(x+.62,.6);wumms(x+.62,.8)
for w in('samstag','2.','19','eine'):y=WO('F1',w)-.04;wumms(y,1.1);plopp(y,420,1.)
gong(WO('F1','eine')-.04,69,1.1);q=C['f2'];wellen(q,C['g1'],.12);x=WO('F2','fest')-.04;zisch(x-.02,1.2);schlag(x+.10,1.);pling(x+.14,1.3);x=WO('F2','kronen')-.02;platsch(x-.06,1.9);zauber(x+.15,1.4);put(chor(64,1.5),x,.9);x+1.88<C['g1'] and platsch(x+1.88,1.8);x=WO('F2','nur')-.05;pling(x,1.2)
# Geschenk und Code
q=C['g1'];fall(q+.02,.40,1.1);wumms(q+.42,1.6);feder(q+.44,1.);x=WO('G1','dich')-.05;plopp(x,300,1.4);zauber(x,1.5);explosion(x,.25);x=WO('G1','weihnacht')-.10;[put(glocke(79+2*j,.5),x+.028*j+.05,.75) for j in range(11)];jubel(x+.35,.8)
for y in(WO('G1','antippen')+.14,WO('G1','eingeben')-.03,WO('G1','eingeben')+.57):tapp(y,1.4);plopp(y,620,1.2)
pling(WO('G1','muscheltal'),1.2);zisch(WO('G1','ganz')+.15,1.2);[tapp(WO('G1','eingeben')+.05+.035*j,.6) for j in range(10)];muenzen(WO('G1','eingeben')+.60,22,.6,1.);zauber(WO('G1','eingeben')+.60,1.)
# Cappy-Chat und Melone
x=WO('Q1','gesicht')+.12;tapp(x+.03,1.6);plopp(x+.08,560,1.5);pling(x+.16,1.1);x=WO('Q1','geheimer')-.04;zauber(x,1.4);plopp(x,380,1.5);put(chor(66,1.3),x,.8);x=WO('Q1','mmmh')-.02;zisch(x+.05,1.);[knusper(WO('Q1','lecker')-.02+.17*j,1.5) for j in range(4)]
# Deine Hütte plumpst herunter
x=WO('E1','folg')-.04;pling(x,1.4);plopp(x,640,1.4);x=WO('E1','steht')-.04;fall(x-.55,.53,1.3);haus(x,1.5);bumm(x,.9);x=WO('E1','da')-.02;knarz(x-.02,x+.35,.6);jubel(x,1.1);[klatsch(x+.1*j,.55) for j in range(14)];pling(WO('E1','muscheltal'),1.2)
q=C['h2'];[pling(q+.30+.07*j,.40) for j in range(10)];[grille(x,.8) for x in(q+1.7,q+2.1,q+2.6,q+3.1)]

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
KG=[(0,.9),(C['b1']-.05,.9),(C['b1'],1.),(C['c1'],1.),(C['c3']-.05,1.),(C['c3'],1.1),(C['d3'],1.),(C['e1'],.7),(C['e2']-.12,.0),(C['e2']-.02,.0),(C['e2'],1.2),(C['g1'],1.),(C['h2'],1.1),(DUR-.5,.8),(DUR-.02,.5)];g=np.interp(t,*zip(*KG))
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;y=WO('S2','unm');m*=np.interp(t,[y-.6,y-.4,y+.7,y+1.],[1,.45,.45,1])[:,None];fo=np.ones(N);k=int(.012*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
