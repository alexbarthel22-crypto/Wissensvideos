exec(open(HIER+'/gemein3.py').read())
EXPO=.5;NIGHT[0]=.55
himmel(hx('#0b1a4d'),hx('#3f55ad'),hx('#ffa38f'),.05,.6,(1.,.55,.4),.9,size=.05,stren=.7,glow=(1.,.5,.4),cl=(.75,.5,.65),cl2=(.16,.18,.4),clouds=.5,stars=1.6,ge=.4)
insel(2,62,snow=True,paths=False);meer(.45,2,62);RR=random.Random(8);zs=lambda x,y:hoehe(x,y,2,62)+.55*noise.noise(Vector((x*.06,y*.06,3)))*(1-sm(.8,.95,math.hypot(x,y)/62))
g=G();R.seed(3);xtree(g,(0,0,0),18,True,True,2.6);ob(g.mesh('baum'),T(0,6,zs(0,6)-.1,0,0,0,.52))
WK=haus(12,7,4.2,'#b3283a',FT,'WINTER-HERZ');WK.matrix_basis=T(-11.5,8,zs(-11,8)-.1,0,0,.5)
for x,y,r,w in((10.5,4,-.5,'#a8662f'),(9,-7,-.95,'#b5713a'),(-9.2,-6,.95,'#a8662f')):
    h=haus(6,5,2.9,w);h.matrix_basis=T(x,y,zs(x,y)-.05,0,0,r);licht((x+2.6*math.sin(r),y-4.2,2.4),130,(1.,.6,.28),.4)
Z=zucker()
for k in range(4):
    for s in(-1,1):x,y=s*3.3,-13.5+k*4.4;ob(Z,T(x,y,zs(x,y)-.1,0,0,0 if s<0 else math.pi,1))
g=G();cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
for s in(-1,1):
    for k in range(3):
        a=Vector((s*2.7,-13.5+k*4.4,4.3));b=Vector((s*2.7,-13.5+(k+1)*4.4,4.3));P=[a.lerp(b,t/9)-Vector((0,0,3.2*t/9*(1-t/9))) for t in range(10)];g.tube(P,.025,'leaf','#1f5a30',5);[g.ell(P[t]-Vector((0,0,.09)),.085,'glow',cs[(t+k)%5],8) for t in range(1,9)]
ob(g.mesh('lk'))
XT=[]
for k in range(3):g=G();R.seed(k+20);xtree(g,(0,0,0),5,False,True,.7);XT.append(g.mesh('xt'))
for k in range(70):
    a=RR.random()*6.283;r=RR.uniform(17,50);x,y=r*math.cos(a),r*math.sin(a)
    if abs(x)<8 and y<8:continue
    ob(RR.choice(XT),T(x,y,zs(x,y)-.1,0,0,RR.random()*6,RR.uniform(.6,1.4)))
ob(schneemann(),T(2.25,-16.2,zs(2.25,-16.2)-.05,0,0,-.25,.62))
# Geschenke mit den Code-Buchstaben
def paket(x,y,w,h,c1,c2,rz,b=None):
    g=G();z=zs(x,y)-.02;m=T(x,y,z,0,0,rz);g.box((0,0,h/2),(w,w*.9,h),'cloth',c1,.02);g.box((0,0,h-.035),(w*1.06,w*.96,.07),'cloth',V(c1,.0),.015);g.box((0,0,h+.004),(.07,w*.97,.012),'gold',c2,.004);g.box((0,0,h+.004),(w*1.07,.07,.012),'gold',c2,.004)
    for s in(-1,1):g.ell((s*.075,0,h+.055),(.085,.04,.055),'gold',c2,12)
    g.ell((0,0,h+.05),.032,'gold',c2,10);o=ob(g.mesh('pk'),m)
    if b:ob(text(b,FT,.205,.008,w*.6,V(c1,.0) and '#e0b264',None,.003),T(0,-w*.45-.012,(h-.07)/2,math.pi/2),o)
CO='WEIHNACHT26';FA=['#d3203a','#2f8f5a','#3a67c9','#c2418f','#7a4fd0'];x0=-2.12
for k,b in enumerate(CO):
    x=-2.05+k*.41;paket(x,-19.3+(.0,.34,.08,.42,.12)[k%5],.37,(.40,.62,.46,.70,.36)[k%5],FA[(k*2)%5],'#ffd05a',(-.10,.07,.0,.11,-.06)[k%5]*.8,b)
for k in range(16):
    s=(-1,1)[k%2];x=s*RR.uniform(1.75,2.7);y=RR.uniform(-18.2,-15.4)
    if s>0 and abs(y+16.2)<.8:continue
    w=RR.uniform(.4,.75);paket(x,y,w,RR.uniform(.4,.8),RR.choice(FA),RR.choice(['#ffd05a','#ffffff']),RR.uniform(-.4,.4))
# Figuren
paket(-.52,-18.45,.6,.42,'#3a67c9','#ffffff',.1);paket(.55,-18.45,.6,.42,'#c2418f','#ffd05a',-.1)
for J_,x,ph in((human(None,'#f0b98d','#6b3518','#d3203a','#3a5a9a',long=True,hat=True,wer='f1'),-1.02,.3),(human(None,'#8a5a3a','#1c120d','#2f9f6a','#4a3a5a',hat=True,wer='m2'),.02,.9),(human(None,'#f5c9a3','#e8c070','#3f8fe0','#5a3a3a',long=True,hat=True,wer='f2'),1.02,1.5)):
    y=-17.7-.15*abs(x);z=zs(x,y)
    for i in range(-1,n+1):
        t=ph;an(J_,i,t,(x,y,z),-.14*x,L=(-.35,0,-.1) if x<.5 else (-2.5,0,-.2),R_=(-2.6,0,.2) if x<.5 else (-.35,0,.1),kopf=(-.06,.05*x,0),hop=0);mimik(J_['F'],i,t,'lach',1.,.8,(0,.02),.014)
D=pelztier('hund','sitz' if 0 else 'steh',.45,None,0,3);[leben(D,i,.4,(-.52,-18.45,zs(-.5,-18.5)+.42),.1,0,1.,0) for i in range(-1,n+1)]
D=pelztier('pinguin','steh',.42,None,0,5);[leben(D,i,.8,(.55,-18.45,zs(.5,-18.5)+.42),-.1,1,1.,0) for i in range(-1,n+1)]
for p,e,c,r in(((-1.5,-22.,2.6),130,(1.,.72,.45),.8),((2.6,-21.,3.2),90,(.7,.8,1.),.8),((0,-14.5,3.2),220,(1.,.62,.3),1.),((0,-1,8),500,(1.,.75,.4),1.2),((-8,1,3),260,(1.,.6,.28),.5)):licht(p,e,c,r)
g=G();g.ell((0,0,0),.022,'snowm','#fff',6);FL=g.mesh('fl')
for k in range(420):y=RR.uniform(-22,2);ob(FL,T(RR.uniform(-1,1)*(26+y)*.5,y,RR.uniform(2.9 if y<-15 else .9,13),s=1+(k%5)*.22))
# Nebelbänke: je weiter hinten und außen, desto dichter
for q,(y,st_,hh) in enumerate(((-20.6,.55,2.0),(-13,1.,4.6),(-3,1.3,6.5),(2.5,1.1,7.),(12,1.6,12.),(24,1.6,17.))):
    m,N_,b,o=newmat('nebel%d'%q);P=N_.n('ShaderNodeNewGeometry').outputs['Position'];x=N_.n('ShaderNodeSeparateXYZ',i={0:P}).outputs;sz=(.75,.35,.2,.16,.14,.12)[q]
    no=N_.noise(N_.n('ShaderNodeVectorMath',operation='ADD',i={0:P,1:(q*13.7,0,q*5.1)}).outputs[0],sz,6);br=(26+y)*.375
    aussen=N_.math('ADD',.0 if q==0 else .22,N_.math('MULTIPLY',N_.ss(N_.math('ABSOLUTE',x[0]),br*(.6 if q==0 else .4),br*1.05),1.1));hf=N_.math('SUBTRACT',1.,N_.ss(x[2],hh*.15,hh))
    al=N_.math('MINIMUM',N_.math('MULTIPLY',N_.math('MULTIPLY',N_.ss(no,.3,.62),hf),N_.math('MULTIPLY',aussen,st_)),.93)
    N_.set(b,'Base Color',(0,0,0,1));N_.set(b,'Specular IOR Level',0.);N_.set(b,'Emission Color',(.62,.66,.92,1));N_.set(b,'Emission Strength',.72);N_.set(b,'Alpha',al)
    me=bpy.data.meshes.new('nb');W=60;me.from_pydata([(-W,y,-.5),(W,y,-.5),(W,y,hh+.5),(-W,y,hh+.5)],[],[(0,1,2,3)]);me.materials.append(m);o_=ob(me);o_.visible_shadow=False;o_.visible_diffuse=False
def hk(f):sc.cycles.transparent_max_bounces=16;sc.render.use_motion_blur=False
HOOK.append(hk)
fahrt(lambda u:((0,-26.1,2.3),(0,-19,2.08)),24)
