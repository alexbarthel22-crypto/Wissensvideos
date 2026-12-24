# „Huss, huss, huss“: jeder Schlag sitzt auf dem Sound (Szene h1+h2 = 4,0 s, Sound-Schleife 1,94 s ab 0,025 s)
src=open(HIER+'/shot_n.py').read();exec(src[:src.index("if SHOT in('n1','n2')")])
HITS=[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)];OFF=0. if SHOT=='h1' else 2.
def hieb(t):   # 0 = ausgeholt, 1 = Aufschlag
    T_=t+OFF;v=0.
    for h in HITS:v=max(v,sm(h-.085,h,T_) if T_<h else math.exp(-(T_-h)*9.))
    return v
def zahl(t):return sum(t+OFF>=h for h in HITS)
def ramme(J,i,t,p,a,s=1.,ph=0.):
    q=hieb(t-ph);key(J['root'],i,T(p[0],p[1],p[2]+.10*(1-q)*(1 if t+OFF>0 else 0),.10*(1-q)-.0,0,a,(s*(1+.05*q),s*(1+.05*q),s*(1-.07*q))));key(J['body'],i,T(0,0,0,-.05+.09*q));key(J['head'],i,T(0,-.24,.92,-.42+.92*q,0,0))
    for l,e in zip(J['lid'],J['lp']):key(l,i,T(*e,s=1.06 if q>.72 else .001))
def pfosten():g=G();g.lathe([(.01,-1.2),(.12,-1.2),(.13,.0),(.115,.03),(.01,.035)],'wood','#c98a4a',20);g.lathe([(.135,-.12),(.14,-.09),(.135,-.06)],'gold','#ffcf5a',20);return g.mesh('pfosten')
dorfbau(True,False);PF=pfosten()
if SHOT=='h1':
    CH=capy(True);C1=capy();CL=[(C1,-1.75,1.5),(klon(C1),1.75,1.5),(klon(C1),-2.9,3.2),(klon(C1),2.9,3.2),(klon(C1),0,3.6)];Y0=HY-3.8;PO=ob(PF);PQ=[ob(PF) for _ in CL];licht((-1.8,Y0-3.4,3.4),190,WARM,.5);licht((2.4,Y0-2.8,3.),130,(.75,.85,1.),.5);licht((0,Y0+1.6,3.4),200,WARM,.5)
    def f(i,t):
        ramme(CH,i,t,(0,Y0,1),0,1.05);k=zahl(t);key(PO,i,T(0,Y0-.86,1.98-.055*k));[(ramme(J,i,t,(x,Y0+y,1),-.10*np.sign(x),.95),key(P,i,T(x-.08*np.sign(x),Y0+y-.80,1.88-.05*k))) for (J,x,y),P in zip(CL,PQ)]
    runde(f);fahrt(lambda u:(Vector((-2.35+.5*u,Y0-zw(3.5,4.1,u),2.45))+beben(u*n/FPS,HITS[:6],.035,11),(.05,Y0-.45,1.72)),30)
if SHOT=='h2':     # bei jedem Huss schießt eine Hütte hoch, der Busch-Mann macht mit
    C1=capy();CL=[(C1,-1.55,-5.0),(klon(C1),0,-5.3),(klon(C1),1.55,-5.0),(klon(C1),-2.5,-3.4),(klon(C1),-.8,-3.5),(klon(C1),.8,-3.5),(klon(C1),2.5,-3.4)];PQ=[ob(PF) for _ in CL];HP=[(-2.75,.6),(2.75,.6),(0,1.0),(-3.3,5.4),(3.3,5.4),(0,6.0)];HH=[Haus(x,HY+y,k%5+1,.74 if y<4 else 1.0) for k,(x,y) in enumerate(HP)];I=ich();B=busch(2.35,HY-6.5,2,1.2);licht((0,HY-9.,4.6),420,WARM,.8);licht((-4,HY-2,4.5),220,(.6,.75,1.),.6);licht((4,HY-2,4.5),220,WARM,.6)
    SN=[]
    for nm,(x,y) in zip(['@fxnna42', '@j7summ3r', '@val3n14tina', '@lionaaa013', '@nurmalgucken24', '@swg.seliii'],HP):e=_e();b,tt=schild(nm,FI,w=2.5,sz=.36);ob(b,None,e);ob(tt,T(0,-.06,.72,math.pi/2),e);SN.append((e,x,y))
    def f(i,t):
        for q,(e,x,y) in enumerate(SN):
            u=t-HITS[6+q]+OFF+.03;v=0 if u<0 else 1-math.exp(-u*17)*math.cos(u*15);key(e,i,T(x,HY+y-1.75,3.05 if y<4 else 4.45,0,0,0,(max(.001,(.98 if y<4 else 1.18)*v),)*3))
        k=zahl(t);[h.an(i,t,HITS[6+q]-OFF-.03) for q,h in enumerate(HH)];q=hieb(t)
        for (J,x,y),P in zip(CL,PQ):ramme(J,i,t,(x,HY+y,1),0,.86);key(P,i,T(x,HY+y-.72,1.80-.05*(k-6)))
        steh(I,i,t,(1.95,HY-6.45,.74+.10*(1-q)),-.15,(-.25+.60*q,0,.0),0.,1.);mimik(I['F'],i,t,dict(oh=.9*q,lach=0,angst=.2),1.,.95-.5*q,(-.2,0),0.);key(B,i,T(1.95,HY-6.5,1.,.06*q,0,0,1.2*(1-.04*q)))
    runde(f);fahrt(lambda u:(Vector((.25-.25*u,HY-12.4-.5*u,zw(3.0,3.5,u)))+beben(u*n/FPS,[h-OFF for h in HITS[6:]],.07,10),(.1,HY-3.2,zw(2.5,2.9,u))),25)
