exec(open(HIER+'/vorspann8.py').read())
if SHOT=='f1':    # Lucia zieht am goldenen Seil, das Plakat rollt sich auf
    L_=saal(True);TA_=WO('F1','entsch')-.05;LU=bewohner('lucia.krschbr');Y=-8.6;PW_=3.1;PH=3.75;ZO=5.55;r=_e(T(.42,Y+1.1,0));licht((-1.6,Y-4.4,4.2),330,(1.,.88,.72),.9);licht((2.6,Y-3.,3.2),150,(1.,.62,.78),.9)
    g=G();g.tube([(-PW_/2-.22,0,ZO+.05),(PW_/2+.22,0,ZO+.05)],.075,'gold','#ffc64a',16);[g.ell((s*(PW_/2+.25),0,ZO+.05),(.12,.12,.12),'gold','#ffe08a',18) for s in(-1,1)];[g.tube([(s*1.2,0,ZO+.1),(s*1.2,0,9.)],.025,'gold','#ffc64a',8) for s in(-1,1)];ob(g.mesh('stange'),None,r)
    BL_=_e(T(0,0,ZO),r);g=G();g.box((0,0,-.5),(PW_,.03,1.),'cloth','#fff3d6',0);ob(g.mesh('blatt'),None,BL_);RD=[]
    for s in(-1,1):e=_e(T(s*(PW_/2-.10),-.022,ZO),r);g=G();g.box((0,0,-.5),(.07,.012,1.),'gold','#ffc64a',0);ob(g.mesh('rd'),None,e);RD.append((e,s))
    ROL=_e(None,r);g=G();g.tube([(-PW_/2-.06,0,0),(PW_/2+.06,0,0)],.16,'cloth','#f0dfb8',24);[g.tube([(s*(PW_/2+.02),0,0),(s*(PW_/2+.16),0,0)],.085,'gold','#ffc64a',14) for s in(-1,1)];[g.tube([(s*(PW_/2+.061),r_*math.cos(a),r_*math.sin(a)) for a,r_ in((k*.35,.15-.0035*k) for k in range(36))],.006,'cloth','#b99a5a',4) for s in(-1,1)];ob(g.mesh('rolle'),None,ROL)
    TX=[('PALAST-FEST',FT,.56,2.7,'#c4175f',-.55,None),('SAMSTAG',FT,.40,2.4,'#5b1f9e',-1.18,'samstag'),('2. JANUAR',FT,.62,2.6,'#1f2a55',-1.75,'2.'),('19 UHR',FT,.78,2.6,'#c4175f',-2.48,'19'),('NUR 1 STUNDE!',FT,.44,2.7,'#ffffff',-3.24,'eine')];TE=[]
    for s,f_,h_,w_,c_,z,w in TX:
        e=_e(None,r)
        if w=='eine':g=G();pille(g,(0,.02,0),2.76,.62,'shell','#e3263a',.05);ob(g.mesh('pi'),None,e)
        ob(text(s,f_,h_,.02,w_,c_,None,.003),T(0,-.045,-.01,math.pi/2),e);TE.append((e,z,WO('F1',w)-.04 if w else TA_+.28))
    SEIL=ob(bpy.data.meshes.new('seil'));J=cappy(dicht=1.3)
    un=lambda t:.10+(PH-.10)*(lambda u:u*u*(3-2*u)+.035*math.sin(max(0,t-TA_-.62)*13)*math.exp(-max(0,t-TA_-.62)*4)*(t>TA_+.62))(max(0,min(1,(t-TA_)/.62)))
    def f(i,t):
        z=un(t);key(BL_,i,T(0,0,ZO,0,0,0,(1,1,z)));[key(e,i,T(s*(PW_/2-.10),-.022,ZO,0,0,0,(1,1,z))) for e,s in RD];key(ROL,i,T(0,-.02,ZO-z-.10,z*4))
        for e,zz,t0 in TE:w=t-t0;k=0 if(w<0 or z<-zz+.2) else min(1,max(0,w)/.10)*(1+.30*math.exp(-w*9)*math.cos(w*26));key(e,i,T(0,-.03,ZO+zz,s=k) if k>.01 else T(0,0,-60,s=.001))
        zug=S_(TA_-.28,TA_-.02,t)*(1-S_(TA_+.55,TA_+.95,t));zg=S_(TA_+.7,TA_+1.1,t);jb=S_(WO('F1','eine')-.05,WO('F1','eine')+.1,t);h=.14*abs(math.sin(t*7))*jb
        steh(LU,i,t,(-1.12,Y-.65,1.),.30-.15*zg,(-.03,.05*math.sin(t*2.2),.10*math.sin(t*1.4)),.05*zug,LU['gr']*1.05,h,(-.12-2.4*jb,.35,0,-.10-.3*jb),(-2.75+1.35*zug*(1-zg)-.15*zg*(1-0)+.0,.12+.55*zug,0,-.02+.75*zg),(-.08-.2*zug,.12+.3*zug),(.06-.2*zug,.10+.3*zug),boden=h<.02);mund(LU,i,t,'F1',trocken=False,off=.9)
        cap(J,i,t,(1.25,Y-1.35,1.),-.55,maul=.55+.3*math.sin(t*6)*(t>TA_),kopf=(-.22,.06*math.sin(t*3),.55+.1*math.sin(t*2)),braue=1.,ohr=1.6,hop=.10*abs(math.sin(t*7))*jb,blick=(.3,.5));blatt(J,i,t,.8)
    runde(f)
    def seil(f_):
        t=f_/24;sc.frame_set(f_) if 0 else None;h=hand(LU,'R') if t<TA_+.65 else None;g=G();a=Vector((-1.35,Y+1.0,9.));b=h if h else Vector((-1.35,Y+.9,3.2))
        g.tube([a.lerp(b,k/10)+Vector((0,-.10*math.sin(math.pi*k/10),0)) for k in range(11)]+([b+Vector((0,-.02,-.25))] if h else [b+Vector((.03*math.sin(t*6),0,-.3))]),.020,'gold','#ffd77a',8);q=b+Vector((0,-.02,-.34));g.lathe([(.001,.12),(.05,.09),(.035,.05),(.075,-.12),(.001,-.13)],'cloth','#c4175f',16,tuple(q));old=SEIL.data;SEIL.data=g.mesh('seil');bpy.data.meshes.remove(old)
    HOOK.append(seil);fahrt(lambda u:(lambda t:((.05+.35*u,Y-6.9+.7*S_(TA_+.3,n/FPS,t),2.0),(.12,Y+.5,3.05+.35*S_(TA_,TA_+.8,t))))(u*(n-1)/FPS),25)
if SHOT=='f2':    # Angelsteg am Weltenbaum: Sticker klatscht drauf, der Kronen-Karpfen springt
    lib.NIGHT[0]=1.;himmel(hx('#0a1040'),hx('#2a3c92'),hx('#b05ab0'),.5,-2.5,(.70,.78,1.),2.4,stren=.72,glow=(.6,.4,.8),cl=(.62,.40,.70),cl2=(.14,.12,.34),clouds=.52,stars=4.,ge=.0);TS=WO('F2','fest')-.04;TK=WO('F2','kronen')-.02;TN=WO('F2','nur')-.05;IN=insel(paths=False);meer(.75);YP=-150.;TB=-133.
    ob(pier(14,2.3),T(0,-126,.35,0,0,-math.pi/2));TT=ob(pier(14,2.3),T(0,-126,.35,0,0,-math.pi/2)) if 0 else None
    def baum(x,y,s):   # Weltenbaum: gewaltiger Stamm, leuchtende Krone
        rr=random.Random(2);g=G();[g.tube([(2.2*math.cos(a)*s,2.2*math.sin(a)*s,-1),(1.0*math.cos(a+.5)*s,1.0*math.sin(a+.5)*s,3*s),(.8*math.cos(a+1.1)*s,.8*math.sin(a+1.1)*s,8*s),(3.*math.cos(a+1.4)*s,3.*math.sin(a+1.4)*s,12*s)],[1.0*s,.75*s,.62*s,.25*s],'wood',V('#6b4a2e',.1),16) for a in(k/7*math.tau for k in range(7))];ob(g.mesh('stamm'),T(x,y,1.));B_=[bush(k,c) for k,c in((1,'#2f9e5a'),(2,'#3fb06a'),(3,'#2a8a6a'))]
        for q in range(46):a=rr.random()*math.tau;R0=6.4*s*math.sqrt(rr.random());ob(B_[q%3],T(x+R0*math.cos(a),y+R0*math.sin(a),1+(11.2+3.2*(1-(R0/(6.4*s))**2)*rr.uniform(.5,1.2))*s,0,0,q,3.4*s*rr.uniform(.8,1.2)))
        g=G();[g.ell((x+7*s*rr.uniform(-1,1),y-7*s*rr.uniform(.2,1),1+s*rr.uniform(8.5,14)),(.13*s,)*3,'glow','#fff',10) for q in range(60)];ob(nurmat(g.mesh('gluh'),neon('#ffe9a0',7.)))
    baum(-3.5,-98,1.55);licht((-3,-112,9.),5200,(.75,.95,.75),2.);J=cappy(dicht=1.35);F=edelfisch('krone');YC=-137.6;ZP=1.72;licht((-1.7,YC-3.6,4.4),260,(1.,.88,.70),.7);licht((2.3,YC-1,4.4),150,(.6,.7,1.),.8);FL=licht((0,0,0),0,(1.,.78,.35),.6);AN=angel(L=2.2) if 0 else None
    ST=_e();g=G();g.lathe([(.001,.0),(.80,.0),(.80,.05),(.001,.05)],'shell','#ffffff',64);sm_=ob(g.mesh('st1'),T(0,0,0,math.pi/2),ST);g=G();g.lathe([(.001,.05),(.72,.05),(.72,.065),(.001,.065)],'shell','#7a2fc0',64);g.tube([(.72*math.cos(a),.72*math.sin(a),.055) for a in(k/64*math.tau for k in range(64))],.028,'gold','#ffc64a',8,closed=True);ob(g.mesh('st2'),T(0,0,0,math.pi/2),ST);ob(krone(),T(0,-.10,.02,.0,0,0,1.55),ST);[ob(text(s,FT,h_,.015,1.2,c_,None,.003),T(0,-.09,z,math.pi/2),ST) for s,h_,c_,z in(('PALAST-FEST',.20,'#ffffff',-.22),('2027',.20,'#ffe14a',-.44))]
    H_=T(.0,-139.6,0);PF=Vector((.25,YC-.5,.0))
    def fp(t):   # Sprungbogen des Fischs: links aus dem Wasser, über den Steg
        w=t-TK+.18;u=w/1.75;return Vector((-3.0+6.0*u,YC-1.05,-1.2+5.9*4*u*(1-u))),u
    def f(i,t):
        p,u=fp(t);on=-.02<u<1.02;sl=math.atan2(5.9*4*(1-2*u),6.0)
        edel(F,i,t,T(*p,0,0,math.pi/2)@T(0,0,0,-sl*.85,.25*math.sin(t*4),0,.60) if on else T(0,0,-60,s=.001),13.,.55);key(FL,i,T(p.x,p.y-1.6,p.z+.6));FL.data.energy=30*on;FL.data.keyframe_insert('energy',frame=i)
        w=t-TS;k=0 if w<0 else 1+2.6*max(0,1-w/.11);weg=S_(TK-.12,TK+.10,t);sp=T(-.05+2.0*weg*0,YC-1.55,3.05+.03*math.sin(t*5)+3.*weg,-.10,.0,.08*math.sin(t*4)-.10,.92*k*(1-.06*math.exp(-max(0,w-.11)*9)*math.cos(max(0,w-.11)*30)));key(ST,i,sp if w>=0 and weg<.99 else T(0,0,-60,s=.001))
        fo=S_(TK-.15,TK+.15,t);lx=max(-1,min(1,p.x*.45))*fo*(1-S_(.95,1.1,u));cap(J,i,t,(0,YC,ZP),.0,maul=max(.35,.95*fo*(1-S_(TN+.4,TN+.7,t))),kopf=(-.12-.40*fo*(1-abs(lx)*.4)*(1-S_(.95,1.15,u)),.05*math.sin(t*3),1.0*lx),braue=1.,ohr=1.8,hop=.16*abs(math.sin(t*7))*max(S_(TS,TS+.1,t)*(1-fo),S_(TN-.05,TN+.1,t)),blick=(lx,.4*fo));blatt(J,i,t,1.)
    runde(f);t0=TK-.18+.12;P0=(-3.2,YC-1.25,.2);tropfen(P0,t0,60,6.5,3,.045,(.35,-.05,1.));tropfen((3.0,YC-1.25,.2),TK-.18+1.62,60,6.,5,.045,(.1,-.05,1.));staubstoss((-3.2,YC-1.25,.1),t0,16,1.6,4,2.2,.8,.5) if 0 else None;h_=funken((-.05,YC-1.7,3.05),60,3,'#ffe28a',1.6,TS+.10,.9,1.2,.03);HOOK.append(h_)
    fahrt(lambda u:(lambda t:((.15-.3*u,YC-6.1+.3*S_(TK,TK+1.6,t),2.6),(0,YC,3.15+.25*S_(TK-.1,TK+.5,t))))(u*(n-1)/FPS),25)
