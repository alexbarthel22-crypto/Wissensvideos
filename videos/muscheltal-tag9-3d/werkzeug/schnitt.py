"""Schnittliste aus den Wortzeiten -> schnitt.json (Szene, Beginn). Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
Z=lambda l:L[l]['start'];E=lambda l:L[l]['end']
B=[('a1',0),('b1',Z('A1')-.12),('k1',Z('B1')-.10),('b2',Z('A2')-.06),('b3',Z('A3')-.12),('c1',Z('S1')-.15),('c2',Z('S2')-.08),('c3',W('S2','aber')-.10),('d1',Z('V1')-.12),('d2',W('V1','war')-.20),('d3',Z('P0')-.10),('e1',E('P0')+.05),('e2',Z('P1')-.10),('e3',Z('P2')-.05),('f1',Z('F1')-.10),('f2',Z('F2')-.06),('g1',Z('G1')-.15),('g2',W('G1','auf')-.08),('q1',Z('Q1')-.14),('h1',Z('E1')-.12),('h2',Z('E2')-.12)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
