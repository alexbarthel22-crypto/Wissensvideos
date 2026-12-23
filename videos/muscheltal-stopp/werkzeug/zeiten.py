#!/usr/bin/env python3
"""Exakte Wortzeiten: narration.wav (tts_de.py) wird beschleunigt -> roh.wav; Whisper-Wortzeiten (whisper_zeiten.py -> w.json) werden
buchstabenweise auf den Skripttext gelegt -> timings_roh.json.  zeiten.py <w.json> [tempo]"""
import json,sys,re,subprocess
from difflib import SequenceMatcher
F=float(sys.argv[2]) if len(sys.argv)>2 else 1.12;V='assets/voice/';T=json.load(open(V+'timings.json'));W=json.load(open(sys.argv[1]))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',V+'narration.wav','-af',f'rubberband=tempo={F}:pitchq=quality:formant=preserved',V+'roh.wav'],check=True)
no=lambda s:re.sub(r'[^a-zäöüß0-9]','',s.lower().replace('’','').replace('phot','fot'))
a='';ta=[]
for s,e,w in W:
    q=no(w)
    for i,c in enumerate(q):a+=c;ta.append(s+(e-s)*i/max(1,len(q)))
b='';ix=[]
for l in T['lines']:
    for w in l['words']:ix.append(len(b));b+=no(w['display'])
m={}
for i,j,n in SequenceMatcher(None,b,a,autojunk=False).get_matching_blocks():
    for k in range(n):m[i+k]=ta[j+k]
ks=sorted(m);st=[]
for i in ix:
    if i in m:st.append(m[i]);continue
    lo=max([k for k in ks if k<i],default=ks[0]);hi=min([k for k in ks if k>i],default=ks[-1]);st.append(m[lo]+(m[hi]-m[lo])*(i-lo)/max(1,hi-lo))
j=0
for l in T['lines']:
    for w in l['words']:w['start']=round(st[j]/F,3);j+=1
    l['end']=round(l['end']/F,3);l['start']=round(l['start']/F,3)
    for p,q in zip(l['words'],l['words'][1:]):p['end']=max(p['start']+.05,q['start'])
    l['words'][-1]['end']=l['end']
json.dump(T,open(V+'timings_roh.json','w'),ensure_ascii=False,indent=1)
for l in T['lines']:print(l['id'],l['start'],l['end'],' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
