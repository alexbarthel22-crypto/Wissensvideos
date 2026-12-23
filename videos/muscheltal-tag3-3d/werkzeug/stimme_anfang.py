#!/usr/bin/env python3
"""Neue, sauberere Aufnahmen für L1/L2 (ohne Tempo-Dehnung, damit die Rufe klar bleiben) in roh.wav + timings_roh.json einsetzen.
stimme_anfang.py <alte roh.wav> <alte timings_roh.json>   – Wortzeiten der Aufnahmen aus Whisper, Pausen gezielt gekürzt"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
V='assets/voice/';x,sr=sf.read(sys.argv[1]);x=x if x.ndim==1 else x.mean(1);T=json.load(open(sys.argv[2]))
def lade(p):
    y,q=sf.read(V+p);y=y if y.ndim==1 else y.mean(1);g=np.gcd(sr,q);return resample_poly(y,sr//g,q//g)
def laut(s):
    f=[np.sqrt((s[i:i+2205]**2).mean()) for i in range(0,len(s)-2205,1102)];f=np.array(f);return np.sqrt((f[f>.03]**2).mean())
def fade(s,k=220):s=s.copy();s[:k]*=np.linspace(0,1,k);s[-k:]*=np.linspace(1,0,k);return s
def still(y,a,b):   # leiseste Stelle zwischen a und b
    k=441;i=np.arange(int(a*sr),int(b*sr)-k,110);return (i[np.argmin([(y[j:j+k]**2).mean() for j in i])]+k//2)/sr
Z=dict(L1=(0.,'L1_neu.wav',[0,.54,.82,.92,1.16,1.24,1.42,1.60,2.02,2.22],2.70),L2=(3.2,'L2_neu.wav',[0,.86,1.66,1.92,2.26,3.04,3.36,3.6,4.12,4.14,4.24,5.18,5.46,5.66,6.24],7.40))
KURZ=dict(L1=[],L2=[(3.72,4.14,-.24),(1.40,1.68,.10),(.5,.87,.14)])   # (von, bis, so viel Pause herausnehmen; minus = einfügen), von hinten nach vorn
ref=laut(x[int(11.2*sr):int(20*sr)]);y=x.copy();y[:int(11.05*sr)]=0
for l in T['lines'][:2]:
    st,p,W,E=Z[l['id']];s=lade(p);off=0;P=[]
    for a,b,d in KURZ[l['id']]:
        m=still(s,a,b);s=np.concatenate([fade(s[:int((m-max(d,0)/2)*sr)]),np.zeros(int(max(-d,0)*sr)),fade(s[int((m+max(d,0)/2)*sr):])]);W=[w-d if w>m else w for w in W];E-=d
    s=fade(s[:int((E+.12)*sr)]);s=s*ref/laut(s);print(l['id'],'Verstärkung',round(ref/laut(s),2),'Spitze',round(abs(s).max(),2));i=int(st*sr);y[i:i+len(s)]+=s
    assert len(W)==len(l['words']),(len(W),[w['display'] for w in l['words']])
    for w,a in zip(l['words'],W):w['start']=round(st+a,3)
    l['start']=st;l['end']=round(st+E,3)
    for a,b in zip(l['words'],l['words'][1:]):a['end']=max(a['start']+.05,b['start'])
    l['words'][-1]['end']=l['end']
    if l['id']=='L1':l['words'][-1]['display']='passiert!'
    if 'text' in l and l['id']=='L1':l['text']=l['text'].replace('PASSIERT','passiert')
m=abs(y).max();y=y/max(1,m/.98);sf.write(V+'roh.wav',y,sr);json.dump(T,open(V+'timings_roh.json','w'),ensure_ascii=False,indent=1)
for l in T['lines'][:3]:print(l['id'],l['start'],l['end'],' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
