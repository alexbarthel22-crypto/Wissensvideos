"""Regie: Kopf-/Körperhaltung, Mund, Lider je Bild. Gleiche Haltungen werden nur einmal gerendert (Schlüssel)."""
import json,math,os
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/voice/timings.json')));FPS=30;N=round(T['duration']*FPS);LI={l['id']:l for l in T['lines']}
WO=lambda l,w:[x['start'] for x in LI[l]['words'] if x['display'].lower().startswith(w)][0]
THUD=LI['L2']['end']+.16
S3=LI['L4']['start']-.06;S4=LI['L5']['start']-.08;S5=LI['L6']['start']-.08;S6=LI['L7']['start']-.05;MJ=T['mjuep']
# (Zeit, yaw, kopf): Haltung springt in 5 Bildern dorthin – yaw + = schaut nach links im Bild, - = nach rechts
P=[(0,-.2,-.08),(WO('L1','live'),-.2,.12),(WO('L1','mit'),-.2,-.10),(WO('L1','live-insel'),-.2,.08),(WO('L2','komm'),-.2,-.14),
 (THUD+.06,.75,.04),(WO('L3','das'),.75,-.10),(WO('L3','eben'),.2,.12),(WO('L3','da'),.2,-.04),
 (S3,-.25,.10),(WO('L4','rechts'),-.60,-.06),(WO('L4','profilbild'),-.60,.10),
 (S4,.2,0),(WO('L5','riecht'),.2,.20),(WO('L5','nach'),.2,-.18),(S5,-.2,.06),(WO('L6','profilbild'),-.2,-.12),(WO('L6','rechts'),-.60,.08),(WO('L6','tippen'),-.60,-.06),
 (S6,-.2,.12),(WO('L7','auf'),-.2,-.12),(MJ,-.2,0)]
CUTS=(0,S3,S4,S5,S6)
BL=[2.35,THUD+.02,WO('L3','stand'),7.95,9.9,12.0,14.2,16.1]                       # Blinzeln
def ez(u):u=max(0,min(1,u));return 1-(1-u)**3
def haltung(i):
    t=i/FPS;k=max(j for j,p in enumerate(P) if p[0]<=t+1e-6);t0,y,h=P[k]
    if any(abs(t0-c)<1e-6 for c in CUTS) or k==0:return y,h
    u=ez((t-t0+1/FPS)/(6/FPS));return P[k-1][1]+(y-P[k-1][1])*u,P[k-1][2]+(h-P[k-1][2])*u
def bild(i):
    t=i/FPS;y,h=haltung(i);m=[0,.2,.42,.68,1.][min(4,round(T['mund'][i]*4))];l=0
    for b in BL:
        d=round((t-b)*FPS)
        if 0<=d<4:l=(.55,1,1,.5)[d]
    if WO('L5','riecht')-.55<t<WO('L5','riecht')-.05:l=1 if m<.3 else .55                 # schnuppert genüsslich
    if MJ<t<MJ+.36:m=[.2,.68,.2][min(2,int((t-MJ)/.12))]
    if t>MJ+.40:m,l=.42,1                                                               # lacht mit zugekniffenen Augen
    return round(y,2),round(h,2),m,l
name=lambda b:'c_%+.2f_%+.2f_%.2f_%.2f.png'%b
if __name__=='__main__':
    U=sorted({bild(i) for i in range(N)});print(N,'Bilder',len(U),'Haltungen');print({k:round(v,2) for k,v in dict(THUD=THUD,S3=S3,S4=S4,S5=S5,S6=S6,MJ=MJ).items()})
