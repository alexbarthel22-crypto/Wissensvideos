"""Schnittliste aus den Wortzeiten -> schnitt.json (Szene, Beginn). Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
Z=lambda l:L[l]['start'];E=lambda l:L[l]['end']
B=[('a1',0),('a2',E('H1')+.12),('a3',Z('C1')-.05),('b1',Z('L1')-.12),('b2',Z('L2')-.15),('b3',Z('C2')-.10),('b4',E('C2')+.05),('b5',Z('L4')-.08),('c1',Z('P1')-.15),('c2',Z('C3')-.10),('c3',Z('P2')-.42),('c4',Z('P3')-.05),('d1',Z('T1')-.10),('d2',W('T1','mit')-.06),('d3',Z('T2')-.08),('d4',W('T2','aber')-.05),('d5',Z('T3')-.12),('d6',E('T3')+.42),('d7',Z('T4')-.08),('e1',Z('W1')-.12),('e2',W('W1','talia')-.05),('e3',W('W1','johanna')-.18),('f1',Z('E1')-.12),('f2',Z('E2')-.10),('f3',Z('C5')-.15)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
