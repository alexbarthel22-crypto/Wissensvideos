#!/usr/bin/env python3
"""Kamerafahrten (werkzeug/shots.json), Bau-Zeitpunkte (werkzeug/bau.json), Zusatz-Query (werkzeug/query.txt: Baumstufe + Wachsen),
Winter-Herz-Abschnitt (werkzeug/winter.json) und Geräusche (script.json → sfx). Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)];return r[k] if r else L[lid]['start']
X,Z=2250,-300           # Weltenbaum (Mitte der Insel)
HX,HZ=-358,103          # neue Hütte (welt3d.html?neuhuette=-280,240)
AX,AZ=2125,-295         # Angelsteg Weltenbaum (Mitte)
B=[(0,[[X+80,260,Z+260],[X,4,Z]],[[X+18,40,Z+65],[X,6,Z]],44,.3),
   (w('L1','und')-.04,[[X+20,15,Z+40],[X,10,Z]],[[X+10,11,Z+24],[X,9,Z]],44,.35),
   (st('L2')-.02,[[X-12,11,Z+22],[X,9,Z]],[[X-20,14,Z+30],[X,9,Z]],44,.35),
   (st('L3')-.02,[[X-560,190,Z+150],[X,0,Z]],[[X-330,150,Z+190],[X,0,Z]],40,.6),
   (w('L3','muschel')-.04,[[X+60,55,Z+250],[X,5,Z+90]],[[X+35,42,Z+200],[X,5,Z+80]],42,.45),
   (st('L4')-.02,[[X,95,Z+170],[X,5,Z]],[[X+12,22,Z+48],[X,7,Z]],44,.4),
   (st('L5')-.02,[[X+26,13,Z+32],[X,13,Z]],[[X-22,13,Z+34],[X,13,Z]],44,.35),
   (st('L6')-.02,[[X,30,Z+45],[X,5,Z]],[[X,170,Z+110],[X,0,Z]],42,.5),
   (st('L7')-.02,[[AX-60,40,AZ+110],[AX,3,AZ]],[[AX-30,30,AZ+75],[AX,3,AZ]],44,.4),
   (st('L8')-.02,[[AX-70,12,AZ-10],[AX+20,6,AZ]],[[AX-55,10,AZ+15],[AX+20,6,AZ]],44,.35),
   (st('L9')-.02,[[440,40,210],[400,3,135]],[[420,35,190],[400,3,135]],44,.35),
   (st('L10')-.02,[[470,25,100],[420,2,140]],[[455,20,120],[420,2,140]],44,.35),
   (st('L11')-.02,[[310,32,250],[250,6,180]],[[290,28,238],[250,6,180]],44,.35),
   (st('L12')-.02,[[60,70,500],[0,3,380]],[[40,60,480],[0,3,380]],44,.35),
   (st('L13')-.02,[[X,95,Z+170],[X,5,Z]],[[X,95,Z+170],[X,5,Z]],44,.35),   # Platzhalter – Winter-Herz-Bilder kommen aus dem Winter-Herz-Video
   (en('L13')+.15,[[X,25,Z+95],[X,22,Z]],[[X,40,Z+125],[X,30,Z]],44,.35),
   (st('L15')-.02,[[X+10,40,Z+110],[X,32,Z]],[[X,48,Z+70],[X,80,Z]],44,.4),
   (st('L16')-.02,[[-250,160,300],[HX,0,HZ]],[[-300,90,215],[HX,4,HZ]],42,.7),
   (w('L16','eine')-.1,[[HX+40,40,HZ+82],[HX,10,HZ]],[[HX+26,33,HZ+65],[HX,10,HZ]],44,.4),
   (st('L17')-.1,[[HX+26,33,HZ+65],[HX,10,HZ]],[[-450,420,1050],[300,0,300]],42,.9)]
shots=[{"t":round(max(0,t),3),"a":a,"b":b,"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
(P/'werkzeug/bau.json').write_text(json.dumps({"HUETTE":round(w('L16','eine')-.1,3)}))
(P/'werkzeug/query.txt').write_text('wbst=1&wbgrow=%.3f,%.3f,1,3'%(en('L13')+.6,en('L14')+.1))
(P/'werkzeug/winter.json').write_text(json.dumps({"a":round(st('L13')-.02,3),"b":round(en('L13')+.15,3)}))
sf=[{"name":"amb_bett","at":"s01+0.0","volume":0.5},{"name":"impact-bass-1","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":f"s01+{w('L1','etwas'):.2f}","volume":0.4},
    {"name":"sparkle","at":f"s01+{w('L1','etwas')+.1:.2f}","volume":0.3}]
for lid in ['L3','L7','L9','L10','L11','L12']:sf.append({"name":"fs_pop","at":f"s01+{st(lid):.2f}","volume":0.25})
sf+=[{"name":"fs_pop","at":f"s01+{w('L5','gießen'):.2f}","volume":0.3},{"name":"sparkle","at":f"s01+{w('L5','muscheln'):.2f}","volume":0.3},
     {"name":"sparkle","at":f"s01+{w('L7','8'):.2f}","volume":0.25},{"name":"sparkle","at":f"s01+{w('L12','muscheln'):.2f}","volume":0.3},
     {"name":"amb_glocken","at":f"s01+{st('L13'):.2f}","volume":0.35},{"name":"impact-bass-1","at":f"s01+{w('L15','geheim'):.2f}","volume":0.45},
     {"name":"sparkle","at":f"s01+{en('L13')+.7:.2f}","volume":0.3},{"name":"bell","at":f"s01+{w('L16','namen')+.3:.2f}","volume":0.35}]
for k in range(6):sf.append({"name":"fs_pop","at":f"s01+{w('L16','eine')+.05+k*.2:.2f}","volume":0.2})
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Ende',round(en('L17'),2))
