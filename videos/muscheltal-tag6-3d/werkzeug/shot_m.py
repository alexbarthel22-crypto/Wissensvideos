exec(open(HIER+'/vorspann6.py').read())
if SHOT=='m1':    # Spur 1: Cappy schnüffelt an leuchtenden Pfotenabdrücken entlang, direkt auf die Kamera zu
    CY=HY-3.4;PFOTEN.extend([((-1)**q*.24+.12*math.sin(q*.6),CY-1.0-q*.40,math.pi) for q in range(13)]);markt();stapfen(PFOTEN,'#8d6a40',1.);licht((-2.6,CY-3.6,1.5),90,(1.,.8,.55),.15);platzlicht(.8);J=cappy(dicht=1.1);muetzchen(J);LU=lupe(T(.165,-.50,.185,-.05,-.42,0,.74),J['head']);SP=licht((.6,CY-2.,2.2),60,(1.,.86,.55),.15)
    def f(i,t):
        y=CY-.85*t;s=math.sin(t*24);cap(J,i,t,(.10*math.sin(t*2),y,1.),.08*math.sin(t*2),kopf=(.52+.05*s,0,.20*math.sin(t*3.2)),braue=-.35,lid=.12,blick=(.3*math.sin(t*4),-.6),gang=t*7.5,amp=.36,maul=.05,neig=.05);blatt(J,i,t,.4,.52)
        key(SP,i,T(.2,y-1.6,2.6))
    runde(f);fahrt(lambda u:((-.80+.4*u,CY-3.9-1.8*u,1.72),(0,CY-1.1-1.7*u,1.52)),24)
def heim():
    nachthimmel();IN=insel();sandflaeche(IN,-9,9,HY-13,HY-.4,mulden=700,schritt=.036);meer();dorf(keep=lambda x,y:-84<y<-40 and abs(x)<56 and not(abs(x)<9 and y<HY+14));setattr(tierheim(FT,FI),"matrix_basis",T(0,HY+3.,.98,s=1.12));PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k)) for k,(x,y) in enumerate(((-6.6,.6),(6.9,.8),(-10.,3.),(10.4,2.5)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4);[ob(TT[q%3],T((-1)**q*rr.uniform(2.6,11),HY+rr.uniform(-.6,3),.985,0,0,q)) for q in range(110)]
    lichterkette((-6.6,HY+.6,6.4),(6.9,HY+.8,6.4),1.0,17,None,0,.12);lichterkette((-6.6,HY+.6,3.4),(-4.9,HY+.1,4.4),.25,7);lichterkette((4.9,HY+.1,4.4),(6.9,HY+.8,3.4),.25,7,k0=3);tannenbaum(4.2,HY-1.3,3.4);geschenke(((3.3,HY-2.1,.42),(4.3,HY-2.5,.36),(-3.9,HY-1.6,.5),(-3.3,HY-2.1,.34)));licht((-3.2,HY-6.5,4.4),620,(1.,.76,.48),1.1);licht((3.8,HY-6.,3.6),330,(.66,.68,1.),1.);licht((0,HY-1.5,4.4),260,(1.,.70,.4),.6)
SY=HY-2.6
if SHOT=='m2':    # der Schatten wird riesig: hinter Cappy sitzt der neue Riesenschnauzer
    heim();D=schnauzer();J=cappy(dicht=.9);muetzchen(J)
    def f(i,t):
        be=sum(math.exp(-((t-z)/.055)**2) for z in(1.62,1.84));sk=S_(.55,.85,t)*(1-S_(1.4,1.5,t))+S_(2.05,2.3,t);schn(D,i,t,(.35,SY+.3,1.),-.06,1.55,maul=.75*be+.30*S_(2.0,2.2,t),kopf=(.26-.30*be,.36*sk,-.30*S_(.15,.5,t)+.10*sk),lid=.06,braue=.8,blick=(-.35*S_(.1,.3,t)+.15*math.sin(t*2.4),-.25),wedel=.35+.65*S_(1.9,2.2,t),sq=-.05*be,neig=-.03*be,hechel=.8*S_(2.0,2.2,t));u=S_(.0,.75,t);w=S_(1.15,1.45,t);y=SY-4.3+1.5*u
        cap(J,i,t,(-.62,y,1.),math.pi-.15,kopf=(.50*(1-w)-.62*w,0,0),braue=.6*w,gang=t*8 if u<1 else None,amp=.4,sq=.06*math.exp(-((t-1.45)*9)**2),blinz=False);blatt(J,i,t,.4+w,.52)
    runde(f);fahrt(lambda u:((.9-.7*u,SY-7.3+.5*u,1.55+.3*u),(0,SY-.6,1.85+1.0*S_(.30,.68,u))),23.5)
if SHOT=='m3':    # Mund auf … Socke
    heim();D=schnauzer();J=cappy(dicht=1.);muetzchen(J);SO=ob(socke());TA=WO('C2','auf')+.12;TI_=WO('C2','iiih');TS=WO('C2','socke');TU=WO('S1b','unsch');TE_=WO('S1b','eklig')+.05;DX,CX=.74,-.98;aD,aC=-.62,.70;dr=[]
    for q in range(3):g=G();g.tube([(0,0,0),(.004,0,-.12),(0,0,-.26-.06*q)],[.010,.007,.014],'shell','#fff',8);dr.append(ob(nurmat(g.mesh('sabber'),wassermat())))
    def f(i,t):
        au=S_(TA,TA+.22,t);vo=S_(TA-.26,TA-.04,t)*(1-S_(TA,TA+.15,t));w=t>TU;dr_=S_(TA+.10,TA+.45,t);ng=S_(TS+.10,TS+.40,t);sm2=S_(TU,TU+.28,t);sc=S_(TE_,TE_+.10,t)*(1-S_(TE_+.62,TE_+.80,t));schn(D,i,t,(DX,SY,1.),aD,1.12,maul=.92*au-.12*vo-.50*sm2,kopf=(.12+.10*vo-.10*au+.05*ng-.06*sm2+.10*sc,-.30*ng*(1-sm2)+.24*sm2*(1-sc),.20*(1-au)-.12-.06*ng),lid=.05+.13*sm2+.6*sc,braue=.9,blick=((-.75*(1-au)*(1 if t<.25 else .4)-.25*au),-.15+.35*sm2),wedel=.15+.35*ng+.55*sm2,hechel=.9*S_(TA+.5,TA+.8,t)*(1-.6*sm2),pfote=S_(TU+.02,TU+.26,t)*(1-S_(TE_-.12,TE_+.05,t)),schuettel=sc,neig=.02*au)
        ek=S_(TI_-.08,TI_+.12,t)*(1-S_(TS+.6,TS+.95,t));rd=redemaul(t) if redezeit('C2',t) else 0;st=S_(TU,TU+.3,t)
        cap(J,i,t,(CX-.10*ek,SY-1.35-.10*ek,1.),aC,maul=max(rd,.95*ek*(t<TS)),kopf=(-.34+.0*ek-.05*st,.20*ek,.10*st),braue=-1.+1.5*ek-.0*st,trau=.9*ek,lid=.18+.62*ek*(t<TS-.05)+.30*st,blick=(.25,.35),neig=-.05*ek,ohr=ek*2,blinz=False);blatt(J,i,t,.2+ek,.52)
        bpy.context.view_layer.update()
        h=0;M=D['root'].matrix_basis@D['body'].matrix_basis@D['head'].matrix_basis;P=M@Vector((.0,-.505,-.12-.03*dr_));key(SO,i,Matrix.Translation(P)@T(0,0,0,.18*math.sin(t*5)*math.exp(-max(0,t-TA)*1.),.10*math.sin(t*4)+.9*sc*math.sin(t*math.tau*5.2-1.2),aD,max(.001,1.05*dr_)))
        for q,o in enumerate(dr):P2=M@Vector(((q-1)*.09,-.47,-.17));key(o,i,Matrix.Translation(P2)@T(0,0,0,0,.10*math.sin(t*6+q),0,(1,1,max(.001,dr_*(1+.25*math.sin(t*3+q))))))
    runde(f);tropfen((DX-.35,SY-.75,2.45),TE_+.05,46,3.2,5,.020,(-.75,-.65,.25))
    def k(u):
        t=u*(n-1)/FPS;s=S_(TI_-.1,TI_+.1,t);b=S_(TU-.1,TU+.25,t);A=Vector((-.15,SY-6.1,2.15));B=Vector((-.10,SY-5.8,2.05));E=Vector((.20,SY-4.9,2.45));Z=Vector((-.15,SY-.6,2.15));return A.lerp(B,s).lerp(E,b),Z.lerp(Vector((.45,SY-.5,2.42)),b)
    fahrt(k,30)

if SHOT=='mz':   # nur Probe: Schnauzer-Kopf nah
    nachthimmel();insel();D=schnauzer();licht((-3.2,HY-6.5,4.4),620,(1.,.76,.48),1.1);licht((2.8,HY-6.,3.6),330,(.66,.68,1.),1.)
    def f(i,t):schn(D,i,t,(0,HY-2.6,1.),-.45,1.12,maul=.5*(i>=20),kopf=(.05,.15*(i>=20),0),braue=.9,hechel=1.*(i>=20))
    runde(f);fahrt(lambda u:((.3,HY-6.4,2.7),(0,HY-2.9,2.75)),42)
