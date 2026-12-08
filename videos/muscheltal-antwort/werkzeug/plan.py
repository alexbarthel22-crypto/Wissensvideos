#!/usr/bin/env python3
"""Antwort-Serie: Kamerafahrt zur Hütte (werkzeug/shots.json, query.txt, bau.json).
Aufruf aus dem Projektordner: python3 werkzeug/plan.py [x z]   (ohne Angabe: Platzhalter-Hütte @dein.name)"""
import json,sys
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
S=json.loads((P/'script.json').read_text());A=S['antwort']
st=lambda i:L[i]['start']
def w(lid,word):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)];return r[0] if r else L[lid]['start']
HX,HZ=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (-358,104.9)
Y=22
KX,KZ=1153,930   # Kokos-Küste Mitte
B=[(0,[[-195,30,232],[-262,14,165]],[[-212,28,205],[-266,14,150]],44,0),          # Straße, Namen ab Bild 0
   (st('L2')-.05,[[-60,32,255],[-160,8,175]],[[-120,28,212],[-175,8,168]],44,0),
   (st('L3')-.05,[[-90,36,300],[-190,6,195]],[[110,36,300],[10,6,195]],44,0),     # seitliche Fahrt an Reihen vorbei
   (w('L4','hier')-.08,[[-195,30,232],[-243,24,192]],[[-197,30,230],[-240,24,187]],30,0),
   (w('L4','nein')-.05,[[-197,30,230],[-240,24,187]],[[-198,30,229],[-238,24,185]],26,0),
   (L['L4']['words'][2]['start']-.08,[[-90,34,300],[-120,24,250]],[[-92,34,298],[-118,24,246]],30,0),
   (st('L5')-.05,[[KX+300,230,KZ+420],[KX,0,KZ]],[[KX+170,170,KZ+320],[KX,0,KZ]],40,.3),
   (w('L5','kokosnüssen')-.1,[[1268,58,1125],[1180,18,990]],[[1242,52,1094],[1180,18,990]],42,0),
   (st('L6')-.05,[[HX+460,330,HZ+560],[HX,5,HZ]],[[HX+120,120,HZ+160],[HX,12,HZ]],42,.2),
   (st('L7')-.05,[[HX+60,60,HZ+80],[HX,Y,HZ]],[[HX+6,Y+1,HZ+42],[HX,Y+1,HZ]],46,0),
   (w('L7','einwohner')-.05,{'c':[HX,Y+2,HZ],'a0':.15,'a1':-.6,'r0':42,'r1':38,'h0':Y+7,'h1':Y+5},None,46,0),
   (st('L8')-.05,[[HX+30,40,HZ+48],[HX,Y,HZ]],[[HX+250,230,HZ+300],[HX,8,HZ]],42,.2)]
shots=[({"t":round(max(0,t),3),"orb":a,"a":[a["c"],a["c"]],"b":[a["c"],a["c"]]} if isinstance(a,dict) else {"t":round(max(0,t),3),"a":a,"b":b})|{"f":f,"ts":ts} for t,a,b,f,ts in B]
(P/'werkzeug/shots.json').write_text(json.dumps(shots,indent=0))
q='goldschild=0&wolken=1'+('&neuhuette=-280,240' if A['name']=='dein.name' else '&name=@'+A['name'])
(P/'werkzeug/query.txt').write_text(q)
(P/'werkzeug/bau.json').write_text(json.dumps({"HUETTE":-5}))
print('Shots',len(shots),'Hütte',HX,HZ)
