# Story „In 3 Schritten losspielen“: y1 folgen, y2 Hütte mit Namen, y3 loslaufen (Werkzeug aus muscheltal-tag7-3d, Bildhöhe 866)
exec(open(HIER+'/vorspann7.py').read())
CY=HY-4.8
if SHOT=='y1':    # Einzug 1: Riesen-Handy am Strand, @dein.name springt gegen den Folgen-Knopf
    dorfplatz(keep=lambda x,y:-84<y<-40 and abs(x)<56);abendlicht(y=CY,k=1.15);TF=WO('E1','folgen');o,fl=handy(FT,FI);HM=T(.62,CY+1.0,1.,-.06,0,-.10,(2.15,2.15,2.05));key(o,0,HM);J=figur(4,'dein.name');BT=_e(None,o)
    g=G();[g.lathe([(.001,0),(.165,0)],'shell','#ff86ae',36)];q_=ob(g.mesh('av'),T(0,-.060,1.62,math.pi/2),o);g=G()
    for q in range(9):a=(q-4)*.30;g.tube([(0,-.066,1.55),(.060*math.sin(a),-.070,1.55+.075*math.cos(a)),(.105*math.sin(a),-.066,1.55+.135*math.cos(a))],[.010,.020,.014],'shell','#fff3dc',8)
    ob(g.mesh('logo'),None,o);ob(text('@muscheltal',FI,.115,.002,.84,'#1a1d2b'),T(0,-.058,1.33,math.pi/2),o);fl(0,.62,.80,.40,neon('#dfe6f5',.55),.05,-.0555);[fl(-.27+.27*q,.62,.23,.33,neon(c,.6),.03,-.0575) for q,c in enumerate(('#ff9ac0','#8fe0ff','#ffe08a'))]
    def knopf(c,s,tc):
        e=_e(None,BT);g=G();g.box((0,0,0),(.74,.07,.20),'shell',c,.05);ob(nurmat(g.mesh('kn'),neon(c,.35)),None,e);ob(text(s,FT,.125,.006,.62,tc),T(0,-.040,0,math.pi/2),e);return e
    K1=knopf('#ff1f58','FOLGEN','#ffffff');K2=knopf('#23b86a','GEFOLGT!','#ffffff');HZ=[]
    for q in range(12):g=G();[g.ell((s*.055,0,.03),(.078,.04,.075),'shell','#ff3d78',14,(0,s*.5,0)) for s in(-1,1)];g.lathe([(.001,-.115),(.075,-.02),(.085,.01),(.001,.03)],'shell','#ff3d78',16);HZ.append(ob(g.mesh('herz')))
    TS=TF-.42;ZP=Vector((.05,CY+.42,1.98))
    def f(i,t):
        w=t-TF;dr=math.exp(-w*9) if w>=0 else 0;key(BT,i,T(0,-.075+.045*dr,1.05,0,0,0,(1+.12*dr,1,1+.12*dr)));key(K1,i,T() if w<0 else T(0,0,-90,s=.001));key(K2,i,T() if w>=0 else T(0,0,-90,s=.001))
        A=Vector((-1.75,CY-1.5,1.));B=Vector((-1.15,CY-.05,1.));lauf=S_(.0,1.,t/max(.1,TS))
        if t<TS:p=A.lerp(B,t/TS);sprint(J,i,t*12.5,p,math.atan2((B-A).x,-(B-A).y))
        else:
            u=min(1,(t-TS)/.42);la=S_(TF+.05,TF+.40,t);p=B.lerp(Vector((-.66,CY+.34,1.)),u)-Vector((.12*la,.75*la,0));z=.92*math.sin(math.pi*.5*u)*(1-la**2);steh(J,i,t,(p.x,p.y,1.+z),math.pi-.85-(math.pi-1.15)*S_(TF+.15,TF+.55,t),(-.12,0,0),L=(-.4-2.2*la,.4,0,-.25),R_=(-1.6-.95*la,.10+.3*la,0,.25*la),bL=(-.7*(1-la),1.1*(1-la)),bR=(.45*(1-la),.7*(1-la)),boden=False)
        mund(J,i,t,trocken=False,lach=1.,ruf=.5*(w>0),off=1.05)
        for q,h in enumerate(HZ):
            v=w-.03*q
            if v<0:key(h,i,T(0,0,-60,s=.001));continue
            a=q*2.4;key(h,i,T(.25+(.5+.25*(q%3))*math.cos(a)*(1-math.exp(-3*v)),CY+.45-.4*(1-math.exp(-3*v)),3.05+1.7*v-.3*v*v+.35*math.sin(a),0,0,0,2.1*min(1,v*8)*max(.001,1-v/1.1)))
    runde(f);fahrt(lambda u:((-.10,CY-6.2,2.25),(-.02,CY+.6,2.50)),40)
if SHOT=='y2':
    tag(-2.2,.42,4.9);IN=insel();sandflaeche(IN,-7.5,7.5,HY-14,HY-1.2,lambda X,Y:1.+0*X);meer();dorf(keep=lambda x,y:-96<y<-50 and abs(x)<60 and not(abs(x)<8 and y<-90));PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k,.95)) for k,(x,y) in enumerate(((-4.3,1.6),(4.6,1.2)))]
    ob(hut(True,1),T(.25,HY+1.2,1.,0,0,.10));a,b=schild('dein.name',FI,w=2.7);M=T(.95,HY-2.7,1.,0,0,-.06,1.12);ob(a,M);ob(b,M@T(0,-.06,.72,math.pi/2))
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(3.0,8.5),HY-rr.uniform(-1.6,2.2),.99,0,0,q)) for q in range(40)]
    J=human(None,*LOOK[4][:5],wer=LOOK[4][5]);steh(J,2,.3,(-1.35,HY-3.2,1.),.16,(-.10,.05,0),L=(-2.75,.35,0,-.38),R_=(-.7,1.4,0,.25),s=1.08);mund(J,2,.3,trocken=False,lach=1.,oh=.1,off=1.1)
    HOOK.append(konfetti((0,HY-1.,1.),(8,4,7),110,5,1.5));fahrt(lambda u:((.0,HY-9.6,2.1),(0,HY-1.2,2.26)),44)
if SHOT=='y3':
    tag(-2.2,.55,4.9);IN=insel();sandflaeche(IN,-9,9,HY-15,HY-1.2,lambda X,Y:1.+0*X);meer();dorf(keep=lambda x,y:-96<y<-50 and abs(x)<60 and not(abs(x)<8 and y<-90));PP=[palm(7,k) for k in(1,2,3)]
    for k,(x,y,s) in enumerate(((-4.6,.6,.92),(4.9,.2,.95),(-8.,2.5,1.))):ob(PP[k],T(x,HY+y,1,0,0,k*1.7,s))
    for k,(x,y,a) in enumerate(((-2.3,4.,.25),(2.7,4.6,-.25))):ob(hut(k==1,k+2),T(x,HY+y,1.,0,0,a))
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(3.2,9.),HY-rr.uniform(-2.6,1.6),.99,0,0,q)) for q in range(36)]
    J=human(None,*LOOK[4][:5],wer=LOOK[4][5]);sprint(J,2,.30*2.,(-.95,HY-3.6,1.02),.22);mund(J,2,.3,trocken=False,lach=1.,ruf=.35,off=1.05)
    K=cappy(dicht=1.4,frucht=True);galopp(K,2,.3,(1.05,HY-3.9,1.),-.24,.30)
    g=G()
    for q,(x,y,z) in enumerate(((-2.55,-3.1,1.55),(2.55,-3.0,1.75),(.1,-2.2,2.95),(-1.9,-1.4,2.85),(2.0,-1.4,3.0))):
        e_=_e(T(x,HY+y,z,0,0,.35-.2*q,1.));g=G();g.lathe([(.001,-.045),(.25,-.045),(.29,-.03),(.29,.03),(.25,.045),(.001,.045)],'gold','#ffc22e',40);ob(g.mesh('tl'),T(0,0,0,math.pi/2),e_);g=G();g.tube([(.235*math.cos(a/40*math.tau),-.05,.235*math.sin(a/40*math.tau)) for a in range(40)],.014,'gold','#fff0b0',8,closed=True)
        for k in range(5):w=(k-2)*.42;g.tube([(0,-.055,-.13),(.09*math.sin(w),-.066,-.13+.13*math.cos(w)),(.155*math.sin(w),-.055,-.13+.25*math.cos(w))],[.012,.026,.034],'gold','#fff0b0',8)
        ob(g.mesh('pr'),None,e_)
    fahrt(lambda u:((.0,HY-9.6,1.95),(0,HY-1.2,2.05)),43)
