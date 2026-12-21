EXPO=.35;NIGHT[0]=.55
himmel(hx('#0d1f52'),hx('#3a4f9e'),hx('#ff9d8a'),.05,.6,(1.,.55,.4),.9,size=.05,stren=.62,glow=(1.,.5,.4),cl=(.75,.45,.55),cl2=(.16,.18,.38),clouds=.46,stars=1.2,ge=.4)
insel(2,62,snow=True,paths=False);meer(.45,2,62);RR=random.Random(8);zs=lambda x,y:hoehe(x,y,2,62)+.55*noise.noise(Vector((x*.06,y*.06,3)))*(1-sm(.8,.95,math.hypot(x,y)/62))
g=G();R.seed(3);xtree(g,(0,0,.9),18,True,True,2.6);ob(g.mesh('baum'))
WK=haus(12,7,4.2,'#b3283a',FT,'ELFEN-WERKSTATT');WK.matrix_basis=T(-13,9,1,0,0,.35)
for x,y,r,w in((12.5,5,-.45,'#a8662f'),(17,-8,-.95,'#b5713a'),(-17,-9,.95,'#a8662f'),(5,20,-.1,'#b5713a')):
    h=haus(6,5,2.9,w);h.matrix_basis=T(x,y,zs(x,y)-.05,0,0,r);licht((x+2.2*math.sin(r),y-4.2,2.4),110,(1.,.6,.28),.4)
licht((-10,3,2.8),260,(1.,.6,.28),.5)
Z=zucker()
for k in range(6):
    for s in(-1,1):x,y=s*3.4,-9-k*4.6;ob(Z,T(x,y,zs(x,y)-.1,0,0,0 if s<0 else math.pi,1));
g=G();cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
for s in(-1,1):
    for k in range(5):
        a=Vector((s*2.8,-9-k*4.6,4.3));b=Vector((s*2.8,-9-(k+1)*4.6,4.3));P=[a.lerp(b,t/9)-Vector((0,0,3.2*t/9*(1-t/9))) for t in range(10)];g.tube(P,.025,'leaf','#1f5a30',5);[g.ell(P[t]-Vector((0,0,.09)),.085,'glow',cs[(t+k)%5],8) for t in range(1,9)]
ob(g.mesh('lk'))
XT=[]
for k in range(3):g=G();R.seed(k+20);xtree(g,(0,0,0),5,False,True,.7);XT.append(g.mesh('xt'))
for k in range(75):
    a=RR.random()*6.283;r=RR.uniform(22,50);x,y=r*math.cos(a),r*math.sin(a)
    if abs(x)<7 and y<0:continue
    ob(RR.choice(XT),T(x,y,zs(x,y)-.1,0,0,RR.random()*6,RR.uniform(.6,1.5)))
ob(schneemann(),T(2.55,-16.2,zs(2.55,-16.2)-.05,0,0,-.1,.72))
g=G();R.seed(6)
for k in range(34):
    a=-math.pi/2+R.uniform(-1.5,1.5);r=R.uniform(5.0,7.2);w,d,h=[R.uniform(.5,1.1) for _ in range(3)];c1,c2=R.choice([('#d3203a','#ffd23f'),('#2f8f5a','#ffffff'),('#3f7fd0','#ffd23f'),('#ff6fa3','#ffffff'),('#6f58d9','#ffd23f')]);x,y=r*math.cos(a),r*math.sin(a);z=zs(x,y)+h/2;rz=R.random()
    g.box((x,y,z),(w,d,h),'cloth',c1,.03,rz);g.box((x,y,z),(w*1.02,.12,h*1.02),'gold',c2,.01,rz);g.box((x,y,z),(.12,d*1.02,h*1.02),'gold',c2,.01,rz)
    for s in(-1,1):g.ell((x+s*.12,y,z+h/2+.07),(.14,.07,.09),'gold',c2,10)
ob(g.mesh('geschenke'))
for kw,x,y,d,ph in((('#f0b98d','#5a2f18','#d3203a','#2f4f8a'),-1.1,-15,math.pi,0),(('#c98a5c','#1c120d','#2f8f5a','#4a3a5a'),.2,-14.6,math.pi,.4),(('#f5c9a3','#f2cf72','#3f7fd0','#5a3a3a'),1.4,-9.5,0,.2)):
    J=human(None,*kw,hat=True,long=ph==.2)
    for i in range(-1,n+1):t=i/FPS;yy=y+(1 if d else -1)*1.1*t;walk(J,i,t+ph,(x,yy,zs(x,yy)),d,1.1)
D=quad(None,'#c98548','dog')
for i in range(-1,n+1):t=i/FPS;yy=-15.2+1.1*t;trot(D,i,t*.9,(-2.1,yy,zs(-2.1,yy)),math.pi)
licht((0,-6.5,3.5),420,(1.,.62,.3),1.2);licht((0,-3,14),260,(1.,.75,.4),1.)
g=G();g.ell((0,0,0),.028,'snowm','#fff',6);FL=g.mesh('fl')
for k in range(800):
    y=RR.uniform(-40,5);x=RR.uniform(-12,12)*(1+(y+40)/40);z=RR.uniform(.5,20);v=RR.uniform(1.1,1.9);w=RR.uniform(-.5,.5);o=ob(FL)
    for i in(0,n):t=i/FPS;key(o,i,T(x+w*t,y,z+2.-v*t,s=RR.uniform(.7,1.3) if 0 else 1+(k%5)*.12))
    for fc in fcurves(o):
        for kk in fc.keyframe_points:kk.interpolation='LINEAR'
fahrt(lambda u:(catm([(1.6,-26.5,1.9),(1.2,-24.,2.0),(.6,-21.5,2.7),(-.2,-19.5,4.4)],u),catm([(0,-5,5.4),(0,-4,6.6),(0,-2,8.6),(0,0,10.6)],u)),24)
