# Modellprobe
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read())
tag();g=G();g.add([(-60,-60,1),(60,-60,1),(60,60,1),(-60,60,1)],[(0,1,2,3)],'matte','#e9c98f');ob(g.mesh('b'))
if SHOT=='t1':HU=Huette(T(0,0,1),1,font=FT);HU.auf(0,-.0);co_=((-1.6,-9.5,2.5),(0,0,2.35),30)
if SHOT=='t2':J=guenther();gan(J,0,0.,(0,0,1),.25,1.,.9,.25,1.,((1.2,.3),(.5,.2)));co_=((0,-3.4,2.0),(0,0,1.82),32)
if SHOT=='t3':
    F_=fischglas(FT);fan(F_,0,.3,(-.9,0,1),.25,1.,.6);K=kartoffel();key(K['root'],0,T(.35,-.6,1.35,s=1.3));key(K['maul'],0,T(0,-.134,-.045));P_=papafrita();pan(P_,0,(1.5,1.2,1),-.2,1.,.8,armL=(2.3,.4),armR=(1.6,1.)); [ob(pomm(.6,.075,k),T(.1+.12*k,-1.1,1.04,math.pi/2,0,k)) for k in range(5)];ob(taler(),T(-.3,-1.2,1.18,math.pi/2,0,.3));t_=tuete(FT);t_.location=(-.05,-.2,1);co_=((.2,-5.2,2.3),(.25,0,2.0),30)
if SHOT=='t4':
    for k,(x,a) in enumerate(((-.62,('#f3c4a0','#6b4020','#ffb21f','#2f4f8a',False)),(.0,('#f5c9a3','#f2cf72','#ff5d8f','#3a78c2',True)),(.62,('#c98a5c','#1c120d','#22b0a4','#f2e6cf',True)))):J=human(None,*a);beuge(J);key(J['root'],0,T(x,0,1));mimik(J['F'],0,1.,'lach',.4,.9)
    co_=((0,-2.6,2.45),(0,0,2.32),34)
if SHOT!='t1':licht((-2,-4,4),120,(1,.9,.8),.6)
fahrt(lambda u:(co_[0],co_[1]),co_[2])
