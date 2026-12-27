"""Neue Modelle für Tag 7: Alarmknopf, Drehleuchte, Schlafmütze, Bar, Thronsaal, Lostrommel, Bauplan-Tafel, Leuchtturm, kosmischer Fisch, Kronen-Karpfen, Bett"""
def alarmknopf():
    r=_e();g=G();g.lathe([(.001,0),(1.38,0),(1.38,.08),(1.30,.36),(1.20,.44),(1.02,.44),(.98,.34),(.001,.34)],'shell','#ffc22e',72)
    for q in range(20):a=q/20*math.tau;g.tube([(1.372*math.cos(a),1.372*math.sin(a),.07),(1.30*math.cos(a+.10),1.30*math.sin(a+.10),.36)],.062,'matte','#17181f',8)
    ob(g.mesh('sockel'),None,r);k=_e(T(0,0,.30),r);g=G();g.lathe([(.93,0),(.93,.30),(.90,.42),(.80,.52),(.60,.58),(.30,.60),(.001,.605)],'shell','#c40018',72);ob(nurmat(g.mesh('knopf'),neon('#c80018',.12)),None,k)
    g=G();g.tube([(.945*math.cos(a),.945*math.sin(a),.05) for a in(q/64*math.tau for q in range(64))],.035,'gold','#dfe3ea',10,closed=True);ob(g.mesh('ring'),None,k)
    g=G();g.box((0,-1.50,.40),(2.05,.07,.50),'matte','#ffffff',.05);g.box((0,-1.46,.40),(2.19,.07,.64),'matte','#e8102a',.06);[g.tube([(s*.8,-1.40,0),(s*.8,-1.40,.5)],.05,'wood','#7a4c26',8) for s in(-1,1)];ob(g.mesh('plakette'),None,r);ob(text('NICHT DRÜCKEN!',FT,.30,.015,1.86,'#e8102a'),T(0,-1.545,.40,math.pi/2),r);return r,k
def knopfdruck(K,i,u):key(K[1],i,T(0,0,.30-.24*u))
def drehleuchte(p,ph=0.,e=900,h=2.6):
    """Alarmleuchte auf Mast, Lichtkegel dreht sich; liefert f(i,t,staerke)"""
    r=_e(T(*p));g=G();g.tube([(0,0,0),(0,0,h)],.07,'matte','#2b2f3a',12);g.lathe([(.001,h),(.24,h),(.24,h+.10),(.20,h+.12)],'matte','#2b2f3a',24);ob(g.mesh('mast'),None,r);g=G();g.lathe([(.19,h+.12),(.19,h+.34),(.13,h+.46),(.001,h+.50)],'shell','#ff1030',28);gl_=ob(nurmat(g.mesh('glas'),neon('#ff0018',1.5)),None,r);gl_.visible_shadow=False;L=[]
    for q in(0,1):
        l=licht((0,0,0),e,(1.,.05,.06),.12);l.data.type='SPOT';l.data.spot_size=1.15;l.data.spot_blend=.6;L.append(l)
    po=licht((p[0],p[1]-.6,p[2]+h+.3),260,(1.,.03,.04),.2)
    def f(i,t,k=1.):
        for q,l in enumerate(L):
            key(l,i,T(p[0],p[1],p[2]+h+.30,0,0,ph+t*5.2+q*math.pi)@T(rx=math.radians(70)));l.data.energy=e*k*9;l.data.keyframe_insert('energy',frame=i)
        po.data.energy=(170+150*math.sin(t*10.4+ph))*k;po.data.keyframe_insert('energy',frame=i)
    return f
def schlafmuetze(J):
    P=[(0,.02,.0),(0,.05,.16),(.05,.14,.30),(.16,.26,.36),(.30,.36,.30),(.38,.42,.14)];g=G();U=[q/30 for q in range(31)];PG=[tuple(catm(P,u)) for u in U];g.tube(PG,[float(np.interp(u*5,range(6),(.275,.252,.18,.115,.075,.05))) for u in U],'cloth','#3f6fe0',28)
    for q in range(2):p=Vector(P[0]).lerp(Vector(P[1]),.55+.5*q);ra=(.272,.250)[q];g.tube([(p.x+ra*math.cos(a),p.y+ra*math.sin(a),p.z+.0) for a in(k/30*math.tau for k in range(30))],.018,'cloth','#ffffff',8,closed=True)
    g.tube([(.285*math.cos(a),.02+.285*math.sin(a),0) for a in(k/36*math.tau for k in range(36))],.055,'snowm','#ffffff',12,closed=True);g.ell((.40,.44,.09),(.085,.085,.085),'snowm','#ffffff',18);return ob(g.mesh('muetze'),T(0,.05,.265,-.10),J['head'])
def goldkrone(par,M):return ob(krone(),M,par)
# ---------------- Bar ----------------
def clubbar():
    """KOK(O)S: Bar mit leuchtender Theke, Flaschenregal, Neonschild; Theke bei y=0, Gäste bei y<0, Rückwand y=2.6, Boden z=1"""
    rr=random.Random(3);g=G();g.box((0,-1.6,.92),(15,11,.16),'stone','#2a1a4a',.01)
    for a in range(10):
        for b in range(8):g.box((-6.3+a*1.4,-6.3+b*1.4,1.005),(1.34,1.34,.03),'shell',V('#3a2468' if (a+b)%2 else '#5b2f86',.06),.02)
    g.box((0,2.75,8.4),(15,.2,15.),'matte','#2c1b52',.02);[g.tube([(-7+q*.5,2.62,1.),(-7+q*.5,2.62,9.8)],.12,'wood',V('#5a3a86',.12),8) for q in range(29)]
    g.box((0,.0,1.52),(5.6,.75,1.02),'wood','#6b3a1e',.06);g.box((0,-.05,2.07),(5.95,1.05,.11),'shell','#ffd9a0',.05);[g.tube([(-2.7+q*.30,-.39,1.05),(-2.7+q*.30,-.39,1.98)],.10,'wood',V('#a4703c',.12),10) for q in range(19)]
    for z in(2.0,2.62,3.24):
        g.box((0,2.35,z),(5.4,.42,.06),'wood','#c99a5a',.02)
        for q in range(20):c=rr.choice(['#5fe0c0','#ffd23f','#ff7ab0','#7fb8ff','#c9a2ff','#ff9d4a']);x=-2.5+q*.263;h=rr.uniform(.26,.36);g.lathe([(.075,0),(.08,h*.6),(.03,h*.8),(.03,h)],'shell',c,14,(x,2.32,z+.03))
    ob(g.mesh('bar'));ob(nurmat(streif([(-2.9,-.50,1.06),(2.9,-.50,1.06)],.035),neon('#ff3fb0',5.)));ob(nurmat(streif([(-2.95,-.585,2.03),(2.95,-.585,2.03)],.022),neon('#ffd06a',4.)));[ob(nurmat(streif([(-2.7,2.12,z),(2.7,2.12,z)],.020),neon('#33e6ff',4.))) for z in(1.98,2.60,3.22)]
    for q in range(4):
        g=G();x=-2.1+q*1.4;g.lathe([(.26,0),(.22,.04),(.05,.07),(.045,.68),(.001,.69)],'gold','#ffd77a',24);g.lathe([(.001,.68),(.25,.68),(.27,.73),(.25,.79),(.001,.80)],'cloth','#ff3f8f',28);q!=2 and ob(g.mesh('hocker'),T(x,-1.25,1.01))
    ob(nurmat(text('KOK(O)S',FT,1.05,.05,4.3,'#ffffff',None,.015),neon('#ff1fa0',1.7)),T(0,2.50,4.32,math.pi/2));P=[(-2.55,2.48,3.82),(2.55,2.48,3.82),(2.55,2.48,4.86),(-2.55,2.48,4.86)];ob(nurmat(streif(P+[P[0]],.03),neon('#33e6ff',4.)))
    for s in(-1,1):   # Palmen in Kübeln
        ob(palm(3.4,1 if s<0 else 2),T(s*4.0,1.3,1.0,s=.8))
    for x,c,e in((-2.4,(1.,.25,.75),260),(2.5,(.2,.75,1.),240),(0,(1.,.72,.42),330)):licht((x,-3.0,4.4),e,c,.6)
    licht((0,1.3,3.7),120,(1.,.75,.5),.5)
def streif(P,r):g=G();g.tube(P,r,'glow','#ffffff',8);return g.mesh('streif')
def shaker(par=None,M=None):g=G();g.lathe([(.001,-.13),(.060,-.13),(.078,.05),(.076,.06),(.060,.12),(.032,.15),(.032,.19),(.001,.20)],'gold','#e8ecf4',24);g.lathe([(.079,.035),(.082,.045),(.079,.058)],'gold','#ffc64a',24);return ob(g.mesh('shaker'),M,par)
def saftglas(par=None,M=None):
    e=_e(M,par);g=G();g.lathe([(.001,.02),(.085,.02),(.105,.25),(.001,.25)],'shell','#ff9a1f',24);g.tube([(.03,.0,.06),(.09,.02,.47)],.011,'matte','#ff3f8f',8);g.lathe([(.001,.0),(.085,.0),(.09,.02)],'shell','#ffffff',24);[g.lathe([(.12,-.045),(.001,.02)],'cloth','#33c6ff',10,(-.05,0,.43))];g.tube([(-.05,0,.24),(-.05,0,.45)],.006,'wood','#c99a5a',6);ob(g.mesh('saft'),None,e);g=G();g.lathe([(.092,.0),(.114,.31)],'win','#ffffff',28);ob(nurmat(g.mesh('glas'),glasmat()),None,e);mandarine(e,T(.10,-.02,.31),False,True,.40);return e
# ---------------- Thronsaal ----------------
def thronsaal():
    """Boden z=1, Mittelachse x=0, Thron bei y=0, Kamera kommt aus -y"""
    g=G()
    for a in range(12):
        for b in range(18):g.box((-6.05+a*1.1,-17.5+b*1.1,.96),(1.085,1.085,.08),'shell',V('#fff1da' if (a+b)%2 else '#f2b8c6',.03),.012)
    g.box((0,-8.,1.012),(2.1,19.,.03),'cloth','#86091e',.01);[g.box((s*1.0,-8.,1.02),(.10,19.,.032),'gold','#ffc64a',.01) for s in(-1,1)]
    g.box((0,1.7,4.6),(14,.3,7.6),'matte','#eec3a6',.02)
    for s in(-1,1):
        for q in range(5):
            x,y=s*3.45,-14.4+q*3.7;g.lathe([(.56,0),(.56,.18),(.44,.26),(.36,.40),(.33,3.),(.32,5.2),(.42,5.5),(.58,5.7),(.58,5.95)],'stone','#fff6e6',36,(x,y,1.));[g.lathe([(r0,z),(r0+.05,z+.05),(r0,z+.10)],'gold','#ffc64a',36,(x,y,1.)) for r0,z in((.36,.42),(.33,5.1))];[g.tube([(x+.335*math.cos(a),y+.335*math.sin(a),1.6),(x+.325*math.cos(a+1.2),y+.325*math.sin(a+1.2),6.)],.03,'gold','#ffd77a',6) for a in(0,2.1,4.2)]
        g.box((s*5.9,-8.,4.5),(.3,20,7.),'matte','#f3cbb8',.02)
        for q in range(4):
            y=-12.5+q*3.7;g.lathe([(.001,0),(1.05,0),(1.05,.06),(.001,.06)],'gold','#ffc64a',40) if 0 else None
            g.tube([(s*5.72,y-.95,1.9),(s*5.72,y-.95,4.6)]+[(s*5.72,y-.95*math.cos(a),4.6+1.1*math.sin(a)) for a in(k/12*math.pi for k in range(1,12))]+[(s*5.72,y+.95,4.6),(s*5.72,y+.95,1.9)],.10,'gold','#ffc64a',10)
    # Muschelnische hinter dem Thron
    for q in range(13):a=(q-6)*.225;g.tube([(0,1.50,2.7),(1.5*math.sin(a),1.52,2.7+1.7*math.cos(a)),(2.35*math.sin(a),1.50,2.7+2.65*math.cos(a))],[.12,.30,.22],'shell',V('#ff86ae' if q%2 else '#ffd3e0',.03),12)
    ob(g.mesh('saal'));fe=G()
    for s in(-1,1):
        for q in range(4):fe.box((s*5.74,-12.5+q*3.7,3.4),(.04,1.75,2.9),'glow','#ffffff',.02);fe.lathe([(.001,0),(.86,0)],'glow','#ffffff',24) if 0 else None
    ob(nurmat(fe.mesh('fenster'),neon('#ffe2b0',2.2)));ob(thron(),T(0,.2,1.))
    for q,y in enumerate((-13.,-8.,-3.5)):
        k=G();k.tube([(.75*math.cos(a),.75*math.sin(a),0) for a in(z/30*math.tau for z in range(30))],.05,'gold','#ffc64a',8,closed=True);k.tube([(0,0,.05),(0,0,2.2)],.03,'gold','#ffc64a',8);[k.tube([(0,0,.7),(.75*math.cos(a),.75*math.sin(a),0)],.022,'gold','#ffc64a',6) for a in(z/6*math.tau for z in range(6))];ob(k.mesh('leuchter'),T(0,y,6.4));k=G();[k.ell((.75*math.cos(a),.75*math.sin(a),.14),(.05,.05,.10),'glow','#fff',10) for a in(z/8*math.tau for z in range(8))];ob(nurmat(k.mesh('kerzen'),neon('#ffd27a',9.)),T(0,y,6.4));licht((0,y,6.0),190,(1.,.78,.5),.6)
def banner(par,s,w=1.5,h=2.3,c='#b5142f'):   # Oberkante im Ursprung, hängt nach unten
    g=G();g.box((0,0,-h/2),(w,.03,h),'cloth',c,.01);g.add([(-w/2,0,-h),(w/2,0,-h),(0,0,-h-.35)],[(0,1,2)],'cloth',c,False);[g.box((x,-.02,-h/2),(.07,.03,h),'cloth','#ffc64a',.005) for x in(-w/2+.09,w/2-.09)];g.tube([(-w/2-.12,0,0),(w/2+.12,0,0)],.05,'gold','#ffc64a',10);ob(g.mesh('banner'),None,par)
    for q,z in enumerate(s):ob(text(z[0],FT,z[1],.012,w-.30,z[2] if len(z)>2 else '#ffffff'),T(0,-.045,z[3] if len(z)>3 else -.6-.55*q,math.pi/2),par)
# ---------------- Lostrommel ----------------
def lostrommel():
    r=_e();g=G()
    for s in(-1,1):g.tube([(s*1.25,-.55,0),(s*1.25,0,1.55)],.075,'gold','#ffc64a',12);g.tube([(s*1.25,.55,0),(s*1.25,0,1.55)],.075,'gold','#ffc64a',12);g.ell((s*1.25,0,1.55),.13,'gold','#ffd77a',18);g.box((s*1.25,0,.05),(.25,1.4,.10),'wood','#7a2f1e',.03)
    ob(g.mesh('gestell'),None,r);d=_e(T(0,0,1.55),r);g=G();R0=.98
    for x in(-1.02,1.02):g.tube([(x,R0*math.cos(a),R0*math.sin(a)) for a in(k/48*math.tau for k in range(48))],.055,'gold','#ffc64a',10,closed=True);[g.tube([(x,0,0),(x,R0*math.cos(a),R0*math.sin(a))],.030,'gold','#ffc64a',8) for a in(k/6*math.tau for k in range(6))]
    for k in range(6):a=k/6*math.tau;g.tube([(-1.02,R0*math.cos(a),R0*math.sin(a)),(1.02,R0*math.cos(a),R0*math.sin(a))],.026,'gold','#ffd77a',8)
    g.tube([(1.25,0,0),(1.50,0,0),(1.50,.0,.42),(1.72,0,.42)],.035,'gold','#dfe3ea',10);ob(g.mesh('trommel'),None,d);g=G();m=48;vs=[(x,(R0-.03)*math.cos(k/m*math.tau),(R0-.03)*math.sin(k/m*math.tau)) for x in(-1.0,1.0) for k in range(m)];g.add(vs,[(k,(k+1)%m,(k+1)%m+m,k+m) for k in range(m)],'win','#fff');ob(nurmat(g.mesh('tglas'),glasmat()),None,d);return r,d
def loszettel(name,par=None,gold=False,s=1.):
    e=_e(None,par);g=G();g.box((0,0,0),(.86*s,.018,.30*s),'matte','#ffc928' if gold else '#fffdf5',.006);gold and [g.box((sx,0,sz),(a_,.03,b_),'gold','#fff0b0',.005) for sx,sz,a_,b_ in((0,.15*s,.88*s,.02),(0,-.15*s,.88*s,.02),(.43*s,0,.02,.31*s),(-.43*s,0,.02,.31*s))];ob(g.mesh('los'),None,e);[ob(text(name,FT if gold else FI,.17*s if not gold else .26*s,.004,.78*s,'#7a1030' if gold else '#1f2a55'),T(0,y,0,math.pi/2,0,z),e) for y,z in((-.012,0),(.012,math.pi))];return e
# ---------------- Bauplan und Leuchtturm ----------------
def turmlinien():
    """Linienzüge des Leuchtturms in der Ebene (x,z), Höhe 0..3"""
    L=[[(-.42,0),(-.27,2.0),(.27,2.0),(.42,0),(-.42,0)],[(-.38,2.0),(.38,2.0),(.38,2.10),(-.38,2.10),(-.38,2.0)],[(-.21,2.10),(-.21,2.52),(.21,2.52),(.21,2.10)],[(-.30,2.52),(0,2.86),(.30,2.52),(-.30,2.52)],[(0,2.86),(0,3.0)]]
    L+=[[(-.42+.075*q*.93+.0,.5*q+.0),(.42-.075*q*.93,.5*q+.25)] for q in range(1,4)];L+=[[(-.13,0),(-.13,.34)]+[(-.13*math.cos(a),.34+.13*math.sin(a)) for a in(.5,1.05,1.57,2.1,2.6)]+[(.13,.34),(.13,0)]];L+=[[(.24,2.32),(1.02,2.62)],[(.24,2.30),(1.02,2.30)],[(.24,2.28),(1.02,1.98)],[(-.24,2.32),(-1.02,2.62)],[(-.24,2.30),(-1.02,2.30)],[(-.24,2.28),(-1.02,1.98)]]
    L+=[[(-1.1,0),(1.1,0)],[(.62,0),(.62,3.0)],[(.55,3.0),(.69,3.0)],[(.55,0),(.69,0)]];L+=[[(-1.1+.2*k,-.14+.05*math.sin(k*1.6)) for k in range(12)]];return L
def bauplan():
    """Holztafel mit blauem Bauplan (Breite 2,9; Höhe 3,9), Blick -Y; liefert (root, [(Linie, Anteil)])"""
    r=_e();g=G();g.box((0,.05,2.35),(3.15,.12,4.0),'wood','#8a5a2c',.05);g.box((0,-.02,2.35),(2.9,.05,3.75),'matte','#1c57b8',.01);[g.tube([(s*1.2,.12,0),(s*1.2,.12,4.6)],.085,'wood','#6b4322',12) for s in(-1,1)]
    for q in range(1,12):g.box((-1.45+q*.242,-.048,2.35),(.006,.004,3.7),'matte','#5f92e0',.0)
    for q in range(1,16):g.box((0,-.048,.48+q*.234),(2.86,.004,.006),'matte','#5f92e0',.0)
    for x,z in((-1.36,4.13),(1.36,4.13),(-1.36,.57),(1.36,.57)):g.ell((x,-.06,z),.045,'gold','#ffc64a',12)
    ob(g.mesh('tafel'),None,r);ob(text('NÄCHSTES PROJEKT?',FT,.30,.012,2.5,'#ffffff'),T(0,-.062,3.95,math.pi/2),r);LI=[]
    for P in turmlinien():
        P=[(x*.95,z*.95) for x,z in P]
        for (x0,z0),(x1,z1) in zip(P,P[1:]):
            d=Vector((x1-x0,0,z1-z0));g=G();g.tube([(0,0,0),(0,0,d.length)],.017,'glow','#ffffff',6);LI.append((ob(nurmat(g.mesh('linie'),neon('#ffffff',.9)),None,r),Matrix.Translation((x0,-.062,z0+.78))@d.to_track_quat('Z','Y').to_matrix().to_4x4()))
    return r,LI
def leuchtturm_licht():
    """Leuchtturm nur aus leuchtenden Bauplan-Linien (steht noch nicht!), Höhe ~7; liefert (root, Strahlen-Gelenk)"""
    r=_e();g=G();rad_=lambda z:1.0-.36*z/4.8
    for z in(0,.8,1.6,2.4,3.2,4.0,4.8):g.tube([(rad_(z)*math.cos(a),rad_(z)*math.sin(a),z) for a in(k/40*math.tau for k in range(40))],.022,'glow','#fff',6,closed=True)
    for k in range(10):a=k/10*math.tau;g.tube([(math.cos(a),math.sin(a),0),(.64*math.cos(a),.64*math.sin(a),4.8)],.014,'glow','#fff',6)
    for z,q in((4.8,.92),(5.05,.92),(5.05,.5),(6.05,.5),(6.05,.72)):g.tube([(q*math.cos(a),q*math.sin(a),z) for a in(k/36*math.tau for k in range(36))],.022,'glow','#fff',6,closed=True)
    for k in range(8):a=k/8*math.tau;g.tube([(.92*math.cos(a),.92*math.sin(a),4.8),(.92*math.cos(a),.92*math.sin(a),5.35)],.012,'glow','#fff',5);g.tube([(.5*math.cos(a),.5*math.sin(a),5.05),(.5*math.cos(a),.5*math.sin(a),6.05),(.72*math.cos(a),.72*math.sin(a),6.05),(0,0,6.85)],.014,'glow','#fff',5)
    ob(nurmat(g.mesh('turm'),neon('#6fd0ff',3.2)),None,r);g=G();g.ell((0,0,5.55),(.26,.26,.32),'glow','#fff',20);ob(nurmat(g.mesh('lampe'),neon('#ffe08a',8.)),None,r);b=_e(T(0,0,5.55),r)
    def fm(m,n,bs,o,P):
        x=n.n('ShaderNodeSeparateXYZ',i={0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs[2];fr=n.n('ShaderNodeLayerWeight',i={'Blend':.35}).outputs['Facing'];w=n.math('MULTIPLY',n.math('POWER',n.math('SUBTRACT',1.,fr),1.5),n.ss(x,13.,.5));e=n.n('ShaderNodeEmission',i={'Color':(1.,.85,.45,1.),'Strength':2.2}).outputs[0];tr=n.n('ShaderNodeBsdfTransparent').outputs[0];mx=n.n('ShaderNodeMixShader',i={0:n.math('MULTIPLY',w,.30),1:tr,2:e});n.L.new(mx.outputs[0],o.inputs[0])
    for s in(-1,1):
        g=G();g.lathe([(.16,.2),(1.7,13.)],'glow','#fff',36);o=ob(nurmat(g.mesh('strahl'),eigen('turmstrahl',fm)),T(ry=s*math.pi/2),b)
        for a in('visible_shadow','visible_diffuse','visible_glossy'):setattr(o,a,False)
    return r,b
# ---------------- besondere Fische ----------------
def edelfisch(art='kosmos'):
    """2,6 m langer Fisch, Kopf bei -Y; kosmos = leuchtende Galaxie, krone = goldener Kronen-Karpfen; Gelenke root, hinten, schwanz, finL/R"""
    J={};r=_e();J['root']=r;n1,m=44,36;gold=art=='krone';XR=lambda u:.52*(math.sin(math.pi*min(1,u*.86+.14))**.75)*(1-.55*sm(.55,1.,u))+.01
    g=G();vs=[];co=[];F=[]
    for i in range(n1+1):
        u=i/n1;y=-1.25+2.35*u;w=max(.10,XR(u)) if 0<i else .05
        for j in range(m):
            a=j/m*math.tau;vs.append((w*.62*math.cos(a),y,w*1.05*math.sin(a)));k=sm(-.7,.4,math.sin(a));sch=.86+.20*(math.sin(u*58+(j%2)*3.1)*math.sin(j*1.75)>0) if u>.24 else 1.;c=lerp(C('#fff2c4'),C('#ffae1a'),k) if gold else (.2,.1,.5);co.append(tuple(min(1,q*sch) for q in c))
    for i in range(n1):
        for j in range(m):k=(j+1)%m;F.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    g.add(vs+[(0,-1.32,0)],F+[(n1*0+(j+1)%m,j,(n1+1)*m) for j in range(m)],'shell',co+[co[0]])
    def km(mm,n,b,o,P):
        q=n.n('ShaderNodeTexCoord').outputs['Object'];w1=n.noise(q,1.7,6);w2=n.noise(q,3.1,5);c=n.mix(n.ss(w1,.35,.62),(.06,.01,.34),(.01,.30,.85));c=n.mix(n.ss(w2,.52,.72),c,(.95,.08,.62));vo=n.n('ShaderNodeTexVoronoi',i={'Vector':q,'Scale':15.}).outputs[0];c=n.mix(n.ss(vo,.17,.06),c,(1.,1.,1.));n.set(b,'Base Color',c);n.set(b,'Emission Color',c);n.set(b,'Emission Strength',.95);n.set(b,'Roughness',.25)
    km_=None if gold else eigen('kosmos',km);mm_=(lambda me:me) if gold else (lambda me:nurmat(me,km_));ob(mm_(g.mesh('rumpf')),None,r)
    def fl(P,c1,c2,par,M=None):
        g=G();v=[];cc=[]
        for a,b_ in P:v+=[a,b_];cc+=[C(c1),C(c2)]
        g.add(v,[(q*2,q*2+1,q*2+3,q*2+2) for q in range(len(P)-1)],'leaf',cc,False);[g.tube([a,b_],[.022,.005],'shell',c1,6) for a,b_ in P];return ob(mm_(g.mesh('flosse')),M,par)
    c1,c2=('#ff8c1a','#ffe9a0');fl([((0,-.55+.15*k,.50-.012*k*k),(0,-.42+.18*k,.98+.12*math.sin(k*.6)-.02*k*k)) for k in range(8)],c1,c2,r);t=_e(T(0,1.08,0),r);J['schwanz']=t;fl([((0,0,.10*(k-4)/4),(.02*math.sin(k*2),.85+.40*abs(k-4)/4,1.05*(k-4)/4)) for k in range(9)],c1,c2,t)
    for s,nm in((-1,'L'),(1,'R')):
        f=_e(T(s*.27,-.42,-.18),r);J['fin'+nm]=(f,s);fl([((0,.04*k,.03*k),(s*(.52-.03*k),.35+.09*k,-.30+.11*k)) for k in range(6)],c1,c2,f)
        g=G();g.ell((s*.235,-.86,.13),(.085,.115,.12),'eye','#fffdf2',24);g.ell((s*.285,-.885,.135),(.05,.075,.08),'eye','#0a0806',20);g.ell((s*.320,-.915,.17),(.018,.022,.024),'glow','#ffffff',10);g.tube([(s*.20,-1.10,-.09),(s*.30,-1.22,-.20),(s*.34,-1.18,-.34)],[.022,.016,.004],'shell',c1 if gold else '#b98cff',6);ob(g.mesh('auge'),None,r)
    g=G();g.tube([(.10*math.cos(a),-1.30-.02*math.sin(a),.02+.085*math.sin(a)) for a in(k/20*math.tau for k in range(20))],.034,'skin','#ff7f94' if gold else '#ff8ad8',10,closed=True);g.ell((0,-1.29,.02),(.085,.03,.07),'matte','#4a1020',14);ob(g.mesh('maul'),None,r)
    if gold:ob(krone(),T(0,-.66,.47,.10,0,0,1.45),r)
    return J
def edel(J,i,t,M,v=9.,sch=.5):
    key(J['root'],i,M);key(J['schwanz'],i,T(0,1.08,0,0,0,sch*math.sin(t*v)))
    for nm in'LR':f,s=J['fin'+nm];key(f,i,T(s*.27,-.42,-.18,0,s*(.1+.45*math.sin(t*v*.8)),0))
def bett():
    g=G();g.box((0,0,.28),(1.15,2.15,.22),'wood','#a4703c',.05);[g.box((sx*.5,sy*1.0,.16),(.10,.10,.34),'wood','#6b4322',.02) for sx in(-1,1) for sy in(-1,1)];g.box((0,1.06,.62),(1.2,.10,.75),'wood','#8a5a2c',.10);g.box((0,0,.45),(1.06,2.0,.18),'cloth','#fffaf0',.08);g.box((0,.74,.60),(.72,.42,.16),'cloth','#ffffff',.08);return ob(g.mesh('bett'))
def decke(par=None):
    g=G();n=22;vs=[];co=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            x=(j/n-.5)*1.34;y=-1.03+1.42*i/n;h=(.30+.22*math.exp(-((i/n-.10)/.17)**2))*math.exp(-(x/(.27+.10*(i/n<.4)))**2)*(1.-.15*i/n);d=max(0,abs(x)-.53);vs.append((max(-.565,min(.565,x)),y,.56+h-2.2*d+.012*math.sin(y*11+x*5)));co.append(C('#3f8fe0' if (i//3+j//3)%2 else '#ffd23f'))
    for i in range(n):
        for j in range(n):q=i*(n+1)+j;F.append((q,q+1,q+n+2,q+n+1))
    g.add(vs,F,'cloth',co);return ob(g.mesh('decke'),None,par)
def figur(k,name,hat=False,z=1.99):
    a=LOOK[k%10];J=human(None,a[0],a[1],a[2],a[3],a[4],hat=hat,wer=a[5]);zz=z+(.13 if hat else 0);TAGS.append((J,tf(J,name,zz),zz));return J
