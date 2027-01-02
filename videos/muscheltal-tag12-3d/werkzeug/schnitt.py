"""Schnittliste aus den Wortzeiten -> schnitt.json. Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
Z=lambda l:L[l]['start'];E=lambda l:L[l]['end']
B=[('a1',0),('a2',W('H1','steckt')-.10),('b1',Z('V1')-.12),('b2',W('V1','hau')-.16),('c1',Z('K2')-.10),('d1',Z('K1')-.06),('d2',W('K1','ohne')-.06),('d3',W('K1','und')-.06),('e1',Z('S1')-.16),('e2',Z('S2')-.08),('f1',Z('W1')-.34),('f2',Z('W2')-.10),('f3',W('W2','am')-.08),('g1',Z('P1')-.12),('g2',W('P1','nur')-.08),('g3',W('P1','und')-.08),('p2',Z('P2')-.10),('m1',Z('M1')-.12),('o1',Z('O1')-.20),('o2',L['O1']['words'][3]['start']-.10)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
