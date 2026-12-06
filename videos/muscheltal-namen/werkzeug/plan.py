#!/usr/bin/env python3
"""„Such deinen Namen“: Kamerafahrten (werkzeug/shots.json), Query, Geräusche. Aufruf aus dem Projektordner: python3 werkzeug/plan.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)];return r[k] if r else L[lid]['start']
GX,GZ=803,1034           # goldene Kokos-Hütte Nr. 1.000
KX,KZ=1153,930           # Kokos-Küste Mitte
STR=[[-200,30,215],[-260,14,150]]   # Straße Haupt-Insel, Namensschilder groß
B=[(0,[[-120,95,330],[-200,0,120]],[[-150,82,300],[-210,0,120]],42,.4),
   (st('L2')-.02,[[-170,60,290],[-250,5,140]],[[-195,44,250],[-255,5,140]],44,.35),
   (st('L3')-.02,[[1750,560,1750],[450,0,350]],[[1600,500,1600],[450,0,350]],40,.5),
   (st('L4')-.02,[[-160,34,240],[-260,10,150]],[[-180,31,222],[-260,10,150]],44,.35),
   (w('L4','name')-.04,[[-195,30,212],[-260,14,150]],[[-210,28,200],[-262,14,150]],44,.3),
   (st('L5')-.02,[[0,560,330],[0,0,10]],[[0,500,250],[0,0,10]],40,.5),
   (w('L5','489')-.04,[[-60,110,360],[-150,0,150]],[[-100,95,330],[-160,0,150]],42,.35),
   (st('L6')-.02,[[-300,60,300],[-300,0,150]],[[-300,52,200],[-300,0,50]],44,.35),
   (w('L6','dach')-.04,[[-60,30,250],[-160,8,170]],[[-80,28,235],[-160,8,170]],44,.3),
   (w('L7','palast')-.25,[[140,55,150],[20,14,10]],[[115,48,128],[20,14,10]],44,.3),
   (w('L7','strand')-.04,[[200,34,260],[300,8,170]],[[215,31,240],[300,8,170]],44,.3),
   (st('L8')-.02,[[KX+300,230,KZ+420],[KX,0,KZ]],[[KX+170,180,KZ+330],[KX,0,KZ]],40,.6),
   (w('L8','341')-.04,[[1250,45,1100],[1180,8,980]],[[1232,40,1078],[1180,8,980]],44,.3),
   (w('L9','schneller')-.04,[[-300,45,340],[-300,0,210]],[[-300,45,40],[-300,0,-90]],44,.2),
   (w('L9','schneller')+.75,[[-80,40,300],[-180,5,190]],[[150,40,300],[50,5,190]],44,.15),
   (st('L10')-.02,[[-320,100,390],[-320,0,150]],[[60,100,390],[60,0,150]],44,.15),
   (w('L10','name')-.04,[[-60,30,250],[-160,8,170]],[[-110,28,215],[-170,8,170]],44,.15),
   (w('L10','830')-.04,[[-120,140,380],[-200,0,120]],[[-60,420,560],[-100,0,100]],40,.3),
   (st('L11')-.02,{'c':[GX,8,GZ],'a0':-1.1,'a1':.6,'r0':85,'r1':55,'h0':32,'h1':20},None,42,.35),
   (w('L12','1.000')-.04,[[GX-12,20,GZ+58],[GX,9,GZ]],[[GX-8,17,GZ+44],[GX,9,GZ]],42,.15),
   (w('L12','170')-.04,[[GX-8,17,GZ+44],[GX,9,GZ]],[[GX+200,260,GZ+420],[KX-120,0,KZ]],42,.5),
   (st('L13')-.02,STR,[[-120,140,380],[-200,0,120]],42,.6),
   (w('L14','wo')-.1,[[-120,140,380],[-200,0,120]],STR,42,.4)]
shots=[({"t":round(max(0,t),3),"orb":a,"a":[a["c"],a["c"]],"b":[a["c"],a["c"]]} if isinstance(a,dict) else {"t":round(max(0,t),3),"a":a,"b":b})|{"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
(P/'werkzeug/bau.json').write_text('{}')
(P/'werkzeug/query.txt').write_text('goldschild=0')
sf=[{"name":"amb_wellen","at":"s01+0.0","volume":0.45},{"name":"impact-bass-1","at":"s01+0.0","volume":0.55}]
def ev(n,lid,wd,v=.3,k=0):sf.append({"name":n,"at":f"s01+{w(lid,wd,k):.2f}","volume":v})
ev('impact-bass-1','L1','deiner',.45);ev('sparkle','L1','deiner',.35);ev('bell','L2','fehlt',.3)
ev('fs_pop','L3','muschel',.25);ev('fs_pop','L4','hütte',.25);ev('bell','L4','name',.3)
ev('impact-bass-1','L5','830',.4);ev('impact-bass-1','L5','489',.35);ev('fs_pop','L6','straße',.25);ev('fs_pop','L6','dach',.25)
ev('fs_pop','L7','palast',.3);ev('fs_pop','L7','strand',.3);ev('fs_pop','L8','kokos',.25);ev('impact-bass-1','L8','341',.35)
ev('impact-bass-1','L9','schneller',.5);ev('fs_pop','L10','hütte',.3);ev('fs_pop','L10','name',.3);ev('impact-bass-1','L10','830',.4);ev('sparkle','L10','830',.3)
ev('sparkle','L11','goldene',.4);ev('bell','L11','fehlt',.3);ev('impact-bass-1','L12','1.000',.5);ev('bell','L12','1.000',.3);ev('fs_pop','L12','170',.3)
ev('fs_pop','L14','geheimtipp',.3);ev('sparkle','L14','wo',.35);ev('fs_pop','L13','folg',.3);ev('bell','L13','dein',.3);ev('sparkle','L13','dein',.35)
S=json.loads((P/'script.json').read_text());S['scenes'][0]['sfx']=sf
(P/'script.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
print('Shots',len(shots),'Ende',round(en('L13'),2))
