#!/usr/bin/env python3
"""Hintergrund assets/bg.mp4 aus fertigen 3D-Aufnahmen (einzug + namen) schneiden, Schnitte auf Wörtern.
Aufruf aus dem Projektordner: python3 werkzeug/schnitt.py <gesamtdauer>"""
import json,subprocess,sys
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start']
def w(i,s,k=0):
    r=[x['start'] for x in L[i]['words'] if x['display'].lower().startswith(s)];return r[k]
E_,N_=0,1  # Quellen: 0 = einzug, 1 = namen
C=[(0,E_,46.32),(w('L1','klick')-.1,E_,1.45),(w('L1','klick')+.9,E_,46.9),
 (st('L2'),N_,.3),
 (st('L3'),E_,12.58),(w('L3','inselwelt')-.1,E_,5.39),
 (st('L4'),E_,9.0),(w('L4','namensschild')-.1,E_,11.61),(w('L4','namensschild')+.85,N_,15.39),
 (st('L5'),E_,0.0),(w('L5','palast')-.5,E_,14.9),
 (st('L6'),E_,18.54),(w('L6','pizza')-.08,E_,19.64),(w('L6','boba')-.08,E_,20.01),(w('L6','kiosk')-.08,E_,20.37),(w('L6','bäckerei')-.08,E_,21.3),
 (st('L7'),E_,0.2),(w('L7','strandbar')-.1,N_,28.94),(w('L7','strandbar')+.72,E_,23.14),
 (st('L8'),N_,12.21),(w('L8','handverlesene')-.1,N_,20.07),
 (st('L9'),E_,25.78),(w('L9','ausgebucht')-.1,E_,5.6),
 (st('L10'),E_,27.69),(w('L10','objekte')-.1,N_,32.6),(w('L10','kokosnüssen')-.2,E_,29.6),
 (st('L11'),E_,33.94),(w('L11','kaution')-.1,N_,15.39),
 (st('L12'),E_,32.44),
 (st('L13'),N_,37.06),(w('L13','zugreifen')-.1,N_,7.81),
 (st('L14'),N_,56.0)]
dur=float(sys.argv[1]);C=[(max(0,round(t,3)),s,a) for t,s,a in C]
src=['../muscheltal-einzug/assets/bg.mp4','../muscheltal-namen/assets/bg.mp4']
f=[];lab=[]
for k,(t,s,a) in enumerate(C):
    e=C[k+1][0] if k+1<len(C) else dur
    f.append(f'[{s}:v]trim={a}:{a+e-t:.3f},setpts=PTS-STARTPTS,fps=30[v{k}]');lab.append(f'[v{k}]')
fc=';'.join(f)+';'+''.join(lab)+f'concat=n={len(C)}:v=1:a=0[v]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src[0],'-i',src[1],'-filter_complex',fc,'-map','[v]','-r','30','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',str(P/'assets/bg.mp4')],check=True)
print('Schnitte',len(C))
