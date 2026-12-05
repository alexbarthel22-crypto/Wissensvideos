#!/usr/bin/env python3
"""Kamerafahrten (werkzeug/shots.json), Bau der neuen Kokos-Hütte (bau.json), Zusatz-Query (query.txt), Geräusche.
Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)];return r[k] if r else L[lid]['start']
NX,NZ=790,950            # neue Kokos-Hütte „@dein.name“ (welt3d ?neukokos)
GX,GZ=803,1034           # goldene Kokos-Hütte Nr. 1.000
KX,KZ=1153,930           # Kokos-Küste Mitte
BAU=w('L1','du')-.05   # Hütte wächst auf „du hier“
B=[(0,[[KX-170,110,KZ+250],[KX-40,0,KZ+30]],[[KX-140,90,KZ+205],[KX-40,0,KZ+30]],42,.45),
   (BAU-.02,[[NX+30,20,NZ+82],[NX-9,30,NZ]],[[NX+27,19,NZ+74],[NX-9,30,NZ]],42,.35),
   (st('L2')-.02,[[GX-40,26,GZ+70],[GX,8,GZ]],[[GX-22,19,GZ+50],[GX,8,GZ]],42,.35),
   (st('L3')-.02,[[2700,760,800],[700,0,200]],[[2350,620,700],[700,0,200]],40,.6),
   (st('L4')-.02,[[-420,260,520],[0,0,60]],[[-300,190,450],[0,0,60]],38,.6),
   (w('L4','namen')-.04,[[NX+14,24,NZ+34],[NX,20,NZ]],[[NX+8,23,NZ+27],[NX,19,NZ]],44,.3),
   (st('L5')-.02,[[1750,560,1750],[450,0,350]],[[1600,500,1600],[450,0,350]],40,.5),
   (st('L6')-.02,[[0,560,330],[0,0,10]],[[0,500,250],[0,0,10]],40,.5),
   (st('L7')-.02,[[KX+300,230,KZ+420],[KX,0,KZ]],[[KX+170,180,KZ+330],[KX,0,KZ]],40,.6),
   (st('L8')-.02,[[NX+22,12,NZ+40],[NX,7,NZ]],[[NX+14,10,NZ+30],[NX,7,NZ]],44,.35),
   (w('L8','mit')-.04,[[NX+4,7,NZ+24],[NX+1,5,NZ+6]],[[NX+10,24,NZ+26],[NX,14,NZ]],44,.35),
   (st('L9')-.02,[[NX+70,16,NZ+60],[NX-30,4,NZ-30]],[[NX+40,14,NZ+30],[NX-50,4,NZ-50]],44,.4),
   (st('L10')-.02,[[KX+900,900,KZ+1100],[KX-200,0,KZ]],[[KX+800,820,KZ+1000],[KX-200,0,KZ]],40,.6),
   (w('L10','fliegt')-.1,[[NX+500,620,NZ+800],[NX,0,NZ]],[[NX+30,26,NZ+62],[NX,10,NZ]],42,.4),
   (st('L11')-.02,[[NX+24,22,NZ+52],[NX,10,NZ]],[[NX+16,20,NZ+40],[NX,10,NZ]],42,.35),
   (st('L12')-.02,[[GX+60,40,GZ+90],[GX,8,GZ]],[[GX+20,22,GZ+56],[GX,8,GZ]],42,.35),
   (st('L13')-.02,[[GX+20,24,GZ+56],[GX,8,GZ]],[[GX+260,330,GZ+520],[KX-120,0,KZ]],42,.6),
   (st('L14')-.02,[[NX+60,40,NZ+110],[NX,10,NZ]],[[NX+30,25,NZ+64],[NX,10,NZ]],42,.35),
   (st('L15')-.02,[[NX+30,25,NZ+64],[NX,10,NZ]],[[2600,900,1500],[700,0,300]],42,.7)]
shots=[{"t":round(max(0,t),3),"a":a,"b":b,"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
(P/'werkzeug/bau.json').write_text(json.dumps({"KHUETTE":round(BAU,3)}))
(P/'werkzeug/query.txt').write_text('goldschild=0&neukokos=%d,%d'%(NX,NZ))
sf=[{"name":"amb_wellen","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":"s01+0.0","volume":0.5},
    {"name":"impact-bass-1","at":f"s01+{w('L1','hier'):.2f}","volume":0.45},{"name":"sparkle","at":f"s01+{w('L1','hier')+.1:.2f}","volume":0.35}]
for k in range(6):sf.append({"name":"fs_pop","at":f"s01+{BAU+.05+k*.16:.2f}","volume":0.2})
def ev(n,lid,wd,v=.3,k=0):sf.append({"name":n,"at":f"s01+{w(lid,wd,k):.2f}","volume":v})
ev('sparkle','L2','goldene',.35);ev('fs_pop','L3','muschel',.25);ev('fs_pop','L4','hütte',.25);ev('bell','L4','namen',.3)
ev('impact-bass-1','L5','830',.4);ev('impact-bass-1','L6','voll',.45);ev('fs_pop','L7','kokos',.25);ev('fs_pop','L7','341',.3)
ev('fs_pop','L8','kokosnüsse',.3);ev('fs_pop','L9','echte',.25);ev('fs_pop','L10','muscheltal',.3);ev('sparkle','L10','fliegt',.3)
ev('impact-bass-1','L11','zieht',.45);ev('sparkle','L12','goldene',.35);ev('impact-bass-1','L12','1.000',.5);ev('bell','L12','1.000',.3)
ev('fs_pop','L13','170',.3);ev('fs_pop','L14','folg',.3);ev('bell','L14','hier',.3);ev('sparkle','L15','open',.4);ev('impact-bass-1','L15','open',.35)
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Bau',round(BAU,2),'Ende',round(en('L15'),2))
