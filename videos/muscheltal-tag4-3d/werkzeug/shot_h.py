# Hook in einer Szene, tau = Filmzeit der Handlung. h1 Anflug, h2 eingefrorene Zeit (Kamera fährt herum), h3 Einschlag, h4 Döner auf dem Dach
exec(open(HIER+'/gemein4.py').read());KOKOS[0]=True;EXPO=.42
HY=-103.5;TF=2.90;TI=3.32;TAU={'h1':lambda t:t,'h2':lambda t:TF+.035*t,'h3':lambda t:TF+.24+t,'h4':lambda t:8.+t}[SHOT];tau=lambda i:TAU(i/FPS)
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
# Döner: Flugbahn von hinten oben, bleibt knapp über dem Dach stehen, kracht drauf, federt nach
ZD=1+4.05*1.18*.86+2.62;P0=Vector((5.4,HY+15.5,20.5));PF=Vector((.25,HY+.7,ZD+1.55))
def dpos(t):
    if t<TF+.24:u=(t/TF);u=min(1.2,u);return P0.lerp(PF,u**.92 if u>0 else 0)
    if t<TI:u=(t-TF-.24)/(TI-TF-.24);return dpos(TF+.2399).lerp(Vector((0,HY,ZD)),u)
    w=t-TI;return Vector((0,HY,ZD+.55*abs(math.sin(w*6.2))*math.exp(-w*3.4)-.10*sm(0,.15,w)))
DO=doener_riesig(FT);FL=_e();schweif(FL,FPS,n,tau);DL=licht((0,0,0),900,(1.,.55,.2),1.2)
for i in range(-1,n+1):
    t=tau(i);p=dpos(t);fl=1-sm(TI-.05,TI+.12,t);ro=1-sm(TF+.24,TI,t);w=max(0,t-TI);q=.20*math.exp(-w*5)*math.cos(w*19)*(t>=TI);sw=.10*math.exp(-w*2.5)*math.sin(w*7)*(t>=TI)
    key(DO,i,Matrix.Translation(p)@T(0,0,0,.62*ro+.16*(1-ro),(.30+.12*math.sin(t*3))*ro+sw+.05,(.55*(1-min(1,t/TF))+.12)*ro,(1.12*(1+q*.5),1.12*(1+q*.5),1.12*(1-q))))
    d=(P0-PF).normalized();key(FL,i,Matrix.Translation(p+d*.6)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@T(s=max(.001,1.5*fl)));DL.location=p+Vector((0,-3.,.6));DL.keyframe_insert('location',frame=i);DL.data.energy=200+1100*fl;DL.data.keyframe_insert('energy',frame=i)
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
# Georg
GE=human(None,'#f3c4a0','#6b3518','#2f8fe0','#f2e6cf',wer='m1')
def ge(i,t_):
    t=tau(i)
    if SHOT in('h1','h2') or t<TI+.35:
        u=min(t,TF+.45);y=HY-5.0-.80*u;x=.42-.20*math.sin(u*2.4);j=sm(TF-.55,TF,u);hop=.95*math.sin(math.pi*min(1,j*.5))*(1 if u>TF-.55 else 0)
        panik(GE,i,min(t,TF)+max(0,t-TF)*.5,(x,y,1),.10*math.sin(u*3),0.,12.5,kopf=.0,hop=hop,lean=-.20-.45*j)
        if j>0:key(GE['legL'],i,T(-.09,0,.62,zw(1.05*math.sin(min(t,TF)*12.5),1.15,j)));key(GE['legR'],i,T(.09,0,.62,zw(-1.05*math.sin(min(t,TF)*12.5),-1.25,j)));key(GE['armL'],i,T(-.185,0,1.05,-2.75,0,-.55*j-.2));key(GE['armR'],i,T(.185,0,1.05,-2.45,0,.65*j+.2));key(GE['head'],i,T(0,0,1.2,zw(-.16,-.62,j)*1.,.10*j,.10*j))
        mimik(GE['F'],i,t,dict(ruf=1.,oh=.55,auf=.45,lach=0.),1.,1.05,(.03*math.sin(t*9),.02),.04)
    elif SHOT=='h3':
        w=t-TI-.35;s=sm(0,.5,w);u=sm(1.35,1.9,w)      # rutscht auf dem Bauch, rappelt sich auf und dreht sich um
        y=HY-7.55-.8*s;key(GE['root'],i,T(.45,y,1+.16*(1-u),0,0,zw(0,2.75,u)));key(GE['body'],i,T(0,0,.0+.16*(1-u),1.42*(1-u),0,0));key(GE['legL'],i,T(-.09,-.45*(1-u),.62-.30*(1-u),-1.42*(1-u)+.1*math.sin(w*9)*(1-u)));key(GE['legR'],i,T(.09,-.45*(1-u),.62-.30*(1-u),-1.42*(1-u)-.1*math.sin(w*9)*(1-u)))
        key(GE['armL'],i,T(-.185,0,1.05,-2.9*(1-u)-2.3*u,0,-.3));key(GE['armR'],i,T(.185,0,1.05,-2.9*(1-u)-2.4*u,0,.3));key(GE['head'],i,T(0,0,1.2,-1.05*(1-u)-.35*u));mimik(GE['F'],i,t,dict(oh=.9,auf=.3),1.,1.,(0,.05),.03)
    else:
        t=i/FPS;jubel(GE,i,t,(.35,HY-6.7,1),.05,0.,.20,5.2,m=GE)
runde(ge)
# Nachbarn: rennen weg, danach jubeln sie
NB=[]
for k,(x,y,vx,vy,p) in enumerate(((-3.6,HY-2.2,-1.3,-1.6,1),(3.9,HY-1.6,1.3,-1.7,2),(-5.6,HY-3.6,-1.8,-.9,4),(5.8,HY-3.2,1.9,-.9,6),(-2.3,HY+4.5,-1.5,-.4,3),(2.6,HY+4.8,1.6,.3,8))):
    J=human(None,*PAL[p],long=k%2==0,hat=k in(1,2,5));NB.append(J)
    def nb(i,t_,J=J,k=k,x=x,y=y,vx=vx,vy=vy):
        t=tau(i)
        if SHOT!='h4':
            u=min(t,TI+.2)*.8;panik(J,i,t if t<TI+.3 else TI+.3,(x+vx*u,y+vy*u,1),math.atan2(vx,-vy),k,11.5,lean=-.14);mimik(J['F'],i,t,dict(ruf=1.,oh=.4,auf=.4,lach=0.),1.,1.,(0,.05),.03)
        else:a=(-3.75,1.75,3.05,-4.6,3.9,2.45)[k];b=(-4.9,-3.4,-4.3,-3.3,-3.4,-5.6)[k];jubel(J,i,i/FPS,(a,HY+b,1),-.10*a,k,.22,4.7,m=J)
    runde(nb)
hk_=lambda f:setattr(sc.cycles,'transparent_max_bounces',14);HOOK.append(hk_)
if SHOT=='h4':HOOK.append(konfetti((0,HY,3),(16,12,10),340,8,1.3))
if SHOT=='h1':
    def kam(u):
        t=u*(n-1)/FPS;e=Vector((.30-.25*u,HY-8.3-.72*t,1.75-.35*u));return e+beben(t,[2.2],.03,2)+Vector((.03*math.sin(t*31),0,.03*math.sin(t*37)))*(.4+u),(.15,HY,zw(6.9,5.3,u))
    fahrt(kam,22)
if SHOT=='h2':
    fahrt(lambda u:(catm([(.05,HY-10.3,1.40),(3.3,HY-12.9,1.7),(9.2,HY-9.6,3.0),(11.2,HY-3.0,5.6),(9.0,HY-6.5,5.6),(4.0,HY-11.2,2.6),(.55,HY-10.6,1.7)],sm(0,1,u)*.6+.4*u),catm([(.15,HY,5.3),(.25,HY-4.3,4.5),(.1,HY-2.9,4.8),(0,HY-.7,5.6),(.1,HY-1.4,5.5),(.3,HY-4.,4.6),(.25,HY-3.,4.6)],sm(0,1,u)*.6+.4*u)),24)
if SHOT=='h3':
    def kam(u):
        t=u*(n-1)/FPS;b=beben(TAU(t),[TI],.34,5);return Vector(catm([(.9,HY-13.2,2.1),(.6,HY-13.6,2.3),(.2,HY-13.0,2.6),(-.4,HY-12.4,3.2)],u))+b,Vector((0,HY,zw(5.6,4.7,sm(0,.4,u))))+b*.6
    fahrt(kam,22)
if SHOT=='h4':fahrt(lambda u:(catm([(5.2,HY-7.4,9.2),(2.2,HY-9.6,7.0),(-.6,HY-12.4,3.3)],sm(0,1,u)),catm([(0,HY,6.9),(0,HY,6.3),(.0,HY,4.7)],sm(0,1,u))),24)
