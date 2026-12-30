from cappy3d import *
from mathutils import Quaternion
exec(open(HIER+'/buehne6.py').read());exec(open(HIER+'/modelle6.py').read());exec(open(HIER+"/modelle7.py").read())
ANZ[0]=int(os.environ.get('HAARE','9000'))
def spr(l,t):return redemaul(t) if redezeit(l,t) else 0.
def blatt(J,i,t,k=1.,hoch=.345):key(J['mand'],i,T(0,.03,hoch,.05+.22*k*math.sin(t*31),.25*k*math.sin(t*27+1),.15*math.sin(t*5)))
def hut_huepf(H,i,t,t0,h=.5):
    for r,x,y,a in H:d=t0+.018*(math.hypot(x,y-HY+4)-6);z,q=huepf(t,d,h);key(r,i,T(x,y,1+z,0,0,a,(1+.5*q,1+.5*q,1-q)))
def gehe(P,t):   # Wegpunkte [(t,(x,y))] glatt
    for (a,p),(b,q) in zip(P,P[1:]):
        if t<=b:u=max(0,(t-a)/(b-a));u=u*u*(3-2*u);return Vector(p).lerp(Vector(q),u)
    return Vector(P[-1][1])
S_=lambda a,b,t:sm(a,b,t)
def neon_dimm(KF):   # [(t,faktor)]: alle Lichterketten und Lampen gemeinsam dimmen
    for nm,m in lib._m.items():
        if nm.startswith('neon#'):
            s=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];s0=s.default_value
            for t,k in KF:s.default_value=s0*k;s.keyframe_insert('default_value',frame=t*FPS)
def licht_dimm(L_,KF):
    for l in L_:
        e0=l.data.energy
        for t,k in KF:l.data.energy=e0*k;l.data.keyframe_insert('energy',frame=t*FPS)
def tropfen(P,t0,m=26,v=5.,seed=2,r=.018,ri=(0,-1,.25)):
    rr=random.Random(seed);L_=[]
    for q in range(m):g=G();u=rr.uniform(.5,1.4)*r;g.ell((0,0,0),(u,u,u*1.5),'shell','#fff',10);L_.append((ob(nurmat(g.mesh('tr'),wassermat())),t0+rr.random()*.5,P,(ri[0]*v+rr.gauss(0,.9),ri[1]*v*rr.uniform(.5,1.2),ri[2]*v+rr.uniform(-.2,1.8)),(0,0,0)))
    wurfteile(L_,0,n,FPS)
def capreit(J,i,t,p,a,k=.72,s=1.,kopf=(0,0,0),lean=0.,arm=-1.75,**w):
    """Cappy aufrecht auf den Hinterbeinen (Roller): p = Standpunkt der Hinterpfoten"""
    cap(J,i,t,(0,0,0),0,s,kopf=(k+kopf[0],kopf[1],kopf[2]),beine=(arm,arm,k*.75,k*.75),**w);key(J['root'],i,T(p[0],p[1],p[2],0,lean,a,s)@T(rx=-k)@T(0,-.62,0))
def leucht(P,ZT,c='#19f0ff',r=.035,dauer=1.2):   # Neonspur aus kurzen Strichen, die nacheinander erscheinen und verglimmen
    for q,(p0,p1) in enumerate(zip(P,P[1:])):
        d=Vector(p1)-Vector(p0);g=G();g.tube([(0,0,0),(0,0,d.length*1.05)],r,'glow',c,8);o=ob(nurmat(g.mesh('sp'),neon(c,6.)));M=Matrix.Translation(Vector(p0))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for i in range(-1,n+1):
            w=i/FPS-ZT[q]
            if i<0 or -.05<w<dauer+.1:key(o,i,M@T(s=(max(.001,1-w/dauer),max(.001,1-w/dauer),1)) if w>=0 else T(0,0,-60,s=.001))
# ---- Fassung 2: echter Galopp, Pfoten am Lenker, eigener Roller ----
def bein(J,i,k,ziel,vorn,l0=.40):   # Bein k zeigt vom Schulter-/Hüftpunkt genau auf den Zielpunkt (im Raum von root); vorn = Richtung der Zehen
    l,x,y=J['l%d'%k];P=Vector((x,y,.40));d=Vector(ziel)-P;z=-d.normalized();v=-Vector(vorn);v=(v-z*v.dot(z)).normalized();u=v.cross(z);s=d.length/l0;key(l,i,Matrix.Translation(P)@Matrix((u,v,z)).transposed().to_4x4()@T(s=(1/math.sqrt(max(.6,s)),1/math.sqrt(max(.6,s)),s)))
def galopp(J,i,t,p,a,u,A=.56,k=1.,kurve=0.,kopf=(0,0,0),**w):
    """u = Galopp-Takte; Hinterbeine schieben kurz nacheinander, dann fangen die Vorderbeine ab. Füße haften in der Standphase am Boden."""
    cap(J,i,t,p,a,kopf=(kopf[0]-.10*k*math.sin(math.tau*(u+.10)),kopf[1]-.4*kurve*k,kopf[2]+1.1*kurve*k),**w)
    key(J['root'],i,T(p[0],p[1],p[2],0,.35*kurve*k,a));f=math.tau*u;key(J['body'],i,T(0,.03*k*math.sin(f+.9),.055*k*(1+math.sin(f+2.5)),.13*k*math.sin(f+.35),.55*kurve*k,-.25*kurve*k,(1,1+.045*k*math.sin(f+2.),1-.03*k*math.sin(f+2.))))
    for q,off in((2,0.),(3,.11),(0,.50),(1,.61)):
        l,x,y=J['l%d'%q];c=(u+off)%1;D=.40
        if c<D:b=-A+2*A*c/D;lz=1/math.cos(b*k);h=0
        else:v=(c-D)/(1-D);e=v*v*(3-2*v);b=A-2*A*e+.22*math.sin(math.pi*v)*(1-v);lz=1-.30*k*math.sin(math.pi*v);h=.05*k*math.sin(math.pi*v)
        key(l,i,T(x,y,.40+h,b*k,0,0,(1,1,lz)))
def sandspritzer(ST,seed=1,m=7):   # ST = [(Zeit,(x,y),Winkel)]: Pfoten werfen Sand nach hinten
    rr=random.Random(seed);L_=[]
    for t0,(x,y),a in ST:
        for q in range(m):r=rr.uniform(.012,.035);g=G();g.ell((0,0,0),(r,r,r),'matte',V('#c9a878',.12),7);v=rr.uniform(.5,1.7);b=a+rr.gauss(0,.45);L_.append((ob(g.mesh('sand')),t0,(x,y,1.03),(-math.sin(b)*v,math.cos(b)*v,rr.uniform(.9,2.4)),(0,0,0)))
    wurfteile(L_,0,n,FPS)
GR=(.30,-.50,.80)   # Lenkergriffe des Capybara-Rollers
def cappyroller(c='#24c08a'):
    r=_e();g=G();g.box((0,.02,.17),(.30,1.02,.05),'matte',c,.024);g.box((0,.05,.199),(.24,.84,.012),'cloth','#161a22',.005);[g.box((0,.05+.10*q,.206),(.20,.03,.006),'cloth','#2b3240',.002) for q in range(-3,4)];g.box((0,.56,.23),(.16,.20,.02),'matte',c,.01)
    g.tube([(0,-.50,.17),(0,-.60,.27),(0,-.54,.60),(0,-.50,.78)],[.036,.034,.030,.028],'matte','#23262f',14);g.tube([(-GR[0],GR[1]+.03,GR[2]),(-.14,GR[1],GR[2]),(0,GR[1],GR[2]-.01),(.14,GR[1],GR[2]),(GR[0],GR[1]+.03,GR[2])],.020,'gold','#c8ccd4',12)
    for s in(-1,1):g.tube([(s*.19,GR[1]+.008,GR[2]),(s*(GR[0]+.09),GR[1]+.038,GR[2])],.030,'matte','#e3263a',14);g.ell((s*(GR[0]+.10),GR[1]+.04,GR[2]),(.034,.034,.034),'shell','#fff6e4',12)
    g.ell((0,-.62,.66),(.062,.045,.062),'gold','#d8dce4',18);g.ell((0,-.655,.66),(.048,.022,.048),'glow','#fff6d0',16);g.ell((.10,GR[1]-.01,GR[2]+.045),(.034,.034,.026),'gold','#ffc64a',14)
    [g.tube([(0,-.585+.02*math.cos(q),.30+.014*q),(.034*math.sin(q),-.585+.034*math.cos(q),.307+.014*q)],.011,'shell',('#e3263a','#ffffff')[q//3%2],6) for q in range(22)];ob(g.mesh('roller'),None,r);RA=[]
    for y in(-.60,.56):
        e=_e(T(0,y,.125),r);g=G();g.tube([(0,.095*math.cos(a/24*math.tau),.095*math.sin(a/24*math.tau)) for a in range(24)],.032,'matte','#14161c',10,closed=True);g.ell((0,0,0),(.030,.030,.030),'gold','#c8ccd4',12);[g.tube([(0,0,0),(0,.085*math.cos(q*1.2566),.085*math.sin(q*1.2566))],.010,'gold','#c8ccd4',6) for q in range(5)];ob(g.mesh('rad'),None,e);RA.append((e,y))
    return r,RA
def capsteht(J,RO,i,t,p,a,k=.92,kopf=(0,0,0),lean=0.,kick=None,weg=0.,hub=0.,lenk=0.,vor=.0,**w):
    """Cappy steht auf dem Roller RO: Vorderpfoten umschließen die Griffe, Hinterpfoten stehen auf dem Brett; kick = Takt des Abstoßfußes"""
    r,RA=RO;M=T(p[0],p[1],p[2],0,lean,a);key(r,i,M);[key(e,i,T(0,y,.125,-weg/.125,0,lenk if y<0 else 0)) for e,y in RA]
    wi=0 if kick is None else math.sin(math.tau*kick);k_=k+.05*wi;cap(J,i,t,(0,0,0),0,1.,kopf=(k_+kopf[0],kopf[1],kopf[2]),**w);sq=w.get('sq',0.)
    W=T(0,.33-vor,.205+hub,0,.05*wi if kick is not None else 0,0)@T(rx=-k_)@T(0,-.62,0);key(J['root'],i,M@W@T(s=(1+.35*sq,1+.35*sq,1-sq)));I=(W@T(s=(1+.35*sq,1+.35*sq,1-sq))).inverted();I3=I.to_3x3()
    for q,s in((0,-1),(1,1)):bein(J,i,q,I@Vector((s*GR[0],GR[1]+.03,GR[2]+.020)),I3@Vector((0,-.75,-.65)))
    F=[Vector((-.075,.12,.205)),Vector((.075,.40,.205))];vo=Vector((0,-1,0))
    if kick is not None:
        c=kick%1
        if c<.42:y=-.12+.95*c/.42;z=.0;wv=.35*max(0,c/.42-.6)
        else:u=(c-.42)/.58;y=.83-.95*(u*u*(3-2*u));z=.20*math.sin(math.pi*u);wv=.5*math.sin(math.pi*u)
        F[0]=Vector((-.27,y,z+.01));vo=Vector((0,-math.cos(wv),-math.sin(wv)))
    for q in(2,3):bein(J,i,q,I@(F[q-2]+Vector((0,0,hub if hub>0 else 0))),I3@(vo if q==2 else Vector((0,-1,0))))
