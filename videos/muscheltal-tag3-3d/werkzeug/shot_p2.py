exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True;EXPO=.75
nacht();insel();meer(.6);HG=[kokoshuette(k) for k in(4,5)];dorf(keep=lambda x,y:-100<y<-50 and abs(x)<60 and abs(x)>9,H=HG);W_,D_=kokoshuette(1,True);CY=-103.5
fall(ob(W_),T(0,CY,1),.45,13,.42,.07);fall(ob(D_),T(0,CY,1),1.05,10,.34,.10,2.4);staub(0,CY,.85,14);schildf('@dein.name',.35,CY-3.6,1.62,1.1,w=2.7)
l=lantern();[ob(l,T(x,y,1)) for x,y in((-3.4,CY-3.),(3.6,CY-3.),(-4,CY+4),(4,CY+4))]
for x,y,e in((-3.4,CY-3.4,150),(3.6,CY-3.4,150),(0,CY-6,180)):licht((x,y,3.5),e,(1.,.72,.38),.35)
TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T(rr.uniform(-6,6),CY-rr.uniform(2.6,6.4),.99,0,0,q)) for q in range(22)]
# Glühwürmchen
g=G();g.ell((0,0,0),(.035,.035,.035),'glow','#ffe27a',8);GW=g.mesh('gw')
for k in range(40):
    o=ob(GW);a,b,c,p=rr.uniform(-4,4),rr.uniform(-8,-2),rr.uniform(1.4,4.6),rr.random()*6;runde(lambda i,t,o=o,a=a,b=b,c=c,p=p:key(o,i,T(a+.5*math.sin(t+p),CY+b+.4*math.cos(t*1.3+p),c+.3*math.sin(t*1.7+p),s=.6+.5*math.sin(t*5+p))))
HOOK.append(funken((0,CY-3.8,2.2),70,3,'#ffe28a',1.2,1.75,1.,1.,.035))
fahrt(lambda u:(catm([(1.5,CY-11.4,2.0),(.7,CY-10.4,2.3),(0,CY-9.4,2.5)],u),catm([(0,CY,4.4),(0,CY,3.4),(.1,CY,2.9)],u)),25)
