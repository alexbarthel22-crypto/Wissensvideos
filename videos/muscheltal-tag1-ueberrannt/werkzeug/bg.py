#!/usr/bin/env python3
"""assets/bg.mp4 aus Ausschnitten von muscheltal-spielstart-heute/assets/bg.mp4, an Zeilenanfänge gekoppelt."""
import json,subprocess
from pathlib import Path
P=Path(__file__).resolve().parent.parent
L={l['id']:l for l in json.loads((P/'assets/voice/timings.json').read_text())['lines']}
s=lambda i:L[i]['start']; END=L['L11']['end']+1.2
src=str(P.parent/'muscheltal-spielstart-heute/assets/bg.mp4')
cuts=[(0,0),(s('L1'),44),(s('L1')+2.7,21),(s('L2'),30),(s('L8'),26),(s('L9'),0),(s('L11'),36),(s('L11')+2.3,47)]
inp=[];fc=''
for i,(t,a) in enumerate(cuts):
    d=(cuts[i+1][0] if i+1<len(cuts) else END)-t
    inp+=['-ss',str(a),'-t',f'{d:.3f}','-i',src];fc+=f'[{i}:v]setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{i}];'
fc+=''.join(f'[v{i}]' for i in range(len(cuts)))+f'concat=n={len(cuts)}:v=1:a=0[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',fc,'-map','[o]','-c:v','libx264','-crf','18','-preset','fast','-an',str(P/'assets/bg.mp4')],check=True)
print('bg ok')
