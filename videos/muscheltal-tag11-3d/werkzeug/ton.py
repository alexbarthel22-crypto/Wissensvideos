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
for q in('d2','u1','g1','k1','n3','c1','r1','f1','f2'):zisch(C[q],.7)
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
def pfeif(p,q,g=1.):   # Luftballon-Mond pfeift davon
    k=int((q-p)*SR);tt=np.arange(k)/SR;u=tt/tt[-1];fr=(900-420*u)*(1+.16*np.sin(2*np.pi*4.3*tt)+.06*np.sin(2*np.pi*27*tt));ph=2*np.pi*np.cumsum(fr)/SR;x=np.sign(np.sin(ph))*.35+np.sin(ph)*.6;put((bp(x,500,4200)*.20+bp(rg.normal(0,1,k),900,6000)*.10)*env(k,.02,.10)*g,p,1,.2)
def loeffel(p,q,g=1.):
    x=p
    while x<q:put(glocke(100+rg.integers(0,3),.25)*.35,x,g,.3);x+=.30
def grillen(p,q,g=.6):[grille(x,g) for x in np.arange(p,q,.62)]
# Hook: Tennisball trifft den Mond
ball(.0,1.3);x=.20;schlag(x,.9);bumm(x,1.1);pling(x+.02,.6);pfeif(.24,1.70,.9);platsch(1.72,1.8);platsch(1.90,.7);grillen(2.1,C['b1'])
# Gewitter, Señor Smash
donner(C['b1']+.03,1.);donner(WO('S1','smash')-.05,1.1);donner(WO('S1','smash')+.37,.6);[tapp(WO('S2','ups')+.02+.09*j,.6) for j in range(4)];quietsch(WO('S2','ups')-.02,.8)
# Erfolg im Tee
x=WO('E1','oh')-.02;fall(x-.32,.30,1.2);platsch(x,1.);plopp(x+.02,300,1.6);zauber(WO('E1','erfolg')-.12,1.4);x=WO('E1','silvester')-.04;jubel(x,1.1);[feuerwerk_(C['d2']+q,.7,p) for q,p in((.12,-.6),(.47,.6),(1.5,-.6),(2.3,.6),(3.1,-.4))];x=WO('E1','heute')-.04;gong(x,74,1.2);bumm(x,.8);pling(WO('E1','muscheltal'),1.2);pling(WO('E1','reicht'),1.)
# Uhr geht in Rente
TM=WO('U1','mitternacht')-.05;y=C['u1']+.02
while y<TM:hammer(y,.7);y+=.13
aus(TM);feder(TM+.05,.8);grillen(TM+.3,TM+1.);TG=w1('U1',4)+.95;plopp(TG-1.0,520,1.2);plopp(TG-.85,320,1.2);y=TG
while y<C['g1']:quietsch(y,.45);tapp(y,1.);y+=.35
# Günther
gurr(C['g1']+.03,1.1);x=WO('G1','mond')-.10;flatter(x,x+.24,2.);raschel(x,.3,2.2);zauber(x+.12,1.);muenzen(x+.1,6,.3,.6);x=WO('G2','käse')-.04;bumm(x,1.1);quietsch(x,1.);gurr(WO('G3','gebraucht')-.05,.9);grillen(WO('G3','gebraucht')+.4,C['v1'],.8)
# Sofa rollt an
x=C['v1'];grollen(x,x+.65,1.3);knarz(x,x+.6,.8);wumms(x+.62,1.3);quietsch(x+.55,1.2);jubel(x+.62,.7);x=WO('V1','sofort')-.05;bumm(x,1.1);schlag(x,.6)
# Huss-Schläge: auf jeden Schlag ein Tennis-Treffer
HS=[C['h1']+.025+q+.97*b_ for b_ in range(4) for q in(.07,.28,.48)];[ball(h,.62) for h in HS];[(plopp(h+.17,260+30*(j%5),.7),klatsch(h+.17,.35)) for j,h in enumerate(HS)];put(anstieg(.4),C['h1']-.38,1.2)
# Oma
x=C['o1'];put(chor(74,1.6),x,1.3);zauber(x+.05,1.2);y=x+.25
while y<C['k1']-.1:hammer(y,.22);y+=.18
x=WO('O1','blendet')-.10;plopp(x,700,1.3);pling(x+.03,.8)
# Keks, Zeitlupe, SMASH
[(tapp(C['k1']+.24*j,1.6),wumms(C['k1']+.24*j,.6)) for j in range(4)];x=WO('K1','perfekt')-.06;gong(x,74,1.1);[klatsch(x+.05+.11*j,.6) for j in range(9)];x=C['k2']+.62;put(anstieg(.6),x-.6,1.4);ball(x,1.6);explosion(x,.75);zisch(x+.35,2.);x+=.52;gong(x,69,1.3);feder(x,1.);put(chor(69,1.2),x,1.2)
# Countdown, Mitternacht
for j,k_ in enumerate(('drei','zwei','eins')):x=WO('N3',k_)-.05;bumm(x,1.1);gong(x,69+2*j,1.);[klatsch(x+.06+.05*i,.5) for i in range(4)]
put(anstieg(1.),C['n2']-1.,1.4);q=C['n2'];jubel(q+.03,1.5);explosion(q+.02,.55)
for d,p in((.02,-.6),(.12,.6),(.34,0),(.75,-.6),(.9,.6),(1.25,-.5),(2.1,-.5),(2.6,.6),(3.4,-.6),(4.,.6)):feuerwerk_(q+d,1.,p);raschel(q+d+.35,.5,1.5)
[klatsch(q+.1+.085*j,.6) for j in range(int((C['n3']-q)/.085))];x=C['n3']+.42;[tapp(x-.3+.045*j,.7) for j in range(6)];[knusper(x+.03*j,2.) for j in range(4)];schlag(x,1.);zauber(x+.05,1.5);raschel(x+.1,.6,2.2);x=WO('N2','code')-.10;gong(x,74,1.3);jubel(x,.8)
# Code eintippen
for y in(WO('C1','antippen')+.14,WO('C1','eingeben')-.03,WO('C1','einlösen')+.12):tapp(y,1.4);plopp(y,620,1.2)
pling(WO('C1','muscheltal'),1.2);zisch(WO('C1','ganz')+.15,1.2);[tapp(WO('C1','eingeben')+.05+.04*j,.6) for j in range(12)];muenzen(WO('C1','einlösen')+.15,26,.6,1.1);zauber(WO('C1','einlösen')+.15,1.)
# eigener Keks, Oma landet
x=WO('K2','glücks')-.06;fall(x-.45,.43,1.4);haus(x,.8);gong(x+.02,72,1.2);y=WO('K2','in')-.10;[tapp(y-.34+.045*j,.7) for j in range(7)];[knusper(y+.03*j,2.) for j in range(3)];schlag(y,.7);zauber(y+.05,1.6);muenzen(y+.1,14,.6,1.);raschel(y+.08,.35,1.8);x=WO('K2','helm')+.01;wind(x-1.4,x,.9);wumms(x,1.5);feder(x+.05,1.1);raschel(x+.1,.5,1.8)
# Nachbarn
x=WO('F1','neben')-.05;plopp(x,420,1.5);pling(x+.05,1.);x=WO('F1','markier')-.04;pling(x,1.3);[plopp(x+.12*j,480+80*j,.9) for j in range(4)];x=WO('F1','folgt')-.04;plopp(x,640,1.4);pling(x+.05,1.3);x=WO('F1','stehen')-.04;fall(x-.55,.53,1.4);haus(x,1.5);bumm(x,.9);knarz(x+.18,x+.5,.7);jubel(x+.15,1.1);[klatsch(x+.2+.1*j,.55) for j in range(9)];[feuerwerk_(C['f1']+q,.45,p) for q,p in((.1,.5),(.7,0),(1.3,-.6),(1.9,.6),(2.5,0))]
# wieder Tee ...
q=C['a9'];grillen(q+.2,DUR-.7,.8);loeffel(q+.05,DUR-.55,1.);fall(DUR-.26,.25,.9)

fx=np.stack([L,Rr],1);mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1)
assert ms==SR;mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.sqrt((mu**2).mean())*.085
KG=[(0,0),(C['b1']-.02,0),(C['b1'],.8),(C['d1'],.9),(C['d2'],1.1),(C['u1'],.9),(C['g1'],1.),(C['v1'],1.05),(C['h1']-.10,1.),(C['h1']-.03,0),(C['o1']-.03,0),(C['o1'],1.),(C['k1'],1.),(C['k2'],.9),(C['n1'],1.),(C['n2'],1.2),(C['n3'],1.),(C['f1'],1.05),(C['a9'],.75),(DUR-.35,.6),(DUR-.22,0)];g=np.interp(t,*zip(*KG))
vi=np.interp(t,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.72*e)[:,None]
m0=0   # Original-Sound „Huss huss huss“ (vom Nutzer), ohne Musik: zwei nahtlose Runden
hu,hs=sf.read('assets/sfx/huss_solo.wav');hu=hu if hu.ndim==1 else hu.mean(1);assert hs==SR;hu=hu[int(.30*hs):int(2.24*hs)].copy();hu/=np.abs(hu).max();hu[:60]*=np.linspace(0,1,60);hu[-400:]*=np.linspace(1,0,400);HB=np.zeros(N)
for r in(0,1):i=int((C['h1']+.025+1.94*r)*SR);HB[i:i+len(hu)]+=hu[:max(0,N-i)]*.80
m=mu*g[:,None]*du+fx*(.30+.70*du)*.85;fo=np.ones(N);k=int(.012*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh((m+HB[:,None])*fo[:,None]*.85)/.85;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
