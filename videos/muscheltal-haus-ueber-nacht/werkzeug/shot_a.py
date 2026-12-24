exec(open(HIER+'/leute.py').read());tag(-2.45,.50,4.6);EXPO=.18;dorfbau()
if SHOT in('a1','a3'):
    H=Haus(0,HY,2);I=ich();U=uwe();t0=.30 if SHOT=='a1' else -9;tu=2.72 if SHOT=='a1' else 1.30;TA=ob(tasse(),T(.055,-.15,-.50,1.15),I['armR']);TU=ob(tasse('#4db4ff'),T(.055,-.15,-.50,1.15),U['armR'])
    if SHOT=='a1':sandspritz(0,HY,t0,2.5,190,1,7.5)
    if SHOT=='a3':    # plattgedrückter Gartenstuhl
        g=G()
        for q in range(9):g.box((-1.0+q*.22,0,.05+.012*(q%2)),(.21,.85,.035),'cloth',['#ff5a5a','#fffaf0'][q%2],.01)
        for s in(-1,1):g.tube([(-1.25,s*.45,.05),(.2,s*.47,.09),(1.05,s*.42,.05)],.03,'wood','#c98548',8);g.tube([(-1.1,s*.4,.05),(-1.45,s*.75,.32)],.03,'wood','#c98548',8);g.tube([(.6,s*.44,.05),(.8,s*.8,.45)],.03,'wood','#c98548',8)
        ob(g.mesh('stuhl'),T(-1.75,HY-3.0,1.02,.05,0,-.25,1.25));stelle('UWE',2.35,HY-3.2,-.18,FI,s=1.0,w=1.9,sz=.42)
    def f(i,t):
        auf=sm(tu,tu+.16,t)*(1+.16*math.exp(-max(0,t-tu)*5)*math.sin(max(0,t-tu)*20));z0=H.an(i,t,t0,auf);z=z0+H.oben+zw(-1.75,-.62,min(1.1,auf))
        steh(U,i,t,(0,HY-.35,z),0,(.0,.06*math.sin(t*2),.10*math.sin(t*1.3)),0.,1.12,0.,L=(-2.65,.35+.35*math.sin(t*9),0,-.35),R_=(-1.35,1.05,0,-.1));mimik(U['F'],i,t,STARR,1.,1.05,(0,-.05),.01);key(U['tag'],i,T(-.235,-.03,.17,.0,.25*math.sin(t*5),0))
        if SHOT=='a1':
            hk=max(0,t-t0-.03);hz=max(0,1.35*hk-4.6*hk*hk) if hk<.30 else 0;um=sm(.55,.95,t)*(1-sm(1.55,1.95,t))+sm(tu+.12,tu+.4,t);steh(I,i,t,(-1.05,HY-6.4,1),.12,(-.05*um,0,-1.05*um),0.,1.,hz,R_=(-.95-.5*(hz>0),1.35,0,-.12),L=(-.10-.9*min(1,hz*6),.12,0,.06));mimik(I['F'],i,t,TROCKEN if t<t0 or t>.62 else dict(oh=.55,angst=.5,lach=0),1.,.80 if t<t0 or t>.62 else 1.1,(.10*um,0),0.)
        else:
            um=sm(.95,1.35,t);steh(I,i,t,(1.05,HY-5.6,1),-.35,(.16*(1-um)-.22*um,0,.42-.15*um),0.,1.,0.,L=(-.95*(1-um)-.1,.35*(1-um)+.1,0,.25),R_=(-.95,1.35,0,-.12));mimik(I['F'],i,t,TROCKEN,1.,.80,(-.05,-.10*(1-um)+.10*um),0.)
    runde(f)
    if SHOT=='a1':fahrt(lambda u:(Vector((.35-.15*u,HY-10.5+.5*u,2.25))+beben(u*n/FPS,[t0],.16,5),Vector((-.05,HY-3,zw(2.95,3.35,sm(.6,.8,u))))),25)
    else:fahrt(lambda u:((.25,HY-9.7+.2*u,zw(2.0,2.4,sm(.3,.55,u))),(zw(-.35,.10,sm(.3,.55,u)),HY-3,zw(2.15,3.5,sm(.32,.56,u)))),25)
if SHOT=='a2':     # nichts gehört, nichts gesehen, nichts gesagt
    A=[human(None,*PAL[k],long=l,wer=w) for k,l,w in((0,True,'f1'),(1,False,'m1'),(2,True,'f3'))];[beuge(J) for J in A];TS=[.05,.98,1.35];HA=Haus(0,HY,2)
    def f(i,t):
        HA.an(i,t)
        for k,(J,x) in enumerate(zip(A,(-.92,0,.92))):
            u=sm(TS[k],TS[k]+.16,t);P=[((-1.75,1.95,0,.42),(-1.75,1.95,0,-.42)),((-1.75,1.75,.55,0),(-1.75,1.75,-.55,0)),((-1.0,1.9,-.55,0),(-1.0,1.9,.55,0))][k];m=lambda q,s:tuple(zw(a,b,u) for a,b in zip((-.1,.12,0,.06*s),q))
            steh(J,i,t,(x,HY-6.2,1),0,(.03,.10*u*(k-1) if k!=2 else .22*u,0),0.,1.,.03*u*(k==2),L=m(P[0],1),R_=m(P[1],-1));mimik(J['F'],i,t,dict(lach=.1,oh=.25*u*(k==0),angst=.35*u),1.,.92,(.35*math.sin(t*3+k)*(k!=1),0),.01)
    runde(f);fahrt(lambda u:((.0,HY-10.3+.35*u,2.35),(0,HY-6,2.12)),27)
if SHOT=='a4':     # Uwe ganz nah, Preisschild pendelt am Ohr
    H=Haus(0,HY,2);H.an(-1,0);H.an(n,3);U=uwe();I=ich()
    def f(i,t):
        steh(U,i,t,(-.12,HY-4.6,1),.0,(0,.05*math.sin(t*1.4),.06*math.sin(t*1.1)),0.,1.,0.,L=(-.10,.12,0,.05),R_=(-1.9,1.3+.5*math.sin(t*8)*(t<1.5),0,.35));mimik(U['F'],i,t,STARR if t<1.75 else dict(lach=1.,auf=.05),1.,1.05,(.55*sm(1.8,2.1,t)*(1-sm(2.5,2.7,t)),0),.01);key(U['tag'],i,T(-.235,-.03,.17,0,.42*math.exp(-max(0,t-1.55)*.9)*math.sin((t-1.55)*7)*(t>1.55)+.06*math.sin(t*3),0))
        u=sm(1.45,1.8,t);steh(I,i,t,(zw(1.75,.66,u),HY-4.85,1),-.55,(.10,-.12*u,.35),.05,1.,0.,L=(-.1,.1,0,0));mimik(I['F'],i,t,TROCKEN,1.,.70,(-.30,-.16),0.)
    runde(f);fahrt(lambda u:((.18,HY-zw(7.4,6.75,sm(.35,.6,u)),2.55),(.18,HY-4.6,2.38)),30)
if SHOT=='a5':     # Haus falsch rum, mitsamt Rasen
    gr=1.05;M0=T(0,HY,1+gr*3.62)@T(rx=math.pi,rz=math.pi)@T(s=gr);w,d=kokoshuette(3,True);E=_e(M0);ob(w,None,E);ob(d,None,E);g=G();r=3.9;g.lathe([(.02,.0),(r*.96,.0),(r,-.10),(r*.93,-.40),(r*.55,-.72),(.02,-.85)],'stone','#7a5230',60);g.lathe([(.02,.03),(r*.9,.03),(r*1.0,-.02),(r*1.01,-.14),(r*.97,-.16)],'matte','#6fb544',60);ob(g.mesh('scholle'),None,E)
    TT=[tuft(k,300,1.0,.24) for k in(1,2)];rr=random.Random(9);[ob(TT[q%2],T((q_:=rr.uniform(2.5,3.6))*math.cos(a_:=rr.uniform(-.4,3.5)),q_*math.sin(a_),.02,0,0,q),E) for q in range(18)]
    A=[human(None,*PAL[k],long=l,wer=v,scale=s) for k,l,v,s in((4,False,'m2',1.),(5,True,'f1',.97),(9,False,'m3',.66))];[beuge(J) for J in A];I=ich();F_=_e(None,E);[setattr(J['root'],'parent',F_) for J in A];b,tt=schild('FAM. KRAUSE',FI,w=2.7,sz=.34);Q=T(1.75,-3.1,.02,0,0,.0,.72);ob(b,Q,E);ob(tt,Q@T(0,-.06,.72,math.pi/2),E)
    def f(i,t):
        key(E,i,Matrix.Translation((0,0,.03*abs(math.sin(t*1.8))))@M0@T(ry=.02*math.sin(t*1.8)))
        for k,(J,x) in enumerate(zip(A,(-1.35,-.35,.62))):
            ww=t*7+k;steh(J,i,t,(x,-2.95,.02),0,(-.15,.08*math.sin(t*2+k),0),0.,(1.,.97,.66)[k],0.,L=(-.10,.12,0,.06) if k!=2 else(-2.6,.3+.4*math.sin(ww),0,-.3),R_=(-2.6,.3+.4*math.sin(ww),0,.3));mimik(J['F'],i,t,STARR,1.,1.,(0,-.1),.01)
        u=sm(1.9,2.6,t);steh(I,i,t,(1.35,HY-6.5,1),math.pi-.25,(-.42,0,0),-.03,1.,0.);key(I['head'],i,T(0,0,1.2,-.34,.75*u,.1));mimik(I['F'],i,t,TROCKEN,1.,.85)
    runde(f);fahrt(lambda u:((.55,HY-12.0+.6*u,2.15),(.0,HY-3,3.3)),24)
if SHOT=='a6':     # Oma grüßt jeden Busch
    O=oma();BU=[(ob(bush(k)),x,y) for k,x,y in((1,-1.55,-5.6),(3,.35,-5.3),(2,2.25,-5.5))];HA=Haus(0,HY+2,2);HA.an(-1,0);HA.an(n,3)
    for o,x,y in BU:o.matrix_basis=T(x,HY+y,1.02,0,0,x,1.0)
    def f(i,t):
        xs=[(-1.95,0),(-1.95,.95),(-.05,1.55),(-.05,9)];x=-1.95+1.9*sm(1.05,1.70,t)+1.85*sm(2.55,3.2,t);geh=(1.05<t<1.70)or t>2.55;gr=max(sm(.15,.35,t)*(1-sm(.85,1.05,t)),sm(1.75,1.95,t)*(1-sm(2.4,2.55,t)));y=HY-6.75
        ph=t*13;steh(O,i,t,(x,y,1),-math.pi/2*0+ (1.15 if geh else 2.55),(.35*gr,0,.0),.42*gr,.95,.02*abs(math.sin(ph))*geh,L=(-.28,.25,0,.05),R_=(zw(-.2,-2.3,gr),zw(.2,.55+.45*math.sin(t*13),gr),0,-.1));mimik(O['F'],i,t,dict(lach=1.,auf=.3*gr),1.,.9)
        if geh:glied(O,i,'legL',.45*math.sin(ph),.2);glied(O,i,'legR',-.45*math.sin(ph),.2)
        key(O['root'],i,T(x,y,1+.02*abs(math.sin(ph))*geh,0,0,zw(.95,1.35,1) if geh else 1.0+0*gr,.95))
        for k,(o,bx,by) in enumerate(BU):w=t-(0.55,2.05,9)[k];key(o,i,T(bx,HY+by,1.02,0,.10*math.exp(-w*3)*math.sin(w*22) if w>0 else 0,bx))
    runde(f);fahrt(lambda u:((zw(-.6,.35,u),HY-11.4,2.1),(zw(-.6,.5,u),HY-5.6,1.95)),27)
if SHOT in('a7','a8'):
    P_=postbote();g=G();g.box((0,0,.24),(.62,.26,.44),'cloth','#c98a3a',.06);g.box((0,-.13,.34),(.64,.05,.26),'cloth','#a86a28',.03);g.ell((0,-.165,.26),.03,'gold','#ffcf5a',10);TB=ob(g.mesh('tasche'));g=G();g.box((0,0,0),(.30,.21,.008),'matte','#fffdf6',.002);g.tube([(-.15,.105,.006),(0,-.01,.007),(.15,.105,.006)],.003,'matte','#c9bfae',4);g.ell((0,0,.006),(.025,.025,.004),'shell','#d3203a',10);BR=g.mesh('brief')
if SHOT=='a7':
    H=Haus(0,HY,2);H.an(-1,0);H.an(n,3);rr=random.Random(2);BL=[(ob(BR),rr.random()*6.28,rr.uniform(.6,2.4),rr.uniform(2.2,4.6),rr.random()*6) for _ in range(34)];tw=.42
    def f(i,t):
        u=sm(.10,tw,t);geh=sm(.72,.95,t);ph=t*15;x=.0+3.6*max(0,t-.8);steh(P_,i,t,(x,HY-6.2,1),1.35*geh,(.15-.25*geh,0,0),.35*(u if t<tw else math.exp(-(t-tw)*7))*(1-geh),1.,.04*abs(math.sin(ph))*geh,L=(-2.6+2.4*u if geh<.1 else -.5*math.sin(ph),.2+.5*geh,0,.0),R_=(-2.6+2.4*u if geh<.1 else .5*math.sin(ph),.2+.5*geh,0,.0))
        if geh>.1:glied(P_,i,'legL',.75*math.sin(ph),.4*max(0,math.cos(ph)));glied(P_,i,'legR',-.75*math.sin(ph),.4*max(0,-math.cos(ph)))
        mimik(P_['F'],i,t,dict(angst=1.,ruf=.35*(t<1.),lach=0),1.,.75,(0,0),0.);key(TB,i,T(0,HY-6.2-.62*math.sin(u*2.4),1+2.35*(1-u**2) if u<1 else 1,.3*(1-u),0,.1,(1.2,1.2,1.2*(1-.35*math.exp(-max(0,t-tw)*9)*(t>=tw)))))
        for o,a,v,h,p in BL:
            w=t-tw
            if w<0:key(o,i,T(0,HY-6.8,1.2,s=.001));continue
            z=max(1.02,1.4+h*w-3.1*w*w);key(o,i,T(v*w*math.cos(a)*1.2,HY-6.8+v*w*math.sin(a),z,3*w+p if z>1.03 else 0,2.4*w if z>1.03 else 0,p+w))
    runde(f);fahrt(lambda u:(Vector((.25,HY-10.6,1.75))+beben(u*n/FPS,[tw],.06,9),(.25,HY-6,2.05)),27)
if SHOT=='a8':     # am nächsten Morgen: Postbote mit Schleife geliefert
    H=Haus(0,HY,1);t0=.12;ta=.80;sandspritz(0,HY,t0,2.5,170,5,7.);E=_e();g=G();k=1.18;R_0=2.2*k
    prof=[(2.2*math.sin(math.pi*(.13+.87*u))**.86+.05,3.3*(1-math.cos(math.pi*(.13+.87*u)))/2-.12) for u in[i/26 for i in range(24)]]
    for a0 in(-math.pi/2+.42,math.pi/2-.42,):
        for s in(1,):g.add([(p*math.cos(a0+w),p*math.sin(a0+w),z) for p,z in prof for w in(-.10,.10)],[(2*q,2*q+1,2*q+3,2*q+2) for q in range(len(prof)-1)],'shell','#e3263a')
    fl=lambda z:float(np.interp(z,[p[1] for p in prof],[p[0] for p in prof]));g.add([(fl(z)*math.cos(a),fl(z)*math.sin(a),z) for z in(1.98,2.26) for a in[q/60*math.tau for q in range(60)]],[(q,(q+1)%60,60+(q+1)%60,60+q) for q in range(60)],'shell','#e3263a');y=-fl(2.1)-.10
    for s in(-1,1):g.tube([(0,y,2.12),(s*.45,y-.12,2.50),(s*.88,y-.02,2.38),(s*.80,y-.02,2.0),(s*.35,y-.08,1.98),(0,y,2.12)],[.10,.17,.19,.18,.15,.10],'shell','#ff4458',12);g.tube([(0,y,2.1),(s*.25,y-.1,1.75),(s*.42,y-.04,1.35)],[.10,.12,.13],'shell','#e3263a',10)
    g.ell((0,y-.08,2.12),(.19,.15,.18),'shell','#ff6a78',16);ob(g.mesh('schleife'),None,E);TB.matrix_basis=T(0,0,-40)
    def f(i,t):
        auf=sm(ta,ta+.14,t)*(1+.18*math.exp(-max(0,t-ta)*5)*math.sin(max(0,t-ta)*20));z0=H.an(i,t,t0,auf);u=t-t0;q=.16*math.exp(-u*6)*math.cos(u*24) if u>0 else 0;key(E,i,T(0,HY,z0 if u>0 else -6,0,0,0,(k*(1-q*.5),k*(1-q*.5),k*(1+q))));z=z0+H.oben+zw(-1.75,-.60,min(1.1,auf))
        steh(P_,i,t,(0,HY-.35,z),0,(0,.12*sm(1.2,1.5,t),0),0.,1.12,0.,L=(-.9,1.9,0,-.2),R_=(-.9,1.9,0,.2));mimik(P_['F'],i,t,dict(angst=.75,lach=0,oh=.25*(t<1.3)),1.,.95 if t<1.35 else .72,(0,0),0.)
    runde(f);fahrt(lambda u:(Vector((.35,HY-10.2+.5*u,2.5))+beben(u*n/FPS,[t0],.12,6),(0,HY-3,3.35)),25)
