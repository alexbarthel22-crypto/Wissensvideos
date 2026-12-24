# drei Wünsche: ein Riesen-Geschenk plumpst herunter, klappt auf, drinnen steht der neue Arbeitsplatz
exec(open(HIER+'/gemein4.py').read());KOKOS[0]=True;EXPO=.45
K=dict(b1=0,b2=1,b3=2)[SHOT];TZ=(1.62,1.62,.80)[K];ORT=((0,-101.5,0.),(0,-107.,math.pi),(0,-52.,0.))[K]
abend(1.);insel();meer();kplatz();dorf(keep=lambda x,y:math.hypot(x-ORT[0],y-ORT[1])>11 and math.hypot(x,y)>44 and (y<-20 and abs(x)<70),H=[kokoshuette(k) for k in(1,2)]);strand((-2.4,-.75),14,6,lambda x,y:abs(x)<11)
B=_e(T(ORT[0],ORT[1],1.02,0,0,ORT[2]));KI=Kiste(B,('#6fae3f','#2f7fe0','#ff4f9a')[K],('#fff2c8','#ffd23f','#ffe9a8')[K]);runde(lambda i,t:KI.an(i,t,.30,TZ,14.,.30))
I=_e(None,B);runde(lambda i,t:key(I,i,T(0,0,.2,s=max(.001,sm(TZ-.02,TZ+.10,t)*(1+.18*math.exp(-max(0,t-TZ-.1)*7)*math.sin(max(0,t-TZ-.1)*22))))))
g=G();NM=('@nxemi.blk','@_bxsti7','@buddiesmum91')[K]
def bogen(txt_,c1,c2,z=3.55,w=4.2):
    g=G();[g.tube([(s*w/2,1.7,0),(s*w/2,1.7,z)],.09,'gold','#ffcf4a',12) for s in(-1,1)];g.box((0,1.62,z),(w+.5,.22,1.0),'matte',c1,.12);g.box((0,1.66,z),(w+.72,.18,1.2),'gold','#ffcf4a',.12);[g.ell((-(w+.5)/2+(w+.5)*q/13,1.47,z+s*.52),.065,'glow','#ffe9a0',8) for q in range(14) for s in(-1,1)];o=ob(g.mesh('bog'),None,I);schrift(txt_,FT,.66,w,c2,T(0,1.48,z-.02),o,.04)
if K==0:   # Matcha Café: Theke, Riesentasse, Besen rührt
    bogen('MATCHA CAFÉ','#4f8f35','#fffbe6');g.box((0,.55,.55),(4.,.7,1.1),'matte','#5f9a3a',.10);[g.box((-1.8+q*.4,.18,.55),(.30,.05,.86),'matte','#7fb851',.03) for q in range(10)];g.box((0,.50,1.14),(4.3,.95,.10),'wood','#e8c48c',.04)
    for x,h in((-1.55,1.),(-1.1,.8),(1.55,.9)):g.lathe([(.0,0),(.12,.0),(.17,.30*h),(.185,.42*h),(.16,.42*h),(.15,.36*h)],'shell','#fffaf0',22,(x,.42,1.19));g.ell((x,.42,1.19+.38*h),(.155,.155,.02),'cloth','#8fc456',16)
    for q in range(3):x=-1.45+1.45*q;g.tube([(x,.2,4.1),(x,.2,2.95)],.012,'matte','#222',5);g.lathe([(.05,.25),(.12,.2),(.30,0),(.28,0)],'gold','#ffcf4a',20,(x,.2,2.72));licht((ORT[0]+x,ORT[1]-.1,3.7),50,(1.,.78,.45),.15)
    for x in(-2.,2.):g.lathe([(.18,0),(.24,.36),(.21,.36)],'matte','#ffffff',16,(x,-.6,0));[g.tube([(x,-.6,.34),(x+.22*math.cos(a),-.6+.22*math.sin(a),.75),(x+.42*math.cos(a),-.6+.42*math.sin(a),.78)],[.03,.05,.01],'leaf','#5fae3c',6) for a in[q*.7 for q in range(9)]]
    g.lathe([(.0,0),(.42,.0),(.62,.62),(.68,1.0),(.62,1.0),(.56,.88)],'shell','#fffaf0',40,(.30,.35,1.19));g.ell((.30,.35,2.08),(.575,.575,.04),'shell','#9fd35a',30);g.tube([(.95,.35,1.45),(1.28,.35,1.55),(1.28,.35,1.95),(.95,.35,2.02)],.07,'shell','#fffaf0',12);disc(g,(.28,-.29,1.68),.20,'matte','#ff6a9a')
    [g.tube([(.30+.22*u*math.cos(a),.35+.22*u*math.sin(a),2.125) for u in(.2,1.)],.022,'shell','#eef8d0',6) for a in[q*1.05 for q in range(6)]];BE=G();BE.tube([(0,0,.55),(0,0,1.2)],.07,'wood','#e2c07e',12);[BE.tube([(0,0,.6),(.17*math.cos(a),.17*math.sin(a),.30),(.10*math.cos(a),.10*math.sin(a),0)],.012,'wood','#f0d79a',5) for a in[q/22*math.tau for q in range(22)]];BE=ob(BE.mesh('besen'),None,I);runde(lambda i,t:key(BE,i,T(.30+.24*math.cos(t*13),.35+.24*math.sin(t*13),2.06,.25*math.sin(t*13),.25*math.cos(t*13),t*4)))
if K==1:   # Gym: Matte, Hantelständer, Boxsack
    bogen('BIZEPS-BUCHT','#1b2c57','#ffd23f');g.box((0,0,.02),(4.4,4.2,.06),'matte','#26304f',.02);g.box((0,-.6,.06),(2.6,1.7,.04),'matte','#ff6a2a',.02)
    for z in(.55,1.05):g.box((-1.35,1.1,z),(1.5,.35,.07),'gold','#c8ccd4',.02);[(g.ell((-1.95+q*.40,1.02,z+.15),.12,'matte',['#e23a2f','#ffd23f','#24c08a','#3f8fe0'][q],14),g.ell((-1.75+q*.40,1.02,z+.15),.12,'matte',['#e23a2f','#ffd23f','#24c08a','#3f8fe0'][q],14)) for q in range(4)]
    [g.tube([(-1.35+s*.7,1.1,0),(-1.35+s*.7,1.1,1.2)],.05,'matte','#23262f',8) for s in(-1,1)];SK=G();SK.tube([(0,0,0),(0,0,-.7)],.015,'gold','#aaa',5);SK.lathe([(.0,-2.),(.24,-1.98),(.28,-1.9),(.28,-.8),(.22,-.7),(0,-.7)],'shell','#d3203a',24);SK=ob(SK.mesh('sack'),None,I);runde(lambda i,t:key(SK,i,T(1.5,.7,3.1,.22*math.sin(t*6),.10*math.sin(t*5))));H1=ob(hantel(2.3,.40,('#23262f','#ffc21f')),None,I)
if K==2:   # Salon: Spiegel mit Lampen, Friseurstuhl, Hund wird geföhnt
    bogen('FÖHN & FLUT','#ff4f86','#ffffff');g.box((0,0,.02),(4.4,4.3,.05),'matte','#fff0f5',.02);[g.box((-1.9+q*.76,-1.7+w*.76,.05),(.74,.74,.01),'matte','#ffc2d8',.002) for q in range(6) for w in range(5) if (q+w)%2]
    for x in(-1.05,1.05):g.box((x,1.45,1.65),(1.5,.08,1.9),'win','#dff4ff',.05);g.tube([(x+.80*math.cos(a),1.40,1.65+1.0*math.sin(a)) for a in[q/30*math.tau for q in range(30)]],.07,'gold','#ffcf4a',8,closed=True);[g.ell((x+.80*math.cos(a),1.32,1.65+1.*math.sin(a)),.075,'glow','#fff0c0',9) for a in[q/12*math.tau for q in range(12)]]
    g.lathe([(.42,.04),(.40,.10),(.08,.14),(.08,.50)],'gold','#d8dce4',24,(.55,.15,0));g.box((.55,.15,.62),(.86,.82,.20),'shell','#d6246e',.08);g.box((.55,.56,1.12),(.82,.16,.95),'shell','#d6246e',.08);[g.box((.55+s*.48,.15,.86),(.10,.62,.10),'shell','#23262f',.04) for s in(-1,1)]
ob(g.mesh('innen'),None,I)
# Hauptfigur
P=(('#f3c4a0','#1c120d','#a8d86a','#3a3f5a'),('#f0b98d','#3a2214','#23b0a8','#23262f'),('#f3c4a0','#6b3518','#ff8fb8','#4a5a8a'))[K];H=human(B,*P,long=K!=1,wer=('f3','m1','f1')[K]) if 0 else human(B,*P,long=K!=1);tafel(H,NM,FI,1.);SC=1.28
if K==0:schuerze(H,'#fffaf0')
def hf(i,t):
    u=sm(TZ,TZ+.42,t);x0,y0=(-1.55,-3.6);x1,y1=((-.95,-.75),(.0,-.85),(-.75,-.95))[K];p=(zw(x0,x1,u),zw(y0,y1,u),zw(0,.24,sm(.3,.7,u)));hp=.75*math.sin(math.pi*u);w=t-TZ
    if w<0:   # wünscht sich etwas: Hände zusammen, hüpft leicht
        an(H,i,t,p,.45,L=(-1.55,0,.75),R_=(-1.55,0,-.75),kopf=(-.22,.05*math.sin(t*6),.15),hop=.05*abs(math.sin(t*7)));mimik(H['F'],i,t,dict(lach=.8,oh=.2),1.,.98,(.1,.08),.03)
    elif w<.42:jubel(H,i,t,(p[0],p[1],p[2]+hp),6.28*u,0,.0,5.,m=H)
    elif K==1:
        q=.5-.5*math.cos((w-.42)*6.);ar=1.0+1.95*q;key(H['root'],i,T(*p,0,0,0));key(H['armL'],i,T(-.185,0,1.05,-ar));key(H['armR'],i,T(.185,0,1.05,-ar));key(H['body'],i,T(0,0,0,-.05*q));key(H['head'],i,T(0,0,1.2,-.12*q,.05*math.sin(t*9)));mimik(H['F'],i,t,'lach' if q<.5 else dict(ruf=.8,lach=.3),1.,1.,(0,.02),.02)
    elif K==2:an(H,i,t,p,-.55,L=(-.5,0,-.5),R_=(-1.5,0,-.1+.14*math.sin(t*9)),kopf=(-.02,0,.35));mimik(H['F'],i,t,dict(lach=.9,auf=.3+.3*math.sin(t*8)),1.,.95,(0,0),.01)
    else:jubel(H,i,t,p,.05,0,.17,5.4,m=H)
    if K==1:
        q=.5-.5*math.cos(max(0,w-.42)*6.);ar=1.0+1.95*q;key(H1,i,T(p[0],p[1]-.51*math.sin(ar),p[2]-.2+1.05-.51*math.cos(ar)) if w>.40 else T(0,-.6,.42))
runde(hf)
if K==2:
    HU=pelztier('hund','sitz',.62,None,0,3);HU['root'].parent=I;runde(lambda i,t:leben(HU,i,t*2.2,(.55,.05,.72),.12,0,1.,.0,.1*math.sin(t*6),-.12));g=G();g.tube([(0,0,0),(.55,0,.02)],[.17,.13],'shell','#ff4f86',20);g.tube([(.55,0,.02),(.60,0,.02)],[.14,.15],'gold','#ffcf4a',20);g.tube([(.12,0,-.05),(.02,0,-.52)],[.075,.06],'shell','#ff4f86',12);g.ell((-.04,0,0),(.17,.18,.18),'shell','#ff4f86',18);FO=ob(g.mesh('foen'),None,I);runde(lambda i,t:key(FO,i,T(-.52,-1.28,1.28,0,-.05+.12*math.sin(t*9),.75+.15*math.sin(t*5),.85)))
    g=G();[g.tube([(0,.05*math.sin(q),.07*(q-2)),(.35,.05*math.sin(q+1),.09*(q-2)),(.75,.05*math.sin(q+2),.12*(q-2))],[.004,.018,.003],'spray','#e8f8ff',6) for q in range(5)];WI=[ob(g.mesh('wind'),None,I) for _ in range(3)];runde(lambda i,t:[key(o,i,T(-.15+.55*((t*2.6+q/3)%1),-.95+.55*((t*2.6+q/3)%1),1.36,0,-.05,.75,max(.01,math.sin(math.pi*((t*2.6+q/3)%1))*(t>TZ)))) for q,o in enumerate(WI)])
# Menge drumherum
RR=random.Random(20+K);NN=[x for x in ('kiraqq153','enes.demircan32','mick06976','johanna_8.12','lisa.hentrup','sofie9668','melanie.goller','leon.zeta1','lilumiro7','bennet.162','mia029049','saskigxpetm')];RR.shuffle(NN)
for k in range(30):
    s=(-1,1)[k%2];a=RR.uniform(.35,1.5);r=RR.uniform(5.6,10.5);x,y=s*r*math.cos(a)*1.0,r*math.sin(a)*1.1-1.6;J=fern(*PAL[k%10],long=k%3!=0,hat=k%3==0);J['root'].parent=B;ph=RR.random()*6
    if k<12:tafel(J,NN[k],FI)
    runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.1,.34),v=RR.uniform(3.8,5.4):jubel(J,i,t,(x,y,0),-.09*x,ph,h if t>.3 else .02,v))
l=lantern();[(ob(l,T(x,y,0),B)) for x,y in((-4.4,-1.8),(4.4,-1.8),(-5.,3.5),(5.,3.5))]
BM=B.matrix_basis;[licht(BM@Vector((x,y,z)),e,c,r) for x,y,z,e,c,r in((-3.5,-5,4.,330,(1.,.80,.60),1.2),(3.5,-4.,3.5,200,(.8,.75,1.),1.2),(0,.4,3.1,170,(1.,.85,.6),.6))]
LB=licht(BM@Vector((0,0,1.6)),0,(1.,.85,.5),.5)
for f in range(-1,n+1):w=f/FPS-TZ;LB.data.energy=1500*math.exp(-w*5) if w>=0 else 0;LB.data.keyframe_insert('energy',frame=f)
HOOK.append(funken(BM@Vector((0,-.5,2.)),90,3,'#ffe28a',3.2,TZ,.9,2.,.05));HOOK.append(konfetti((ORT[0],ORT[1],2),(14,12,9),300,8+K,1.3))
def kam(u):
    t=u*(n-1)/FPS;z=sm(TZ-.05,TZ+.55,t);e=Vector((zw(-1.6,.35,z)+.25*u,zw(-9.6,-6.5,z),zw(1.75,2.0,z)));q=Vector((zw(-.25,.0,z),0,zw(2.75,1.95,z)));b=beben(t,[.30,TZ+.1],.13,6);return BM@(e+b),BM@(q+b*.5)
fahrt(kam,22)
