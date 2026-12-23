exec(open(HIER+'/gemein4.py').read())
tag(-2.2,.62,4.8);insel();meer();kplatz();strand((-2.2,-.9),18,4,lambda x,y:abs(x)<14)
NM=[x for x in namen()[::-1] if sum(c.isdigit() for c in x)<3 and len(x)<13 and x not in NEU];rr=random.Random(17);rr.shuffle(NM);NM=NEU+NM
XS=[4.95,11.7,18.45,25.2,36.95,43.7,50.45,57.2];L=[]
for y in(-101.7,-94.5,-87.3,-74.7,-67.5,-60.3,-47.4,-40.2,-33.,-20.4,-13.2,-6.):
    for x in XS:
        if math.hypot(x,y)>48:L+=[[s*x,y] for s in(-1,1)]
L.sort(key=lambda q:math.hypot(q[0],q[1]+98)+rr.uniform(-9,9));print('HUETTEN',len(L))
for k,(x,y) in enumerate(L):
    u=k/len(L);t0=(.02+.85*(u/.14)) if u<.14 else .94+1.45*((u-.14)/.86)**.85;nah=y<-86 and abs(x)<20;M=T(x,y,1,0,0,rr.uniform(-.06,.06),rr.uniform(.94,1.02));W_,D_=HT[(k*7+k//5)%3]
    fall(ob(W_),M,t0,20,.42,.08);fall(ob(D_),M,t0,21,.48,.10,.5);staub(x,y,t0+.40,8 if nah else 4)
    if y<-60:schildf('@'+NM[k%len(NM)],x+(1.35 if x<0 else -1.35),y-3.35,t0+.35,1.25)
rr=random.Random(3)
for k in range(12):
    x=rr.uniform(-1.4,1.4);y=-107+k*3.6;J=fern(*PAL[k%10],long=k%2==0);ph=rr.random()*6;runde(lambda i,t,J=J,x=x,y=y,ph=ph,k=k:walk(J,i,t*1.6+ph,(x,y+(1 if k%2 else -1)*2.2*t,1),math.pi if k%2 else 0,2.4,.9))
HOOK.append(konfetti((0,-88,3),(46,40,20),900,8,1.4))
BU=[(.94+.09*q,(((q*37)%70)-35,-70+((q*23)%40),30+((q*11)%14)),['#ff4f9a','#ffc23a','#4fd8ff','#a46bff','#7ad04f'][q%5],13,90) for q in range(14)];FW=feuerwerk(BU);fo=ob(FW(-9))
def fwh(f):
    old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
HOOK.append(fwh)
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,[.95,1.15,1.4],.35);return (weich([(9,-121,5.5),(7,-122,9.),(1,-126,18.),(-10,-128,27.),(-18,-127,33.)],u)+b,weich([(1,-98,4.),(0,-94,4.),(0,-84,3.),(1,-72,1.),(3,-66,0.)],u)+b*.4)
fahrt(kf,21)
