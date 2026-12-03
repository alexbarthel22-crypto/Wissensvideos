#!/usr/bin/env python3
"""Kamerafahrten (werkzeug/shots.json) und Bau-Zeitpunkte (werkzeug/bau.json) aus den Wortzeiten.
Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
w=lambda lid,word:[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)][0]
def front(x,z,h=52,dz=100):return [[x+45,h,z+dz],[x,6,z]],[[x+15,h-8,z+dz-15],[x,6,z]]
HX,HZ=-358,103   # neue Hütte (welt3d.html?neuhuette=-280,240 findet diesen Platz)
B=[(0,[[150,330,950],[0,0,40]],[[60,230,700],[0,0,40]],38,1),
   (en('L1')+.1,[[-420,260,520],[0,0,60]],[[-200,170,420],[0,0,60]],38,.9),
   (st('L2')+2.4,[[400,300,500],[1153,0,930]],[[700,220,560],[1153,0,930]],40,.9),
   (en('L2')+.05,[[70,75,-335],[42,6,-398]],[[-70,75,-335],[-42,6,-398]],44,.35)]
BL=[('L6','Meerkauf',50,252,70,85),('L7','Kokos-Bad',903,1110,52,100),('L8','Coco Bay',1203,1466,70,95),('L9','KOK(O)S',1503,606,52,100),('L10','Game Lagoon',903,966,70,95),('L11','Coast & Cotton',1603,894,62,100)]
for lid,nm,x,z,h,dz in BL:
    a,b=front(x,z,h,dz);B.append((en('L'+str(int(lid[1:])-1))+.05,a,b,44,.35))
B+=[(en('L11')+.05,[[-90,45,165],[-150,6,108]],[[-105,40,152],[-150,6,108]],44,.35),
    (st('L13')-.4,[[310,32,250],[250,6,180]],[[290,28,238],[250,6,180]],44,.35),
    (st('L14')-.4,[[-10,40,262],[-50,6,180]],[[-30,36,250],[-50,6,180]],44,.35),
    (en('L14')+.05,[[-250,160,300],[HX,0,HZ]],[[-300,90,215],[HX,4,HZ]],42,.7),
    (st('L16')-.35,[[HX+40,40,HZ+82],[HX,10,HZ]],[[HX+26,33,HZ+65],[HX,10,HZ]],44,.4),
    (en('L16')+.25,[[HX+26,33,HZ+65],[HX,10,HZ]],[[-450,420,1050],[300,0,300]],42,.9)]
shots=[{"t":round(t,3),"a":a,"b":b,"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
bau={"Porto Pizza":st('L3')+.2,"Boba Beach":en('L3')+.35,"Kiosk Kunterbunt":en('L4')+.35}
for lid,nm,*_ in BL:bau[nm]=en('L'+str(int(lid[1:])-1))+.35
bau["JOB:Dönerbude"]=w('L12','dönerbude')-.3;bau["JOB:Bäckerei"]=st('L13')-.1;bau["JOB:Tierheim Pfotenkuss"]=st('L14')-.1
bau["HUETTE"]=st('L16')-.15
(P/'werkzeug/bau.json').write_text(json.dumps({k:round(v,3) for k,v in bau.items()},ensure_ascii=False,indent=0))
print('Shots',len(shots),'Bau',len(bau))
