# Modellprobe
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read())
def arme(J,i,L,R_):glied(J,i,'armL',*L);glied(J,i,'armR',*R_)
def steh(J,i,t,p,a,kopf=(0,0,0),neig=0.,s=1.,dz=0.,L=None,R_=None,bL=(0,0),bR=(0,0),roll=0.,sq=0.):
    key(J['root'],i,T(p[0],p[1],p[2]+dz,0,0,a,(s*(1+.4*sq),s*(1+.4*sq),s*(1-sq))));key(J['body'],i,T(0,0,0,neig,.012*math.sin(t*2.6)+roll,.02*math.sin(t*1.7)));key(J['head'],i,T(0,0,1.2,kopf[0]+.015*math.sin(t*3),kopf[1],kopf[2]));arme(J,i,L or(-.10,.12,0,.06),R_ or(-.10,.12,0,-.06));glied(J,i,'legL',*bL);glied(J,i,'legR',*bR)
tag();IN=insel();Y_=HY-5. if 0 else 0;KETTE[0]=FT
if SHOT in('t7','t8'):sandflaeche(IN,-7,7,-114,-102,spuren=spurweg(-1.6,-111.5,.2,9)+spurweg(1.9,-109,-.5,7))
else:g=G();g.add([(-60,-60,1.02),(60,-60,1.02),(60,60,1.02),(-60,60,1.02)],[(0,1,2,3)],'matte','#e9c98f');ob(g.mesh('b'),T(0,0,-.02))
if SHOT=='t1':HU=Huette(T(0,0,1),1,font=FT);HU.auf(0,-.0);co_=((-1.6,-9.5,2.5),(0,0,2.35),30)
if SHOT=='t2':J=guenther();gan(J,0,0.,(0,0,1),.25,1.,.9,.25,1.,((1.2,.3),(.5,.2)));co_=((0,-3.4,2.0),(0,0,1.82),32)
if SHOT=='t3':
    F_=fischglas(FT);fan(F_,0,.3,(-.9,0,1),.25,1.,.6);K=kartoffel();key(K['root'],0,T(.35,-.6,1.35,s=1.3));key(K['maul'],0,T(0,-.134,-.045));P_=papafrita();pan(P_,0,(1.5,1.2,1),-.2,1.,.8,armL=(2.3,.4),armR=(1.6,1.)); [ob(pomm(.6,.075,k),T(.1+.12*k,-1.1,1.04,math.pi/2,0,k)) for k in range(5)];ob(taler(),T(-.3,-1.2,1.18,math.pi/2,0,.3));t_=tuete(FT);t_.location=(-.05,-.2,1);co_=((.2,-5.2,2.3),(.25,0,2.0),30)
if SHOT=='t4':
    for k,(x,a) in enumerate(((-.62,('#f3c4a0','#6b4020','#ffb21f','#2f4f8a',False)),(.0,('#f5c9a3','#f2cf72','#ff5d8f','#3a78c2',True)),(.62,('#c98a5c','#1c120d','#22b0a4','#f2e6cf',True)))):J=human(None,*a);beuge(J);key(J['root'],0,T(x,0,1));mimik(J['F'],0,1.,'lach',.4,.9)
    co_=((0,-2.6,2.45),(0,0,2.32),34)
if SHOT in('t5','t6'):   # Haltungen: stehen, Rücken, Hocke mit Ball, Sprung, sitzen
    PO=dict(t5=[(-1.35,.3,dict()),(-.45,math.pi*.8,dict()),(.45,1.1,dict(neig=.35,dz=-.10,L=(-.7,1.1,0,.2),R_=(-.5,.6,0,-.1),bL=(-.75,1.05),bR=(-.55,1.0))),(1.35,-.25,dict(dz=.16,neig=-.05,roll=.12,L=(-2.7,.4,0,.25),R_=(-2.7,.4,0,-.25),bL=(-.55,.9),bR=(.15,.35)))],t6=[(-.8,.15,dict(dz=-.50,neig=-.10,L=(-.35,.35,0,.35),R_=(-2.2,.9,0,-.2),bL=(-1.52,.10),bR=(-1.46,.16))),(.75,-.3,dict(neig=.55,dz=-.16,L=(-1.0,.6,0,.1),R_=(-1.0,.6,0,-.1),bL=(-.9,1.2),bR=(-.9,1.2)))])[SHOT];QQ=[('#f3c4a0','#74451f','#ffb21f','#2f4f8a',False),('#f0b98d','#5a2f18','#ff4f86','#3a78c2',True),('#f3c4a0','#74451f','#ffb21f','#2f4f8a',False),('#f5c9a3','#f2cf72','#ffd23f','#c84f6b',True)]
    for (x,a,k),q in zip(PO,QQ):J=human(None,*q);steh(J,0,.1,(x,0,1),a,**k);mimik(J['F'],0,1.,'lach',.6,.9)
    co_=((0,-5.2,2.2),(0,0,1.80),40) if SHOT=='t5' else ((0,-3.6,1.75),(0,0,1.50),40)
if SHOT=='t7':
    J=guenther();gan(J,0,0.,(-.7,-108,1),.25,1.1,.9,.25,1.,((1.2,.3),(.5,.2)));K=krabbe();kra(K,0,.2,(.55,-108.6,1),-.2,1.25);H=human(None,'#f3c4a0','#74451f','#ffb21f','#2f4f8a',wer='m2');steh(H,0,.1,(.75,-107.4,1),-.1);co_=((0,-112.6,2.1),(0,-108,1.62),34)
if SHOT=='t8':
    A_=astronaut(FT);steh(A_,0,.1,(-.8,-108.2,1),.25,R_=(-2.6,.5,0,-.3));ob(rakete(),T(1.9,-101.5,1.));K=kartoffel();key(K['root'],0,T(.35,-109.,1.27,0,0,-.2,1.3));kblick(K,0,.9,.2);co_=((0,-112.8,1.9),(0,-108,1.85),34)
if SHOT!='t1':licht((-2,-112,4) if SHOT in('t7','t8') else (-2,-4,4),120,(1,.9,.8),.6)
fahrt(lambda u:(co_[0],co_[1]),co_[2])
