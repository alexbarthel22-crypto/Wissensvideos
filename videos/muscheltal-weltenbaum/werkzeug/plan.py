#!/usr/bin/env python3
"""Kamerafahrten (werkzeug/shots.json), Bau (bau.json), Zusatz-Query (query.txt: Auftauchen + Wachsen), Winter-Herz-Abschnitt (winter.json), Geräusche.
Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)];return r[k] if r else L[lid]['start']
X,Z=2250,-300;HX,HZ=-358,103;AX,AZ=2125,-295;GX,GZ=2034,996
AUF=st('L3')+.1
B=[(0,[[X+80,300,Z+300],[X,0,Z]],[[X+50,190,Z+190],[X,0,Z]],42,.4),
   (w('L1','aber')-.04,[[X+30,40,Z+70],[X,8,Z]],[[X+12,13,Z+28],[X,9,Z]],44,.35),
   (st('L2')-.02,[[X-12,11,Z+22],[X,9,Z]],[[X-20,14,Z+30],[X,9,Z]],44,.35),
   (st('L3')-.02,[[X+190,110,Z+230],[X,0,Z]],[[X+150,85,Z+185],[X,0,Z]],42,.4),
   (st('L4')-.02,[[X-150,250,Z+250],[X,0,Z]],[[X-300,430,Z+430],[X,0,Z]],42,.5),
   (st('L5')-.02,[[X,48,Z+205],[X,4,Z+40]],[[X,30,Z+85],[X,6,Z]],44,.35),
   (st('L6')-.02,[[X+26,13,Z+32],[X,13,Z]],[[X-22,13,Z+34],[X,13,Z]],44,.35),
   (st('L7')-.02,[[AX-60,40,AZ+110],[AX,3,AZ]],[[AX-30,30,AZ+75],[AX,3,AZ]],44,.4),
   (st('L8')-.02,[[2700,700,700],[900,0,0]],[[2500,620,600],[900,0,0]],40,.6),
   (w('L8','haupt')-.04,[[-420,260,520],[0,0,60]],[[-250,180,430],[0,0,60]],38,.6),
   (w('L8','kokos')-.04,[[1450,230,1350],[1153,0,930]],[[1320,180,1260],[1153,0,930]],40,.6),
   (w('L8','golden')-.04,[[GX+130,110,GZ+230],[GX,10,GZ]],[[GX+70,85,GZ+180],[GX,10,GZ]],42,.5),
   (w('L8','sunken')-.04,[[1370,80,-320],[1300,15,-490]],[[1335,62,-370],[1300,15,-490]],42,.5),
   (w('L8','drei')-.04,[[1950,740,-450],[976,0,-1693]],[[1850,660,-560],[976,0,-1693]],40,.5),
   (st('L9')-.02,[[X,95,Z+170],[X,5,Z]],[[X,95,Z+170],[X,5,Z]],44,.35),   # Platzhalter – Winter-Herz-Bilder
   (en('L9')+.15,[[X,25,Z+95],[X,22,Z]],[[X,40,Z+125],[X,30,Z]],44,.35),
   (st('L11')-.02,[[X+10,40,Z+110],[X,32,Z]],[[X,48,Z+70],[X,80,Z]],44,.4),
   (st('L12')-.02,[[-250,160,300],[HX,0,HZ]],[[-300,90,215],[HX,4,HZ]],42,.7),
   (w('L12','eine')-.1,[[HX+40,40,HZ+82],[HX,10,HZ]],[[HX+26,33,HZ+65],[HX,10,HZ]],44,.4),
   (st('L13')-.1,[[HX+26,33,HZ+65],[HX,10,HZ]],[[-450,420,1050],[300,0,300]],42,.9)]
shots=[{"t":round(max(0,t),3),"a":a,"b":b,"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
(P/'werkzeug/bau.json').write_text(json.dumps({"HUETTE":round(w('L12','eine')-.1,3)}))
(P/'werkzeug/query.txt').write_text('wbst=1&wbauf=-50,%.3f&wbgrow=%.3f,%.3f,1,3'%(AUF,w('L10','mit'),en('L10')+.2))
(P/'werkzeug/winter.json').write_text(json.dumps({"a":round(st('L9')-.02,3),"b":round(en('L9')+.15,3)}))
sf=[{"name":"amb_bett","at":"s01+0.0","volume":0.5},{"name":"impact-bass-1","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":f"s01+{w('L1','geheimnis'):.2f}","volume":0.45},
    {"name":"sparkle","at":f"s01+{w('L1','geheimnis')+.1:.2f}","volume":0.3},
    {"name":"amb_wellen","at":f"s01+{AUF:.2f}","volume":0.5},{"name":"impact-bass-1","at":f"s01+{AUF+.2:.2f}","volume":0.3},{"name":"sparkle","at":f"s01+{AUF+2.5:.2f}","volume":0.3}]
for k in range(8):sf.append({"name":"fs_pop","at":f"s01+{AUF+1.2+k*.18:.2f}","volume":0.18})
for lid,wd in [('L8','haupt'),('L8','kokos'),('L8','golden'),('L8','sunken'),('L8','drei')]:sf.append({"name":"fs_pop","at":f"s01+{w(lid,wd):.2f}","volume":0.25})
sf+=[{"name":"fs_pop","at":f"s01+{st('L4'):.2f}","volume":0.25},{"name":"sparkle","at":f"s01+{w('L6','winzig'):.2f}","volume":0.25},
     {"name":"amb_glocken","at":f"s01+{st('L9'):.2f}","volume":0.35},{"name":"sparkle","at":f"s01+{w('L10','wachsen'):.2f}","volume":0.35},
     {"name":"impact-bass-1","at":f"s01+{w('L11','geheim'):.2f}","volume":0.45},{"name":"bell","at":f"s01+{w('L12','namen')+.3:.2f}","volume":0.35}]
for k in range(6):sf.append({"name":"fs_pop","at":f"s01+{w('L12','eine')+.05+k*.2:.2f}","volume":0.2})
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Ende',round(en('L13'),2))
