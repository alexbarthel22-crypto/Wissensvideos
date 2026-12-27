# Story „Heute Nacht & morgen früh“: u1 Leuchtquallen bei Nacht, u2 Sonnenaufgang am Strand
exec(open(HIER+'/vorspann6.py').read())
WY=-133.4
def quallmat(c):
    k='qualle'+c
    if k not in lib._m:
        m,N_,b,o=newmat(k);f=N_.n('ShaderNodeLayerWeight',i={'Blend':.42}).outputs['Facing'];col=C(c)
        b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.16;b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Coat Weight'].default_value=.6
        N_.set(b,'Emission Strength',N_.math('MULTIPLY_ADD',N_.math('POWER',f,1.7),1.25,.16));N_.set(b,'Alpha',N_.math('MULTIPLY_ADD',f,.40,.66));lib._m[k]=m
    return lib._m[k]
def qualle(p,s,c,c2,seed=1,dreh=0.,nick=0.,gesicht=True,e=60.):
    J=_e(T(p[0],p[1],p[2],nick,0,dreh,s));rg=random.Random(seed)
    pr=[(.02,.80),(.22,.785),(.42,.73),(.60,.62),(.73,.46),(.80,.28),(.83,.10),(.86,-.04),(.80,-.10),(.70,-.03),(.50,.06),(.2,.10),(.02,.11)];m=96;v=[];F=[]
    for q,(r,z) in enumerate(pr):
        w=max(0,1-abs(q-7)/3.2)
        for a in range(m):t=a/m*math.tau;rr=r*(1+.045*w*math.cos(10*t));v.append((rr*math.cos(t),rr*math.sin(t),z-.055*w*math.cos(10*t)))
    for q in range(len(pr)-1):
        for a in range(m):F.append((q*m+a,(q+1)*m+a,(q+1)*m+(a+1)%m,q*m+(a+1)%m))
    me=bpy.data.meshes.new('glocke');me.from_pydata(v,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(quallmat(c));ob(me,None,J)
    g=G()   # Fangfäden am Rand
    for a in range(15):
        t=a/15*math.tau+.1;L=rg.uniform(.9,1.65);ph=rg.random()*6.28
        g.tube([(.78*math.cos(t)*(1-.18*u/11)+.07*math.sin(ph+u*.8),.78*math.sin(t)*(1-.18*u/11)+.07*math.cos(ph+u*.7),-.04-L*u/11) for u in range(12)],[.030*(1-.72*u/11) for u in range(12)],'shell',c2,8)
    ob(nurmat(g.mesh('faden'),neon(c2,.75)),None,J)
    g=G()   # gekräuselte Mundarme
    for a in range(5):
        t=a/5*math.tau+.4;L=rg.uniform(.9,1.25)
        for sg in(0,1):g.tube([(.24*math.cos(t+sg*.35)+.085*math.sin(u*1.35+a+sg*1.7),.24*math.sin(t+sg*.35)+.085*math.cos(u*1.35+a),.06-L*u/15) for u in range(16)],[.075*(1-.78*u/15)*(1+.3*math.sin(u*2.2+sg)) for u in range(16)],'shell',c,10)
    ob(nurmat(g.mesh('arme'),quallmat(c2)),None,J)
    g=G()   # Leuchtpunkte
    for a in range(16):
        t=a/16*math.tau+.2;el=.78 if a%2 else .42;r=.80*math.cos(el*1.05)+.02;g.ell((r*math.cos(t),r*math.sin(t),.80*math.sin(el*1.0)+.01),(.045,.045,.045),'shell','#ffffff',10)
    pkt_=[x for x in [g.mesh('punkte')]][0]
    if not gesicht:ob(nurmat(pkt_,neon('#ffffff',1.6)),None,J)
    if gesicht:
        def auf(x,z):   # Punkt auf der Glocke, vorn
            r=np.interp(z,[-.04,.10,.28,.46,.62,.73],[.86,.83,.80,.73,.60,.42]);return -math.sqrt(max(0,r*r-x*x))
        W_=G();P_=G();H_=G();M_=G();B_=G()
        for sg in(-1,1):
            x,z=.27*sg,.30;y=auf(x,z);P_.ell((x,y+.02,z),(.105,.060,.130),'shell','#12081f',28);H_.ell((x-.035,y-.038,z+.050),(.036,.016,.042),'shell','#ffffff',16);H_.ell((x+.040,y-.036,z-.050),(.017,.010,.019),'shell','#ffffff',12)
            x2=.44*sg;B_.ell((x2,auf(x2,.135)+.012,.135),(.078,.028,.045),'shell','#ff7fb0',18)
        M_.tube([(.115*math.sin(q/10*2.4-1.2),auf(0,.17)-.012,.205-.075*math.cos(q/10*2.4-1.2)) for q in range(11)],.017,'shell','#3a0f3a',10)
        ob(P_.mesh('augen'),None,J);ob(nurmat(H_.mesh('glanz'),neon('#ffffff',1.5)),None,J);ob(nurmat(B_.mesh('wange'),neon('#ff6fa8',.8)),None,J);ob(M_.mesh('mund'),None,J)
    licht((p[0],p[1],p[2]+.25*s),e*s,tuple(C(c)),.45*s);licht((p[0],p[1]-.5*s,p[2]-.9*s),e*.7*s,tuple(C(c)),.3*s)
    return J
def ringe(x,y,r,c):
    g=G()
    for k,q in enumerate((1.,1.55,2.15)):g.tube([(x+r*q*math.cos(a/64*math.tau),y+r*q*math.sin(a/64*math.tau),.035) for a in range(64)],.022*(1-.25*k),'shell',c,6,closed=True)
    ob(nurmat(g.mesh('ringe'),neon(c,.9-.0*k)))
if SHOT=='u1':
    nachthimmel(st=.62,mond=1.0);EXPO=.22;IN=insel(paths=False);meer(.62,wave=.75);dorf(keep=lambda x,y:-98<y<-40 and abs(x)<60)
    A=[palm(8,k) for k in(1,2,3)]
    for k,(x,y,r,s) in enumerate(((-9.5,-122,.1,1.15),(10.8,-121,-.12,1.1),(-15,-117,.05,1.),(16.5,-115,-.05,1.05),(-5.8,-112,.0,.9))):ob(A[k%3],T(x,y,hoehe(x,y)-.1,0,r,k*1.9,s))
    for k,(x,y,rz) in enumerate(((-6.6,-116.,.35),(6.2,-117.,-.35),(.2,-111.,0),(-13.5,-111.,.4),(13.6,-111.,-.4))):ob(hut(k%2==1,k+2),None,_e(T(x,y,hoehe(x,y),0,0,rz)));licht((x*.97,y-3.2,2.4),170,(1.,.62,.30),.35)
    for k,(x,y,c) in enumerate(((-2.05,-131.6,0),(2.86,-131.6,1))):
        J=[dilara,ich][c]();z=hoehe(x,y);steh(J,2,.3,(x,y,z),(.35 if x<0 else -.35),(.05,0,0),L=(-2.5,.45,0,-.35),R_=(-2.4,.5,0,.35) if c else (-1.2,.9,0,.1));mund(J,2,.3,trocken=False,blick=(.10 if x<0 else -.1,-.05),oh=.35,lach=.9,auf=.5)
        licht((x*.8,y-2.6,1.6),95,(.45,.85,1.),.6)
    qualle((.35,-138.9,1.62),1.42,'#12b4ff','#6fe6ff',1,.05,.05,e=46);ringe(.35,-138.9,1.25,'#8ff0ff')
    qualle((-2.35,-137.6,.98),.86,'#ff36b8','#ff8fe0',2,.30,.08,e=44);ringe(-2.35,-137.6,.72,'#ff9fe6')
    qualle((3.15,-137.2,1.12),.92,'#7a48ff','#b99aff',3,-.32,.05,e=46);ringe(3.15,-137.2,.76,'#cdb0ff')
    for k,(x,y,s,c) in enumerate(((-4.6,-135.6,.55,'#1fe0b4'),(5.3,-135.6,.50,'#ff7a2e'))):qualle((x,y,.62*s+.35),s,c,c,k+5,-.35 if x>0 else .35,0,True,50)
    rg=random.Random(4);g=G();[g.ell((rg.uniform(-7,7),rg.uniform(-142,-132),rg.uniform(.2,4.2)),(.022,.022,.022),'shell','#bff6ff',8) for _ in range(120)];ob(nurmat(g.mesh('glitzer'),neon('#bff6ff',4.)))
    fahrt(lambda u:((0,-148.6,2.25),(0,-133.,2.75)),36)
if SHOT=='u2':
    lib.NIGHT[0]=.12;EXPO=.12
    himmel(hx('#3a62d8'),hx('#ff4a78'),hx('#ff9420'),.10,math.pi,(1.,.60,.28),4.2,size=.05,stren=.86,cl=(1.55,.80,.62),cl2=(.85,.36,.56),clouds=.47,glow=(1.,.50,.16),ge=.35)
    IN=insel(paths=False);meer(.85,wave=.6);A=[palm(8,k) for k in(1,2,3)];CY=-126.6;Z=lambda x,y:hoehe(x,y);GZ=Z(0,CY)
    g=G();g.ell((0,-2900,190),(150,150,150),'shell','#ffe08a',64);so=ob(nurmat(g.mesh('sonne'),neon('#ffd45e',3.2)));so.visible_diffuse=False
    for k,(x,y,r,s) in enumerate(((-4.15,-130.6,.10,.50),(4.35,-130.8,-.12,.47),(-5.3,-129.6,-.05,.42))):ob(A[k%3],T(x,y,Z(x,y)-.1,0,r,k*2.3,s))
    J=luisa();x,y=-1.12,CY;steh(J,2,.35,(x,y,Z(x,y)),math.pi-.20,(.02,.05,0),L=(-2.75,.35,0,-.34),R_=(-2.75,.35,0,.34),s=1.12);mund(J,2,.35,trocken=False,lach=1.,auf=.35)
    BR=float(os.environ.get('BR','.8'));K=cappy(dicht=1.5,frucht=True);x,y=1.16,CY+.1;cap(K,2,.5,(x,y,Z(x,y)),math.pi+.28,1.12,.62,(.02,.06,0),blinz=False,braue=BR,trau=.42,blick=(0,.1))
    for q,(x,y) in enumerate(((-2.7,-125.2),(2.7,-125.0),(0,-125.3),(3.3,-127.),(-3.3,-127.))):ob(strandkram()[q%5],T(x,y,Z(x,y),0,0,q*1.7,1.3))
    licht((-2.4,CY+5.2,GZ+2.4),560,(1.,.94,.88),1.3);licht((3.0,CY+4.6,GZ+1.8),760,(.90,.95,1.),1.1)
    fahrt(lambda u:((0,CY+6.5,GZ+1.15),(0,CY,GZ+.44)),33.9)
if SHOT=='u3':   # Story „Cappy hilft dir“: Tagstrand mit türkisem Meer; halbe Melone versteckt in der linken Palmenkrone
    himmel(hx('#0b55d4'),hx('#3fa8ff'),hx('#a8e6ff'),.80,.55,(1.,.90,.74),4.4,stren=.95,glow=(.7,.9,1.),cl=(1.35,1.32,1.28),cl2=(.62,.76,.95),clouds=.50,ge=0.);EXPO=.1;IN=insel(paths=False);meer(wave=.6);A=[palm(8,k) for k in(1,2,3)];CY=-126.6;Z=lambda x,y:hoehe(x,y);GZ=Z(0,CY)
    E0=Vector((0,CY+8.2,GZ+1.75));Z0=Vector((0,CY,GZ+1.95));L0=30
    for k,(x,y,r,s) in enumerate(((2.55,-128.6,-.05,.47),(-3.1,-129.2,.05,.50),(4.2,-130.4,.05,.42))):ob(A[k%3],T(x,y,Z(x,y)-.1,0,r,k*2.3,s))
    BB=bush(1)
    for x,y,s in((3.0,-128.2,.8),(-3.0,-128.6,.85),(2.2,-129.0,.5)):ob(BB,T(x,y,Z(x,y)-.05,0,0,x*2,s))
    for q,(x,y) in enumerate(((2.6,-123.4),(-2.2,-123.2),(-.4,-123.),(1.0,-122.6),(-2.9,-124.4))):ob(strandkram()[q%5],T(x,y,Z(x,y),0,0,q*1.7,1.3))
    # Pixel (im 1080x1920-Bild) -> Weltpunkt in Tiefe d
    def welt(px,py,d):
        M=look(E0,Z0);k=32/L0/1920;return M@Vector(((px-540)*k*d,(960-py)*k*d,-d))
    def halbe(p,r,roll):
        M=look(E0,Z0);e=_e(T(*p)@M.to_3x3().to_4x4()@T(ry=.30,rx=-.12)@Matrix.Rotation(roll,4,'Z'));g=G();g.lathe([(.001,.012*r),(.80*r,.012*r),(.81*r,0)],'shell','#ff3b4e',48);ob(nurmat(g.mesh('fleisch'),neon('#f0283c',.28)),None,e);g=G();g.lathe([(.001,.004*r),(.87*r,.004*r),(.88*r,-.01*r)],'shell','#fff4d8',48);ob(nurmat(g.mesh('rand'),neon('#e9f2c8',.25)),None,e);g=G();g.lathe([(.88*r,0),(1.*r,-.02*r),(.96*r,-.30*r),(.75*r,-.68*r),(.4*r,-.93*r),(.001,-r)],'shell','#1f8a3a',48)
        for q in range(15):
            a=q*2.4;w=(.18+.50*math.sqrt(q/15))*r;g.ell((w*math.cos(a),w*math.sin(a),.022*r),(.035*r,.06*r,.03*r),'shell','#1a0c10',10)
        ob(g.mesh('melone'),None,e)
    MP=[float(q) for q in os.environ.get('MEL','122,768,9.75,.135').split(',')];halbe(welt(*MP[:3]),MP[3],.5)
    licht((-2.5,CY+6.5,GZ+3.2),260,(1.,.95,.88),1.4)
    fahrt(lambda u:(tuple(E0),tuple(Z0)),L0)
