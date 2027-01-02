exec(open(HIER+'/vorspann8.py').read())
# Angelsteg am Weltenbaum im Abendrot. f1: der Karpfen springt ins Wasser; f2: er grinst aus dem Wasser; f3: Steg und Baum von der Seite; m1: Angel-Crew
himmel8(1.15);insel(paths=False);meer(.8);ob(pier(14,2.6),T(0,-126,.35,0,0,-math.pi/2));YC=-137.7;ZP=1.72
def baum(x,y,s):
    rr=random.Random(2);g=G();[g.tube([(2.2*math.cos(a)*s,2.2*math.sin(a)*s,-1),(1.0*math.cos(a+.5)*s,1.0*math.sin(a+.5)*s,3*s),(.8*math.cos(a+1.1)*s,.8*math.sin(a+1.1)*s,8*s),(3.*math.cos(a+1.4)*s,3.*math.sin(a+1.4)*s,12*s)],[1.0*s,.75*s,.62*s,.25*s],'wood',V('#6b4a2e',.1),16) for a in(k/7*math.tau for k in range(7))];ob(g.mesh('stamm'),T(x,y,1.));B_=[bush(k,c) for k,c in((1,'#2f9e5a'),(2,'#3fb06a'),(3,'#2a8a6a'))]
    for q in range(46):a=rr.random()*math.tau;R0=6.4*s*math.sqrt(rr.random());ob(B_[q%3],T(x+R0*math.cos(a),y+R0*math.sin(a),1+(11.2+3.2*(1-(R0/(6.4*s))**2)*rr.uniform(.5,1.2))*s,0,0,q,3.4*s*rr.uniform(.8,1.2)))
    g=G();[g.ell((x+7*s*rr.uniform(-1,1),y-7*s*rr.uniform(.2,1),1+s*rr.uniform(8.5,14)),(.13*s,)*3,'glow','#fff',10) for q in range(60)];ob(nurmat(g.mesh('gluh'),neon('#ffe9a0',7.)))
baum(-3.5 if SHOT!='f3' else -2.,-98,1.55);licht((-3,-112,9.),5200,(.95,.95,.75),2.);PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,y,hoehe(x,y)-.1,0,0,k*1.7,1.)) for k,(x,y) in enumerate(((-8.,-117),(7.5,-118),(12,-113)))]
def ring_w(P,t0,m=3,R_=2.6):   # Wellenringe
    g=G();g.tube([(math.cos(a),math.sin(a),0) for a in(k/56*math.tau for k in range(56))],.035,'shell','#eafcff',8,closed=True);me=nurmat(g.mesh('wr'),wassermat())
    for q in range(m):
        o=ob(me)
        for i in range(-1,n+1):w=(i/FPS-t0-.16*q)/1.1;key(o,i,T(P[0],P[1],.06,0,0,0,(.3+R_*w,.3+R_*w,max(.01,1-w))) if 0<w<1 else T(0,0,-60,s=.001))
def platsch(P,t0,k=1.,seed=2):[tropfen((P[0]+dx,P[1],P[2]),t0,int(60*k),6.2*k,seed+q,.055,(dx*.25,-.15,1.1)) for q,dx in enumerate((-.5,0,.5))];ring_w(P,t0,4,3.*k)
def staub12(P,t0):tropfen(P,t0,40,3.,5,.03,(0,-.2,.8))
if SHOT=='f1':
    F=karpfen(True);J=cappy(dicht=1.45);TS=.62;YW=YC-3.4;licht((-2.,YC-4.2,4.2),360,(1.,.85,.68),1.);licht((2.4,YC+1,4.),190,(1.,.6,.6),.9);TL=.30;T2=WO('W1','jetzt')-.05
    def f(i,t):
        u=(t+.10)/(TS+.10);p=Vector((1.3+.5*u,YC+1.6-5.2*u,ZP+1.1+2.6*4*u*(1-u)*.9+(-1.9*max(0,u-.5)*2)));karp(F,i,t,T(p.x,p.y,p.z,-.55+1.7*u,.1,.10,1.05),.6,15.,.8,lid=.1,braue=.8) if t<TS+.12 else key(F['root'],i,T(0,0,-90,s=.001))
        v=S_(0,TL,t);br=S_(TL,TL+.12,t)*(1-S_(TL+.12,TL+.35,t))
        a=S_(.55,.75,t)*(1-S_(.95,1.12,t))
        if t<TL:galopp(J,i,t,(-.45,YC+2.1-2.1*v,ZP),.02,t*2.8,maul=.6,kopf=(0,0,0),braue=.8,ohr=1.6,s=1.2)
        else:cap(J,i,t,(-.45,YC,ZP),.05,1.2,maul=.55*spr('W1',t),kopf=(-.10+.16*a+.05*math.sin(t*4)*spr('W1',t),0,.25*a+.06*math.sin(t*1.4)),lid=.50*(1-a)*S_(.9,1.1,t),braue=.6*a-.1,ohr=.3+a,blick=(.3*a,-.4*a),sq=.14*br,blinz=t>1.3)
        blatt(J,i,t,.4+v*(t<TL))
    runde(f);platsch((1.85,YW-.2,.1),TS,1.15);fahrt(lambda u:((.30-.3*u,YC-6.4+1.5*S_(.75,1.25,u*n/FPS),2.75),(.25-.2*S_(.75,1.25,u*n/FPS),YC,2.75)),25)
if SHOT=='f2':
    F=karpfen(True);YW=YC-4.2;licht((-2.2,YW-3.6,3.2),420,(1.,.88,.70),1.);licht((2.6,YW+1.5,3.4),240,(1.,.55,.65),.9);J=cappy(dicht=1.2);TN=WO('W2','nur')-.06;TH=WO('W2','heute')-.04;H_=_e()
    def f(i,t):
        auf=S_(-.05,.26,t);b=.07*math.sin(t*2.6);dr=.35*math.sin(t*1.5);sp=.35*math.sin(PI_*max(0,min(1,(t-TH)/.34)));karp(F,i,t,T(.10*math.sin(t*1.2),YW,zw(-1.9,.40,auf)+b+sp,-.62-.05*math.sin(t*2.2),.10*math.sin(t*1.9),.12+.28*math.sin(t*1.5),1.15),.5,6.,.25+.35*abs(math.sin(t*5))*(t<1.6)+.3*(t>TH and t<TH+.4),lid=.2,braue=.4+.4*math.sin(t*3),fin=.7)
        cap(J,i,t,(-.10,YC+.2,ZP),.0,1.1,maul=.10,kopf=(.16,.03*math.sin(t),.05*math.sin(t*1.5)),lid=.45,braue=-.5,ohr=.3);blatt(J,i,t,.4)
    runde(f);ring_w((0,YW+.3,.1),.05,4,2.4);ring_w((0,YW+.3,.1),1.2,3,2.0);ring_w((0,YW+.3,.1),2.3,3,2.0);tropfen((0,YW,.3),.04,70,4.6,4,.045,(0,-.1,1.));fahrt(lambda u:((.35-.5*u,YW-6.0+.5*u,2.0),(0,YW+.6,1.45)),25)
if SHOT=='f3':
    L_=[bewohner(x) for x in('lona.js','alekskabhv','p1a.sc')];PO=[(-.82,-132.2,-.95),(-.82,-135.0,-.95),(-.82,-137.9,-.95)]
    for J_,e,z in TAGS:e.scale=(1.5,)*3
    SF=_e(T(-1.5,-130.0,1.62));g=G();[g.tube([(x,0,-1.6),(x,0,2.5)],.075,'wood','#7a5030',12) for x in(-1.35,1.35)];ob(g.mesh('pf'),None,SF);s_=goldschild('ANGELSTEG',SF,3.3,.86,T(0,-.02,2.45));SF.matrix_basis=T(-1.9,-130.6,1.2,0,0,-.95);AN=[]
    for q,J_ in enumerate(L_):
        a=angel(L=2.3);inhand(J_,'R',a,T(0,0,0,1.15));AN.append(a);z=_e();B=ob(tennisball(.07)) ;A_=(lambda a=a:a.matrix_world@Vector((0,-2.3,.92)));bo=(lambda q=q:Vector((-3.7-.1*q,PO[q][1]-1.9,.12+.03*math.sin(q+co.location.x))));schnur(A_,bo);key(B,0,T(*bo()));
    F=karpfen(True);FY=-143.5
    def f(i,t):
        for q,J_ in enumerate(L_):
            x,y,a=PO[q];jb=abs(math.sin(t*6+q))*S_(.2,.5,t);steh(J_,i,t,(x,y,ZP),a,(-.05,.05*math.sin(t*2+q),.3*S_(.3,.6,t)),.03,J_['gr'],.06*jb,(-1.25,.45,0,.30),(-1.30,.40,0,-.10),(-.06,.1),(.05,.08),boden=False);mimik(J_['F'],i,t,dict(lach=.9),1.,.9)
        u=(t-.25)/1.15;p=(-8.5+3.2*u,-138.0,-1.2+5.2*4*u*(1-u));karp(F,i,t,T(*p,0,0,PI_/2)@T(0,0,0,-1.1*(1-2*u),.1,-.25,.95) if 0<u<1 else T(0,0,-90,s=.001),.6,14.,.5,lid=.15,braue=.6)
    licht((-7.,-141.5,4.4),900,(1.,.85,.68),1.4);runde(f);tropfen((-8.3,-138.,.1),.28,70,5.4,4,.05,(.15,0,1.));fahrt(lambda u:((-7.6+.5*u,-145.6+.4*u,3.5),(-1.9,-128.,3.9)),25)
if SHOT=='m1':
    J=cappy(dicht=1.5);N_=['nele.west0','lennardplegt','dilara.kss1','lp_art18','k3sandrak3','laura.ngynn','laura_lumpi'];L_=[bewohner(x) for x in N_];PO=[(-.98,1.15),(.98,1.25),(-.40,1.95),(.45,2.15),(-1.0,3.2),(.05,3.6),(1.02,3.3)];licht((-2.2,YC-4.0,4.3),420,(1.,.87,.70),1.);licht((2.6,YC+1,4.6),260,(1.,.62,.62),.9)
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.1,)*3;J_['taghoch']=(0,0,0,0,0,.16,0)[q]
    BL=blase('ICH!',1.75,.98);TI_=WO('M1','ich')-.05;TM=WO('M1','und')-.05;AN=[]
    for q,J_ in enumerate(L_[:2]):a=angel(L=2.2);inhand(J_,'LR'[q],a,T(0,0,0,-1.55))
    def f(i,t):
        g1=S_(TI_,TI_+.1,t);jub=S_(TI_-.02,TI_+.12,t)*(1-.5*S_(TM+.6,TM+1.,t));cap(J,i,t,(0,YC-.15,ZP),.0,1.0,maul=1.05*spr('M1',t),kopf=(-.12-.10*g1,.08*math.sin(t*3.4),.14*math.sin(t*2.1)),braue=.8,ohr=1.4,hop=.22*math.sin(PI_*max(0,min(1,(t-TI_)/.3))),blick=(0,.15*g1));blatt(J,i,t,.9)
        for q,J_ in enumerate(L_):
            x,y=PO[q];w=math.sin(t*9+q*1.3);h=.16*abs(w)*jub;ar=zw(-.2,-2.5,jub)
            L=(-2.55+.1*w,.25,0,-.30) if q==0 else (ar+.2*w*jub,.3,0,-.10-.30*jub);R_=(-2.55+.1*w,.25,0,.30) if q==1 else (ar-.2*w*jub,.3,0,.10+.30*jub);steh(J_,i,t,(x,YC+y,ZP),-x*.10,(-.04,.06*w*jub,.1*math.sin(t*1.7+q)),.02,J_['gr'],h,L,R_,(-.06,.12),(.04,.10),boden=False);mimik(J_['F'],i,t,dict(lach=.8+.2*jub),1.,.9)
        plopp(BL,i,t,TI_,T(.52,YC-.6,4.62+.04*math.sin(t*4),0,.05*math.sin(t*3),-.05))
    runde(f);HOOK.append(funken((.52,YC-.8,4.6),46,3,'#ffe28a',1.7,TI_,.6,1.,.035));fahrt(lambda u:(lambda t:((.15-.3*u,YC-5.8+.4*S_(TI_-.1,TI_+.15,t),4.35),(0,YC+.5,2.95)))(u*(n-1)/FPS),25)
