exec(open(HIER+'/leute.py').read());nacht(.95);EXPO=.72;WARM=(1.,.62,.28)
def klemmbrett(voll=True):
    """Klemmbrett 1,5 breit, 2,1 hoch, Blatt nach -Y"""
    e=_e();g=G();g.box((0,.03,1.05),(1.56,.05,2.16),'wood','#a8713a',.04);g.box((0,-.005,1.0),(1.36,.015,1.90),'matte','#fffdf4',.01);g.box((0,-.02,2.04),(.52,.06,.12),'gold','#c9ccd6',.02);g.tube([(-.13,-.02,2.09),(-.10,-.02,2.2),(.10,-.02,2.2),(.13,-.02,2.09)],.022,'gold','#c9ccd6',8)
    NL=['@minuscha99', '@wilma.bchmn', '@lilas_85', '@annalena4013', '@lotte.prv73', '@pxlinx.022'];g.box((0,-.016,1.72),(1.1,.004,.012),'matte','#1d2433',.001)
    for q in range(7):
        z=1.52-.205*q;g.box((-.52,-.017,z),(.12,.006,.12),'matte','#1d2433',.004);g.box((-.52,-.021,z),(.096,.006,.096),'matte','#fffdf4',.004);g.box((.10,-.016,z-.085),(1.0,.004,.006),'matte','#a9b0c0',.001)
        if q<6:g.tube([(-.57,-.03,z+.01),(-.525,-.03,z-.035),(-.44,-.03,z+.085)],.014,'matte','#1f9d4d',6)
    ob(g.mesh('brett'),None,e);ob(text('BAULISTE',FT,.17,.003,1.1,'#d3203a'),T(0,-.02,1.82,math.pi/2),e)
    for q,nm in enumerate(NL):ob(text(nm,FI,.128,.003,.98,'#1d2433'),T(.11,-.02,1.52-.205*q,math.pi/2),e)
    return e
def bett():
    e=_e();g=G();g.box((0,0,.42),(1.25,2.3,.16),'wood','#8a5a2c',.04);g.box((0,1.15,.72),(1.35,.1,1.0),'wood','#8a5a2c',.05);g.box((0,-1.15,.55),(1.35,.1,.55),'wood','#8a5a2c',.05);g.box((0,0,.58),(1.15,2.15,.2),'cloth','#fffaf0',.08);g.ell((0,.82,.74),(.46,.24,.13),'cloth','#ffffff',20);ob(g.mesh('bett'),None,e)
    g=G();g.ell((0,-.32,.72),(.58,.82,.24),'cloth','#4d7be0',28);[g.ell((.43*math.sin(q*2.1),-.32+.60*math.cos(q*1.7),.87-.05*(q%3)),.045,'cloth','#ffe27a',8) for q in range(9)];d=ob(g.mesh('decke'),None,e);return e,d
def busch(x,y,k=1,s=1.4,rz=0.):o=ob(bush(k),T(x,y,1.0,0,0,rz,s));return o
if SHOT in('n1','n2'):
    dorfbau(True);HA=Haus(0,HY+3.5,2);HA.an(-1,0);HA.an(n,3);I=ich();B=busch(0,HY-3.4,2,1.45);busch(-2.1,HY-2.6,1,1.25,1);busch(2.15,HY-2.5,3,1.3,2);licht((-1.6,HY-6.4,3.3),75,(.70,.80,1.),.5);licht((1.9,HY-1.6,3.),110,WARM,.3)
    g=G();rr=random.Random(8)
    for q in range(26):
        a=rr.random()*6.28;z=.44+.20*rr.random();r=.28-.42*(z-.46);p=Vector((r*math.cos(a),r*math.sin(a),z));d=Vector((math.cos(a),math.sin(a),.5)).normalized();w=d.orthogonal()*.035;g.add([p,p+d*.07+w,p+d*.07-w,p+d*.16],[(0,1,3),(0,3,2)],'leaf',V('#4fa83a',.2))
    ob(g.mesh('laub'),None,I['head']);O=oma() if SHOT=='n2' else None
    def f(i,t):
        if SHOT=='n1':u=sm(3.18,3.40,t);h=1.25*sm(3.18,3.32,t)*(1+.12*math.exp(-max(0,t-3.32)*6)*math.sin(max(0,t-3.32)*22));r=(.05*math.sin(t*30)*(1.2<t<1.5 or 2.2<t<2.5))+.12*math.exp(-abs(t-3.3)*7)*math.sin(t*30);bl=0
        else:h=1.25;r=.0;bl=sm(.25,.45,t)*(1-sm(1.05,1.2,t))
        steh(I,i,t,(0,HY-3.35,-.62+1.31*h),0,(.04,0,-.62*bl+.12*math.sin(t*1.4)*(SHOT=='n1')),0.,1.);key(B,i,T(0,HY-3.4,1.0,0,r,0,1.45*(1+.05*r)));mimik(I['F'],i,t,TROCKEN if SHOT=='n2' else dict(lach=.35),1.,.82,(-.35*bl,0),0.)
        if O:
            ph=t*8;x=1.75;gr=sm(.12,.32,t)*(1-sm(1.15,1.4,t));steh(O,i,t,(1.35,HY-4.0,1),-1.25,(.20*gr,0,0),.30*gr,.95,0.,L=(-.28,.25,0,.05),R_=(-.2-2.1*gr,.2+.3*gr+.4*math.sin(t*13)*gr,0,-.1));mimik(O['F'],i,t,dict(lach=1.,auf=.45*gr),1.,.95)
    runde(f)
    if SHOT=='n1':fahrt(lambda u:((.0,HY-zw(10.8,7.4,sm(.0,.85,u)),zw(2.7,2.35,u)),(0,HY-3,zw(2.5,1.95,sm(0,.8,u)))),28)
    else:fahrt(lambda u:((.35,HY-8.1+.2*u,2.35),(.45,HY-3.6,1.98)),30)
if SHOT=='n3':     # Loch im Sand, warmes Licht, Capybaras klettern heraus
    dorfbau(True,False);A=[capy(True)];A+=[klon(A[0])]*0;C1=capy();CL=[C1]+[klon(C1) for _ in range(5)];CH=A[0];LX=0;LY=HY-1.0
    g=G();g.lathe([(1.75,-.35),(1.72,.0),(1.95,.16),(2.35,.12),(3.1,.02)],'matte','#e9c98f',64);rr=random.Random(3);[g.ell(((r_:=rr.uniform(1.85,2.6))*math.cos(a:=rr.random()*6.28),r_*math.sin(a),.10),(rr.uniform(.10,.24),rr.uniform(.10,.24),.12),'matte',V('#e0bd84',.08),10) for _ in range(70)];RA=ob(g.mesh('rand'));g=G();g.lathe([(.02,.0),(1.78,.0)],'matte','#1a0f08',40);LO=ob(g.mesh('loch'));g=G();g.lathe([(.02,.62),(.6,.58),(1.2,.34),(1.7,.06),(1.9,-.05)],'matte','#e9c98f',48);HB_=ob(g.mesh('huegel'));L0=licht((LX,LY,1.5),0,WARM,.5);l2=licht((-2.6,LY-4.5,3.4),120,(.7,.8,1.),.5);l3=licht((2.6,LY-3.6,2.6),90,WARM,.4)
    def f(i,t):
        w=sm(.9,1.7,t)*(1-sm(1.85,2.0,t));o=sm(1.85,2.15,t);key(HB_,i,T(LX,LY,.95+(.10*math.sin(t*50)*.3*w),0,0,0,(1.,1.,max(.02,w*1.0))) if t<2.0 else T(LX,LY,.2,s=.3));key(RA,i,T(LX,LY,1.0,0,0,0,max(.02,o)));key(LO,i,T(LX,LY,1.03,0,0,0,max(.02,o)));L0.data.energy=320*o;L0.data.keyframe_insert('energy',frame=i)
        def heraus(J,t0,x1,y1,a1,ph,dreh=0.):
            u=max(0,(t-t0)/.55);v=min(1,u);x0=x1*.22;y0=LY-.9;auf=1-(1-v)**2
            if t<t0:key(J['root'],i,T(x0,LY,-1.2,s=.9));return
            g_=sm(t0+.45,t0+1.25,t);x=zw(x0,x1,g_);y=zw(y0,y1,g_);z=-.55+1.55*auf+.35*math.sin(min(1,v)*math.pi);capyan(J,i,t,(x,y,z),a1*g_,ph,.92,1. if .45<t-t0<1.25 else 0.,-.08,dreh,0.,-.55*(1-v))
        heraus(CH,2.45,0,LY-3.2,0,0.);[heraus(J,t0,x,y,a,k) for k,(J,t0,x,y,a) in enumerate(zip(CL,(2.85,3.05,3.4,3.6,4.1,4.3),(-1.35,1.35,-2.3,2.35,-.8,.85),(LY-2.6,LY-2.5,LY-1.6,LY-1.4,LY-1.5,LY-1.4),(-.12,.12,-.25,.25,0,0)))]
    runde(f);fahrt(lambda u:(Vector((.45-.3*u,LY-zw(9.0,7.0,sm(.45,.95,u)),zw(2.9,2.15,sm(.35,.9,u))))+beben(u*n/FPS,[1.0,1.3,1.85],.05,4),(0,LY-1,zw(1.75,1.9,u))),27)
if SHOT=='n4':     # Kolonne: Hundert Stück, Bretter, Kokos-Hütte wächst, dann schauen alle her
    dorfbau(True,False);C1=capy();CL=[(C1,0,0)]+[(klon(C1),0,0) for _ in range(47)];HN=Haus(0,HY+1.2,3);rr=random.Random(2);g=G();g.box((0,0,0),(2.1,.24,.07),'wood','#c98a4a',.01);BR=g.mesh('brett');PL=[ob(BR) for _ in range(12)]
    POS=[]
    for r_ in range(8):
        for c_ in range(6):x=(c_-2.5)*1.18+(r_%2)*.45;y=HY-6.6+r_*1.75;POS.append((x*(1+.05*r_)+(3.4*np.sign(x) if y>HY-2.2 else 0),y,rr.random()*6))
    licht((0,HY-7,4.6),260,WARM,.8);licht((-5,HY+3,4.),200,(.6,.75,1.),.6);licht((5,HY+3,4.),200,WARM,.6)
    def f(i,t):
        HN.an(i,t,.55);st=sm(1.7,1.85,t)
        for k,((J,_,_),(x,y,p)) in enumerate(zip(CL,POS)):
            v=min(t,1.8);capyan(J,i,t,(x,y+.9-1.0*v,1),0,p,.80,1-st,-.05,(.5*math.sin(p))*(1-sm(1.95,2.1,t)),0,zu=1. if 2.65<t<2.80 else 0.)
            if k%4==1 and k//4<12:key(PL[k//4],i,T(x,y+.9-1.0*v+.25,1.86+.04*abs(math.sin(t*9.5+p))*(1-st),0,.04*math.sin(t*9.5+p)*(1-st),.08))
    runde(f);fahrt(lambda u:((.3*(1-u),HY-13.6+.8*u,zw(3.0,4.1,sm(0,.75,u))),(0,HY-3.4,zw(1.8,2.05,u))),27)
if SHOT in('n5','n7'):
    dorfbau(True,False);CH=capy(True);C1=capy();CL=[C1,klon(C1),klon(C1)];E=klemmbrett();I=ich();B=busch(1.45,HY-.6,2,1.35);g=G();[g.box((0,y,.30),(.95,.04,.12),'wood','#b98a55',.01) for y in(-.28,.28)];[g.box((0,y,.12),(.95,.04,.12),'wood','#b98a55',.01) for y in(-.28,.28)];rr=random.Random(4);[g.ell((rr.uniform(-.38,.38),rr.uniform(-.2,.2),rr.uniform(.2,.44)),.095,'shell','#ff8c1a',12) for _ in range(30)];KI=ob(g.mesh('kiste'));licht((-1.9,HY-6.6,3.2),130,WARM,.5);licht((2.4,HY-6.2,3.),90,(.75,.85,1.),.5);licht((0,HY-1.5,3.4),120,WARM,.5)
    def f(i,t):
        if SHOT=='n5':
            capyan(CH,i,t,(.42,HY-3.6,1),-.18,0,1.02,0,.14+.10*math.sin(t*2.4)*(t>.8),-.45*sm(.5,.9,t),0);key(E,i,T(-.68,HY-3.95,1.0,-.10,0,.16,.80));key(KI,i,T(1.75,HY-4.2,1.0,0,0,.3))
        else:
            a,b,c=sm(.05,.25,t)*(1-sm(1.20,1.42,t)),sm(1.20,1.42,t)*(1-sm(2.45,2.95,t)),sm(2.45,2.95,t);capyan(CH,i,t,(0,HY-3.6,1),0,0,1.02,0,.18*a-.03*c,-.62*a+.85*b,.10*c,zu=0. if t>2.2 and not 3.75<t<3.88 else None);key(E,i,T(-1.42,HY-3.75,1.0,-.10,0,.45,.70));key(KI,i,T(2.4,HY-1.9,1.0,0,0,.3))
        steh(I,i,t,(1.45,HY-.55,.88),-.45,(.05,0,.0),0.,1.);mimik(I['F'],i,t,dict(angst=.9,lach=0) if t>1.3 or SHOT=='n5' else TROCKEN,1.,1.,(-.2,0),0.)
        for k,J in enumerate(CL):capyan(J,i,t,((-2.35,HY-.7,1),(.15,HY-.3,1),(-1.05,HY+.4,1))[k],(-.2,0,-.1)[k],k*2,.92,0,0,(0,0,0)[k],0)
    runde(f)
    if SHOT=='n5':fahrt(lambda u:((.25-.35*u,HY-9.2+.9*u,2.35),(-.06,HY-3.6,1.85)),29)
    else:fahrt(lambda u:((zw(.18,.0,sm(.5,.75,u)),HY-zw(7.6,5.95,sm(.52,.97,u)),zw(2.35,2.20,u)),(zw(.12,0,sm(.5,.8,u)),HY-3.6,zw(1.95,2.06,sm(.5,.9,u)))),30)
if SHOT=='n6':     # Bauliste ganz nah, wandert nach unten zur freien Zeile
    dorfbau(True,False);E=klemmbrett();key(E,-1,T(0,HY-3.6,1));key(E,n,T(0,HY-3.6,1));licht((-1.2,HY-6.4,3.4),70,(1.,.85,.62),.5);licht((1.2,HY-5.8,1.8),26,(1.,.8,.55),.4);g=G();g.box((.10,-.018,.29),(1.02,.004,.155),'glow','#ffd23f',.002);HL=ob(g.mesh('leucht'),None,E);C1=capy();CL=[C1,klon(C1)]
    def f(i,t):
        key(HL,i,T(0,0,0) if t>2.2 and (t>4.1 or math.sin((t-2.2)*11)>-.2) else T(0,.02,0));[capyan(J,i,t,(x,HY-2.0,1),0,x,1.,0,.05,0,0) for J,x in zip(CL,(-1.25,1.3))]
    runde(f);fahrt(lambda u:((.05,HY-zw(6.7,6.0,sm(.30,.62,u)),zw(2.55,1.42,sm(.30,.60,u))),(.02,HY-3.6,zw(2.45,1.36,sm(.30,.60,u)))),30)
if SHOT=='n8':     # Dein Haus: Licht geht an, Uwe kommt mit Kuchen
    dorfbau(True);H=Haus(0,HY,1);H.an(-1,0);H.an(n,4);stelle('@dein.name',-1.12,HY-3.7,.06,FI,s=1.05,w=2.3,sz=.36);U=uwe();LI=[licht(p,0,WARM,.4) for p in((0,HY-3.4,2.4),(-2.2,HY-2.5,2.9),(2.2,HY-2.5,2.9))];licht((-1.5,HY-7.5,3.6),110,(.72,.82,1.),.6);K=_e(T(.0,-.20,-.50),U['armR']);g=G();g.lathe([(.02,0),(.27,0),(.30,.03),(.27,.035)],'shell','#ffffff',30);g.lathe([(.02,.035),(.21,.035),(.215,.17),(.20,.19),(.02,.20)],'wood','#7a4524',30);g.lathe([(.217,.135),(.222,.19),(.18,.215),(.02,.22)],'shell','#ff9ec4',30);[g.ell((.16*math.cos(q*.785),.16*math.sin(q*.785),.235),.028,'shell','#e3263a',10) for q in range(8)];g.tube([(0,0,.22),(0,0,.34)],.014,'shell','#fffaf0',8);g.ell((0,0,.375),(.016,.016,.034),'glow','#ffd23f',10);KU=ob(g.mesh('kuchen'))
    def f(i,t):
        a=1. if t>1.62 else (1. if 1.30<t<1.38 or 1.47<t<1.52 else 0.)
        for l,e in zip(LI,(260,110,110)):l.data.energy=e*a;l.data.keyframe_insert('energy',frame=i)
        u=sm(2.05,2.55,t);x=zw(4.4,1.25,u);ph=t*13;w=1 if .02<u<.98 else 0;y=HY-5.4;steh(U,i,t,(x,y,1),-.12-1.0*w,(0,.05*math.sin(t*3),.1),0.,1.,.03*abs(math.sin(ph))*w,L=(-.75,.95,0,.12),R_=(-.75,.95,0,-.12));mimik(U['F'],i,t,STARR,1.,1.05,(0,0),.01)
        if w:glied(U,i,'legL',.6*math.sin(ph),.3);glied(U,i,'legR',-.6*math.sin(ph),.3)
        an=-.12-1.0*w;d=Vector((math.sin(an),-math.cos(an),0));key(KU,i,T(x+d.x*.50,y+d.y*.50,1.92+.03*abs(math.sin(ph))*w,0,0,0))
    runde(f)
    m=mat('win');fahrt(lambda u:((.45-.4*u,HY-11.6+1.0*u,2.55),(0,HY-3,zw(2.55,2.3,u))),26)
if SHOT=='n9':     # alle zusammen vor dem Haus
    dorfbau(True);H=Haus(0,HY+.6,1);H.an(-1,0);H.an(n,5);C1=capy();CH=capy(True);CL=[(CH,-1.05,-5.9),(C1,1.05,-5.9)]+[(klon(C1),x,y) for x,y in((-2.35,-4.6),(2.35,-4.6),(-3.1,-2.9),(3.1,-2.9))];I=ich();U=uwe();O=oma();licht((0,HY-8.5,4.4),330,WARM,.8);licht((-3.5,HY-3,3.6),120,(1.,.55,.7),.5);licht((3.5,HY-3,3.6),120,(.55,.8,1.),.5)
    def f(i,t):
        jubel(I,i,t,(0,HY-5.0,1),0,0,.20,5.2,2);mimik(I['F'],i,t,redet(t),1.,.98,(0,.03),.02);jubel(U,i,t,(-1.25,HY-3.9,1),.1,1.2,.12,4.6,1);mimik(U['F'],i,t,STARR,1.,1.05);jubel(O,i,t,(1.25,HY-3.9,1),-.1,2.2,.08,4.6,1,.95);mimik(O['F'],i,t,dict(lach=1.,auf=.4),1.,.95)
        for J in(I,U,O):[key(J['k_'+q][0],i,T(J['k_'+q][1],0,J['k_'+q][2],-.35 if q[0]=='a' else 0)) for q in('armL','armR','legL','legR')]
        for k,(J,x,y) in enumerate(CL):capyan(J,i,t,(x,HY+y,1+.16*abs(math.sin(t*5+k*1.1))),-.12*np.sign(x),k,.86,0,0,.12*math.sin(t*2+k),.12*math.sin(t*5+k))
    runde(f);fahrt(lambda u:((.35*math.sin(u*2-1),HY-12.4+.9*u,2.7),(0,HY-4,zw(2.55,2.6,u))),26)
if SHOT=='nx':     # vier Capybaras tragen ein Bett samt Schläfer davon
    dorfbau(True,False);C1=capy();CL=[(C1,-.42,-.75),(klon(C1),.42,-.75),(klon(C1),-.42,.85),(klon(C1),.42,.85)];VO=capy(True);BE,DE=bett();P_=human(None,'#f0b98d','#6b3f22','#ffffff','#ff8c42',wer='m2');beuge(P_);P_['root'].parent=BE;licht((-1.5,HY-9.,4.),200,(.75,.85,1.),.8);licht((2.5,HY-6.5,3.4),170,WARM,.6);MB=ich();MB['root'].matrix_basis=T(0,40,-30)
    def f(i,t):
        y=HY-2.2-1.15*t;h=.045*abs(math.sin(t*9.5));x0=.0;key(BE,i,T(x0,y,2.02+h,.0,.03*math.sin(t*9.5),0));wa=sm(1.75,1.95,t)
        key(P_['root'],i,T(0,-.72-.10*wa,.80,-math.pi/2+.62*wa+.0,0,0)@T(0,0,-.0));key(P_['root'],i,T(0,zw(-.62,-.45,wa),zw(.80,.52,wa),-(math.pi/2-.18-.85*wa),0,0));key(P_['body'],i,T());key(P_['head'],i,T(0,0,1.2,zw(-.10,.45,wa),0,.45*math.sin(max(0,t-2.3)*3.2)*(t>2.3)));arme(P_,i,(-.2,.2,0,0),(-.2,.2,0,0));[glied(P_,i,q,0,0) for q in('legL','legR')];mimik(P_['F'],i,t,dict(lach=.2,blink=1.) if t<1.75 else dict(oh=.65,angst=.7,lach=0),1.,.45 if t<1.75 else 1.12,(.3*math.sin(max(0,t-2.3)*3.2)*(t>2.3),0),0.)
        for k,(J,x,dy) in enumerate(CL):capyan(J,i,t,(x0+x*1.15,y+dy*1.05,1),0,k*1.57,.86,1.,-.04,0,0)
        capyan(VO,i,t,(1.75,y-1.0,1),0,2,.86,1.,-.04,-.45*sm(2.2,2.5,t),0)
    runde(f);fahrt(lambda u:((zw(1.0,.35,u),HY-11.5-.8*u,zw(3.8,3.6,u)),(.1,HY-3.0-3.2*u,2.35)),30)
