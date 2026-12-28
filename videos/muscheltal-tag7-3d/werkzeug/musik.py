#!/usr/bin/env python3
"""Filmmusik Tag 7 (eigene Komposition, komplett berechnet): Alarm, Insel-Beat, Sternen-Flirren, Palast-Marsch, Party. musik.py <ausgabe.wav>"""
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
# --- Tag 7: „Alarm im Paradies“ ---
def alarm(a,b,bpm=170,g=1.):   # treibende Bläser-Stöße in d-Moll, Bass-Achtel, Snare-Wirbel
    s=60/bpm/2;k=0;t=a;AK=[(62,65,69),(62,65,69),(58,62,65),(57,61,64)];ST=(1,0,0,1,0,0,1,0);ML=[74,None,77,76,74,None,73,74, 81,None,79,77,76,77,79,76]
    while t<b-.03:
        ak=AK[(k//8)%4];put(ton('bass',ak[0]-26+(12 if k%4==3 else 0),.12),t,.62*g);k%2==0 and put(kick(.75*g),t);k%4==2 and put(snare(.75*g),t);k%16>12 and put(snare(.35*g),t+s/2)
        if ST[k%8]:[put(ton('bra',m,.13),t,.27*g,(-.35,0,.35)[j]) for j,m in enumerate(ak)]
        m=ML[k%16];m and put(ton('bra',m,s*.8),t,.27*g,.1);put(schelle(.8*g),t);t+=s;k+=1
def tropen(a,b,bpm=118,g=1.,h=0,voll=True):   # sonniger Insel-Beat: Stahltrommel-Melodie, Akkord-Off-Beats, synkopierter Bass
    s=60/bpm/4;k=0;t=a;AK=[(60,64,67,-7),(67,71,74,-12),(69,72,76,-12),(65,69,72,-12)];ML={0:79,3:76,6:79,8:81,11:79,14:76, 16:74,19:79,22:78,24:79,27:74, 32:76,35:81,38:80,40:81,43:84,46:83, 48:81,51:77,54:81,56:79,59:77,62:74};BA={0:0,3:0,6:7,8:12,11:7,14:0}
    while t<b-.02:
        ak=AK[(k//16)%4]
        if k%16 in BA:put(ton('bass',ak[0]+ak[3]+BA[k%16]-12+h,.16),t,.62*g)
        if k%4==0:put(kick(.72*g),t)
        if k%8==4:put(snare(.45*g),t);put(schnipp(.7*g),t)
        if k%4==2:[put(ton('akk',m+h,.09),t,.15*g,(-.35,0,.35)[j]) for j,m in enumerate(ak[:3])]
        put(schelle((.9 if k%2 else .5)*g),t)
        m=ML.get(k%64)
        if m:put(ton('glo',m+h,.5),t,.40*g,-.15);put(ton('pizz',m+h,.3),t,.36*g,.15);voll and put(ton('bra',m+h-12,.14),t,.17*g)
        t+=s;k+=1
def hofmarsch(a,b,bpm=104,g=1.):   # stolzierender Palast-Marsch
    s=60/bpm/2;k=0;t=a;AK=[(60,64,67),(65,69,72),(62,65,69),(67,71,74)];ML=[72,None,72,76,79,None,76,72, 77,None,76,74,72,74,76,74]
    while t<b-.05:
        ak=AK[(k//4)%4];k%2==0 and put(ton('bass',ak[0]-24,.2),t,.6*g);k%2 and [put(ton('pizz',m,.2),t,.30*g) for m in ak];m=ML[k%16]
        if m:put(ton('bra',m,s*.7),t,.30*g);put(ton('pizz',m+12,.2),t,.25*g)
        put(snare(.22*g),t);t+=s;k+=1
[put(ton('bra',m,.7),.0,.40,p) for m,p in((50,-.3),(57,.3),(62,0),(65,.2),(69,-.2))];alarm(.55,C['a3']-.05,172,1.05);[put(ton('str',m,C['b1']-C['a3']-.4),C['a3']+.05,.15) for m in(50,51,62)]
tropen(C['b1'],C['c1']-.02,128,1.1,2);tropen(C['c1'],C['d1']-.02,112,.85,-3,False);tropen(C['d1'],C['e2']-.05,120,1.,0)
[put(ton('glo',m,1.),C['e2']+.05+.14*j,.28) for j,m in enumerate((84,79,76,72))];tropen(C['e3']+.38,C['f2']-.05,120,1.05,2)
[put(ton('str',m,C['g1']-C['f2']-.3),C['f2']+.1,.15,p) for m,p in((50,0),(57,-.3),(64,.3),(66,.1),(73,-.1))];[put(ton('glo',(86,90,93,97,102,97,93,90)[k%8],1.),C['f2']+.25+k*.21,.17,(-1)**k*.5) for k in range(19)]
hofmarsch(C['g1'],C['h1']-.1,108,1.);tropen(C['h1'],C['i2']-.02,124,1.05,0);tropen(C['i2'],C['j1']-.1,126,1.2,2);[put(ton('bra',m,.14),C['j1']-.13,.4) for m in(62,66,69,74)];[put(ton('pizz',m,.3),C['j1']+.5+.32*j,.35) for j,m in enumerate((62,63,62,63,66,69))]
x=np.stack([L[:N],R[:N]],1);ir=rg.normal(0,1,(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];x+=np.stack([fftconvolve(x[:,j],ir[:,j])[:N] for j in(0,1)],1)*.006
x=x/np.sqrt((x**2).mean())*.10;sf.write(sys.argv[1],np.tanh(x*1.2)/1.2,SR);print('ok',D,abs(x).max())
