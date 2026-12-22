exec(open(HIER+'/gemein.py').read());EXPO=.45;NIGHT[0]=1.
himmel(hx('#060d30'),hx('#1d3a80'),hx('#5a4a9e'),.5,-.5,(.6,.74,1.),1.1,size=.03,stren=.62,glow=(.3,.4,.8),cl=(.36,.36,.62),cl2=(.08,.1,.24),clouds=.5,stars=2.4,ge=.6)
insel();meer(.4);strand((1.2,1.45),4,3,smin=.9,smax=1.3);strand((1.72,2.0),4,8,smin=.9,smax=1.3);SY=121.;z0=hoehe(0,SY);u_,d=truhe();TO=5.02
u_.matrix_basis=T(0,SY,z0-.06,0,0,-.12);
def f(i,t):
    w=.03*math.sin(t*38)*sm(1.2,2.2,t)*(t<TO);o=sm(TO,TO+.45,t);key(u_,i,T(0,SY,z0-.06+abs(w)*.6,0,w,-.12));key(d,i,T(0,.475,.70,-1.85*o+(-.10*abs(math.sin(t*19))*sm(1.6,2.6,t) if t<TO else .08*math.sin((t-TO)*14)*math.exp(-(t-TO)*5))))
runde(f);MU=muenze(.115);rr=random.Random(6)
for k in range(70):o=ob(MU,T(rr.uniform(-.6,.6),rr.uniform(-.33,.33),.50+rr.uniform(-.02,.17),rr.random()*6,rr.random()*6,rr.random()*6),u_)
for k in range(46):
    o=ob(MU);ts=TO+.12+rr.random()*.75;v=Vector((rr.gauss(0,1.1),rr.gauss(-.5,.8),rr.uniform(3.2,5.6)));r1,r2=rr.uniform(4,12),rr.random()*6;a=int(ts*FPS);key(o,0,T(0,SY,-9))
    for i in range(a-1,n+1):
        w=i/FPS-ts;x,y=v.x*w,SY-.05+v.y*w;z=z0+.75+v.z*w-4.9*w*w;zb=hoehe(x,y)+.03
        key(o,i,T(x,y,-9) if w<0 else T(x,y,max(z,zb),r2+r1*w if z>zb else math.pi/2,0,r2+r1*w*(z>zb)))
G_=licht((0,SY-.1,z0+.95),0,(1.,.72,.26),.25)
for t_,e in((0,1.),(1.6,5),(TO-.05,14),(TO+.3,330),(TO+.95,240)):G_.data.energy=e;G_.data.keyframe_insert('energy',frame=int(t_*FPS))
HOOK.append(funken((0,SY,z0+1.1),130,3,r0=1.8,T0=TO+.1,D0=1.7,g0=.8,s0=.034))
P=pelztier('hund','sitz',.9,None,0,3);K=pelztier('katze','sitz',.9,None,1,33);Q=pelztier('pinguin','steh',.7,None,0,63)
def tp(i,t):
    e=t>TO+.1;a=sm(TO,TO+.2,t);leben(P,i,t,(-1.28,SY-.35,z0),-.05+.5*(1-a)+.35,0,1.2,.14*e,0,.22*math.sin(t*2.2)*(1-a));leben(K,i,t,(1.28,SY-.30,z0),-.35-.45*(1-a),1.2,1.2,.05*e,0,-.18*math.sin(t*1.8)*(1-a));leben(Q,i,t,(1.95,SY+.35,z0),-.5,2,1.15,.12*e)
runde(tp);g=G();g.ell((0,0,0),.022,'glow','#d8ff7a',6);GW=g.mesh('gw')
for k in range(60):
    o=ob(GW);p=Vector((rr.uniform(-4,4),SY+rr.uniform(-2,5),rr.uniform(.9,4.)));q=rr.random()*6
    for i in range(-1,n+1,4):t=i/FPS;key(o,i,T(p.x+.4*math.sin(t+q),p.y+.3*math.cos(t*.8+q),p.z+.25*math.sin(t*1.3+q)))
licht((-2.6,SY-3.6,3.2),120,(.62,.76,1.),1.);licht((2.6,SY-3.,2.6),70,(1.,.6,.8),.8)
fahrt(lambda u:(catm([(-1.5,SY-6.2,2.3),(-.8,SY-5.4,1.9),(-.1,SY-4.6,1.62),(.35,SY-4.9,1.75)],sm(0,1,u)*.5+.5*u),catm([(0,SY,1.55),(0,SY,1.45),(0,SY,1.42),(0,SY,1.75)],u)),30,dof=(4.,lambda t:6.2-1.5*sm(0,4.6,t)))
