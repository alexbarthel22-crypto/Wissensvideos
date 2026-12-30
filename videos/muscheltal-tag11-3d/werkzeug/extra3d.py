"""Neu für die zweite Fassung: Bodyguard-Krabben, Astronaut, Rakete, geflickte Tür, feiner Sand mit Rippeln, Fußspuren und Kieseln"""
from neu3d import *;from mensch3d import human,_guss,_pk,_farbe;from tiere3d import huelle,fell;from figuren3d import text;from lib import _e
def krabbe():
    """Bodyguard: Krabbe mit Sonnenbrille, Krawatte, Knopf im Ohr; Höhe ~.75, Blick -Y; Gelenke root, body, armL/R, schL/R"""
    root=_e();J={'root':root};b=_e(None,root);J['body']=b;me=huelle([((0,.02,.33),(.29,.19,.15)),((0,-.03,.37),(.22,.15,.12)),((-.20,.02,.36),(.11,.13,.09)),((.20,.02,.36),(.11,.13,.09))],.011,7);P=pkt(me);t=np.clip((P[:,2]-.24)/.14,0,1)[:,None];c=np.array(C('#ffc79a'))*(1-t)+np.array(C('#d8261c'))*t;q=np.array([noise.noise(Vector(p)*26) for p in P])[:,None];c=c*(1+.35*np.clip(q-.18,0,.5)*t);nurmat(me,mat('shell'));faerb(me,c);ob(me,None,b);g=G()
    for s in(-1,1):
        g.tube([(s*.085,-.06,.44),(s*.095,-.085,.53),(s*.095,-.095,.575)],[.026,.021,.022],'shell','#d8261c',12);g.ell((s*.095,-.100,.605),(.052,.050,.056),'eye','#fffaf4',20);g.ell((s*.094,-.140,.603),(.066,.018,.044),'eye','#07080c',24);g.tube([(s*.158,-.130,.612),(s*.160,-.06,.615)],.006,'shell','#0b0c12',6)
        g.box((s*.094,-.118,.668),(.105,.030,.020),'shell','#8f120c',.006,0)
    g.tube([(-.034,-.146,.612),(0,-.152,.618),(.034,-.146,.612)],.008,'shell','#0b0c12',6);g.tube([(.155+.008*math.cos(q*1.6),-.05+.008*math.sin(q*1.6),.600-.011*q) for q in range(20)],.0042,'shell','#f4f4f4',5)
    for s in(-1,1):g.add([(s*.004,-.196,.385),(s*.075,-.176,.405),(s*.062,-.188,.345)],[(0,1,2)],'cloth','#ffffff',False)
    g.ell((0,-.200,.378),(.022,.014,.018),'cloth','#10121a',12);g.add([(-.014,-.200,.368),(.014,-.200,.368),(.030,-.176,.255),(0,-.168,.225),(-.030,-.176,.255)],[(0,1,2,3,4)],'cloth','#10121a',False);g.tube([(-.045,-.168,.440),(0,-.176,.434),(.045,-.168,.440)],.006,'skin','#5a0f0c',6)
    for s in(-1,1):
        for k in range(3):y=.10-.075*k;g.tube([(s*.20,y,.29),(s*(.33+.02*k),y*1.5,.30),(s*(.40+.02*k),y*1.9,.13),(s*(.43+.02*k),y*2.1,.0)],[.026,.024,.019,.006],'shell','#c81f17',10)
    ob(g.mesh('kpanzer'),None,b)
    for s,nm in((-1,'L'),(1,'R')):
        a=_e(T(s*.25,-.07,.36),b);J['arm'+nm]=a;g=G();g.tube([(0,0,0),(s*.12,-.05,.02),(s*.13,-.12,.13)],[.034,.036,.034],'shell','#d8261c',12);ob(g.mesh('karm'),None,a);w=_e(T(s*.13,-.13,.16),a);J['sch'+nm]=w
        def zang(g,sg):g.ell((sg*.020,-.02,.085),(.058,.050,.085),'shell','#e23324',22);g.tube([(sg*.035,-.03,.13),(sg*.055,-.04,.20),(sg*.012,-.045,.255)],[.040,.030,.006],'shell','#e23324',14)
        g=G();zang(g,1);[g.ell((.050-.012*q,-.052,.150+.026*q),.0075,'shell','#fff0e0',7) for q in range(4)];ob(g.mesh('schere'),None,w);u=_e(T(-.030,-.02,.105),w);J['kl'+nm]=u;g=G();g.tube([(0,0,0),(-.030,-.015,.065),(-.004,-.022,.130)],[.028,.022,.005],'shell','#f04a34',12);ob(g.mesh('kl'),None,u)
    return J
def kra(J,i,t,p,a,s=1.,ph=0.,arm=0.,neig=0.):
    z=.012*abs(math.sin(t*3+ph));key(J['root'],i,T(p[0],p[1],p[2],0,0,a,s));key(J['body'],i,T(0,0,z,neig,.02*math.sin(t*2+ph),.05*math.sin(t*1.3+ph)))
    for sg,nm in((-1,'L'),(1,'R')):key(J['arm'+nm],i,T(sg*.25,-.07,.36,-.15-.5*arm,sg*(-.10+.06*math.sin(t*2.2+ph)),0));key(J['sch'+nm],i,T(sg*.13,-.13,.16,0,sg*-.18,0));key(J['kl'+nm],i,T(-.030,-.02,.105,0,-.35*max(0,math.sin(t*9+ph+sg))**3-.10))
def astronaut(FT,name='ELON'):
    """Astronaut mit verspiegeltem Visier (Gesicht nie zu sehen)"""
    J=human(None,'#e6e9f1','#4a2a17','#f1f3f8','#e9ecf3',wer='m1');h=J['head'];b=J['rumpf'];g=G();g.ell((0,-.005,.270),(.325,.335,.335),'shell','#ffffff',44);ob(g.mesh('helm'),None,h);g=G();vs=[];n1,n2=16,34
    for i in range(n1+1):
        for j in range(n2):r=i/n1;w=j/n2*math.tau;th,ph=.92*r*math.cos(w),.70*r*math.sin(w);vs.append((.340*math.sin(th)*math.cos(ph),-.005-.352*math.cos(th)*math.cos(ph),.275+.345*math.sin(ph)))
    g.add(vs,[(i*n2+j,i*n2+(j+1)%n2,(i+1)*n2+(j+1)%n2,(i+1)*n2+j) for i in range(n1) for j in range(n2)],'gold','#ffb52e');g.tube([vs[n1*n2+j] for j in range(n2)],.017,'shell','#c9ced9',9,closed=True);_v=g.mesh('visier');ob(_v,None,h)
    g=G();g.tube([(.215*math.cos(q/30*math.tau),.200*math.sin(q/30*math.tau),-.040) for q in range(30)],.034,'gold','#cfd5e2',10,closed=True);[g.lathe([(.001,0),(.055,0),(.055,.03),(.001,.034)],'shell','#d5dae6',20,(0,0,-9)) for _ in(0,)];ob(g.mesh('hring'),None,h)
    g=G();g.box((0,.235,.93),(.34,.17,.46),'shell','#dfe3ec',.04);g.box((0,-.172,.930),(.215,.055,.125),'shell','#d7dce7',.015);[g.ell((-.07+.045*q,-.203,.892),.012,'glow',c,10) for q,c in enumerate(('#ff4d4d','#ffd23f','#4dd4ff','#6bff7a'))];g.tube([(.09,-.17,.89),(.20,-.16,.80),(.21,.0,.78),(.17,.17,.80)],.018,'cloth','#b9c0cf',8);ob(g.mesh('tank'),None,b);ob(text(name,FT,.070,.004,.19,'#1d2f8a'),T(0,-.2025,.950,math.pi/2),b);return J
def rakete():
    g=G();pr=[(.55,.55),(.95,.62),(1.05,1.2),(1.08,3.2),(1.05,5.0),(.90,6.3),(.58,7.4),(.20,8.15),(.001,8.4)];g.lathe(pr,'gold','#dfe4ee',56)
    for z_ in(1.2,2.4,3.6,5.0):g.tube([((np.interp(z_,[q[1] for q in pr],[q[0] for q in pr])+.004)*math.cos(q/48*math.tau),(np.interp(z_,[q[1] for q in pr],[q[0] for q in pr])+.004)*math.sin(q/48*math.tau),z_) for q in range(48)],.018,'shell','#8b93a6',6,closed=True)
    for z_ in(4.35,):g.ell((0,-1.03,z_),(.36,.09,.36),'win','#fff',28);g.tube([(.38*math.cos(q/28*math.tau),-1.06,z_+.38*math.sin(q/28*math.tau)) for q in range(28)],.055,'shell','#e9ecf3',9,closed=True)
    for k in range(4):
        a=k/4*math.tau+.78;d=Vector((math.cos(a),math.sin(a),0));n_=Vector((-d.y,d.x,0))*.05;K=[d*.98+Vector((0,0,2.5)),d*1.95+Vector((0,0,.9)),d*2.05+Vector((0,0,.0)),d*1.75+Vector((0,0,.05)),d*.95+Vector((0,0,.9))];g.add([tuple(p+n_) for p in K]+[tuple(p-n_) for p in K],[(0,1,2,3,4),(9,8,7,6,5)]+[(q,q+5,(q+1)%5+5,(q+1)%5) for q in range(5)],'shell','#e0263c',False)
    g.lathe([(.30,.62),(.42,.30),(.52,.12)],'stone','#3a3f4c',32);return g.mesh('rakete')
def flicken(par):
    """Bretter und Pflaster auf der eingetretenen Tür"""
    g=G();w=2*TB-.05
    for z,a in((1.02,.34),(.72,-.24)):g.M=T(w/2,-.105,z,0,a,0);g.box((0,0,0),(w*1.02,.032,.135),'wood','#d9a765',.006);[g.ell((s*w*.43,-.020,q),.012,'gold','#b9bfca',8) for s in(-1,1) for q in(-.03,.03)]
    for a in(.6,-.6):g.M=T(w*.74,-.082,1.52,0,a,0);g.box((0,0,0),(.24,.012,.075),'cloth','#f2c79e',.004);g.box((0,-.007,0),(.08,.008,.06),'cloth','#f8e0c4',.003)
    g.M=Matrix();ob(g.mesh('flick'),None,par)
_sr=random.Random(11)
PFOTEN=[]
def sandflaeche(insel_ob,x0,x1,y0,y1,basis=None,schritt=.030,spuren=(),flach=(),mulden=0):
    """Echtes Sandrelief (Rippel, Mulden, Fußspuren, Krümel) mit dem Material der Insel; Standhöhe z=1,0"""
    nx,ny=int((x1-x0)/schritt),int((y1-y0)/schritt);X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));rg=np.random.default_rng(4)
    def rau(l,am,sd):
        from scipy.ndimage import gaussian_filter
        a=gaussian_filter(np.random.default_rng(sd).normal(0,1,X.shape),l/schritt,mode='wrap');return a/a.std()*am
    H=rau(.62,.010,1)+rau(.16,.0050,2)+rau(.055,.0030,3)+rau(.024,.0018,5);w1=rau(.8,.9,6);H+=.0038*np.sin((Y*1.+.25*X)*2*np.pi/.155+w1*2.2)*np.clip(.5+rau(1.1,.6,7),0,1)
    if mulden:   # lockerer, begangener Strandsand: viele alte, verwehte Trittmulden
        H*=.55;rm=random.Random(12)
        for _ in range(mulden):
            x,y=rm.uniform(x0,x1),rm.uniform(y0,y1);a=rm.random()*6.28;c,s=math.cos(a),math.sin(a);l=rm.uniform(.12,.21);b=l*rm.uniform(.45,.75);ti=rm.uniform(.010,.030);j0,j1=int((x-.6-x0)/schritt),int((x+.6-x0)/schritt);i0,i1=int((y-.6-y0)/schritt),int((y+.6-y0)/schritt);j0,i0=max(0,j0),max(0,i0)
            if j1<=j0 or i1<=i0:continue
            dx,dy=X[i0:i1,j0:j1]-x,Y[i0:i1,j0:j1]-y;q=np.sqrt(((dx*c+dy*s)/b)**2+((-dx*s+dy*c)/l)**2);H[i0:i1,j0:j1]+=-ti*np.exp(-(q/.85)**4)+ti*.45*np.exp(-((q-1.25)/.33)**2)*(1+.6*np.sin(np.arctan2(dy,dx)*3+a))
        H+=rau(.09,.0045,9)
    sp=list(spuren)
    for x,y,a in sp:   # Fußspuren: Sohle eingedrückt, Rand aufgeworfen
        c,s=math.cos(a),math.sin(a);m=(np.abs(X-x)<.4)&(np.abs(Y-y)<.4);dx,dy=X[m]-x,Y[m]-y;u=dx*c+dy*s;v=-dx*s+dy*c;q=np.sqrt((u/.060)**2+(v/.135)**2);H[m]=H[m]*np.clip(q-.5,0,1)-.024*(1-S__(.80,1.05,q))+.011*np.exp(-((q-1.22)/.16)**2)+.003*np.sin(v*420)*(q<.85)
    for x,y,a in PFOTEN:   # große Pfotenabdrücke: Ballen und vier Zehen
        c,s=math.cos(a),math.sin(a);m=(np.abs(X-x)<.5)&(np.abs(Y-y)<.5);dx,dy=X[m]-x,Y[m]-y;u=dx*c+dy*s;v=-dx*s+dy*c;h_=H[m];w=np.zeros_like(u);r=np.zeros_like(u)
        for pu,pv,a1,b1 in((0,-.05,.125,.10),(-.145,.085,.05,.066),(-.05,.155,.05,.070),(.05,.155,.05,.070),(.145,.085,.05,.066)):q=np.sqrt(((u-pu)/a1)**2+((v-pv)/b1)**2);w=np.maximum(w,1-S__(.80,1.06,q));r=np.maximum(r,np.exp(-((q-1.2)/.16)**2))
        H[m]=h_*(1-w)-.050*w+.016*r*(1-w)
    H-=.006;ra=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y));mi=np.clip((ra-1.2)/2.,0,1);H=H*(.35+.65*mi)+(1-mi)*.010
    B=np.ones_like(X) if basis is None else basis(X,Y);Zz=B+H-.16*(1-np.clip(ra/.35,0,1))**2
    for x,y,r in flach:q=np.hypot(X-x,Y-y);k=1-S__(r*.6,r,q);Zz=Zz*(1-k)+(1.-.002)*k
    if insel_ob is not None:   # Inselboden darunter wegnehmen
        me=insel_ob.data;co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);inn=(co[:,0]>x0+.4)&(co[:,0]<x1-.4)&(co[:,1]>y0+.4)&(co[:,1]<y1-.4);co[inn,2]-=1.2;me.vertices.foreach_set('co',co.ravel());me.update()
    vs=np.stack([X,Y,Zz],2).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],2).reshape(-1,4);me=bpy.data.meshes.new('sand');me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.astype(np.float32).ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32));me.polygons.foreach_set('use_smooth',[True]*len(F));me.update(calc_edges=True)
    if insel_ob is not None:me.materials.append(insel_ob.data.materials[0])
    ob(me);g=G();hz=lambda x,y:Zz[min(ny-1,max(0,int((y-y0)/(y1-y0)*(ny-1)))),min(nx-1,max(0,int((x-x0)/(x1-x0)*(nx-1))))]
    for q in range(1500):x,y=_sr.uniform(x0+.5,x1-.5),_sr.uniform(y0+.5,y1-.5);r=_sr.choice((.004,.005,.007,.010,.016));g.ell((x,y,hz(x,y)+r*.25),(r*_sr.uniform(.8,1.4),r,r*.7),'stone',_sr.choice(('#cda878','#a98a66','#f6ead2','#8f7a62','#e9d3a8','#fff6e6')),6,(0,0,_sr.random()*3))
    for q in range(46):   # Muschelsplitter
        x,y=_sr.uniform(x0+.6,x1-.6),_sr.uniform(y0+.6,y1-.6);z=hz(x,y);a=_sr.random()*6.28;r=_sr.uniform(.018,.036);c=_sr.choice(('#fff1e4','#ffd3c8','#f3e2ff','#ffe9b8'));[g.tube([(x,y,z+.004),(x+r*math.cos(a+k*.30),y+r*math.sin(a+k*.30),z+.011)],[r*.10,r*.20],'shell',c,5) for k in range(-2,3)]
    ob(g.mesh('kies'));return me
def S__(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
def spurweg(x,y,a,n,w=.62):
    """Fußspuren in einer Reihe: Start, Richtung (0 = nach +Y), Anzahl Schritte"""
    r=random.Random(int(x*31+y*7));P=[]
    for k in range(n):s=(-1)**k*.10;P.append((x-math.sin(a)*w*.5*k+s*math.cos(a)+r.uniform(-.02,.02),y+math.cos(a)*w*.5*k+s*math.sin(a),a+r.uniform(-.12,.12)))
    return P
