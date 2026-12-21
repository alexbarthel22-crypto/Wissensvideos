#!/usr/bin/env python3
"""Party-Version der Muschel-Tal-Musik (20.12.): Südsee-Thema (make_music_tropical --xmas) + Party-Beat
(Four-on-the-floor-Kick, Claps, Offbeat-Hihats, Crash/Riser an Abschnitten), dann unter der Stimme geduckt.
  python3 werkzeug/partymusik.py <dauer_s> [--bpm 128]"""
import sys,subprocess,numpy as np,soundfile as sf,tempfile,os
from pathlib import Path
P=Path(__file__).resolve().parent.parent;dur=float(sys.argv[1]);bpm=float(sys.argv[3]) if len(sys.argv)>3 else 128.0
SR=44100;tmp=tempfile.mkdtemp()
subprocess.run(['python3',str(P.parent.parent/'tools/make_music_tropical.py'),f'{tmp}/base.wav',str(dur),'--bpm',str(bpm),'--xmas','--seed','7','--lufs','-18'],check=True,capture_output=True)
b,sr=sf.read(f'{tmp}/base.wav');b=b if b.ndim==2 else np.stack([b,b],1)
if sr!=SR: raise SystemExit('sr')
n=len(b);rng=np.random.default_rng(5);beat=60/bpm
def env(L,d):t=np.arange(L)/SR;return np.exp(-t/d)
kl=int(.32*SR);t=np.arange(kl)/SR;f=45+110*np.exp(-t/.03);kick=np.sin(2*np.pi*np.cumsum(f)/SR)*env(kl,.11);kick+=.3*np.sin(2*np.pi*np.cumsum(f*2)/SR)*env(kl,.02)
cl=int(.18*SR);clap=np.zeros(cl)
for o in (0,.011,.022):
    s=int(o*SR);nz=rng.standard_normal(cl-s)*env(cl-s,.05 if o==.022 else .008);clap[s:]+=nz
clap=np.convolve(clap,[1,-1],'same')*.5
hl=int(.05*SR);hat=np.convolve(rng.standard_normal(hl),[1,-1,0],'same')*env(hl,.012)*.35
crl=int(1.6*SR);crash=np.convolve(rng.standard_normal(crl),[1,-1],'same')*env(crl,.45)*.25
d=np.zeros(n)
def put(x,at,g=1):
    i=int(at*SR)
    if i>=n:return
    m=min(len(x),n-i);d[i:i+m]+=x[:m]*g
nb=int(dur/beat)+1
for k in range(nb):
    tb=k*beat
    if tb<0.15: continue
    put(kick,tb,1.0)
    if k%2==1: put(clap,tb,.55)
    put(hat,tb+beat/2,.6)
    if k%16==0: put(crash,tb,.8)
d=d/np.max(np.abs(d))*.9
m=b*1.0+np.stack([d,d],1)*.55
m=m/np.max(np.abs(m))*.95
sf.write(f'{tmp}/mix.wav',m,SR)
v=str(P/'assets/voice/narration.wav');out=str(P/'assets/music/fest.wav')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{tmp}/mix.wav','-i',v,'-filter_complex','[1:a]aformat=channel_layouts=stereo,apad[v];[0:a][v]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[o];[o]loudnorm=I=-17:TP=-1.5[f]','-map','[f]','-t',str(dur),'-ar','44100',out],check=True)
print('Party-Musik:',out)
