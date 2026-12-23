exec(open(HIER+'/gemein3.py').read());KOKOS[0]=False;EXPO=.15
himmel(hx('#3f6fd0'),hx('#ff9f7a'),hx('#ffd28a'),.34,2.2,(1.,.74,.48),4.6,stren=.95,glow=(1.,.7,.45),cl=(1.35,.95,.80),cl2=(.62,.45,.66),clouds=.50);insel();M_=meer()
BY_=-119.;Hh=lambda x,y:hoehe(x,y)-.02;TU=[schildkroete(k) for k in range(12)]
def turt(v=.42,y0=-119.5,rng=3.4,s=(.9,1.25)):
    q_=random.Random(8)
    for k,S_ in enumerate(TU):
        x=q_.uniform(-rng,rng);y=y0-q_.uniform(0,7);s_=q_.uniform(*s);a=q_.uniform(-.25,.25);runde(lambda i,t,S_=S_,x=x,y=y,s_=s_,a=a:krabbeln(S_,i,t,(x+math.sin(a)*v*t,y-math.cos(a)*v*t,Hh(x+math.sin(a)*v*t,y-math.cos(a)*v*t)+.02),a,s_))
turt();g=G();kokos(g,(0,0,0),'#ff4f86',1.0);g=G();g.ell((0,0,.17),(.19,.19,.17),'wood',V('#7a4a26',.12),24);[g.ell((x,-.165,y),(.022,.02,.028),'matte','#2a160a',8) for x,y in((-.05,.21),(.05,.21),(0,.13))];KN=g.mesh('kn');CUT=1.80;Z=Hh(0,BY_);K1=ob(krone());K2=ob(krone())
A=human(None,'#f0b98d','#3a2214','#22b0a4','#3a4f6a',wer='m2');B_=human(None,'#a86a42','#1c120d','#ff4f86','#f2e6cf',long=True,wer='f3');tafel(A,'_bxsti7',FI).matrix_basis=T(0,0,2.36);tafel(B_,'luana.mus1c',FI).matrix_basis=T(0,0,2.36)
XA,XB=-1.75,1.75
for k in range(9):   # Kokos-Turm stapelt sich
    o=ob(KN);t0=.05+k*.13;runde(lambda i,t,o=o,k=k,t0=t0:key(o,i,T(XA-.95+.02*math.sin(t*5+k*.6)*k,BY_,Z+k*.325+max(0,(1-(t-t0)/.22))**2*3+(0 if t>t0-.02 else 60),0,0,math.pi+k*.5,1.)))
def fig(J,K,x,t0,i,t):
    k=sm(t0,t0+.25,t);z=Hh(x,BY_)+.16*abs(math.sin(t*6.5))*k;an(J,i,t,(x,BY_,z),math.pi,L=(-.2-2.45*k,0,-.25*k),R_=(-.2-2.45*k,0,.25*k),kopf=(-.05,0,0));mimik(J['F'],i,t,'lach' if t<t0 else redet(t,x),1.,.98,(0,0),.014*k);d=max(0,1-(t-t0+.3)/.4);key(K,i,T(x,BY_+.01,z+1.2+.50+d*d*5,-.05,0,t*0,1.15))
runde(lambda i,t:(fig(A,K1,XA,.75,i,t),fig(B_,K2,XB,2.15,i,t)))
g=G();g.box((0,0,0),(.62,.05,.86),'matte','#ff4f9a',.05);g.box((0,-.03,0),(.52,.02,.76),'matte','#fffaf0',.03)
g.tube([(0,.045,-.2),(0,.045,.2)],.01,'gold','#ffc64a',6);[g.tube([(0,-.05,-.18),(.24*math.sin(a),-.055,-.18+.40*math.cos(a))],[.02,.05],'shell',V('#ff9fc0',.05),8) for a in[(q-3)*.3 for q in range(7)]];KA=g.mesh('karte')
for k in range(6):
    x=XB+1.0+.0*k;o=ob(KA);cx,cz=XB+(-1.05 if k%2 else 1.05),Z+.75+(k//2)*.98;runde(lambda i,t,o=o,k=k,cx=cx,cz=cz:key(o,i,T(cx,BY_-.25,cz+.03*math.sin(t*4+k),0,0,math.pi+math.pi*(1-sm(CUT+.10+k*.09,CUT+.38+k*.09,t)),.98)))
HOOK.append(konfetti((0,BY_,2),(8,5,7),420,4,1.3))
def kam(u):
    t=u*(n-1)/FPS;s=sm(CUT-.22,CUT+.12,t);x=XA*(1-s)+XB*s-.22*(1-s);return (x+.5*math.sin(t*.8),BY_+5.5-.35*math.sin(t),2.55),(x,BY_,Z+1.45)
fahrt(kam,30)
