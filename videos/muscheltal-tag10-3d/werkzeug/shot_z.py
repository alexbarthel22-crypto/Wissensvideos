exec(open(HIER+'/vorspann8.py').read())
# Alle zehn hängen am Seil: z1 einer nach dem anderen, z2 alle auf einmal, d1 Cappy ächzt, f1 Absturz
luft(30);KL=13.4 if SHOT!='f1' else 2.6;P=LUFT+Vector((0,0,6));L_,LAT,ZR=grosslaterne('#ff9a1f',1.12,.9,KL);J=cappy(dicht=1.5);KET=_e();O=[];ANK={};TZ=[]
PL=licht((P.x,P.y-.5,P.z+GRZ+1.),130,(1.,.72,.36),.4)
if SHOT!='f1':[licht((P.x+sx,P.y-4.2,P.z-zz),210,c,1.) for sx,zz,c in((-1.6,-1.6,(1.,.88,.76)),(1.8,3.,(.86,.88,1.)),(-1.8,7.,(1.,.88,.76)),(1.8,11.,(.86,.88,1.)))]
def platz_(q):return (0,0,-1.45-1.17*q),(-1 if q%2==0 else 1)
WER10=VERMISST if SHOT!='d1' else VERMISST[:4]
for q,nm in enumerate(WER10):
    Z=bewohner(nm,False);Z['root'].parent=KET;g_,s=platz_(q);sch=namenszug(nm,.95 if SHOT=='z2' else .62);sch.parent=KET;O.append((Z,g_,s,sch,q))
if SHOT=='z1':ANK={q:x for q,x in enumerate((.02,.22,WO('Z1','du')-.02,WO('Z1','du')+.17,WO('Z1','auch')+.08,WO('Z1','und')-.05,WO('Z1','und')+.12,WO('Z1','und')+.28,WO('Z1','und')+.44,WO('Z1','und')+.60))}
def kette(i,t,W,zap=1.):
    key(KET,i,W);key(L_,i,W)
    for Z,g_,s,sch,q in O:
        w=t-ANK.get(q,-9)
        if w<0:   # springt von der Seite ans Seil
            u=min(1,-w/.30);G_=(g_[0]+s*4.2*u,g_[1]-1.6*u,g_[2]-2.4*u*u+.6*u);haeng(Z,i,t,G_ if u<1 else (s*30,0,-20),s,q*1.3,1.4);key(sch,i,T(0,0,-90,s=.001));continue
        st=math.exp(-w*5);haeng(Z,i,t,(g_[0],g_[1],g_[2]-.10*st*math.sin(w*24)),s,q*1.3,zap*(1+.8*st),aus=.28*st*math.cos(w*11));plopp(sch,i,t,ANK.get(q,-9)+.06,T(s*(1.75 if SHOT=='z2' else 1.28),-.42,g_[2]-.02-(.0),0,0,0))
if SHOT in('z1','z2'):
    def f(i,t):
        r=sum(math.exp(-(t-x)*8)*math.sin((t-x)*30) for x in ANK.values() if t>x) if ANK else 0;W=T(P.x,P.y,P.z-.10*r+.10*math.sin(t*2))@T(0,0,GRZ+2)@T(0,0,0,0,.030*math.sin(t*2.4)+.02*r,0)@T(0,0,-GRZ-2);kette(i,t,W)
        ze=SHOT=='z2';haengcap(J,i,t,W,strampel=.9,maul=max(spr('Z1',t),.4),kopf=(-.02,.08*math.sin(t*5),.35*math.sin(t*6)),braue=1.,trau=.5,ohr=1.8,blinz=False,blick=(0,-.7));blatt(J,i,t,1.)
    runde(f)
    if SHOT=='z1':
        def k(u):t=u*(n-1)/FPS;z=S_(.30,WO('Z1','und')+.75,t);zz=1.3-10.0*z;return (.35*math.sin(t*1.5),P.y-7.0,P.z+zz+.5),(0,P.y,P.z+zz-.1)
        fahrt(k,25)
    else:fahrt(lambda u:(lambda z:((.0,P.y-8.-8.2*z,P.z-7.6+3.8*z),(0,P.y,P.z-8.0+3.2*z)))(S_(-.05,.42,u)),25)
if SHOT=='d1':   # ächzen, der Döner sitzt auf Cappys Kopf
    TD=WO('D1','döner');TG=WO('D1','gegessen');dd=doener_riesig();DE=_e(None,None)
    [x.__setattr__('parent',DE) for x in ([dd] if not isinstance(dd,(tuple,list)) else dd) if x is not None and hasattr(x,'parent') and x.parent is None];TK=(n/FPS)-.42
    def f(i,t):
        sag=.10*math.sin(t*2)+.05*math.sin(t*26)*S_(TK-.6,TK,t);W=T(P.x,P.y,P.z+sag)@T(0,0,GRZ+2)@T(0,0,0,0,.035*math.sin(t*2.2),0)@T(0,0,-GRZ-2);kette(i,t,W,.7);pr=1-S_(TD-.2,TD,t);sch=S_(TG+.15,TG+.40,t)
        haengcap(J,i,t,W,strampel=.35,maul=max(spr('D1',t),.12),kopf=(.10-.25*sch,.07*math.sin(t*2.2),.30*math.sin(t*1.9)*(1-sch)),lid=.45*pr,braue=-.35*pr+.9*sch,trau=.4+.4*sch,ohr=.4+1.2*sch,blinz=False,blick=(0,1.*sch));key(J['mand'],i,T(0,0,-90,s=.001));key(DE,i,T(0,.10,.70,.12,.10*math.sin(t*3),.12,.150));DE.parent=J['head']
        fl=1 if t<TK-.5 else (.25+.75*(int(t*18)%2));[(x.__setattr__('color',(k_,)*3+(1,)),x.keyframe_insert('color',frame=i)) for x,k_ in((LATP[LAT.name][0],.35+.65*fl if t<TK else .10),)];PL.data.energy=130*fl if t<TK else 6;PL.data.keyframe_insert('energy',frame=i)
    runde(f);fahrt(lambda u:(lambda t,b:((-.35+.7*u,P.y-6.0+1.3*S_(TD-.3,TD+.1,t),P.z+1.0+.62*S_(TD-.3,TD+.1,t)+b*math.sin(t*50)),(0,P.y,P.z+.75+.72*S_(TD-.3,TD+.1,t))))(u*(n-1)/FPS,.02*S_(TK-.5,TK,u*(n-1)/FPS)),25)
if SHOT=='f1':   # Absturz: alle purzeln, die Insel kommt näher
    rr=random.Random(6);BZ=[(rr.uniform(-1,1),rr.uniform(.4,1.6)*(-1)**q,rr.uniform(-.6,.6)) for q in range(10)];OR=[(-1.75,-.3,2.9),(1.8,0,2.6),(-1.95,.6,.9),(1.95,.4,.5),(-1.5,-.4,-1.15),(1.5,-.5,-1.35),(0,1.6,3.6),(-.1,1.4,-2.5),(-.95,1.8,4.7),(.95,2.2,-3.6)]
    dz=lambda t:2.5*t+6.2*t*t;licht((0,0,0),0,(1,1,1));LK=[(licht((0,0,0),260,(1.,.88,.76),1.),(-2.,-4.6,2.6)),(licht((0,0,0),240,(.84,.88,1.),1.),(2.2,-4.4,-1.))]
    def f(i,t):
        A=Vector((P.x,P.y+dz(t)*1.05,P.z-dz(t)));[key(l,i,Matrix.Translation(A+Vector(p))) for l,p in LK];key(PL,i,Matrix.Translation(A+Vector((0,1,5))));key(KET,i,Matrix.Translation(A))
        key(L_,i,Matrix.Translation(A)@T(.5,2.4,1.6,.7,.5*math.sin(t*3),t*1.2));W=Matrix.Translation(A)@T(0,-.4,.0,0,0,.18*math.sin(t*3));a=t*13
        cap(J,i,t,(0,0,0),0,maul=1.15+.15*math.sin(t*40),kopf=(.15+.08*math.sin(t*17),.1*math.sin(t*12),.12*math.sin(t*9)),braue=1.,trau=.8,ohr=2.2,blinz=False,beine=(-1.15+.4*math.sin(a),-1.15-.4*math.sin(a),.95+.4*math.sin(a+1),.95-.4*math.sin(a+1)));key(J['root'],i,W@T(0,-.2,.35,-.62,.10*math.sin(t*5),0));blatt(J,i,t,1.6)
        for Z,g_,s,sch,q in O:
            p=OR[q];w=t*9+q;b=BZ[q];key(Z['body'],i,T());[glied(Z,i,'arm'+m,-2.4-.6*math.sin(w+z),.5+.4*math.sin(w*1.3+z),0,-.55*k_) for m,z,k_ in(('L',0,1),('R',2.,-1))];[glied(Z,i,'leg'+m,-.3+.8*math.sin(w+z),.7+.6*math.cos(w+z)) for m,z in(('L',0),('R',PI_))];key(Z['head'],i,T(0,0,1.2,-.15+.1*math.sin(w),.1*math.sin(w*.7),.12*math.sin(w*.6)))
            key(Z['root'],i,T(p[0]+.12*math.sin(t*4+q),p[1],p[2]+.25*math.sin(t*3+q),.35*b[0]+.25*math.sin(t*5+q),.55*math.sin(t*3.2*b[1]+q),.35*b[2],Z['gr'])@T(0,0,-1.));mund(Z,i,t,trocken=False,lach=.1,ruf=1.,br=.02);key(sch,i,T(max(-1.9,min(1.9,p[0])),p[1]-.75,p[2]-1.25) if False else T(0,0,-90,s=.001))
    runde(f);fahrt(lambda u:(lambda t:((.1*math.sin(t*37)*.4,P.y+dz(t)*1.05-8.0,P.z-dz(t)+2.6),(0,P.y+dz(t)*1.05,P.z-dz(t)+.75)))(u*(n-1)/FPS),25)
else:
    HOOK.append(lambda f_:0)
if SHOT!='f1':
    for Z,g_,s,sch,q in O:
        for i in range(-1,n+1):mund(Z,i,i/FPS,trocken=False,lach=1. if SHOT!='d1' else .35,ruf=.55*(.5+.5*math.sin(i*.4+q)) if SHOT!='d1' else 0.)
