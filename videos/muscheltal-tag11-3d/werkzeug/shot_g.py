exec(open(HIER+'/vorspann8.py').read())
# g1: Taube Günther öffnet den Mantel voller Käse-Monde
EXPO=.32;nachtstrand(.9);J=cappy11(dicht=1.5);GU=guenther();GU['root'].parent=WU;MA=mantel(GU);licht3((-1.6,-4.4,3.6),260,(1.,.82,.58),.7);licht3((2.8,-3.,2.4),120,(.66,.76,1.),.8);LM=licht3((.75,-1.7,1.5),0,(1.,.86,.40),.4);TM=WO('G1','mond')-.10;TK=WO('G2','käse')-.04;TD=WO('G3','darum')-.05
def f(i,t):
    u=S_(TM,TM+.22,t);o=u*(1+.12*math.exp(-max(0,t-TM-.22)*7)*math.sin(max(0,t-TM-.22)*22));psst=(1-S_(TM-.15,TM,t));sp1=max(spr('G1',t),spr('G3',t));LM.data.energy=40*u;LM.data.keyframe_insert('energy',frame=i);sch=S_(TD,TD+.10,t)*(1-S_(TD+.45,TD+.65,t))
    gan(GU,i,t,(.36,-.25,0),-.16,1.28,.75*sp1,.55,.15,((.35+1.15*o+.25*sch,.25),(.35+1.15*o+.25*sch,.25)),(.05,.10*math.sin(t*2),.75*psst*math.sin(t*9)*.6-.30*(1-psst)),.0,0.,.05*sch)
    for e,s in MA:key(e,i,T(s*.30,-.13,.0,0,0,s*(zw(2.75,.30,min(1,o))),(.84,1,1)))
    k=S_(TK-.05,TK+.03,t);cap(J,i,t,(-1.22,.50,0),.42,maul=max(spr('G2',t)*(1+.35*k),.0),kopf=(-.02-.10*k*(1-S_(TK+.5,TK+.8,t)),0,.18+.10*math.sin(t*2)),lid=.30*(1-S_(TM,TM+.15,t)*(1-S_(TD,TD+.15,t))),braue=.4+.6*k*(1-S_(TD,TD+.2,t)),trau=0,ohr=.5+1.4*k,blick=(.6,-.2))
runde(f);kam(lambda t:((.05,-5.7+.35*S_(0,3,t),1.55),(.05,0,1.50)),26)
