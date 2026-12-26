#!/usr/bin/env python3
"""Krimi-Weihnachtsmusik zum Film (eigene Komposition, komplett berechnet): Schleichen (Pizzicato + Glöckchen), Verfolgung (Balkan-Galopp), Steg (Flirren), Party. musik.py <ausgabe.wav>"""
import numpy as np,json,os,sys,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;H=os.path.dirname(os.path.abspath(__file__));RE=json.load(open(H+'/schnitt.json'))['reihe'];C={};q=0
for a,_,n in RE:C[a]=q/24;q+=n
D=q/24;N=int(D*SR);L=np.zeros(N+SR*3);R=np.zeros(N+SR*3);rg=np.random.default_rng(4);f=lambda m:440*2**((m-69)/12)
def put(s,t,g=1.,p=0.):
    i=int(t*SR)
    if i<0 or i>=N:return
    s=s[:len(L)-i];L[i:i+len(s)]+=s*g*(1-max(0,p));R[i:i+len(s)]+=s*g*(1+min(0,p))
_c={}
def ton(art,m,d=.4):
    k=(art,m,round(d,2))
    if k in _c:return _c[k]
    n=int((d+.5)*SR);t=np.arange(n)/SR;w=2*np.pi*f(m)*t
    if art=='pizz':s=sum(np.sin(w*h*(1+.0003*h*h))*np.exp(-t*(7+3.2*h))/h**.9 for h in range(1,9))*np.minimum(1,t*700)+.15*np.exp(-t*90)*rg.normal(0,1,n)
    elif art=='bass':s=(np.sin(w)+.5*np.sin(2*w)*np.exp(-t*8)+.25*np.sin(3*w)*np.exp(-t*14))*np.exp(-t*4.5)*np.minimum(1,t*400)
    elif art=='glo':s=sum(a*np.sin(w*x)*np.exp(-t*y) for x,a,y in((1,1,3.2),(2.76,.5,6),(5.4,.25,10)))*np.minimum(1,t*900)
    elif art=='bra':b=sum(np.sin(w*h+.3*np.sin(2*np.pi*5.5*t))/h*(1-np.exp(-t*(60/h))) for h in range(1,10));s=np.tanh(b*.8)*np.where(t<d,1,np.exp(-(t-d)*22))*np.minimum(1,t*90)*.8
    elif art=='akk':b=np.sign(np.sin(w))*.4+np.sin(w)*.5+.3*np.sin(w*2.003);s=sosfilt(butter(2,3200,'low',fs=SR,output='sos'),b)*np.where(t<d,1,np.exp(-(t-d)*30))*np.minimum(1,t*120)*.7
    elif art=='str':b=sum(np.sin(w*h*(1+c)+c*900)/h for h in range(1,8) for c in(-.002,0,.002))/3;s=b*np.minimum(1,t*3)*np.where(t<d,1,np.exp(-(t-d)*6))*(.75+.25*np.sin(2*np.pi*7*t))
    _c[k]=s;return s
def snare(g=1.):n=int(.16*SR);t=np.arange(n)/SR;return (sosfilt(butter(2,1400,'high',fs=SR,output='sos'),rg.normal(0,1,n))*np.exp(-t*30)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*35)*.5)*g
def kick(g=1.):n=int(.3*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*30))/30*3))*np.exp(-t*13)*g*1.2
def schelle(g=1.):n=int(.12*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*q*t+q) for q in(5210,6480,7730,8890))*np.exp(-t*38)*.08*g
def schnipp(g=1.):n=int(.07*SR);t=np.arange(n)/SR;return sosfilt(butter(2,[1500,4200],'band',fs=SR,output='sos'),rg.normal(0,1,n))*np.exp(-t*75)*g
AM=[(57,60,64),(57,60,64),(62,65,69),(64,68,71)];ZUG=[69,72,71,69,76,74,72,71, 74,77,76,74,71,68,69,None]
def schleich(a,b,bpm=132,g=1.):
    s=60/bpm/2;k=0;t=a
    while t<b-.05:
        ak=AM[(k//8)%4];put(ton('bass',(ak[0] if k%4==0 else ak[0]+7 if k%4==2 else ak[0]+2)-24,.25),t,.55*g*(k%2==0))
        if k%2:[put(ton('pizz',m,.2),t,.26*g,(-.3,.0,.3)[j]) for j,m in enumerate(ak)]
        m=ZUG[k%16]
        if m:put(ton('pizz',m+12,.3),t+(.02 if k%2 else 0),.42*g,.2);k%4==0 and put(ton('glo',m+24,.5),t,.13*g,-.3)
        if k%4==2:put(schnipp(.55*g),t,1.,.2)
        if k%2==0:put(schelle(.5*g),t)
        t+=s;k+=1
def jagd(a,b,bpm=168,g=1.,m0=0,art='akk'):
    s=60/bpm/2;k=0;t=a;ML=[69,71,72,74,76,76,77,76,74,72,71,72,69,69,68,69, 76,77,79,81,79,77,76,74,72,74,76,72,71,68,71,69]
    while t<b-.03:
        ak=[(57,60,64),(57,60,64),(62,65,69),(64,68,71)][(k//8)%4]
        if k%2==0:put(ton('bass',(ak[0] if k%4==0 else ak[2]-12)-24+m0,.2),t,.75*g);put(kick(.6*g),t)
        else:[put(ton('akk',m+m0,.07),t,.17*g,(-.35,0,.35)[j]) for j,m in enumerate(ak)];put(snare(.40*g),t)
        put(ton('bra' if art=='bra' else 'akk',ML[k%32]+m0,s*.75),t,.34*g,.12);put(ton('glo',ML[k%32]+12+m0,.2),t,.16*g,-.25);put(schelle(1.*g),t)
        t+=s;k+=1
def party(a,b,bpm=129,g=1.):
    s=60/bpm/2;k=0;t=a;AK=[(60,64,67),(65,69,72),(67,71,74),(60,64,67)];ML=[76,76,79,76,72,74,76,None,77,77,81,77,74,72,74,None,79,78,79,83,81,79,77,74,76,79,84,79,76,74,72,None]
    while t<b:
        ak=AK[(k//8)%4]
        if k%2==0:put(kick(.8*g),t);put(ton('bass',ak[0]-24,.2),t,.7*g)
        else:[put(ton('bra',m,.10),t,.20*g,(-.35,0,.35)[j]) for j,m in enumerate(ak)];put(snare(.25*g),t)
        if k%4==2:put(snare(.6*g),t)
        m=ML[k%32];put(schelle(1.3*g),t)
        if m:put(ton('bra',m,s*.8),t,.32*g,.1);put(ton('glo',m+12,.5),t,.26*g,-.2);put(ton('pizz',m,.3),t,.3*g)
        t+=s;k+=1
# Hook: Bläser-Schrei und Galopp
[put(ton('bra',m,.55),0.,.42,p) for m,p in((57,-.3),(63,.3),(69,0),(75,.2),(81,-.2))];jagd(.62,C['k3']-.12,172,1.,0,'bra')
[put(ton('str',m,C['l1']-C['k3']-.4),C['k3']+.05,.16) for m in(45,46,57)]
schleich(C['l1'],C['l1']+(C['l2']-C['l1'])+1.15,132,1.1);[put(ton('bra',m,1.1),C['l2']+1.21,.34) for m in(45,51,57,63)]
schleich(C['m1'],C['m3']+5.2,126,.95);[put(ton('str',m,.8),C['n1']+.1,.22) for m in(69,70,75)]
jagd(C['n1']+1.21,C['n3']-.03,176,1.05,2,'bra');jagd(C['o1'],C['o2']-.03,184,1.1,4,'bra')
for k in range(14):put(ton('pizz',(62,69,65,69)[k%4],.2),C['o2']+k*.17,.35,(-1)**k*.3)
for k in range(20):put(ton('glo',(81,84,88,86,84,81,80,83)[k%8],.8),C['p1']+k*.28,.24,(-1)**k*.4)
[put(ton('str',m,4.),C['p1']+.1,.12) for m in(57,64,69)];[put(ton('str',m,C['p3']-C['p1']-5.),C['p1']+4.9,.17,p) for m,p in((60,-.3),(67,.3),(72,0),(76,.1))]
for k in range(13):put(ton('glo',(84,88,91,96)[k%4],.6),C['p2']+k*.22,.22,(-1)**k*.4)
[put(ton('str',m,1.6),C['p3']+.3,.22) for m in(45,51,57,63,69)]
party(C['q1'],C['q3']-.12);[put(ton('bra',m,.12),C['q3']-.12,.4) for m in(60,67,72,76)];[put(ton('str',m,2.6),C['q3']+.3,.16) for m in(45,46,52)]
x=np.stack([L[:N],R[:N]],1);ir=rg.normal(0,1,(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];x+=np.stack([fftconvolve(x[:,j],ir[:,j])[:N] for j in(0,1)],1)*.006
x=x/np.sqrt((x**2).mean())*.10;sf.write(sys.argv[1],np.tanh(x*1.2)/1.2,SR);print('ok',D,abs(x).max())
