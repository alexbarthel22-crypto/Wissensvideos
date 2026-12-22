exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.5,.5);insel();meer();strand((1.05,1.36),4,4);strand((1.80,2.1),4,6);BYY=121.
def kopf(p,x,y,ph,k):
    J=human(None,*PAL[p],long=p==0,hat=False)
    def f(i,t):
        w=.09*math.sin(t*5+ph);z=hoehe(x,y);key(J['root'],i,T(x,y,z+1.60,0,math.pi+w,.25*math.sin(ph)));key(J['armL'],i,T(-.185,0,1.05,-3.05,-.12));key(J['armR'],i,T(.185,0,1.05,-3.05,.12));key(J['legL'],i,T(-.09,0,.62,.55*math.sin(t*7+ph),-.12-.12*k));key(J['legR'],i,T(.09,0,.62,-.55*math.sin(t*7+ph),.12+.12*k));key(J['head'],i,T(0,0,1.05,-.2))
    runde(f)
kopf(1,-1.25,BYY-.6,0,1);kopf(6,1.3,BYY-.4,1.7,2);kopf(5,-2.3,BYY+2.5,.8,0);kopf(4,2.2,BYY+2.8,2.8,1)
S=human(None,*PAL[2],long=True);m=mund(S);C_=ob(muenze(.20))
def f(i,t):
    jubel(S,i,t,(.02,BYY-1.0,hoehe(0,BYY-1)),0,0,.16,6,m=m);key(C_,i,T(.02,BYY-1.05,hoehe(0,BYY-1)+1.98+.16*abs(math.sin(t*6)),0,0,t*4.5,1.15))
runde(f);P=pelztier('hase','sitz',.5,None,0,7);Q=pelztier('pinguin','steh',.5,None,0,27)
runde(lambda i,t:(leben(P,i,t,(-.55,BYY-1.9,hoehe(0,BYY-1.7)),.2,0,1.1,.12),leben(Q,i,t,(.58,BYY-1.85,hoehe(0,BYY-1.65)),-.2,1,1.1,.12)))
g=G()
R.seed(8)
for k in range(40):a=R.random()*6.28;r=.5+R.random()*2.6;x,y=r*math.cos(a),BYY-1+r*.8*math.sin(a);g.ell((x,y,hoehe(x,y)+.02),(.07,.05,.03),'shell',R.choice(['#ff9db8','#ffe0c0','#c9b2ff']),10)
ob(g.mesh('muscheln'));HOOK.append(funken((.02,BYY-1.05,hoehe(0,BYY-1)+2.2),60,3,r0=.9,T0=.15))
fahrt(lambda u:((-.5+1.*u,BYY-6.6+.7*u,hoehe(0,BYY-3)+.95),(.0,BYY,hoehe(0,BYY)+1.42)),26,dof=(5.6,lambda t:5.4))
