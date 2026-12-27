exec(open(HIER+'/vorspann7.py').read())
CY=HY-4.6
if SHOT=='i1':    # Ideen-Tafel: der Bauplan zeichnet sich von selbst, Zettel mit ? klatschen dran
    dorfplatz(keep=lambda x,y:-84<y<-40 and abs(x)<56);abendlicht(y=CY,k=1.25);r,LI=bauplan();key(r,0,T(.15,CY+.6,1.,-.05,0,-.06));TL=WO('B1','leucht');TS=WO('B1','schreib');TI_=WO('B1','idee');J=cappy(dicht=1.1);g=G();g.lathe([(.30,0),(.30,.05),(.26,.17),(.14,.25),(.001,.27)],'shell','#ffc22e',32);g.lathe([(.36,0),(.36,.03),(.30,.03)],'shell','#ffc22e',32);g.tube([(0,-.31,.03),(0,-.22,.20),(0,0,.285),(0,.22,.20),(0,.31,.03)],.025,'shell','#ffb000',10);ob(g.mesh('helm'),T(0,.05,.265,-.12),J['head'])
    NZ=[];rr=random.Random(4)
    for q,(x,z,c) in enumerate(((-1.05,3.3,'#ffe14a'),(1.05,3.2,'#ff9ac0'),(-1.08,2.2,'#8ff0a8'),(1.08,2.05,'#8fe0ff'),(-1.02,1.15,'#ffb870'),(1.02,1.05,'#d2a8ff'))):
        e=_e(None,r);g=G();g.box((0,0,0),(.62,.015,.62),'matte',c,.004);ob(g.mesh('zettel'),None,e);ob(text('?',FT,.56,.008,.5,'#2a1a4a'),T(0,-.014,0,math.pi/2),e);NZ.append((e,x,z,TS+.02+.15*q,rr.uniform(-.2,.2)))
    L_=[figur(k,NN,k==1) for k,NN in((9,'buddiesmum91'),(4,'wilma.bchmn'))];X=schatten();m=len(LI)
    def f(i,t):
        for q,(o,M) in enumerate(LI):z=.45+(TL+.55-.45)*q/m;u=min(1,max(0,(t-z)/.10));(i<0 or -.1<t-z<.3) and key(o,i,M@T(s=(1,1,max(.001,u))) if u>0 else M@T(s=.001))
        for e,x,z,t0,a in NZ:w=t-t0;u=min(1,max(0,w/.12));key(e,i,T(x,-.10-1.6*(1-u),z+.3*(1-u),0,a,0,(1+.7*(1-u)) if w>0 else .001))
        tk=S_(TS-.1,TS+.15,t);cap(J,i,t,(-.95,CY-.95,1.),.45+1.6*(1-tk)*.55,maul=.35+.35*abs(math.sin(t*9))*tk,kopf=(-.22+.08*tk,.10*math.sin(t*3),.35*(1-tk)),braue=.9,hop=.10*abs(math.sin(t*8))*tk,ohr=1.)
        for q,Z in enumerate(L_):x=(-1.95,2.0)[q];s=(1,-1)[q];steh(Z,i,t,(x,CY-.15+.2*q,1.),s*(1.1*(1-tk)+.3),(-.25*(1-tk),0,s*.35*(1-tk)),L=(-1.4*(1-tk)-.25,1.5*(1-tk)+.1,0,.1),R_=(-1.45,.15+.12*math.sin(t*9),0,.0 if q else .25) if tk>.5 else (-.3,1.3,0,-.2));mund(Z,i,t,trocken=False,lach=.9,**redet(t+q))
        steh(X,i,t,(1.75+.45*S_(TI_,TI_+.4,t),CY+1.35,1.),-.3,(0,0,.3),.1);mund(X,i,t)
    runde(f);fahrt(lambda u:((.75-1.0*u,CY-7.7+1.0*u,2.45+.1*u),(.05,CY+.2,2.78)),29)
if SHOT=='i2':    # Der Leuchtturm als Traum aus Bauplan-Linien, alle jubeln
    markt(baum=False,feld=(-13,13,-17,-1.2));platzlicht(.95);r,b=leuchtturm_licht();TM=WO('B2','muscheltal');J=cappy(dicht=.9);NM=CAST;L_=[figur(q,NM[q],q in(1,5)) for q in range(8)];PO=[(-1.75,-1.9),(1.8,-1.8),(-2.4,-.2),(2.5,-.1),(-1.0,-.9),(1.1,-.8),(-2.9,1.7),(2.9,1.8)];licht((0,CY-.8,4.6),260,(.45,.75,1.),.7)
    def f(i,t):
        u=min(1,t/.42);z=1-(1-u)**3;key(r,i,T(0,CY+2.6,1.,0,0,.2*t,(1.12,1.12,max(.001,1.12*z*(1+.06*math.sin(max(0,t-.42)*18)*math.exp(-max(0,t-.42)*6))))));key(b,i,T(0,0,5.55,0,0,-.9+1.9*t));bt=t*2.4;s_=math.sin(math.pi*bt);h=abs(s_);cap(J,i,t,(0,CY-2.3,1.),.22*s_,maul=.7,kopf=(-.16,.22*s_,0),braue=.9,hop=.32*h,sq=.12*(1-h)**2,ohr=2.);blatt(J,i,t,1.)
        for q,M in enumerate(L_):p=PO[q];tanz(M,i,t,(p[0],CY+p[1],1.),-.12*p[0],bt+(q%2)*.06,1.,.26,0);mund(M,i,t,trocken=False,lach=1.,ruf=.7,off=1.05)
    runde(f);HOOK.append(konfetti((0,CY-1,1.),(10,6,8),220,7,1.4));fahrt(lambda u:((.9-1.5*u,CY-9.6+.6*u,1.9),(0,CY+.6,3.75)),25)
