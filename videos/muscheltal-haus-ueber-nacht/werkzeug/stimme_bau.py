"""Beste Aufnahmen eng schneiden, gleich laut machen, zusammensetzen, exakte Wortzeiten holen -> assets/voice/roh.wav + timings_roh.json. stimme_bau.py <aufnahmen>"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
O=sys.argv[1];SR=44100;T0={}
# Zeile: Aufnahme, Lautheit, Pause danach, Anzeigetext
Z=[('L1',2,.19,.20,'Auf dieser Insel steht jeden Morgen ein neues Haus. Mit jemandem drin.'),('L2',1,.19,.30,'Keiner hat was gehört. Keiner hat was gesehen.'),
('L3',0,.19,.30,'Gestern stand hier noch mein Gartenstuhl. Heute wohnt hier Uwe.'),('L4',2,.19,.35,'Uwe sagt, er wohnt schon immer hier. Uwe hat noch das Preisschild dran.'),
('L5',1,.19,.35,'Ein Haus kam mal falsch rum. Familie Krause sagt, man gewöhnt sich dran.'),('L6',1,.19,.30,'Oma grüßt jetzt jeden Busch. Könnte ja morgen ein Nachbar sein.'),
('L7',1,.19,.40,'Der Postbote hat gekündigt. Am nächsten Morgen wurde er geliefert.'),('L8',1,.19,.30,'Aber wer macht das? Also blieb ich nachts wach. Als Busch.'),('L9',0,.19,.45,'Oma hat mich gegrüßt.'),
('L10',2,.18,.25,'Drei Uhr nachts. Der Sand geht auf. Und da kommen sie. Capybaras! Mit Helm!'),('L11',2,.17,4.30,'Hundert Stück. Kein Wort. Nur Mandarinen.'),
('L12',1,.17,.30,'Der Chef hat eine Liste. Lauter Namen. Alles Leute, die gerade am Handy sitzen.'),('L13',1,.17,.35,'Ganz unten ist noch eine Zeile frei. Er guckt auf die Liste. Er guckt auf mich. Dann guckt er zu DIR.'),
('L14',1,.19,.25,'Dein Haus steht schon. Das Licht ist an. Uwe hat Kuchen gebacken.'),('L15',1,.19,.25,'Folg mir und schreib „Hütte“ in die Kommentare! Dann bauen sie deins, auf muscheltal.de.'),('L16',1,.19,.55,'Und schlaf lieber im Pyjama. Die klopfen nicht an.')]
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
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={dict(L10=1.06,L12=1.06,L13=1.08).get(n,1.05)}:pitchq=quality:formant=preserved,aresample={SR}" {O}/z.wav',shell=True,check=True)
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
