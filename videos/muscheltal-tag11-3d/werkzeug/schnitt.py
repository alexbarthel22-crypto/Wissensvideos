"""Schnittliste aus den Wortzeiten -> schnitt.json (Szene, Beginn). Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
Z=lambda l:L[l]['start'];E=lambda l:L[l]['end']
HU=E('V1')+.08
B=[('a1',0),('b1',Z('S1')-.10),('d1',Z('E1')-.12),('d2',W('E1','silvester')-.10),('u1',Z('U1')-.10),('g1',Z('G1')-.12),('v1',Z('V1')-.10),('h1',HU),('h2',HU+1.94),('o1',Z('O1')-.07),('k1',Z('K1')-.12),('k2',W('K1','smash')-.10),('n1',Z('N3')-.10),('n2',Z('N2')-.06),('n3',W('N2','und')-.10),('c1',Z('C1')-.10),('r1',Z('K2')-.12),('f1',Z('F1')-.12),('f2',W('F1','folgt')-.10),('a9',Z('E2')-.14)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
