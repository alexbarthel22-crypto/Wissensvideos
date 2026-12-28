exec(open(HIER+'/vorspann8.py').read())
# Hook auf dem Palastplatz: die Krone vor der Kamera, alle greifen danach, sie schlägt ins Palastdach ein
NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
if SHOT in('a1','f3'):
    himmel8();insel();meer(.7);r_,tx,ST=palaststuecke();ob(r_,T(0,4,1));ob(tx,T(0,-3.62,3.6,math.pi/2));[ob(m_,T(c.x,c.y+4,c.z+1)) for m_,c,k_ in ST];l_=lantern();[ob(l_,T(s*(5.2+.0*q),-13-6*q,1,s=1.1)) for s in(-1,1) for q in range(3)];f_=fountain();[ob(f_,T(s*19,-17,1)) for s in(-1,1)]
    Y=-29.;TG=1.34;K=_e();kron(1.,K);KL=licht((0,0,0),1,(1.,.80,.42),.5);L_=[figur(q,NM8[q],False) for q in range(8)];PO=[(-.74,.25),(.76,.35),(-1.62,.95),(1.66,1.05),(0,1.15),(-.95,1.9),(.98,2.0),(-2.5,1.9)];licht((-2.4,Y-1.5,4.2),260,(1.,.76,.52),.8);licht((2.6,Y+2.,3.8),160,(.55,.60,1.),.8)
    N1=68;T3=n/FPS if SHOT=='f3' else 0.   # f3 = dieselbe Szene vor Bild 0 der Hook
    if T3:_sh=shake;shake=lambda t,a=.02,s=0:_sh(t-T3,a,s)
    SP=[]
    g=G();g.ell((0,0,0),(.05,.05,.05),'glow','#fff',8);fm=nurmat(g.mesh('fk8'),neon('#ffd05a',9.));rr=random.Random(3)
    for q in range(150):SP.append((ob(fm),TG+(N1/FPS-TG)*rr.random(),rr.gauss(0,.5),rr.gauss(0,.5),rr.gauss(0,.5)))
    def kp(t):   # Lage der Krone
        a=Vector((.05*math.sin(t*3),Y-.55-.35*S_(0,.9,t),2.62+.07*math.sin(t*4.2)))
        if t<TG:return a,.66,.35*math.sin(t*2.2),.30+.08*math.sin(t*3)
        u=(t-TG)/(N1/FPS-TG);u=u**1.55;b=Vector((0,3.0,20.4));p=a.lerp(b,u);p.z+=8.*math.sin(math.pi*u)*(1-.35*u);return p,.66+3.0*u,.35*math.sin(TG*2.2)+9*u,.30+3.2*u
    if T3:   # Cappy trägt stolz die Krone, sie reißt sich los, er flitzt aus dem Bild
        CJ=cappy(dicht=1.1);TL=-T3+1.02;YC=Y-1.35
        def vor(i,t,p,s,rz,rx):
            u=S_(TL,TL+.62,t);st=S_(TL-.22,TL,t)*(1-S_(TL,TL+.1,t));w=t+T3;fl=S_(TL+.12,TL+.75,t);hx=.30*S_(TL-.30,TL-.05,t)*(1-fl)
            x=2.9*max(0,t-TL-.16)**1.6*1.7;a=1.45*S_(TL+.05,TL+.28,t)
            if t<TL+.16:cap(CJ,i,t+T3,(0,YC,1.),0,maul=.55*(1-st)+.9*S_(TL,TL+.08,t),kopf=(-.10-.30*S_(TL-.02,TL+.12,t),.05*math.sin(w*3),.10*math.sin(w*2.4)),braue=.7+.3*st,ohr=1.4,sq=.10*st-.08*S_(TL,TL+.08,t),blinz=False,blick=(0,1.2*S_(TL,TL+.1,t)))
            else:galopp(CJ,i,t+T3,(x,YC,1.),a,(t-TL)*2.6,.52,maul=.8,braue=1.,ohr=2.)
            blatt(CJ,i,t+T3,.8);z0=Vector((0,YC-.20+.02,1.+1.02+.345+.02+.010*math.sin(w*3)));q=z0.lerp(p,u);q.z+=.9*math.sin(math.pi*u)*(u<1)*.6-.05*st;return q,.27+(s-.27)*u,(rz+6.283*(1-u)) if u>0 else rz,.0*(1-u)+rx*u
    def f(i,t):
        t-=T3;p,s,rz,rx=kp(t)
        if T3:p,s,rz,rx=vor(i,t,p,s,rz,rx)
        key(K,i,T(p.x,p.y,p.z,rx,0,rz,s));key(KL,i,T(p.x,p.y-.9,p.z+.9));KL.data.energy=60 if t<TG else 60+5200*S_(TG,TG+.5,t);KL.data.keyframe_insert('energy',frame=i)
        for o,t0,x,y,z in SP:
            w=t-t0
            if 0<=w<.55:q_,s_,_,_=kp(t0);key(o,i,T(q_.x+x*s_*(1+w),q_.y+y*s_,q_.z+z*s_-1.5*w*w,s=(.6+.5*s_)*(1-w/.55)))
            else:key(o,i,T(0,0,-80,s=.001))
        for q,J in enumerate(L_):
            x,y=PO[q];g_=1.;h=.30*abs(math.sin(t*6.2+q*1.1))*(1-.6*S_(TG,TG+.4,t));st=.25*math.sin(t*9+q*2);lk=max(-.5,min(.5,-x*.45));dr=S_(TG+.12,TG+.5,t);steh(J,i,t,(x+lk*.12*math.sin(t*5+q),Y+y,1.),lk*.8+dr*math.pi*(1 if x<0 else -1)*.9,(-.36,0,0),.12,1.,h,(-2.75+st,.12,0,-.10+.2*lk),(-2.80-st,.12,0,.10+.2*lk),(-.35*min(1,h*4),.7*min(1,h*4)),(.1,.3*min(1,h*4)),boden=False);mund(J,i,t,trocken=False,lach=.8,ruf=.7,off=1.1)
            J['tagzu']=1
    runde(f)
    def k(u):
        t=u*(n-1)/FPS-T3;w=S_(TG+.05,TG+.6,t);p=kp(t)[0];b=.02+.05*S_(TG,TG+.1,t)*math.exp(-(max(0,t-TG))*3);z=Vector((0,Y,2.16)).lerp(Vector((p.x*.6,8,max(8.4,p.z*.62+2))),w);e=Vector((.22*math.sin(t*1.7)+b*math.sin(t*47),Y-3.75+.55*S_(0,TG,t)-1.0*w,1.50+b*math.cos(t*41)))
        if T3:v=1-S_(-T3+.55,-.06,t);e+=Vector((-.75*v,-1.15*v,.25*v));z+=Vector((0,-.6*v,-.10*v))
        return tuple(e),tuple(z)
    fahrt(k,24)
if SHOT=='a2':    # BUMM: das Dach fliegt weg, Lose schießen heraus, die Losmaschine fährt aus dem Rauch hoch
    himmel8();insel();meer(.7);r_,tx,ST=palaststuecke();ob(r_,T(0,4,1));ob(tx,T(0,-3.62,3.6,math.pi/2));f_=fountain();[ob(f_,T(s*19,-17,1)) for s in(-1,1)];Y=-31.;rr=random.Random(5);TM=WO('H2','heute')-.45;P0=Vector((0,3,16.))
    for m_,c,kr in ST:
        o=ob(m_);p0=Vector((c.x,c.y+4,c.z+1));d=(p0-Vector((0,5,12.))).normalized();v=d*rr.uniform(9,19)+Vector((0,-rr.uniform(3,14),rr.uniform(6,15)));w=Vector((rr.uniform(-3,3),rr.uniform(-3,3),rr.uniform(-3,3)))
        if kr:v=Vector((1.2,-23.5,13.2));w=Vector((-2.6,.6,1.1))
        for i in range(-1,n+1):
            t=max(0,i/FPS-.02);p=p0+v*t-Vector((0,0,.5*11.*t*t))
            if p.z<1.2:p.z=1.2 if not kr else p.z;t_=t
            key(o,i,T(p.x,p.y,p.z,w.x*t,w.y*t,w.z*t) if p.z>-6 else T(0,0,-90,s=.001))
    feuerwolke((0,3,15.5),.0,40,11.5,3.0,3,1.35,8.,1.25,(0,-7,0));feuerwolke((0,-2,9.),.05,16,8.,2.0,9,1.1,5.,1.1,(0,-6,0));staubstoss((0,-10,1.2),.10,64,19.,5,3.,1.9,2.6);blitzlicht((0,-1,17.),.0,15000,d=4.2,r=3.);blitzlicht((0,-12,10.),.0,7000,(1.,.62,.3),5.,2.)
    NL=NM8+['carla.qdflg','louis_a133','johanna_8.12','stagkgun6','j7summ3r','talia.ksr','miolone','xjil','anna.xx186','silke.neumann5','leni_2715','swg.seliii','annalena4013','georg.traden1','fxnna42','lotte.prv73','nurmalgucken24','vidafilipa','sam5961059','celi_grs'];NL[17]='x.jil10';LO=[]
    for q in range(44):
        a=rr.uniform(-1,1);LO.append((loszettel(NL[q%30],None,q%7==3,rr.uniform(1.5,2.3)),.12+rr.random()*.75,Vector((a*7,-rr.uniform(8,21),rr.uniform(9,17))),Vector((rr.uniform(-4,4),rr.uniform(-2,2),rr.uniform(-3,3))),rr.random()*6))
    LM=losmaschine(T(),143);LK=licht((0,-17,7.),0,(1.,.80,.55),1.2)
    def f(i,t):
        for o,t0,v,w,ph in LO:
            x=t-t0
            if x<0:key(o,i,T(0,0,-90,s=.001));continue
            k=1-math.exp(-x*1.5);p=Vector((0,2,16.))+v*k*1.05-Vector((0,0,1.9*x*x*(1 if x<1.2 else 1)+.0));p.z=max(p.z,1.3);key(o,i,T(p.x+.5*math.sin(x*3+ph),p.y,p.z,w.x*x*.8+.35*math.sin(x*5+ph),w.y*x*.5,.5*math.sin(x*2+ph)+w.z*x*.3))
        u=S_(TM,TM+.85,t);b=.03*math.sin(t*70)*(0<u<1);z=-10.6+11.6*u+.35*math.sin(max(0,t-TM-.85)*11)*math.exp(-max(0,t-TM-.85)*5)*(t>TM+.85);key(LM['root'],i,T(b,-13.5,z,0,0,.0));wirbel(LM,i,t,1.,t*7.);lauf(LM,i,t,16.);LK.data.energy=2300*u;LK.data.keyframe_insert('energy',frame=i)
    runde(f);staubstoss((0,-14,1.),TM,40,8.,15,1.5,1.3,1.6)
    def k(u):
        t=u*(n-1)/FPS;b=.30*math.exp(-t*3.2)+.10*math.exp(-abs(t-TM-.5)*3)+.012;w=S_(.0,.28,t);w2=S_(TM-.1,TM+1.,t);e=Vector((.4,Y-2.2,2.0)).lerp(Vector((-1.4,-25.4,2.3)),w2);z=Vector((0,2,11.2)).lerp(Vector((0,-13.5,5.6)),w2);return (e.x+b*math.sin(t*61),e.y-.8*w,e.z+b*math.cos(t*53)),(z.x+b*.8*math.cos(t*47),z.y,z.z)
    fahrt(k,23)
if SHOT=='a3':    # Cappy rußig mit der Fernbedienung unter der Pfote
    himmel8();insel();palastplatz();Y=-22.;J=cappy(dicht=1.35);licht((-1.3,Y-2.6,3.0),105,(1.,.80,.60),.5);licht((1.7,Y+1.2,2.6),130,(1.,.42,.18),.5);TK=WO('C1','knopf');LM=losmaschine(T(1.6,-13.2,1.),60)
    B=_e(T(0,Y-.72,1.));g=G();g.box((0,0,.10),(.62,.42,.20),'shell','#ffc22e',.05);[g.box((-.24+.16*q,-.215,.10),(.07,.02,.16),'matte','#17181f',.01) for q in range(4)];g.lathe([(.17,.20),(.17,.23),(.15,.24)],'gold','#dfe3ea',28);g.tube([(.24,.12,.20),(.26,.12,.62)],.010,'gold','#dfe3ea',8);g.ell((.26,.12,.64),(.026,.026,.026),'shell','#ff1030',12);ob(g.mesh('fern'),None,B);KN=_e(T(0,0,.22),B);g=G();g.lathe([(.14,0),(.14,.06),(.10,.10),(.001,.11)],'shell','#e30a22',32);ob(nurmat(g.mesh('kn'),neon('#e30a22',.5)),None,KN)
    
    def f(i,t):
        wirbel(LM,i,t,1.,t*6.);lauf(LM,i,t,14.);d=S_(TK-.16,TK-.03,t)*(1-S_(TK+.10,TK+.22,t));key(KN,i,T(0,0,.22-.07*d));z=.010*math.sin(t*50);cap(J,i,t,(z,Y,1.),0,maul=spr('C1',t)*.9,kopf=(.10+.20*d,.10*math.sin(t*2.6),.10*math.sin(t*3.1)),braue=.8,trau=1.,lid=.06,blick=(.5*math.sin(t*4),.55-.9*d),ohr=1.6,beine=(-.95*d-.10,0,0,0),sq=.05*d);blatt(J,i,t,.4)
    runde(f);fahrt(lambda u:((.42-.35*u,Y-2.75+.35*u,2.02),(0,Y-.35,1.72)),30)
