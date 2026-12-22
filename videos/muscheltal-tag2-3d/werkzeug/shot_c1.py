exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.4,.6);insel();platz();laternen();dorf(keep=lambda x,y:lichtung(x,y) and y>-80);o,SP=doener(FT,FI);DX,DY=BX,-64.;o.matrix_basis=T(DX,DY,1.05);runde(lambda i,t:key(SP,i,T(-.35,1.1,1.25,rz=t*2.2)))
W=human(None,'#f5c9a3','#d9a34f','#e23a2f','#2f4f8a',long=True);schuerze(W);m=mund(W,.8);K1=human(None,'#c98a5c','#1c120d','#e23a2f','#3b4a5a');schuerze(K1)
g=G();g.lathe([(.02,0),(.11,.24),(.125,.27)],'matte','#ffffff',16);g.ell((0,0,.29),(.14,.12,.10),'cloth','#e0a55a',14);R.seed(4)
for q in range(16):g.ell((R.uniform(-.1,.1),R.uniform(-.1,.06),.35+R.uniform(0,.06)),.034,'leaf',R.choice(['#6bbf3f','#e3322f','#fff3e0','#8a4c22']),7)
DO=ob(g.mesh('d1'),T(.055,-.05,-.40,math.pi*.0+2.2),W['armR'])
def f(i,t):
    h=.10*abs(math.sin(t*5.5));key(W['root'],i,T(DX+1.05,DY+.62,1.78+h,0,0,.10*math.sin(t*3)));key(W['armR'],i,T(.185,0,1.05,-1.95-.12*math.sin(t*6),0,.12));key(W['armL'],i,T(-.185,0,1.05,-2.75+.1*math.sin(t*11),-.30-.22*math.sin(t*11)));key(W['head'],i,T(0,0,1.2,-.04,.10*math.sin(t*4)));key(W['body'],i,T(0,0,0,0,.04*math.sin(t*4)))
    key(K1['root'],i,T(DX-1.55,DY+.75,1.68,0,0,-.6));key(K1['armR'],i,T(.185,0,1.05,-1.35-.35*math.sin(t*7),0,-.5));key(K1['armL'],i,T(-.185,0,1.05,-1.2,0,.2));key(K1['head'],i,T(0,0,1.2,.05,0,.4*sm(.8,1.3,t)))
runde(f);ob(schirm('#ff8c42','#ffffff'),T(DX+4.6,DY-2.6,1.05,0,.0,0));ob(schirm('#24b0a4','#ffffff'),T(DX-4.8,DY-2.9,1.05))
for p,x,y,a,ph in((3,-1.9,-2.0,math.pi-.3,0),(6,2.55,-1.7,math.pi+.4,1.5)):J=human(None,*PAL[p],hat=p==3);runde(lambda i,t,J=J,x=x,y=y,a=a,ph=ph:jubel(J,i,t,(DX+x,DY+y,1.05),a,ph,.10,5.))
CAT=pelztier('katze','sitz',.5,None,0,9);runde(lambda i,t:leben(CAT,i,t,(DX+1.95,DY-.25,2.26),.25,0,.82,0,0,.1*math.sin(t*3)))
licht((DX+.4,DY-2.6,3.),110,(1.,.86,.7),.8);licht((DX,DY+.5,4.5),60,(1.,.75,.5),.3)
fahrt(lambda u:(lerp((DX-1.7,DY-6.4,2.3),(DX+.75,DY-4.0,2.55),sm(0,.8,u)),lerp((DX,DY,3.55),(DX+.85,DY,2.85),sm(0,.8,u))),25,dof=(5.6,lambda t:6.7-2.1*sm(0,2.,t)))
