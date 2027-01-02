exec(open(HIER+'/vorspann8.py').read())
# g1: Palast-Fest bei Nacht, alle tanzen, Feuerwerk. g2: drinnen, Oma tanzt am wildesten. g3: der Fest-Sticker. p2: Schild muscheltal.de
BPM=2.2
if SHOT=='g1':
    nacht(.66);insel();meer(.5);r_,TO=torpalast();platz12();NAM=CREW;L_=[bewohner(x) for x in NAM];J=cappy(dicht=1.3);CY=-24.5;licht((-4.,CY-5.,5.2),620,(1.,.82,.62),1.2);licht((4.5,CY+1.,5.),420,(1.,.55,.80),1.);licht((-4.5,CY+5,5.),420,(.55,.60,1.),1.);licht((0,-8.,8.),1500,(1.,.68,.34),1.);licht((-11,-10,7),1400,(1.,.55,.85),1.5);licht((11,-10,7),1400,(.6,.62,1.),1.5)
    for P0,P1 in(((-6.2,-14.5,5.4),(6.2,-14.5,5.4)),((-6.2,-14.5,5.4),(-6.2,-21.5,5.4)),((6.2,-14.5,5.4),(6.2,-21.5,5.4))):lichterkette(P0,P1,.7,15)
    for q,(x,z,c) in enumerate(((-11,33,'#ff4fa0'),(10,35,'#ffd23f'),(0,40,'#4fd0ff'),(-17,39,'#8affa0'),(16,40,'#ff8a4f'))):muschelrakete((x,26,z),.10+.42*q,8.5,c,'#fff2b8')
    PO=[(-1.15,1.2),(1.2,1.25),(-2.35,2.2),(2.4,2.3),(-.75,2.9),(.8,3.0),(-3.3,3.9),(3.35,4.0),(-1.7,4.5),(1.75,4.6)]
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.3,)*3
    def f(i,t):
        for q,J_ in enumerate(L_):x,y=PO[q];tanz9(J_,i,t,(x,CY+y,1.07),-x*.06,t*BPM+q*.5,1.,.16,q%2);mimik(J_['F'],i,t,dict(lach=1.),1.,.9)
        b=abs(math.sin(t*BPM*PI_));cap(J,i,t,(0,CY-.2,1.07),.18*math.sin(t*BPM*PI_),1.3,maul=.75,kopf=(-.14,.10*math.sin(t*BPM*PI_),.14*math.sin(t*3)),braue=.9,ohr=1.6,hop=.20*b);blatt(J,i,t,1.)
    runde(f);HOOK.append(konfetti((0,CY+1.,1.1),(9,7,8),260,3,1.3));fahrt(lambda u:((.5-.8*u,CY-9.2+1.1*u,2.9),(0,CY+6.,5.2)),25)
if SHOT=='g2':
    saal(True);OM=oma11(False,False);N_=['laura.ngynn','alekskabhv','lona.js','p1a.sc'];L_=[bewohner(x) for x in N_];Y=-9.0;licht((-1.8,Y-4.6,4.0),330,(1.,.86,.70),.9);licht((2.6,Y-2.6,3.4),190,(1.,.6,.8),.9);PO=[(-1.05,.7),(1.1,.75),(-1.75,1.9),(1.8,2.0)];J=cappy(dicht=1.3)
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.15,)*3
    def f(i,t):
        for q,J_ in enumerate(L_):x,y=PO[q];tanz9(J_,i,t,(x,Y+y,1.),-x*.08,t*BPM+q*.5,1.,.16,q%2);mimik(J_['F'],i,t,dict(lach=1.),1.,.9)
        b=t*BPM;s=math.sin(PI_*b);w=abs(s);steh(OM,i,t,(0,Y-.35,1.),math.tau*S_(.10,.95,t),(-.05,.12*s,0),.06,1.08,.22*w,(-2.6-.3*s,.3,0,-.5),(-2.6+.3*s,.3,0,.5),(-.35*max(0,s),.6*max(0,s)),(-.35*max(0,-s),.6*max(0,-s)),.12*s,boden=w<.05);mimik(OM['F'],i,t,dict(lach=1.),1.,.9)
    runde(f);key(J['root'],0,T(0,0,-90));HOOK.append(konfetti((0,Y+1.,1.),(6,6,6),200,4,1.3));fahrt(lambda u:((.25-.5*u,Y-5.9+.6*u,2.15),(0,Y+.2,2.45)),25)
if SHOT=='g3':
    saal(True);J=cappy(dicht=1.4);N_=['dilara.kss1','lp_art18'];L_=[bewohner(x) for x in N_];Y=-9.0;licht((-1.8,Y-4.6,4.0),330,(1.,.86,.70),.9);licht((2.6,Y-2.6,3.4),190,(1.,.6,.8),.9);ST=sticker12();TS=WO('P1','fest-sticker')-.03;TN=WO('P1','dann')-.05
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.15,)*3
    def f(i,t):
        k=S_(TS,TS+.08,t);b=abs(math.sin(t*BPM*PI_));cap(J,i,t,(0,Y,1.),.0,1.2,maul=.85*k*(1-.35*S_(TS+.6,TS+1.,t)),kopf=(-.14-.34*k,.05*math.sin(t*4),.07*math.sin(t*2)),braue=.9,ohr=1.7,hop=.12*b*(t>TS+.3),blick=(0,.45*k));blatt(J,i,t,.9)
        for q,J_ in enumerate(L_):x=(-1.45,1.45)[q];tanz9(J_,i,t,(x,Y+.5,1.),-x*.14,t*BPM+q*.5,1.,.14,q%2,(-.12*k,0,0));mimik(J_['F'],i,t,dict(lach=1.),1.,.95,(-.3*x,.4))
        w=t-TS;s=0 if w<0 else 1+2.8*max(0,1-w/.11);key(ST,i,T(0,Y-.75,4.22+.03*math.sin(t*4),-.06,0,.07*math.sin(t*3),1.12*s*(1-.07*math.exp(-max(0,w-.11)*9)*math.cos(max(0,w-.11)*30)+.06*math.exp(-abs(t-TN-.1)*9))) if w>=0 else T(0,0,-60,s=.001))
    runde(f);HOOK.append(funken((0,Y-.9,4.2),60,3,'#ffe28a',1.9,TS+.10,.9,1.2,.03));fahrt(lambda u:((.15-.3*u,Y-6.5+.5*u,2.7),(0,Y+.1,3.05)),25)
if SHOT=='p2':
    saal(True);J=cappy(dicht=1.5);N_=['k3sandrak3','laura_lumpi','nele.west0','lennardplegt'];L_=[bewohner(x) for x in N_];Y=-9.0;licht((-1.8,Y-4.8,4.2),380,(1.,.86,.70),.9);licht((2.6,Y-2.6,3.4),190,(1.,.6,.8),.9);SI=goldschild('muscheltal.de',None,3.9,1.0);g=G();[g.tube([(s*1.55,0,.45),(s*1.55,0,7.)],.022,'gold','#ffc64a',8) for s in(-1,1)];ob(g.mesh('seil12'),None,SI);TM=WO('P2','muscheltal')-.05;TF=WO('P2','mitfeiern')-.04;PO=[(-1.28,.15),(1.28,.15),(-.68,1.35),(.72,1.45)]
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.1,)*3;J_['taghoch']=0.
    def f(i,t):
        k=S_(TM-.16,TM+.06,t);jb=S_(TF,TF+.1,t);h=.12*abs(math.sin(t*7))*jb;z=zw(7.6,4.08,k)+.16*math.exp(-max(0,t-TM-.06)*7)*math.sin(max(0,t-TM-.06)*24)
        for q,J_ in enumerate(L_):
            x,y=PO[q]
            if q<2:a=zw(-1.5,-2.75,k)+.15*math.sin(t*8+q)*k;steh(J_,i,t,(x,Y+y,1.),0,(-.05,.05*math.sin(t*2+q),-.15*(x>0)+.15*(x<0)),.02,J_['gr'],h,(a,.10,0,-.10),(a,.10,0,.10),(-.06,.12),(.04,.10),boden=False)
            else:tanz9(J_,i,t,(x,Y+y,1.),-x*.1,t*BPM+q*.5,1.,.14,q%2)
            mimik(J_['F'],i,t,dict(lach=1.),1.,.92)
        key(SI,i,T(0,Y+.02,z,-.04,.02*math.sin(t*3),0,(1+.10*math.exp(-max(0,t-TM)*7)*(t>TM))));cap(J,i,t,(0,Y-1.0,1.),.0,1.12,maul=.7,kopf=(-.16-.2*k*(1-S_(TM+.5,TM+.8,t)),.06*math.sin(t*4),.10*math.sin(t*2)),braue=.9,ohr=1.5,hop=h*1.5,blick=(0,.3*k));blatt(J,i,t,1.)
    runde(f);HOOK.append(konfetti((0,Y+.6,1.),(6,5,6),170,5,1.2));fahrt(lambda u:((.15-.3*u,Y-6.6+.5*u,2.55),(0,Y+.1,3.0)),25)
