"""Neue Modelle für Tag 8: Palast in Stücken, Feuerwolke, Losmaschine, Loskugel, Palm Court, Tennisschläger, Pokale, Schattenspieler, Bühne"""
def kron(s=1.,par=None,M=None):   # fein gearbeitete Königskrone: roter Samt, Bügel, Juwelen, Hermelinrand
    g=G();g.lathe([(.86,0),(.90,.03),(.90,.24),(.86,.27),(.82,.27),(.82,0)],'gold','#ffc64a',72)
    for z in(.03,.24):g.tube([(.905*math.cos(a),.905*math.sin(a),z) for a in(k/72*math.tau for k in range(72))],.032,'gold','#ffe08a',10,closed=True)
    for k in range(8):
        a=k/8*math.tau;c,s_=math.cos(a),math.sin(a);L=.30 if k%2 else .46;P=[(.88*c,.88*s_,.24),(.92*c,.92*s_,.24+L*.55),(.96*c,.96*s_,.24+L)]
        for d in(-1,1):g.tube([(.885*c-d*.20*s_,.885*s_+d*.20*c,.25),(.91*c-d*.10*s_,.91*s_+d*.10*c,.25+L*.50),P[2]],[.045,.050,.030],'gold','#ffc64a',10)
        g.tube(P,[.05,.05,.03],'gold','#ffc64a',10);g.ell((.965*c,.965*s_,.30+L),(.085,.085,.085),'shell','#fff6ee' if k%2 else '#ff2f55',20);g.ell((.925*c,.925*s_,.135),(.045+.055*abs(s_),.045+.055*abs(c),.075),'shell',('#e3123a','#1f7bff','#12b886','#ffffff')[k%4],18)
    for k in range(4):a=k/4*math.pi;P=[(.88*math.cos(a)*math.cos(q),.88*math.sin(a)*math.cos(q),.30+.62*math.sin(q)) for q in(j/16*math.pi for j in range(17))];g.tube(P,.042,'gold','#ffc64a',10)
    g.lathe([(.80,.20),(.80,.42),(.68,.66),(.42,.80),(.001,.84)],'cloth','#6d0418',56);g.ell((0,0,1.02),(.13,.13,.13),'gold','#ffe08a',24)
    return ob(g.mesh('kron'),(M or T())@T(s=s),par)
_ff={}
def feuermat():   # Farbe r = Deckkraft, g = Hitze
    def f(m,n,b,o,P):
        fr=n.n('ShaderNodeLayerWeight',i={'Blend':.5}).outputs['Facing'];w=n.n('ShaderNodeObjectInfo').outputs['Color'];se=n.n('ShaderNodeSeparateColor',i={0:w}).outputs;q=n.ss(n.noise(P,2.6,7),.30,.72)
        al=n.math('MULTIPLY',n.math('MULTIPLY',n.ss(fr,.96,.30),n.math('MULTIPLY_ADD',q,.6,.4)),se[0]);h=n.math('MULTIPLY',se[1],n.math('MULTIPLY_ADD',q,1.1,.25));c=n.mix(n.ss(h,.15,.55),(.09,.03,.025),(1.,.10,.01));c=n.mix(n.ss(h,.50,1.05),c,(1.,.36,.05))
        n.set(b,'Base Color',n.mix(n.ss(se[1],.05,.5),n.mix(q,(.30,.22,.26),(.66,.54,.56)),(.02,.01,.01)));n.set(b,'Roughness',1.);n.set(b,'Emission Color',c);n.set(b,'Emission Strength',n.math('MULTIPLY',n.math('POWER',n.math('MAXIMUM',h,0.),2.),2.6))
        tr=n.n('ShaderNodeBsdfTransparent').outputs[0];mx=n.n('ShaderNodeMixShader',i={0:al,1:tr,2:b.outputs[0]});n.L.new(mx.outputs[0],o.inputs[0])
    return eigen('feuer8',f)
def feuerwolke(P,t0,m=46,R0=9.,gr=2.6,seed=3,dauer=1.7,hoch=9.,heiss=1.,zu=(0,0,0)):
    rr=random.Random(seed);g=G();[g.ell((rr.uniform(-.38,.38),rr.uniform(-.38,.38),rr.uniform(-.3,.4)),rr.uniform(.42,.68),'matte','#888',22) for _ in range(7)];me=nurmat(g.mesh('feuerw'),feuermat())
    for q in range(m):
        o=ob(me);o.visible_shadow=False;d=Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(.5,.7))).normalized();v=R0*rr.uniform(.25,1.);s0=gr*rr.uniform(.6,1.2);D=dauer*rr.uniform(.6,1.);z1=hoch*rr.uniform(.3,1.)
        for i in range(-1,n+1):
            w=(i/FPS-t0)/D
            if 0<=w<1:u=1-(1-w)**3;key(o,i,T(P[0]+d.x*v*u+zu[0]*u,P[1]+d.y*v*u*.7+zu[1]*u,P[2]+max(-.2,d.z)*v*u*.7+z1*w*.6,q+w,q*2.+.5*w,q*3,s0*(.25+1.35*u)));o.color=(min(1,w*18)*(1-w)**1.1,max(0,heiss*(1.25-2.4*w*rr.uniform(.9,1.1))),0,1);o.keyframe_insert('color',frame=i)
            else:key(o,i,T(0,0,-90,s=.001))
def blitzlicht(p,t0,e,c=(1.,.55,.22),d=5.,r=1.5):
    l=licht(p,0,c,r)
    for i in range(-1,n+1):w=i/FPS-t0;l.data.energy=e*math.exp(-w*d) if w>=0 else 0;l.data.keyframe_insert('energy',frame=i)
    return l
_pal=[]
def palaststuecke(zk=13.4,m=34,seed=4):
    """Palast ohne Dach + Bruchstücke [(Mesh, Mitte)]"""
    if _pal:return _pal[0]
    me,tx=palace(FT);k=len(me.vertices);V_=np.zeros(k*3,np.float32);me.vertices.foreach_get('co',V_);V_=V_.reshape(-1,3);rr=random.Random(seed);S=[]
    fc=np.zeros(len(me.polygons)*3,np.float32);me.polygons.foreach_get('center',fc);fc=fc.reshape(-1,3);oben=(fc[:,2]>zk+.55*np.sin(fc[:,0]*1.7)+.4*np.sin(fc[:,0]*4.1+1))&(np.abs(fc[:,0])<11.4);kr=oben&(fc[:,2]>18.2)&(np.abs(fc[:,0])<3.2)
    pts=np.array([(rr.uniform(-11,11),rr.uniform(-4,4),rr.uniform(zk,18.6)) for _ in range(m)],np.float32);lab=np.argmin(((fc[:,None]-pts[None])**2).sum(2),1);lab[kr]=m;lab[~oben]=-1
    import bmesh
    def teil(mask):
        n2=me.copy();bm=bmesh.new();bm.from_mesh(n2);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[q] for q in np.where(~mask)[0]],context='FACES');bm.to_mesh(n2);bm.free();return n2
    rest=teil(~oben)
    for q in range(m+1):
        ma=lab==q
        if ma.sum()<4:continue
        c=fc[ma].mean(0);n2=teil(ma);n2.transform(Matrix.Translation(-Vector(c.tolist())));S.append((n2,Vector(c.tolist()),q==m))
    _pal.append((rest,tx,S));return _pal[0]
def palastplatz(ganz=False,baum=True):   # Platz mit beschädigtem Palast
    if ganz:platz();return
    r_,tx,_=palaststuecke();ob(r_,T(0,4,1));ob(tx,T(0,4-7.62,3.6,math.pi/2));f=fountain();[ob(f,T(s*19,-17,1)) for s in(-1,1)];l=lantern()
    for k in range(24):a=k/24*math.tau+.13;ob(l,T(40.5*math.cos(a),40.5*math.sin(a),1,s=1.15))
def himmel8(k=1.):   # dramatisches Abendrot mit violetten Wolken
    lib.NIGHT[0]=.6;return himmel(hx('#120c4a'),hx('#5a2f9e'),hx('#ff7a4a'),.34,-2.5,(1.,.74,.50),3.6*k,stren=.95*k,glow=(1.,.5,.25),cl=(1.2,.52,.50),cl2=(.22,.14,.42),clouds=.44,stars=1.3,ge=.0)
# ---------------- Losmaschine ----------------
KF=['#ff3f7f','#ffb21f','#25b7ff','#38c96b','#9a5bff','#ff6a3d','#19c9b8']
def loskugel(k,nr,r=.27,gold=False):
    g=G();g.ell((0,0,0),(r,r,r),'gold' if gold else 'shell','#ffc22e' if gold else KF[k%7],36);g.tube([(r*1.004*math.cos(a),r*1.004*math.sin(a),0) for a in(q/40*math.tau for q in range(40))],r*.045,'gold','#ffe08a' if not gold else '#fff0b0',8,closed=True)
    for s in(-1,1):
        P=[(r*.56*math.cos(a),r*.56*math.sin(a)) for a in(q/28*math.tau for q in range(28))];zz=lambda x,z:s*math.sqrt(max(0,(r*1.012)**2-x*x-z*z));m=len(g.v);g.add([(0,s*r*1.012,0)]+[(x*.5,zz(x*.5,z*.5),z*.5) for x,z in P]+[(x,zz(x,z),z) for x,z in P],[(0,1+q,1+(q+1)%28) for q in range(28)]+[(1+q,29+q,29+(q+1)%28,1+(q+1)%28) for q in range(28)],'shell','#ffffff')
    e=_e();ob(g.mesh('lk'),None,e);[ob(text(str(nr),FT,r*.78,.004,r*.95,'#1d1f4a' if not gold else '#8a1030'),T(0,s*r*1.02,0,math.pi/2,0,0 if s<0 else math.pi),e) for s in(-1,1)];return e
RINNE=[(-1.35,-1.75,3.02),(-1.75,-2.55,2.78),(-1.25,-3.45,2.52),(-.2,-3.85,2.30),(.75,-4.35,2.12),(.62,-5.15,1.99),(0,-5.70,1.94),(0,-6.10,1.93)]
def rinne(u):   # Punkt auf der Rutsche, u 0..1
    m=len(RINNE)-1;x=max(0,min(.99999,u))*m;q=int(x);w=x-q;P=[Vector(RINNE[max(0,min(m,q+d))]) for d in(-1,0,1,2)];return .5*((2*P[1])+(P[2]-P[0])*w+(2*P[0]-5*P[1]+4*P[2]-P[3])*w*w+(3*P[1]-P[0]-3*P[2]+P[3])*w**3)
def losmaschine(M,nk=143,rk=.27,sch=True):
    """Fuß z=0; Glaskugel R 2.3 um z=5.35; Hebel rechts; Rutsche vorn. Liefert dict(root,hebel,kugeln,oben)"""
    r=_e(M);g=G();c0,c1='#c4175f','#7a1fa8'
    for z,ra in((0,3.15),(.28,2.9),(.56,2.65)):g.lathe([(.001,z),(ra,z),(ra+.02,z+.05),(ra,z+.24),(ra-.05,z+.28),(.001,z+.28)],'stone','#fff3e2',96);g.tube([(ra*math.cos(a),ra*math.sin(a),z+.25) for a in(k/96*math.tau for k in range(96))],.035,'gold','#ffc64a',8,closed=True)
    g.lathe([(2.30,.84),(2.34,.95),(2.10,1.15),(1.92,1.6),(1.86,2.1),(1.92,2.55),(2.12,2.95),(2.20,3.10),(2.05,3.22),(1.55,3.30)],'shell',c0,96)
    for z,ra,t_ in((.92,2.34,.075),(1.14,2.12,.04),(2.90,2.13,.045),(3.14,2.20,.095)):g.tube([(ra*math.cos(a),ra*math.sin(a),z) for a in(k/96*math.tau for k in range(96))],t_,'gold','#ffc64a',12,closed=True)
    for k in range(12):a=k/12*math.tau;c,s=math.cos(a),math.sin(a);g.tube([(2.12*c,2.12*s,1.16),(1.94*c,1.94*s,1.6),(1.88*c,1.88*s,2.1),(1.94*c,1.94*s,2.55),(2.13*c,2.13*s,2.90)],.050,'gold','#ffd77a',10)
    for k in range(8):   # Glasbügel
        a=(k+.5)/8*math.tau;g.tube([(2.34*math.sin(q)*math.cos(a),2.34*math.sin(q)*math.sin(a),5.35-2.34*math.cos(q)) for q in(.72+j/20*(math.pi-1.02) for j in range(21))],.032,'gold','#ffc64a',8)
    g.tube([(2.36*math.cos(a),2.36*math.sin(a),5.35) for a in(k/96*math.tau for k in range(96))],.045,'gold','#ffc64a',10,closed=True)
    g.lathe([(.80,7.50),(.86,7.56),(.80,7.70),(.55,7.82),(.42,8.05),(.30,8.12),(.001,8.14)],'gold','#ffc64a',56)
    # Auswurf und Rutsche
    A=Vector(RINNE[0]);g.ell(tuple(A+Vector((.05,.25,.12))),(.52,.40,.52),'gold','#ffc64a',28);g.ell(tuple(A+Vector((.03,.02,.14))),(.40,.34,.40),'matte','#1a0a1e',24)
    m=70;PT=[rinne(k/m) for k in range(m+1)];vs=[];F=[];nn=13
    for k,p in enumerate(PT):
        d=(PT[min(m,k+1)]-PT[max(0,k-1)]).normalized();sd=d.cross(Vector((0,0,1))).normalized();up=sd.cross(d)
        for j in range(nn):a=math.radians(-100+200*j/(nn-1));vs.append(tuple(p+up*(.36-.36*math.cos(a)-.04)+sd*.36*math.sin(a)))
    for k in range(m):
        for j in range(nn-1):q=k*nn+j;F.append((q,q+1,q+nn+1,q+nn))
    g.add(vs,F,'shell','#ff7fb0')
    for j in(0,nn-1):g.tube([vs[k*nn+j] for k in range(m+1)],.045,'gold','#ffc64a',10)
    for k in(14,28,42,56,68):p=PT[k];g.tube([(p.x,p.y,p.z-.06),(p.x,p.y,.0)],.05,'gold','#ffd77a',10);g.lathe([(.001,0),(.20,0),(.18,.05),(.06,.09)],'gold','#ffc64a',20,(p.x,p.y,0))
    ob(g.mesh('maschine'),None,r)
    gl_=G();gl_.ell((0,0,5.35),(2.30,2.30,2.30),'win','#fff',72);o=ob(nurmat(gl_.mesh('glas8'),glasmat()),None,r);o.visible_shadow=False
    LA=[]   # Lauflichter
    for k in range(32):a=k/32*math.tau;h=G();h.ell((2.13*math.cos(a),2.13*math.sin(a),3.02),(.075,.075,.075),'glow','#fff',12);LA.append((k%2,h))
    for w in(0,1):
        h=G();[h.ell((ra*math.cos(a),ra*math.sin(a),z),(.075,.075,.075),'glow','#fff',12) for ra,z,m2 in((2.18,3.02,32),(2.36,1.00,32)) for k in range(m2) if k%2==w for a in(k/m2*math.tau,)];LA.append(ob(nurmat(h.mesh('lauf%d'%w),neon(('#ffd84a','#ff5fa8')[w],7.)),None,r))
    LA=LA[-2:];SC=_e(None,r)
    if sch:
        h=G();pille(h,(0,-.55,8.72),4.7,1.10,'matte','#5b1f9e',.26);pille(h,(0,-.55,8.72),4.95,1.34,'gold','#ffc64a',.20);[h.tube([(s*.9,-.45,8.0),(s*1.0,-.5,8.4)],.06,'gold','#ffc64a',8) for s in(-1,1)];ob(h.mesh('schild8'),None,SC);ob(text('WER REGIERT?',FT,.66,.03,4.0,'#ffe14a',neon('#ffe14a',1.2) if 0 else None,.006),T(0,-.72,8.70,math.pi/2),SC)
        h=G();[h.ell((x,-.70,8.72+z),(.055,.055,.055),'glow','#fff',10) for k in range(18) for x,z in((-2.0+k*.235,.56),(-2.0+k*.235,-.56))];ob(nurmat(h.mesh('sl'),neon('#fff2b0',8.)),None,SC);kron(.62,SC,T(0,-.1,9.32,-.08))
    H=_e(T(2.35,-.55,2.05),r);h=G();h.ell((0,0,0),(.30,.30,.30),'gold','#ffc64a',24);h.tube([(0,0,0),(.10,-.10,1.55)],.065,'gold','#e8ecf4',14);h.ell((.11,-.11,1.68),(.23,.23,.23),'shell','#e3122f',32);ob(h.mesh('hebel'),None,H);h=G();h.box((2.12,-.45,2.05),(.42,.5,.62),'gold','#e9a93a',.08);ob(h.mesh('hb'),None,r)
    rr=random.Random(8);K=[]
    if nk:
        mm=[loskugel(k,rr.randint(1,143),rk) for k in range(21)]
        for q in range(nk):
            if q<21:e=mm[q]
            else:
                e=_e()
                for ch in mm[q%21].children:z=bpy.data.objects.new('lk',ch.data);sc.collection.objects.link(z);z.parent=e;z.matrix_basis=ch.matrix_basis.copy()
            e.parent=r;K.append((e,rr.random(),rr.random(),rr.random()))
    return dict(root=r,hebel=H,kugeln=K,licht=LA,schild=SC)
def _haufen(m,rk=.27,R0=2.02):   # Kugeln liegen als Haufen unten in der Glaskugel
    P=[];z=-R0
    while len(P)<m:
        ra=math.sqrt(max(0,R0*R0-z*z));q=0
        while q<=ra/(2*rk):
            rr_=ra-q*2*rk;k=max(1,int(math.tau*rr_/(2.06*rk)));P+=[(rr_*math.cos(a),rr_*math.sin(a),z) for a in(j/k*math.tau+q*.4+z*3 for j in range(k))];q+=1
        z+=1.62*rk
    return P[:m]
_hp=_haufen(143)
def wirbel(LM,i,t,k,ph=0.):
    """k 0 = Haufen, 1 = wilder Wirbel. ph = aufgelaufene Drehung"""
    for q,(e,a,b,c) in enumerate(LM['kugeln']):
        h=Vector(_hp[q]);w=ph*(.7+.7*b);th=a*math.tau+w;hz=math.sin(w*.83+b*9)*.62+.38*math.sin(w*1.71+c*7);r_=2.0*(.35+.65*c**.4)*math.sqrt(max(.05,1-(hz*.93)**2));v=Vector((r_*math.cos(th),r_*math.sin(th),2.0*hz*.93));kk=max(0,min(1,k*1.35-.35*b))
        p=h.lerp(v,kk);p=p*min(1,2.03/max(.01,p.length));key(e,i,T(p.x,p.y,5.35+p.z,w*2.2*(kk>0)+a*6,w*1.4*(kk>0)+b*6,c*6+w))
def lauf(LM,i,t,v=8.):
    for q,o in enumerate(LM['licht']):an=(math.sin(t*v)>0)==(q==0);key(o,i,T(s=1.) if an else T(0,0,0,s=.985))
def goldschild(name,par=None,w=3.4,h=.86,M=None):   # großes Namensschild: Gold, dunkelrote Fläche, plastische Schrift
    e=_e(M,par);g=G();pille(g,(0,0,0),w,h,'gold','#ffc64a',.20);pille(g,(0,-.055,0),w-.20,h-.20,'shell','#8a0f3a',.16);ob(g.mesh('gs'),None,e);ob(text(name,FT,h*.52,.03,w-.62,'#fff3c4',None,.006),T(0,-.15,0,math.pi/2),e);return e
# ---------------- Palm Court ----------------
TYM=-98.   # Mitte des Platzes, Längsachse y; Norden = Dorf, Süden = Meer
def _rechtecke():
    L=[];a,b=5.485,11.885;c=4.115;s=6.40
    def r(x0,x1,y0,y1,z,mt,c_):L.append((min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1),z,mt,c_))
    r(-8.6,8.6,-15.4,15.4,0,'matte','#e2653f');r(-a,a,-b,b,.012,'matte','#0f9fa6');r(-c,c,-s,s,.018,'matte','#17b7b6')
    w=.06;W='#ffffff'
    for x in(-a,a,-c,c):r(x-w/2*1.6,x+w/2*1.6,-b,b,.026,'matte',W)
    for y in(-b,b):r(-a-.05,a+.05,y-.055,y+.055,.026,'matte',W)
    for y in(-s,s):r(-c,c,y-.045,y+.045,.026,'matte',W)
    r(-.045,.045,-s,s,.026,'matte',W)
    for y in(-b,b):r(-.045,.045,y-(.3 if y>0 else 0),y+(0 if y>0 else .3),.026,'matte',W)
    return L
def tennisplatz(streifen=22,netz=True,zaun_=None,schrift_=True):
    """liefert dict(streifen=[(obj,y)], netz=Gelenk, masten=[...])"""
    S=[];RE_=_rechtecke();Y0,Y1=-15.4,15.4;d=(Y1-Y0)/streifen
    for k in range(streifen):
        ya,yb=Y0+k*d,Y0+(k+1)*d;yc=(ya+yb)/2;g=G()
        for x0,x1,y0,y1,z,mt,c in RE_:
            p,q=max(ya,y0),min(yb,y1)
            if q-p<1e-4:continue
            if z==0:g.box(((x0+x1)/2,(p+q)/2-yc,-.06),(x1-x0,q-p+.002,.15),mt,c,.0)
            else:g.add([(x0,p-yc,.015+z),(x1,p-yc,.015+z),(x1,q-yc,.015+z),(x0,q-yc,.015+z)],[(0,1,2,3)],mt,c,False)
        for s in(-1,1):g.box((s*8.68,0,-.03),(.16,d+.002,.22),'shell','#fff1da',.0)
        S.append((ob(g.mesh('streif')),TYM+yc));key(S[-1][0],0,T(0,TYM+yc,1.03))
    N_=_e(T(0,TYM,1.05));g=G()
    for s in(-1,1):g.tube([(s*6.4,0,0),(s*6.4,0,1.10)],.065,'matte','#1f7a4a',14);g.ell((s*6.4,0,1.12),(.075,.075,.06),'gold','#ffc64a',14)
    zt=lambda x:.914+.156*(abs(x)/6.4)**1.6
    g.add([(x,y,zt(x)+dz) for y in(-.022,.022) for x in(-6.4+k*.4 for k in range(33)) for dz in(.0,-.075)],[(k*2+o,k*2+2+o,k*2+3+o,k*2+1+o) for o in(0,66) for k in range(32)]+[(k*2,k*2+2,k*2+68,k*2+66) for k in range(32)],'cloth','#ffffff',False);g.box((0,0,.46),(.055,.03,.92),'cloth','#ffffff',.004)
    for k in range(17):z=.05+k*.05;g.tube([(-6.38,0,z*(zt(6.38)/.914)),(-3,0,z*zt(3)/.914),(0,0,z),(3,0,z*zt(3)/.914),(6.38,0,z*zt(6.38)/.914)],.0042,'matte','#20242c',4)
    for k in range(214):x=-6.38+k*.06;g.tube([(x,0,.02),(x,0,zt(x)-.03)],.0042,'matte','#20242c',4)
    ob(g.mesh('netz'),None,N_);M_=[]
    for sx in(-1,1):
        for sy in(-1,1):
            e=_e(T(sx*8.2,TYM+sy*12.6,1.0));g=G();g.tube([(0,0,0),(0,0,7.4)],[.11,.075],'matte','#eef1f5',16);g.lathe([(.26,0),(.24,.10),(.12,.16)],'gold','#ffc64a',24);g.box((0,0,7.55),(1.7,.16,.10),'matte','#eef1f5',.03);[g.box((-.6+q*.4,-sy*.10,7.80+.0),(.34,.20,.36),'matte','#2a2f3a',.04) for q in range(4)];ob(g.mesh('mast'),None,e);h=G();[h.box((-.6+q*.4,-sy*.215,7.80),(.27,.02,.28),'glow','#ffffff',.01) for q in range(4)];l=ob(nurmat(h.mesh('flut'),neon('#fff7dc',1.)),None,e);M_.append((e,l,sx,sy))
    SR8=ob(text('PALM COURT',FT,1.35,.002,9.5,'#ffffff'),T(0,TYM+13.55,1.075)) if schrift_ else None
    # Hecken, Palmen, Bank, Ballkorb, Punktetafel
    BB=[bush(k,c) for k,c in((1,'#3f9440'),(2,'#4aa345'),(3,'#368a3c'))];rr=random.Random(12)
    for s in(-1,1):
        for q in range(26):ob(BB[q%3],T(s*(10.0+rr.uniform(-.1,.2)),TYM-14.5+q*1.16,.96,0,0,rr.random()*6,rr.uniform(.78,.95)))
    PP=[palm(7,k) for k in(1,2,3)]
    for k,(x,y,s) in enumerate(((-11.6,-13,1.),(11.8,-12,.95),(-12.4,-3,1.05),(12.6,1.,1.),(-11.8,9,.95),(12.2,12,1.05))):ob(PP[k%3],T(x,TYM+y,.95,0,0,k*1.3,s))
    g=G()
    for s in(-1,1):
        for z in(.44,.62,.80):g.box((s*7.7,-3.6,z+.0) if z<.5 else (s*7.98,-3.6,z),(.42,1.9,.05) if z<.5 else (.05,1.9,.13),'wood','#c98a4a',.02)
        [g.tube([(s*7.7+dx,-3.6+dy,0),(s*7.7+dx,-3.6+dy,.44)],.03,'matte','#fff1da',8) for dx in(-.16,.16) for dy in(-.8,.8)]
    ob(g.mesh('bank'),T(0,TYM,1.05));return dict(streifen=S,netz=N_,masten=M_,schrift=SR8)
def flutlicht(PC,KF,e=5200):   # KF je Mast: [(t,k)]; echte Scheinwerfer + leuchtende Felder
    for q,(me_,l,sx,sy) in enumerate(PC['masten']):
        s=licht((sx*7.9,TYM+sy*12.2,8.7),1,(1.,.95,.84),.35);s.data.type='SPOT';s.data.spot_size=1.35;s.data.spot_blend=.5;s.rotation_mode='QUATERNION';s.rotation_quaternion=(Vector((sx*.5,TYM+sy*3.,1))-Vector(s.location)).to_track_quat('-Z','Y')
        l.data.materials[0]=l.data.materials[0].copy();b=l.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for t,k in KF[q]:s.data.energy=e*k;s.data.keyframe_insert('energy',frame=t*FPS);b.default_value=22.*k+.02;b.keyframe_insert('default_value',frame=t*FPS)
def zaunfeld(y,loch=None,x0=-9,x1=9,h=3.2):   # Maschendraht mit ausgebranntem Loch (x,z,r)
    g=G();a=.115
    [g.tube([(x,y,0),(x,y,h)],.045,'matte','#2f8a5a',10) for x in(x0+k*(x1-x0)/6 for k in range(7))];[g.tube([(x0,y,z),(x1,y,z)],.03,'matte','#2f8a5a',8) for z in(.05,h)]
    W=x1-x0;nd=int((W+h)/a/1.414)
    for s in(-1,1):
        for k in range(nd):
            c=k*a*1.414
            P=[]
            for j in range(81):
                z=h*j/80;x=x0+c-z if s>0 else x1-c+z
                ok=x0<=x<=x1 and not(loch and (x-loch[0])**2+(z-loch[1])**2<loch[2]**2)
                if ok:P.append((x,y,z))
                if (not ok or j==80) and P:
                    if len(P)>1:g.tube([P[0],P[-1]],.0065,'gold','#aeb8b2',4)
                    P=[]
    return ob(g.mesh('draht'),T(0,0,1.0))
def tennisball(r=.10,gold=False):
    g=G();g.ell((0,0,0),(r,r,r),'gold' if gold else 'cloth','#ffc22e' if gold else '#d8f03a',32);k=48;P=[]
    for q in range(k):a=q/k*math.tau;x,y,z=.8*math.cos(a)+.24*math.cos(3*a),.8*math.sin(a)-.24*math.sin(3*a),.86*math.sin(2*a)*.72;v=Vector((x,y,z)).normalized()*r*1.004;P.append(tuple(v))
    g.tube(P,r*.045,'cloth' if not gold else 'gold','#ffffff',6,closed=True);return g.mesh('tball')
def racket(c='#e8467c',par=None,M=None):   # Griff im Ursprung, Kopf nach -Z
    g=G();g.tube([(0,0,.09),(0,0,-.13)],.021,'cloth','#f4f4f4',12);g.ell((0,0,.095),(.026,.026,.012),'matte',c,12);[g.tube([(.0225*math.cos(q*1.1),.0225*math.sin(q*1.1),.08-.0072*q) for q in range(29)],.0035,'cloth','#c9ccd2',5)]
    for s in(-1,1):g.tube([(0,0,-.13),(s*.022,0,-.21),(s*.085,0,-.31)],[.015,.012,.013],'shell',c,10)
    cz=-.455;g.tube([(.130*math.cos(a),0,cz+.170*math.sin(a)) for a in(q/48*math.tau for q in range(48))],.0135,'shell',c,10,closed=True)
    for k in range(-6,7):x=k*.0195;h=.166*math.sqrt(max(0,1-(x/.127)**2));g.tube([(x,0,cz-h),(x,0,cz+h)],.0016,'matte','#ffffff',4)
    for k in range(-8,9):z=k*.0195;w=.127*math.sqrt(max(0,1-(z/.166)**2));g.tube([(-w,0,cz+z),(w,0,cz+z)],.0016,'matte','#ffffff',4)
    return ob(g.mesh('racket'),M,par)
def inhand(J,s,o,M=None):o.parent=J['k_arm'+s][0];o.matrix_basis=T(.008*(-1 if s=='L' else 1),-.05,-.27)@(M or T())
def pokal(h=.6,c='#ffc64a'):
    g=G();g.lathe([(.001,0),(.30,0),(.30,.10),(.24,.13),(.22,.20),(.06,.26),(.045,.40),(.10,.46),(.26,.60),(.34,.82),(.36,1.0),(.33,1.0),(.24,.66),(.001,.52)],'gold',c,40)
    [g.tube([(s*.34,0,.92),(s*.56,0,.90),(s*.54,0,.70),(s*.28,0,.62)],.030,'gold',c,10) for s in(-1,1)];o=g.mesh('pokal');o.transform(Matrix.Scale(h,4));return o
def schwarzmat():
    m,N_,b,o=newmat('schwarz8');b.inputs['Base Color'].default_value=(.0015,.0015,.003,1);b.inputs['Roughness'].default_value=1.;b.inputs['Specular IOR Level'].default_value=0.;return m
def smash():
    """Señor Smash nur als Schattenriss: Scheitelfrisur, Stirnband mit Enden, Schläger. Augen blitzen (Gelenk)"""
    J=human(None,'#111111','#111111','#111111','#111111',wer='m2',scale=1.);hd=J['F']['J']['augeL'].parent;m=schwarzmat();ey=[Vector(J['F']['J']['auge'+s]['_l']) for s in 'LR'];g=G();c=(ey[0]+ey[1])/2;zz=c.z+.085
    g.tube([(c.x+.150*math.cos(a),c.y+.115+.160*math.sin(a),zz+.0) for a in(k/40*math.tau for k in range(40))],.020,'cloth','#000',8,closed=True)
    ob(g.mesh('stirnband'),None,hd);EN=[]
    for s in(0,1):
        e=_e(T(c.x+.12,c.y+.22,zz),hd);h=G();h.add([(0,0,-.018),(0,0,.018),(.13,.05,.024),(.13,.05,-.020),(.27,.06,.020),(.27,.06,-.026),(.36,.05,-.004)],[(0,1,2,3),(3,2,4,5),(5,4,6)],'cloth','#000',False);ob(h.mesh('band'),None,e);EN.append(e)
    rk=racket('#000000');inhand(J,'R',rk);A=[]
    def alle(o):
        for ch in o.children:A.append(ch);alle(ch)
    A.append(J['root']);alle(J['root'])
    for o in A:
        if o.type=='MESH':
            nk=o.data.shape_keys;o.data.materials.clear();o.data.materials.append(m);o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons))
            for md in o.modifiers:pass
        elif o.type in('CURVES','CURVE'):o.data.materials.clear();o.data.materials.append(m)
    AU=[]
    for v in ey:
        e=_e(T(v.x,v.y-.036,v.z),hd);h=G();h.ell((0,0,0),(.030,.012,.013),'glow','#fff',16);ob(nurmat(h.mesh('blitz'),neon('#fff3c0',16.)),None,e);AU.append(e)
    J['band']=EN;J['blitz']=AU;return J
def smashlebt(J,i,t,auge=0.):
    [key(e,i,T(*e.matrix_basis.translation,.10*math.sin(t*5+q),.75+.35*q+.22*math.sin(t*3.7+q*1.4),.35*math.sin(t*4.3+q))) for q,e in enumerate(J['band'])];[key(e,i,T(*e.matrix_basis.translation,s=(max(.001,auge),max(.001,auge),max(.001,auge)))) for e in J['blitz']]
def nebel(m=26,feld=(-9,9,-14,2),z=(.2,1.6),gr=3.2,k=.20,seed=5,v=.5,t0=-9.,c=(.62,.70,.9)):
    """weiche Nebelschwaden über dem Platz"""
    def f(mm,n_,b,o,P):
        fr=n_.n('ShaderNodeLayerWeight',i={'Blend':.5}).outputs['Facing'];w=n_.n('ShaderNodeObjectInfo').outputs['Color'];se=n_.n('ShaderNodeSeparateColor',i={0:w}).outputs;q=n_.ss(n_.noise(P,1.4,5),.25,.8);al=n_.math('MULTIPLY',n_.math('MULTIPLY',n_.math('POWER',n_.ss(fr,1.,.0),2.6),n_.math('MULTIPLY_ADD',q,.8,.2)),se[0]);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=.16;n_.set(b,'Roughness',1.);b.inputs['Specular IOR Level'].default_value=0;tr=n_.n('ShaderNodeBsdfTransparent').outputs[0];mx=n_.n('ShaderNodeMixShader',i={0:al,1:tr,2:b.outputs[0]});n_.L.new(mx.outputs[0],o.inputs[0])
    ma=eigen('nebel8',f);g=G();g.ell((0,0,0),(1,1,.42),'matte','#fff',40);me=nurmat(g.mesh('nebel'),ma);rr=random.Random(seed)
    for q in range(m):
        o=ob(me);o.visible_shadow=False;x,y,h=rr.uniform(*feld[:2]),rr.uniform(*feld[2:]),rr.uniform(*z);s=gr*rr.uniform(.6,1.3);a=rr.random()*6;d=rr.choice((-1,1))*v*rr.uniform(.5,1.2)
        for i in range(-1,n+1):t=i/FPS;u=S_(t0,t0+1.1,t);key(o,i,T(x+d*t,TYM+y,1.+h*(.4+.6*u),0,0,a+.1*t,s));o.color=(k*u,0,0,1);o.keyframe_insert('color',frame=i)
