exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.2,.42,4.6);insel();meer();kplatz();HG=[kokoshuette(k) for k in(1,4)];CY=-100.;ob(HG[0],T(-.6,CY+1.2,1));dorf(keep=lambda x,y:-100<y<-50 and abs(x)<60 and abs(x)>9,H=HG);stelle('@dein.name',-2.35,CY-2.6,.25,FI,s=.85,w=2.6)
J=human(None,'#f0b98d','#3a2214','#3fb5f0','#f2e6cf',wer='m1');h,fl=handy(FT,FI,True);h.parent=J['root'];h.matrix_basis=T(.40,-.62,.66,-.10,0,-.10,.44)
fl(0,1.55,.84,.30,farb('#e0106a'),.06,-.058);txt('muscheltal.de',.135,.80,'#ffffff',T(0,-.066,1.55),h,FT);fl(0,.72,.84,1.15,farb('#8fe08a'),.06,-.058);txt('Los geht’s!',.17,.78,'#173a22',T(0,-.066,.72),h,FT)
def f(i,t):
    z=sm(1.15,1.4,t);an(J,i,t,(.45,CY-2.9,1),-.12,L=(-.35-2.2*z,0,-.2*z),R_=(-1.12,0,.12),kopf=(.16*(1-z)-.05*z,0,.12*(1-z)),hop=.14*abs(math.sin((t-1.15)*7))*z);mimik(J['F'],i,t,'lach' if t<1. else dict(auf=.85),1.,.92,(.05,-.10*(1-z)),.005+.012*z)
runde(f);D=pelztier('hund','sitz',.45,None,0,3);runde(lambda i,t:leben(D,i,t,(1.25,CY-3.3,1),-.2,0,1.0,.12*sm(1.1,1.3,t)))
fahrt(lambda u:(lerp((1.0,CY-7.0,2.15),(.7,CY-6.2,2.35),u),lerp((.25,CY-2.5,2.25),(.35,CY-2.5,2.3),u)),32,dof=(4.,3.7))
