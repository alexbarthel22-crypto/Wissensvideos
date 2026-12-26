exec(open(HIER+'/vorspann6.py').read())
CY=HY-4.8
def tang(par,z=.44):
    g=G()
    for q in range(9):a=q*.7;g.tube([(0,0,z+.02),(.17*math.cos(a),.17*math.sin(a),z-.02),(.27*math.cos(a),.26*math.sin(a),z-(.18 if math.sin(a)>-.35 else .09)),(.28*math.cos(a+.1),.27*math.sin(a+.1),z-(.32+.05*(q%3) if math.sin(a)>-.35 else .13))],[.03,.034,.028,.006],'leaf',V('#2f8f5a',.15),6)
    return ob(g.mesh('tang'),None,par)
def riesenrad():
    r=_e();g=G();[g.tube([(s*1.1,0,0),(0,0,2.3)],.07,'wood','#7a4c26',10) for s in(-1,1)];ob(g.mesh('bock'),None,r);w=_e(T(0,-.08,2.3),r);g=G();[g.tube([(rr_*math.cos(a),y,rr_*math.sin(a)) for a in(q/40*math.tau for q in range(40))],.045,'shell','#ff5d8f',8,closed=True) for rr_ in(1.75,1.2) for y in(-.12,.12)]
    for q in range(8):a=q/8*math.tau;g.tube([(0,0,0),(1.75*math.cos(a),0,1.75*math.sin(a))],.035,'shell','#ffffff',8);g.ell((1.5*math.cos(a+.39),-.15,1.5*math.sin(a+.39)),.07,'glow',BUNT[q%5],10)
    ob(g.mesh('rad'),None,w);K=[]
    for q in range(8):e=_e(None,r);g=G();g.lathe([(.001,-.42),(.20,-.40),(.26,-.22),(.24,-.18)],'shell',BUNT[q%5],18);g.lathe([(.27,-.02),(.001,.12)],'cloth',BUNT[(q+2)%5],18);[g.tube([(.22*math.cos(a),.22*math.sin(a),-.2),(.22*math.cos(a),.22*math.sin(a),-.02)],.012,'gold','#fff',5) for a in(.8,2.4,3.9,5.5)];ob(g.mesh('gondel'),None,e);K.append(e)
    return r,w,K
def rutsche():
    r=_e();g=G();P=[(1.05*math.cos(u*11)*(1-.0*u),1.05*math.sin(u*11),3.4*(1-u)+.35) for u in(q/70 for q in range(71))]
    vs=[];F=[];m=9
    for q,p in enumerate(P):
        c=Vector((math.cos(q/70*11),math.sin(q/70*11),0))
        for j in range(m):a=math.pi*(1+j/(m-1));w=Vector(p)+c*.36*math.cos(a)+Vector((0,0,.30*math.sin(a)+.1));vs.append(tuple(w))
    for q in range(len(P)-1):
        for j in range(m-1):F.append((q*m+j,q*m+j+1,(q+1)*m+j+1,(q+1)*m+j))
    g.add(vs,F,'shell','#38c6ff');[g.tube([vs[q*m+s] for q in range(len(P))],.05,'shell','#ffc22e',8) for s in(0,m-1)];g.tube([(0,0,0),(0,0,4.3)],.12,'wood','#8a5a2c',12);g.lathe([(.95,4.1),(.001,5.0)],'cloth','#ff5d8f',20);g.lathe([(.001,3.72),(.62,3.72),(.62,3.82),(.001,3.82)],'wood','#c99a5a',20);ob(g.mesh('rutsche'),None,r);return r
def gruppe():
    L_=leute((0,1,2,3),(1,3));[tang(L_[q]['head'],.40) for q in(0,2)];L_[2]['taghoch']=L_[3]['taghoch']=.26;return L_
if SHOT=='q1':
    markt(baum=False);platzlicht(1.1);J=cappy(dicht=1.);L_=gruppe();RR_,RW,RK=riesenrad();RT=rutsche();RA=dict(root=_e());ob(rakete(),None,RA['root'])
    ID=[(RR_,.62,1.50),(RT,1.55,2.45),(RA['root'],2.50,9.)];BL=[('RIESENRAD!','#ff5d8f',.80,-1),('RIESENRUTSCHE!','#1f9fd8',1.70,1),('RAKETE?!','#8a4fe0',2.62,-1)];BB=[blase(s,c,1.75 if q!=1 else 2.1,.56) for q,(s,c,_,_) in enumerate(BL)];TK=WO('E1','schreib');BK=blase('KOMMENTIER!','#ff2f7d',2.55,.80);TX=(HY-1.6)
    [fall(o_,M_,-1.,5.,.2,.0) for o_,M_ in ()]
    if 0:b,tx=schild('BAUPLATZ',FI,w=1.9,sz=.36);ob(b,T(1.35,CY-1.55,1.,0,0,-.15,.72));ob(tx,T(1.35,CY-1.55,1.,0,0,-.15,.72)@T(0,-.06,.72,math.pi/2))
    def f(i,t):
        for q,(o,a,b_) in enumerate(ID):
            w=t-a;s=0 if w<0 else 1+.55*math.exp(-w*7)*math.cos(w*22) if t<b_ else 1-S_(b_,b_+.10,t);key(o,i,T(0,TX,1.+(.9*S_(3.4,5.4,t)**2*3 if q==2 else 0),0,0,(.6*t if q==1 else 0),(max(.001,s)*(.82 if q<2 else .60),)*3))
        key(RW,i,T(0,-.08,2.3,0,t*1.6))
        for q,e in enumerate(RK):a=q/8*math.tau+math.pi/8-t*1.6;key(e,i,T(1.75*math.cos(a),-.30,2.3+1.75*math.sin(a)))
        for q,(s,c,z,sd) in enumerate(BL):w=S_(z-.45,z,t);ab=S_(TK-.25,TK+.1,t);X=Vector((sd*3.2,CY-1.,4.6)).lerp(Vector((sd*.62,CY-.6,3.35+.62*q)),w)+Vector((sd*3.5*ab,0,1.2*ab));flieg(BB[q],i,t+q,T(X.x,X.y,X.z+.05*math.sin(t*5+q),0,.05*math.sin(t*4+q),0,.86))
        w=t-TK;s=0 if w<0 else 1+.4*math.exp(-w*7)*math.cos(w*20);flieg(BK,i,t,T(0,CY-1.,3.62+.05*math.sin(t*4),0,.03*math.sin(t*9),0,max(.001,s)))
        z=S_(TK,TK+.2,t);up=S_(.5,.8,t)*(1-z);cap(J,i,t,(0,CY,1.),0,maul=.30+.30*abs(math.sin(t*9)),kopf=(-.34*up-.06,.08*math.sin(t*3),.25*math.sin(t*2.2)*up),braue=.9,blick=(0,.6*up),hop=.10*abs(math.sin(t*8))*z,ohr=1.);blatt(J,i,t,.4)
        for q,M in enumerate(L_):
            p=((-.92,.35),(.95,.45),(-1.65,1.0),(1.72,1.1))[q];s_=-1 if p[0]<0 else 1;ze=(-1.55-.12*math.sin(t*9+q),.15,0,.05*s_)
            steh(M,i,t,(p[0],CY+p[1],1.),0,(-.30*up,0,.2*math.sin(t*2+q)*up),L=ze if z>.5 and s_<0 else (-.3-1.6*up,.6,0,-.2),R_=ze if z>.5 and s_>0 else (-.3-1.5*up,.7,0,.2),dz=.07*abs(math.sin(t*7+q)));mund(M,i,t,trocken=False,off=1.,**{k:v for k,v in redet(t*.9+q).items()})
    runde(f);fahrt(lambda u:((.55-.9*u,CY-6.4+.5*S_(.65,.8,u),2.35),(0,CY,2.55)),30)
if SHOT=='q2':
    markt();platzlicht(1.2);J=cappy(frucht=False,dicht=1.);L_=gruppe();e=_e();o=ob(nurmat(text('muscheltal.de',FT,.62,.06,3.1,'#ffffff',None,.01),neon('#ffd54a',2.6)),T(0,0,0,math.pi/2),e);konf=[]
    for q in range(3):
        try:konfetti(BUNT[q],.05,160,q+1,1.3)
        except Exception as x:print('konf',x)
    def f(i,t):
        w=t-.55;s=0 if 1 else 1+.4*math.exp(-w*7)*math.cos(w*20);key(e,i,T(0,CY+.4,3.42+.05*math.sin(t*6),0,.03*math.sin(t*5),0,max(.001,s)));b=t*2.15
        h=abs(math.sin(math.pi*b));cap(J,i,t,(.08*math.sin(math.pi*b),CY,1.),.12*math.sin(math.pi*b),maul=.55,kopf=(-.12,.22*math.sin(math.pi*b),0),braue=.8,hop=.28*h,sq=.10*(1-h)**2,beine=(-.5*h,-.5*h,.35*h,.35*h),ohr=2.);blatt(J,i,t,1.)
        for q,M in enumerate(L_):p=((-.92,.1),(.95,.2),(-1.6,.9),(1.65,1.))[q];tanz(M,i,t,(p[0],CY+p[1],1.),0,b+(q%2)*.0,1.,.2,q%2);mund(M,i,t,trocken=False,lach=1.,ruf=.5,off=1.)
    runde(f);fahrt(lambda u:((-.35+.7*u,CY-6.1+.4*u,2.3),(0,CY,2.42)),30)
if SHOT=='q3':    # Cappy im Dunkeln, ganz nah; hinten schleicht der Schatten vorbei
    _nh=nachthimmel;nachthimmel=lambda st=.5,mond=1.0:_nh(st,mond);markt();platzlicht(.10);neon_dimm([(0,.35)]);J=cappy(dicht=1.2);X=schatten();T1,T2=[x['start']-C_ for z in TI['lines'] if z['id']=='G1' for x in z['words'] if x['display'].startswith(('…','finde'))];licht((-.9,CY-1.7,1.15),24,(1.,.62,.30),.2);licht((1.7,CY+.8,2.9),230,(.40,.60,1.),.4);SL=licht((1.5,CY+.6,3.0),150,(.7,.8,1.),.4)
    g=G();[g.box((0,y,.10+.0),(.62,.04,.20),'wood','#a4703c',.01) for y in(-.2,.2)];[g.box((x,0,.10),(.04,.42,.20),'wood','#8a5a2c',.01) for x in(-.3,.3)];K=_e();ob(g.mesh('kiste'),None,K);[mandarine(K,T((q%3-1)*.19,(q//3-.5)*.18,.20+.05*(q%2)),q%2==0,True,1.0) for q in range(6)]
    def f(i,t):
        r=S_(.0,.45,t);cap(J,i,t,(0,CY,1.-.75*(1-r)),0,maul=spr('G1',t)*.5,kopf=(.17,0,.0+.05*math.sin(t)),braue=-1.,lid=.40,blick=(0,.18),blinz=False);blatt(J,i,t,.08)
        z=S_(T2-.02,T2+.05,t);st=t<T2;x=-1.95+2.78/T2*min(t,T2);ph=min(t,T2)*10;y=CY+2.3;xx=x;steh(X,i,t,(xx,y,1.),math.pi/2-(math.pi/2+.0)*z*.9,(.0,0,.45*math.sin(t*5)*st),.12*st,L=(-1.0,.9,0,.1),R_=(-1.0,.9,0,-.1),bL=(-.35-.45*math.sin(ph),.5+.5*max(0,math.cos(ph))) if st else (0,0),bR=(-.35+.45*math.sin(ph),.5+.5*max(0,-math.cos(ph))) if st else (0,0),dz=.03*math.sin(t*46)*z);mund(X,i,t);M=X['root'].matrix_basis;key(K,i,M@T(0,-.42,.92,.05))
    runde(f);fahrt(lambda u:((.0,CY-2.15+.42*u,1.86),(.0,CY-.2,1.98)),30)
