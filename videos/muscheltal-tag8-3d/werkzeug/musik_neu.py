"""Fassung 2: Musik an die neuen Szenen anpassen (Stück aus dem Sommer-Teil für i1/i2 und den Schluss). musik_neu.py <alt.wav> <schnitt_alt.json> <neu.wav>"""
import sys,json,numpy as np,soundfile as sf
x,SR=sf.read(sys.argv[1]);x=x if x.ndim==2 else np.stack([x,x],1);C={};q=0
for a,_,n in json.load(open(sys.argv[2]))['reihe']:C[a]=q/24;q+=n
R=json.load(open('werkzeug/schnitt.json'))['neu'];K=(R['i1']+R['i2'])/24;F=R['f3']/24;U=.06
def st(a,d):   # Ausschnitt mit Überblendrand
    k=int(U*SR);y=x[int((a-U)*SR):int((a-U)*SR)+int((d+2*U)*SR)].copy();r=np.linspace(0,1,k)[:,None];y[:k]*=np.sqrt(r);y[-k:]*=np.sqrt(r[::-1]);return y
O=np.zeros((int((C['f3']+K+F+.2)*SR),2))
def leg(y,t):
    i=int((t-U)*SR)
    if i<0:y=y[-i:];i=0
    O[i:i+len(y)]+=y[:len(O)-i]
leg(np.concatenate([x[:int((C['b1']+U)*SR)]]),U);leg(st(C['d1']+.02,K),C['b1']);leg(st(C['b1'],C['f3']-C['b1']),C['b1']+K);leg(st(C['f1'],F),C['f3']+K);sf.write(sys.argv[3],O,SR);print(len(O)/SR)
