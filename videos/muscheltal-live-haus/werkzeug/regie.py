"""Regie für Cappy: je Filmbild Haltung (Kopf, Blick, Beine, Ohren, Maul, Lider, Mandarine) und Platz/Größe/Sprung im Bild.
Haltungen werden gerundet, damit gleiche nur einmal gerendert werden.  regie.py  -> zeigt Anzahl"""
import json,math,os
HIER=os.path.dirname(os.path.abspath(__file__));FPS=24;SJ=json.load(open(HIER+'/schnitt.json'));C={};q=0
for a,_,n in SJ['reihe']:C[a]=q/FPS;q+=n
N=q;DUR=N/FPS;T=json.load(open(HIER+'/../assets/voice/timings_roh.json'));LI={l['id']:l for l in T['lines']};MU=json.load(open(HIER+'/mund.json'))
def WO(l,w,k=0):return [x['start'] for x in LI[l]['words'] if w in x['display'].lower()][k]
def sm(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def kl(P,t):
    """weiche Schlüsselbilder [(zeit,wert)…]: schneller Wechsel kurz vor dem Zeitpunkt (Tier-Bewegung: ruckartig, dann still)"""
    v=P[0][1]
    for a,b in P[1:]:v+=(b-v)*sm(a-.17,a+.04,t)
    return v
KRACH=C['h4']+3.79;FLUT=C['h4']+5.87;NEIN=LI['L6']['start']
SHOT=lambda t:[a for a in C if C[a]<=t+1e-6][-1]
BLINZ=[1.95,3.05,5.8,7.3,10.4,12.9,14.3,15.45,16.25,17.0]
def sprung(t,L):
    """L: (Beginn, Dauer, Höhe)"""
    for a,d,h in L:
        if a<=t<a+d:return h*math.sin(math.pi*(t-a)/d)
    return 0.
def bild(i):
    """Haltung wechselt alle zwei Bilder (wie im Zeichentrick), Platz und Sprung bei jedem Bild"""
    k=roh(i);v=roh(i-i%2) if i%2 else None
    if k and v and SHOT(i/FPS)==SHOT((i-i%2)/FPS):k['P']=v['P']
    return k
def roh(i):
    """None = nicht im Bild. dict: yaw roll nick mund lid ol or b h mand | x y s hop dreh squ"""
    t=i/FPS;s=SHOT(t);m=MU[min(len(MU)-1,i)];K=dict(yaw=-.2,roll=0.,nick=0.,lid=0.,ol=0.,b=[0,0,0,0],h=[0,0,0,0],mand=1,x=540,y=1640,s=1.2,hop=0.,dreh=0.,g=.8);K['or']=0.
    mu=m;atm=math.sin(t*2.6);panik=False
    def lauf(f,a=.24,l=.20,gal=False):
        p=t*f*2*math.pi;ph=[0,.35,math.pi,math.pi+.35] if gal else [0,math.pi,math.pi*1.5,math.pi*.5]
        K['b']=[a*math.cos(p+q) for q in ph];K['h']=[l*max(0,-math.sin(p+q)) for q in ph];return p
    if s=='h1':   # Hook: springt ins Bild, schreit, trampelt, guckt sich panisch um
        panik=True;p=lauf(3.2,.10,.26);K.update(x=540+10*math.sin(t*37),y=1980-190*sm(1.9,2.5,t),s=1.70-.08*sm(0,.12,t)-.42*sm(1.9,2.5,t),g=1.,yaw=kl([(0,-.1),(.80,.25),(1.32,-.05),(2.16,.55),(2.75,-.55),(3.24,0)],t),roll=.16*math.sin(t*15),nick=kl([(0,-.18),(.8,.05),(1.32,-.18),(2.16,-.05),(3.24,-.24),(4.1,.0)],t));K['hop']=.10*abs(math.sin(p))+sprung(t,[(0,.22,.4),(1.30,.24,.4),(3.22,.30,.7)])
    elif s=='h2':   # kleines Bild im runden Fenster: moderiert atemlos mit
        panik=True;K.update(x=540,y=1640,s=1.,g=.6,yaw=kl([(0,.1),(4.87,-.35),(5.37,.3),(6.2,-.05),(7.0,-.4),(7.9,.3),(8.43,-.05)],t),roll=.14*math.sin(t*13),nick=kl([(0,-.15),(4.7,.06),(4.87,-.15),(5.2,.06),(5.37,-.2),(6.2,.05),(6.97,-.28),(7.3,.08),(8.43,-.2)],t));K['hop']=.12*abs(math.sin(t*11))
    elif s=='h3':   # zeigt nach rechts zum Profilbild
        w=t-C['h3'];q=sm(10.50,10.74,t);K.update(x=540-190*q,y=1960-10*q,s=1.62-.10*q,g=1.,yaw=kl([(0,-.1),(9.82,.12),(10.74,-.62),(11.75,-.15)],t),nick=kl([(0,-.05),(9.14,-.18),(9.5,.05),(9.82,-.18),(10.3,.0),(10.74,-.12),(11.05,.10),(11.36,-.14)],t),roll=kl([(0,.10),(9.5,-.12),(9.82,.12),(10.74,-.10),(11.36,.12),(11.8,-.06)],t));K['hop']=sprung(t,[(9.10,.24,.3),(9.80,.24,.35),(10.52,.24,.4),(11.34,.24,.35)])
    elif s=='h4':
        K.update(x=300,y=1690,s=1.12,yaw=kl([(0,-.15),(13.09,-.25),(13.59,.05),(14.51,-.2),(KRACH+.12,-.66),(16.35,-.15),(16.9,.45),(17.45,-.5),(NEIN+.02,-.15)],t),nick=kl([(0,.05),(13.09,.16),(13.4,-.05),(13.59,.16),(13.9,-.05),(14.51,.18),(15.0,.02),(KRACH-.35,-.05),(KRACH+.05,.05),(NEIN,-.30)],t),roll=kl([(0,.0),(13.09,-.12),(13.59,.12),(14.15,-.10),(14.51,.10),(15.2,.0),(KRACH+.1,-.12),(16.4,.12),(17.2,-.10)],t))
        K['hop']=sprung(t,[(14.49,.24,.35),(KRACH+.02,.32,1.2),(FLUT+.02,.34,1.4),(FLUT+.45,.24,.6),(FLUT+.85,.24,.6),(FLUT+1.25,.24,.6)]);panik=KRACH-.02<t<KRACH+.45 or t>FLUT-.05
        z=sm(FLUT,FLUT+.3,t);K.update(x=300-60*z,s=1.12-.20*z)
        if 12.2<t<KRACH-.05 and not panik:K['lid']=.30                                    # strenger Blick
        if 16.3<t<17.75:K['lid']=.42                                                     # misstrauisch
        if t>FLUT+.4:K['roll']+=.15*math.sin(t*17)
    else:return None
    # lebendig: Ohren zucken, schnuppern, blinzeln, atmen
    for a,wh in((.55,1),(2.3,3),(5.0,2),(6.6,1),(9.6,2),(11.9,1),(12.6,2),(15.35,3),(16.0,1),(17.0,2),(17.6,3),(19.4,3)):
        if a<=t<a+.33:v=.9*abs(math.sin((t-a)*2*math.pi/.33));wh&1 and K.__setitem__('ol',v);wh&2 and K.__setitem__('or',v)
    if m<.08 and not panik:K['nick']+=.05*math.sin(t*19)*(math.sin(t*2.1)>.2)                          # Nase schnuppert
    if panik:
        mu=mu*1.3 if mu>.1 else .28
        if (s in('h1','h2') and m>.12) or t<.3 or NEIN<t<NEIN+.75:mu=max(1.0,mu)
        K['lid']=min(K['lid'],-.6) if K['lid']<.9 else 1.
    elif mu<.08:mu=.06+.07*(math.sin(t*9)>.3)                                                         # mümmelt
    for a in BLINZ:
        d=round((t-a)*FPS)
        if 0<=d<3 and not(panik and t<2):K['lid']=(.6,1.,.5)[d]
    K['mund']=mu;r=lambda v,d:round(round(v/d)*d,3)+0.
    K['P']=dict(yaw=r(K['yaw'],.08),roll=r(K['roll'],.045),nick=r(K['nick'],.055),mund=r(min(1.35,mu),.225),lid=r(K['lid'],.2),ol=r(K['ol'],.45),b=[r(v,.075) for v in K['b']],h=[r(v,.07) for v in K['h']],mand=K['mand'],g=K['g']);K['P']['or']=r(K['or'],.45)
    return K
def name(P):import hashlib;return 'c_'+hashlib.md5(json.dumps(P,sort_keys=True).encode()).hexdigest()[:12]+'.png'
if __name__=='__main__':
    import sys
    U={};n_=0
    for i in range(N):
        k=bild(i)
        if k:U.setdefault(name(k['P']),k['P']);n_+=1
    print(N,'Bilder,',n_,'mit Cappy,',len(U),'Haltungen');print({k:round(v,2) for k,v in C.items()})
    if len(sys.argv)>1:   # regie.py <ordner> <auftrag.json> [bild,bild…]
        w=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
        if w:U={name(k['P']):k['P'] for k in map(bild,w) if k}
        json.dump([dict(P,aus=sys.argv[1]+'/'+a) for a,P in U.items()],open(sys.argv[2],'w'))
