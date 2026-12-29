exec(open(HIER+'/vorspann8.py').read())
def gewitter(ZT,az=-.6,e=9.):   # Blitze: Sonne und Himmel hell, dazu eine gezackte Entladung
    l=bpy.data.lights.new('blitz','SUN');l.angle=.02;l.color=(.72,.82,1.);o=bpy.data.objects.new('blitz',l);sc.collection.objects.link(o);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((math.sin(az),-.8,1.1)).to_track_quat('Z','Y');bg=[x for x in sc.world.node_tree.nodes if x.type=='BACKGROUND'][0].inputs[1];b0=bg.default_value
    for i in range(-1,n+1):
        t=i/FPS;k=max([math.exp(-(t-z)*13)+.75*(math.exp(-(t-z-.13)*11) if t>=z+.13 else 0) for z in ZT if t>=z] or [0]);l.energy=e*k;l.keyframe_insert('energy',frame=i);bg.default_value=b0*(1+3.2*k);bg.keyframe_insert('default_value',frame=i)
def zacken(ZT,P0,P1,seed=1):
    for q,z in enumerate(ZT):
        rr=random.Random(seed+q);a,b=Vector(P0[q%len(P0)]),Vector(P1[q%len(P1)]);P=[a.lerp(b,k/13)+Vector((rr.gauss(0,1.6),0,rr.gauss(0,.8)))*(0<k<13) for k in range(14)];g=G();g.tube(P,[.16*(1-k/18) for k in range(14)],'glow','#fff',7)
        for k in(4,7,9):d=Vector((rr.choice((-1,1))*rr.uniform(4,8),0,-rr.uniform(4,8)));g.tube([P[k],P[k]+d*.5+Vector((rr.gauss(0,1),0,0)),P[k]+d],[.09,.05,.01],'glow','#fff',6)
        o=ob(nurmat(g.mesh('zack'),neon('#cfe0ff',26.)));o.visible_shadow=False
        for i in range(-1,n+1):t=i/FPS-z;key(o,i,T() if (0<=t<.09 or .13<=t<.21) else T(0,0,-200))
def sturmnacht():lib.NIGHT[0]=1.;return himmel(hx('#060a24'),hx('#1a2c5e'),hx('#4a4a8a'),.5,-2.5,(.55,.68,1.),1.5,stren=.62,glow=(.3,.4,.8),cl=(.15,.18,.36),cl2=(.03,.035,.10),clouds=.44,stars=1.5,ge=.0)
if SHOT=='c1':    # Blitz, Donner: Señor Smash steht hinter dem Netz
    TS=WO('S1','smash')-.06;TM=WO('S1','motiv')-.03;sturmnacht();gelaende(huetten=False);PC=tennisplatz(2,schrift_=False);X=smash();SY_=TYM-5.4;ZT=[.02,TS,TM];gewitter(ZT);zacken(ZT,((-13,TYM-90,62),(11,TYM-90,66),(-4,TYM-90,64)),((-9,TYM-90,4),(15,TYM-90,3),(-6,TYM-90,4)));licht((0,SY_-5.,4.2),1300,(.60,.72,1.),1.5);nebel(34,(-10,10,-16,-3.2),(-.2,.8),2.6,.40,5,.9)
    J=cappy(dicht=1.35);YC=TYM+3.0;licht((1.6,YC+3.4,2.8),170,(1.,.86,.70),.6)
    def f(i,t):
        r_=S_(TM-.12,TM+.10,t);steh(X,i,t,(.35,SY_,1.05),math.pi+.12*math.sin(t),(.05,0,.10*math.sin(t*1.3)),0,1.85,0,(-.22,.35,0,-.14),(-.55-1.5*r_,.55+.55*r_,0,.25),(-.10,.12),(.12,.10));smashlebt(X,i,t,S_(TS+.10,TS+.16,t)*(1-.7*S_(TS+.6,TS+.9,t))+.9*S_(TM,TM+.06,t))
        d=S_(TM-.45,TM-.22,t)*0;cap(J,i,t,(-.55,YC,1.),.35+(math.pi-.75)*S_(TS+.35,TS+.62,t),maul=spr('S1',t)*1.05,kopf=(.02-.08*S_(TS+.3,TS+.6,t),0,.22-.10*math.sin(t*5)),braue=-.5-.4*r_,ohr=1.5,hop=.10*math.sin(math.pi*max(0,min(1,(t-TS-.32)/.3))),blinz=False);blatt(J,i,t,1.2)
    runde(f);fahrt(lambda u:(lambda t,b:((-.10+b*math.sin(t*50),YC+3.6-.5*u,1.95+b*math.cos(t*43)),(.0,TYM-1.,2.35)))(u*(n-1)/FPS,.05*sum(math.exp(-(u*(n-1)/FPS-z)*7)*(u*(n-1)/FPS>=z) for z in(TS,TM))),25)
if SHOT=='c2':    # Er schmettert Ball um Ball mitten in die Kamera
    TU_=WO('S2','unm');sturmnacht();gelaende(huetten=False);tennisplatz(2,schrift_=False,netz=True);X=smash();SY_=TYM-4.6;ZT=[.62,1.32,2.02];SL=[.60,1.30,2.0];gewitter([.60,2.0],.5,5.);licht((0,SY_-5.,4.6),1500,(.62,.74,1.),1.5);licht((-3.,SY_+3,3.4),90,(.5,.6,1.),1.);nebel(30,(-10,10,-16,-3.4),(-.2,.8),2.6,.36,5,1.1);L_=[ob(nurmat(tennisball(.13),neon('#ff8a1e',13.))) for _ in SL];BL=licht((0,0,0),0,(1.,.5,.16),.3);SPU=ob(bpy.data.meshes.new('sg'));SPU.visible_shadow=False;SC_=1.95
    P0=Vector((-.62,SY_+.75,4.05));Z_=[Vector((-.9,TYM+3.2,2.9)),Vector((1.0,TYM+3.2,2.0)),Vector((.10,TYM+3.4,2.25))]
    def bp(q,t):
        w=t-SL[q]
        if w<-.42:return Vector((0,0,-60))
        if w<0:v=(w+.42)/.42;return P0+Vector((0,.05,-1.5*(1-v)+1.6*4*v*(1-v)*.35))
        return P0+(Z_[q]-P0)*(w/.26)+Vector((0,0,-1.2*w*w))
    def sph(f_):
        t=f_/24;g=G();g.ell((0,0,-60),.01,'glow','#fff',5)
        for q in range(3):
            if 0<t-SL[q]<.40:P=[tuple(bp(q,max(SL[q],t-.012*k))) for k in range(13)];g.tube(P,[.13*(1-k/13)+.004 for k in range(13)],'glow','#ff9a2a',8)
        old=SPU.data;SPU.data=g.mesh('sg');bpy.data.meshes.remove(old)
    HOOK.append(sph)
    def f(i,t):
        s_=min((abs(t-q),t-q) for q in SL)[1];hb=S_(-.36,-.14,s_)*(1-S_(-.045,.045,s_));s=S_(-.045,.045,s_)*(1-S_(.14,.32,s_));h=.42*max(0,1-(s_/.24)**2)
        R=(-1.0-1.75*hb-.45*s,.75+.85*hb-.62*s,0,.22);Lh=(-.6-1.9*S_(-.40,-.18,s_)*(1-S_(-.06,.05,s_)),.5,0,-.2);steh(X,i,t,(.12*math.sin(t*3),SY_,1.05),math.pi-.28*hb+.30*s,(-.15*hb+.15*s,0,0),-.16*hb+.34*s,SC_,h,Lh,R,(-.25-.45*hb,.5+.6*hb),(.10+.35*hb,.3+.7*hb),boden=h<.02);smashlebt(X,i,t,.55+.75*hb)
        for q,o in enumerate(L_):p=bp(q,t);key(o,i,T(*p,t*9,t*5,0) if t-SL[q]<.40 else T(0,0,-60,s=.001))
        p=max((bp(q,t) for q in range(3) if -.4<t-SL[q]<.4),key=lambda v:v.y,default=Vector((0,0,-50)));key(BL,i,T(p.x,p.y+.3,p.z));BL.data.energy=700*(p.z>0);BL.data.keyframe_insert('energy',frame=i)
    runde(f);fahrt(lambda u:(lambda t:(lambda b:((-.1+b*math.sin(t*50),TYM+3.0,1.75+b*math.cos(t*43)),(.0,SY_,2.95)))(.10*sum(math.exp(-(t-z-.24)*8)*(t>=z+.24) for z in SL)+.01))(u*(n-1)/FPS),25)
TOP5=[('minuscha99',251),('ilvana.esn45',240),('wilma.bchmn',218),('_bxsti7',212),('l4n4.2202',183)]
if SHOT=='c3':    # Bestenliste kracht auf den Platz, die fünf jubeln davor
    TF=WO('S2','fünf')-.05;tag(-2.4,.62,4.6);gelaende();tennisplatz(2);YB=TYM+10.3;r=_e();g=G();g.box((0,0,4.7),(4.5,.30,3.5),'wood','#7a4c26',.08);g.box((0,-.13,4.7),(4.22,.10,3.22),'matte','#0f3a44',.04);[g.tube([(s*1.9,.05,0),(s*1.9,.05,3.1)],.10,'wood','#7a4c26',12) for s in(-1,1)];pille(g,(0,-.10,6.5),4.0,.78,'gold','#ffc64a',.24);pille(g,(0,-.17,6.5),3.82,.60,'shell','#c4175f',.18);ob(g.mesh('taf'),None,r);ob(text('SMASH BESIEGT!',FT,.46,.03,3.4,'#ffffff',None,.004),T(0,-.29,6.49,math.pi/2),r);ZE=[]
    for q,(nm,v) in enumerate(TOP5):
        e=_e(None,r);z=5.81-.58*q;g=G();pille(g,(0,-.21,0),3.96,.50,'shell',('#ffb81f','#c9d3de','#d9894a','#1d6f7d','#1d6f7d')[q],.06);ob(g.mesh('ze'),None,e);[ob(text(s,f_,h_,.012,w_,c_),T(x,-.255,0,math.pi/2),e) for s,f_,h_,w_,c_,x in((str(q+1),FT,.34,.4,'#ffffff' if q>2 else '#3a2410',-1.72),('@'+nm,FI,.27,2.5,'#ffffff' if q>2 else '#2a1a08',-.10),(str(v),FT,.33,.7,'#ffe14a' if q>2 else '#7a1030',1.55))];ZE.append((e,z))
    L_=[bewohner(nm) for nm,_ in TOP5];PO=[(-1.80,-1.6),(-.92,-2.7),(.0,-1.5),(.92,-2.7),(1.80,-1.6)];[inhand(J,'R',racket(c)) for J,c in zip(L_,('#25b7ff','#ff5f8f','#ffb21f','#38c96b','#9a5bff'))];licht((-2.4,YB-6.,4.),520,(1.,.84,.64),1.);staubstoss((0,YB-.4,1.05),TF,30,4.5,5,1.,1.,.8);h_=konfetti((0,YB-1.5,1.),(7,5,7.5),90,7,1.5,TF);HOOK.append(lambda f_:h_(f_ if f_/24>TF+.03 else -9999))
    def f(i,t):
        w=t-TF;z=1.05+max(0,-w)*30;sq=.10*math.exp(-w*6)*math.cos(w*22) if w>=0 else 0;key(r,i,T(0,YB,z+.0,0,0,0,(1+.4*sq,1,1-sq)))
        for q,(e,zz) in enumerate(ZE):u=t-TF-.10-.09*q;k=0 if u<0 else min(1,u/.12);key(e,i,T(-3.2*(1-k)*(-1)**q,0,zz,0,0,0,1+.10*math.exp(-max(0,u-.12)*9)*math.sin(max(0,u-.12)*26)) if u>0 else T(0,0,-60,s=.001))
        for q,J in enumerate(L_):x,y=PO[q];e_=S_(TF+.05,TF+.25,t);tanz9(J,i,t,(x,YB+y,1.05),-.12*x,t*2.35+q*.23,.55+.45*e_,.05+.20*e_,0);mund(J,i,t,trocken=False,lach=1.,ruf=.7*e_)
    runde(f);fahrt(lambda u:(lambda t,b:((.25-.5*u,YB-8.6+.5*u,1.75+b*math.cos(t*43)),(0,YB-.6,3.75+b*math.sin(t*51))))(u*(n-1)/FPS,.10*math.exp(-max(0,u*(n-1)/FPS-TF)*7)*(u*(n-1)/FPS>=TF)),25)
