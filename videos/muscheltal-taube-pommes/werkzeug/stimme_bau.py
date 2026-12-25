"""Beste Aufnahmen eng schneiden, gleich laut machen, zusammensetzen, exakte Wortzeiten holen -> assets/voice/roh.wav + timings_roh.json. stimme_bau.py <aufnahmen>"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
O=sys.argv[1];SR=44100;T0={}
# Zeile: Aufnahme, Lautheit, Pause danach, Anzeigetext
Z=[('L1',2,.27,.08,'MIETE! SOFORT!'),('L2',0,.19,.12,'Das ist Günther. Mein Vermieter.'),('L2b',1,.20,.28,'Miete!'),('L3',1,.19,.25,'Günther nimmt kein Geld. Günther nimmt nur Pommes. Ich schulde ihm vierhundert.'),
('L4',0,.19,4.02,'Auf dieser Insel haben alle Muschel-Taler. Außer mir. Ich hab eine Kartoffel.'),('L5',0,.20,1.35,'Pommes dreihundertneunundneunzig! Wo ist die letzte?'),('L5b',0,.22,.40,'KARTOFFEL! Das war dein Cousin!'),('L5c',0,.18,.55,'Lecker.'),
('L6',1,.19,.22,'Es klingelt. Ein Fisch. Vom Finanzamt. Mit Bodyguards.'),('L7',1,.20,.95,'Sind diese Pommes versteuert?'),('L8',0,.19,6.35,'Moment. Heute ist FREITAG.'),('L9',1,.19,.75,'Oma hat übertrieben. Jetzt sind wir bei Elon Musk. Auf dem Mond.'),
('L10',0,.17,.55,'Miete.'),('L11',0,.19,.45,'Meine Hütte ist jetzt frei! Folg mir, schreib „Hütte“ in die Kommentare und spiel mit auf muscheltal.de. Und bring Pommes mit.')]
TEMPO=dict(L1=1.04,L2b=1.10,L5=1.10,L5b=1.08,L9=1.10,L3=1.08,L4=1.06,L6=1.08,L8=1.0,L10=.92,L11=1.08);HOCH=dict(L1=.93,L2b=1.35,L5c=1.22,L7=1.22,L10=.90)
def eng(x,k=441):
    m=len(x)//k;e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));st=e<np.percentile(e,95)*.05;on=np.where(~st)[0];a,b=max(0,on[0]-2),min(m,on[-1]+6);y=[];i=a
    while i<b:
        j=i
        while j<b and st[j]:j+=1
        if j>i:s=x[i*k:min(j,i+30)*k].copy();n=min(300,len(s));j-i>30 and s.__setitem__(slice(-n,None),s[-n:]*np.linspace(1,0,n));y.append(s);i=j
        else:y.append(x[i*k:(i+1)*k]);i+=1
    return np.concatenate(y)
al=[np.zeros(0)];t=0;T=dict(lines=[]);N=0
for n,v,lz,p,tx in Z:
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={TEMPO.get(n,1.05)}:pitch={HOCH.get(n,1.)}:pitchq=quality,aresample={SR}" {O}/z.wav',shell=True,check=True)
    x=eng(sf.read(f'{O}/z.wav')[0]);r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.tanh(x*lz/r*1.05)/1.05
    a16=np.concatenate([np.zeros(6400),resample_poly(x,160,441),np.zeros(6400)]).astype(np.float32);ta=[];a='';no=lambda q:re.sub('[^a-zäöüß0-9]','',q.lower())
    for sg in M.transcribe(a16,language='de',word_timestamps=True,beam_size=5,condition_on_previous_text=False,initial_prompt=re.sub('[„“]','',tx))[0]:
        for w in sg.words:
            q=no(w.word)
            for k,c in enumerate(q):a+=c;ta.append(-.4+w.start+(w.end-w.start)*k/len(q))
    b='';ix=[]
    for w in tx.split():ix.append(len(b));b+=no(w)
    m={}
    for p1,p2,k in SequenceMatcher(None,b,a,autojunk=False).get_matching_blocks():
        for q in range(k):m[p1+q]=ta[p2+q]
    ks=sorted(m)
    def zeit(q):
        if q in m:return m[q]
        lo=max([k for k in ks if k<q],default=None);hi=min([k for k in ks if k>q],default=None)
        if lo is None:return 0.
        return m[lo]+(len(x)/SR-.05-m[lo])*(q-lo)/(len(b)-lo) if hi is None else m[lo]+(m[hi]-m[lo])*(q-lo)/(hi-lo)
    st=[zeit(q) for q in ix];st[0]=0.;en=st[1:]+[len(x)/SR];ws=[dict(display=w,text=w,group=0,start=round(t+p1,3),end=round(t+p2,3)) for w,p1,p2 in zip(tx.split(),st,en)]
    if 0:   # Whisper verschluckt das erste „Noch eine!“: an den Atempausen ausrichten
        k=441;e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));print('L3 Pegel',''.join('#' if v>.06 else '-' if v>.02 else '.' for v in e))
    print(n,'gehört:',a)
    L=len(x)/SR;T['lines'].append(dict(id=n,start=round(t,3),end=round(t+L,3),text=tx,words=ws));al+=[x,np.zeros(int(p*SR))];t+=(len(x)+int(p*SR))/SR
sf.write('assets/voice/roh.wav',np.concatenate(al),SR);T['duration']=round(t,3);json.dump(T,open('assets/voice/timings_roh.json','w'),ensure_ascii=False,indent=1);print('Dauer',round(t,2))
for l in T['lines']:print(l['id'],round(l['start'],2),round(l['end'],2),' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
