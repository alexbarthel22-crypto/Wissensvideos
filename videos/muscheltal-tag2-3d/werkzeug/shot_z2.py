exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.4,.62,4.8);insel();meer();platz();strand((-2.2,-.9),16,4,lambda x,y:abs(x)<14)
HT=[hut(False,1,True),hut(True,2,True),hut(False,3,True)];NM=namen()[::-1];rr=random.Random(11);random.Random(4).shuffle(NM);NM=[x for x in NM if 4<len(x)<12 and sum(c.isdigit() for c in x)<2]
# Reihenfolge: drei einzelne Hütten zu „Hütte! Hütte! Noch eine Hütte!“, dann der Hütten-Regen
RY=[-101.7,-94.5,-87.3,-74.7,-67.5,-60.3];L=[]
for j,y in enumerate(RY):
    for k in range(6):
        for s in(-1,1):L.append([s*(4.95+6.75*k),y,None])
for q in L:
    d=abs(q[0])/6.75*.16+(q[1]-RY[0])/42*2.0;q[2]=2.62+d+rr.uniform(-.10,.16)
for x,y,t_ in((-4.95,-101.7,-.28),(4.95,-101.7,.52),(-4.95,-94.5,1.88),(4.95,-94.5,2.45)):
    for q in L:
        if abs(q[0]-x)<.1 and abs(q[1]-y)<.1:q[2]=t_
g=G();g.ell((0,0,0),(.42,.42,.34),'matte','#ead9b4',10);ST=g.mesh('staub')
def fall(o,M,t0,h0,d=.34,wob=.05,dreh=0.):
    for i in range(-1,n+1):
        t=i/FPS;u=(t-t0)/d
        if u<0:
            if i<0 or t>t0-.15:key(o,i,Matrix.Translation((0,0,80))@M)
            continue
        if t-t0>d+.75:break
        z=h0*(1-min(1,u))*(1+min(1,u)*.0) if u<1 else 0;z=h0*(1-min(1,u)**1.7);w=t-t0-d;q=wob*math.exp(-w*7)*math.cos(w*24) if w>=0 else -.04
        key(o,i,Matrix.Translation((0,0,z))@M@T(rz=dreh*(1-min(1,u)),s=(1+q,1+q,1-1.5*q)))
for k,(x,y,t0) in enumerate(L):
    W_,D_=HT[(k*7+k//5)%3];sc_=rr.uniform(.97,1.05);M=T(x,y,1,0,0,rr.uniform(-.06,.06),sc_);nah=k<8;hh=14 if nah else 24
    fall(ob(W_),M,t0,hh,.48 if nah else .62,.05);fall(ob(D_),M,t0+(.30 if nah else .36),hh*.8,.44,.07,1.6)
    s1,s2=sign(NM[k],FI);w=.0;S0=Matrix.Translation((x+(1.55 if x<0 else -1.55),y-3.15,1))@T(s=1.42 if abs(x)<6 else 1.25);fall(ob(s1),S0,t0+.66,8,.26,.16);fall(ob(s2),S0@T(0,-.06,.62,math.pi/2),t0+.66,8,.26,.0)
    for q in range(10 if nah else 5):
        a=q/(10 if nah else 5)*math.tau+rr.random();o=ob(ST);r1=rr.uniform(1.2,2.3);s0=rr.uniform(.5,1.15)
        for i in range(-1,n+1):
            t=i/FPS-t0-.46
            if t<0:
                if i<0 or t>-.1:key(o,i,T(0,0,-40))
            elif t<.75:u=t/.7;e=1-math.exp(-4*u);key(o,i,T(x+(2.1+r1*e)*math.cos(a),y+(2.1+r1*e)*math.sin(a),1.1+.75*u,q,q,0,max(.01,s0*(.45+e)*max(0,1-u)**.8)))
            elif t<.9:key(o,i,T(0,0,-40))
for k,(x,y,p,sp) in enumerate(((-.9,-103,1,1.3),(1.0,-99,0,1.5),(-.3,-91,5,1.2),(.9,-84,3,1.4),(-1.,-77,2,1.3),(.4,-69,6,1.2))):
    J=human(None,*PAL[p],long=k%2==1,hat=k%3==0);m=mund(J);g=G();g.box((0,0,-.62),(.36,.16,.30),'cloth',['#ff4f86','#22b0a4','#ffb52e'][k%3],.05);g.box((0,-.084,-.62),(.31,.01,.04),'gold','#ffc64a',.003);g.tube([(-.08,0,-.47),(-.08,0,-.41),(.08,0,-.41),(.08,0,-.47)],.013,'wood','#5a3418',8);ob(g.mesh('koffer'),T(-.05,-.05,0),J['armL'])
    def f(i,t,J=J,x=x,y=y,sp=sp,k=k,m=m):
        if k%2:jubel(J,i,t,(x,y,1),.3*math.sin(k),k,.16,5.2,arme=1,m=m);key(J['armL'],i,T(-.185,0,1.05,-.1,.12))
        else:walk(J,i,t*1.3+k,(x,y+sp*t,1),math.pi,2.2,.8)
    runde(f)
BB=bush(1);TT=[tuft(k,300,1.1,.24) for k in(1,2)];PMx=palm(8,2)
for x,y,s in((-3.7,-110.6,.8),(3.9,-110.9,.95),(-4.6,-111.6,1.1),(4.9,-112.,1.)):ob(BB,T(x,y,1,0,0,x,s));[ob(TT[q%2],T(x*1.02+.9*math.cos(q*2.1),y+.9*math.sin(q*2.1),.99,0,0,q)) for q in range(3)]
HOOK.append(konfetti((0,-82,3),(40,46,16),700,8,1.4))
fahrt(lambda u:(catm([(.0,-118.4,1.9),(.12,-117.6,1.95),(.0,-116.8,2.1),(-.1,-116.2,3.4),(0,-116.,9.),(0,-117,17.5)],u),catm([(-.4,-95,6.2),(.4,-95,6.2),(-.3,-93,6.),(.1,-88,5.2),(0,-78,3.6),(0,-68,1.6)],u)),20)
