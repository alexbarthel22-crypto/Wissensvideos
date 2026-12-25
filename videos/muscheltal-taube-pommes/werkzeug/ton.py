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
A_=C['s14'];FR=[A_+3*60/128,A_+7*60/128,A_+11*60/128];CH=[('ch_C0_2.wav',FR[0]-.9375,.34,-.4),('ch_C1_0.wav',FR[0]-1.044,.34,.4),('ch_C2_2.wav',FR[0]-1.08,.40,0),('ch_C2_0.wav',FR[2]-1.048,.55,0),('ch_C0_2.wav',FR[2]-.9375,.30,-.4),('ch_C1_0.wav',FR[2]-1.044,.30,.4)]
# Keine Musik (Wunsch des Nutzers): nur Geräusche und der Huss-Sound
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
wellen(0,C['s13'],.05);wellen(C['s14'],C['s17'],.10);wellen(C['s19'],DUR,.06)
for q in('s3','s5','s6','s8','s14','s19'):zisch(C[q],.8)
def bumm(at,g=1.):   # tiefer Kino-Einschlag
    k=int(1.5*SR);tt=np.arange(k)/SR;put((np.sin(2*np.pi*(44*tt+30*(1-np.exp(-tt*9))/9))*np.exp(-tt*2.6)+.25*lp(rg.normal(0,1,k),500)*np.exp(-tt*9))*.75*g,at)
def tuerknall(at,g=1.):schlag(at,1.4*g);wumms(at,1.3*g);[knusper(at+q,1.3*g) for q in(0,.03,.07,.12)];[tapp(at+.10+rg.uniform(0,.45),.5*g) for _ in range(12)]
def quietsch(at,g=1.):k=int(.09*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(900*tt+2600*tt*tt))*np.sin(np.pi*tt/.09)*.12*g,at)
tuerknall(0,1.);TL=.29;schlag(TL,1.35);put(pauke(1.5,48),TL,1.1);raschel(TL+.03,.5,1.6);wumms(TL+.17,.9);wumms(WO('L1','sofort')-.03,.8)
gurr(C['s2']+.02,.4);[quietsch(C['s2']+.18+.17*q,.55) for q in range(5)];plopp(WO('L2b','miete')-.22,380,1.4);feder(WO('L2b','miete')-.16,.5);plopp(WO('L2b','miete')+.78,240,1.1)
t0=WO('L3','geld')+.06;schlag(t0,.45);fall(t0+.03,.45,1.);muenzen(t0,2,.03,1.)
for k in range(16):knusper(C['s4']+.20+.085*k,1.)
raschel(C['s5']+.10,.8,2.2);wumms(C['s5']+.92,.6)
muenzen(C['s6'],120,2.8,.55);[klatsch(C['s6']+.2+i*.35,.5) for i in range(7)]
for i in range(9):raschel(C['s7']+i*.17,.12,.5)
plopp(WO('L4','kartoffel')+.55,260,1.1);grille(C['sh1']-.45,1.3)
# Huss-Sound: zwei nahtlose Runden, Schläge genau auf dem Aufprall der Kartoffel
hu,hs=sf.read('assets/sfx/huss_solo.wav');a=int(.30*hs);b=a+int(1.94*hs);r=np.concatenate([hu[a:b],hu[a:b]]);r=r/np.abs(r).max();r[:60]*=np.linspace(0,1,60);r[-400:]*=np.linspace(1,0,400);HU=r
for h in[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)]:wumms(C['sh1']+h,.40);knusper(C['sh1']+h,.8)
for i in range(14):tapp(C['s8']+.2+i*.13,.25)
def kau(at,g=1.):knusper(at,.8*g);tapp(at+.05,.5*g)
LE=lambda l:[z for z in T['lines'] if z['id']==l][0]['end'];[kau(q,1.) for q in np.arange(C['s8']+1.4,LE('L5')+.10,.30)];STO=[LE('L5')+q for q in(.12,.52,.92)];[bumm(q,.8+.2*j) for j,q in enumerate(STO)];grille(STO[0]+.18,.8);[kau(q,.8) for q in np.arange(C['s9b']+1.2,C['s9c']+.35,.30)];zisch(C['s9b'],1.);wumms(C['s9b']+.02,1.)
k=int(.16*SR);tt=np.arange(k)/SR;put(lp(np.sin(2*np.pi*(190*tt-420*tt*tt)),900)*np.sin(np.pi*tt/.16)*.35,WO('L5c','lecker')-.13)
klingel(C['s10']+.10,1.1);TO=WO('L6','ein')-.50;schlag(TO+.55,1.2);put(pauke(1.2,50),TO+.55,.9);raschel(TO+.58,.4,1.3)
k=int((C['s13']-C['s11'])*SR);tt=np.arange(k)/SR;put(bp(np.sign(np.sin(2*np.pi*np.where((tt*2.5)%1<.5,740,560)*tt)),500,1600)*.030*env(k,.05,.3)*np.where(tt<1.25,1,.35),C['s11'])   # winziges Blaulicht-Tatütata
for q in range(7):
    for r_ in range(3):tapp(C['s11']+.30+q*.09+r_*.02,.45)
[quiek(WO('L6','bodyguards')+.22+q,900,1.2) for q in(0,.10)];ST=WO('L7','versteuert')+.92;schlag(ST,1.3);bumm(ST,.8)
[plopp(C['s11']+q,rg.integers(500,1100),.55) for q in np.arange(.1,1.7,.14)]
grille(C['s12']+.10,1.4);grille(C['s12']+.62,1.4);raschel(WO('L8','freitag')-.2,.3,2.);schlag(WO('L8','freitag')+.05,.55)
for q in(.55,.80,1.05,1.25):wumms(WO('L8','freitag')+q-.0,.55+.25*q)
grollen(C['s13']+.6,C['s14']+.4,.9)
# Papa Frita: Meer platzt auf, dann Klatschen, Stampfen und Salzstreuer im Takt (128 Schläge pro Minute)
B=60/128;A=C['s14'];schlag(A+.10,1.);platsch(A+.12,1.9);platsch(A+.34,1.5);becken_=becken(2.);put(becken_,A+.12,1.4)
E=C['s16']+.95;i=1
while A+i*B<E:
    put(pauke(.95,56)[:int(.40*SR)],A+i*B,1.);klatsch(A+(i+.5)*B,1.15)
    for q in(0,.25,.5,.75):k=int(.05*SR);put(hp(rg.normal(0,1,k),5200)*np.sin(np.linspace(0,np.pi,k))*(.16 if q==.5 else .09),A+(i+q)*B,1.)
    i+=1
fall(C['s16']+1.10,.5,1.4);schlag(C['s16']+1.62,1.5);put(pauke(1.6,36),C['s16']+1.62,1.5);grollen(C['s16']+1.6,C['s17']+1.3,1.3)
k=int(3.6*SR);tt=np.arange(k)/SR;put(lp(sum(np.sin(2*np.pi*q*tt+j) for j,q in enumerate((55,82.6,110.4))),300)*.03*env(k,.6,.8),C['s17']+.3);bumm(WO('L9','mond')-.02,.6);zisch(WO('L9','jetzt'),1.)
k=int(1.3*SR);tt=np.arange(k)/SR;put(bp(sum(np.sin(2*np.pi*np.cumsum(180+120*tt+14*np.sin(tt*31))/SR*h)/h for h in range(1,9)),400,2600)*(.5+.5*np.sin(2*np.pi*19*tt))**2*env(k,.2,.2)*.075,C['s18']-.75)   # Tür knarrt
gurr(C['s18']+1.35,.8)
schlag(C['s19']+.04,1.);fall(C['s19']+.08,.5,1.1);wumms(C['s19']+.62,.8);schlag(C['s19']+.86,.7);raschel(WO('L11','frei')-.1,.3,1.2);pling(WO('L11','frei')+.2,.9)
for w in('folg','„hütte'):plopp(WO('L11',w),620,1.)
pling(WO('L11','muscheltal'),1.);schlag(DUR-.22,1.)
fx=np.stack([L,Rr],1);e=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(e,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);m=fx*(1-.45*e)[:,None]*.8
i=int((C['sh1']+.025)*SR);m[i:i+len(HU)]+=HU[:,None]*.70
from scipy.signal import resample_poly
def chant(nm,at,g,pan):
    global m
    x,sr_=sf.read('assets/voice/'+nm);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR//300,sr_//300);x=x/np.abs(x).max();e=int(max(0,E+.55-at)*SR);x=x[:e];x[-900:]*=np.linspace(1,0,len(x[-900:]));i=int(at*SR);x=x[:N-i];m[i:i+len(x)]+=x[:,None]*g*np.array([1-max(0,pan),1+min(0,pan)])
for nm,at,g,pan in CH:chant(nm,at,g,pan)
fo=np.ones(N);k=int(.05*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.9)/.9;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
