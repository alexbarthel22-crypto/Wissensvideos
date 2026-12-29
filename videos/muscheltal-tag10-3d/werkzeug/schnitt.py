"""Schnittliste aus den Wortzeiten -> schnitt.json (Szene, Beginn). Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
Z=lambda l:L[l]['start'];E=lambda l:L[l]['end']
B=[('a1',0),('m1',Z('M1')-.10),('m2',W('M1','jeder')-.12),('l1',Z('L1')-.10),('l2',W('L1','schreib')-.08),('l3',W('L1','jeden')-.10),('w1',Z('W1')-.12),('w2',W('W1','moment')-.10),('z1',Z('Z1')-.10),('z2',W('Z1','zehn')-.08),('d1',Z('D1')-.16),('f1',Z('F1')-.14),('f2',Z('F2')-.42),('s1',Z('S1')-.10),('s2',W('S1','vom')-.08),('c1',Z('C1')-.12),('c2',W('C1','auf')-.10),('k1',Z('K1')-.12),('n1',Z('N1')-.14),('n2',W('N1','folgt')-.10),('e1',Z('E1')-.14)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
