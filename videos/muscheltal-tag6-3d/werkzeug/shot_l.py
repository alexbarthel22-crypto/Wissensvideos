exec(open(HIER+'/vorspann6.py').read())
CY=HY-4.6
if SHOT in('l1','l2'):
    markt();platzlicht(1.05);J=cappy(dicht=1.);mu=muetzchen(J)
    g=G();g.box((0,0,.36),(2.5,.7,.72),'wood','#a4703c',.03);g.box((0,0,.74),(2.7,.9,.09),'wood','#c99a5a',.03);[g.box((-1.05+q*.42,-.365,.36),(.36,.03,.60),'wood',V('#8a5a2c',.1),.01) for q in range(6)];kette(g,(-1.35,-.47,.71),(1.35,-.47,.71),.10,13,.05);DY=CY-1.15
    g.box((0,1.15,.09),(1.0,1.5,.18),'wood','#8a5a2c',.03);ob(g.mesh('tresen'),T(0,DY,1.));ob(text('FRAG CAPPY',FT,.36,.03,2.2,'#ffe39a',None,.006),T(0,DY-.40,1.20,math.pi/2))
    L_=leute((7,8,9),(8,))
    if SHOT=='l1':    # jede Frage wird weggestempelt
        FR=[('Wie angle ich?',-1),('Wo gibt’s Taler?',1),('Wo ist der Meerkauf?',-1),('Wie adoptier ich?',1)];B=[blase(s,'#2f7fe0',1.62,.50,False)[0] for s,_ in FR];HK=[];T1=WO('T6','jede')
        for q in range(4):g=G();g.ell((0,0,0),(.42,.10,.42),'shell','#2fbf5f',30);g.tube([(-.20,-.12,.0),(-.05,-.13,-.16),(.24,-.12,.20)],[.055,.06,.055],'shell','#ffffff',12);HK.append(ob(g.mesh('hk')))
        ZT=[.95,1.85,2.75,3.45];ZB=3.24
        def f(i,t):
            sl=0
            for q,(b,h,z) in enumerate(zip(B,HK,ZT)):
                s=FR[q][1];u=S_(z-.75,z-.30,t);w=t-z;X=Vector((s*1.2,DY-1.3,1.35)).lerp(Vector((s*.34,DY-.25,ZB)),u);pop=min(1,max(.001,(t-z+.85)/.18));key(b,i,T(*X,0,0,-s*.12+.04*math.sin(t*6),max(.001,(pop if w<0 else max(0,1-w/.10))*.86)))
                e=0 if w<0 else (1+.32*math.exp(-w*9)*math.cos(w*20)*(w<.5))*(1-S_(.55,.68,w));key(h,i,T(X.x,X.y-.1,X.z,0,0,-s*.1,max(.001,e*.62)));sl+=math.exp(-((t-z)*13)**2)*s
            cap(J,i,t,(0,CY,1.18),.10*sl,maul=.25+.5*abs(sl)+.2*max(0,math.sin(t*17)),kopf=(-.10-.12*abs(sl),.16*sl,.34*sl),braue=.55,blick=(.5*sl,.3),hop=.10*abs(sl));blatt(J,i,t,.3,.52)
            for q,L in enumerate(L_):
                p=((-1.12,.55,1.15),(1.16,.50,-1.15),(1.75,1.5,-.8))[q];h=.5+.5*math.sin(t*5+q*2);steh(L,i,t,(p[0],CY+p[1],1.),p[2],(-.12,0,0),L=(-2.5-.2*h,.5,0,-.1) if q%2==0 else (-.3,.9,0,.1),R_=(-2.5-.2*h,.5,0,.1) if q%2 else (-.3,.9,0,-.1),dz=.05*abs(math.sin(t*7+q)));mund(L,i,t,trocken=False,off=.95,**redet(t+q))
        runde(f);fahrt(lambda u:((.5-1.0*u,CY-6.4+.5*u,2.75),(0,CY-.7,2.62)),32)
    else:             # riesige rote Frage kracht runter
        TB=WO('T6','wer');B,_=blase('WER WAR DAS?!','#e3122e',2.75,.95,False);RD=licht((0,CY-3.2,4.2),0,(1.,.12,.10),1.)
        def f(i,t):
            w=t-TB;z=3.75 if w>=0 else 3.75+16*w*w;s=1+(.22*math.exp(-w*8)*math.cos(w*30) if w>=0 else 0);key(B,i,T(0,DY-.2,z if t>TB-.7 else 14,.0,0,.035*math.sin(t*50)*math.exp(-max(0,w)*2),s));RD.data.energy=330*max(0,min(1,w*20))*(.65+.35*math.sin(t*20));RD.data.keyframe_insert('energy',frame=i)
            e=S_(TB,TB+.12,t);z_=.03*math.sin(t*50)*e;cap(J,i,t,(z_,CY,1.18),0,maul=.05+.95*e*(.8+.2*math.sin(t*30)),kopf=(.06-.20*e,0,.30*math.sin(t*2.6)*(1-e)),braue=.2-1.2*e,lid=.30*(1-e)+.10*e,trau=0,hop=.12*max(0,math.sin((t-TB)*13))*e*(w<.8),blinz=False);blatt(J,i,t,1.*e,.52)
            for q,L in enumerate(L_):
                p=((-1.55,-.7,.4),(1.55,-.6,-.4),(1.25,1.9,-.3))[q];h=S_(.15+.1*q,.4+.1*q,t);du=math.exp(-((w-.16)*7)**2) if w>0 else 0;steh(L,i,t,(p[0],CY+p[1],1.),p[2],(.05+.25*du,.14*math.sin(t*3+q),.35*math.sin(t*2+q)),L=(-.35-.9*h,1.35,0,-.75*h),R_=(-.35-.9*h,1.35,0,.75*h),bL=(-.45*du,.9*du),bR=(-.45*du,.9*du));mund(L,i,t,lach=0,oh=.5+.4*e,angst=.6,off=1.,br=.02)
        runde(f);fahrt(lambda u:((.5*math.sin(u*2),CY-5.6-.3*S_(.35,.55,u),2.3),(0,CY-.6,2.25+.42*S_(.35,.5,u))),30)
