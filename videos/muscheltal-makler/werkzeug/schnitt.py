#!/usr/bin/env python3
"""Hintergrund assets/bg.mp4 aus fertigen 3D-Aufnahmen (einzug + namen) schneiden, Schnitte auf Wörtern.
Aufruf aus dem Projektordner: python3 werkzeug/schnitt.py <gesamtdauer> assets/hut_abend.mp4 assets/kulinarik.mp4"""
import json,subprocess,sys
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start']
def w(i,s,k=0):
    r=[x['start'] for x in L[i]['words'] if x['display'].lower().startswith(s)];return r[k]
E_,N_=0,1  # Quellen: 0 = einzug, 1 = namen
K_=3  # ruhige Kulinarik-Fahrt (werkzeug/kul: 0 Pizza→Boba→Kiosk, 4.2 Bäckerei)
H_=2  # neue Abendaufnahmen (werkzeug/hut: 0 Hook-Blick, 5 Hütte vorn, 7.5 Orbit, 10 Orbit 2, 12 Schild, 14 Sonnenuntergang)
C=[(0,H_,0),(4.95,H_,14.0),
 (st('L3')-.13,E_,12.58),(w('L3','inselwelt')-.1,E_,5.39),
 (st('L4'),H_,5.0),(w('L4','pfahl')-.1,H_,7.5),(w('L4','stroh')-.1,H_,10.0),(w('L4','namens')-.1,H_,12.0),
 (st('L5'),E_,0.0),(w('L5','palast')-.5,E_,14.9),
 (st('L6'),K_,0.0),(w('L6','bäckerei')-.1,K_,4.2),
 (st('L7'),E_,0.2),(w('L7','strandbar')-.1,N_,28.94),(w('L7','strandbar')+.72,E_,23.14),
 (st('L8'),N_,12.21),(w('L8','handverlesene')-.1,N_,20.07),
 (st('L9'),E_,25.78),(w('L9','ausgebucht')-.1,E_,5.6),
 (st('L10'),E_,27.69),(w('L10','objekte')-.1,N_,32.6),(w('L10','kokosnüssen')-.2,E_,29.6),
 (st('L11'),H_,7.5),(w('L11','kaution')-.1,H_,12.0),
 (st('L12'),H_,5.0),(st('L12')+2.4,E_,48.67),
 (st('L14'),N_,0.0),(st('L14')+3.5,E_,48.67),
 (st('L13'),N_,37.06),(w('L13','zugreifen')-.1,N_,55.9)]
dur=float(sys.argv[1]);C=[(max(0,round(t,3)),s,a) for t,s,a in C]
src=['../muscheltal-einzug/assets/bg.mp4','../muscheltal-namen/assets/bg.mp4',sys.argv[2],sys.argv[3]]
LEN=[52.8,61.6,17.0,7.0]
f=[];lab=[]
for k,(t,s,a) in enumerate(C):
    e=C[k+1][0] if k+1<len(C) else dur
    f.append(f'[{s}:v]trim={a}:{a+e-t:.3f},setpts=PTS-STARTPTS,fps=30[v{k}]');lab.append(f'[v{k}]')
fc=';'.join(f)+';'+''.join(lab)+f'concat=n={len(C)}:v=1:a=0[v]'
for k,(t,s_,a) in enumerate(C):
    e=C[k+1][0] if k+1<len(C) else dur
    if a+e-t>LEN[s_]+.01:print('ZU KURZ',k,round(t,2),s_,a,round(a+e-t,2))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src[0],'-i',src[1],'-i',src[2],'-i',src[3],'-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',str(P/'assets/bg.mp4')],check=True)
print('Schnitte',len(C))
