"""Beste Aufnahmen eng schneiden, gleich laut machen, zusammensetzen, exakte Wortzeiten holen -> assets/voice/roh.wav + timings_roh.json. stimme_bau.py <aufnahmen>"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
O=sys.argv[1];SR=44100;T0={}
# Zeile: Aufnahme, Lautheit, Pause danach, Anzeigetext
Z=[('H1',2,.31,.22,'HILFE! Meine Laterne nimmt mich MIT!'),('M1',0,.25,.15,'Oh, schöne Aussicht! Das ist Muschel-Tal: ein kostenloses Spiel, und jeder Follower bekommt hier seine eigene Hütte!'),('L1',1,.24,.22,'Und gerade ist LATERNENFEST! Schreib deinen Wunsch für 2027 auf und lass ihn fliegen. Jeden Tag einen, nur bis 2. Januar, 12 Uhr!'),
('W1',0,.25,.15,'Mein Wunsch? Dass ALLE da sind! Moment … fliegt die mich etwa zu ihnen?!'),('Z1',2,.27,.45,'Festhalten! Du auch! Und du! ZEHN Stück?!'),('D1',1,.25,.30,'Wer hat hier so viel DÖNER gegessen?'),('F1',2,.29,.55,'AAAAAAAH!'),('F2',0,.25,.18,'Pünktlich!'),
('S1',2,.25,.22,'SILVESTER-PARTY auf allen Inseln! Vom 30. Dezember bis 2. Januar, jeweils 12 Uhr!'),('C1',2,.24,.15,'Und DAS ist für dich! Auf muscheltal.de einloggen, Muschel-Taler antippen, ganz nach unten, Code eingeben, einlösen!'),('K1',1,.25,.35,'Und da ist sogar ein GLÜCKSKEKS drin! Mmmh!'),
('N1',1,.25,.22,'Wer soll dein NACHBAR werden? Markier deine Freunde! Folgt mir, und morgen früh stehen eure Hütten!'),('E1',1,.24,.10,'So, neuer Wunsch! Und diesmal lass ich rechtzeitig lo…')]
TEMPO=dict(H1=1.06,M1=1.10,L1=1.06,W1=1.12,Z1=1.04,D1=1.06,F1=1.0,F2=1.0,S1=1.02,C1=1.12,K1=1.08,N1=1.04,E1=1.12);HOCH=dict();AB=dict()
MXZ=dict(W1=22,Z1=16,E1=14,K1=16,H1=14,C1=14)
MX=13   # längste Atempause innerhalb einer Zeile (1/100 s)
def eng(x,k=441,MX=13):
    m=len(x)//k;e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));st=e<np.percentile(e,95)*.05;on=np.where(~st)[0];a,b=max(0,on[0]-2),min(m,on[-1]+6);y=[];i=a
    while i<b:
        j=i
        while j<b and st[j]:j+=1
        if j>i:s=x[i*k:min(j,i+MX)*k].copy();n=min(300,len(s));j-i>MX and s.__setitem__(slice(-n,None),s[-n:]*np.linspace(1,0,n));y.append(s);i=j
        else:y.append(x[i*k:(i+1)*k]);i+=1
    return np.concatenate(y)
def schluss(x):   # „gute Na-“: nach dem „Na“ abreißen lassen
    a=resample_poly(x,160,441).astype(np.float32);w=[w for g in M.transcribe(a,language='de',word_timestamps=True)[0] for w in g.words][-1];print('Ende',w);k=int((w.start+min(.30,(w.end-w.start)*.55))*SR);y=x[:k].copy();y[-1300:]*=np.linspace(1,0,1300);return y
def chor():   # viele Stimmen rufen gemeinsam
    y=np.zeros(int(2.4*24000))
    for f,p,v,g in(('P1_0',1.,0,1.),('P1_1',1.06,.03,.8),('P1b_0',1.,.02,.9),('P1b_2',.94,.05,.8),('P1_0',1.14,.06,.6),('P1b_0',1.12,.07,.6),('P1_1',.92,.04,.6)):
        subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{f}.wav -af "rubberband=pitch={p}" {O}/z.wav',shell=True,check=True);q=sf.read(f'{O}/z.wav')[0];q=q[max(0,np.argmax(np.abs(q)>.03)-200):];k=int(v*24000);m=min(len(q),len(y)-k);y[k:k+m]+=q[:m]*g
    sf.write(f'{O}/P1_9.wav',np.tanh(y*.5),24000)
al=[np.zeros(int(.10*SR))];t=int(.10*SR)/SR;T=dict(lines=[]);N=0
for n,v,lz,p,tx in Z:
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={TEMPO.get(n,1.16)}:pitch={HOCH.get(n,1.)}:pitchq=quality,aresample={SR}" {O}/z.wav',shell=True,check=True)
    x=sf.read(f'{O}/z.wav')[0];x=x[int(AB.get(n,0)*SR):];x=eng(x,MX=MXZ.get(n,13));x=schluss(x) if 0 else x;r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.tanh(x*lz/r*1.05)/1.05
    a16=np.concatenate([np.zeros(6400),resample_poly(x,160,441),np.zeros(6400)]).astype(np.float32);ta=[];a='';no=lambda q:re.sub('[^a-zäöüß0-9]','',q.lower().replace('señor','senior').replace('smash','smash'))
    for sg in M.transcribe(a16,language='de',word_timestamps=True,beam_size=5,condition_on_previous_text=False,initial_prompt=re.sub('[„“]','',tx))[0]:
        for w in sg.words:
            q=no(w.word)
            for k,c in enumerate(q):a+=c;ta.append(-.4+w.start+(w.end-w.start)*k/len(q))
    b='';ix=[]
    for w in tx.replace('… ','').replace(' …','').split():ix.append(len(b));b+=no(w)
    m={}
    for p1,p2,k in SequenceMatcher(None,b,a,autojunk=False).get_matching_blocks():
        for q in range(k):m[p1+q]=ta[p2+q]
    ks=sorted(m)
    def zeit(q):
        if q in m:return m[q]
        lo=max([k for k in ks if k<q],default=None);hi=min([k for k in ks if k>q],default=None)
        if lo is None:return 0.
        return m[lo]+(len(x)/SR-.05-m[lo])*(q-lo)/(len(b)-lo) if hi is None else m[lo]+(m[hi]-m[lo])*(q-lo)/(hi-lo)
    st=[zeit(q) for q in ix];st[0]=0.;en=st[1:]+[len(x)/SR];ws=[dict(display=w,text=w,group=0,start=round(t+p1,3),end=round(t+p2,3)) for w,p1,p2 in zip(tx.replace('… ','').replace(' …','').split(),st,en)]
    if 0:   # Whisper verschluckt das erste „Noch eine!“: an den Atempausen ausrichten
        k=441;e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));print('L3 Pegel',''.join('#' if v>.06 else '-' if v>.02 else '.' for v in e))
    print(n,'gehört:',a)
    L=len(x)/SR;T['lines'].append(dict(id=n,start=round(t,3),end=round(t+L,3),text=tx,words=ws));al+=[x,np.zeros(int(p*SR))];t+=(len(x)+int(p*SR))/SR
sf.write('assets/voice/roh.wav',np.concatenate(al),SR);T['duration']=round(t,3);json.dump(T,open('assets/voice/timings_roh.json','w'),ensure_ascii=False,indent=1);print('Dauer',round(t,2))
for l in T['lines']:print(l['id'],round(l['start'],2),round(l['end'],2),' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
