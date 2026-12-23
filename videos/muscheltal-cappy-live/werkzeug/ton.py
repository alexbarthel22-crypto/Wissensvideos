"""Stimme + LIVE-Musik + Geräusche -> assets/ton.wav"""
import sys,os,numpy as np,soundfile as sf,subprocess,io
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from regie import *
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;n=int(T['duration']*SR);X=np.zeros((n,2));rg=np.random.default_rng(3)
def lade(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout;return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
def put(s,at,g=1.,Z=X):
    i=int(max(0,at)*SR);s=s if s.ndim==2 else np.stack([s,s],1);s=s[:n-i];Z[i:i+len(s)]+=s*g
bp=lambda s,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),s)
def wumms(at,g,f0=62):
    k=int(.6*SR);t=np.arange(k)/SR;put(np.sin(2*np.pi*(f0*t+1.6*(1-np.exp(-t*20))))*np.exp(-t*7)*.55+bp(rg.normal(0,1,k),180,1500)*np.exp(-t*16)*.35,at,g)
    k=int(.7*SR);t=np.arange(k)/SR;put(bp(rg.normal(0,1,k),900,4200)*np.minimum(1,t*30)*np.exp(-t*7)*.05,at+.04,g)          # Sand rieselt
def fall(at,d,g):   # Pfeifen von oben
    k=int(d*SR);t=np.arange(k)/SR;u=t/d;ph=2*np.pi*np.cumsum(1500-950*u**1.3)/SR;put(np.sin(ph)*u**1.2*np.minimum(1,(1-u)*20)*.13,at,g)
v=lade('assets/voice/narration.wav');put(v,0,1.)
MU=lade('assets/music/musik.wav');MU=np.pad(MU,((0,max(0,n-len(MU))),(0,0)))[:n]
e=np.abs(v[:n]).max(1);e=np.pad(e,(0,n-len(e)));k=int(.18*SR);e=np.convolve(e,np.ones(k)/k,'same');du=1-.55*np.clip(e/.05,0,1)
a,b=WO('L5','moment')-.15,WO('L6','egal');t=np.arange(n)/SR;du*=1-.75*np.clip((t-a)/.1,0,1)*np.clip((b-t)/.1,0,1)      # Musik stockt beim Melonen-Moment
MU*=du[:,None];MU[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None];X+=MU*.62
k=int(n);w=bp(rg.normal(0,1,k),250,1800)*(.5+.5*np.sin(t*1.3)**2)*.018;put(w,0,1.)                                      # leise Wellen
wumms(.46,.35);fall(1.30,.36,.6);wumms(1.66,.55);fall(THUD-.40,.40,1.1);wumms(THUD,1.25,50)
bo=lade('assets/sfx/boing.wav');put(bo,THUD+.04,.30)
wh=lade('assets/sfx/whoosh-short.mp3');[put(wh,c-.08,.30) for c in(S3,S4)]
po=lade('assets/sfx/pop.mp3');[put(po,WO('L6',w)-.05,.5) for w in('profilbild','rechts','tippen')];put(po,WO('L4','rechts')-.02,.5)
a=WO('L5','riecht')-.10;k=int(1.75*SR);tt=np.arange(k)/SR;r=bp(rg.normal(0,1,k),90,420)*(.6+.4*np.sin(tt*2*np.pi*4.3))*np.sin(np.pi*tt/1.75)**.7;put(r,a,.30)   # Melone rollt
put(r[:int(1.3*SR)]*np.linspace(1,0,int(1.3*SR)),S6+.2,.25);mj=lade('assets/sfx/mjuep.wav');put(mj,MJ,.75);put(lade('assets/sfx/ping.mp3'),MJ+.42,.28)
X=np.tanh(X*1.05);sf.write('assets/roh.wav',X,SR,subtype='FLOAT')
subprocess.run('ffmpeg -y -v error -i assets/roh.wav -af "loudnorm=I=-13.5:TP=-1.5:LRA=11,alimiter=limit=.84:level=false" -ar 48000 assets/ton.wav && rm assets/roh.wav',shell=True,check=True)
