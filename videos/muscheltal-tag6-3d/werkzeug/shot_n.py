exec(open(HIER+'/vorspann6.py').read())
if SHOT=='n1':    # gelbe Augen im Dunkeln, dann schießt der Schatten auf dem getunten Roller vorbei
    markt(feld=(-9,34,-19,-1.2));platzlicht(.85);X=schatten();RO=tuningroller();FL=flammen(RO);L_=leute((0,3),(3,));T0=WO('S2','auf')-.05;T1=T0+.62
    P=[(-.30,3.2),(-.25,.4),(.1,-3.2),(.95,-8.6),(3.4,-11.0),(8.,-11.6),(16.,-10.9),(29.,-8.6)];ZP=[T0+x for x in(0,.34,.55,.72,.95,1.3,1.75,2.4)]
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
if SHOT=='n2':    # HINTERHER! Sprung auf den eigenen Roller, Pfoten knallen an den Lenker
    markt();platzlicht(1.);J=cappy(dicht=1.1);muetzchen(J);RO=cappyroller();YS=HY-4.6;licht((-1.3,YS-2.6,1.7),130,(1.,.82,.6),.5)
    def f(i,t):
        u=S_(0,.20,t);sq=.12*math.exp(-((t-.25)*13)**2);an_=S_(1.25,1.75,t);capsteht(J,RO,i,t,(0,YS-.9*an_**2,1.),.10*math.sin(t*3)*(1-an_),k=.86-.10*an_,hub=.55*(1-u)**2,vor=.05,weg=.9*an_**2,lenk=.12*math.sin(t*5),kopf=(-.10-.14*S_(.1,.3,t)+.20*an_,.05*math.sin(t*7),.10*math.sin(t*9)),braue=-1.,lid=.12,maul=1.15*S_(.02,.10,t)*(1-S_(1.4,1.6,t)),sq=sq,ohr=3,blinz=False);blatt(J,i,t,1.3,.52)
    runde(f);fahrt(lambda u:((-1.05+.35*u,HY-8.3+.1*u,1.75),(0,HY-5.0,1.98)),25)
if SHOT=='n3':    # … und dann muss sie mit dem Hinterfuß anschieben; die Krabbe überholt
    markt();platzlicht(1.);J=cappy(dicht=1.);muetzchen(J);RO=cappyroller();YS=HY-4.6;K=krabbe();L_=leute((9,));a=math.pi/2;KT=1.25
    def fx(t):c=KT*t+.05;return -.55+.42*t+.055*math.sin(math.tau*(c-.30))
    def f(i,t):
        x=fx(t);bl=S_(.55,.95,t)*(1-S_(1.7,1.95,t));capsteht(J,RO,i,t,(x,YS,1.),a,k=.86,vor=.05,kick=KT*t+.05,weg=x,lenk=.05*math.sin(t*6),kopf=(-.05+.05*math.sin(math.tau*KT*t),0,-.40*bl),braue=-1.*(1-S_(1.0,1.2,t))+.5*S_(1.0,1.2,t),lid=.22,blick=(-.6*bl,-.5*bl),maul=.10+.22*max(0,math.sin(math.tau*KT*t)));blatt(J,i,t,.25,.52)
        kra(K,i,t,(-2.6+2.0*t,YS-1.35,1.),a*.55,.95,arm=.8);geh(L_[0],i,t,(-2.9+1.15*t,YS+1.45,1.),a,t*6.2,R_=wink(t));mund(L_[0],i,t,trocken=False,lach=1.,off=.95)
    runde(f);fahrt(lambda u:((.05+.30*u,YS-5.6+.2*u,1.95),(.0+.25*u,YS,1.78)),31)
