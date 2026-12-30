exec(open(HIER+'/vorspann8.py').read())
# v1: Die zehn Vermissten rollen auf dem Stufen-Sofa herein
EXPO=.34;nachtstrand();SO_,LE=sofaleute();J=cappy11(dicht=1.4);licht3((-3.4,-6.6,5.2),620,(1.,.86,.68),1.2);licht3((3.8,-5.2,4.6),380,(.78,.84,1.),1.2);TW=WO('V1','wir')-.05;TS=WO('V1','sofort')-.05;TA=.62
def f(i,t):
    u=min(1,t/TA);e=1-(1-u)**2.4;z=-max(0,t-TA);bo=.07*math.exp(z*6)*math.sin(-z*22)*(t>TA);key(SO_,i,T(zw(6.6,.16,e),1.6,hl(0,1.6)+.16,0,-.10*(1-u)*(t<TA)+bo,0));
    for q,Z in enumerate(LE):sitzt(Z,i,t,q,1. if t<TW else zw(1.,.25,S_(TW,TW+.3,t)),q*.7);mund(Z,i,t,trocken=False,lach=1.,ruf=.65*(t<TW+.2),off=1.)
    s_=S_(TS-.04,TS+.04,t);cap(J,i,t,(-1.42,-.75,0),zw(.95,.05,S_(TW-.15,TW+.1,t)),maul=spr('V1',t)*(1+.3*s_),kopf=(-.04,0,.10*math.sin(t*3)),braue=.9,ohr=1.4,hop=.12*abs(math.sin(t*8))*(t<TW)+.10*abs(math.sin((t-TS)*9))*s_)
runde(f);kam(lambda t:((.15-.15*S_(0,2,t),-6.4+.4*S_(TA,3.6,t)+.05*math.exp(-max(0,t-TA)*7)*math.sin(t*50)*(t>TA),2.35),(0,1.2,2.25)),25)
