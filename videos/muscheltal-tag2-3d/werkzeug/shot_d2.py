exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.45,.55,4.6);insel();TX_,TY=BX,-62.;o=tierheim(FT,FI);o.matrix_basis=T(TX_+1.5,TY+2.5,1)
g=G();R.seed(5);zaun(g,(TX_-8,TY-2.4,1),(TX_+10,TY-2.4,1));ob(g.mesh('z'));TT=[tuft(k,320,1.2,.16) for k in range(3)];RR=random.Random(3)
for k in range(60):ob(RR.choice(TT),T(TX_+RR.uniform(-4,8),TY-RR.uniform(3.,9.5),.99,0,0,RR.random()*6))
BB=bush(1);[ob(BB,T(TX_+x,TY-2.9,1,0,0,x,.9)) for x in(-3,-.6,2.4,5.2)]
Y=TY-7.;LX=[0,.95,1.9,2.85,4.05]
A_=[pelztier('hund','sitz',1.,None,0,3),pelztier('katze','sitz',1.,None,0,43),pelztier('hase','sitz',1.,None,0,83),pelztier('pinguin','steh',1.,None,0,123)]
Bz=[pelztier('hund','sitz',.4,None,1,163),pelztier('hase','sitz',.4,None,1,203),pelztier('katze','sitz',.4,None,1,243)]
ZT=[.45,.90,1.49,1.99]
def f(i,t):
    for k,J in enumerate(A_):
        w=max(0,1-abs(t-ZT[k]-.25)/.75);leben(J,i,t,(TX_+LX[k],Y,1),.06*(1.5-k)*0,k*1.3,1.15,(.10 if k in(0,3) else .05)*w,0,.24*math.sin((t-ZT[k])*2.6)*w)
    for k,J in enumerate(Bz):leben(J,i,t,(TX_+[.45,1.5,2.4][k],Y+1.15,1),0,k*2+.5,1.05,.06*(k==1))
runde(f);J=capybara()
def cp(i,t):
    key(J['root'],i,T(TX_+LX[4],Y+.35,.99,0,0,.10,.80));key(J['body'],i,T(0,0,0,s=(1+.008*math.sin(t*2.6),1,1+.010*math.sin(t*2.6))));key(J['head'],i,T(0,-.24,.92,.05*sm(3.0,3.5,t),.10*math.sin(t*1.7),.30-.25*sm(2.9,3.4,t)))
    for k in(0,1):
        s=(-1,1)[k];key(J['ohr%d'%k],i,T(s*.135,.07,.175,-.25-.3*max(0,1-abs(t-3.6)/.12),s*.35,0));b=max(0,1-abs(t-3.95)/.09);key(J['lid'][k],i,T(s*.138,-.175,.095,s=(1,1,1) if b>.3 else (.4,.4,.4)))
runde(cp);licht((TX_+2,Y-3.4,3.2),70,(1.,.86,.7),1.2)
def kam(u):
    t=u*(n-1)/FPS;x=np.interp(t,[0,.60,.90,1.22,1.50,1.74,2.02,2.62,3.06,4.5],[LX[0]+.10,LX[0]+.18,LX[1]-.02,LX[1]+.10,LX[2]-.03,LX[2]+.08,LX[3]-.02,LX[3]+.08,LX[4]-.18,LX[4]-.05])
    return x
XS=[kam(i/(n-1)) for i in range(n)];XS=np.convolve(np.pad(XS,4,mode='edge'),np.hanning(9)/np.hanning(9).sum(),'valid')
def fz(u):x=float(np.interp(u*(n-1),range(n),XS));w=sm(LX[3],LX[4],x);return (TX_+x-.25,Y-2.15-.55*w,1.62+.10*w),(TX_+x,Y,1.44+.0*w)
fahrt(fz,38,dof=(2.8,lambda t:2.03+.45*sm(2.65,3.05,t)))
