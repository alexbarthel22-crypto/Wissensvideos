exec(open(HIER+'/gemein3.py').read());EXPO=.35
tag(-2.6,.62,4.8);insel();meer();Q,sack=gym(FT,FI)
for o,M,d in Q:o.matrix_basis=M if 0 else T(0,147,0)@M
Z=GZ+0.;Y=147.
def ath(p,x,y,a,**k):J=human(None,*p,**k);bizepsarme(J,p[0]);J['p']=(x,Y+y,Z,a);return J
A1=ath(('#c98a5c','#1c120d','#e23a2f','#23262f'),-6.2,2.55,0);H1=ob(hantel(1.9,.36));m1=mund(A1)
A2=ath(('#f0b98d','#6b3518','#ffb13b','#f2e6cf'),-3.6,3.3,math.pi,long=True);A3=ath(('#8a5a3a','#140d0a','#24c08a','#2f4f8a'),4.5,2.0,math.pi)
S=ath(SAM,.0,-1.35,0,hat=True);m2=mund(S);TR_=ath(('#f5c9a3','#f2cf72','#ff6a2a','#f2e6cf'),-1.5,-.4,0);H2=ob(hantel(1.3,.26,('#23262f','#ffc21f')))
def heb(J,H,i,t,ph,sp=3.2):
    u=.5-.5*math.cos(t*sp+ph);x,y,z,a=J['p'];w=.35+2.65*u;key(J['root'],i,T(x,y,z,0,0,a));key(J['armL'],i,T(-.185,0,1.05,-w,0));key(J['armR'],i,T(.185,0,1.05,-w,0));key(J['body'],i,T(0,0,0,-.05*u));key(J['head'],i,T(0,0,1.2,-.14*u,.04*math.sin(t*9)));key(H,i,T(x,y-.50*math.sin(w),z+1.05-.50*math.cos(w)))
def f(i,t):
    heb(A1,H1,i,t,.4);heb(S,H2,i,t,1.6,4.);x,y,z,a=A2['p'];walk(A2,i,t*1.3,(x,y,z+.25),a,2.4,.8);x,y,z,a=A3['p'];s=math.sin(t*9);key(A3['root'],i,T(x,y,z,0,0,a));key(A3['armL'],i,T(-.185,0,1.05,-1.5*max(0,s)-.6,0,.5*(1-max(0,s))));key(A3['armR'],i,T(.185,0,1.05,-1.5*max(0,-s)-.6,0,-.5*(1-max(0,-s))));key(A3['body'],i,T(0,0,0,.08,0,.3*s))
    key(sack,i,T(4.5,Y+2.9,Z+2.95,.16*math.sin(t*9-.8),.07*math.sin(t*4)));x,y,z,a=TR_['p'];jubel(TR_,i,t,(x,y,z),.5,1.,.10,5.)
runde(f);P=pelztier('hund','sitz',.5,None,1,4);runde(lambda i,t:leben(P,i,t,(.95,Y-1.7,Z),-.3,0,1.1,.0,0,.1*math.sin(t*3)))
licht((0,Y-4.5,5.),420,(1.,.88,.74),1.5)

g=G();g.box((0,0,0),(2.3,.10,.95),'matte','#ff2f7d',.06);g.box((0,.04,0),(2.42,.09,1.07),'gold','#ffc64a',.06);FO=ob(g.mesh('frei'));_a=txt('2 TRAINER',.40,1.95,'#ffffff',T(0,-.065,.20),FO,FT);_b=txt('GESUCHT!',.36,1.8,'#ffe45c',T(0,-.065,-.22),FO,FT)
runde(lambda i,t:key(FO,i,T(-.62,Y-2.35,Z+.50+max(0,1-(t-.15)/.35)**2*4,-.08,.02*math.sin(t*5),-.08,.52)))
fahrt(lambda u:(lerp((-1.0,Y-5.6,2.85),(.35,Y-5.2,2.75),sm(0,1,u)),lerp((-.25,Y,3.05),(.1,Y,3.05),u)),20,dof=(5.6,4.4))
