exec(open(HIER+'/vorspann7.py').read())
CY=HY-4.8
if SHOT=='e1':    # Einzug 1: Riesen-Handy am Strand, @dein.name springt gegen den Folgen-Knopf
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
    runde(f);fahrt(lambda u:((-.55+.55*u,CY-5.6+.5*u,2.2),(.22,CY+.6,2.42)),28)
if SHOT=='e2':    # Einzug 2: Schlafen unterm Sternenhimmel
    nacht(.9);IN=insel();sandflaeche(IN,-6,6,HY-14,HY-1.2,lambda X,Y:1.+0*X);meer();dorf(keep=lambda x,y:-84<y<-40 and abs(x)<56);PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k,.95)) for k,(x,y) in enumerate(((-3.6,-1.4),(3.9,-1.)))];licht((-1.8,CY-2.4,3.4),170,(.55,.68,1.),.8);licht((1.6,CY+.2,2.),60,(1.,.72,.4),.3)
    B=_e(T(0,CY,1.,0,0,-.5));o=bett();o.parent=B;D=decke(B);J=human(None,*LOOK[4][:5],wer=LOOK[4][5]);J['root'].parent=B;[setattr(o_,'hide_render',True) for s_ in 'LR' for q_ in ([J['leg'+s_]]+list(J['k_leg'+s_])) if hasattr(q_,'children_recursive') for o_ in [q_]+list(q_.children_recursive) if o_.type=='MESH'];ey=[J['F']['J']['auge'+s_]['_l'] for s_ in 'LR'];em=(Vector(ey[0])+Vector(ey[1]))/2;g=G();[g.ell((em.x+s_*.105,em.y-.045,em.z),(.135,.055,.10),'cloth','#7a5cff',20) for s_ in(-1,1)];g.ell((em.x,em.y-.05,em.z+.01),(.09,.05,.07),'cloth','#7a5cff',16);[g.tube([(em.x+s_*.105+.07*math.cos(a),em.y-.108,em.z-.045*math.sin(a)) for a in(math.pi*k/8 for k in range(1,8))],.010,'shell','#ffffff',8) for s_ in(-1,1)];ob(g.mesh('maske'),None,J['F']['J']['augeL'].parent);ZZ=[ob(nurmat(text('Z',FT,.42,.04,.6,'#fff',None,.008),neon('#ffe08a',2.))) for _ in range(4)];X=schatten()
    def f(i,t):
        br=.018*math.sin(t*4);key(J['root'],i,T(0,-.62,.66+br*.3,-math.pi/2,0,0));key(J['body'],i,T());key(J['head'],i,T(0,0,1.2,-.05,.22+.03*math.sin(t*2),.1));arme(J,i,(-.12,.2,0,.05),(-.12,.2,0,-.05));glied(J,i,'legL',0,0);glied(J,i,'legR',0,0);mimik(J['F'],i,t,dict(lach=.5,blink=1.),1.,-.13,(0,0),0.);key(D,i,T(0,0,br,s=(1,1,1+br)))
        for q,o_ in enumerate(ZZ):v=(t*.8+q*.25)%1;key(o_,i,T(.45+.65*v+.10*math.sin(v*9),CY+.75,1.95+1.55*v,math.pi/2,.15*math.sin(v*7),0,.35+.9*v))
    runde(f);fahrt(lambda u:((1.15-.3*u,CY-3.4+.3*u,3.0),(.05,CY+.15,2.12)),28)
if SHOT=='e3':    # Einzug 3: Morgensonne, zwei Hütten knallen vom Himmel, Namen dran
    tag(-2.2,.42,4.9);IN=insel();sandflaeche(IN,-7.5,7.5,HY-14,HY-1.2,lambda X,Y:1.+0*X);meer();dorf(keep=lambda x,y:-96<y<-50 and abs(x)<60 and not(abs(x)<8 and y<-90));PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k,.95)) for k,(x,y) in enumerate(((-6.4,1.4),(6.6,1.2)))]
    T1=.16;T2=WO('E1','deine')-.12;LA=((-1.85,HY+1.6,T1,'seraina_mausi',6),(1.85,HY+.9,T2,'nakima.__',7));L_=[]
    for q,(x,y,t0,nm,k) in enumerate(LA):
        fall(ob(hut(q==0,q+1)),T(x,y,1.,0,0,.12*(1 if x<0 else -1)),t0,9.,.24,.12);staub(x,y,t0+.24,22,2.0,q);stelle_=schild(nm,FI,w=2.3);M=T((-1.78,1.78)[q],HY-2.5,1.,0,0,0,.98);fall(ob(stelle_[0]),M,t0+.26,6,.22,.16);fall(ob(stelle_[1]),M@T(0,-.06,.72,math.pi/2),t0+.26,6,.22,0);L_.append(human(None,*LOOK[k][:5],wer=LOOK[k][5]))
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(3.6,9.5),HY-rr.uniform(-1.6,2.6),.99,0,0,q)) for q in range(40)]
    def f(i,t):
        for q,(J,(x,y,t0,nm,k)) in enumerate(zip(L_,LA)):
            w=t-t0-.24;h=max(0,math.sin(min(math.pi,max(0,w)*7)))*.42 if w<.45 else .20*abs(math.sin((w-.45)*8));s=1 if x<0 else -1;up=S_(.0,.18,w);steh(J,i,t,((-.36,.40)[q],HY-3.9-.15*q,1.+h),-.16*s+(1-S_(.25,.5,w))*(math.pi-.4)*0,(-.12,0,0),L=(-.3-2.35*up,.35,0,-.3),R_=(-.3-2.35*up,.35,0,.3),bL=(-.4*min(1,h*4),.7*min(1,h*4)),bR=(-.2*min(1,h*4),.5*min(1,h*4)),boden=h<.02);mund(J,i,t,trocken=False,lach=1.,ruf=.75*up,oh=.7*(1-up),off=1.1,br=.02)
    runde(f);HOOK.append(konfetti((0,HY-2.5,1.),(9,5,7),150,5,1.5))
    fahrt(lambda u:((.0+beben(u*(n-1)/FPS,(T1+.24,T2+.24),.10).x,HY-11.9+.6*u,2.3+beben(u*(n-1)/FPS,(T1+.24,T2+.24),.10).z),(0,HY-1.2,2.35)),27)
