exec(open(HIER+'/vorspann8.py').read())
# „Huss, huss, huss“: Señor Smash schmettert genau auf jeden Schlag etwas an den Platz des Mondes. h1 hinter Smash, h2 näher am Himmel; k2: der Glückskeks
HITS=[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)] if SHOT!='k2' else [.62];OFF=1.94 if SHOT=='h2' else 0.;EXPO=.26;nachtstrand(1.25);X=smash();X['root'].parent=WU;SK=1.75;SP0=Vector((.60,1.15,0));KON=Vector((.62,1.7,3.75));licht3((0,7,5.),700,(.80,.66,1.),1.5);licht3((-3.,-3.,4.),240,(1.,.84,.66),1.)
J=cappy11(dicht=1.2);kra_=None
def flug(e,i,t,q,s0,s1,dreh=1.):   # Gegenstand q: kommt von der Seite, Treffer auf HITS[q], klatscht an den Himmel, wird vom nächsten weggestoßen
    h=HITS[q];w=t+OFF-h;sd=-1 if q%2 else 1;D=.17
    if w<-.30 or w>1.6:key(e,i,T(0,0,-90,s=.001));return
    if w<0:u=-w/.30;p=KON+Vector((sd*4.6*u,.6*u,-1.2*u+2.2*u*(1-u)));key(e,i,T(p.x,p.y,p.z,3*u*dreh,2.5*u*sd*dreh,0,s0))
    elif w<D:u=w/D;p=KON.lerp(SPOT,u);sq=1-S_(0,.4,u);key(e,i,T(p.x,p.y,p.z+2.5*math.sin(PI_*u),6*u*dreh,4*u*dreh,0,zw(s0,s1,u**1.3)*(1-.25*sq)))
    else:
        nx=(HITS[q+1]+D if q+1<len(HITS) else 99)-h;v=w-D;b=.30*math.exp(-v*11)*math.cos(v*34)
        if w<nx:key(e,i,T(SPOT.x,SPOT.y,SPOT.z,.05*math.sin(t*20),.10*math.sin(q*2)+.05*math.sin(t*17),0,(s1*(1+b),s1*(1+b),s1*(1-b))))
        else:a=w-nx;key(e,i,T(SPOT.x+sd*16*a,SPOT.y+4*a,SPOT.z+5*a-19*a*a,5*a,7*a*sd,0,s1))
def hieb(t):   # Schlägerarm: 1 am Treffer, dazwischen schnell zurück
    T_=t+OFF;nah=[h for h in HITS if h>=T_-1e-6];vor=[h for h in HITS if h<T_]
    a=S_(nah[0]-.085,nah[0],T_) if nah else 0.;b=(T_-vor[-1]) if vor else 9
    if b<.10:return 1+.8*b/.10
    if b<.17:return 1.8*(1-(b-.10)/.07)
    return a
def szeneh(L_,f2=None,blick=None):
    def f(i,t):
        for q,(e,s0,s1) in enumerate(L_):flug(e,i,t,q,s0,s1)
        u=hieb(t);tr=sum(math.exp(-max(0,t+OFF-h)*13)*(t+OFF>=h) for h in HITS);steh(X,i,t,(SP0.x-.42,SP0.y,hl(0,1.15)+.10*min(1,tr)),PI_-.10,(-.30,0,0),-.12+.22*min(1,u),SK,.12*min(1,tr),(-1.1-.6*(1-min(1,u)),.5,0,-.5),schlagarm(u),(-.25-.15*min(1,u),.25),(.22,.18),boden=False);smashlebt(X,i,t,0)
        cap(J,i,t,(-1.15,-.30,0),2.55,maul=.25+.5*min(1,tr),kopf=(-.42-.10*min(1,tr),0,-.25),braue=.9,ohr=1.5,hop=.07*min(1,tr));f2 and f2(i,t)
    runde(f)
if SHOT in('h1','h2'):
    def gr_(o):e=_e();o.parent=e;return e
    pz=pizza();pz.matrix_basis=T(0,0,0,PI_/2);ze=_e();pz.parent=ze;sn_=schneemann();sn_=ob(sn_) if hasattr(sn_,'polygons') else (sn_['root'] if isinstance(sn_,dict) else sn_);kt=kartoffel()['root'];ht=ob(hantel());pk=ob(paket(1.,.9,'#e3263a','#ffe14a'));sc_=scooter();sc_=ob(sc_) if hasattr(sc_,'polygons') else sc_;kr=krabbe()['root'];dn=doener_riesig(FT);dn=dn['root'] if isinstance(dn,dict) else dn[0] if isinstance(dn,(tuple,list)) else dn;ml=melone(.5);ml=ml if hasattr(ml,'matrix_basis') else ob(ml);fi=ob(fisch());OM=oma11();oe=_e();OM['root'].parent=oe
    AL=[(ze,.22,1.35),(waschmaschine(),.75,5.6),(gr_(ml),1.0,7.),(gr_(ht),.55,4.),(gr_(sn_),.45,2.8),(gr_(dn),.17,1.05),(gr_(kt),1.0,6.4),(gr_(pk),.8,6.),(gr_(kr),1.,7.),(gr_(sc_),.7,4.2),(gr_(fi),1.,6.),(oe,.55,3.6)]
    [setattr(e,'parent',WU) for e,_,_ in AL];bpy.context.view_layer.update();licht3((SPOT.x-6,SPOT.y-14,SPOT.z+4),16000,(1.,.92,.84),3.)
    for q,h in enumerate(HITS):HOOK.append(funken(L3(*KON),34,20+q,'#fff2b8',1.1,h-OFF,.45,1.,.035));HOOK.append(funken(L3(SPOT.x,SPOT.y-1.5,SPOT.z),34,50+q,('#ffe28a','#ff8ad0','#8fe0ff')[q%3],5.5,h-OFF+.17,.5,1.,.16))
    def f2(i,t):steh(OM,i,t,(0,0,-.9),0,(0,0,.1*math.sin(t*9)),0,1.,0,(-2.4,.3,0,-.6),(-2.4,.3,0,.6),(-1.2,.9),(-1.0,.7),boden=False)
    szeneh(AL,f2)
    beb=lambda t:sum(math.exp(-(t+OFF-h)*16)*math.sin((t+OFF-h)*75) for h in HITS if h<=t+OFF)
    kam((lambda t:((-.35+.25*t,-6.4+.25*t,1.25+.07*beb(t)),(.05,6,4.05+.03*beb(t)))) if SHOT=='h1' else (lambda t:((-.1,-3.9-.4*t,1.5+.06*beb(t)),(.0,10,6.05+.03*beb(t)))),23 if SHOT=='h1' else 27)
