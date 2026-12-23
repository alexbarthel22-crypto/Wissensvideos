exec(open(HIER+'/gemein4.py').read())
tag(-2.45,.62,4.8);insel();meer();CX,CY=.6,-103.5;strand((-2.3,-.9),10,4,lambda x,y:abs(x)<16);dorf(keep=lambda x,y:y<-50 and abs(x)<60 and not(abs(x-CX)<8 and y<-93),H=[kokoshuette(k) for k in(4,5)])
ob(kokoshuette(1),T(CX,CY,1));wiese(CX,CY-2.4)
b,t_=schild('DEIN PLATZ',FT,w=2.7,sz=.46);M=T(1.45,CY-3.4,1,0,0,-.08,1.05);oa=[ob(b),ob(t_)];TW=2.30
for o,m in zip(oa,(M,M@T(0,-.06,.72,math.pi/2))):
    for i in range(-1,n+1):
        t=i/FPS;w=max(0,t-TW);key(o,i,(Matrix.Translation((5.5*w,.5*w,4.2*w-9*w*w))@m@T(rz=0,ry=5*w)) if w>0 else m)
schildf('MATHELEHRER',1.45,CY-3.4,TW-.10,1.05,w=2.7)
# Mathelehrer: graue Haare, Brille, Krawatte, Koffer
L_=human(None,'#f3c4a0','#b9b4ae','#6b5a3a','#4a4a55',wer='m2');g=G();ez=[L_['auge'+s]['_l'] for s in 'LR']
for p in ez:
    c=(p[0],p[1]-.088,p[2]);g.tube([(c[0]+.088*math.cos(q/28*math.tau),c[1],c[2]+.080*math.sin(q/28*math.tau)) for q in range(28)],.0095,'eye','#1c1c22',8,closed=True)
a,b_=sorted(ez,key=lambda p:p[0]);g.tube([(a[0]+.085,a[1]-.09,a[2]+.01),(0,a[1]-.10,a[2]+.025),(b_[0]-.085,b_[1]-.09,b_[2]+.01)],.009,'eye','#1c1c22',7);ob(g.mesh('brille'),None,L_['head'])
g=G();g.box((0,-.198,1.10),(.055,.03,.045),'cloth','#c81f3c',.012);g.tube([(0,-.205,1.08),(0,-.215,.98),(0,-.205,.84)],[.018,.036,.012],'cloth','#c81f3c',10);ob(g.mesh('krawatte'),None,L_['body'])
g=G();g.box((0,0,-.64),(.40,.16,.32),'cloth','#5a3418',.05);g.box((0,-.084,-.64),(.34,.01,.04),'gold','#ffc64a',.003);ob(g.mesh('koffer'),T(.05,-.05,0),L_['armR'])
g=G();g.box((0,0,-.30),(.045,.012,.62),'wood','#ffd98a',.004);[g.box((.012,-.008,-.04-.05*q),(.02,.004,.006),'eye','#333',.001) for q in range(11)];ob(g.mesh('lineal'),T(-.055,-.05,-.42,.9),L_['armL'])
def ln(i,t):
    u=(t-(TW-.40))/.40;z=14*(1-min(1,max(0,u))**1.7);hop=.10*abs(math.sin((t-TW)*9))*math.exp(-(t-TW)*4) if t>TW else 0;w=sm(TW+.10,TW+.30,t)
    an(L_,i,t,(-.30,CY-4.3,1+z) if u>0 else (0,0,-60),.10,L=(-.25-1.75*w+.16*math.sin(t*10)*w,0,-.25),R_=(-.10,0,.06),kopf=(-.05,.10*math.sin(t*5)*w,.10),hop=hop);mimik(L_['F'],i,t,dict(lach=1.,auf=.25+.15*math.sin(t*13)),1.,.80,(.0,.0),.030)
runde(ln);staub(-.30,CY-4.3,TW-.02,12,.5)
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,(TW,),.16);return (Vector((.22,CY-11.6,2.2))+b,Vector((.25,CY-4,2.75))+b*.5)
fahrt(kf,25)
