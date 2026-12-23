exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.4,.6,4.8);insel();meer();kplatz();HG=[kokoshuette(k) for k in(1,2)];dorf(keep=lambda x,y:-96<y<-50 and abs(x)<60 and abs(x)>3,H=HG)
Y=-102.;o,fl=handy(FT,FI);Mp=lambda t:T(.62,Y,1.02,-.05,0,-.16+.02*math.sin(t*3),1.42)
runde(lambda i,t:key(o,i,Mp(t)@T(s=1+.05*math.exp(-max(0,t-1.0)*9)*(t>1.0))))
fl(0,1.52,.36,.36,farb('#ff9ec4'),.18,-.058);txt('M',.24,.3,'#ffffff',T(0,-.066,1.52),o,FT);txt('@muscheltal',.105,.8,'#1d2433',T(0,-.06,1.24),o)
ro=fl(0,.94,.72,.21,farb('#e6002f'),.05,-.060);t1=txt('Folgen',.125,.6,'#ffffff',T(0,-.068,.94),o,FT);gr=fl(0,.94,.72,.21,farb('#0a9a55'),.05,-.0605);t2=txt('Gefolgt!',.115,.62,'#ffffff',T(0,-.069,.94),o,FT)
for q in range(6):fl(-.29+.29*(q%3),.60-.36*(q//3),.27,.33,farb(['#8fe0ff','#ffd98a','#ffb3d0','#b8f0b0','#d8c2ff','#ffc9a0'][q]),.03,-.058)
def an_aus(i,t):
    a=t<1.04
    for q,v in((ro,a),(t1,a),(gr,not a),(t2,not a)):q.scale=(1,1,1) if v else (.0001,)*3;q.keyframe_insert('scale',frame=i)
runde(an_aus)
J=human(None,'#f3c4a0','#6b3518','#ff8c42','#3a78c2',long=True,wer='f1')
def f(i,t):
    u=sm(.55,1.0,t);z=sm(1.25,1.45,t);an(J,i,t,(-.62,Y-.35,1),.62*(1-z)+.1*z,L=(-.3-2.2*z,0,-.25*z),R_=(-.3-1.42*u*(1-z)-2.3*z,0,-.45*u*(1-z)+.25*z),kopf=(-.05,0,.55*u*(1-z)),hop=.16*abs(math.sin((t-1.25)*7))*z);mimik(J['F'],i,t,'lach' if t<1.1 else dict(auf=.8),1.,.95,(.25*(1-z),.0),.012)
runde(f);HOOK.append(funken((.45,Y-.4,2.4),60,3,'#ff7fae',.9,1.04,1.,1.2,.035))
fahrt(lambda u:(lerp((-.35,Y-4.9,2.35),(.05,Y-4.2,2.45),u),lerp((.02,Y,2.45),(.10,Y,2.45),u)),30)
