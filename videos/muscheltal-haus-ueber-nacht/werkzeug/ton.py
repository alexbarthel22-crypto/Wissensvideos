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
NA=C['n1'];wellen(0,NA,.10);wellen(NA,DUR,.05)
for x in np.arange(NA+.2,DUR-.2,.85):
    if not C['h1']-.2<x<C['n5']:grille(x+rg.uniform(0,.2),1.)
for a in ('a5','n1','n5','n8','n9'):zisch(C[a],.9)
haus(.30,1.);plopp(2.76,300,1.4);feder(2.76,.8)                                # Haus, Uwe
for q in(.05,.98,1.35):plopp(C['a2']+q+.1,420+q*160,.7)
plopp(C['a3']+1.36,300,1.3);feder(C['a3']+1.36,.7);pling(C['a4']+1.6,1.)         # Preisschild
for i in range(4):put(lp(np.sin(2*np.pi*(95+14*np.sin(np.arange(int(.5*SR))/SR*9))*np.arange(int(.5*SR))/SR),900)*env(int(.5*SR),.15,.2)*.10,C['a5']+.4+i*.9)
for q in(.25,1.85):raschel(C['a6']+q+.3,.35,1.);plopp(C['a6']+q,560,.6)
wumms(C['a7']+.42,1.);raschel(C['a7']+.45,.9,1.8);[tapp(C['a7']+.85+i*.10,.9) for i in range(7)]
haus(C['a8']+.12,1.);plopp(C['a8']+.86,300,1.4);[put(glocke([79,83,86,91][i],.8),C['a8']+.92+i*.07,.5) for i in range(4)]
raschel(NA+1.2,.3,1.2);raschel(NA+2.2,.3,1.2);raschel(NA+3.18,.4,2.4);plopp(NA+3.25,340,1.2)
raschel(C['n2']+1.05,.25,.7)
for i in range(3):gong(C['n3']+.05+i*.42,60,.28)
grollen(C['n3']+.85,C['n3']+2.2,.6);wumms(C['n3']+1.9,1.1);[plopp(C['n3']+q+.25,260+30*i,1.) for i,q in enumerate((2.45,2.85,3.05,3.4,3.6,4.1,4.3))]
for i in range(int(1.8*9)):tapp(C['n4']+i*.11,.7);tapp(C['n4']+i*.11+.05,.5)
haus(C['n4']+.55,.7);plopp(C['n4']+1.8,200,1.)
# „Huss, huss, huss“: zwei nahtlose Runden des Sounds, Schläge genau auf den Bildern
hu,hs=sf.read('assets/sfx/huss.wav');a=int(.30*hs);b=a+int(1.94*hs);r=np.concatenate([hu[a:b],hu[a:b]]);r=r/np.abs(r).max();r[:60]*=np.linspace(0,1,60);r[-400:]*=np.linspace(1,0,400);HU=r
HITS=[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)]
for i,h in enumerate(HITS):
    wumms(C['h1']+h,.42)
    if i>=6:plopp(C['h1']+h,[330,370,415,440,494,554][i-6],.9)
raschel(C['n5']+.9,.2,.5);plopp(WO('L13','zeile')-.03,700,.8);[plopp(WO('L13','ganz')+.9+i*.57,900,.4) for i in range(3)]
for i in range(int((C['n8']-C['n7']-2.4)/.42)):put(pauke(.8,50)[:int(.4*SR)],C['n7']+2.3+i*.42,.45+.10*i)
gong(WO('L13','dir'),52,1.)
for q in(1.30,1.47,1.62):plopp(C['n8']+q,1300,.7)
pling(C['n8']+1.66,1.);[tapp(C['n8']+2.05+i*.12,.9) for i in range(4)];pling(C['n8']+2.6,.8)
for a in(WO('L15','folg'),WO('L15','„hütte')):plopp(a,620,1.)
pling(WO('L15','muscheltal'),1.);[tapp(C['n9']+i*.3,.6) for i in range(15)]
for i in range(int((DUR-C['nx'])*7)):tapp(C['nx']+i/7,.8)
plopp(C['nx']+1.78,300,1.3)
fx=np.stack([L,Rr],1);e=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(e,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);m=fx*(1-.45*e)[:,None]*.8
i=int((C['h1']+.025)*SR);m[i:i+len(HU)]+=HU[:,None]*.62
fo=np.ones(N);k=int(.05*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]*.9)/.9;sf.write('assets/music/film.wav',m*.84,SR);print('ok',DUR,np.abs(m).max())
