"""Sprachaufnahmen auf die Zeitachse legen -> narration.wav, timings.json (Wortzeiten), Mundbewegung"""
import json,numpy as np,soundfile as sf
R=24000;TAKE=dict(L1=1,L2=1,L3=0,L4=0,L5=0,L6=1,L7=1);PAUSE=dict(L1=.0,L2=.10,L3=.42,L4=.12,L5=.22,L6=.22,L7=.12)
t=0.;X=np.zeros(R*30);L=[]
for k in TAKE:
    x,_=sf.read(f'assets/voice/{k}_{TAKE[k]}.wav');a=json.load(open(f'assets/voice/{k}_{TAKE[k]}.json'));i=np.where(abs(x)>.012)[0];s=max(0,i[0]-400);e=min(len(x),i[-1]+1500);x=x[s:e]
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.15;x[-600:]*=np.linspace(1,0,600);t+=PAUSE[k];n=int(t*R);X[n:n+len(x)]+=x;W=[];cur='';
    for c,p,q in zip(a['characters']+[' '],a['character_start_times_seconds']+[9],a['character_end_times_seconds']+[9]):
        if c==' ':
            if cur and cur!='…':W.append(dict(display=cur,start=round(t+t0-s/R,3),end=round(t+t1-s/R,3)))
            elif cur:W[-1]['display']+=' …'
            cur=''
        else:
            if not cur:t0=p
            cur+=c;t1=q
    L.append(dict(id=k,start=round(t,3),end=round(t+len(x)/R,3),words=W));t+=len(x)/R
mj,r=sf.read('assets/sfx/mjuep.wav');MJ=t+.05;D=round((MJ+1.0)*30)/30
X=X[:int(D*R)];X=np.tanh(X*1.1)/1.1;sf.write('assets/voice/narration.wav',X,R)
fps=30;N=round(D*fps);h=R//fps;e=np.array([np.sqrt(np.mean(X[i*h:i*h+1100]**2)+1e-12) for i in range(N)]);e=np.clip(e/np.percentile(e[e>.01],90),0,1)**.75;e[e<.12]=0;m=0;M=[]
for v in e:m+=(v-m)*(.75 if v>m else .5);M.append(round(float(m),3))
json.dump(dict(duration=D,mjuep=round(MJ,3),mund=M,lines=L),open('assets/voice/timings.json','w'),ensure_ascii=False)
print(D,MJ)
for l in L:print(l['id'],l['start'],l['end'],' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
