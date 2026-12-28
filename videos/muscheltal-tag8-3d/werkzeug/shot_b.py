exec(open(HIER+'/vorspann8.py').read())
MY=-13.5;MX8=0.;NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
def szene(k=1.,nk=143,sch=True):
    himmel8(k);insel();palastplatz();ob(LAT(),T(-5.2,-20,1,s=1.1)) if 0 else None;return losmaschine(T(MX8,MY,1.),nk,sch=sch)
def spot(p,z,e,c=(1.,.86,.55),w=.55,r=.2):
    l=licht(p,e,c,r);l.data.type='SPOT';l.data.spot_size=w;l.data.spot_blend=.45;l.rotation_mode='QUATERNION';l.rotation_quaternion=(Vector(z)-Vector(p)).to_track_quat('-Z','Y');return l
if SHOT=='b1':    # Losmaschine von unten herauf, Cappy hängt sich an den Hebel
    LM=szene();TH=WO('L1','hebel');TK=WO('L1','krone');J=cappy(dicht=1.05);L_=[figur(q,NM8[q],q in(1,6)) for q in range(9)];PO=[(-1.5,-5.6),(-3.2,-6.3),(-2.6,-4.3),(-3.6,-2.8),(5.4,-3.0),(-4.3,-1.2),(4.6,-3.6),(-4.9,-5.6),(4.9,-1.4)];licht((-3.4,MY-7.5,6.),1300,(1.,.76,.52),1.);licht((4.,MY-5.,4.),700,(.62,.60,1.),1.);licht((0,MY,4.6),190,(1.,.86,.6),.6)
    HB=Vector((2.35,-.55,2.05+0));r0=Vector((MX8,MY,1.))
    def f(i,t):
        d=S_(TH+.02,TH+.36,t);wi=1.28*d+.05*math.sin(t*23)*S_(TH+.36,TH+.4,t);key(LM['hebel'],i,T(HB.x,HB.y,HB.z,wi+.0*t,0,.0));lauf(LM,i,t,7+9*d);ph=t*1.9+(max(0,t-TH)**2)*9.;wirbel(LM,i,t,.55+.45*S_(TH,TH+.4,t),ph)
        kn=r0+HB+Matrix.Rotation(wi,3,'X')@Vector((.11,-.11,1.68))
        if t<TH-.42:u=S_(.2,TH-.45,t);p=Vector((4.9,MY-3.6,1.)).lerp(Vector((3.25,MY-1.6,1.)),u);cap(J,i,t,(p.x,p.y,1.),-math.pi*.72,maul=.35,kopf=(-.35,0,0),braue=.8,gang=t*13*(u<1),amp=.6);blatt(J,i,t,.6)
        else:
            u=S_(TH-.42,TH,t);A=Vector((3.25,MY-1.6,1.));B=kn+Vector((.30,-.50,-1.28));p=A.lerp(B,u);p.z+=.5*math.sin(math.pi*u);k_=1.20*u;cap(J,i,t,(0,0,0),0,maul=.8,kopf=(.55*u,0,.2*math.sin(t*9)),braue=1.,beine=(-1.9*u-.5,-1.9*u-.5,.5*math.sin(t*16)*u,-.5*math.sin(t*16)*u),ohr=2.,blinz=False);key(J['root'],i,T(p.x,p.y,p.z,0,0,math.pi+.12*math.sin(t*11)*u)@T(rx=-k_)@T(0,.0,0));blatt(J,i,t,.8)
        for q,Z in enumerate(L_):x,y=PO[q];h=S_(TK,TK+.2,t);a=math.pi-math.atan2(0-x,0-y)*-1;a=math.atan2(-(0-x)*-1,(0-y)*-1);hp=.16*abs(math.sin(t*8+q))*h;steh(Z,i,t,(x,MY+y,1.),math.pi+x*.13,(-.42,0,0),0,1.,hp,(-.5-2.1*h,.4,0,-.25),(-.5-2.1*h,.4,0,.25),boden=hp<.02);mund(Z,i,t,trocken=False,lach=.9,ruf=.5*h,off=1.1)
    runde(f);HOOK.append(funken((MX8,MY-.5,9.6),90,4,'#ffe28a',2.4,WO('L1','eine'),1.1,1.2,.05))
    def k(u):t=u*(n-1)/FPS;w=S_(-.3,1.5,t);w2=S_(TK+.2,TH+.15,t);e=Vector((-3.2,MY-10.6,1.7)).lerp(Vector((-.6,MY-11.6,3.0)),w).lerp(Vector((2.6,MY-8.6,2.6)),w2);z=Vector((0,MY,3.0)).lerp(Vector((0,MY,5.9)),w).lerp(Vector((1.5,MY-.6,4.1)),w2);return tuple(e),tuple(z)
    fahrt(k,24)
if SHOT=='b2':    # Licht aus. Eine goldene Kugel rollt in Zeitlupe die Rutsche hinab und bleibt an der Kante liegen
    LM=szene(.16,90,False);K=loskugel(0,'?',.30,True);TE_=WO('L2','eins');licht((0,MY,5.),70,(1.,.72,.5),.6);SW=spot((-1.5,MY-6.5,9.),(0,MY-4.2,2.8),5200,(1.,.90,.68),.62);spot((3.5,MY-1.,6.),(.2,MY-4.6,3.),1500,(.55,.62,1.),.7);L_=[figur(q,NM8[q]) for q in(0,2,3,5)];PO=[(-2.7,-4.6),(-2.2,-5.9),(2.1,-4.4),(2.4,-5.8)]
    def ku(t):return .02+.905*(S_(-.3,TE_*1.05,t)*.55+.45*max(0,min(1,(t+.1)/(TE_+.1)))) if t<TE_ else .925+.052*(1-math.exp(-(t-TE_)*7))+.012*math.sin((t-TE_)*9)*math.exp(-(t-TE_)*.6)
    LG=[0.]
    def f(i,t):
        wirbel(LM,i,t,0.,0.);u=ku(t);p=rinne(u);p2=rinne(u+.01);d=(p2-p).normalized();ax=Vector((0,0,1)).cross(d).normalized();s=0;q=0.
        while q<u:s+=(rinne(min(1,q+.01))-rinne(q)).length;q+=.01
        key(K,i,Matrix.Translation(Vector((MX8,MY,1.))+p+Vector((0,0,.27)))@Matrix.Rotation(-s/.30,4,ax)@T(rz=.2))
        for q_,Z in enumerate(L_):x,y=PO[q_];lk=p-Vector((x,y,0));steh(Z,i,t,(x,MY+y,1.),math.atan2(lk.x,-lk.y),(-.06,0,0),.10,L=(-1.5,2.1,0,.25),R_=(-1.5,2.1,0,-.25));mund(Z,i,t,lach=0,oh=.55,angst=.35,off=1.18,br=.03)
    runde(f)
    def k(u):t=u*(n-1)/FPS;p=rinne(ku(t))+Vector((MX8,MY,1.3));w=S_(.2,TE_+.1,t);o=Vector((-1.5,-2.2,1.0)).lerp(Vector((1.35,-1.65,.80)),w);return tuple(p+o),tuple(p+Vector((0,.10,.02)))
    fahrt(k,31,dof=(1.6,lambda t:1.0) if 0 else None)
if SHOT=='b3':    # Cappy steht auf den Hinterbeinen, hält sich die Augen zu und linst durch
    LM=szene(.22,60,False);Y=MY-8.6;J=cappy(dicht=1.4);spot((-1.4,Y-4.6,5.),(0,Y,1.6),2300,(1.,.88,.66),.7);licht((1.9,Y+1.4,2.8),100,(.5,.58,1.),.4);licht((0,Y-3.2,1.5),26,(1.,.85,.68),.6);TH=WO('C2','hinsehen');BK=float(os.environ.get('BK','.92'))
    def f(i,t):
        wirbel(LM,i,t,0.,0.);p=S_(TH+.12,TH+.35,t);z=.010*math.sin(t*44);k_=BK+.02*math.sin(t*5);tr=.10*math.sin(t*9)
        cap(J,i,t,(0,0,0),0,maul=spr('C2',t)*.6,kopf=(k_-.06,z*2,.05*math.sin(t*5)),braue=.7,trau=1.*p,lid=1.-.95*p,ohr=1.8,blinz=False,blick=(.2*p,0),beine=(0,0,k_-.04+tr,k_-.04-tr));key(J['root'],i,T(z,Y,1.,0,.03*math.sin(t*9),0)@T(rx=-k_)@T(0,-.62,0));blatt(J,i,t,.7)
        bpy.context.view_layer.update();I=J['root'].matrix_world.inverted();I3=I.to_3x3()
        for q,s in((2,-1),(3,1)):bein(J,i,q,I@Vector((z+s*.31,Y-.34,1.135+.015*math.sin(t*16+q*2))),I3@Vector((s*.35,-.25,1.)))   # sitzt, Hinterpfoten nach vorn gestreckt
        for q,s in((0,-1),(1,1)):
            e=J['auge'][q].matrix_world.translation;v=p*(q==1);bein(J,i,q,I@(e+Vector((s*(.015+.13*v),-.17,.055-.20*v))),I3@Vector((-s*.25,-.25,.95)))
    runde(f);fahrt(lambda u:((.35-.20*u,Y-3.55+.35*u,1.75),(0,Y-.1,1.78)),31)
if SHOT=='b4':    # Kugel kippt, fällt, springt auf: Gold, Licht, Name
    LM=szene(.30,90,False);TS=WO('L3','sofie');K=loskugel(0,'?',.30,True);SW=spot((0,MY-9.,9.5),(0,MY-7.2,1.5),4200,(1.,.90,.66),.62);YB=MY-7.6;AU=licht((0,YB-.4,1.7),0,(1.,.82,.42),.25)
    H=[]
    for s in(-1,1):
        e=_e();g=G();R1=.30;m=[(R1*math.sin(a),R1*math.cos(a)) for a in(k/20*math.pi/2 for k in range(21))];g.lathe([(x if x>1e-4 else .001,z) for x,z in m[::-1]],'gold','#ffc22e',44);g.lathe([(R1*.92,0),(R1*.80,.10),(.001,.24)],'shell','#fff3c4',44);g.tube([(R1*math.cos(a),R1*math.sin(a),0) for a in(k/40*math.tau for k in range(40))],.016,'gold','#fff0b0',8,closed=True);ob(g.mesh('halb'),T(rx=0 if s>0 else math.pi),e);H.append(e)
    GS=goldschild('@sofie9668',None,2.75,.80);KR=_e();kron(.42,KR);kan=rinne(.98)+Vector((MX8,MY,1.27));TF_=.34;fl=[(0,TF_)];D1=.42;TB=TF_+D1;TO=TS-.06
    def f(i,t):
        wirbel(LM,i,t,0.,0.)
        if t<TF_:w=.05*math.sin(t*15)*(1-t/TF_);p=kan+Vector((0,-.12*S_(.10,TF_,t)-.0,-.02*S_(.1,TF_,t)))+Vector((0,w,0))
        elif t<TB:u=(t-TF_)/D1;p=(kan+Vector((0,-.12,-.02))).lerp(Vector((0,YB+.25,1.33)),u);p.z=kan.z-.02+(1.33-kan.z+.02)*u*u
        else:
            w=t-TB;Tb=max(.12,TO-TB);u=min(1,w/Tb);p=Vector((0,YB+.25-.35*u,1.33+4*.62*u*(1-u) if u<1 else 1.33))
        off=S_(TO,TO+.16,t)
        key(K,i,T(p.x,p.y,p.z,-3.0*t,0,0) if t<TO else T(0,0,-90,s=.001))
        for q,e in enumerate(H):s=1 if q==0 else -1;key(e,i,T(0,0,-90,s=.001) if t<TO else T(s*(.02+.95*off),YB-.1+.15*off,1.33+.35*math.sin(math.pi*min(1,(t-TO)/.5))*1.,0,s*(1.0+1.3*off),0))
        u=S_(TO,TO+.30,t);b=.10*math.exp(-max(0,t-TO-.3)*6)*math.sin(max(0,t-TO-.3)*20);z=1.35+1.25*u;key(GS,i,T(0,YB-.35-1.15*u,z+.03*math.sin(t*3),0,.03*math.sin(t*2.3),(1-u)*7,max(.001,u*(1+b)*1.0)))
        v=S_(TO+.42,TO+.66,t);v=v*v;key(KR,i,T(0,YB-1.42,5.4-(5.4-3.06)*v+.10*math.exp(-max(0,t-TO-.66)*8)*abs(math.sin(max(0,t-TO-.66)*17)),-.10,0,.4,s=1.) if t>TO+.3 else T(0,0,-90,s=.001));AU.data.energy=520*S_(TO-.03,TO+.06,t)*(1-.55*S_(TO+.2,TO+.8,t));AU.data.keyframe_insert('energy',frame=i)
    runde(f);HOOK.append(funken((0,YB-.2,1.6),150,4,'#ffe28a',2.0,TO,1.3,1.4,.035));rr=random.Random(2);KO=[]
    for q in range(120):g=G();g.box((0,0,0),(.05,.004,.08),'cloth',KF[q%7],.0);a=rr.random()*6.28;v=rr.uniform(1.,4.4);KO.append((ob(g.mesh('kon')),TO+.02,(0,YB,1.4),(v*math.cos(a),v*math.sin(a)*.6-.6,rr.uniform(3.,7.5)),(rr.uniform(-9,9),rr.uniform(-9,9),rr.uniform(-9,9))))
    wurfteile(KO,0,n,FPS)
    def k(u):t=u*(n-1)/FPS;w=S_(TF_,TB+.1,t);w2=S_(TO,TO+.35,t);b=.05*math.exp(-abs(t-TB)*14)*(t>TB)+.05*math.exp(-max(0,t-TO)*6)*(t>TO);e=Vector((1.15,MY-8.0,3.25)).lerp(Vector((.35,YB-3.1,1.75)),w).lerp(Vector((0,YB-5.7,2.3)),w2);z=Vector((0,MY-6.1,3.2)).lerp(Vector((0,YB,1.6)),w).lerp(Vector((0,YB-1.2,2.55)),w2);return (e.x+b*math.sin(t*63),e.y,e.z+b*math.cos(t*57)),tuple(z)
    fahrt(k,28)
if SHOT=='b5':    # Sofie bekommt die Krone, alle jubeln
    LM=szene(1.,143);YS=MY-8.2;A=human(None,'#f3c9a0','#e6b54c','#ffffff','#7a3ff0',True,wer='f2');KR=_e(None,A['head']);kron(.235,KR,T());licht((-2.2,YS-4.2,4.2),430,(1.,.80,.58),.8);licht((2.6,YS-2.,3.2),200,(.80,.66,1.),.7);spot((0,YS-3.,9.),(0,YS,1.5),3200,(1.,.88,.6),.42);TR=WO('L4','regel');TD=WO('L4','dringend')
    # Umhang mit Hermelinrand
    g=G();m=16;vs=[];F=[]
    for a in range(m+1):
        for b in range(12):u=a/m*2-1;v=b/11;w=u*(1.35+.35*v);r_=.215+.20*v;vs.append((r_*math.sin(w)*(1.05),.045+r_*.92*math.cos(w)*1.,1.14-.92*v+.012*math.sin(u*22)*v))
    for a in range(m):
        for b in range(11):q=a*12+b;F.append((q,q+1,q+13,q+12))
    g.add(vs,F,'cloth','#a30f2e');g.tube([vs[a*12+11] for a in range(m+1)],.040,'cloth','#fff8ee',10);[g.tube([vs[a*12+b] for b in range(12)],.030,'cloth','#fff8ee',10) for a in(0,m)];g.tube([vs[a*12] for a in range(m+1)],.045,'cloth','#fff8ee',10);ob(g.mesh('umhang'),T(0,0,-.62),A['body']);GS=goldschild('@sofie9668',None,2.5,.66);PF=_e();g=G();[g.tube([(s*.95,.05,-1.0),(s*.95,.05,.0)],.04,'gold','#ffc64a',10) for s in(-1,1)];ob(g.mesh('pf'),None,GS)
    L_=[figur(q,NM8[q],q==1) for q in range(6)];PO=[(-1.35,.55),(1.55,.8),(-2.3,1.4),(2.6,1.45),(-3.3,2.2),(3.5,2.4)];J=cappy(dicht=1.05);HOOK.append(konfetti((0,YS,1.),(9,7,8),260,7,1.4))
    def f(i,t):
        wirbel(LM,i,t,1.,t*4.);lauf(LM,i,t,10.);h=.10*abs(math.sin(t*7));wv=.35*math.sin(t*9);ja=1-S_(TR-.35,TR,t)*(1-S_(TD-.1,TD+.2,t));steh(A,i,t,(0,YS-.7,1.),.05*math.sin(t*2),(-.10,.05*math.sin(t*3),.06*math.sin(t*2.1)),0,1.12,h*ja,(-2.5*ja-.5*(1-ja),.35+1.2*(1-ja),0,-.30+.2*wv),(-2.5,.35,0,.30+.2*wv) if ja>.5 else (-2.2,.35,0,.12),boden=h*ja<.02);mund(A,i,t,trocken=False,lach=1.,ruf=.45*ja,off=1.1,br=.02);key(KR,i,T(0,.03,.45+.03*abs(math.sin(t*7+.6))*ja,-.05,0,.2))
        key(GS,i,T(0,YS-1.45,1.42,-.10,.012*math.sin(t*3),0,.98));cap(J,i,t,(1.25,YS-1.05,1.),-.40,maul=.5+.2*math.sin(t*8),kopf=(-.22,.1*math.sin(t*4),-.3),braue=.8,hop=.16*abs(math.sin(t*8)),ohr=2.);blatt(J,i,t,.8)
        for q,Z in enumerate(L_):p=PO[q];tanz(Z,i,t,(p[0],YS+p[1],1.),-.10*p[0],t*2.4+q*.13,1.,.20,0);mund(Z,i,t,trocken=False,lach=1.,ruf=.7,off=1.05)
    runde(f);fahrt(lambda u:((1.0-1.7*u,YS-5.9+.7*u,2.1),(0,YS+.2,2.45)),27)
