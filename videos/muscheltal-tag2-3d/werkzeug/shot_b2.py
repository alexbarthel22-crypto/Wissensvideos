exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.6,.62,4.8);insel();meer();strand((.9,1.36),6,3);strand((1.8,2.3),6,8);GX,GY=0,147.
Q,sack=gym(FT,FI)
g=G();R.seed(2)
for i in range(44):g.box((0,123.5+i*.42,1.16),(2.4,.39,.12),'wood',V('#b07a45',.16),.025)
for s in(-1,1):
    for y in range(124,142,3):g.tube([(s*1.15,y,-3),(s*1.15,y,1.9)],.14,'wood','#6b4322',12);kette(g,(s*1.15,y,1.85),(s*1.15,y+3,1.85),.35,7,.05,y)
ob(g.mesh('steg'))
def f(i,t):
    for o,M,d in Q:
        u=(t-.08-d*2.45)/.45;b=1-min(1,max(0,u));z=11*b**2;q=max(0,1-abs(u-1.25)/.3)*.10 if u>1 else 0
        key(o,i,T(GX,GY,0)@Matrix.Translation((0,0,z if u>0 else 60))@M@T(s=(1+q*.5,1+q*.5,1-q)))
runde(f)
for p,x,y,a,t0 in((0,-1.2,130,math.pi,.0),(1,.6,127.6,math.pi,.5),(4,-.3,125.2,math.pi,.9)):
    J=human(None,*PAL[p],long=p==0,hat=p==1)
    runde(lambda i,t,J=J,x=x*.6,y=y,ph=t0:(walk(J,i,t+ph,(x,y+1.75*t,1.23),math.pi,2.0,.8)))
g=G();g.ell((0,0,0),(.09,.09,.10),'spray','#fff',8);TR=g.mesh('tr');rr=random.Random(5)
for k in range(150):
    d=ob(TR,T(0,0,-30));s=rr.choice([-1,1]);xx,yy=(s*8.6,rr.uniform(-5,5)) if k%2 else (rr.uniform(-8,8),-5.6);v=Vector((s*rr.uniform(.5,2.5) if k%2 else rr.gauss(0,1),rr.gauss(0,1)-1*(k%2==0),rr.uniform(3,7.5)));ts=(.50+rr.uniform(0,.14)) if k%3 else rr.uniform(.8,3.1);a=int(ts*FPS);s0=rr.uniform(.5,2)
    for i in range(a-1,min(n,a+38)+1):w=i/FPS-ts;key(d,i,T(GX+xx+v.x*w,GY+yy+v.y*w,v.z*w-4.9*w*w if w>=0 else -30,s=s0))
b=boat();o=ob(b);runde(lambda i,t:key(o,i,T(24-t,185,-.25+.1*math.sin(t),0,.03*math.sin(t),2.9,1.4)))
fahrt(lambda u:(catm([(-2.5,118,3.2),(-3.4,119.5,5.2),(-2.2,122,7.2),(0,126,8.2)],u),catm([(0,140,4.2),(0,145,4.4),(0,148,4.2),(0,149,3.7)],u)),21)
