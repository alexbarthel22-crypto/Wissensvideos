exec(open(HIER+'/vorspann6.py').read())
if SHOT=='n1':    # gelbe Augen im Dunkeln, dann schießt der Schatten auf dem getunten Roller vorbei
    markt();platzlicht(.85);X=schatten();RO=tuningroller();FL=flammen(RO);L_=leute((0,3),(3,));T0=WO('S2','auf')-.05;T1=T0+.62
    P=[(-.30,3.2),(-.25,.4),(.1,-3.2),(.95,-8.9),(3.2,-14.5),(7.5,-19.),(14.,-21.5),(24.,-22.5)];ZP=[T0+x for x in(0,.34,.55,.72,.95,1.3,1.75,2.4)]
    def ort(t):
        if t<=ZP[0]:return Vector(P[0])
        for q in range(len(P)-1):
            if t<=ZP[q+1]:
                u=(t-ZP[q])/(ZP[q+1]-ZP[q]);p=[Vector(P[max(0,min(len(P)-1,q+k))]) for k in(-1,0,1,2)];return .5*(2*p[1]+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
        return Vector(P[-1])
    PK=[ort(T0+.03*q) for q in range(80)];leucht([(p.x,HY+p.y,1.22) for p in PK],[T0+.03*q+.05 for q in range(80)],r=.04,dauer=.8)
    def f(i,t):
        p=ort(t);d=ort(t+.03)-ort(t-.03);a=math.atan2(d.x,-d.y) if d.length>.01 else 0.;le=-.30*S_(T1+.05,T1+.4,t);zi=.012*math.sin(t*70)*(t<T0);key(RO,i,T(p.x+zi,HY+p.y,1.,0,le,a,1.15));rollerfahrt(X,i,t,(p.x+zi,HY+p.y,1.02),a,le,1.05);key(FL,i,T(0,.60,.13,s=(1,.35+.9*S_(T0-.1,T0+.1,t)+.25*math.sin(t*60),1)))
        for q,L in enumerate(L_):
            s=(-1,1)[q];w=t-(T0+.60);dr=S_(0,.7,w)*math.tau*2*(-s) if w>0 else 0;ex=S_(0,.15,w);steh(L,i,t,(s*1.02,HY-3.6,1.),-s*1.75+dr,(.05,0,.2*s*(t<.5)),L=(-1.4*ex-.3,.3,0,-1.2*ex-.1),R_=(-1.4*ex-.3,.3,0,1.2*ex+.1),dz=.22*max(0,math.sin(min(math.pi,max(0,w)*6))));mund(L,i,t,lach=0,oh=.9,angst=.4,off=1.05,br=.02)
    runde(f)
    def k(u):
        t=u*(n-1)/FPS;w=S_(T0+.40,T0+.85,t);p=ort(max(T0+.55,t));a0=Vector((-.1,HY+4.,1.95));z=a0.lerp(Vector((p.x,HY+p.y,1.7)),w);b=.05*math.exp(-abs(t-T0-.68)*7);return (-.35+b*math.sin(t*70),HY-9.6,1.75+.35*w+b*math.cos(t*61)),z
    fahrt(k,34)
if SHOT=='n2':    # HINTERHER! Heldenpose auf dem eigenen Roller
    markt();platzlicht(1.);J=cappy(dicht=1.1);muetzchen(J);RO=_e();ob(scooter('#24c08a'),None,RO);YS=HY-4.6;licht((-1.3,YS-2.6,1.7),130,(1.,.82,.6),.5)
    def f(i,t):
        u=S_(0,.22,t);sq=.10*math.exp(-((t-.26)*14)**2);key(RO,i,T(0,YS,1.,0,.02*math.sin(t*30),0,1.12));capreit(J,i,t,(0,YS+.30,1.24+.9*(1-u)**2),0,.80,kopf=(-.18-.12*S_(.1,.3,t),0,.10*math.sin(t*9)),braue=-1.,lid=.12,maul=1.15*S_(.02,.10,t)*(1-S_(1.4,1.6,t)),sq=sq,ohr=3,blinz=False);blatt(J,i,t,1.3,.52)
    runde(f);fahrt(lambda u:((-.70+.25*u,HY-7.7+.6*u,1.35),(0,HY-4.8,2.28)),25)
if SHOT=='n3':    # … und dann fährt sie Schritttempo; die Krabbe überholt
    markt();platzlicht(1.);J=cappy(dicht=1.);muetzchen(J);RO=_e();ob(scooter('#24c08a'),None,RO);YS=HY-4.6;K=krabbe();L_=leute((9,));a=math.pi/2
    def f(i,t):
        x=-.35+.16*t;key(RO,i,T(x,YS,1.,.0,.015*math.sin(t*22),a,1.12));capreit(J,i,t,(x-.30,YS,1.24),a,.80,kopf=(-.05,0,-.35*S_(.55,.95,t)*(1-S_(1.6,1.9,t))),braue=-1.*(1-S_(1.0,1.2,t))+.5*S_(1.0,1.2,t),lid=.25,blick=(-.6*S_(.5,.8,t),-.5*S_(.5,.8,t)),maul=.12);blatt(J,i,t,.2,.52)
        kra(K,i,t,(-2.3+2.0*t,YS-1.15,1.),a*.55,1.25,arm=.8);geh(L_[0],i,t,(-2.6+1.15*t,YS+1.35,1.),a,t*6.2,R_=wink(t));mund(L_[0],i,t,trocken=False,lach=1.,off=.95)
    runde(f);fahrt(lambda u:((.05,YS-5.4+.2*u,1.95),(.05,YS,1.95)),31)
