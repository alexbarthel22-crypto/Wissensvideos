exec(open(HIER+'/vorspann6.py').read())
def flohmarkt(mitte=True):
    H=markt(baum=True);platzlicht(1.);[setattr(stand(*c,None,3.0,w,s),'matrix_basis',T(x,HY+y,1.,0,0,a)) for c,w,s,x,y,a in((('#e3263a','#fff6e8'),'kram',1,-2.55,-3.4,math.pi/2-.1),(('#2f9e5a','#fff6e8'),'kram',2,2.6,-3.1,-math.pi/2+.1),(('#3f8fe0','#fff6e8'),'kram',3,-2.75,-7.0,math.pi/2-.05),(('#f2b52e','#fff6e8'),'kram',4,2.8,-6.8,-math.pi/2+.05))]
    lichterkette((-2.2,HY-5.2,3.6),(2.2,HY-5.0,3.6),.5,11,r=.075);lichterkette((-2.2,HY-1.6,3.9),(2.2,HY-1.6,3.9),.5,11,r=.075)
if SHOT=='o1':    # quer durch den Gebäckstand: Muffins fliegen in Zeitlupe auf die Kamera zu
    flohmarkt();X=schatten();RO=tuningroller();FL=flammen(RO);TB=WO('S3','vorsicht')-.05;YT=HY-6.2;ST=stand('#ff5d8f','#fff6e8','GEBÄCK',2.7,'tisch');L_=leute((4,5),(4,));zl=lambda t:t if t<TB+.12 else TB+.12+(t-TB-.12)*.42
    MU=[];rr=random.Random(6)
    for q in range(34):x=rr.uniform(-1.2,1.2);z=1.92+.27*(q%3);MU.append((ob(muffin(q)),Vector((x*.9,YT+rr.uniform(-.25,.2),z)),Vector((x*1.1+rr.gauss(0,.7),-rr.uniform(1.2,5.2),rr.uniform(3.,6.4))),Vector((rr.uniform(-7,7),rr.uniform(-7,7),rr.uniform(-5,5)))))
    def f(i,t):
        w=zl(t)-TB;y=HY+6.-(12.2)*(t/TB) if t<TB else YT-7.5*w;z=1.+1.0*S_(TB-.24,TB,t) if w<0 else 2.+3.2*w-3.2*w*w;rx=0 if t<TB-.05 else -.35+.55*w;M=T(.1,y,z,rx,0,0,1.15);key(RO,i,M);rollerfahrt(X,i,t,(0,0,0),0,0,1.);key(X['root'],i,M@T(0,0,.18,s=.92));key(FL,i,T(0,.60,.13,s=(1,1.1+.25*math.sin(t*60),1)))
        wk=max(0,t-TB);k=min(1,wk*12)*math.exp(-wk*3.2);key(ST,i,T(0,YT-.10*S_(TB,TB+.2,t),1.+.10*abs(math.sin(wk*13))*k,.20*math.sin(wk*13)*k,0,.05*math.sin(wk*9)*k))
        for o,p,v,r in MU:
            if w<0:key(o,i,T(p.x,p.y,p.z-.02,0,0,p.x*9))
            else:q=p+v*w+Vector((0,0,-4.5*w*w));key(o,i,T(q.x,q.y,max(1.03,q.z),r.x*w,r.y*w,r.z*w))
        for q,L in enumerate(L_):s=(-1,1)[q];e=S_(TB-.55,TB-.1,t);steh(L,i,t,(s*(.62+.72*e),YT+.95+.25*e,1.),.2*s,(-.1,0,0),-.25*e,L=(-2.5*e-.2,.4,0,-.3),R_=(-2.5*e-.2,.4,0,.3),dz=.18*math.sin(math.pi*e));mund(L,i,t,lach=.4*(1-e),ruf=.9*e,off=1.05,br=.02)
    runde(f);fahrt(lambda u:((.15,HY-11.0-.3*u,1.75),(0,HY-6.,2.25+.45*S_(.4,.7,u))),27)
if SHOT=='o2':    # Huss! Huss! HUSS! – Tauben räumen die Muffins von Cappy ab
    flohmarkt();J=cappy(blatt=False,dicht=1.1);CY=HY-6.;Wt=[x['start']-C_ for z in TI['lines'] if z['id']=='C4' for x in z['words']];TA=[guenther() for _ in range(3)];mk=ob(muffin(0),T(0,.03,.335,.10),J['head']);ob(muffin(3),T(0,.42,1.03,0,.1,0),J['body']);ob(muffin(4),T(.17,.60,.95,0,.35,0),J['body'])
    g=G();[g.ell((.0+.05*math.sin(q*2),-.47+.01*q,.085+.012*q),(.05,.03,.026),'shell','#ff9fc8',14) for q in range(3)];ob(g.mesh('sahne'),None,J['head'])
    [ob(muffin(q),T(x,CY+y,1.05,1.45,0,q)) for q,(x,y) in enumerate(((-.9,-1.5),(.8,-1.7),(-.35,-2.0),(1.25,-.7),(-1.3,-.4),(.3,-1.45)))]
    PO=[(-.74,-.85,1.0,.45),(.76,-.80,1.0,-.50),(0,.50,2.22,.0)]
    def f(i,t):
        st=[math.exp(-((t-w-.10)*11)**2) for w in Wt];s=sum(st);v=[-1,1,0][sum(t>=w-.05 for w in Wt)-1] if t>Wt[0]-.05 else 0;fz=S_(Wt[2]+.02,Wt[2]+.62,t)
        cap(J,i,t,(0,CY,1.),0,maul=max(spr('C4',t),1.05*s),kopf=(.04-.10*st[2],.10*v*s,.55*v*S_(0,.12,s)*(t<Wt[2]) -.0),braue=-1.,lid=.22,blick=(.6*v,-.2) if t<Wt[2] else (0,.5),hop=.16*st[2],sq=-.05*s,ohr=2,blinz=False)
        for q,(x,y,z,a) in enumerate(PO):
            sc=[st[0],st[1],st[2]][q]*(1-fz);fw=fz>0;fl=math.sin(t*30+q);d=(-1,1,.15)[q];gan(TA[q],i,t,(x+d*(.18*sc+1.3*fz),CY+y+.9*fz,z+.10*sc+2.2*fz**1.3),a*(1-fz)+d*1.2*fz,.62,schnabel=.8*sc+.5*fz,lid=.15,wut=.3,fl=((.15+.9*sc+(1.1+.8*fl)*(fz>0),.1),)*2,kopf=(.45*max(0,math.sin(t*9+q*2))*(1-sc)*(not fw),0,0),hop=0)
    runde(f);fahrt(lambda u:((.25-.35*u,CY-3.85+.25*u,2.05),(0,CY-.2,1.98)),29)
