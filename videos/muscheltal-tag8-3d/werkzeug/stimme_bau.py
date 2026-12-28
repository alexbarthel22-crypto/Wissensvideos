"""Beste Aufnahmen eng schneiden, gleich laut machen, zusammensetzen, exakte Wortzeiten holen -> assets/voice/roh.wav + timings_roh.json. stimme_bau.py <aufnahmen>"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
O=sys.argv[1];SR=44100;T0={}
# Zeile: Aufnahme, Lautheit, Pause danach, Anzeigetext
Z=[('H1',1,.31,.45,'WER WILL MUSCHEL-TAL REGIEREN?!'),('H2',2,.26,.12,'EINER von euch! Ab HEUTE! Und weiß es noch NICHT!'),('C1',2,.23,.22,'Ich hab nur den Knopf gedrückt!'),
('L1',2,.24,.30,'143 aktive Spieler! EINE Krone! Cappy, HEBEL!'),('L2',1,.20,.25,'Drei … zwei … eins …'),('C2',2,.19,1.30,'Ich kann nicht hinsehen!'),('L3',1,.29,.25,'SOFIE!!!'),('L4',5,.24,.30,'Du bestimmst eine Woche lang EINE Regel im Spiel! Bitte melde dich DRINGEND bei uns!'),
('P1',1,.23,.45,'Und wer leitet den Palast? … Sie klemmt!'),('C3',0,.22,1.0,'Ich mach das.'),('P2',1,.29,.22,'LUCIA!!!'),('P3',0,.24,.35,'Du bestimmst, WANN das Palast-Fest steigt! Auch du: Melde dich DRINGEND!'),
('T1',1,.24,.25,'Und Ilvanas Wunsch wird wahr: ein TENNISPLATZ! Mit Ilvana als Trainerin!'),('T2',5,.23,.35,'Spiel selbst mit! Knack den Rekord! Aber hinterm Netz … wartet ER.'),('T3',1,.19,.70,'Señor Smash. Seit 1985 … UNGESCHLAGEN.'),('C4',0,.18,.25,'Und wer IST das?'),('T4',0,.20,.35,'Finde es raus. Auf dem Tennisplatz.'),
('W1',5,.24,.30,'Celine macht Live-Musik an der Strandbar! Talia kommt ins Golden Pearl! Und Johanna ins Tierheim! … Johanna?'),('E1',1,.23,.15,'Und welcher deiner Freunde soll das alles mit dir erleben und direkt NEBEN dich ziehen? Markier ihn oder sie!'),('E2',0,.24,.35,'Und dann ab auf muscheltal.de!'),('C5',2,.19,.65,'Ähm … wem gehört der Ball?')]
TEMPO=dict(H1=1.08,H2=1.13,L2=1.12,L3=1.08,P2=1.08,C3=1.04,C2=1.08,C4=1.08,C5=1.2,T3=1.14,T4=1.12,T1=1.17,E1=1.18,W1=1.17,L1=1.16);HOCH=dict();AB=dict()
MXZ=dict(L2=48,T3=30,T2=24,P1=30,W1=16,C5=22)
MX=13   # längste Atempause innerhalb einer Zeile (1/100 s)
def eng(x,k=441,MX=13):
    m=len(x)//k;e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));st=e<np.percentile(e,95)*.05;on=np.where(~st)[0];a,b=max(0,on[0]-2),min(m,on[-1]+6);y=[];i=a
    while i<b:
        j=i
        while j<b and st[j]:j+=1
        if j>i:s=x[i*k:min(j,i+MX)*k].copy();n=min(300,len(s));j-i>MX and s.__setitem__(slice(-n,None),s[-n:]*np.linspace(1,0,n));y.append(s);i=j
        else:y.append(x[i*k:(i+1)*k]);i+=1
    return np.concatenate(y)
al=[np.zeros(0)];t=0;T=dict(lines=[]);N=0
for n,v,lz,p,tx in Z:
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={TEMPO.get(n,1.16)}:pitch={HOCH.get(n,1.)}:pitchq=quality,aresample={SR}" {O}/z.wav',shell=True,check=True)
    x=sf.read(f'{O}/z.wav')[0];x=x[int(AB.get(n,0)*SR):];x=eng(x,MX=MXZ.get(n,13));r=np.sqrt((x[np.abs(x)>.02]**2).mean());x=np.tanh(x*lz/r*1.05)/1.05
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
