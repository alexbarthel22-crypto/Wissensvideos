exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.4,.62,4.8);insel();meer();kplatz();strand((-2.2,-.9),16,4,lambda x,y:abs(x)<14)
HT=[kokoshuette(k,True) for k in(1,2,3)];NM=[x for x in namen()[::-1] if sum(c.isdigit() for c in x)<3 and len(x)<13 and x not in NEU];rr=random.Random(11);rr.shuffle(NM);NM=NEU[2:8]+NM
XS=[4.95,11.7,18.45,25.2,36.95,43.7,50.45,57.2];RY=[-101.7,-94.5,-87.3,-74.7,-67.5,-60.3];L=[]
for y in RY+[-47.4,-40.2]:
    for x in XS:
        if math.hypot(x,y)>50:L+=[[s*x,y,None] for s in(-1,1)]
VO=[(-4.95,-101.7,-.10),(4.95,-101.7,.14),(-4.95,-94.5,.40),(4.95,-94.5,.58),(-11.7,-101.7,.72),(11.7,-101.7,.84),(-4.95,-87.3,.92),(4.95,-87.3,1.02)];V0={(a,b):t for a,b,t in VO}
na=[q for q in L if (q[0],q[1]) not in V0];na.sort(key=lambda q:q[1]+104-(45 if abs(q[0])>40 else 0)+rr.uniform(-9,9))
for j,q in enumerate(na):q[2]=.35+1.95*(j/len(na))**.72
for q in L:
    if (q[0],q[1]) in V0:q[2]=V0[(q[0],q[1])]
L.sort(key=lambda q:V0.get((q[0],q[1]),9));print('HUETTEN',len(L))
for k,(x,y,t0) in enumerate(L):
    W_,D_=HT[(k*7+k//5)%3];M=T(x,y,1,0,0,rr.uniform(-.06,.06),rr.uniform(.94,1.02));nah=y<-86 and abs(x)<12;hh=14 if nah else 24
    fall(ob(W_),M,t0,hh,.40 if nah else .52,.06);fall(ob(D_),M,t0+.30,hh*.8,.36,.09,1.6);schildf('@'+NM[k%len(NM)],x+(2.0 if x<0 else -2.0)*(abs(x)<6)+(1.35 if x<0 else -1.35)*(abs(x)>6),y-3.35,t0+.62,1.30 if abs(x)<6 else 1.2);staub(x,y,t0+.42,9 if nah else 4)
for k,(x,y,p,sp) in enumerate(((-.9,-103.5,1,1.5),(1.0,-100,0,1.7),(-.3,-93,5,1.4),(.9,-86,3,1.6),(-1.,-79,2,1.5),(.4,-71,6,1.4),(-1.1,-66,8,1.4),(1.1,-61,7,1.4))):
    J=(human if k<3 else fern)(*((None,) if k<3 else ()),*PAL[p],long=k%2==1,hat=k%3==0) if k<3 else fern(*PAL[p],long=k%2==1,hat=k%3==0);g=G();g.box((0,0,-.62),(.36,.16,.30),'cloth',['#ff4f86','#22b0a4','#ffb52e'][k%3],.05);g.box((0,-.084,-.62),(.31,.01,.04),'gold','#ffc64a',.003);g.tube([(-.08,0,-.47),(-.08,0,-.41),(.08,0,-.41),(.08,0,-.47)],.013,'wood','#5a3418',8);ob(g.mesh('koffer'),T(-.05,-.05,0),J['armL'])
    runde(lambda i,t,J=J,x=x,y=y,sp=sp,k=k:walk(J,i,t*1.4+k,(x,y+sp*t,1),math.pi,2.2,.8))
HOOK.append(konfetti((0,-82,3),(40,46,16),700,8,1.4))
fahrt(lambda u:(catm([(.0,-117.4,1.9),(.1,-116.2,2.5),(-.1,-115.,5.2),(0,-114.5,11.),(0,-116,20.)],u),catm([(0,-95,4.6),(.2,-95,4.4),(0,-90,3.8),(0,-76,3.),(0,-62,1.6)],u)),20)
