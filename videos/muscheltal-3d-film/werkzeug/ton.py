#!/usr/bin/env python3
"""Stimme auf die Filmschnitte legen + Filmmusik + Geräusche, alles im Code erzeugt.
Aufruf aus dem Projektordner (nach tts_de.py): python3 werkzeug/ton.py"""
import json,shutil,os
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;CUT=[0,96,196,292,382,470,562,718];CUT=[c/24 for c in CUT];DUR=CUT[-1]
START=dict(L1=.55,L2=4.35,L3=8.5,L4=12.5,L5=16.1,L6=19.9,L7=23.55,L8=25.95)
V='assets/voice/'
if not os.path.exists(V+'roh.wav'):shutil.copy(V+'narration.wav',V+'roh.wav');shutil.copy(V+'timings.json',V+'timings_roh.json')
T=json.load(open(V+'timings_roh.json'));x,sr=sf.read(V+'roh.wav');x=x if x.ndim==1 else x.mean(1);n=np.zeros(int(DUR*sr))
for l in T['lines']:
    a,b=max(0,int((l['start']-.04)*sr)),min(len(x),int((l['end']+.16)*sr));s=x[a:b].copy();k=int(.02*sr);s[:k]*=np.linspace(0,1,k);s[-k*3:]*=np.linspace(1,0,k*3);d=START[l['id']]-l['start'];p=int((START[l['id']]-.04)*sr);n[p:p+len(s)]+=s[:len(n)-p]
    l['start']+=d;l['end']+=d
    for w in l['words']:w['start']+=d;w['end']+=d
T['duration']=DUR;json.dump(T,open(V+'timings.json','w'),ensure_ascii=False,indent=1);sf.write(V+'narration.wav',n,sr)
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
# Akkorde je Einstellung (2 Takte)
AK=[[(38,[57,62,66]),(35,[59,62,66])],[(43,[59,62,67]),(45,[61,64,69])],[(38,[57,62,66]),(42,[57,61,66])],[(43,[59,62,67]),(38,[57,62,66])],[(40,[59,64,67]),(45,[61,64,69])],[(35,[59,62,66]),(43,[59,62,67])],[(38,[62,66,69]),(43,[62,67,71]),(45,[61,64,69]),(38,[62,66,69])]]
ST=[.35,.8,.7,.45,.8,.65,1.15]
MEL=[[74,None,78,81],[83,81,79,81],[78,None,76,74],[79,None,78,None],[79,81,83,85],[86,85,83,81],[90,88,86,85,86,None,93,None]]
for s,(A,g,M) in enumerate(zip(AK,ST,MEL)):
    a,b=CUT[s],CUT[s+1]
    if s==6:gr=[a,a+1.25,a+2.5,a+4.0,b]
    else:gr=[a,(a+b)/2,b]
    for i,(ba,ch) in enumerate(A):
        p,q=gr[i],gr[i+1];d=q-p
        put(strings(ba,d+.4,.6),p-.05,1.5*g);put(strings(ba+12,d+.4,.7),p-.05,1.*g)
        for j,m in enumerate(ch):put(strings(m,d+.45),p-.08,.95*g,(j-1)*.4);
        if g>.6:
            for j,m in enumerate(ch):put(chor(m,d+.4),p-.05,.75*g,(1-j)*.4)
        if s in(1,4,6):put(horn(ba+12,d),p,.9*g)
        k=8 if s!=6 else 8
        for e in range(k):
            m=(ch+[ch[0]+12,ch[1]+12])[[0,1,2,3,4,3,2,1][e%8]]+12;put(harfe(m),p+d*e/k,.75 if s in(0,2,3,5) else .5,.5*np.sin(e))
        if g>=.65:
            for e,v in((0,1.),(.375,.45),(.5,.75),(.75,.5),(.875,.6)):put(pauke(v),p+d*e,.62*g)
        elif s==3:
            for e in(0,.5):put(pauke(.35),p+d*e,.6)
    dm=(b-a)/len(M)
    for i,m in enumerate(M):
        if m is None:continue
        if s in(3,5):put(glocke(m),a+dm*i,1.)
        elif s==6:put(horn(m-12,dm*1.6),a+dm*i,.85);put(strings(m,dm*1.5,1.6),a+dm*i,.9)
        else:put(strings(m,dm*1.6,1.5),a+dm*i,.85*g+.2);put(harfe(m,1.6),a+dm*i,.7)
    if s in(1,4,6):put(becken(),a,1.);put(anstieg(1.2),a-1.2,1.);put(pauke(1.3,48),a,.9)
TT=CUT[6]+2.5;put(anstieg(1.),TT-1,1.1);put(becken(3.2),TT,1.4);put(pauke(1.5,44),TT,1.2)
for i in range(16):put(glocke([86,90,93,98][i%4],.9),TT+i*.06,.35,np.sin(i)*.6)
for i in range(int((CUT[6]-CUT[5])*6)):k=int(.09*SR);put(hp(rg.normal(0,1,k),6500)*np.exp(-np.arange(k)/SR*45)*.12,CUT[5]+i/6,.9 if i%2==0 else .5,.3)
# Hall
k=int(2.4*SR);ir=np.stack([rg.normal(0,1,k),rg.normal(0,1,k)])*np.exp(-np.arange(k)/SR*3.1);ir=np.stack([lp(c,5200) for c in ir]);ir/=np.sqrt((ir**2).sum(1))[:,None]
W=[fftconvolve(c,i)[:N] for c,i in((L,ir[0]),(Rr,ir[1]))];mu=np.stack([L+.5*W[0],Rr+.5*W[1]],1)
# Geräusche
L=np.zeros(N);Rr=np.zeros(N)
def rausch(d,a,b):return bp(rg.normal(0,1,int(d*SR)),a,b)
def ein(s,d1=.4,d2=.5):return s*env(len(s),d1,d2)
def wellen(p,q,g):s=rausch(q-p+.5,180,2400);tt=np.arange(len(s))/SR;put(ein(s*(.55+.45*np.sin(tt*2.1)**2)),p-.2,g)
wellen(0,CUT[1]+.6,.16);wellen(CUT[1],CUT[1]+2,.10);wellen(CUT[4],CUT[5],.10)
def platsch(at,g=1.):
    k=int(.9*SR);tt=np.arange(k)/SR;put((bp(rg.normal(0,1,k),350,5500)*np.exp(-tt*6)*np.minimum(1,tt*60)+.6*np.sin(2*np.pi*(150*tt-60*tt*tt))*np.exp(-tt*14))*.33*g,at)
for a_ in(1.2,1.6,2.35,3.3,3.6):platsch(a_,.8)
for a_ in(.35,1.35,2.25):
    k=int(.35*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(3200*tt+1800*tt*tt+260*np.sin(2*np.pi*16*tt)/16))*np.exp(-((tt-.16)/.09)**2)*.05,a_,1,.4)
for q in range(9):k=int(.13*SR);tt=np.arange(k)/SR;fq=rg.uniform(2600,4200);put(np.sin(2*np.pi*(fq*tt+fq*1.6*tt*tt))*np.sin(np.pi*tt/.13)**2*.035,CUT[2]+.3+q*.38+rg.uniform(-.1,.1),1,rg.uniform(-.7,.7))
platsch(CUT[4]+1.27,1.);platsch(CUT[4]+2.55,1.1)
put(ein(rausch(3.9,300,900)*(.6+.4*np.sin(np.arange(int(3.9*SR))/SR*1.7))),CUT[5],.07)
for c in CUT[1:6]:k=int(.5*SR);u=np.linspace(0,1,k);put(bp(rg.normal(0,1,k),500,5000)*np.sin(np.pi*u)**2*.12,c-.27)
for t0 in(.25,.7,1.25,1.8,2.3,2.8,3.35,3.8,4.4,4.9,5.4,5.9):
    at=CUT[6]+t0;k=int(1.5*SR);tt=np.arange(k)/SR;b=lp(rg.normal(0,1,k),420)*np.exp(-tt*5)*1.5+hp(rg.normal(0,1,k),2500)*(rg.random(k)<.02*np.exp(-tt*1.2))*.9*np.exp(-tt*2);put(b*.42,at+.05,1,rg.uniform(-.5,.5))
    k=int(.55*SR);tt=np.arange(k)/SR;put(np.sin(2*np.pi*(700*tt+1300*tt*tt))*np.sin(np.pi*tt/.55)*.025,at-.55)
fx=np.stack([L,Rr],1)
vi=np.interp(np.arange(N)/SR,np.arange(len(n))/sr,np.abs(n));e=lp(vi,4,1);e=np.clip(e/(np.percentile(e,95)+1e-9),0,1);du=(1-.52*e)[:,None]
mu=mu/np.percentile(np.abs(mu),99.7)*.5;m=mu*du+fx*(.55+.45*du)*.9;fo=np.ones(N);k=int(.5*SR);fo[-k:]=np.linspace(1,0,k);m=np.tanh(m*fo[:,None]);sf.write('assets/music/film.wav',m,SR);print('ok',DUR,np.abs(m).max())
