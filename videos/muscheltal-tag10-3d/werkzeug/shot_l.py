exec(open(HIER+'/vorspann8.py').read())
EXPO=.18
if SHOT=='l1':
    fest(60);rr=random.Random(2);schwarm([(rr.choice((-1,1))*rr.uniform(1.3,2.6),FY+rr.uniform(1.0,4.),rr.uniform(.2,3.4),rr.uniform(.20,.30),q) for q in range(9)],1.5,7);HOOK.append(funken((0,FY-1.7,4.4),120,5,'#ffd98a',2.3,.35,1.4,1.3,.04));runde(lambda i,t:None)
    fahrt(lambda u:(lambda z:((-1.5+1.5*z,FY+9.6-3.4*z,1.5+.9*z),(0,FY-2,2.4+1.0*z)))(S_(-.1,1.05,u)),24)
if SHOT=='l2':   # Wunsch aufschreiben und fliegen lassen
    fest(44);TF=WO('L1','lass')-.05;J=cappy(dicht=1.5);partyhut(J['head']) if 0 else None;P=Vector((.0,FY+2.,hoehe(0,FY+2.)));Z,ZO=zettel(['Ich wünsche','mir …'],1.35,.92,'Mein Wunsch für 2027');e=laterne(LF[2],None,None);g=G();[zugseil(g,[(s*.36,0,-1.19*.62),(s*.62,-.02,-1.19*.62-.55)],.012) for s in(-1,1)];ob(g.mesh('faeden'),None,_e(None,e)) if 0 else None;fa=ob(g.mesh('faeden'));PL=licht((0,0,0),70,(1.,.6,.6),.3);licht((-1.6,P.y+3.2,2.6),130,(1.,.88,.74),.7)
    g=G();g.tube([(0,0,0),(.05,-.06,.42)],.026,'shell','#ffc21f',10);g.lathe([(.001,-.07),(.026,0.),(.001,.0)],'wood','#3a2414',10);ST=ob(g.mesh('stift'))
    def f(i,t):
        w=max(0,t-TF);h=.55*w+1.35*w*w;xx=.0+.22*math.sin(w*2.2)*min(1,w);M=T(xx-.45,P.y+1.15,P.z+2.92+h+.03*math.sin(t*2.6),0,.05*math.sin(t*2)+.05*math.sin(w*3)*min(1,w),PI_);key(e,i,M@T(s=.62));key(fa,i,M);key(Z,i,M@T(0,-.04,-1.19*.62-.55,.10*math.sin(t*3)));key(PL,i,M@T(0,-.3,-.9))
        for q,o in enumerate(ZO):b=S_(.12+.42*q,.44+.42*q,t);key(o,i,T(o.matrix_basis.translation.x if i<0 else o.location.x,o.location.y,o.location.z,PI_/2,0,0,(max(.001,b),1 if b>.01 else .001,1)))
        s=min(1,max(0,(t-.12)/.84));y=(.38+.26*(s>.5));x=-.45+.95*((s*2)%1);v=S_(TF-.25,TF-.05,t);key(ST,i,M@T(x*(1-v)+1.3*v,-.12-.4*v,-1.19*.62-.55-.92*y+.04*math.sin(t*50)*(1-v)-2*v,0,-.5,0)) if v<1 else key(ST,i,T(0,0,-60,s=.001))
        cap(J,i,t,(1.10,P.y+.35,P.z),PI_+.55-.45*S_(TF,TF+.3,t),maul=.35+.4*S_(TF,TF+.2,t),kopf=(-.30-.45*S_(TF,TF+.7,t),.08*math.sin(t*2),.12*math.sin(t*1.5)),braue=.9,ohr=1.2,blick=(0,.7),hop=.12*abs(math.sin(w*8))*S_(TF,TF+.1,t)*(1-S_(TF+.9,TF+1.1,t)));blatt(J,i,t,.7)
    runde(f)
    def k(u):t=u*(n-1)/FPS;w=max(0,t-TF);z=S_(TF+.05,TF+1.2,t);return (.35-.35*z,P.y+5.3+.9*z,P.z+1.75+.3*z),(0,P.y,P.z+1.95+1.7*z)
    fahrt(k,25)
if SHOT=='l3':   # Himmel voller Wünsche
    fest(50);rr=random.Random(21);schwarm([((d*.40+1)*rr.uniform(-1,1),FY-4-d,1.5+(d+9)*rr.uniform(.02,.75),rr.uniform(.5,.95),q) for q in range(95) for d in(rr.uniform(4,60),)],.9,9);runde(lambda i,t:None);J=cappy(dicht=1.3);Y=FY+1.6
    def f(i,t):cap(J,i,t,(.0,Y,hoehe(0,Y)),.22+.0*t,kopf=(-.42,0,.10*math.sin(t*1.6)),ohr=1.,neig=-.03);blatt(J,i,t,.6)
    runde(f);fahrt(lambda u:((.5-.5*u,FY+7.4,1.0+.5*u),(0,FY-6,4.1+.9*u)),22)
