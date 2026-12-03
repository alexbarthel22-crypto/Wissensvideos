#!/usr/bin/env python3
"""Kamerafahrten (werkzeug/shots.json), Bau-Zeitpunkte (werkzeug/bau.json), Hook-Montage (werkzeug/hook.json)
und Geräusche (script.json → sfx) aus den Wortzeiten. Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
w=lambda lid,word:[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)][0]
def front(x,z,h=52,dz=100):return [[x+45,h,z+dz],[x,6,z]],[[x+15,h-8,z+dz-15],[x,6,z]]
HX,HZ=-358,103   # neue Hütte (welt3d.html?neuhuette=-280,240 findet diesen Platz)
# Hook: 4 schnelle Schnitte, je ein Gebäude der Haupt-Insel baut sich auf (Bild 0 ist schon mitten im Bau)
HKB=[('KOK(O)S',1503,606,52,100,'#7b3fe0','noah_bkr07','Wir brauchen nen Club!! 🪩'),('Kokos-Bad',903,1110,52,100,'#1fb3c8','lotta_jsx','Pool mit Rutsche bitteee 🛝'),
     ('Game Lagoon',903,966,70,95,'#00b8d0','tim.hbr_','Gaming-Shop wär krass 🎮'),('Coco Bay',1203,1466,70,95,'#ff8a3c','elif.ysl','Beach Bar an die Kokos-Küste 🍹')]
n=len(HKB);cl=st('L2')/n;hook=[];B=[];bau={}
for k,(nm,x,z,h,dz,col,u,tx) in enumerate(HKB):
    c=k*cl;hook.append(dict(cut=round(c,3),end=round(c+cl,3),nm=u,col=col,txt=tx));bau[nm]=[round(c-.45,3)]
    a,b=front(x,z,h+14,dz+25);B.append((c,a,b,44,.4))
B+=[(st('L2')-.02,[[-420,260,520],[0,0,60]],[[-200,170,420],[0,0,60]],38,.9),
   (st('L2')+2.2,[[1450,230,1350],[1153,0,930]],[[1300,170,1250],[1153,0,930]],40,.8),
   (st('L3')-.05,[[-150,230,420],[HX,0,HZ]],[[-230,150,280],[HX,0,HZ]],40,.8),
   (en('L3')+.05,[[75,42,-318],[40,10,-400]],[[-75,42,-318],[-40,10,-400]],44,.35)]
BL=[('L7','Meerkauf',50,252,70,85),('L8','Kokos-Bad',903,1110,52,100),('L9','Coco Bay',1203,1466,70,95),('L10','KOK(O)S',1503,606,52,100),('L11','Game Lagoon',903,966,70,95)]
prev=lambda lid:'L'+str(int(lid[1:])-1)
for lid,nm,x,z,h,dz in BL:
    a,b=front(x,z,h,dz);B.append((en(prev(lid))+.05,a,b,44,.35))
B+=[(en('L11')+.05,[[-90,45,165],[-150,6,108]],[[-105,40,152],[-150,6,108]],44,.35),
    (st('L13')-.4,[[310,32,250],[250,6,180]],[[290,28,238],[250,6,180]],44,.35),
    (st('L14')-.4,[[-10,40,262],[-50,6,180]],[[-30,36,250],[-50,6,180]],44,.35),
    (en('L14')+.05,[[-250,160,300],[HX,0,HZ]],[[-300,90,215],[HX,4,HZ]],42,.7),
    (w('L15','folg')-.1,[[HX+40,40,HZ+82],[HX,10,HZ]],[[HX+26,33,HZ+65],[HX,10,HZ]],44,.4),
    (en('L16')+.25,[[HX+26,33,HZ+65],[HX,10,HZ]],[[-450,420,1050],[300,0,300]],42,.9)]
shots=[{"t":round(max(0,t),3),"a":a,"b":b,"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
bau.update({"Porto Pizza":st('L4')+.15,"Boba Beach":en('L4')+.3,"Kiosk Kunterbunt":en('L5')+.3})
for lid,nm,*_ in BL:
    v=en(prev(lid))+.3;bau[nm]=bau[nm]+[v] if nm in bau else v
bau["JOB:Dönerbude"]=w('L12','dönerbude')-.3;bau["JOB:Bäckerei"]=st('L13')-.1;bau["JOB:Tierheim Pfotenkuss"]=st('L14')-.1
bau["HUETTE"]=w('L15','deins')-.1
R=lambda v:[round(x,3) for x in v] if isinstance(v,list) else round(v,3)
(P/'werkzeug/bau.json').write_text(json.dumps({k:R(v) for k,v in bau.items()},ensure_ascii=False,indent=0))
(P/'werkzeug/hook.json').write_text(json.dumps(hook,ensure_ascii=False,indent=0))
# Geräusche: Bass-Schlag bei Bild 0 und „gebaut“, Whoosh-Blitz je Hook-Schnitt, Pops beim Bauen, Funkeln beim Fertigwerden
sf=[{"name":"amb_bett","at":"s01+0.0","volume":0.5},{"name":"impact-bass-1","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":f"s01+{w('L1','gebaut'):.2f}","volume":0.4}]
for k,vv in [(k,x) for k,v in bau.items() for x in (v if isinstance(v,list) else [v])]:
    v=vv;job=k.startswith('JOB');hk=v<st('L2')
    if not job:
        for q in range(4 if hk else 6):sf.append({"name":"fs_pop","at":f"s01+{max(0,v+.12+q*(.18 if hk else .2)):.2f}","volume":0.2})
    sf.append({"name":"sparkle","at":f"s01+{max(0,v+(.35 if job else 1.0)):.2f}","volume":0.3 if not hk else 0.22})
sf.append({"name":"bell","at":f"s01+{w('L15','deins')+1.2:.2f}","volume":0.35})
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Bau',len(bau),'Hook-Schnitt',round(cl,2))
