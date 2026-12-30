exec(open(HIER+'/vorspann8.py').read())
# b1: Wetterleuchten, davor nur der Schatten von Señor Smash; bei „Ups.“ versteckt er den Schläger hinter dem Rücken
EXPO=.14;nachtstrand(.75);X=smash();X['root'].parent=WU;TS=WO('S1','smash')-.05;TU=WO('S2','ups')-.05;KF=[(0,.9)]
for t0,k in((.03,7.),(TS,9.),(TS+.42,5.)):KF+=[(t0,1.),(t0+.04,k),(t0+.10,1.4),(t0+.14,k*.8),(t0+.42,1.1)]
KF+=[(TU-.02,1.2),(TU+.08,4.2),(9,4.2)];KF=sorted(KF);weltblitz(KF);nebel(26,(-7,7,FY-9,FY-1.5),(GZ-.1,GZ+.7),2.4,.30,5,.8,-9.,(.75,.62,.95));licht3((0,6,3.5),900,(.80,.70,1.),1.5);SK=1.9;BL=[ob(tennisball(.10),None,WU) for _ in range(5)]
[key(o,0,T(x,y,hl(x,y)+.09,q,q*2,q)) for q,(o,(x,y)) in enumerate(zip(BL,((-1.3,-1.6),(.9,-2.2),(1.7,-.6),(-2.1,.2),(.2,-2.7))))]
def f(i,t):
    d=S_(TU-.02,TU+.16,t);w=math.sin(t*2.2);zu=.05*abs(math.sin((t-TU)*9))*d
    R_=(zw(-.55,.62,d),zw(2.05,.75,d),0,zw(.55,-.35,d));L=(zw(-.15,-.72,d),zw(.45,1.75,d),0,zw(-.40,-.85,d))
    steh(X,i,t,(.05,1.3,hl(0,1.3)),zw(.22,-.10,d),(.02+.12*d,.16*d,-.10*(1-d)),.0,SK,zu,L,R_,(-.12,.08),(.12,.08));smashlebt(X,i,t,max(1.1*(S_(TS+.05,TS+.10,t)*(1-S_(TS+.5,TS+.7,t))),1.15*d*(1-.9*(abs((t-TU-.32))<.05))))
runde(f);kam(lambda t:((zw(-.5,.1,S_(0,1.8,t)),-4.9+.55*S_(0,TU,t)-.0,1.35),(.05,1.3,1.95)),27)
