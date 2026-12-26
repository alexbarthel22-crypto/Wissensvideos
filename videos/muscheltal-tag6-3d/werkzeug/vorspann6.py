from cappy3d import *
exec(open(HIER+'/buehne6.py').read());exec(open(HIER+'/modelle6.py').read())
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
