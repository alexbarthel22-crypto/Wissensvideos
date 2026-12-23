#!/usr/bin/env python3
"""Stimme auf die Filmschnitte legen + Filmmusik + Geräusche, alles im Code erzeugt.
Aufruf aus dem Projektordner (nach tts_de.py): python werkzeug/ton.py <musik.wav>"""
import json,sys,os
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;HIER=os.path.dirname(os.path.abspath(__file__));RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C={};q=0
for a,_,n_ in RE:C[a]=q/24;q+=n_
DUR=q/24;V='assets/voice/';T=json.load(open(V+'timings_roh.json'));n,sr=sf.read(V+'roh.wav');n=n if n.ndim==1 else n.mean(1);SMASH=C['n7']+3.50;n=np.pad(n,(0,max(0,int(DUR*sr)-len(n))))[:int(DUR*sr)]

T['duration']=DUR;json.dump(T,open(V+'timings.json','w'),ensure_ascii=False,indent=1);sf.write(V+'narration.wav',np.clip(n,-1,1)*.84,sr)   # Luft nach oben, damit Stimme + Musik im Export nicht übersteuern
sys.path.insert(0,HIER)
def WO(l,w):return [x['start'] for z in T['lines'] if z['id']==l for x in z['words'] if x['display'].lower().strip('„“’').startswith(w)][0]
MAND=WO('L6','hütte')+.34;N=int(DUR*SR);t=np.arange(N)/SR;L=np.zeros(N);Rr=np.zeros(N);rg=np.random.default_rng(5)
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
# Partymusik (tools/make_music_tropical.py --xmas) und Dramaturgie: vor den Höhepunkten dumpf + Anstieg, dann voll
mu,ms=sf.read(sys.argv[1]);mu=mu if mu.ndim==2 else np.stack([mu,mu],1);assert ms==SR,ms
mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N];mu=mu/np.percentile(np.abs(mu),99.7)*.55
du_=np.stack([lp(mu[:,i],520) for i in(0,1)],1);w=np.zeros(N)
for a,b in((C['p2'],C['p2']+.9),):w[(t>=a)&(t<b)]=1
k=int(.12*SR);w=np.convolve(w,np.ones(k)/k,'same')[:,None];mu=mu*(1-w)+du_*w*1.15
ru=np.ones(N);ru[t<C['n2']]=.22;ru[(t>=C['n8']+.95)&(t<C['n8']+4.2)]=.40;ru[(t>=C['n8']+4.2)&(t<21.6)]=.10;ru[(t>=C['n6']+2.0)&(t<C['n6']+2.45)]=.3;ru[(t>=C['n7'])&(t<C['n7']+3.5)]=.14;k=int(.03*SR);mu=mu*np.convolve(ru,np.ones(k)/k,'same')[:,None]
for c in(C['n2'],WO('L4','explodiert'),21.62,C['p3'],C['n6'],C['n7']+3.5):put(anstieg(min(1.,c)),c-min(1.,c),.9);put(becken(2.4),c,1.2);put(pauke(1.4,46),c,1.)
put(pauke(1.6,44),0,1.3);put(becken(1.6),0,1.2)
for i,m in enumerate([62,69,74,78]):put(horn(m,1.2 if i==3 else .13),C['n4']+.50+i*.12,1.)
for i in range(12):put(glocke([86,90,93,98][i%4],.9),C['p3']+i*.05,.35,np.sin(i)*.6)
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
jubel(C['n4']+.7,C['n5'],1.1,30);jubel(C['n5'],C['n8'],.9,24);jubel(C['p3'],C['n6'],.6,16)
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
# Feuerwerk: Pfeifen beim Aufstieg, dann tiefer runder Knall mit langem Nachhall (ohne Knistern), genau auf die sichtbaren Explosionen
_h=np.random.default_rng(9).normal(0,1,int(1.6*SR));_h=lp(_h,1100)*np.exp(-np.arange(len(_h))/SR*3.2);_h/=np.sqrt((_h**2).sum())
def rakete(at,pan=0.,g=1.,pf=True,b0=95):
    k=int(.62*SR);tt=np.arange(k)/SR;u=tt/tt[-1]
    if pf:put(np.sin(2*np.pi*np.cumsum(900+1500*u**1.4+18*np.sin(2*np.pi*11*tt))/SR)*np.sin(np.pi*u)**1.2*.030*g,at-.68,1,pan)
    k=int(.7*SR);tt=np.arange(k)/SR;x=np.sin(2*np.pi*np.cumsum(b0*(.55+1.1*np.exp(-tt*16)))/SR)*np.exp(-tt*6.5)+.8*np.sin(2*np.pi*np.cumsum(b0*2.1*(.6+.9*np.exp(-tt*20)))/SR)*np.exp(-tt*9)+.55*lp(rg.normal(0,1,k),750)*np.exp(-tt*16)
    x=x*np.minimum(1,tt*700);x=np.concatenate([x,np.zeros(int(1.2*SR))]);x=x+.85*fftconvolve(x,_h)[:len(x)];put(x/np.abs(x).max()*.42*g*env(len(x),.001,.5),at,1,pan)
def sirene(p,q,g):
    k=int((q-p)*SR);tt=np.arange(k)/SR;fr=780+330*np.sign(np.sin(2*np.pi*2.6*tt));ph=2*np.pi*np.cumsum(lp(fr,60))/SR;put(lp(np.tanh(2.2*np.sin(ph)),3200)*.085*g*env(k,.01,.25),p)
def bumm(at,g=1.):
    wumms(at,1.15*g);k=int(.35*SR);tt=np.arange(k)/SR;put((np.sin(2*np.pi*(95*tt-70*tt*tt))*np.exp(-tt*11)+.5*lp(rg.normal(0,1,k),1500)*np.exp(-tt*19))*.42*g,at)
def fallen(at,g=1.):k=int(.42*SR);tt=np.arange(k)/SR;u=tt/tt[-1];put(np.sin(2*np.pi*np.cumsum(1700-1150*u)/SR)*np.sin(np.pi*u)**.7*.045*g,at-.42)
def ding(at,g=1.):put(glocke(91,.25),at,.55*g);put(glocke(98,.35),at+.055,.55*g)
sirene(0,C['n2'],1.);sirene(C['n7']+3.62,DUR,.8)
for a in(.1,.38,.62,.82,1.02,1.2,1.38,1.54,1.70,1.85,2.0,2.12):bumm(a,.42)
for a in(.42,.82,1.15,1.48):bumm(C['n2']+a,.6)
fallen(C['n2']+1.93);bumm(C['n2']+1.93,1.3);plopp(C['n2']+1.98,380)
for a in(.10,.55,.95,1.32,1.72,2.10,2.48,2.82,3.2,3.6):fallen(C['n3']+a,.6);bumm(C['n3']+a,.85)
for q in range(30):wumms(C['n4']+.3+q*.075,.30+.10*(q%3));q%2 or plopp(C['n4']+.35+q*.075,360+40*(q%6),.25)
bumm(WO('L4','explodiert'),1.2);bumm(C['n5']+1.15,.8)
for z in json.load(open(HIER+'/karten.json')):ding(z[0],z[1])
pling(C['p1']+1.04,1.);pling(MAND+.05,.7);plopp(MAND,420,1.2);wumms(MAND,.35);pling(C['ph']+.1,.7);plopp(C['ph']+.42,600,.6);plopp(C['ph']+.86,700,.6)
for q in range(5):plopp(WO('L7','schreib')+.10+q*.09,900+30*q,.45)
for a in(.42,.70,.94):bumm(C['p2']+a,.7);plopp(C['p2']+a+.05,420,.6)
pling(C['p3']+.9,.7);wuff(C['p3']+1.2,440,.5)
def fallpfeife(p,q,g=1.):
    k=int((q-p)*SR);u=np.linspace(0,1,k);put(np.sin(2*np.pi*np.cumsum(1500-1050*u**1.3+14*np.sin(2*np.pi*7*u*(q-p)))/SR)*(.25+.75*u)*np.minimum(1,(1-u)*30)*.075*g,p)
fallpfeife(C['n8']+1.0,C['n8']+4.2);bumm(C['n8']+4.2,1.5)
for i,m in enumerate((67,66,65,64)):put(horn(m,.20 if i<3 else .6),19.0+i*.13,.55)
fallpfeife(MAND-.5,MAND,.5);bumm(.30*0+21.84,.35)
fallen(C['n6']+2.30,1.);bumm(C['n6']+2.30,1.2)
k=int(1.5*SR);u=np.linspace(0,1,k);put(lp(rg.normal(0,1,k),420)*(1-u)**.8*(.55+.45*np.sin(2*np.pi*(9*u-4*u*u)))*.45,C['n7']+.25)   # Melone kullert
for i in range(14):put(glocke([81,85,88,93,97][i%5],1.2),C['n7']+1.5+i*.055,.42,np.sin(i)*.6)
for m in(62,66,69,74):put(chor(m,1.7),C['n7']+1.55,1.5)
fallen(SMASH,1.4);bumm(SMASH,1.7);k=int(.6*SR);tt=np.arange(k)/SR;put(bp(rg.normal(0,1,k),250,2600)*np.exp(-tt*8)*(1+.8*np.sin(2*np.pi*23*tt))*.6,SMASH+.02)   # Matsch
for a in(.45,.75,1.0,1.3,1.6):bumm(SMASH+a,.5)
pf=[]
import regie
for i in range(2,regie.N):                                                                                   # Cappys Pfoten: tapsen bei jeder Landung
    a,b=regie.roh(i-1),regie.roh(i)
    if a and b and a['hop']>.03 and b['hop']<=.03 and regie.SHOT((i-1)/24)==regie.SHOT(i/24):plopp(i/24,190,.55);wumms(i/24,.12+.2*min(1,a['hop']))
for q,x_ in enumerate((-20,14,-6,24,-14,8)):rakete(C['n4']+.85+.32*q,x_/32,.6,q>0,88+x_%5*5)
fx=np.stack([L,Rr],1)
vi=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.55*e)[:,None]
m=mu*du+fx*(.55+.45*du)*.9;fo=np.ones(N);k=int(.5*SR);fo[-k:]=np.linspace(1,.35,k);m=np.tanh(m*fo[:,None]*.8)/.8;sf.write('assets/music/film.wav',m*.79,SR);print('ok',DUR,np.abs(m).max())
