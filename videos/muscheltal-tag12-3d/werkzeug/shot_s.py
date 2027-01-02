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
