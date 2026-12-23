exec(open(HIER+'/gemein3.py').read());KOKOS[0]=False;EXPO=.15
himmel(hx('#3f6fd0'),hx('#ff9f7a'),hx('#ffd28a'),.34,2.2,(1.,.74,.48),4.6,stren=.95,glow=(1.,.7,.45),cl=(1.35,.95,.80),cl2=(.62,.45,.66),clouds=.50);insel();M_=meer()
BY_=-119.;Hh=lambda x,y:hoehe(x,y)-.02;TU=[schildkroete(k) for k in range(12)]
def turt(v=.42,y0=-119.5,rng=3.4,s=(.9,1.25)):
    q_=random.Random(8)
    for k,S_ in enumerate(TU):
        x=q_.uniform(-rng,rng);y=y0-k*.38;s_=q_.uniform(*s);a=q_.uniform(-.25,.25);runde(lambda i,t,S_=S_,x=x,y=y,s_=s_,a=a:krabbeln(S_,i,t,(x+math.sin(a)*v*t,y-math.cos(a)*v*t,Hh(x+math.sin(a)*v*t,y-math.cos(a)*v*t)+.02),a,s_))
turt(.42,-117.3,1.35,(1.3,1.7));Q=[]
for q,(x,p,l,w) in enumerate(((-1.02,('#f0b98d','#3a2214','#22b0a4','#3a4f6a'),0,'m2'),(1.02,('#a86a42','#1c120d','#ff4f86','#f2e6cf'),1,'f3'))):
    J=human(None,*p,long=bool(l),wer=w);k_=ob(krone());yy=-117.2;z=Hh(x,yy)
    def f(i,t,J=J,x=x,l=l,z=z,k_=k_,yy=yy):
        d=.32*sm(1.5,1.75,t)*math.sin((t-1.5)*7)*(t>1.5);an(J,i,t,(x,yy,z),(-.22 if x<0 else .22)+0,L=(-.35,0,-.95) if 0 else (-1.15,.0,.75),R_=(-1.15,0,-.75),kopf=(-.04,0,d),neig=.02);mimik(J['F'],i,t,'lach' if t<1.4 or l else dict(oh=.55),1.,.80,(.2*math.sin(t*2),.02),.018 if not l else .006);key(k_,i,T(x,yy-.01,z+1.70,.03,0,d,1.15))
    runde(f)
HOOK.append(funken((0,-118,2.6),30,3,'#ffe28a',2.5,.2,1.6,.2,.03))
fahrt(lambda u:(lerp((.2,-123.9,Hh(0,-123.9)+.85),(-.15,-122.7,Hh(0,-122.7)+1.25),u),(0,-117.4,Hh(0,-117.4)+lerp((.75,),(1.05,),u)[0])),26,dof=(5.6,5.6))
