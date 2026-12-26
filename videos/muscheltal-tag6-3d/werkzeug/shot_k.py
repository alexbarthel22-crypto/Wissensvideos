exec(open(HIER+'/vorspann6.py').read())
CY=HY-4.6
if SHOT=='k1':    # HOOK: Kamera steckt fast im Maul, Cappy brüllt, alle Lichter gehen an, die Hütten hüpfen
    H=markt(.16,feld=(-13,13,-15,-1.2));platzlicht(1.);J=cappy(dicht=1.15);TW=WO('H1','sie');key_=licht((-1.5,CY-3.4,2.3),150,(1.,.84,.66),.5)
    def f(i,t):
        a1=S_(0,.10,t)*(1-S_(2.02,2.24,t));a2=S_(TW-.03,TW+.08,t)*(1-S_(3.7,3.95,t));m=max(1.12*a1,1.2*a2)*(.93+.07*math.sin(t*44));zit=.02*math.sin(t*58)*(m>.5);sh=S_(TW,TW+.12,t)
        cap(J,i,t,(zit,CY,1.),0,maul=m if t>.02 else 1.12,kopf=(-.22*max(a1,a2)-.04,zit+.10*math.sin(t*5)*sh,.42*math.sin((t-TW)*11)*sh*(t<3.5)),braue=1.,trau=.75,lid=.0 if t<TW else .10,sq=-.06*max(a1,a2)+.10*math.exp(-abs(t-TW+.06)*22),hop=.30*max(0,math.sin((t-TW)*9.4))*sh*(t<3.35),ohr=2.5,blinz=False);blatt(J,i,t,1.4)
        hut_huepf(H,i,t,.30,.55)
        if t>1.9:hut_huepf(H,i,t,TW+.1,.7)
    runde(f);tropfen((0,CY-.75,1.95),.08,34,4.6);tropfen((0,CY-.75,1.95),TW,30,4.6,4)
    def k(u):
        t=u*(n-1)/FPS;w=1-math.exp(-max(0,t-.10)*4.6);d=1.02+1.30*w-.35*S_(1.0,2.2,t)-.45*S_(TW-.06,TW+.14,t)+.35*S_(3.3,4.,t);z=1.98+.10*w+.30*S_(TW-.1,TW+.2,t);b=.05*math.exp(-abs(t-TW)*5)+.022*(t<2.1)+.018*(t>TW)
        return (.55*w*math.sin(t*.7)+b*math.sin(t*63),CY-.52-d,z+b*math.cos(t*57)),(b*math.cos(t*49),CY-.3,2.0-.02*w+.16*S_(TW-.1,TW+.2,t))
    fahrt(k,24)
if SHOT=='k2':    # Panik: alle stürzen aus den Hütten, Cappy rennt im Kreis; dann nur noch das Blatt
    markt();platzlicht(1.);J=cappy(dicht=1.);L_=leute((0,1,2,3,4),(1,3));TG=WO('H2','geklaut')
    W=[((-3.4,1.2),(-2.3,-5.6),(-2.6,-11.)),((3.4,1.4),(2.6,-5.4),(2.9,-11.5)),((-1.1,3.6),(-1.0,.2),(-1.75,-2.0)),((1.3,4.2),(1.2,.4),(1.75,-1.9)),((-4.,2.),(-2.9,-1.6),(-3.0,-4.2))]
    OM,RR_,TE=2.55,1.22,3.05   # Kreis: Tempo, Radius, Ende; Blickrichtung ist immer die Laufrichtung, am Schluss bremst sie zur Kamera hin
    def weg(t):
        if t<TE:ph=-math.pi/2+OM*(t-TE);return RR_*math.sin(ph)+.35,RR_*math.cos(ph),ph+math.pi/2
        w=t-TE;v=OM*RR_;return -RR_+.35,-v*(1-math.exp(-6.5*w))/6.5,0.
    TK=lambda t:2.55*min(t,TE)+(2.55*(1-math.exp(-6.5*(t-TE)))/6.5 if t>TE else 0)
    ST=[]
    for q in range(9):
        for o in(.0,.5):
            tt=(q+1-o)/2.55
            if 0<tt<TE:x,y,a=weg(tt);ST.append((tt,(x+math.sin(a)*(-.55 if o==0 else .15),CY+y-math.cos(a)*(-.55 if o==0 else .15)),a))
    sandspritzer(ST)
    def f(i,t):
        for q,P in enumerate(W):
            ts=.10+.12*q;ue=2.7 if q<2 else 2.3;pt=[(ts,P[0]),(ts+ue*.55,P[1]),(ts+ue,P[2])];p=gehe(pt,t);d=gehe(pt,t+.06)-p;a=math.atan2(d.x,-d.y) if d.length>.004 else 0;steht=t>ts+ue-.1
            if not steht:panik(L_[q],i,t,(p.x,HY+p.y,1.),a,q*1.3,15.)
            else:steh(L_[q],i,t,(p.x,HY+p.y,1.),math.atan2(-p.x,p.y+4.6)*.0+(.5 if p.x<0 else -.5),L=(-2.5,1.5,0,.25),R_=(-2.5,1.5,0,-.25))
            mund(L_[q],i,t,trocken=False,lach=0,ruf=.8,angst=.9,off=1.,br=.02)
        x,y,a_=weg(t);v=(Vector(weg(t+.02)[:2])-Vector(weg(t-.02)[:2])).length/.04;k=min(1,v/2.2);z=S_(TE,TE+.3,t);ku=.16*(1-S_(TE-.15,TE+.15,t))
        galopp(J,i,t,(x,CY+y,1.),a_,TK(t),k=k,kurve=ku,maul=.85*(1-z)+.12*z,kopf=(-.06*(1-z)+.10*z,0,.10*math.sin(t*4)*(1-z)),braue=.9,trau=.9,blick=(.35*(1-z),.95*z),ohr=1.5,blinz=z>.5);blatt(J,i,t,1.2-1.05*z)
    runde(f)
    def k(u):
        t=u*(n-1)/FPS;s=S_(3.0,3.55,t);A=Vector((2.4*math.sin(.9-t*.42),CY-6.1+.25*t,2.85-.2*t));xe,ye,_=weg(t);B=Vector((xe,CY+ye-2.35-.05*t,2.62));return A.lerp(B,s),Vector((.25,CY+.3,1.75)).lerp(Vector((xe,CY+ye-.2,2.36)),s)
    fahrt(k,27)
if SHOT=='k3':    # „Keiner. Verlässt. Die Insel.“: drei harte Sprünge, mit jedem Wort gehen Lichter aus
    markt();platzlicht(1.);J=cappy(dicht=1.15);L_=leute((2,5,3,6),());W=[WO('C1',w) for w in('keiner','verl','die')];D_=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT']
    KF=[(0,1.)]
    for t,a,b_ in((W[0]+.02,1.,.62),(W[1]+.02,.62,.30),(W[2]+.02,.30,.05)):KF+=[(t-.04,a),(t,b_)]
    licht_dimm(D_,KF);neon_dimm(KF);key_=licht((-1.2,CY-2.0,.95+.35),95,(1.,.60,.28),.25);licht((1.8,CY+.9,3.2),260,(.45,.62,1.),.4)
    def f(i,t):
        cap(J,i,t,(0,CY,1.),0,maul=spr('C1',t)*.8,kopf=(.16,0,.10*math.sin(t*1.4)),braue=-1.,lid=.36,blick=(0,.12),blinz=False);blatt(J,i,t,.10)
        for q,L in enumerate(L_):
            p=((-.98,1.5),(1.02,1.7),(-1.75,2.7),(1.8,2.8))[q];sl=sum(math.exp(-((t-w-.12)*9)**2) for w in W);steh(L,i,t,(p[0],CY+p[1],1.),0,(.10+.10*sl,0,(.5 if p[0]<0 else -.5)*.5),-.04*sl,L=(-.7,1.9,0,.35),R_=(-.7,1.9,0,-.35),bL=(-.12-.1*sl,.2+.2*sl),bR=(-.12-.1*sl,.2+.2*sl));mund(L,i,t,lach=0,angst=1.,oh=.3,off=1.05,br=.022)
    runde(f)
    def k(u):
        t=u*(n-1)/FPS;q=sum(t>=w-.02 for w in W);E=[(2.5,1.72,.0),(2.5,1.72,.0),(1.85,1.62,-.30),(1.28,1.72,.14)][q];d=E[0]-.10*t;return (E[2],CY-.6-d,E[1]),(0,CY-.3,1.98-.02*q)
    fahrt(k,29)
