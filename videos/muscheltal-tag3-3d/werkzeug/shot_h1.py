exec(open(HIER+'/gemein3.py').read());EXPO=.15
tag(-2.4,.8,4.6);insel();meer(1.05);platz();RR=random.Random(3);PP=[palm(9,k) for k in(1,2,3)];BB=bush(1);TB=BVH=None
for k in range(420):   # grüner Palmen-Gürtel wie auf der Karte
    a=k*2.39996;r=rad(a)*RR.uniform(.855,.93)
    if RR.random()<.62:ob(RR.choice(PP),T(r*math.cos(a),r*math.sin(a),hoehe(r*math.cos(a),r*math.sin(a))-.1,RR.uniform(-.1,.1),RR.uniform(-.1,.1),RR.random()*6,RR.uniform(.8,1.25)))
    else:ob(BB,T(r*math.cos(a),r*math.sin(a),1,0,0,RR.random()*6,RR.uniform(2.,3.6)))
P0=[];HH=[hut(False,1),hut(True,2),hut(False,3)]
for i in range(-5,6):
    for j in range(-6,7):
        for a in range(4):
            for b in range(3):
                x=i*PX+PX/2+(a-1.5)*6.7;y=j*PY+PY/2+(b-1)*7.2;r=math.hypot(x,y)
                if r>PLAZA+6 and r/rad(math.atan2(y,x))<.83:P0.append((x,y))
# ab „ein eigenes Haus“ ploppen die Hütten von der Mitte nach außen auf, bei „VOLL“ steht alles
P0.sort(key=lambda p:math.hypot(*p)+RR.uniform(-22,22));m=len(P0);print('HUETTEN',m)
for k,(x,y) in enumerate(P0):
    t0=2.70+2.75*(k/m)**.80;o=ob(HH[k%3]);M=T(x,y,1,0,0,RR.uniform(-.06,.06),1.06)
    key(o,-1,T(0,0,-60,s=.001));f0=int(t0*FPS)
    for q,(s,z) in enumerate(((.05,0),(.55,2.6),(1.05,3.2),(1.16,1.6),(1.05,.3),(.95,0),(1.03,0),(1.,0))):
        if f0+q<=n:key(o,f0+q,Matrix.Translation((0,0,z))@M@T(s=(s,s,s*(1.12 if q in(1,2) else .94 if q==5 else 1.))))
b=boat()
for q,(x,y,a) in enumerate(((-95,-150,.4),(105,-158,-2.2),(150,-60,1.),(-160,-40,2.))):o=ob(b);[key(o,i,T(x+i*.04*math.cos(a),y+i*.04*math.sin(a),-.25,0,.03*math.sin(i*.1+q),a,3.2)) for i in range(-1,n+1,4)]
HOOK.append(konfetti((0,-150,95),(150,60,90),900,4,2.2))
def kam(u):
    e=catm([(0,-430,455),(0,-318,330),(10,-262,232),(4,-235,170),(-6,-205,112)],u);z=catm([(0,-34,0),(0,-28,0),(4,-30,0),(0,-34,0),(0,-32,0)],u);return e,z
fahrt(kam,30)
