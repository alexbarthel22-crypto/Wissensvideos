# Hook, tau = Filmzeit der Handlung. h1 Georg sprintet, Döner stürzt vom Himmel; h3 Einschlag, Druckwelle wirft Georg um; h4 Döner auf dem Dach
exec(open(HIER+'/gemein4.py').read());KOKOS[0]=True;EXPO=.42
HY=-103.5;TI=1.80;TS=1.62;TAU={'h1':lambda t:t,'h3':lambda t:TS+t,'h4':lambda t:8.+t}[SHOT];exec(open(HIER+'/gelenk4.py').read());tau=lambda i:TAU(i/FPS)
abend();insel();meer();kplatz();HT=[kokoshuette(k,True) for k in(1,2,3)];HG=[kokoshuette(k) for k in(4,5)];dorf(keep=lambda x,y:-100<y<-40 and abs(x)<60 and abs(x)>6,H=HG);strand((-2.4,-.75),14,6,lambda x,y:abs(x)<13)
Wa,Da=ob(HT[0][0]),ob(HT[0][1])
def hs(i):
    t=tau(i)-TI;q=.30*math.exp(-t*4.5)*math.cos(t*17) if t>=0 else 0;d=.10*sm(0,.12,t);return 1+q*.55+d*.4,1-q-d
for i in range(-1,n+1):a,b=hs(i);key(Wa,i,T(0,HY,1,0,0,0,(1.18*a,1.18*a,1.18*b)));t=tau(i)-TI;key(Da,i,T(0,HY,1-.25*sm(0,.1,t),0,0,0,(1.18*(1+.30*sm(0,.12,t)),)*2+(1.18*(1-.30*sm(0,.12,t)),)))
for x,y,k in((-8.2,HY+1.5,1),(8.2,HY+1.8,2)):ob(HT[k][0],T(x,y,1));ob(HT[k][1],T(x,y,1))
stelle('@georg.traden1',-2.35,HY-3.3,.22,FI,s=.95,w=3.3);stelle('@emma.otw2',-8.8,HY-2.2,.3,FI,s=1.1);stelle('@okyvrse',8.8,HY-1.9,-.3,FI,s=1.1)
PX_=[palm(7,k,True) for k in(1,2)];[ob(PX_[k%2],T(x,y,1,0,0,k,.9)) for k,(x,y) in enumerate(((-5.2,HY+3.4),(5.4,HY+3.6)))]
l=lantern();[(ob(l,T(x,y,1)),licht((x,y-.3,3.9),70,(1.,.62,.28),.25)) for x,y in((-4.6,HY-5.2),(4.6,HY-5.2),(-4.6,HY-1.),(4.6,HY-1.))]
girlande((-4.6,HY-5.2,4.7),(4.6,HY-5.2,4.7),.35,16) if SHOT=='h4' else None
TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(2.6,8),HY-rr.uniform(1.8,7.5),.99,0,0,q)) for q in range(46)]
# Döner: echte Wurfparabel (Schwerkraft), taumelt, zieht Rauch, Funken und Salat hinter sich her
ZD=1+4.05*1.18*.86+2.62;VE=Vector((-5.6,-7.5,-11.0))
def dpos(t):
    if t<TI:q=TI-t;return Vector((0,HY,ZD))-VE*q-Vector((0,0,.5*q*q))
    w=t-TI;return Vector((0,HY,ZD+.42*abs(math.sin(w*7.5))*math.exp(-w*4.2)-.12*sm(0,.10,w)))
DO=doener_riesig(FT);FL=_e();DL=licht((0,0,0),900,(1.,.55,.2),1.2)
for i in range(-1,n+1):
    t=tau(i);p=dpos(t);q=max(0,TI-t);fl=1-sm(TI-.03,TI+.10,t);w=max(0,t-TI);z=.22*math.exp(-w*6)*math.cos(w*21)*(t>=TI);sw=.09*math.exp(-w*2.6)*math.sin(w*8)*(t>=TI)
    key(DO,i,Matrix.Translation(p)@T(0,0,-1.9)@T(0,0,0,1.5*q+.06*math.sin(q*9),-2.0*q+.10*math.sin(q*7)*min(1,q*3)+sw+.05,1.2*q)@T(0,0,1.9,0,0,0,(1.12*(1+z*.5),1.12*(1+z*.5),1.12*(1-z))))
    d=(dpos(t-.04)-dpos(t+.0)).normalized() if t<TI else -VE.normalized();key(FL,i,Matrix.Translation(p-Vector((0,0,1.9))+d*.4)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@T(s=max(.001,1.*fl)));DL.location=p+Vector((0,-3.,.2));DL.keyframe_insert('location',frame=i);DL.data.energy=120+900*fl;DL.data.keyframe_insert('energy',frame=i)
spur(dpos,TI,tau,n,FPS,86,.038);feuerball(dpos,TI,tau,n,FPS)
SR=salatregen((0,HY,ZD+.1),130,TI,5);runde(lambda i,t:SR(i,tau(i)))
# Palmblätter und Staub beim Einschlag
g=G();g.tube([(-.5,0,0),(0,0,.10),(.5,0,0)],.03,'leaf','#8fae48',5);[g.add([(x,0,.1-.3*x*x),(x+.1,0,.1-.3*x*x),(x+.25,s*.32,-.02)],[(0,1,2)],'leaf','#4fa83a') for x in[-.5+q*.09 for q in range(11)] for s in(-1,1)];BL=g.mesh('blatt');rb=random.Random(8);BB=[(ob(BL),rb.random()*6.28,rb.uniform(2,5),rb.uniform(3,7),rb.uniform(2,6)) for _ in range(26)]
def bl(i,t):
    t=tau(i)-TI
    for o,a,h,v,w in BB:
        if t<0:key(o,i,T(0,0,-50));continue
        tt=min(t,1.6+v*.12);z=4.6+v*tt*math.exp(-tt*.9)-1.9*tt*tt*.62;z=max(1.06,z);k=h*(1-math.exp(-1.6*tt));key(o,i,T(k*math.cos(a)*1.3,HY+k*math.sin(a),z,.5*math.sin(tt*w) if z>1.1 else 0,.4*math.cos(tt*w) if z>1.1 else 0,a+tt*2))
runde(bl)
m_,n4,b4,o4=newmat('dunst');lw=n4.n('ShaderNodeLayerWeight',i={0:.5}).outputs[1];n4.set(b4,'Base Color',(.80,.60,.40,1));n4.set(b4,'Roughness',1.);n4.set(b4,'Specular IOR Level',0.);n4.set(b4,'Alpha',n4.math('MULTIPLY',n4.math('MULTIPLY',n4.ss(lw,.95,.15),n4.ss(n4.noise(n4.n('ShaderNodeTexCoord').outputs['Object'],2.6,4),.25,.6)),.62))
g=G();rq=random.Random(5);[g.ell((rq.uniform(-.35,.35),rq.uniform(-.35,.35),rq.uniform(-.2,.3)),rq.uniform(.3,.5),'matte','#ead9b4',14) for _ in range(5)];SB=g.mesh('staub');SB.materials.clear();SB.materials.append(m_);SB.polygons.foreach_set('material_index',[0]*len(SB.polygons));rs=random.Random(2);ST=[(ob(SB),q/34*math.tau,rs.uniform(1.6,4.2),rs.uniform(.6,1.5),rs.random()) for q in range(34)]
def stb(i,t):
    t=tau(i)-TI-.02
    for o,a,r1,s0,e in ST:
        if not 0<=t<1.3:key(o,i,T(0,0,-50));continue
        u=t/1.3;k=2.3+r1*(1-math.exp(-4*u));key(o,i,T(k*math.cos(a),HY+k*math.sin(a),1.2+(.6+2.2*e)*u,q_:=a,a,0,max(.01,s0*(.35+1.3*u)*(1-u)**.9)))
runde(stb)
# Georg: sprintet um sein Leben, die Druckwelle hebt ihn von den Füßen, Landung auf den Händen, Rolle, sitzt da und starrt aufs Dach
GE=human(None,'#f3c4a0','#6b3518','#2f8fe0','#f2e6cf',wer='m1');beuge(GE);TG=tafel(GE,'georg.traden1',FI);TG.parent=None
ANG=dict(ruf=.42,oh=.30,angst=1.,lach=0.,braue=0.)
Y0=HY-4.2;VR=2.75;TA_=TI+.10;YA=Y0-VR*TA_;TF_=.50;VX=5.1;ZH=.66;VZ=2.35;YL=YA-VX*TF_;TR=.62
def schau(i,M,ang=0.):key(TG,i,T(M.x,M.y,M.z,0,0,ang))
def ge(i,t_):
    t=tau(i)
    if SHOT=='h4':t=i/FPS;jubel(GE,i,t,(1.25,HY-6.3,1),.05,0.,.20,5.2,m=GE);[key(GE['k_'+q][0],i,T(GE['k_'+q][1],0,GE['k_'+q][2],0)) for q in('legL','legR','armL','armR')];schau(i,Vector((1.25,HY-6.3,3.0+.20*abs(math.sin(t*5.2)))));return
    if t<TA_:       # Sprint; kurzer Blick über die Schulter
        y=Y0-VR*t;um=sm(.35,.55,t)*(1-sm(.95,1.15,t));sprint(GE,i,t*10.2+.6,(.55-.22*t,y,1),.04*math.sin(t*3),blick=(-.10*um,0,.95*um))
        mimik(GE['F'],i,1.,ANG,1.,1.1,(-.16*um+.03*math.sin(t*23),.03),0.);schau(i,Vector((.55-.22*t,y,3.02+.05*abs(math.sin(t*10.2+1.1)))));return
    w=t-TA_;x=.55-.22*TA_
    if w<TF_:       # Flug: Schwerkraft, Körper kippt nach vorn, Arme schützend voraus, Beine schleudern hoch
        u=w/TF_;p=Vector((x,YA-VX*w,1+ZH+VZ*w-4.9*w*w+.02));an_=.24+1.75*sm(0,1,u);hk=0.;A=(-.4-2.2*sm(0,.45,u),.75-.4*u);L1=(-.9+1.45*u,.5+.9*math.sin(u*3.1));L2=(.7-.25*u,1.1-.5*u)
    elif w<TF_+TR:  # Rolle über die Schulter, Tempo nimmt ab
        u=(w-TF_)/TR;e=1-(1-u)**1.7;zb=1+.30+.10*math.sin(e*math.pi)*1.2;p=Vector((x-.18*e,YL-1.75*e,zw(1+ZH+VZ*TF_-4.9*TF_*TF_+.02,zb,sm(0,.22,u))));an_=1.99+(2*math.pi-1.99-.22)*e;hk=sm(0,.25,u)*(1-sm(.72,1,u));A=(-2.6+1.7*sm(0,.4,u),.35+1.3*hk);L1=(.55-2.0*sm(0,.35,u),1.4*hk+.5);L2=(.45-1.8*sm(0,.4,u),1.6*hk+.5)
    else:           # sitzt, stützt sich hinten ab, atmet schwer, dreht den Kopf zum Dach
        s_=w-TF_-TR;p=Vector((x-.18,YL-1.75-.10*(1-math.exp(-s_*6)),1+.18+.02*math.sin(s_*13)));an_=2*math.pi-.22;hk=0.;A=(.62,.12);L1=(-1.32,.62+.03*math.sin(s_*13));L2=(-1.45,.95)
    s_=max(0,w-TF_-TR);M=Matrix.Translation(p)@T(0,0,0,an_*1.,.0,.16*sm(0,1,w/(TF_+TR)))
    k=sm(.05,.35,s_);wurf(GE,i,M,hk,None);glied(GE,i,'armL',A[0],A[1],0,-.35);glied(GE,i,'armR',A[0]*.96,A[1],0,.35);glied(GE,i,'legL',L1[0],L1[1],0,-.10);glied(GE,i,'legR',L2[0],L2[1],0,.10)
    if s_>0:key(GE['head'],i,T(0,0,1.2,.06-.22*k,0,1.05*k))
    mimik(GE['F'],i,1.,ANG if s_<=0 else dict(oh=.75,angst=.9*(1-k)+.45,lach=0.),1.,1.1,(-.18*k,.05*k),0.);h=M@Vector((0,0,.95));schau(i,Vector((p.x,p.y+.0,max(h.z+.42,p.z+.95) if w<TF_+TR else zw(p.z+1.35,p.z+1.42,k))))
runde(ge)
# Nachbarn: rennen weg, danach jubeln sie
NB=[]
for k,(x,y,vx,vy,p) in enumerate(((-3.6,HY-2.2,-1.3,-1.6,1),(3.9,HY-1.6,1.3,-1.7,2),(-5.6,HY-3.6,-1.8,-.9,4),(5.8,HY-3.2,1.9,-.9,6),(-2.3,HY+4.5,-1.5,-.4,3),(2.6,HY+4.8,1.6,.3,8))):
    J=human(None,*PAL[p],long=k%2==0,hat=k in(1,2,5));NB.append(J);tafel(J,('emma.otw2','okyvrse','sofie9668','melanie.goller','leon.zeta1','mick06976')[k],FI)
    def nb(i,t_,J=J,k=k,x=x,y=y,vx=vx,vy=vy):
        t=tau(i)
        if SHOT!='h4':
            u=min(t,TI+.2)*.8;panik(J,i,t if t<TI+.3 else TI+.3,(x+vx*u,y+vy*u,1),math.atan2(vx,-vy),k,11.5,lean=-.14);mimik(J['F'],i,t,dict(ruf=.42,oh=.30,angst=1.,lach=0.),1.,1.1,(0,.05),0.)
        else:a=(-3.75,1.75,3.05,-4.6,3.9,2.45)[k];b=(-4.9,-3.4,-4.3,-3.3,-3.4,-5.6)[k];jubel(J,i,i/FPS,(a,HY+b,1),-.10*a,k,.22,4.7,m=J)
    runde(nb)
hk_=lambda f:setattr(sc.cycles,'transparent_max_bounces',14);HOOK.append(hk_)
if SHOT=='h4':HOOK.append(konfetti((0,HY,3),(16,12,10),340,8,1.3))
if SHOT=='h1':
    def kam(u):     # Kamera rennt rückwärts vor Georg her
        t=u*(n-1)/FPS;y=Y0-VR*t;return Vector((.05+.35*u,y-3.15-.25*u,1.30+.10*u))+Vector((.035*math.sin(t*19),0,.045*math.sin(t*20.4)))*(.6+u)+beben(t,[TI],.2,5),Vector((.15,y+3.,zw(4.35,4.15,u)))
    fahrt(kam,19)
if SHOT=='h3':
    def kam(u):
        t=u*(n-1)/FPS;w=TS+t-TI;b=beben(TS+t,[TI],.42,4.5);return Vector((zw(.9,.75,sm(0,1,u)),HY-15.4-2.2*sm(0,.45,u),zw(1.35,1.7,u)))+b,Vector((zw(.15,.10,u),HY-6.,zw(3.8,2.9,sm(.05,.6,u))))+b*.6
    fahrt(kam,24)
if SHOT=='h4':fahrt(lambda u:(catm([(4.4,HY-12.2,7.2),(2.6,HY-13.6,5.0),(.9,HY-14.6,3.1)],sm(0,1,u)),catm([(.2,HY,5.9),(.3,HY,5.2),(.35,HY,4.5)],sm(0,1,u))),24)
