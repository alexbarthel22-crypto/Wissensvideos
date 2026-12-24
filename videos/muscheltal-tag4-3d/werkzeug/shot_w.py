# Winter-Herz am Heiligabend, eine große Kulisse: Eisbahn um den Riesenbaum, Karussell, Rodelhügel, Weihnachtsmarkt
exec(open(HIER+'/gemein4.py').read());EXPO=.62;lib.NIGHT[0]=.7;NAH=SHOT in('g1','e3','e4','s1')
himmel(hx('#081447'),hx('#3a4db4'),hx('#ff9d9a'),.20,-2.5,(1.,.72,.58),2.0,size=.05,stren=.85,glow=(1.,.5,.4),cl=(.95,.6,.75),cl2=(.20,.22,.5),clouds=.52,stars=2.,ge=.0)
insel(2,62,snow=True,paths=False);meer(.6,2,62);RR=random.Random(8);RI=13.5
_zs=lambda x,y:hoehe(x,y,2,62)+.55*noise.noise(Vector((x*.06,y*.06,3)))*(1-sm(.8,.95,math.hypot(x,y)/62))
zs=lambda x,y:_zs(x,y) if math.hypot(x,y)>17.5 else 1.62
g=G();g.lathe([(17.6,.6),(16.8,1.60),(14.4,1.72),(13.9,1.70),(13.6,1.50)],'snowm','#fff',72);ob(g.mesh('wall'))
m_,n4,b4,o4=newmat('eis');P_=n4.n('ShaderNodeTexCoord').outputs['Object'];k_=n4.ss(n4.noise(n4.n('ShaderNodeMapping',i={'Vector':P_,'Scale':(1.,6.,1.)}).outputs[0],2.2,6),.45,.72);n4.set(b4,'Base Color',n4.mix(k_,(.42,.72,.92),(.86,.95,1.)));n4.set(b4,'Roughness',n4.math('MULTIPLY_ADD',k_,.35,.05));n4.set(b4,'Coat Weight',.5)
g=G();g.add([(r*math.cos(q/72*math.tau),r*math.sin(q/72*math.tau),1.54) for r in(4.8,9.,13.8) for q in range(72)],[(a*72+q,(a+1)*72+q,(a+1)*72+(q+1)%72,a*72+(q+1)%72) for a in(0,1) for q in range(72)],'matte','#fff');E_=g.mesh('eis');E_.materials.clear();E_.materials.append(m_);E_.polygons.foreach_set('material_index',[0]*len(E_.polygons));ob(E_)
g=G();g.lathe([(5.6,1.45),(5.2,1.75),(3.,2.2),(.5,2.4)],'snowm','#fff',48);ob(g.mesh('huegel'))
g=G();R.seed(3);xtree(g,(0,0,0),18,True,True,2.6);BA=ob(g.mesh('baum'),T(0,0,2.1,0,0,0,.72))
for k in range(26):a=k*2.4;r=RR.uniform(3.2,4.8);w=RR.uniform(.5,1.2);ob(paket(1.,.9,['#d3203a','#2f8f5a','#3a67c9','#c2418f','#7a4fd0'][k%5],['#ffd05a','#ffffff'][k%2]),T(r*math.cos(a),r*math.sin(a),1.85,0,0,a,w))
g=G()   # Bande mit Lichtern
for q in range(60):
    a=q/60*math.tau
    if abs(a-4.712)<.16:continue
    x,y=13.95*math.cos(a),13.95*math.sin(a);g.tube([(x,y,1.5),(x,y,2.35)],.055,'wood','#a8662f',8);g.ell((x,y,2.42),.085,'glow',['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0'][q%5],8)
for z in(1.95,2.28):g.tube([(13.95*math.cos(a),13.95*math.sin(a),z) for a in[4.712+.17+q/80*(math.tau-.34) for q in range(81)]],.05,'wood','#c98548',8)
ob(g.mesh('bande'))
if not NAH:
    for (x,y,w,nm) in((-13,24,'#a8662f','LEBKUCHEN'),(12,25,'#b3283a','WINTER-HERZ'),(-39,-14,'#b5713a','KAKAO')):
        h=haus(7,5.5,3.1,w,FT,nm);h.matrix_basis=T(x,y,zs(x,y)-.05,0,0,math.atan2(-x,y)*-1. if 0 else (-.35 if x>0 else .35) if y>0 else .95)
        licht((x*.86,y-4.,3.2) if y>0 else (x+4,y-2.5,3.2),160,(1.,.62,.28),.5)
KF,KD,TK=karussell();KP=(24.,3.);kz=zs(*KP)-.1;KF.matrix_basis=T(*KP,kz);RT=[]
for q,(x,y,a) in enumerate(TK):
    J=rentier(KD,q%4==0,['#d3203a','#2f8f5a','#3a67c9','#c2418f'][q%4]);H=fern(*PAL[(q*3)%10],long=q%2==0,hat=q%2==1) if SHOT!='w2' else human(None,*PAL[(q*3)%10],long=q%2==0,hat=q%2==1);H['root'].parent=KD;RT.append((J,H,x,y,a,q))
def kar(i,t):
    key(KD,i,T(*KP,kz,0,0,-t*1.25+.35))
    for J,H,x,y,a,q in RT:
        z=.62+.32*math.sin(t*3.4+q*1.7);M=T(x,y,z,.10*math.cos(t*3.4+q*1.7),0,a);[key(l,i,T(lx,ly,.90,(.7 if ly<0 else -.6))) for l,lx,ly in(J['l%d'%k] for k in range(4))];key(J['root'],i,M);key(H['root'],i,M@T(0,.12,.78));key(H['legL'],i,T(-.13,0,.62,.55,.50));key(H['legR'],i,T(.13,0,.62,.55,-.50));w=.5+.5*math.sin(t*6+q);key(H['armL'],i,T(-.185,0,1.05,-2.6-.3*w,-.3));key(H['armR'],i,T(.185,0,1.05,-1.0,0));key(H['head'],i,T(0,0,1.2,-.08,.08*math.sin(t*4+q)));SHOT=='w2' and mimik(H['F'],i,t,dict(lach=.9,auf=.6),1.,1.,(.1,.03),.02)
runde(kar);[licht((KP[0]+5.6*math.cos(a),KP[1]+5.6*math.sin(a),kz+3.6),140,(1.,.72,.40),.4) for a in(-2.6,-1.6,-.6)]
# Rodelhügel
HP=(-25.,16.);HB=max(zs(HP[0]+x,y) for x in(-3,0,3) for y in(-2,0,4,8,12))+.05;print('HB',HB,zs(-25,-3.4),zs(-25,-6))
g=G();vs=[];nx,ny=24,40
RH=lambda u:7.5*(1-sm(0,1,u))
for i in range(nx+1):
    for j in range(ny+1):x=(i/nx-.5)*11;v=j/ny;vs.append((HP[0]+x,HP[1]+6-22*v,HB+RH(v)*(1-.55*abs(2*i/nx-1)**2.2)-(1.6 if i in(0,nx) or j in(0,ny) else 0)+.10*noise.noise(Vector((x,v*20,1)))))
g.add(vs,[(i*(ny+1)+j,i*(ny+1)+j+1,(i+1)*(ny+1)+j+1,(i+1)*(ny+1)+j) for i in range(nx) for j in range(ny)],'snowm','#fff');ob(g.mesh('rodel'))
def rodler(k,x0,t0,v,wer=None,nm=None,nah=False):
    S_=ob(schlitten(['#d3203a','#2f7fe0','#2f9f5a','#ff8c42','#c2418f'][k%5]));H=[(human if nah else (lambda _,*a,**q:fern(*a,**q)))(None,*PAL[(k*3+q*4)%10],long=(k+q)%2==0,hat=True) for q in range(2 if nah or k%2 else 1)]
    if nm:tafel(H[0],nm,FI)
    def f(i,t):
        u=((t*v+t0)%1.25);u=min(u,1.12);y=HP[1]+6-22*u;fx=1-.55*abs((x0+.25*math.sin(t*5+k))/5.5)**2.2;z=HB+.02+RH(min(1,u))*fx;al=math.atan2(RH(min(1,u+.02))-RH(min(1,u)),22*.02);M=T(HP[0]+x0+.25*math.sin(t*5+k),y,z+.10*abs(math.sin(t*13+k)),-al*-1. if 0 else -al,.05*math.sin(t*9+k),.08*math.sin(t*5+k));key(S_,i,M)
        for q,J in enumerate(H):
            key(J['root'],i,M@T(0,-.28+.55*q,-.22));key(J['legL'],i,T(-.11,0,.62,-1.45));key(J['legR'],i,T(.11,0,.62,-1.45));key(J['armL'],i,T(-.185,0,1.05,-2.7+.3*math.sin(t*14+q),-.3));key(J['armR'],i,T(.185,0,1.05,-2.6+.3*math.cos(t*13+q),.3));key(J['head'],i,T(0,0,1.2,-.12+.05*math.sin(t*12)));nah and mimik(J['F'],i,t,dict(auf=1.,ruf=.4,lach=.4),1.,1.05,(0,0),.03)
    runde(f)
NN=['kiraqq153','enes.demircan32','mick06976','johanna_8.12','lisa.hentrup','sofie9668','melanie.goller','leon.zeta1','lilumiro7','bennet.162','mia029049','saskigxpetm','judithpastor92','bastifn6','matthias.fritz18','georg.traden1']
for k in range(6):rodler(k,(-1.5,1.6,-3.2,3.1,.1,-.4)[k],(.52,.30,.75,.05,.95,.62)[k],.30,nm=NN[k] if SHOT=='w3' else None,nah=SHOT=='w3')
# Eisläufer
def laeufer(J,r,a0,v,ph,m=None):
    def f(i,t):
        a=a0+v*t/r;s=math.sin(t*5+ph);rr=r+.18*s;x,y=rr*math.cos(a),rr*math.sin(a);key(J['root'],i,T(x,y,1.55,.10*s*0,.10*s,a+math.pi+.18*s));key(J['body'],i,T(0,0,0,.20,0,.12*s));key(J['legL'],i,T(-.09,0,.62,.55*s,-.22*max(0,s)));key(J['legR'],i,T(.09,0,.62,-.55*s,.22*max(0,-s)));key(J['armL'],i,T(-.185,0,1.05,-.4-.5*s,1.0));key(J['armR'],i,T(.185,0,1.05,-.4+.5*s,-1.0));key(J['head'],i,T(0,0,1.2,-.16,.05*s));m and mimik(J['F'],i,t,dict(lach=1.,auf=.45),1.,1.,(.05,.02),.02)
    runde(f)
if not NAH:
    for k in range(44):
        nah=SHOT=='w1' and k<4;r=(10.6,9.4,11.9,10.4)[k] if nah else RR.uniform(6.6,12.9);a0=(-1.70,-1.92,-1.80,-2.1)[k] if nah else RR.random()*6.283
        if SHOT=='w1' and not nah and 0<((a0+2.35)%6.283)<1.35:a0+=1.9
        J=human(None,*PAL[(k*3+1)%10],long=k%2==0,hat=k%2==1) if nah else fern(*PAL[k%10],long=k%2==0,hat=k%2==0);(nah or k<14) and tafel(J,NN[k%16],FI);laeufer(J,r,a0,-3.4 if 0 else 3.2*(1 if nah else RR.uniform(.7,1.2)),k*1.3,nah)
# Zuckerstangen, Tannen, Lichterketten, Schneemänner
Z_=zucker()
for k in range(5):
    for s in(-1,1):x,y=s*3.4,-19-k*4.6;ob(Z_,T(x,y,zs(x,y)-.1,0,0,0 if s<0 else math.pi))
for k in range(4):
    for s in(-1,1):girlande((s*2.8,-19-k*4.6,4.4),(s*2.8,-23.6-k*4.6,4.4),.7,9)
for q in range(8):a=q/8*math.tau+.39;girlande((2*math.cos(a),2*math.sin(a),12.5),(14*math.cos(a),14*math.sin(a),4.4),.5,18);g=G();g.tube([(0,0,0),(0,0,3.)],.07,'wood','#8a5a2c',8);ob(g.mesh('mast'),T(14*math.cos(a),14*math.sin(a),1.5))
XT=[]
for k in range(3):g=G();R.seed(k+20);xtree(g,(0,0,0),5,False,True,.7);XT.append(g.mesh('xt'))
for k in range(120):
    a=RR.random()*6.283;r=RR.uniform(18,53);x,y=r*math.cos(a),r*math.sin(a)
    if abs(x)<6.5 and y<0 or math.hypot(x-KP[0],y-KP[1])<8.5 or (abs(x-HP[0])<7.5 and -8<y-HP[1]<9) or math.hypot(x-HP[0],y+2)<7 or (abs(x)<22 and 15<y<30) or (x>14 and -14<y<4) or (x<-12 and y<4 and y>-14):continue
    ob(RR.choice(XT),T(x,y,zs(x,y)-.1,0,0,RR.random()*6,RR.uniform(.7,1.5)))
SN=schneemann();[ob(SN,T(x,y,zs(x,y)-.05,0,0,-.05*x,s)) for x,y,s in((5.6,-19.5,.9),(-6.,-22,.8),(16.6,-9,.8))]
for p,e,c,r in(((0,-7,7),700,(1.,.74,.42),1.5),((-8,2,6),380,(1.,.7,.42),1.2),((8,-1,6),380,(1.,.7,.42),1.2),((0,-20,4.5),300,(1.,.68,.38),1.),((-24,2,7),420,(.75,.82,1.),2.)):licht(p,e,c,r)
g=G();g.ell((0,0,0),.03,'snowm','#fff',6);FL=g.mesh('fl');FLK=[(ob(FL),RR.uniform(-1,1),RR.random(),RR.random(),RR.uniform(.8,1.5),RR.random()*6) for _ in range(420)]
def schnee(c,sz):
    def f(i,t):
        for o,a,b,z,v,p in FLK:o.location=(c[0]+a*sz[0]/2+.25*math.sin(t*1.5+p),c[1]+(b-.5)*sz[1],c[2]+((z*sz[2]-v*t)%sz[2]));o.keyframe_insert('location',frame=i)
    runde(f)
def menge(L,nah=3,h=(.1,.32),names=12,seed=5,ang=None):
    r=random.Random(seed);A=[]
    for k,(x,y) in enumerate(L):
        J=human(None,*PAL[(k*3+(0,2,5,8)[k%4])%10],long=k%2==0,hat=k%3!=1) if k<nah else fern(*PAL[k%10],long=k%2==0,hat=k%3!=1);k<names and tafel(J,NN[k%16],FI);ph=r.random()*6;runde(lambda i,t,J=J,x=x,y=y,ph=ph,k=k,hh=r.uniform(*h),v=r.uniform(3.8,5.4):jubel(J,i,t,(x,y,zs(x,y)),-.05*x if ang is None else ang(x,y),ph,hh,v,m=J if k<nah else None));A.append(J)
    return A
def hk(f):sc.cycles.transparent_max_bounces=8
HOOK.append(hk)
def gasse(m,y0,y1,seed=3,b=2.6):
    r=random.Random(seed)
    for k in range(m):J=fern(*PAL[k%10],long=k%2==0,hat=k%2==1);x=r.uniform(-b,b);y=r.uniform(y0,y1);v=r.uniform(1.2,2.6);s=1 if k%4 else -1;k<8 and tafel(J,NN[k],FI);runde(lambda i,t,J=J,x=x,y=y,v=v,s=s,k=k:walk(J,i,t+k,(x,y+s*v*t,zs(x,y+s*v*t)),math.pi if s>0 else 0,1.9,.75))
if SHOT=='w0':
    gasse(30,-42,-17);menge([((-1)**k*RR.uniform(4.5,12),RR.uniform(-19.5,-15.8)) for k in range(18)],0,ang=lambda x,y:math.pi);schnee((0,-30,1),(40,60,16))
    fahrt(lambda u:(catm([(0,-58,5.2),(.2,-47,3.6),(-.2,-36,3.9),(0,-26,7.0)],sm(0,1,u)*.5+.5*u),catm([(0,0,8.5),(0,0,7.5),(0,0,6.4),(0,2,5.2)],u)),21)
if SHOT=='w1':
    schnee((2,-12,1.5),(20,20,8))
    def kam(u):
        t=u*(n-1)/FPS;a=-1.66+3.2*t/10.6;return (13.2*math.cos(a+.34),13.2*math.sin(a+.34),2.75),(9.9*math.cos(a-.10),9.9*math.sin(a-.10),2.95)
    fahrt(kam,20)
if SHOT=='w2':schnee((22,-6,1.5),(20,16,8));menge([(19+1.3*k,-3.9-.4*(k%2)) for k in range(0)],0);fahrt(lambda u:((KP[0]-2.6+1.3*u,KP[1]-8.4,kz+1.9),(KP[0]-.3,KP[1]-2.,kz+2.55)),21)
if SHOT=='w3':schnee((HP[0],-2,1.5),(22,24,10));fahrt(lambda u:((HP[0]+.4,HP[1]-20.6-.6*u,max(HB,zs(HP[0]+.4,HP[1]-21))+1.25),(HP[0]-.1,HP[1]-9,HB+2.5)),21)
if SHOT=='w4':
    L=[(0,-19.6),(-1.15,-19.1),(1.2,-19.0),(-.6,-18.1),(.75,-17.9),(-2.,-18.),(2.1,-17.9)]+[((q%8-3.5)*1.25+.4*((q//8)%2),-16.6+1.0*(q//8)*0-(-.0)) for q in range(0)];L=[(x,y-2.2) for x,y in L]+[(RR.uniform(-6.5,6.5),RR.uniform(-19.6,-15.2)) for _ in range(34)]
    menge(L,5,names=20);schnee((0,-22,1.5),(18,18,8));HOOK.append(konfetti((0,-18,2),(16,12,9),240,6,1.3));fahrt(lambda u:(catm([(0,-25.6,2.7),(.2,-26.4,3.1),(0,-28.5,4.6)],u),(0,-19,zw(2.9,3.9,u))),21)
if SHOT=='g1':
    GX,GY=0,-21.;gz=zs(GX,GY);TA=1.62;TB=3.92   # „Für DICH!“ -> Deckel auf bei „Geheimcode“ (2,55), Buchstaben bei „WEIHNACHT26“ (3,98)
    TO=2.52;W=1.5;UK=ob(paket(W,1.25,'#d3203a','#ffd35a'));g=G()
    DK=_e();o_=ob(paket(W*1.05,.26,'#d3203a','#ffd35a'),None,DK);UK.data=(lambda q:(q.box((0,0,.60),(W,W,1.2),'shell','#d3203a',.05),q.box((0,0,.60),(.24,W*1.03,1.205),'shell','#ffd35a',.01),q.box((0,0,.60),(W*1.03,.24,1.205),'shell','#ffd35a',.01),q.mesh('uk'))[-1])(G())
    AN=G();AN.box((0,0,0),(.95,.03,.46),'matte','#fffaf0',.04);AN=ob(AN.mesh('anh'),None,UK);AN.matrix_basis=T(.30,-W/2-.05,.78,0,.16,0);txt('Für DICH!',.20,.86,'#c3135f',T(0,-.02,0),AN,FT)
    D_=(D:=pelztier('pinguin','steh',.80,None,0,5));HA=pelztier('hase','sitz',.75,None,0,7);CB=human(None,*PAL[0],long=True,hat=True);tafel(CB,'@dein.name',FI)
    LI=licht((GX,GY-.1,gz+1.5),0,(1.,.78,.36),.5);LI2=licht((GX,GY-2.4,gz+2.2),130,(1.,.75,.5),.8);licht((-3,GY-3,gz+3),160,(.7,.8,1.),1.)
    BU=[];GLD,ng,bg_,og=newmat('goldschrift');ng.set(bg_,'Base Color',(1.,.42,.03,1));ng.set(bg_,'Metallic',.55);ng.set(bg_,'Roughness',.28);ng.set(bg_,'Emission Color',(1.,.30,.0,1));ng.set(bg_,'Emission Strength',.38)
    gg=G();gg.box((0,0,1.205),(W*.90,W*.90,.02),'glow','#ffdf80',.005);ob(gg.mesh('glut'),None,UK)
    for z_,(w_,yy) in enumerate((('WEIHNACHT',4.05),('26',2.95))):
        me=[text(c,FT,(.86,1.25)[z_],.10,9,'#ffcf4a',GLD,.02) for c in w_];wd=[max(v.co.x for v in m.vertices)-min(v.co.x for v in m.vertices)+.09 for m in me];x=-sum(wd)/2
        for q,(m,w) in enumerate(zip(me,wd)):BU.append((ob(m),x+w/2,yy,len(BU)));x+=w
    def f(i,t):
        rk=(.05*math.sin(t*38)*(sm(.5,.8,t)*(t<1.1)+sm(1.5,2.4,t)*(t<TO)));hp=.16*abs(math.sin(t*15))*(1.6<t<TO);key(UK,i,T(GX,GY,gz-.02+hp,rk*.6,rk,.35+.05*math.sin(t*2)));v=max(0,t-TO)
        key(DK,i,T(GX,GY,gz+1.16+hp,rk*.6,rk,.35) if v<=0 else T(GX+1.9*v,GY+2.2*v,gz+1.16+6.5*v-4.2*v*v,2.8*v,2.*v,.35) if v<1.8 else T(0,0,-40))
        LI.data.energy=(900*math.exp(-v*2)+330) if v>0 else 25*sm(1.4,TO,t);LI.data.keyframe_insert('energy',frame=i);LI.location=(GX,GY-.3,gz+1.4+1.2*sm(0,.8,v));LI.keyframe_insert('location',frame=i)
        for o,x,z,k in BU:
            a=t-(TB-.42+k*.045);u=max(0,min(1,a/.36));s=0 if a<0 else (1+1.5*(u-1)**3+.5*(u-1)**2*1. if u<1 else 1.);h=.05*math.sin(t*3+k*.6);key(o,i,T(x*max(.05,sm(0,1,u)),GY-.55*u,gz+zw(1.0,z,sm(0,1,u))+h*u,math.pi/2,0,(1-u)*5.+.08*math.sin(t*2.4+k*.5),max(.001,min(1.12,s))))
        key(CB['root'],i,T(-1.75,GY-.55,zs(-1.75,GY-.5),0,0,.75 if t<1.4 else .75));e=sm(TO-.02,TO+.25,t);j=.18*abs(math.sin(t*6))*e;key(CB['root'],i,T(-1.65,GY-.45,zs(-1.7,GY-.5)+j,0,0,.72));key(CB['body'],i,T(0,0,0,.16*(1-e)));key(CB['armL'],i,T(-.185,0,1.05,zw(-1.1,-2.75,e),0,.3));key(CB['armR'],i,T(.185,0,1.05,zw(-1.2,-2.65,e),0,-.3));key(CB['head'],i,T(0,0,1.2,zw(.10,-.30,e),.05*math.sin(t*4)));key(CB['legL'],i,T(-.09,0,.62,.3*j*4));key(CB['legR'],i,T(.09,0,.62,-.2*j*4));mimik(CB['F'],i,t,dict(oh=.8,lach=.2) if e<.5 else dict(auf=.9,lach=.9),1.,1.02,(-.12,.03),.03)
        leben(D_,i,t,(1.62,GY-.75,zs(1.6,GY-.7)),-.75,0,1.,.22*e);leben(HA,i,t,(2.15,GY+.25,zs(2.1,GY)),-1.0,1,1.,.18*e)
    runde(f);HOOK.append(funken((GX,GY-.2,gz+1.3),130,4,'#ffe28a',3.4,TO,1.2,2.4,.045));HOOK.append(funken((GX,GY-.5,gz+3.4),110,5,'#ffe28a',3.6,TB,1.3,1.6,.04));schnee((0,-22,1.5),(14,12,7))
    fahrt(lambda u:(catm([(1.5,GY-8.6,2.5),(.7,GY-6.6,2.6),(.2,GY-6.3,2.9),(0,GY-7.6,3.5),(0,GY-7.9,3.6)],u),catm([(0,GY,2.6),(0,GY,2.65),(0,GY,2.9),(0,GY,4.05),(0,GY,4.15)],u)),23)
if SHOT=='e1':
    A=[human(None,*PAL[k],long=l,hat=h) for k,l,h in((3,False,True),(0,True,False),(4,True,True))];XY=[(-1.15,-22.5),(.05,-23.1),(1.2,-22.4)]
    def f(i,t):
        for k,(J,(x,y)) in enumerate(zip(A,XY)):
            z=zs(x,y);q=(k!=1 or t<.35 or t>3.0)
            if q:jubel(J,i,t,(x,y,z),-.08*x,k*1.2,.13,5.,m=J)
            else:an(J,i,t,(x,y,z),0.,L=(-.35,0,-.2),R_=(-1.52+.10*math.sin(t*11),0,-.12),kopf=(-.05,.06*math.sin(t*5),.0),hop=.03*abs(math.sin(t*6)));mimik(J['F'],i,t,redet(t,0),1.,1.,(0,.0),.03)
    runde(f);menge([(RR.uniform(-6.5,6.5),RR.uniform(-20.8,-15.2)) for _ in range(36)],0,names=16,seed=9);schnee((0,-24,1.5),(16,16,7));licht((0,-27,3.4),190,(1.,.82,.62),1.);fahrt(lambda u:(catm([(.0,-26.6,2.55),(.15,-26.9,2.6),(-.1,-27.6,2.75)],u),(.03,-22.8,zw(3.0,3.2,u))),22)
if SHOT=='e2':
    gasse(20,-40,-20,4);menge([(RR.uniform(-9,9),RR.uniform(-21,-15.2)) for _ in range(44)],0,names=14,seed=9,ang=lambda x,y:0.);schnee((0,-25,1),(50,60,26));B0=[(.4+.42*q,(((q*37)%60)-30,14+((q*23)%30),30+((q*11)%15)),['#ff4f9a','#ffc23a','#4fd8ff','#a46bff','#7ad04f'][q%5],12,110) for q in range(12)];FW=feuerwerk(B0);fo=ob(FW(-9))
    def fwh(f):
        old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
    HOOK.append(fwh);S_=[rentier(None,k==0) for k in range(4)];SL=ob(schlitten());W_=human(None,'#f3c4a0','#f4f4f6','#d3203a','#d3203a',hat=True)
    def sl(i,t):
        a=-.9+t*.36;C_=lambda a:(30*math.sin(a),2+22*math.cos(a)*.6-6,17+3*math.sin(a*1.5))
        def M(b):p=Vector(C_(b));q=Vector(C_(b+.02));d=(q-p).normalized();return Matrix.Translation(p)@d.to_track_quat('-Y','Z').to_matrix().to_4x4()@T(s=1.7)
        for k,J in enumerate(S_):galopp(J,i,t,M(a+.26-.075*(k//1)*.9),k*.9,9.)
        m=M(a-.07);key(SL,i,m);key(W_['root'],i,m@T(0,.15,-.12));key(W_['legL'],i,T(-.11,0,.62,-1.4));key(W_['legR'],i,T(.11,0,.62,-1.4));key(W_['armL'],i,T(-.185,0,1.05,-1.2));key(W_['armR'],i,T(.185,0,1.05,-2.7+.3*math.sin(t*9)))
    runde(sl);fahrt(lambda u:(catm([(0,-30,3.6),(0,-34,7.),(0,-42,14.),(0,-54,19.)],sm(0,1,u)*.4+.6*u),catm([(0,0,6.),(0,0,7.),(0,2,7.5),(0,4,9.)],u)),22)
if SHOT=='e3':
    A=[human(None,*PAL[k],long=l,hat=h) for k,l,h in((6,False,True),(2,True,False),(1,True,True),(5,True,False),(9,False,True))];XY=[(-1.05,-22.6),(.05,-23.0),(1.1,-22.5),(-.55,-21.5),(.65,-21.4)];FE=licht((0,-24.5,9.),0,(1.,.28,.05),1.6)
    for k,J in enumerate(A):tafel(J,NN[k+5],FI)
    def f(i,t):
        FE.data.energy=1700*sm(.75,3.0,t)**1.5*(1+.18*math.sin(t*31)+.12*math.sin(t*47));FE.data.keyframe_insert('energy',frame=i)
        for k,(J,(x,y)) in enumerate(zip(A,XY)):
            z=zs(x,y);d=.12*k%.3;u=sm(.35+d,.75+d,t);w=sm(1.5,1.8,t);sh=.02*math.sin(t*36+k)*w;an(J,i,t,(x+sh,y,z),-.08*x,L=(zw(-.2,-2.45,w),0,zw(0,.15,w)),R_=(zw(-.2,-2.45,w),0,zw(0,-.15,w)),kopf=(-.50*u,.0,(.25*math.sin(t*5+k))*(1-u)));mimik(J['F'],i,t,'lach' if u<.4 else dict(oh=.9) if w<.5 else dict(ruf=.8,lach=.12),1.,1.05,(0,.12*u),.04)
    runde(f);menge([(RR.uniform(-6,6),RR.uniform(-20.4,-15.5)) for _ in range(20)],0,h=(.0,.02),names=0,seed=4);schnee((0,-24,1.5),(14,14,7));licht((0,-27,3.4),170,(1.,.82,.62),1.)
    fahrt(lambda u:Vector((0,0,0)) and 0 or ((.0,-26.7+.5*u,2.35-.35*u),(.0,-22.8,zw(2.95,3.35,sm(.2,.8,u)))),21)

if SHOT=='f1':      # Fähre fährt auf Winter-Herz zu, alle winken
    B_=faehre(FT,FI);PA=[]
    for k,(x,y) in enumerate([(-1.45,-4.7),(-.5,-4.9),(.5,-4.75),(1.45,-4.85),(-1.0,-3.4),(.1,-3.3),(1.1,-3.5),(-1.6,-2.2),(1.6,-2.1),(-.3,-2.0)]):
        nah=k<4;J=human(None,*PAL[(k*3+2)%10],long=k%2==0,hat=k%3!=2) if nah else fern(*PAL[(k*3)%10],long=k%2==1,hat=k%2==0);J['root'].parent=B_;tafel(J,NN[(k+5)%15],FI);PA.append((J,x,y,nah,k))
    def f(i,t):
        key(B_,i,T(.6,-92+3.0*t,.16+.10*math.sin(t*1.9),.022*math.sin(t*1.7),.035*math.sin(t*1.3),.02*math.sin(t)))
        for J,x,y,nah,k in PA:jubel(J,i,t,(x,y,1.13),-.08*x,k*1.1,.10,4.6,m=J if nah else None)
    runde(f);[licht((.6,-95,3.6),260,(1.,.80,.55),.8),licht((.6,-88,5),200,(1.,.7,.4),.6)];girlande((.6,-97,3.6),(.6,-90.5,5.2),.4,9);schnee((0,-92,1),(24,26,12))
    g=G()    # Kielwasser
    for q in range(420):a=9*RR.random()**1.5;sd=RR.choice((-1,1));g.ell((.6+sd*(.55+.26*a)*RR.uniform(.55,1.1)+RR.gauss(0,.10),-97.3-a,.03),(RR.uniform(.04,.17)*(1.1-a/12),RR.uniform(.05,.22)*(1.1-a/12),.03),'snowm','#ffffff',8)
    KW=ob(g.mesh('kiel'));runde(lambda i,t:key(KW,i,T(0,3.0*t,.02)))
    fahrt(lambda u:(catm([(-4.6,-106.5,3.4),(-3.2,-104.8,3.5),(-1.6,-103.2,3.8)],u),(.4,-88,zw(4.6,5.2,u))),24)
if SHOT=='s1':      # irgendwo zwischen verschneiten Tannen glüht ein geheimer Erfolg
    SX,SY=30.,-34.;sz=zs(SX,SY)
    for k in range(26):
        a=k*2.4;r=3.2+.42*k*.75;x,y=SX+r*math.cos(a),SY+r*math.sin(a)
        if (abs(x-SX)<4.6 and y<SY-.5) or math.hypot(x-SX,y-SY)<2.2:continue
        ob(XT[k%3],T(x,y,zs(x,y)-.1,0,0,k,.85+.35*((k*7)%5)/4))
    m_,n4,b4,o4=newmat('medgold');n4.set(b4,'Base Color',(1.,.28,.0,1));n4.set(b4,'Metallic',.35);n4.set(b4,'Roughness',.22);n4.set(b4,'Emission Color',(1.,.45,.06,1));n4.set(b4,'Emission Strength',.30)
    e=_e();g=G();g.lathe([(.02,-.10),(.92,-.10),(1.02,-.06),(1.05,0),(1.02,.06),(.92,.10),(.86,.06),(.02,.05)],'gold','#ffcf4a',64);g.lathe([(.86,.06),(.86,.075),(.80,.075),(.80,.05)],'gold','#fff0a8',64);me=g.mesh('med');o=ob(me,T(0,0,0,math.pi/2),e);o.data.materials.clear();o.data.materials.append(m_);o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));ob(text('?',FT,1.45,.07,3,'#3a1000'),T(0,-.12,0,math.pi/2),e)
    ML=licht((SX,SY-1.2,sz+2.2),0,(1.,.70,.28),.5);licht((SX+3,SY-6,sz+4),120,(.6,.75,1.),1.5)
    def f(i,t):
        u=sm(.1,1.3,t);key(e,i,T(SX,SY,sz+zw(.35,2.15,u)+.07*math.sin(t*2.6),.06*math.sin(t*2),0,(1-u)*9.+.32*math.sin(t*1.5),zw(.55,1.,u)));ML.data.energy=50+170*u*(1+.12*math.sin(t*9));ML.data.keyframe_insert('energy',frame=i)
    runde(f);HOOK.append(funken((SX,SY-.3,sz+1.7),120,4,'#ffe28a',2.6,.5,2.4,.5,.03));schnee((SX,SY-4,sz-.2),(13,14,7))
    fahrt(lambda u:(catm([(SX-2.4,SY-10.5,sz+2.6),(SX-1.1,SY-7.6,sz+2.2),(SX,SY-5.6,sz+2.2)],sm(0,1,u)*.6+.4*u),(SX,SY,sz+zw(1.7,2.3,u))),24)
if SHOT=='e4':      # Gegenschuss: über die Schultern der fünf, vom Himmel kommt die Riesen-Pizza
    A=[human(None,*PAL[k],long=l,hat=h) for k,l,h in((6,False,True),(2,True,False),(1,True,True),(5,True,False),(9,False,True))];XY=[(-1.35,-22.6),(.0,-23.2),(1.4,-22.5),(-2.5,-23.6),(2.55,-23.5)]
    for k,J in enumerate(A):e=tafel(J,NN[k+5],FI);e.matrix_basis=T(0,0,1.99,0,0,math.pi)
    TP=2.78;VP=Vector((-4.0,15.5,-12.5));PZ=pizza(3.7);pp=lambda t:Vector((.1,-28.6,6.9))-VP*(TP-t)-Vector((0,0,.9*(TP-t)**2))
    spur(lambda t:pp(t)+Vector((0,0,1.4)),TP,lambda i:i/FPS,n,FPS,70,.05,1.2);feuerball(lambda t:pp(t)+Vector((0,-1.4,1.9)),TP,lambda i:i/FPS,n,FPS,False);PL=licht((0,0,0),900,(1.,.5,.18),1.5)
    def f(i,t):
        p=pp(t);key(PZ,i,Matrix.Translation(p)@T(0,0,0,-.95+.16*math.sin(t*4),.22*math.sin(t*3.1),0)@T(rz=t*2.6));PL.location=p+Vector((0,3.4,-1.));PL.keyframe_insert('location',frame=i);PL.data.energy=300+500*t;PL.data.keyframe_insert('energy',frame=i)
        for k,(J,(x,y)) in enumerate(zip(A,XY)):
            u=sm(.5+.1*k,.85+.1*k,t);w=sm(1.7,2.1,t);an(J,i,t,(x,y+.7*w*sm(1.8,2.7,t),zs(x,y)),.0,L=(zw(-.2,-2.5,u),0,-.12),R_=(zw(-.2,-2.5,u),0,.12),kopf=(-.42,0,.05*math.sin(t*6+k)),neig=-.22*w,hop=.10*abs(math.sin(t*9+k))*w)
    runde(f);schnee((0,-29,1.5),(18,16,9));licht((0,-19.5,5.),260,(1.,.85,.65),1.);HOOK.append(lambda f:setattr(sc.cycles,'transparent_max_bounces',14))
    fahrt(lambda u:((.15,-17.6-.35*u,3.05),(.1,-30.,zw(6.6,6.0,u))+beben(u*(n-1)/FPS,[2.2],.05,1.5) if 0 else Vector((.1,-30.,zw(6.9,6.1,u)))),20)
