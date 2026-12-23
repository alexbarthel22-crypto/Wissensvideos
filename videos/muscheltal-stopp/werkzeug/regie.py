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
MAND=WO('L6','hütte')+.34;KRACH=C['n8']+4.20;SMASH=C['n7']+3.50;LEHR=C['n6']+2.30;WUMM=C['n2']+1.93;NEIN=LI['L11']['start']
SHOT=lambda t:[a for a in C if C[a]<=t+1e-6][-1]
BLINZ=[1.95,3.3,4.9,7.0,8.4,12.7,13.9,15.5,17.2,19.5,21.05,22.2,26.7,27.9,29.0,31.1,32.4,34.3,36.9]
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
    t=i/FPS;s=SHOT(t);m=MU[min(len(MU)-1,i)];K=dict(yaw=-.2,roll=0.,nick=0.,lid=0.,ol=0.,b=[0,0,0,0],h=[0,0,0,0],mand=1 if t>=MAND else 0,x=540,y=1640,s=1.2,hop=0.,dreh=0.,g=.8);K['or']=0.
    mu=m;atm=math.sin(t*2.6);panik=False
    def lauf(f,a=.24,l=.20,gal=False):
        p=t*f*2*math.pi;ph=[0,.35,math.pi,math.pi+.35] if gal else [0,math.pi,math.pi*1.5,math.pi*.5]
        K['b']=[a*math.cos(p+q) for q in ph];K['h']=[l*max(0,-math.sin(p+q)) for q in ph];return p
    if s=='n1':   # Hook: springt ins Bild, schreit, trampelt auf der Stelle
        panik=True;p=lauf(3.2,.10,.26);u=t/C['n2'];K.update(x=540+10*math.sin(t*37),s=1.72-.10*sm(0,.12,t)-.30*sm(1.3,2.3,t),yaw=kl([(0,-.1),(.74,.25),(1.10,-.3),(1.52,0),(1.95,.35)],t),roll=.16*math.sin(t*15),nick=kl([(0,-.12),(1.0,.05),(1.52,-.2),(2.0,-.3)],t),g=1.);K['y']=1990-150*sm(1.3,2.3,t);K['hop']=.10*abs(math.sin(p))+sprung(t,[(0,.20,.35),(1.50,.24,.45)])
    elif s=='n2':
        w=t-C['n2'];K.update(x=230-50*sm(1.9,2.1,w),y=1690-30*sm(1.9,2.1,w),s=.92-.18*sm(1.9,2.1,w),yaw=kl([(0,-.25),(3.55,-.62),(WUMM+.05,-.62),(WUMM+.75,-.2)],t),nick=kl([(0,0),(3.0,.08),(3.55,-.34),(WUMM+.06,.05),(WUMM+.75,-.05)],t),roll=kl([(0,.08),(2.95,-.08),(3.55,.05),(WUMM+.1,-.14),(WUMM+.75,.10)],t));panik=t>WUMM-.1
        K['hop']=sprung(t,[(WUMM+.02,.36,1.5),(WUMM+.42,.22,.4)]);K['hop'] and K.update(b=[.18,-.18,-.2,.2],h=[.12]*4)
    elif s=='n3':   # Galopp auf die Kamera zu, Haken schlagend
        panik=True;w=t-C['n3'];p=lauf(2.7,.30,.24,True);K.update(x=540+190*math.sin(w*2.5),y=1730,s=1.02+.05*w,yaw=-.45*math.cos(w*2.5),roll=.13*math.sin(p),nick=kl([(0,0),(C['n3']+.55,-.3),(C['n3']+1.3,0),(7.49,-.28),(8.2,.0),(8.83,-.2)],t));K['hop']=.55*max(0,math.sin(p+.6));K['dreh']=.06*math.cos(p)
    elif s=='n5':   # trabt unten durchs Bild
        w=t-C['n5'];p=lauf(2.3,.22,.18);K.update(x=1010-330*w,y=1700,s=.74,yaw=.72,roll=.05*math.sin(p),nick=.05*math.sin(p*2)-.08,g=.6);K['hop']=.14*abs(math.sin(p));K['yaw']=kl([(0,.72),(13.75,.35),(14.6,.72)],t)
    elif s=='n8':
        w=t-C['n8'];K.update(x=300,y=1660,s=1.12,yaw=kl([(0,-.2),(15.66,.45),(16.6,-.35),(19.0,-.45),(20.25,-.2),(20.95,-.5),(21.45,-.2),(MAND+.45,-.2)],t),nick=kl([(0,0),(15.6,-.34),(17.0,-.36),(18.2,-.30),(KRACH+.05,.05),(19.7,.10),(20.34,.16),(MAND+.02,.22),(MAND+.22,.0),(MAND+.45,-.30),(22.0,0)],t),roll=kl([(0,0),(15.6,.12),(16.6,-.10),(17.48,.14),(18.3,-.12),(KRACH,.0),(20.3,.14),(21.0,-.08),(MAND+.5,.10),(22.1,-.10)],t))
        if 15.9<t<18.7:lauf(3.4,.06,.18);K['hop']=.16*abs(math.sin(t*3.4*math.pi))+sprung(t,[(17.46,.26,.6)])   # trippelt vor Vorfreude
        K['hop']+=sprung(t,[(KRACH+.02,.30,.8)]);panik=17.4<t<KRACH+.4
        if 19.65<t<MAND-.02:K['lid']=.42                                                              # genervter Blick
        if MAND<=t<MAND+.14:K['lid']=1.
        if t>MAND+.35:panik=t<22.05
        if t>21.62:z=sm(21.62,21.80,t);K.update(x=300+240*z,s=1.12+.62*z,y=1660+330*z,g=1.)               # Sprung nach vorn: „Willst du auch eine?“
        K['hop']+=sprung(t,[(21.62,.22,.4)])
    elif s=='ph':
        w=t-C['ph'];K.update(x=215,y=1690,s=.86,yaw=kl([(0,-.25),(26.5,-.62),(27.35,-.2)],t),nick=.04*math.sin(t*9),roll=kl([(0,.08),(26.42,-.12),(26.9,.12),(27.3,-.08)],t));K['hop']=sprung(t,[(26.42,.24,.5),(26.95,.24,.5)])
    elif s=='n6':
        w=t-C['n6'];K.update(x=160,y=1640,s=.70,yaw=kl([(0,-.15),(28.32,-.2),(LEHR+.12,-.68),(31.05,-.15)],t),nick=kl([(0,0),(28.32,-.18),(28.8,.05),(LEHR+.1,-.10),(31.05,.10)],t),roll=kl([(0,-.08),(27.9,.10),(28.32,-.12),(29.2,.10),(LEHR+.1,-.14),(30.6,.12),(31.0,-.10)],t));K['hop']=sprung(t,[(28.30,.26,.8),(28.60,.22,.4),(LEHR+.02,.32,1.2)]);panik=LEHR<t<31.
        if 28.9<t<LEHR:K['lid']=.28                                                                 # verschwörerisch
    elif s=='n7':
        w=t-C['n7'];K.update(x=250,y=1700,s=1.02,yaw=kl([(0,-.2),(32.55,-.62),(NEIN+.12,-.62),(NEIN+.35,-.15)],t),nick=kl([(0,-.05),(32.6,.10),(33.5,.02),(33.9,.16),(SMASH+.05,-.22),(36.3,-.32)],t),roll=kl([(0,.05),(32.0,-.10),(32.7,.08),(33.5,-.12),(34.2,.12),(SMASH+.05,0)],t));panik=(w<.45) or t>SMASH-.12
        if 32.6<t<34.9:q=sm(32.6,34.6,t);K['x']=250+70*q;lauf(1.9,.10,.16)                            # schleicht sich an
        if t>=SMASH:z=sm(SMASH,SMASH+.30,t);K.update(x=320-165*z,s=1.02-.28*z,y=1700-50*z);K['hop']=sprung(t,[(SMASH,.34,1.6),(SMASH+.5,.24,.5),(SMASH+.85,.24,.5)]);K['roll']+=.16*math.sin(t*17)*(t>SMASH+.3)
    else:return None
    # lebendig: Ohren zucken, schnuppern, blinzeln, atmen
    for a,wh in((.55,1),(2.9,2),(4.7,3),(8.05,1),(13.3,2),(15.3,3),(16.9,1),(18.0,2),(20.0,1),(21.2,2),(26.6,1),(28.1,3),(30.4,1),(32.3,2),(33.3,1),(34.0,3),(36.2,3)):
        if a<=t<a+.33:v=.9*abs(math.sin((t-a)*2*math.pi/.33));wh&1 and K.__setitem__('ol',v);wh&2 and K.__setitem__('or',v)
    if m<.08 and not panik:K['nick']+=.05*math.sin(t*19)*(math.sin(t*2.1)>.2)                          # Nase schnuppert
    if panik:
        mu=mu*1.3 if mu>.1 else .28
        if (s=='n1' and m>.12) or t<.3 or NEIN<t<NEIN+.75:mu=max(1.0,mu)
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
