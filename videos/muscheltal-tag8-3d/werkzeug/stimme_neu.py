"""Fassung 2: neue Sätze bildgenau in die fertige Tonspur einsetzen, damit alle übrigen Szenen gleich bleiben.
stimme_neu.py <roh_alt.wav> <timings_alt.json> <schnitt_alt.json> <aufnahmen>  -> assets/voice/roh.wav, timings_roh.json, werkzeug/schnitt.json"""
import sys,json,subprocess,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
A,TJ,SJ,O=sys.argv[1:];SR=44100;x,_=sf.read(A);T=json.load(open(TJ));RE=json.load(open(SJ))['reihe'];LI={l['id']:l for l in T['lines']};C={};q=0
for a,_,n in RE:C[a]=q;q+=n
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
def eng(x,k=441,MX=13):
    m=len(x)//k;e=np.sqrt((x[:m*k].reshape(m,k)**2).mean(1));st=e<np.percentile(e,95)*.05;on=np.where(~st)[0];a,b=max(0,on[0]-2),min(m,on[-1]+6);y=[];i=a
    while i<b:
        j=i
        while j<b and st[j]:j+=1
        if j>i:y.append(x[i*k:min(j,i+MX)*k]);i=j
        else:y.append(x[i*k:(i+1)*k]);i+=1
    return np.concatenate(y)
def nimm(n,v,tempo,lz):
    subprocess.run(f'ffmpeg -y -loglevel error -i {O}/{n}_{v}.wav -af "rubberband=tempo={tempo}:pitchq=quality,aresample={SR}" {O}/z.wav',shell=True,check=True);y=eng(sf.read(f'{O}/z.wav')[0]);r=np.sqrt((y[np.abs(y)>.02]**2).mean());return np.tanh(y*lz/r*1.05)/1.05
def zeiten(y,tx):
    a=np.concatenate([np.zeros(6400),resample_poly(y,160,441),np.zeros(6400)]).astype(np.float32);W=[w for s in M.transcribe(a,language='de',word_timestamps=True,beam_size=5,initial_prompt=tx)[0] for w in s.words];print([(w.word,round(w.start-.4,2)) for w in W],round(len(y)/SR,2));return [max(0,w.start-.4) for w in W]
def zeile(i,tx,st,t0,d):   # Startzeiten -> Wörter
    w=tx.split();assert len(w)==len(st),(w,st);st=[0.]+list(st[1:]);en=st[1:]+[d];return dict(id=i,start=round(t0,3),end=round(t0+d,3),text=tx,words=[dict(display=a,text=a,group=0,start=round(t0+p,3),end=round(t0+e,3)) for a,p,e in zip(w,st,en)])
V=json.loads(open('werkzeug/neu.json').read())
# 1 Hook: gleiche Länge wie vorher
h=nimm('H1',V['H1'][0],V['H1'][1],.31);tx='WER REGIERT MUSCHEL-TAL?!';d0=LI['H1']['end'];assert len(h)/SR<=d0+.08,len(h)/SR
z=zeiten(h,'Wer regiert Muscheltal?');x[:int((d0+.1)*SR)]=0;x[:len(h)]=h;H=zeile('H1',tx,z[:3],0.,len(h)/SR)
# 2 „ALLE aktiven Spieler!“ in die Lücke vor „EINE Krone“
l=LI['L1'];e0=[w for w in l['words'] if w['display']=='EINE'][0]['start'];y=nimm('L1',V['L1'][0],V['L1'][1],.24);z=zeiten(y,'Alle aktiven Spieler! Eine Krone! Cappy, Hebel!');k=int((z[3]-.03)*SR);y=y[:k];y=eng(y);pl=e0-.05-l['start'];print('Platz',round(pl,2),'neu',round(len(y)/SR,2))
if len(y)/SR>pl-.05:sf.write(f'{O}/y.wav',y,SR);subprocess.run(f'ffmpeg -y -loglevel error -i {O}/y.wav -af "rubberband=tempo={len(y)/SR/(pl-.05)}:pitchq=quality" -ar {SR} {O}/y2.wav',shell=True,check=True);y=sf.read(f'{O}/y2.wav')[0]
y[-600:]*=np.linspace(1,0,600);f=len(y)/k if k else 1;a=int((l['start']-.02)*SR);b=int((e0-.045)*SR);x[a:b]=0;off=max(0,pl-len(y)/SR-.10);i0=int((l['start']+off)*SR);x[i0:i0+len(y)]=y[:b-i0] if i0+len(y)>b else y
neu=zeile('L1x','ALLE aktiven Spieler!',[0]+[q*len(y)/k for q in z[1:3]],l['start']+off,len(y)/SR)['words'];l['words']=neu+[w for w in l['words'] if w['start']>=e0-.001];l['start']=neu[0]['start'];l['text']='ALLE aktiven Spieler! EINE Krone! Cappy, HEBEL!'
# 3 Erklärung zwischen a3 und b1, ganze Bildzahl
i1=nimm('I1',V['I1'][0],V['I1'][1],.25);txi='Muschel-Tal ist eine Insel zum Mitspielen: Jeder Follower bekommt hier seine EIGENE Hütte!';zi=zeiten(i1,'Muscheltal ist eine Insel zum Mitspielen: Jeder Follower bekommt hier seine eigene Hütte!');V0=.10;K=int(np.ceil((V0+len(i1)/SR+.22)*24));s=C['b1'];cut=round(s/24*SR)
# 4 Schluss: statt des Balls führt der letzte Satz direkt in die Hook zurück
e3=nimm('E3',V['E3'][0],V['E3'][1],.23);ze=zeiten(e3,'Bleibt nur noch eine Frage');f3=C['f3'];NF=int(np.ceil((.22+len(e3)/SR+.34)*24));NF=max(NF,58)
ein=np.zeros(round((s+K)/24*SR)-cut);p=int(V0*SR);ein[p:p+len(i1)]=i1;ende=np.zeros(round((f3+K+NF)/24*SR)-round((f3+K)/24*SR));p=int((NF/24-.34-len(e3)/SR)*SR);ende[p:p+len(e3)]=e3
y=np.concatenate([x[:cut],ein,x[cut:round(f3/24*SR)],ende]);sf.write('assets/voice/roh.wav',y,SR)
L=[]
for g in T['lines']:
    if g['id']=='H1':L.append(H);continue
    if g['id']=='C5':continue
    if g['id']=='L1':L.append(zeile('I1',txi,zi,s/24+V0,len(i1)/SR))
    if g['start']>s/24:
        g['start']=round(g['start']+K/24,3);g['end']=round(g['end']+K/24,3)
        for w in g['words']:w['start']=round(w['start']+K/24,3);w['end']=round(w['end']+K/24,3)
    L.append(g)
L.append(zeile('E3','Bleibt nur noch EINE Frage …'.replace(' …',''),ze,(f3+K+NF)/24-.34-len(e3)/SR,len(e3)/SR));T['lines']=L;T['duration']=round((f3+K+NF)/24,3);json.dump(T,open('assets/voice/timings_roh.json','w'),ensure_ascii=False,indent=1)
m=round((zi[7]+V0-.06)*24);R=[]
for a,_,n in RE:
    if a=='b1':R+=[['i1',0,m],['i2',0,K-m]]
    R.append([a,0,NF if a=='f3' else n])
json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print('Dauer',T['duration'],'i1',m,'i2',K-m,'f3',NF)
for l in L[:5]+L[-2:]:print(l['id'],' '.join(f"{w['display']}@{w['start']:.2f}" for w in l['words']))
