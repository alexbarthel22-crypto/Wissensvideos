"""Schnittliste aus den Wortzeiten -> schnitt.json (Szene, Beginn). Aufruf aus dem Projektordner"""
import json
T=json.load(open('assets/voice/timings_roh.json'));L={l['id']:l for l in T['lines']}
W=lambda l,w:[x['start'] for x in L[l]['words'] if x['display'].lower().startswith(w)][0]
B=[('a1',0),('a2',L['H2']['start']-.04),('a3',L['C1']['start']-.06),('b1',L['T7']['start']-.08),('c1',L['W1']['start']-.06),('c2',L['C2']['start']-.12),('d1',L['W2']['start']-.10),('e1',L['E1']['start']-.10),('e2',W('E1','schlafen')-.10),('e3',W('E1','am')-.02),('f1',L['A1']['start']-.08),('f2',L['A2']['start']-.06),('g1',L['P1']['start']-.08),('g2',L['C5']['start']-.06),('h1',L['P2']['start']-.12),('h3',W('P2','mit')-.06),('h2',L['P3']['start']-.10),('i1',L['B1']['start']-.08),('i2',L['B2']['start']-.06),('j1',L['G1']['start']-.12)]
F=[round(t*24) for _,t in B]+[round(T['duration']*24)];R=[[a,0,F[q+1]-F[q]] for q,(a,_) in enumerate(B)];json.dump(dict(neu={a:n for a,_,n in R},reihe=R),open('werkzeug/schnitt.json','w'));print(F[-1]/24,[(a,n) for a,_,n in R])
