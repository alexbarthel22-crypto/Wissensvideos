exec(open(HIER+'/vorspann8.py').read())
NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
def wohn():   # zwei Plätze nebeneinander am Strand der Haupt-Insel
    dorfplatz((-13,13,-25,-1.2),keep=lambda x,y:-84<y<-40 and abs(x)<56,palmen=((-7.6,1.),(7.6,.6),(-11.5,-.6),(11.4,-.4)),gras_frei=5.4)
if SHOT=='f1':    # Der Platz neben deiner Hütte leuchtet, Schild @dein.freund?, dann landet die Hütte des Freundes
    wohn();YH=HY-1.6;TN=WO('E1','neben')-.05;TZ=WO('E1','ziehen')-.05;TM=WO('E1','markier');ob(hut(False,2),T(-2.45,YH,1.,0,0,.12,.92));s1,s2=sign('dein.name',FI);ob(s1,T(-1.25,YH-3.0,1.,0,0,.1));ob(s2,T(-1.25,YH-3.06,1.62,math.pi/2,0,.1));A=human(None,'#f0c39c','#7a3d1c','#25b7ff','#2b3a67',False,wer='m1');TAGS.append((A,tf(A,'dein.name',1.99),1.99))
    g=G();P=[(1.85*math.cos(a),1.6*math.sin(a),.05) for a in(k/64*math.tau for k in range(64))];g.tube(P,.055,'glow','#fff',8,closed=True);RI=ob(nurmat(g.mesh('ring'),neon('#ffd84a',7.)));RL=licht((2.45,YH-.3,1.8),0,(1.,.80,.35),1.2);GS=goldschild('@dein.freund?',None,2.9,.70);g=G();[g.tube([(s*1.1,.05,-1.2),(s*1.1,.05,0)],.045,'gold','#ffc64a',10) for s in(-1,1)];ob(g.mesh('pf'),None,GS);H2=ob(hut(True,3));J=cappy(dicht=1.);abendlicht(y=HY-7.,k=1.2);L_=[figur(q,NM8[q]) for q in(3,4)];TL=TZ+.32
    B=human(None,'#c98a5c','#1c120d','#ff5f8f','#f2efe6',True,wer='f2');TAGS.append((B,tf(B,'dein.freund?',1.99),1.99))
    def f(i,t):
        an=S_(TN-.1,TN+.1,t);pu=1+.05*math.sin(t*9);key(RI,i,T(2.45,YH-.3,1.02,0,0,t,pu*(max(.001,an)*(1-S_(TL-.05,TL+.05,t))+.001)));RL.data.energy=260*an+500*math.exp(-abs(t-TL)*6);RL.data.keyframe_insert('energy',frame=i);u=S_(.25,.55,t);b=.12*math.exp(-max(0,t-.55)*6)*math.sin(max(0,t-.55)*20);key(GS,i,T(2.0,YH-3.3,1.95-1.8*(1-u),-.05,.02*math.sin(t*3),-.06,max(.001,.78*u*(1+b))))
        w=(t-TL);z=1.+max(0,-w)*22 if w<0 else 1.;sq=.16*math.exp(-w*5)*math.cos(w*18) if w>=0 else 0;key(H2,i,T(2.45,YH,z,0,.05*math.sin(t*9)*(w<0),-.12,(.92*(1+.4*sq),.92*(1+.4*sq),.92*(1-sq))) if w>-.6 else T(0,0,90,s=.001))
        fr=S_(TM-.1,TM+.2,t);x=2.2-1.0*0;hp=.14*abs(math.sin(t*7.5))*S_(TL,TL+.2,t);steh(A,i,t,(.0-.15*fr,YH-3.9,1.),.55*(1-fr)-.05,(-.05,0,.25*(1-fr)),0,1.12,hp,(-.5-1.9*fr,.4,0,-.15*fr),(-1.45-1.0*fr,.12+.2*fr,0,.55-.25*fr),boden=hp<.02);mund(A,i,t,trocken=False,lach=1.,ruf=.6*S_(TL,TL+.1,t),off=1.08)
        k_=S_(TL+.25,TL+.55,t);y=YH-2.6-1.5*k_;hp=.35*math.sin(math.pi*k_)+.12*abs(math.sin(t*7.5+1))*(k_>=1);steh(B,i,t,(1.5-.55*k_,y,1.),-.15,(-.08,0,0),0,1.08,hp,(-2.4,.3,0,-.2),(-2.4-.3*math.sin(t*11),.3,0,.25),boden=hp<.02) if k_>0 else weg_(B,i);mund(B,i,t,trocken=False,lach=1.,ruf=.5)
        cap(J,i,t,(-1.25,YH-4.5,1.),.25,maul=.4+.2*math.sin(t*7),kopf=(-.15,.1*math.sin(t*3),.35*(1-fr)),braue=.8,hop=.14*abs(math.sin(t*7.5))*S_(TL,TL+.1,t),ohr=1.5);blatt(J,i,t,.6)
        for q,Z in enumerate(L_):x=(-4.0,4.6)[q];e=S_(TL,TL+.2,t);tanz(Z,i,t,(x,YH-2.4,1.),-.12*x,t*2.3+q*.3,.3+.7*e,.05+.13*e,0 if e>.5 else 1);mund(Z,i,t,trocken=False,lach=1.,ruf=.6*e)
    runde(f);staubstoss((2.45,YH-.4,1.05),TL,34,4.4,5,1.1,1.,.8)
    HOOK.append(konfetti((1.5,YH-1,1.),(8,6,8),170,7,1.5,TL));fahrt(lambda u:((-.1+.8*u,YH-9.5+.6*u,1.75),(.62,YH-1.2,2.45)),21)
if SHOT=='f2':    # Alle rennen los – mitten durchs große goldene Muschel-Tor
    wohn();YH=HY-1.5;abendlicht(y=HY-7.,k=1.3);r=_e(T(0,YH,1.));g=G();P=[(2.75*math.cos(a),0,.0+3.5*math.sin(a)**.8 if 0<a<math.pi else 0.) for a in(k/40*math.pi for k in range(41))];g.tube(P,.20,'gold','#ffc64a',18);[g.lathe([(.001,0),(.46,0),(.40,.22),(.24,.32)],'gold','#ffc64a',28,(s*2.75,0,0)) for s in(-1,1)];ob(g.mesh('tor'),None,r);h=G();[h.ell((P[k][0]*1.0,-.20,P[k][2]),(.085,.06,.085),'glow',KF[k%7],12) for k in range(2,39,2)];ob(h.mesh('tl'),None,r)
    g=G()
    for q in range(-4,5):a=q/4*1.15;g.tube([(0,-.05,3.55),(.62*math.sin(a),-.16,3.55+.62*math.cos(a)),(1.10*math.sin(a),-.05,3.55+1.10*math.cos(a))],[.05,.17,.09],'shell','#ff8fc0',14)
    g.ell((0,-.16,3.62),(.26,.16,.24),'shell','#fff3ea',28);ob(g.mesh('tm'),None,r);h=G();h.box((0,.25,1.75),(4.9,.02,3.4),'glow','#fff',.01) if 0 else None
    NL=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91'];L_=[figur(q,NL[q],q in(1,)) for q in range(8)];PO=[(-1.5,.2),(1.5,.4),(-.75,1.3),(.8,1.5),(-1.7,2.4),(1.7,2.6),(-.5,3.6),(.6,3.9)];J=cappy(dicht=1.05);HOOK.append(konfetti((0,YH-3,1.),(10,8,8),260,7,1.4));licht((0,YH+1.2,2.6),420,(1.,.80,.50),.8)
    def f(i,t):
        y0=YH-.2-2.15*t;galopp(J,i,t,(0,y0-1.1,1.),.0,t*2.6,.50,maul=.75,braue=.9,ohr=2.);blatt(J,i,t,1.)
        for q,Z in enumerate(L_):p=PO[q];sprint(Z,i,t*11+q*1.3,(p[0],y0+p[1],1.),.0);mund(Z,i,t,trocken=False,lach=1.,ruf=.7,off=1.08)
    runde(f);fahrt(lambda u:((.7-1.0*u,YH-8.4-2.4*u,1.55),(0,YH-2.2-1.4*u,2.45)),27)
if SHOT=='f3':    # Cappy mit dem goldenen Ball, dahinter steht plötzlich der Schatten
    exec(open(HIER+'/shot_d.py').read().split("if SHOT=='d1':")[0].split("exec(open(HIER+'/vorspann8.py').read())")[1]);exec('def nacht():'+open(HIER+'/shot_d.py').read().split('def nacht():')[1].split("if SHOT=='d4'")[0])
    nacht();gelaende(huetten=False);PC=tennisplatz(2);mond((0,TYM-150,30),19,1.6);YC=TYM+5.2;J=cappy(dicht=1.4);BA=ob(nurmat(tennisball(.17,True),mat('gold')) if 0 else tennisball(.17,True));BL=licht((0,YC+1.3,1.6),0,(1.,.72,.25),.25);X=smash();TB=WO('C5','ball');TW=WO('C5','wem');licht((-1.6,YC+3.0,3.0),70,(.75,.80,1.),.5);licht((1.6,YC+2.2,2.6),50,(1.,.80,.62),.5);nebel(26,(-7,7,-8,3.5),(.0,.7),2.8,.24,5,.6);GR=licht((0,YC-4.4,4.4),420,(.55,.68,1.),1.2)
    def f(i,t):
        an=S_(TW-.1,TW+.2,t)*(1+.25*math.sin(t*11));BL.data.energy=34*an+4;BL.data.keyframe_insert('energy',frame=i);dr=S_(TB+.28,TB+.45,t);cap(J,i,t,(0,YC,1.05),math.pi,maul=spr('C5',t)*.7,kopf=(.30*(1-S_(TW-.1,TW+.1,t))+.02,.12*math.sin(t*2),.10*math.sin(t*2.2)),braue=.9,trau=.7,ohr=1.2+dr,blick=(0,-.4*(1-S_(TW-.1,TW+.1,t))),blinz=t<TB,beine=(-.55,0,0,0));blatt(J,i,t,.5);key(BA,i,T(.17,YC+.98,1.05+.17,0,0,.3)@T(rx=.12*math.sin(t*2.4)))
        g_=S_(TB-.25,TB+.25,t);steh(X,i,t,(-.62,YC-2.4-.5*(1-g_),1.05),math.pi,(.05,0,0),0,1.62,-3.2*(1-g_)**2,(-.3,.5,0,.1),(-2.2*S_(TB+.1,TB+.5,t)-.3,.9,0,.35),boden=False);smashlebt(X,i,t,1.1*S_(TB+.25,TB+.32,t))
    runde(f);fahrt(lambda u:((.35-.3*u,YC+3.35-.2*u,1.75),(0,YC,1.98)),27)
