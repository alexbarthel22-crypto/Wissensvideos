"""Beste Aufnahmen eng schneiden, gleich laut machen, zusammensetzen, exakte Wortzeiten holen -> assets/voice/roh.wav + timings_roh.json. stimme_bau.py <aufnahmen>"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
O=sys.argv[1];SR=44100;T0={}
# Zeile: Aufnahme, Lautheit, Pause danach, Anzeigetext
Z=[('H1',1,.30,.06,'ALAAARM!!! ALAAARM!!!'),('H2',0,.25,0.1,'EINE WOCHE online! Und die Insel ist AUSSER KONTROLLE!'),('C1',1,.23,0.15,'Ich hab nur EIN Nickerchen gemacht!'),
('T7',0,.24,0.12,'Das verrückteste Spiel auf TikTok! Und ihr seid komplett AUSGERASTET!'),
('W1',2,.23,0.22,'Und eure Wünsche? Miriamm wollte hinter die Bar im KOK(O)S. ZACK! Erfüllt!'),('C2',2,.21,0.4,'Einen Mandarinensaft. Geschüttelt.'),('W2',2,.23,0.4,'Frosia wollte zur Coco Bay. ZACK! Schon im Team!'),
('E1',1,.23,0.4,'Und so ziehst DU ein: Folgen. Schlafen. Und am nächsten Morgen steht DEINE Hütte!'),
('A1',2,.23,0.15,'Auf muscheltal.de läuft das Angel Fieber: Alle angeln zusammen, jeder Fang zählt!'),('A2',2,.21,0.6,'Und wer holt den ersten KOSMISCHEN Fang?! Extrem selten.'),
('P1',0,.23,0.12,'Der Palast ist LEER! Gesucht: ein Bürgermeister! Eine Woche lang bestimmt der EINE Regel im Spiel!'),('C5',1,.23,0.18,'Egal WAS?!'),('P1b',2,.19,0.4,'Fast. Das letzte Wort hab ich.'),
('P2',2,.23,0.55,'Und eine Palast-Leitung! Die sagt, WANN das Palast-Fest steigt. Mit Event, Erfolgen und seltenen Fischen!'),('P3',1,.23,0.25,'Beide werden ausgelost. Unter allen, die aktiv mitspielen!'),
('B1',2,.24,0.12,'Und was bauen wir als Nächstes? Einen LEUCHTTURM? Schreib DEINE Idee in die Kommentare!'),('B2',1,.23,0.5,'Und dann ab auf muscheltal.de!'),('G1',0,.20,.18,'Hm. Und was macht dieser Knopf?')]
TEMPO=dict(H1=1.04,C1=1.10,C2=1.05,C5=1.0,P1b=1.04,G1=1.12,P1=1.12,P2=1.12,B2=1.12,T7=1.12,E1=1.12);HOCH=dict();AB=dict(P1=.0)
MX=13   # längste Atempause innerhalb einer Zeile (1/100 s)
def eng(x,k=441):
    m=len(x)//k;e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));st=e<np.percentile(e,95)*.05;on=np.where(~st)[0];a,b=max(0,on[0]-2),min(m,on[-1]+6);y=[];i=a
    while i<b:
        j=i
        while j<b and st[j]:j+=1
        if j>i:s=x[i*k:min(j,i+MX)*k].copy();n=min(300,len(s));j-i>MX and s.__setitem__(slice(-n,None),s[-n:]*np.linspace(1,0,n));y.append(s);i=j
        else:y.append(x[i*k:(i+1)*k]);i+=1
    return np.concatenate(y)
al=[np.zeros(0)];t=0;T=dict(lines=[]);N=0
for n,v,lz,p,tx in Z:
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={TEMPO.get(n,1.12)}:pitch={HOCH.get(n,1.)}:pitchq=quality,aresample={SR}" {O}/z.wav',shell=True,check=True)
    x=sf.read(f'{O}/z.wav')[0];x=x[int(AB.get(n,0)*SR):];x=eng(x);r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.tanh(x*lz/r*1.05)/1.05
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
