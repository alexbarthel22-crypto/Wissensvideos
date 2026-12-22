exec(open(HIER+'/gemein.py').read());EXPO=.2
tag();insel();meer();platz();dorf(keep=lambda x,y:y>0 and abs(x)<70);RR=random.Random(4)
H=human(None,'#f0b98d','#6b3518','#ff4f86','#3a78c2',hat=True,long=True);M_=mund(H);Hy=-46.
def h0(i,t):
    a=2.5+.35*math.sin(t*11);w=sm(.0,.35,t);jubel(H,i,t,(0,Hy,1),0,.3,.20*sm(1.2,1.6,t),5.2,m=M_)
    key(H['head'],i,T(0,0,1.2,-.05+.05*math.sin(t*9),.10*math.sin(t*6),.10*math.sin(t*4)))
    if t<1.3:key(H['armL'],i,T(-.185,0,1.05,-2.75-.1*math.sin(t*14),-.42));key(H['armR'],i,T(.185,0,1.05,-2.75-.1*math.cos(t*14),.42))
    key(M_,i,Matrix.Translation((0,-.213,.118))@T(s=(1.25,1,1.45+.25*math.sin(t*13)))@Matrix.Translation((0,.213,-.118)))
runde(h0);L=[]
for k in range(46):
    x=RR.uniform(-1,1);y=-45+RR.random()**.8*17;x=x*(1.6+(y+46)*.55);x+=math.copysign(.95,x)
    if k<8:x,y=[(-1.05,-45.6),(1.1,-45.4),(-1.9,-46.4),(1.95,-46.3),(-.6,-44.3),(.65,-44.2),(-2.7,-45.2),(2.7,-45.1)][k]
    p=PAL[RR.randrange(7)];J=human(None,*p,long=k%3==0,hat=k%4==1,scale=RR.uniform(.88,1.06));m=mund(J) if k<20 else None;ph=RR.random()*6;L.append((J,m,x,y,ph,RR.uniform(.12,.34),RR.uniform(3.8,5.2)))
def alle(i,t):
    for J,m,x,y,ph,h_,s_ in L:jubel(J,i,t,(x,y,1),.5*math.sin(ph)*.6,ph,h_,s_,m=m)
runde(alle)
P=[pelztier('hund','steh',.45,None,0,3),pelztier('hund','steh',.4,None,1,33),pelztier('katze','sitz',.4,None,0,63)]
def tp(i,t):
    for J,x,y,ph in zip(P,(-.62,.72,1.5),(-47.1,-47.2,-47.4),(0,1.4,2.6)):leben(J,i,t,(x,y,1),.1,ph,1.05,.22 if J['art']!='katze' else .05)
runde(tp);HOOK.append(konfetti((0,-41.2,1),(16,10,9),620,3,1.3))
E0=(.05,-47.55,2.42)
def kam(u):
    v=sm(.30,.72,u);w=sm(.6,1.,u);p=(E0[0]-.5*v,E0[1]-3.9*v-2.6*w-.25*u,E0[2]-.35*v+2.4*w);z=(0,Hy+4*w,2.42-.25*v+1.9*w);return p,z
fahrt(kam,30,dof=(5.6,lambda t:1.35+3.9*sm(.9,2.2,t)+2.4*sm(1.8,3,t)))
