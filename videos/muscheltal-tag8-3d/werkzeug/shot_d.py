exec(open(HIER+'/vorspann8.py').read())
import kokos3d as K3
NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
def gelaende(nacht=False,huetten=True):
    IN=insel(paths=False);meer();kk=[K3.kokoshuette(k) for k in(1,2,3)] if huetten else []
    for q,(x,y,a) in enumerate(((-9.5,20.5,.3),(-3.2,22.5,.1),(3.4,22.5,-.1),(9.8,20.5,-.3),(-15.5,16,.6),(15.8,16,-.6),(-7,29,.1),(0,30,0),(7,29,-.1))):
        if kk:ob(kk[q%3],T(x,TYM+y,1.,0,0,a,1.05))
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4)
    for q in range(420):
        x,y=rr.uniform(-15,15),rr.uniform(-17,20)
        if abs(x)<9.4 and y<16.2:continue
        ob(TT[q%3],T(x,TYM+y,.985,0,0,q,rr.uniform(.8,1.15)))
    return IN
def mond(P,r,k=5.):
    g=G();g.ell((0,0,0),(r,r,r),'glow','#fff',64)
    def fm(m,n_,b,o,Po):q=n_.ss(n_.noise(Po,1.3/r*2.2,5),.38,.62);e=n_.n('ShaderNodeEmission',i={'Color':n_.mix(q,(.60,.68,.86),(1.,.97,.86)),'Strength':k}).outputs[0];n_.L.new(e,o.inputs[0])
    o=ob(nurmat(g.mesh('mond'),eigen('mond8',fm)),T(*P));o.visible_shadow=False;return o
def grund(x,y,ohne=()):   # wahre Bodenhöhe per Strahl von oben
    for o in ohne:o.hide_viewport=True
    bpy.context.view_layer.update();ok,p,*_=sc.ray_cast(bpy.context.evaluated_depsgraph_get(),Vector((x,y,2.0)),Vector((0,0,-1)))
    for o in ohne:o.hide_viewport=False
    print('GRUND',round(x,2),round(y-TYM,2),ok,round(p.z,3),flush=True);return p.z
def ilvana():A=human(None,'#e8b48a','#4a2616','#ffffff','#ff5f8f',True,wer='f2');return A
def ballbahn(t,t0,a,b,h):u=max(0,min(1,t-t0));return Vector(a).lerp(Vector(b),u)+Vector((0,0,4*h*u*(1-u)))
if SHOT=='d1':    # Der Platz fällt Streifen für Streifen ans Meer, das Netz springt hoch
    tag(-2.4,.62,4.8);gelaende();PC=tennisplatz(26);TP=WO('T1','tennis')-.10;m=len(PC['streifen']);KN=n/FPS
    LO=[]
    def f(i,t):
        for q,(o,y) in enumerate(PC['streifen']):
            t0=.12+(TP+.20)*q/m;u=(t-t0)/.34;v=max(0,min(1,u));z=1.03+(1-v)**2*9.5+(.16*math.exp(-(u-1)*4.)*abs(math.sin((u-1)*7)) if u>1 else 0);key(o,i,T(0,y,z,(1-v)**1.5*2.6,0,0) if u>-.05 else T(0,y,-60,s=.001))
        u=S_(TP+.30,TP+.55,t);key(PC['schrift'],i,T(0,TYM+13.55,1.075+3.*(1-u),0,0,math.pi,max(.001,u)))
        u=S_(TP+.25,TP+.45,t);b=.25*math.exp(-max(0,t-TP-.45)*6)*math.sin(max(0,t-TP-.45)*24);N_=PC['netz'];key(N_,i,T(0,TYM,1.05,0,0,0,(1,1,max(.001,u*(1+b)))))
        for q,(e,l,sx,sy) in enumerate(PC['masten']):u=S_(TP+.30+.07*q,TP+.50+.07*q,t);key(e,i,T(sx*8.2,TYM+sy*12.6,1.0+8.*0,0,0,0,(1,1,max(.001,u*(1+.12*math.exp(-max(0,t-TP-.5-.07*q)*6)*math.sin(max(0,t-TP-.5-.07*q)*22))))))
    runde(f)
    HOOK.append(konfetti((0,TYM,1.),(18,30,12),300,7,1.4,TP));fahrt(lambda u:((5.5-7.*u,TYM+24.5-3.*u,11.8+.8*u),(0,TYM-2.5,1.)),25)
def farbruhe():    # Platz und Rasen färben die Gesichter nicht grün ein
    for o in bpy.data.objects:
        if o.type=='MESH' and o.parent is None and max(o.dimensions.x,o.dimensions.y)>9:o.visible_diffuse=False
if SHOT=='d2':    # Ilvana wirft den Ball hoch und schlägt auf
    tag(-2.4,.62,4.8);gelaende();PC=tennisplatz(2);A=ilvana();rk=racket('#ff5f8f');inhand(A,'R',rk);BA=ob(tennisball(.075));YB=TYM+11.2;TS=.98;licht((-1.6,YB-4.2,2.9),620,(1.,.80,.62),1.);farbruhe()
    g=G();g.tube([(.165*math.cos(a),.02+.175*math.sin(a),.0) for a in(k/40*math.tau for k in range(40))],.016,'cloth','#ff5f8f',8,closed=True);ob(g.mesh('hb'),T(0,0,.20,-.18),A['head']);J=cappy(dicht=1.);L_=[figur(q,NM8[q]) for q in(1,6,3)]
    def f(i,t):
        u=S_(.0,.45,t);s=S_(TS-.16,TS+.03,t);d=S_(TS+.03,TS+.4,t);R=(-.6-1.9*u+ -.55*S_(.3,TS-.1,t)+ .15*s+2.3*d,.25+1.9*S_(.35,TS-.15,t)*(1-s),0,.12);Lh=(-.5-2.3*S_(.05,.45,t)*(1-S_(TS-.1,TS+.2,t)),.15,0,.05);dz=.22*S_(TS-.12,TS+.02,t)*(1-S_(TS+.05,TS+.3,t));steh(A,i,t,(-.25,YB,1.05),.22-.25*s,(-.45*u*(1-d),0,0),-.12*u+.32*s,1.15,dz,Lh,R,(-.2,.25),(.25,.35),boden=dz<.01);mund(A,i,t,trocken=False,lach=1.,ruf=.5*s,off=1.05)
        if t<.40:p=hand(A,'L',i) if 0 else Vector((-.25-.2,YB-.55,1.5+2.0*max(0,t-.1)))
        if t<TS:w=max(0,t-.18);p=Vector((-.10,YB-.42,1.75+4.6*w-2.35*4.0*w*w*.62)) if w>0 else Vector((-.42,YB-.52,1.75));p.z=max(p.z,1.7);z_=S_(TS-.3,TS,t);p=p.lerp(Vector((.12,YB-.42,3.42)),z_)
        else:w=t-TS;p=Vector((.12,YB-.42,3.42))+Vector((.9,-21,-1.2))*w
        key(BA,i,T(p.x,p.y,p.z,t*12))
        cap(J,i,t,(2.0,YB+.9,1.05),-.45,maul=.5,kopf=(-.2,0,-.2),braue=.8,hop=.12*abs(math.sin(t*8)));blatt(J,i,t,.6)
        for q,Z in enumerate(L_):x=(-2.2,-3.0,2.9)[q];tanz(Z,i,t,(x,YB+1.4+.3*q,1.05),-.1*x,t*2.3+q*.2,.8,.12,0);mund(Z,i,t,trocken=False,lach=1.,ruf=.5)
    runde(f);fahrt(lambda u:((.8-.5*u,YB-3.9+.3*u,1.70),(-.05,YB,2.22)),29)
if SHOT=='d3':    # Spieler retourniert Ball um Ball, die Punktetafel springt auf den Rekord
    tag(-2.4,.62,4.8);gelaende();PC=tennisplatz(2);YB=TYM+8.6;NMS=['carla.qdflg','melinaa.hrm'];A=figur(5,NMS[0]);B=figur(0,NMS[1]);rk=racket('#25b7ff');rk2=racket('#ffb21f');inhand(B,'R',rk2);BA=ob(tennisball(.09));TR=WO('T2','rekord')-.05;licht((-1.6,YB-4.4,3.0),620,(1.,.80,.62),1.);farbruhe();SP=ob(bpy.data.meshes.new('spb'));SP.visible_shadow=False
    r=_e(T(3.9,YB+3.2,1.05,0,0,-.35));g=G();g.box((0,0,2.1),(3.3,.22,1.75),'wood','#7a4c26',.06);g.box((0,-.10,2.1),(3.05,.08,1.50),'matte','#10363a',.03);[g.tube([(s*1.3,.05,0),(s*1.3,.05,1.4)],.07,'wood','#7a4c26',10) for s in(-1,1)];ob(g.mesh('taf'),None,r);ob(text('REKORD',FT,.42,.012,2.,'#ffe14a'),T(0,-.15,2.55,math.pi/2),r);Z_=[]
    for v,a,b in((90,-1,.55),(120,.55,TR-.25),(149,TR-.25,TR),(150,TR,99)):o=ob(text(str(v),FT,.85,.02,2.4,'#ffffff' if v<150 else '#ffcf3a'),T(0,-.15,1.78,math.pi/2),r);Z_.append((o,a,b))
    HOOK.append(funken((3.9,YB+2.9,3.2),80,4,'#ffe28a',1.8,TR,1.,1.4,.035));SL=[(.42,.22),(1.20,-.18),(1.98,.18)]
    # Vorhand als Schlüsselposen: Zeit vor/nach dem Treffpunkt -> Arm (Schwung, Beuge, Ausdrehung), Körperdrehung, Schlägerrichtung (Welt), Schlagfläche
    PZ=[(-.40,(-.75,.95,.35),.10,(.15,-.55,.80),(1.,0,.2)),(-.17,(-.85,.45,1.75),.62,(.75,.45,.50),(.45,-.85,.2)),(0.,(-1.05,.22,1.02),.18,(1.,-.18,.06),(.10,-1.,.10)),(.15,(-1.75,.85,-.10),-.28,(-.15,-.45,.88),(.55,-.75,-.3)),(.38,(-.75,.95,.35),.10,(.15,-.55,.80),(1.,0,.2))]
    def pose(s):
        s=max(PZ[0][0],min(PZ[-1][0]-1e-6,s));k=max(q for q in range(len(PZ)-1) if PZ[q][0]<=s);a_,b_=PZ[k],PZ[k+1];h=b_[0]-a_[0];u=(s-a_[0])/h;fl=lambda P:list(P[1])+[P[2]]+list(P[3])+list(P[4]);A_,B_=np.array(fl(a_)),np.array(fl(b_));v=lambda q:(np.array(fl(PZ[q+1]))-np.array(fl(PZ[q-1])))/(PZ[q+1][0]-PZ[q-1][0]) if 0<q<len(PZ)-1 else np.zeros(10)
        return (2*u**3-3*u*u+1)*A_+(u**3-2*u*u+u)*h*v(k)+(3*u*u-2*u**3)*B_+(u**3-u*u)*h*v(k+1)
    def lauf_x(t):
        KX=[(-.6,.0)]+SL+[(3.2,.05)]
        for (a,xa),(b,xb) in zip(KX,KX[1:]):
            if a<=t<b:return zw(xa,xb,S_(a+.12,b-.10,t))
        return 0.
    def spieler(i,t):
        s_=min((abs(t-q[0]),t-q[0]) for q in SL)[1];P=pose(s_);x=lauf_x(t);vx=(lauf_x(t+.03)-lauf_x(t-.03))/.06;ge=min(1,abs(vx)/.6);lf=math.sin(t*13);sw=math.exp(-abs(s_)*7)
        steh(A,i,t,(x,YB,1.05),float(P[3]),(-.05,0,-.7*float(P[3])),.10+.08*sw,1.15,0,(-1.0+.35*sw,.95,0,.25),(float(P[0]),max(0,float(P[1])),0,float(P[2])),(-.22+.30*lf*ge,.42),(-.22-.30*lf*ge,.42))
        bpy.context.view_layer.update();e=A['k_armR'][0].matrix_world;H=e@Vector((.008,-.05,-.27));un=(e.to_3x3()@Vector((0,0,-1))).normalized();r=(Vector(P[4:7]).normalized()+.35*un).normalized();no=Vector(P[7:10]);no=(no-r*no.dot(r)).normalized();z_=-r;M=Matrix((no.cross(z_),no,z_)).transposed();key(rk,i,Matrix.LocRotScale(H,M,Vector((1.15,)*3)));return H+r*.455*1.15,s_,sw
    TP_=[spieler(0,q[0])[0] for q in SL]
    def bp(t):
        P=[(-.35,Vector((1.2,YB-15,2.2)))]+[(q[0],p+Vector((0,-.10,0))) for q,p in zip(SL,TP_)]
        for q in range(len(SL)):
            a=P[q];b=P[q+1];m_=(a[0]+b[0])/2;fern=Vector((.3*(-1)**q,YB-15,1.9))
            if t<b[0]:
                if q==0:u=(t-a[0])/(b[0]-a[0]);return fern.lerp(b[1],max(0,u))+Vector((0,0,1.6*4*u*(1-u)*.5))
                if t<m_:u=(t-a[0])/(m_-a[0]);return a[1].lerp(fern,u)+Vector((0,0,1.3*4*u*(1-u)*.6))
                u=(t-m_)/(b[0]-m_);return fern.lerp(b[1],u)+Vector((0,0,1.3*4*u*(1-u)*.6))
        u=(t-SL[-1][0])/.35;return P[-1][1].lerp(Vector((0,YB-15,2.4)),u)
    def sph(f_):
        t=f_/24;g=G();P=[tuple(bp(t-.008*k)) for k in range(9)];r_=min(1,max(.12,(P[0][1]-(YB-5.6))/5.));g.tube(P,[(.034*(1-k/9)+.002)*r_ for k in range(9)],'glow','#f4ff9a',8);old=SP.data;SP.data=g.mesh('spb');bpy.data.meshes.remove(old)
    HOOK.append(sph)
    def f(i,t):
        p=bp(t);key(BA,i,T(p.x,p.y,p.z,t*20))
        for o,a,b in Z_:e=1+.45*math.exp(-max(0,t-a)*8);key(o,i,T(0,-.15,1.78,math.pi/2,0,0,e) if a<=t<b else T(0,0,-90,s=.001))
        _,s_,sw=spieler(i,t);mund(A,i,t,trocken=False,lach=1.,ruf=.6*sw,off=1.05)
        tanz(B,i,t,(-2.7,YB+1.6,1.05),.3,t*2.4,1.,.16,0);mund(B,i,t,trocken=False,lach=1.,ruf=.6)
    runde(f);fahrt(lambda u:((-.8+.5*u,YB-5.6+.4*u,1.85),(1.05,YB+.8,2.2)),27)
def nacht():
    lib.NIGHT[0]=.85;w=himmel(hx('#04082a'),hx('#14246e'),hx('#5a4a9e'),.35,-2.62,(.62,.74,1.),.55,stren=.62,glow=(.4,.45,1.),cl=(.30,.30,.62),cl2=(.05,.06,.20),clouds=.50,stars=1.7,ge=.0);return w
if SHOT=='d4':    # Flutlicht fällt Mast für Mast aus, Nebel kriecht übers Netz, Cappy davor
    nacht();gelaende(huetten=False);PC=tennisplatz(2);TW=WO('T2','wartet');TE_=WO('T2','er.') if any(w['display'].lower()=='er.' for w in LI['T2']['words']) else TW+.4;A_=[.18,.42,.68,.94];OR=[1,3,0,2];flutlicht(PC,[[(0,1.),(A_[OR.index(q)],1.),(A_[OR.index(q)]+.05,.12),(A_[OR.index(q)]+.09,.9),(A_[OR.index(q)]+.14,0.),(9,0.)] for q in range(4)],4300);mond((1.5,TYM-150,34),17,1.6);J=cappy(dicht=1.2);YC=TYM+5.6;licht((-2.2,YC+3.4,3.2),230,(.55,.66,1.),.6);licht((1.5,YC-2.5,3.),110,(.75,.82,1.),.6);nebel(34,(-9,9,-14,1.0),(-.2,.9),3.2,.40,5,.7,.75);BL=[ob(tennisball(.10)) for _ in range(7)];BP=[(-1.7,-.9),(1.9,-.5),(2.6,-1.9),(-2.8,-2.2),(.9,1.0),(-3.6,-.3),(3.5,.6)];bpy.context.view_layer.update();[key(o,0,T(x,YC+y,grund(x,YC+y,BL)+.099,q*1.1,q*2.,q)) for q,(o,(x,y)) in enumerate(zip(BL,BP))]
    def f(i,t):z=S_(.9,1.3,t);cap(J,i,t,(.012*math.sin(t*46)*z,YC,1.05),math.pi-.55+.25*z,maul=.1,kopf=(-.10,0,-.35*math.sin(t*2.3)*(1-z)+.10),braue=.8,trau=.8,ohr=1.5*z,sq=.08*z);blatt(J,i,t,.4)
    runde(f);fahrt(lambda u:((1.0-.7*u,YC+4.6-1.1*u,2.35-.2*u),(.10,TYM-4,1.95)),27)
if SHOT=='d5':    # Señor Smash als Schattenriss vor dem Mond: Schritt aus dem Nebel, Schläger hoch, Augen blitzen, Schlag
    nacht();gelaende(huetten=False);PC=tennisplatz(2,schrift_=False);mond((4,TYM-150,40),36,1.7);X=smash();TS=WO('T3','smash')-.05;TJ=WO('T3','seit')-.05;TU=WO('T3','unge')-.42;SY=TYM-8.6;SK=2.05;licht((0,SY-6.,4.5),1500,(.60,.72,1.),1.6);licht((-6,TYM+2,5.),160,(.45,.55,1.),1.);nebel(40,(-11,11,-20,-7.2),(-.2,.9),3.0,.42,5,.8);BA=ob(nurmat(tennisball(.11),neon('#ff7a1a',12.)));BL=licht((0,0,0),0,(1.,.45,.12),.3);SPU=ob(bpy.data.meshes.new('sg'));SPU.visible_shadow=False;AB=licht((0,SY-.8,3.6),0,(1.,.85,.6),.4)
    def bp(t):
        w=t-TU
        if w<-.62:return Vector((0,0,-50))
        if w<0:q=(w+.62)/.62;return Vector((.62,SY-.55,2.4+3.2*4*q*(1-q)*.55+2.0*q))
        return Vector((.62,SY-.55,4.4))+Vector((-.45,17.5,-2.55))*min(w,1.3)**.9*1.12
    def sph(f_):
        t=f_/24;g=G();g.ell((0,0,-60),.01,'glow','#fff',5)
        if t>TU:P=[tuple(bp(max(TU,t-.014*k))) for k in range(13)];g.tube(P,[.12*(1-k/13)+.004 for k in range(13)],'glow','#ff8a2a',8)
        old=SPU.data;SPU.data=g.mesh('sg');bpy.data.meshes.remove(old)
    HOOK.append(sph);HOOK.append(funken((.62,SY-.6,4.4),60,3,'#ffb54a',1.4,TU,.5,2.,.04))
    def f(i,t):
        g_=S_(0,TS+.25,t);y=SY-5.2*(1-g_);dr=S_(TJ-.1,TJ+.35,t);hb=S_(TJ+.55,TU-.35,t);s=S_(TU-.10,TU+.03,t);d=S_(TU+.05,TU+.45,t);wg=(1-g_);lf=math.sin(t*6.5)
        R=(-.35-.55*dr-2.2*hb+.15*s+1.9*d,.35+.35*dr*(1-hb)+1.7*hb*(1-s),0,.30*(1-hb)+.10);Lh=(-.25-.0*dr-2.1*S_(TU-.75,TU-.4,t)*(1-s),.25+1.35*dr*(1-S_(TU-.8,TU-.6,t)),0,-.18)
        steh(X,i,t,(0,y,1.05),.30*(1-dr)*0+.14*math.sin(t*.8)*(1-hb),(.08*(1-hb)-.12*hb,0,.18*math.sin(t*1.1)*(1-hb)),-.10*hb+.26*s*(1-d),SK,0,Lh,R,(-.10-.38*wg*lf-.18*hb,.15+.35*wg),(.10+.38*wg*lf+.15*hb,.10+.35*wg));bl=S_(TS+.12,TS+.17,t)*(1-S_(TS+.42,TS+.75,t))+.85*S_(TJ+1.0,TJ+1.1,t)*(1-S_(TJ+1.5,TJ+1.7,t))+S_(TU-.32,TU-.26,t);smashlebt(X,i,t,min(1.15,bl))
        p=bp(t);key(BA,i,T(*p,s=1+.6*S_(TU,TU+.2,t)));key(BL,i,T(p.x,p.y,p.z+.2));BL.data.energy=(40 if t<TU else 900)*(p.z>0);BL.data.keyframe_insert('energy',frame=i);AB.data.energy=1500*math.exp(-max(0,t-TU)*9)*(t>=TU);AB.data.keyframe_insert('energy',frame=i)
    runde(f)
    def k(u):t=u*(n-1)/FPS;w=S_(0,TJ+.3,t);w2=S_(TJ+.2,TU-.3,t);b=.05*math.exp(-max(0,t-TU)*5)*(t>TU);e=Vector((-1.5,TYM-.4,1.75)).lerp(Vector((.35,TYM-1.6,1.55)),w).lerp(Vector((-.55,TYM-1.9,1.35)),w2);return (e.x+b*math.sin(t*61),e.y,e.z+b*math.cos(t*49)),(.12*0,SY,3.05-.15*w+.35*w2)
    fahrt(k,29)
if SHOT=='d6':    # Der glühende Ball ist durch den Zaun: Loch dampft, Cappy steht daneben
    nacht();gelaende();YC=TYM+14.6;J=cappy(dicht=1.35);zaunfeld(YC+1.05,(.95,1.35,.30));g=G();[g.tube([(.95+.30*math.cos(a)*(1+.05*math.sin(a*9)),YC+1.05,2.35+.30*math.sin(a)*(1+.05*math.sin(a*7))) for a in(k/40*math.tau for k in range(40))],.020,'glow','#ff6a1a',8,closed=True)];GL=ob(nurmat(g.mesh('glut'),neon('#ff4a08',9.)));LG=licht((.95,YC+.8,2.35),60,(1.,.40,.10),.2);licht((-1.7,YC-3.,3.2),95,(.62,.72,1.),.5);licht((1.8,YC-2.2,2.6),55,(1.,.80,.60),.5);nebel(14,(-6,6,12,19),(-.2,.3),2.0,.12,7,.5)
    rr=random.Random(3);g=G();[g.ell((rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(-.3,.3)),rr.uniform(.4,.65),'matte','#888',16) for _ in range(5)];me=nurmat(g.mesh('dampf'),feuermat());DA=[ob(me) for _ in range(16)];[setattr(o,'visible_shadow',False) for o in DA]
    def f(i,t):
        for q,o in enumerate(DA):w=((t+q*.11)%1.7)/1.7;key(o,i,T(.95+.18*math.sin(q*3+w*3),YC+1.0,2.45+1.5*w,q,q*2,w,.07+.26*w));o.color=(.42*min(1,w*7)*(1-w)**1.3,.10*(1-w)**5,0,1);o.keyframe_insert('color',frame=i)
        v=S_(.55,.85,t);cap(J,i,t,(-.10,YC,1.),.05,maul=spr('C4',t)*.8,kopf=(-.05,.12*v,.95*S_(.0,.18,t)*(1-v)-.05),braue=.9,trau=.5,ohr=1.6,blick=(.5*(1-v),0),blinz=t>.5);blatt(J,i,t,.7)
    runde(f);fahrt(lambda u:((.55-.35*u,YC-3.0+.35*u,1.95),(.30-.15*u,YC,1.80)),29)
if SHOT=='d7':    # Licht wieder an: niemand da, nur ein goldener Ball rollt aus
    nacht();gelaende(huetten=False);PC=tennisplatz(2);TL=.10;flutlicht(PC,[[(0,0.),(TL+.05*q,0.),(TL+.05*q+.03,.9),(TL+.05*q+.08,.15),(TL+.05*q+.12,1.),(9,1.)] for q in range(4)],4300);mond((9,TYM-150,38),13,1.6);BA=ob(tennisball(.15,True));nebel(18,(-9,9,-14,-4),(.0,.5),3.,.16,5,.6);licht((0,TYM+4,4.),40,(1.,.86,.6),.8)
    rk=racket('#17171c');key(rk,0,T(.6,TYM-6.2,1.10,math.pi/2,0,.8,2.))
    ZG=grund(.4,TYM+2.5,[BA] if BA.type=='MESH' else [])+.149;PK=[(-.10,Vector((1.05,TYM-6.0,2.55))),(.62,Vector((.62,TYM+1.35,ZG))),(1.02,Vector((.44,TYM+2.45,ZG))),(1.27,Vector((.36,TYM+2.95,ZG)))];HO=(1.05,.34,.09)
    def ball_(t):
        for (a,p),(b,q),h in zip(PK,PK[1:],HO):
            if t<b:u=(t-a)/(b-a);v=p.lerp(q,u);v.z+=4*h*u*(1-u);return v,0.
        w=t-PK[-1][0];s_=1.05*(1-math.exp(-w*1.7));return PK[-1][1]+Vector((-.20*s_,s_*.98,0)),s_
    def f(i,t):
        p,s_=ball_(t);key(BA,i,T(p.x,p.y,p.z,0,0,.2)@T(rx=-min(t,1.27)*9-s_/.15))
    runde(f);fahrt(lambda u:((.55-.35*u,TYM+6.6-.5*u,2.05-.65*u),(.05,TYM+.6*u,1.75-.35*u)),27)
