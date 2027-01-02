exec(open(HIER+'/vorspann8.py').read())
# Story-Bilder 2.1.: s1 Palast-Fest (Karpfen mit Krone, Cappy, Oma), s2 Buchstabensuppe
if SHOT=='s1':
    nacht(.66);insel();meer(.5);r_,TO=torpalast();platz12();NAM=CREW[:8];L_=[bewohner(x,False) for x in NAM];J=cappy(dicht=1.5);F=karpfen(True);OM=oma11(False,False);CY=-24.5
    licht((-4.,CY-5.,5.2),640,(1.,.84,.66),1.2);licht((4.5,CY-3.,5.),460,(1.,.62,.80),1.);licht((-4.5,CY+5,5.),420,(.55,.60,1.),1.);licht((0,-8.,8.),1500,(1.,.68,.34),1.);licht((-11,-10,7),1400,(1.,.55,.85),1.5);licht((11,-10,7),1400,(.6,.62,1.),1.5)
    for P0,P1 in(((-6.2,-14.5,5.4),(6.2,-14.5,5.4)),((-6.2,-14.5,5.4),(-6.2,-21.5,5.4)),((6.2,-14.5,5.4),(6.2,-21.5,5.4))):lichterkette(P0,P1,.7,15)
    for q,(x,z,c) in enumerate(((-11,31,'#ff4fa0'),(11,32,'#ffd23f'),(-17,24,'#8affa0'),(17,25,'#4fd0ff'))):muschelrakete((x,26,z),.10+.05*q,7.5,c,'#fff2b8')
    PO=[(-2.0,2.2),(2.1,2.3),(-3.1,2.9),(3.2,3.0),(-1.1,3.6),(1.2,3.7),(-2.3,4.5),(2.4,4.6)]
    def f(i,t):
        for q,J_ in enumerate(L_):x,y=PO[q];tanz9(J_,i,t,(x,CY+y,1.07),-x*.06,t*2.2+q*.5,1.,.16,q%2);mimik(J_['F'],i,t,dict(lach=1.),1.,.9)
        cap(J,i,t,(-.55,CY-1.0,1.07),.16,1.45,maul=.85,kopf=(-.16,.06,.10),braue=.9,ohr=1.6,blinz=False);blatt(J,i,t,1.)
        steh(OM,i,t,(-2.15,CY-.1,1.07),.15,(-.08,.10,0),.04,1.12,.12,(-2.7,.3,0,-.5),(-2.5,.3,0,.5),(-.3,.5),(0,.1),.06,boden=False);mimik(OM['F'],i,t,dict(lach=1.),1.,.9)
        karp(F,i,t,T(1.45,CY-.2,2.45,-.10,.10,-.20,1.12),.5,9.,.55,lid=.1,braue=.7)
    runde(f);HOOK.append(konfetti((0,CY+1.,1.1),(9,7,8),300,3,1.3));fahrt(lambda u:((.0,CY-9.4,2.7),(0,CY+6.,4.1)),25)
if SHOT=='s2':
    CY=HY-9.;dorfplatz(keep=lambda x,y:-84<y<-40 and abs(x)<56);abendlicht(y=CY,k=1.2);J=cappy(dicht=1.5);rr=random.Random(8);Z=1.05
    g=G();g.lathe([(.001,0),(.62,0),(.66,.10),(.60,.16),(1.05,.38),(1.42,.78),(1.58,1.22),(1.66,1.26),(1.62,1.32),(1.50,1.30),(1.34,.86),(.001,.70)],'shell','#ff7a3d',72);g.lathe([(1.635,1.20),(1.685,1.26),(1.64,1.335),(1.49,1.315)],'shell','#fff3dc',72);ob(g.mesh('schuessel'),T(0,CY,Z))
    for q in range(14):a=q/14*math.tau;g=G();g.ell((0,0,0),(.12,.05,.12),'shell','#ffe14a',16);ob(g.mesh('pkt'),T(1.40*math.sin(a),CY-1.40*math.cos(a),Z+.80,.55,0,a))
    g=G();g.lathe([(.001,1.335),(1.47,1.335),(1.49,1.30)],'matte','#f08a10',72);ob(g.mesh('suppe'),T(0,CY,Z))
    g=G();[g.ell((1.3*math.sqrt(rr.random())*math.cos(a),1.3*math.sqrt(rr.random())*math.sin(a),1.340),(rr.uniform(.03,.07),)*2+(.012,),'shell','#ffe08a',12) for a in(rr.random()*math.tau for _ in range(50))];ob(g.mesh('auge'),T(0,CY,Z))
    FA=['#ff4f8b','#3fa0e8','#ffffff','#7a4ff0','#2fbf71','#ffe14a']
    def bu(c,k,h,M):ob(text(c,FT,h,.07,9,FA[k%6],None,.025),M)
    IN_=[('L',-1.0,-.35),('K',-.48,-.78),('M',.10,-.95),('S',.66,-.72),('T',1.06,-.28),('P',-.72,.15),('R',.62,.12),('V',-.1,-.38)]
    for k,(c,x,y) in enumerate(IN_):bu(c,k,.66,T(x,CY+y,Z+1.44,.95+rr.uniform(-.2,.2),rr.uniform(-.35,.35),rr.uniform(-.3,.3)))
    FL=[('A',-1.75,2.55,.80),('B',-1.52,3.28,.84),('C',-.86,3.72,.84),('D',.86,3.74,.84),('E',1.56,3.32,.84),('F',2.02,2.62,.80)]
    for k,(c,x,z,h) in enumerate(FL):bu(c,k,h,T(x,CY-.25,Z+z-.25,math.pi/2-.08,-.22*x/1.6+rr.uniform(-.08,.08),.12*x))
    g=G();g.tube([(0,0,0),(.15,0,.9),(.42,0,1.75)],[.055,.05,.075],'gold','#ffc64a',14);g.ell((.42,0,1.78),(.10,.06,.13),'gold','#ffc64a',16);ob(g.mesh('loeffel'),T(.98,CY+.55,Z+.95,0,.02,-.3))
    def f(i,t):cap(J,i,t,(0,CY+2.35,1.45),.0,1.75,maul=.95,kopf=(-.10,0,.08),braue=1.,ohr=1.7,blinz=False,blick=(0,-.3));blatt(J,i,t,1.)
    runde(f);g=G();g.box((0,0,.22),(2.2,1.9,.46),'wood','#8a552b',.05);ob(g.mesh('podest'),T(0,CY+2.35,1.))
    HOOK.append(funken((0,CY-.3,Z+1.6),40,3,'#ffe9a0',1.9,.1,.9,1.2,.03));fahrt(lambda u:((.0,CY-8.4,4.1),(0,CY,2.68)),29)
if SHOT=='s3':   # Bau-Wahn: Cappy mit Helm und Warnweste, Mini-Bagger voller Muschel-Taler, halb fertiges Haus mit Gerüst
    CY=HY-9.;dorfplatz(keep=lambda x,y:-84<y<-40 and abs(x)<56);abendlicht(y=CY,k=1.3);J=cappy(dicht=1.5,kette=False,blatt=False);rr=random.Random(8);Z=1.02;GELB='#ffc21f'
    # Helm am Kopf
    H=_e(T(0,.05,.15,-.08)@Matrix.Diagonal((1.24,1.16,1.22,1)),J['head']);g=G();g.lathe([(.30,0),(.315,.02),(.30,.05),(.285,.06),(.27,.15),(.20,.245),(.10,.29),(.001,.30)],'shell',GELB,48)
    g.ell((0,-.27,.03),(.20,.13,.022),'shell',GELB,24);RI=[(.285,.07),(.281,.10),(.272,.145),(.25,.18),(.225,.215),(.20,.242),(.17,.260),(.135,.277),(.10,.289)]
    for x in(-.09,0,.09):L_=[(x,-math.sqrt(r_*r_-x*x),z+.004) for r_,z in RI if r_>abs(x)+.005];g.tube(L_+[(x,0,.303 if x==0 else .295)]+[(a_,-b_,c_) for a_,b_,c_ in L_[::-1]],.020,'shell','#ffe07a',8)
    ob(g.mesh('helm13'),None,H)
    # Rohbau: Ziegelwand mit Fensterlücken, Gerüst, Ziegelstapel
    B=CY+5.2;g=G();FZ=['#e2724c','#d9653f','#ea8158','#cf5c3a']
    for q in range(16):
        for k in range(13):
            x=-3.0+k*.5+(.25 if q%2 else 0);z=Z+.13+q*.25
            if x>3.05 or(5<=q<=10 and(-2.05<x<-.95 or .95<x<2.05)) or(q<9 and abs(x)<.55):continue
            if q>10+2.2*math.sin(k*.9+.6)+(2 if k<5 else 0):continue
            g.box((x,B,z),(.475,.42,.225),'stone',rr.choice(FZ),.025)
    ob(g.mesh('ziegel'))
    g=G()
    for x in(-3.5,-1.2,1.2,3.5):g.tube([(x,B-.55,Z),(x,B-.55,Z+4.5)],.055,'shell','#cfd6e0',10);g.tube([(x,B-1.35,Z),(x,B-1.35,Z+4.5)],.055,'shell','#cfd6e0',10)
    for z in(1.55,3.1):
        for y in(-.72,-.95,-1.18):g.box((0,B+y,Z+z),(7.3,.21,.06),'wood','#c58a4a',.012)
        for y in(-.55,-1.35):g.tube([(-3.5,B+y,Z+z+.75),(3.5,B+y,Z+z+.75)],.04,'shell','#cfd6e0',8)
    for a,b_ in((-3.5,-1.2),(1.2,3.5)):g.tube([(a,B-1.37,Z+.1),(b_,B-1.37,Z+1.5)],.035,'shell','#cfd6e0',8)
    for k in(-1,1):g.tube([(-2.35+k*.17,B-1.62,Z),(-2.35+k*.17,B-1.40,Z+2.3)],.035,'wood','#8a552b',8)
    for q in range(8):g.tube([(-2.52,B-1.62+.027*q,Z+.25+.26*q),(-2.18,B-1.62+.027*q,Z+.25+.26*q)],.026,'wood','#8a552b',8)
    ob(g.mesh('geruest'))
    lichterkette((-3.5,B-1.4,Z+4.5),(3.5,B-1.4,Z+4.5),.35,15)
    # Mini-Bagger rechts: Ketten, Aufbau, Kabine, Arm, Schaufel voller Taler
    BG=_e(T(2.12,CY+.75,Z,0,0,-.95,1.0));g=G();DK='#3a3f4d'
    for s in(-1,1):
        P_=[(s*.52,.72*math.cos(a)*1.05,.27+.25*math.sin(a)) for a in(k/28*math.tau for k in range(28))]
        g.box((s*.52,0,.27),(.30,1.05,.50),'matte',DK,.10);[g.ell((s*.52,y,.27),(.17,.20,.20),'matte','#5b6274',20) for y in(-.52,0,.52)]
        g.ell((s*.52,-.55,.27),(.15,.25,.25),'matte',DK,24);g.ell((s*.52,.55,.27),(.15,.25,.25),'matte',DK,24)
    g.lathe([(.30,.44),(.34,.50),(.34,.60),(.30,.62)],'matte','#5b6274',32);g.box((0,.12,.86),(1.12,1.25,.50),'shell',GELB,.12);g.box((0,.62,1.05),(1.08,.36,.55),'shell','#ffae12',.12);g.box((0,.70,.72),(1.14,.10,.16),'shell','#2a2f3c',.02)
    for x in(-.50,.06):
        for y in(-.38,.36):g.box((x,y,1.52),(.075,.075,.95),'shell',GELB,.02)
    g.box((-.22,-.01,2.02),(.76,.94,.11),'shell','#ffae12',.05);g.ell((-.22,.0,2.13),(.10,.10,.10),'glow','#ffb040',16);g.box((-.22,.20,1.22),(.42,.14,.50),'matte','#2a2f3c',.05);g.box((-.22,.02,1.12),(.42,.42,.12),'matte','#2a2f3c',.05)
    for s in(-1,1):g.ell((-.22+.27*s,-.60,1.00),(.085,.04,.085),'glow','#fff2c0',16)
    ob(g.mesh('bagger'),None,BG)
    g=G();A0,A1,A2=(.34,-.42,.95),(.34,-1.02,2.25),(.34,-1.92,1.65)
    for p_,q_ in((A0,A1),(A1,A2)):
        g.tube([p_,tuple((a+b)/2+(0 if k else 0) for k,(a,b) in enumerate(zip(p_,q_))),q_],[.13,.14,.10],'shell',GELB,16)
    for p_ in(A0,A1,A2):g.ell(p_,(.17,.13,.13),'matte',DK,18)
    g.tube([(.34,-.62,.95),(.34,-.86,1.62)],.05,'shell','#dfe4ec',10);g.tube([(.34,-.95,2.45),(.34,-1.62,2.02)],.045,'shell','#dfe4ec',10);ob(g.mesh('arm'),None,BG)
    SC=_e(T(.34,-2.02,1.16),BG);g=G();g.lathe([(.001,0),(.26,.02),(.38,.16),(.43,.42),(.46,.44),(.44,.47),(.39,.43),(.001,.36)],'shell','#8b93a5',40);[g.box((.1*k,-math.sqrt(.2025-.01*k*k),.50),(.06,.06,.13),'shell','#e8ecf2',.012) for k in(-3,-1,1,3)];ob(g.mesh('schaufel'),None,SC)
    TAL=taler(.165)
    for q in range(40):
        a=rr.random()*math.tau;r_=.34*math.sqrt(rr.random());ob(TAL,T(r_*math.cos(a),r_*math.sin(a),.44+.34*(1-r_/.36)*rr.random()+.03,rr.uniform(-.7,.7)+.9,rr.uniform(-.6,.6),rr.random()*6),SC)
    for q,(x,y) in enumerate(((.75,-1.55),(1.05,-1.9),(.45,-1.95),(1.5,-1.6),(1.85,-1.35))):ob(TAL,T(x,CY+y,Z+.05,0 if q%2 else .25,0,q))
    # Warnkegel, Ziegelstapel, Schubkarre-Ersatz: Holzkiste
    g=G();g.box((0,0,.03),(.52,.52,.06),'shell','#ff6a1f',.03);g.lathe([(.20,.05),(.155,.24)],'shell','#ff6a1f',32);g.lathe([(.155,.24),(.11,.42)],'shell','#ffffff',32);g.lathe([(.11,.42),(.075,.57)],'shell','#ff6a1f',32);g.lathe([(.075,.57),(.05,.66),(.001,.68)],'shell','#ffffff',32);KE=g.mesh('kegel')
    [ob(KE,T(x,CY+y,Z,0,0,a,s)) for x,y,a,s in((-2.45,-1.3,.2,1.1),(-3.0,.3,.5,1.1),(3.1,-1.3,.1,1.1))]
    g=G();[g.box((-.5+.5*i+(.12 if z%2 else 0),.23*(j-.5)*2,.12+.235*z),(.47,.42,.215),'stone',rr.choice(FZ),.025) for z in range(4) for i in range(3-(z>2)) for j in range(2)];ob(g.mesh('stapel'),T(-2.55,CY+1.9,Z,0,0,.25))
    OM=oma11(True,False)
    def f(i,t):
        cap(J,i,t,(-.72,CY-.55,Z),.10,1.62,maul=.9,kopf=(-.14,.04,.10),braue=1.,ohr=1.2,blinz=False,blick=(.1,.0))
        steh(OM,i,t,(-2.12,CY+.55,Z),.25,(-.05,.08,0),.03,1.15,0.,(-2.6,.3,0,-.4),(-.35,.2,0,.5),(-.05,.1),(0,.1),.04);mimik(OM['F'],i,t,dict(lach=1.),1.,.9)
    runde(f);HOOK.append(funken((.9,CY-1.2,Z+1.8),40,3,'#ffe9a0',1.9,.1,.9,1.2,.03));fahrt(lambda u:((.0,CY-8.6,3.1),(0,CY,2.60)),28)
