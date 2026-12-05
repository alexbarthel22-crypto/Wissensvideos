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
HX,HZ=-358,105           # neue Hütte „@dein.name“ auf der Haupt-Insel (welt3d ?neuhuette)
GX,GZ=803,1034           # goldene Kokos-Hütte Nr. 1.000
KX,KZ=1153,930           # Kokos-Küste Mitte
BAU=w('L1','du')-.05     # Hütte wächst auf „du hier“
HUT=[[HX+10,17,HZ+73],[HX,27,HZ]]
B=[(0,[[150,150,560],[0,0,250]],[[120,120,500],[0,0,250]],40,.4),
   (BAU-.02,[[HX+12,18,HZ+82],[HX,27,HZ]],HUT,42,.35),
   (st('L2')-.02,{'c':[GX,8,GZ],'a0':-1.1,'a1':.35,'r0':80,'r1':52,'h0':30,'h1':19},None,42,.35),
   (st('L3')-.02,[[-420,260,520],[0,0,60]],[[-300,190,450],[0,0,60]],38,.6),
   (st('L4')-.02,[[-250,22,230],[-330,6,120]],[[-270,20,205],[-330,6,120]],44,.35),
   (w('L4','namen')-.04,[[HX+4,29,HZ+40],[HX,28,HZ-2]],[[HX+3,29,HZ+33],[HX,28,HZ-2]],44,.3),
   (st('L5')-.02,[[1750,560,1750],[450,0,350]],[[1600,500,1600],[450,0,350]],40,.5),
   (st('L6')-.02,[[0,45,190],[0,18,0]],[[0,30,120],[0,14,0]],42,.3),
   (st('L7')-.02,[[0,70,-250],[0,5,-403]],[[0,55,-280],[0,5,-403]],42,.4),
   (w('L7','pizza')-.04,[[52,20,-345],[42,9,-403]],[[50,18,-352],[42,9,-403]],44,.3),
   (w('L7','boba')-.04,[[0,20,-345],[0,9,-403]],[[0,18,-352],[0,9,-403]],44,.3),
   (w('L7','kiosk')-.04,[[-42,20,-345],[-42,9,-403]],[[-44,18,-352],[-42,9,-403]],44,.3),
   (w('L7','bäckerei')-.04,[[250,42,240],[250,8,175]],[[250,34,225],[250,8,175]],44,.3),
   (st('L8')-.02,[[-200,30,260],[-300,6,140]],[[-230,24,230],[-300,6,140]],44,.35),
   (st('L9')-.02,[[0,560,330],[0,0,10]],[[0,500,250],[0,0,10]],40,.5),
   (st('L10')-.02,[[KX+300,230,KZ+420],[KX,0,KZ]],[[KX+170,180,KZ+330],[KX,0,KZ]],40,.6),
   (w('L10','häuser')-.04,[[KX-170,110,KZ+250],[KX-40,0,KZ+30]],[[KX-140,90,KZ+205],[KX-40,0,KZ+30]],42,.45),
   (st('L11')-.02,[[-200,40,300],[-300,5,150]],[[-220,34,270],[-300,5,150]],44,.35),
   (w('L11','rückt')-.04,[[HX+14,20,HZ+90],[HX,27,HZ]],HUT,42,.35),
   (st('L12')-.02,HUT,[[HX+8,20,HZ+60],[HX,25,HZ]],42,.35),
   (st('L13')-.02,[[HX+700,750,HZ+900],[HX+100,0,HZ]],[[HX+620,680,HZ+820],[HX+100,0,HZ]],40,.6),
   (w('L13','fliegt')-.1,[[HX+400,500,HZ+600],[HX,0,HZ]],HUT,42,.4),
   (st('L14')-.02,{'c':[GX,8,GZ],'a0':1.2,'a1':-.2,'r0':95,'r1':60,'h0':42,'h1':22},None,42,.35),
   (w('L14','1.000')-.04,[[GX-12,20,GZ+58],[GX,9,GZ]],[[GX-8,17,GZ+44],[GX,9,GZ]],42,.15),
   (st('L15')-.02,[[GX-8,17,GZ+44],[GX,9,GZ]],[[GX+260,330,GZ+520],[KX-120,0,KZ]],42,.6),
   (st('L16')-.02,[[HX+40,32,HZ+130],[HX,22,HZ]],HUT,42,.35),
   (st('L17')-.02,HUT,[[700,650,1250],[0,0,0]],42,.7)]
shots=[({"t":round(max(0,t),3),"orb":a,"a":[a["c"],a["c"]],"b":[a["c"],a["c"]]} if isinstance(a,dict) else {"t":round(max(0,t),3),"a":a,"b":b})|{"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
(P/'werkzeug/bau.json').write_text(json.dumps({"HUETTE":round(BAU,3)}))
(P/'werkzeug/query.txt').write_text('goldschild=0&neuhuette=-280,240')
sf=[{"name":"amb_wellen","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":"s01+0.0","volume":0.5},
    {"name":"impact-bass-1","at":f"s01+{w('L1','hier'):.2f}","volume":0.45},{"name":"sparkle","at":f"s01+{w('L1','hier')+.1:.2f}","volume":0.35}]
for k in range(6):sf.append({"name":"fs_pop","at":f"s01+{BAU+.05+k*.16:.2f}","volume":0.2})
def ev(n,lid,wd,v=.3,k=0):sf.append({"name":n,"at":f"s01+{w(lid,wd,k):.2f}","volume":v})
ev('sparkle','L2','goldene',.35);ev('fs_pop','L3','haupt',.25);ev('fs_pop','L4','hütte',.25);ev('bell','L4','namen',.3)
ev('impact-bass-1','L5','830',.4);ev('fs_pop','L6','palast',.3);ev('sparkle','L6','bürger',.3)
for wd in ['pizza','boba','kiosk','bäckerei']:ev('fs_pop','L7',wd,.3)
ev('fs_pop','L8','echte',.25);ev('impact-bass-1','L9','voll',.45);ev('fs_pop','L10','kokos',.25);ev('fs_pop','L10','kokosnüssen',.3)
ev('bell','L11','frei',.3);ev('sparkle','L11','rückt',.3);ev('impact-bass-1','L12','zieht',.45)
ev('fs_pop','L13','muscheltal',.3);ev('sparkle','L13','fliegt',.3)
ev('sparkle','L14','goldene',.35);ev('impact-bass-1','L14','1.000',.5);ev('bell','L14','1.000',.3)
ev('fs_pop','L15','170',.3);ev('fs_pop','L16','folg',.3);ev('bell','L16','hier',.3);ev('sparkle','L17','open',.4);ev('impact-bass-1','L17','open',.35)
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Bau',round(BAU,2),'Ende',round(en('L17'),2))
