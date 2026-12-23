exec(open(HIER+'/gemein3.py').read());KOKOS[0]=False;EXPO=.15
himmel(hx('#3f6fd0'),hx('#ff9f7a'),hx('#ffd28a'),.34,2.2,(1.,.74,.48),4.6,stren=.95,glow=(1.,.7,.45),cl=(1.35,.95,.80),cl2=(.62,.45,.66),clouds=.50);insel();M_=meer()
BY_=-119.;Hh=lambda x,y:hoehe(x,y)-.02;TU=[schildkroete(k) for k in range(12)]
def turt(v=.42,y0=-119.5,rng=3.4,s=(.9,1.25)):
    q_=random.Random(8)
    for k,S_ in enumerate(TU):
        x=q_.uniform(-rng,rng);y=y0-q_.uniform(0,7);s_=q_.uniform(*s);a=q_.uniform(-.25,.25);runde(lambda i,t,S_=S_,x=x,y=y,s_=s_,a=a:krabbeln(S_,i,t,(x+math.sin(a)*v*t,y-math.cos(a)*v*t,Hh(x+math.sin(a)*v*t,y-math.cos(a)*v*t)+.02),a,s_))
turt();th=ob(thron());J=human(None,'#f0b98d','#6b3518','#a46bff','#f2e6cf',long=True,wer='f1');K_=ob(krone());tafel(J,'miolone',FI).matrix_basis=T(0,0,2.36);Z=Hh(0,BY_);T0=2.72
def f(i,t):
    u=max(0,t-T0);k=sm(0,.34,u);w=.03*math.sin(t*26)*sm(2.2,2.65,t)*(u<=0);B=T(0,BY_,Z,w)@Matrix.Translation((0,.95,0))@T(rx=0)@Matrix.Translation((0,-.95,0));key(th,i,T(0,BY_,Z,-.42*k*math.exp(-u*.6),w*2,math.pi))
    y=BY_+.20+2.7*u;z=Z+.42+max(-.42,3.1*u-6.*u*u) if u>0 else Z+.42;la=u>0
    key(J['root'],i,T(0,min(y,BY_+2.3),z,-.10-1.1*k if la else 0,0,math.pi+(.5*k)));key(J['legL'],i,T(-.09,0,.62,-1.45+(.6*math.sin(t*20)*k)));key(J['legR'],i,T(.09,0,.62,-1.45-(.6*math.sin(t*20)*k)))
    a=2.5*sm(.25,.5,t)*(1-sm(1.9,2.3,t));key(J['armL'],i,T(-.185,0,1.05,-.75-a*.7-1.9*k+.4*math.sin(t*22)*k,0,-.2));key(J['armR'],i,T(.185,0,1.05,-.75-a*.7-1.9*k+.4*math.cos(t*22)*k,0,.2));key(J['head'],i,T(0,0,1.2,-.05+.12*k,.05*math.sin(t*3),.12*math.sin(t*2.2)));key(J['body'],i,T(0,0,0,.02))
    mimik(J['F'],i,t,'lach' if t<2.15 else (dict(oh=1.) if u<=0 else dict(ruf=1.)),1.,.85 if t<2.1 else 1.12,(.1*math.sin(t*2),0),.004+.022*sm(2.1,2.3,t))
    if not la:key(K_,i,T(0,min(y,BY_+2.3)+.02,z+1.2+.50,.08,0,0,1.15))
    else:key(K_,i,T(.9*u,BY_+.2+1.6*u,max(Hh(.9*u,BY_+.2+1.6*u)+.05,Z+2.1+3.6*u-7.*u*u),u*7,u*5,0,1.15))
runde(f)
S1=human(None,'#f0b98d','#3a2214','#22b0a4','#3a4f6a',wer='m2');S2=human(None,'#a86a42','#1c120d','#ff4f86','#f2e6cf',long=True,wer='f3')
for q,(Q,x) in enumerate(((S1,-1.95),(S2,1.95))):runde(lambda i,t,Q=Q,x=x,q=q:(an(Q,i,t,(x,BY_-.4,Hh(x,BY_-.4)),math.pi+(-.5 if x<0 else .5),L=(-.12-2.4*sm(2.7,2.95,t),0,-.2),R_=(-.12-2.4*sm(2.7,2.95,t),0,.2),hop=.2*abs(math.sin(t*8))*(t>2.75)),mimik(Q['F'],i,t,'lach' if t<2.7 else dict(auf=.9),1.,.95,((.35 if x<0 else -.35),0),.008)))
fahrt(lambda u:(catm([(.9,BY_+6.6,2.6),(.3,BY_+5.6,2.5),(-.4,BY_+5.4,2.5)],u),(0,BY_,Z+1.45)),27)
