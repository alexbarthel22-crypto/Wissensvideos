exec(open(HIER+'/vorspann8.py').read())
# o1: Oma hängt strickend als Mond am Himmel, Cappy setzt die Sonnenbrille auf
EXPO=.28;nachtstrand(1.1);J=cappy11(dicht=1.6);BR_=sbrille(J);O=oma11();oe=_e(None,WU);O['root'].parent=oe;SZ=strickzeug(O['body']);SZ.matrix_basis=T(0,-.44,.86);TB=WO('O1','aber')-.06;TS=WO('O1','blendet')-.10;OP=Vector((.55,13.,8.3));HA=halo((OP.x,OP.y+2.6,OP.z+.3),8.5,1.9,(1.,.88,.58));SC=mond((0,0,0),3.1,2.4);SC.parent=WU;SC.location=(OP.x,OP.y+2.4,OP.z+.2)
OL=licht3((OP.x-1.5,OP.y-4.5,OP.z+1),900,(1.,.92,.78),1.);licht3((-2.2,-4.8,2.6),150,(1.,.84,.66),.8);CL=licht3((1.4,1.8,4.2),260,(1.,.88,.60),.8)
def f(i,t):
    st=math.sin(t*17);key(oe,i,T(OP.x+.10*math.sin(t*1.3),OP.y,OP.z-3.0+.14*math.sin(t*1.9),0,.10*math.sin(t*1.6),0,3.3));steh(O,i,t,(0,0,0),0,(.12,.10*math.sin(t*1.5),.10*math.sin(t*2)),.0,1.,0,(-.85+.05*st,1.35,0,.42),(-.85-.05*st,1.35,0,-.42),(-1.15+.25*math.sin(t*3),.9),(-1.15-.25*math.sin(t*3),.9),boden=False);mund(O,i,t,trocken=False,lach=1.,ruf=.0,off=1.);key(SZ,i,T(0,-.42,.24,0,.10*math.sin(t*2.1),.06*st,(1,1,.62)))
    hb=1-S_(TB-.10,TB+.12,t);u=S_(TS-.16,TS,t);b=.02*math.exp(-max(0,t-TS)*14)*math.cos(max(0,t-TS)*40)*(t>TS);key(BR_,i,T(0,-.10*(1-u),1.15*(1-u)+b,-.5*(1-u),0,0,1.) if t>TS-.18 else T(0,0,-90,s=.001))
    HA.scale=(1+.05*math.sin(t*9),)*3;HA.keyframe_insert('scale',frame=i);cap(J,i,t,(-.42,-1.0,0),zw(.55,.0,1-hb),maul=spr('O1',t)*.8,kopf=(-.40*hb-.03,.05*math.sin(t*2),.55*hb),lid=.36,braue=.15,ohr=.5,blick=(.4*hb,.6*hb),blinz=t<TS-.2)
runde(f);kam(lambda t:((-.25,-5.6+.25*t*.4,1.15),(.02,3.,3.32)),23)
