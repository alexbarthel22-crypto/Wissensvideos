exec(open(HIER+'/gemein.py').read());EXPO=.2
himmel(hx('#3f5fc0'),hx('#ff9d8a'),hx('#ffc873'),.24,-2.5,(1.,.70,.42),5.,size=.02,stren=.95,glow=(1.,.65,.35),cl=(1.3,.9,.7),cl2=(.6,.48,.68),clouds=.47)
insel();meer(.9);platz();dorf(keep=lambda x,y:y>0 and abs(x)<80);PY_=-31.;po=podest(FT);po.matrix_basis=T(0,PY_,1);RR=random.Random(7)
J=human(None,'#f0b98d','#6b3518','#ffd23f','#3a78c2',long=True);m=mund(J);KR=ob(krone(),T(0,.03,.47,-.06),J['head']);A_=human(None,*PAL[1]);B_=human(None,*PAL[5],long=True);g=G();g.lathe([(.02,0),(.13,.0),(.12,.04),(.03,.07),(.025,.17),(.10,.24),(.15,.40),(.16,.46),(.14,.46),(.09,.28),(.001,.24)],'gold','#ffc64a',26);[g.tube([(s*.14,0,.42),(s*.24,0,.38),(s*.20,0,.27),(s*.10,0,.25)],.014,'gold','#ffc64a',8) for s in(-1,1)];PK=ob(g.mesh('pokal'),T(.055,-.04,-.42,math.pi-.25,0,0,1.15),J['armR'])
def f(i,t):
    if t<.75:u=t/.75;x=-3.2*(1-u)**1.2;z=1+1.5*sm(.25,.8,u)+2.1*math.sin(u*math.pi)*.55;key(J['root'],i,T(x*.6,PY_-1.2*(1-u),z,0,0,0));key(J['armL'],i,T(-.185,0,1.05,-2.7,-.3));key(J['armR'],i,T(.185,0,1.05,-2.7,.3));key(J['legL'],i,T(-.09,0,.62,.6));key(J['legR'],i,T(.09,0,.62,-.6));key(J['head'],i,T(0,0,1.2,-.1))
    else:jubel(J,i,t-.75,(0,PY_,2.5),0,0,.20,5.2,m=m)
    jubel(A_,i,t,(-2.1,PY_,2.0),.2,1,.09,5,arme=1);jubel(B_,i,t,(2.1,PY_,1.7),-.2,2,.09,5,arme=1)
runde(f);L=[]
for k in range(34):
    x=RR.uniform(-9,9);y=PY_+RR.uniform(-4.6,3.5)
    if abs(x)<3.7:x=math.copysign(3.7+RR.random()*3.5,x)
    L.append((human(None,*PAL[k%7],long=k%2==0,hat=k%4==0,scale=RR.uniform(.9,1.05)),x,y,RR.random()*6,RR.uniform(.1,.28)))
runde(lambda i,t:[jubel(J_,i,t,(x,y,1),-x*.12,ph,h_,4.6) for J_,x,y,ph,h_ in L])
P=[(pelztier('hund','steh',.5,None,0,3),-1.75),(pelztier('hase','sitz',.5,None,0,33),-.95),(pelztier('pinguin','steh',.5,None,0,63),.95),(pelztier('katze','sitz',.5,None,0,93),1.75)]
runde(lambda i,t:[leben(q,i,t,(x,PY_-1.75,1),0,k*1.1,1.2,.13 if k!=3 else .05) for k,(q,x) in enumerate(P)])
HOOK.append(konfetti((0,PY_+1.4,1),(16,9,11),700,3,1.4));HOOK.append(funken((0,PY_,3.4),160,5,r0=2.6,T0=.78,D0=1.6,s0=.05))
licht((-3,PY_-7,5),420,(1.,.86,.68),1.5)
fahrt(lambda u:(catm([(-1.6,PY_-9.5,2.0),(-.8,PY_-8.6,2.1),(.2,PY_-8.0,2.5),(.6,PY_-8.6,3.2)],u),catm([(0,PY_,3.0),(0,PY_,2.95),(0,PY_,2.75),(0,PY_,2.7)],u)),25)
