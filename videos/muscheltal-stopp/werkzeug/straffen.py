#!/usr/bin/env python3
"""Leise Pausen (> .16 s) in assets/voice/narration.wav auf .10 s kürzen, timings.json (Zeilen) mitziehen. Erste Zeile bleibt."""
import json,numpy as np,soundfile as sf
V='assets/voice/';x,sr=sf.read(V+'narration.wav');x=x if x.ndim==1 else x.mean(1);T=json.load(open(V+'timings.json'));k=int(.01*sr);m=len(x)//k
e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));still=e<np.percentile(e,95)*.045;C=[];i=0
while i<m:
    if still[i]:
        j=i
        while j<m and still[j]:j+=1
        ziel=.16 if any(abs(l['start']-j*.01)<.25 for l in T['lines']) else .10
        if (j-i)*.01>ziel+.06:C.append((i*.01+ziel/2,j*.01-ziel/2))
        i=j
    else:i+=1
f=lambda t:t-sum(max(0,min(t,b)-a) for a,b in C if t>a)
y=[];p=0
for a,b in C:s=x[int(p*sr):int(a*sr)].copy();n=min(200,len(s));s[-n:]*=np.linspace(1,0,n);y.append(s);p=b
y.append(x[int(p*sr):]);sf.write(V+'narration.wav',np.concatenate(y),sr)
def geh(o):
    if isinstance(o,dict):
        for q in('start','end'):
            if q in o:o[q]=round(f(o[q]),3)
        [geh(v) for v in o.values()]
    elif isinstance(o,list):[geh(v) for v in o]
geh(T);json.dump(T,open(V+'timings.json','w'),ensure_ascii=False,indent=1);print('gekürzt',round(sum(b-a for a,b in C),2),'s ->',round(sum(map(len,y))/sr,2))
