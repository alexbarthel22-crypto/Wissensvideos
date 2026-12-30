exec(open(HIER+'/vorspann8.py').read())
# n1: freier Platz neben deiner Hütte, n2: die Hütte der Freunde plumpst daneben
HH=strasse();A,H=HH[9],HH[8];[hlicht(h,[(-1,.9)],70) for h in HH[:8]];HH[7]['root'].location.x=6.6;HH[6]['root'].location.x=-6.6;PA=Vector((-1.62,-85.5,1.));PB_=Vector((1.72,-85.5,1.));SK=.80
A['root'].location=PA;A['root'].rotation_euler=(0,0,.10);A['root'].scale=(SK,)*3;A['licht'].location=PA+Vector((0,-.4,1.5));hlicht(A,[(-1,1.)],80);TS=(WO('N1','stehen')-.04) if SHOT=='n2' else 9;H['licht'].location=PB_+Vector((0,-.4,1.5));hlicht(H,[(-1,0.),(TS+.10,0.),(TS+.14,1.1)],80);S1=namenszug('dein.name',.80);S2=namenszug('dein.freund',.80)
rr=random.Random(9);schwarm([(rr.uniform(-9,9),rr.uniform(-78,-55),rr.uniform(8,24),rr.uniform(.6,1.),q) for q in range(20)],.5);J=cappy(dicht=1.5);licht((-1.8,-91.6,3.3),190,(1.,.86,.70),.6);licht((3.4,-90.,3.8),130,(.42,.56,1.),.8);PF=_e();g=G();g.tube([(0,0,1.75),(0,0,.42)],.10,'shell','#ff2f7d',14);g.lathe([(.001,0.),(.30,.46),(.001,.46)],'shell','#ff2f7d',24);ob(nurmat(g.mesh('pfeil'),neon('#ff3f8d',2.2)),None,PF);RI=_e();g=G();g.tube([(1.35*math.cos(a),1.35*math.sin(a),0) for a in(k/60*math.tau for k in range(60))],.05,'glow','#fff',8,closed=True);ob(nurmat(g.mesh('platz9'),neon('#ffd23f',4.)),None,RI)
if SHOT=='n2':HOOK.append(funken((PB_.x,-87.6,1.2),130,5,'#ffe7b0',2.0,TS,1.3,1.1,.045));HOOK.append(funken((PB_.x,-87.,4.2),110,9,'#ff8ad0',2.2,TS+.12,1.6,1.2,.05))
TN=WO('N1','nachbar')-.05 if SHOT=='n1' else 0;TX_=WO('N1','markier')-.04 if SHOT=='n1' else 0
def f(i,t):
    htuer(A,i,2.3);key(S1,i,T(PA.x,-88.2,3.98));w=t-TS;fa=max(0,-w);sq=.17*math.exp(-max(0,w)*7)*math.cos(max(0,w)*19) if w>0 else 0;key(H['root'],i,T(PB_.x,PB_.y,PB_.z+(15.*fa*fa+9*fa if fa>0 else 0),.10*math.sin(fa*9)*min(1,fa*4),0,-.10,(SK*(1+.5*sq),SK*(1+.5*sq),SK*(1-sq))) if fa<.6 else T(0,0,-60,s=.001));htuer(H,i,2.3*(1-math.exp(-(w-.15)*8)*math.cos((w-.15)*11)) if w>.15 else 0);plopp(S2,i,t,TS+.14,T(PB_.x,-88.2,3.98))
    v=1-S_(TS-.12,TS-.02,t);a=S_(TN,TN+.15,t);pu=1+.06*math.sin(t*9);key(PF,i,T(PB_.x,PB_.y-1.,1.45+.22*abs(math.sin(t*6)),0,0,t*2,a*v) if a*v>.02 else T(0,0,-60,s=.001));key(RI,i,T(PB_.x,PB_.y-.4,1.05,s=pu*max(.02,a*v)) if a*v>.02 else T(0,0,-60,s=.001))
    if SHOT=='n1':m=S_(TX_,TX_+.2,t);dre=.55*a*(1-m);hop=.14*abs(math.sin((t-TX_)*8))*m;ko=.45*a*(1-m)
    else:m=S_(TS,TS+.1,t);dre=.10+.6*S_(TS-.4,TS-.2,t)*(1-m);hop=.10*abs(math.sin(t*8.5))*(1-S_(.4,.5,t))+.22*abs(math.sin((t-TS)*8.2))*m;ko=.35*S_(TS-.4,TS-.2,t)*(1-m)
    cap(J,i,t,(-.10,-90.4,1.),dre,maul=max(spr('N1',t),.2),kopf=(-.05,.07*math.sin(t*3),.12*math.sin(t*2.4)+ko),braue=.9,ohr=1.4,hop=hop,blick=(0,0));blatt(J,i,t,.9)
runde(f)
def k(u):t=u*(n-1)/FPS;w=t-TS;b=.08*math.exp(-max(0,w)*7)*(w>0);z=S_(0,1,u);return ((-.5+.5*z if SHOT=='n1' else 0)+b*math.sin(t*57),-96.6+.7*z if SHOT=='n1' else -95.9+.5*z,2.05+b*math.cos(t*49)),(0.04,-88.2,2.55)
fahrt(k,25)
