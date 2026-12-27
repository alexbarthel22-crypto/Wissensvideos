exec(open(HIER+'/vorspann7.py').read())
# Coco Bay: frosiafrosiafrosia schaut sehnsüchtig – ZACK – Schürze, Tablett und ein wackelnder Turm aus Kokosnüssen
tag(-2.45,.60,4.8);IN=insel();sandflaeche(IN,-7.5,7.5,HY-13.2,HY-1.2,lambda X,Y:1.+.0*X);meer();dorf(keep=lambda x,y:-98<y<-52 and abs(x)<60 and not(abs(x)<9 and y<-90));CY=HY-3.4;cocobay(FT).location=(0,HY+1.2,1.);PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k,.95)) for k,(x,y) in enumerate(((-5.9,.4),(6.0,.2),(-9.,3.),(9.4,2.5)))]
TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(4.6,9.5),HY-rr.uniform(-1.6,3),.99,0,0,q)) for q in range(40)]
TZ=WO('W2','zack');TW=WO('W2','schon');A=figur(0,'frosiafrosiafrosia');B=figur(0,'frosiafrosiafrosia',z=1.99);schuerze(B,'#12a3a0');B['taghoch']=0;K=krabbe();G2=[figur(k,NN,k==8) for k,NN in((8,'nxemi.blk'),(5,'l4n4.2202'))];X=schatten()
g=G();g.lathe([(.001,0),(.40,0),(.44,.045),(.41,.035),(.001,.02)],'gold','#ffd77a',36);TB=ob(g.mesh('tablett'));NU=[]
for q in range(11):g=G();kokos(g,(0,0,0),BUNT[q%5]);NU.append(ob(g.mesh('nuss')))
wolke((0,CY-.2,1.8),TZ-.08,30,3,'#c8fff4',.42,.55,1.5);sterne((0,CY-.8,2.2),TZ,40,4,3.2);licht((-2.4,CY-3.,3.2),90,(1.,.86,.7),.6)
def f(i,t):
    w=t-TZ
    if w<0:steh(A,i,t,(0,CY,1.),math.pi-.70+.10*math.sin(t*2),(-.16,.14*math.sin(t*2),.62),L=(-1.75,1.6,0,-.3),R_=(-1.75,1.6,0,.3));mund(A,i,t,trocken=False,lach=.7,oh=.3,off=1.1,br=.02);weg_(B,i)
    else:weg_(A,i)
    sw=.13*math.sin(t*4.4)*S_(TZ,TZ+.4,t);x=.30*S_(TZ-.01,TZ,t)+.13*math.sin(t*4.4-.9)*S_(TZ+.2,TZ+.6,t);nk=0
    if w>=0:
        p=1+.20*math.exp(-w*8)*math.cos(w*26);steh(B,i,t,(x,CY,1.),.0,(-.22*S_(.1,.5,w),0,.30+.12*math.sin(t*4.4)),.03,p,0,(-1.35,1.05,0,-.75),(-1.9-.3*math.sin(t*9),.8,0,.55),bL=(-.18*math.sin(t*4.4),.25+.2*max(0,math.sin(t*4.4))),bR=(.18*math.sin(t*4.4),.25+.2*max(0,-math.sin(t*4.4))),roll=.05*math.sin(t*4.4));mund(B,i,t,trocken=False,lach=.9,oh=.35,off=1.12,br=.02)
    bpy.context.view_layer.update();HP=B['k_armL'][0].matrix_world@Vector((0,-.06,-.27));M=T(HP.x,HP.y-.06,HP.z+.07+(.0 if w>=0 else -60),0,sw*.35,0);key(TB,i,M);P=M@Vector((0,0,.04));an_=0.
    for q,o in enumerate(NU):
        e=0 if q in(0,1,2) else 1;ta=TZ+.02+.07*q;d=S_(ta-.16,ta,t)
        if q<3:key(o,i,M@T((-.17,.17,0)[q],(.08,.08,-.17)[q],.04)@T(s=1. if w>=0 else .001));Z=M@Vector((0,0,.30))
        else:an_=sw*(.20+.085*(q-2));Z=Z+Vector((math.sin(an_)*.265,0,math.cos(an_)*.265));fz=(1-d)*3.2;key(o,i,T(Z.x-math.sin(an_)*.265,Z.y,Z.z-.265+fz,0,an_,0,1. if t>ta-.16 else .001))
    for q,Z_ in enumerate(G2):s=(-1,1)[q];up=S_(TZ+.1,TZ+.35,t);steh(Z_,i,t,(s*1.75,CY+.65,1.),-s*.75,(-.35*up,0,0),dz=.10*abs(math.sin(t*8+q))*up,L=(-.3-2.3*up,.5,0,-.2),R_=(-.3-2.3*up,.5,0,.2));mund(Z_,i,t,trocken=False,lach=.9*(1-up)+.3,oh=.9*up,off=1.05)
    kra(K,i,t,(1.9-.75*t,CY-1.15,1.),-math.pi/2+.4,1.,arm=.8);s=t;steh(X,i,t,(-4.2+1.5*t,HY-1.45,1.),math.pi/2,(0,0,.4*math.sin(t*5)),.15,L=(-1.,.9,0,.1),R_=(-1.,.9,0,-.1),bL=(-.35-.5*math.sin(t*10),.6),bR=(-.35+.5*math.sin(t*10),.6));mund(X,i,t)
runde(f)
def k(u):t=u*(n-1)/FPS;z=S_(TZ-.08,TZ+.14,t);b=.05*math.exp(-abs(t-TZ-.05)*7);v=S_(TZ+.2,TZ+1.1,t);return (-.9+1.2*u+b*math.sin(t*60),CY-4.6-.9*v,2.05+.35*v+b*math.cos(t*55)),(.05,CY,2.0+.75*v)
fahrt(k,28)
