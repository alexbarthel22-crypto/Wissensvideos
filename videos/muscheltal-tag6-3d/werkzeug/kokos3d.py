"""Bauteile Tag 3: Kokos-Hütte, Baby-Schildkröte, Thron, Riesen-Handy, Läden mit freien Stellen, Lagerfeuer, Namensschilder"""
from lib import *;import lib;from lib import _e;from figuren3d import V,text,disc,ring;from bauten3d import schrift,kette,neon,schirm
def kokoshuette(seed=1,teile=False):
    """Haus aus einer Kokosnuss (wie auf der Homepage): weiße Bogentür, runde Fenster mit weißem Kokos-Rand, Palmblätter obendrauf"""
    R.seed(seed);g=G();br='#6b4023';H_=3.3;RB=2.2
    prof=[(RB*math.sin(math.pi*(.13+.87*u))**.86,H_*(1-math.cos(math.pi*(.13+.87*u)))/2-.12) for u in[i/26 for i in range(27)]]
    fl=lambda z:float(np.interp(z,[p[1] for p in prof],[p[0] for p in prof]))
    g.lathe(prof,'wood',br,56)
    for k in range(520):   # Kokosfasern: feine Strähnen, von oben nach unten
        a=R.random()*math.tau;z=R.uniform(.05,2.95);l=R.uniform(.25,.8);d=abs(((a+math.pi/2+math.pi)%math.tau)-math.pi)
        P=[]
        for q in range(5):
            zz=z-l*q/4;aa=a+.05*math.sin(q+k);r=fl(max(-.1,zz))+R.uniform(.004,.05)*(1 if 0<q<4 else .2);P.append((r*math.cos(aa),r*math.sin(aa),zz))
        if d<.46 and P[-1][2]<2.05:continue
        if abs(d-.98)<.33 and P[-1][2]<2.2 and z>.9:continue
        g.tube(P,[.008,.018,.021,.016,.005],'straw',V(R.choice(['#7d4d2a','#5a341b','#93613a','#a8764a']),.12),5)
    y0=lambda x,z:-math.sqrt(max(.01,fl(z)**2-x*x))
    bog=lambda r,h,n=18:[(r*math.cos(math.pi*q/n),h+r*math.sin(math.pi*q/n)) for q in range(n+1)]
    for r,yo,mt,c in((.66,-.05,'shell','#fff4e2'),(.50,-.12,'wood','#3f9b62')):
        K=[(-r,.05)]+[(-x,z) for x,z in bog(r,1.12)]+[(r,.05)];vs=[(x,y0(min(r,abs(x)),min(z,1.75))+yo-.0,z) for x,z in K];m=len(vs);vs+=[(x,y+.55,z) for x,y,z in vs];g.add(vs,[tuple(range(m))]+[(q,q+m,(q+1)%m+m,(q+1)%m) for q in range(m)],mt,c,False)
    for q in(-.25,0,.25):g.tube([(q,y0(q,.1)-.145,.08),(q,y0(q,1.)-.14,1.0),(q,y0(q,1.45)-.13,1.42 if q==0 else 1.32)],.012,'wood','#2b6e44',5)
    g.ell((.34,y0(.34,.85)-.17,.85),.05,'gold','#ffcf5a',10)
    for sg in(-1,1):   # runde Fenster
        a=-math.pi/2+sg*.98;z=1.62;r=fl(z);c=Vector((r*math.cos(a),r*math.sin(a),z));n_=Vector((math.cos(a),math.sin(a),.12)).normalized();t=Vector((-math.sin(a),math.cos(a),0));u=n_.cross(t)
        for rr,o,mt,co in((.52,.02,'shell','#fff4e2'),(.40,.075,'win','#ffffff')):
            vs=[tuple(c+n_*o)]+[tuple(c+n_*o+(t*math.cos(q/28*math.tau)+u*math.sin(q/28*math.tau))*rr) for q in range(28)];g.add(vs,[(0,q+1,(q+1)%28+1) for q in range(28)],mt,co,False)
        g.tube([tuple(c+n_*.05+(t*math.cos(q/28*math.tau)+u*math.sin(q/28*math.tau))*.47) for q in range(28)],.065,'shell','#fff4e2',8,closed=True)
        for w in(t,u):g.tube([tuple(c+n_*.1-w*.4),tuple(c+n_*.1+w*.4)],.026,'wood','#8a5a2c',6)
        for q in range(7):o=(q-3)*.13;g.ell(tuple(c+n_*.20+t*o-Vector((0,0,.60+.02*(q%2)))),.085,'cloth',R.choice(['#ff5d8f','#ffd23f','#ffffff','#ff8c42']),8);g.ell(tuple(c+n_*.17+t*o-Vector((0,0,.70))),.09,'leaf','#4fa83a',6)
    for q in range(3):g.box((0,-RB*.82-.62-.30*q,.02-.02*q),(1.5-.1*q,.28,.12),'wood',V('#b98a55',.1),.03)
    # Lichterkette rundum
    cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0'];z=2.45;r=fl(z)+.06
    P=[(r*math.cos(q/60*math.tau),r*math.sin(q/60*math.tau),z-.10*abs(math.sin(q/60*math.tau*5))) for q in range(60)];g.tube(P,.014,'leaf','#2c5f34',5,closed=True)
    for q in range(1,60,3):g.ell((P[q][0]*1.02,P[q][1]*1.02,P[q][2]-.06),.052,'glow',cs[q//3%5],7)
    g0=g
    if teile:g=G()
    top=H_-.12
    for k in range(13):   # Palmblätter
        a=k*2.399;L=R.uniform(1.75,2.25);el=.75-.75*(k/13);p=Vector((0,0,top-.05));d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));pts=[p.copy()];m=14
        for i in range(m):
            d.z-=.105+.02*i/m;d.normalize();p=p+d*(L/m);h_=p.x*p.x+p.y*p.y;rr=math.sqrt(h_);mi=top-.02-(RB*.0)-max(0,rr-.2)**2*.36;p.z=max(p.z,mi);pts.append(p.copy())
        g.tube(pts,[.045*(1-i/(m+2)) for i in range(m+1)],'leaf','#8fae48',5);col=R.choice(['#3f9c3a','#2f8a35','#56ad3e'])
        for i in range(1,m+1):
            t=(pts[i]-pts[i-1]).normalized();sd=t.cross(Vector((0,0,1))).normalized();up=sd.cross(t);u=i/m;ll=.62*math.sin(min(1,.25+u)*math.pi*.93)+.08
            for s in(-1,1):
                for q in(0,.5):o=pts[i]-(t*L/m*q);e=o+(sd*s*.86+t*.6-up*.12)*ll;mm=(o+e)/2+up*.05;w=t*.05;g.add([o-w,o+w,mm-w*1.3,mm+w*1.3,e],[(0,1,3,2),(2,3,4)],'leaf',V(col,.16))
    g.ell((0,0,top),(.22,.22,.16),'wood','#8a5a34',12)
    return (g0.mesh('kwand'),g.mesh('kdach')) if teile else g.mesh('kokoshuette')
def schild(name,FI,col='#fffaf0',tc='#3a2410',w=2.5,sz=.36):
    """Namensschild auf zwei Pfosten; liefert (Brett, Text)"""
    g=G();g.box((0,0,.72),(w,.09,.56),'matte',col,.05);g.box((0,.03,.72),(w+.14,.08,.70),'wood','#8a5a2c',.05)
    for s in(-1,1):g.tube([(s*(w/2-.2),.09,0),(s*(w/2-.2),.09,1.0)],.06,'wood','#7a4c26',8)
    return g.mesh('schild'),text(name,FI,sz,.012,w-.24,tc)
def stelle(n,x,y,rz,FI,z=1.,s=1.,**k):b,t=schild(n,FI,**k);M=T(x,y,z,0,0,rz,s);ob(b,M);ob(t,M@T(0,-.06,.72,math.pi/2));return M
def tafel(J,name,FI,s=1.):
    """Name schwebt als kleine Tafel über dem Kopf (wie im Spiel)"""
    t=text('@'+name.lstrip('@'),FI,.15,.004,1.6,'#ffffff');w=max(v.co.x for v in t.vertices)-min(v.co.x for v in t.vertices);e=_e(T(0,0,1.99),J['root']);g=G();P=[]
    for sg in(1,-1):P+=[(sg*(w/2+.02)+.11*math.cos(a)*1,0,.11*math.sin(a)) for a in[(-math.pi/2+q/10*math.pi)*1+(0 if sg>0 else math.pi) for q in range(11)]]
    m=len(P);g.add([(x,.0,z) for x,y,z in P]+[(x,.03,z) for x,y,z in P],[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(q,(q+1)%m,(q+1)%m+m,q+m) for q in range(m)],'matte','#1d2433',False);ob(g.mesh('taf'),None,e);ob(t,T(0,-.006,-.0,math.pi/2),e);return e
_sk={}
def schildkroete(seed=0):
    """Baby-Schildkröte (Länge ~.42 m, Blick nach -Y): Panzer mit Hornplatten, Flossen und Kopf als Gelenke"""
    R.seed(50+seed);root=_e();J={'root':root,'ph':R.random()*6};b=_e(T(),root);J['b']=b
    if 'p' not in _sk:
        g=G();n=40;m=14;vs=[];cs=[];Z=[(0,0)]+[(.082*math.cos(a),.104*math.sin(a)) for a in[q/6*math.tau+.52 for q in range(6)]]+[(.165*math.cos(a),.20*math.sin(a)) for a in[q/12*math.tau+.26 for q in range(12)]]
        for i in range(m+1):
            r=i/m
            for j in range(n):
                a=j/n*math.tau;x,y=.160*r*math.cos(a),.200*r*math.sin(a)*(1+.06*math.sin(a));d=sorted(math.hypot(x-p,y-q) for p,q in Z);f=d[1]-d[0];k=sm(.0,.016,f);z=.075+.095*math.sqrt(max(0,1-r*r*.98))+.010*k;vs.append((x,y,z));c=lerp(hx('#e2c98a'),hx('#3f7d4a') if r<.93 else hx('#7ba35a'),k);cs.append(tuple(q*(1+.35*sm(.05,.0,d[0])) for q in c))
        F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m) for j in range(n)];g.add(vs,F,'shell',cs);g.ell((0,0,.072),(.150,.188,.040),'skin','#d9cf9a',24);_sk['p']=g.mesh('panzer')
        g=G();g.ell((0,-.045,.012),(.050,.060,.048),'skin','#6f9c5a',22);g.ell((0,-.020,-.012),(.038,.045,.032),'skin','#cfd39a',16);g.tube([(0,.05,-.012),(0,0,0)],[.036,.040],'skin','#6f9c5a',12)
        for s in(-1,1):g.ell((s*.034,-.068,.026),.0165,'eye','#0c0a08',14);g.ell((s*.040,-.080,.033),.0048,'glow','#fff',6);g.ell((s*.026,-.0,.046),(.012,.018,.006),'skin','#4f7a42',8)
        g.tube([(-.026,-.094,-.002),(0,-.104,-.008),(.026,-.094,-.002)],.0028,'skin','#3f5a34',5);_sk['k']=g.mesh('skopf')
        for nm,l,w in(('v',.165,.052),('h',.085,.040)):
            g=G();K=[];[K.append((l*u,.045*math.sin(u*2.2),-.018*u)) for u in[q/8 for q in range(9)]]
            for q in range(9):u=q/8;g.ell(K[q],(l/11,w*math.sin(math.pi*(.18+.74*u))**.8,.013*(1-.4*u)),'skin',V('#6a9756',.10),12)
            _sk[nm]=g.mesh('flosse')
    ob(_sk['p'],None,b);J['k']=_e(T(0,-.20,.095),b);ob(_sk['k'],None,J['k'])
    for i,(nm,x,y,s,a) in enumerate((('v',.115,-.105,1,-.35),('v',-.115,-.105,-1,.35),('h',.10,.145,1,.6),('h',-.10,.145,-1,-.6))):q=_e(T(x,y,.075),b);ob(_sk[nm],None,q);J['f%d'%i]=(q,x,y,s,a)
    return J
def krabbeln(J,f,t,pos,ang,s=1.):
    w=t*7+J['ph'];key(J['root'],f,T(pos[0],pos[1],pos[2],0,0,ang+.10*math.sin(w),s));key(J['b'],f,T(0,0,.012*abs(math.sin(w)),.05*math.sin(w*2),.07*math.sin(w)));key(J['k'],f,T(0,-.20,.095,-.14+.10*math.sin(w*.5),0,.22*math.sin(w*.37)))
    for i in range(4):q,x,y,sg,a=J['f%d'%i];h=w+(0 if i in(0,3) else math.pi);key(q,f,T(x,y,.075,0,.30*max(0,math.cos(h))*-sg+.22*sg,a+.62*math.sin(h)*sg+(0 if sg>0 else math.pi)))
def thron():
    g=G()
    for z,w,d in((.12,2.4,2.0),(.36,1.9,1.6)):g.box((0,0,z),(w,d,.24),'stone','#fff3df',.05);g.box((0,0,z+.12),(w+.05,d+.05,.05),'gold','#ffc64a',.02)
    g.box((0,.05,.80),(1.05,.95,.62),'cloth','#c81f3c',.12);g.box((0,.05,.55),(1.15,1.05,.16),'gold','#ffc64a',.04)
    for s in(-1,1):g.tube([(s*.60,-.45,.5),(s*.62,-.45,1.22),(s*.60,.45,1.35)],.085,'gold','#ffc64a',12);g.ell((s*.62,-.48,1.24),.12,'gold','#ffc64a',16)
    for q in range(11):   # Muschel-Rückenlehne
        a=(q-5)*.235;g.tube([(0,.50,1.0),(.75*math.sin(a),.54,1.0+.85*math.cos(a)),(1.02*math.sin(a),.50,1.0+1.32*math.cos(a))],[.07,.155,.11],'shell',V('#ff9fc0' if q%2 else '#ffe0ea',.03),10);g.ell((1.06*math.sin(a),.48,1.0+1.38*math.cos(a)),.085,'gold','#ffc64a',12)
    return g.mesh('thron')
def handy(FT,FI,web=False):
    """Handy (Breite 1,0, Höhe 2,05), Bildschirm nach -Y"""
    o=_e();g=G();g.box((0,0,1.02),(1.0,.10,2.05),'gold','#23262f',.045);ob(g.mesh('handy'),None,o)
    def fl(x,z,w,h,mt,r=.05,y=-.054):
        P=[]
        for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,1),(-w/2+r,-h/2+r,2),(w/2-r,-h/2+r,3)):P+=[(x+cx+r*math.cos((a0+q/6)*math.pi/2),y,z+cz+r*math.sin((a0+q/6)*math.pi/2)) for q in range(7)]
        me=bpy.data.meshes.new('fl');me.from_pydata(P,[],[tuple(range(len(P)))]);me.materials.append(mt);return ob(me,None,o)
    fl(0,1.02,.93,1.97,neon('#ffffff' if not web else '#bfefff',.85),.09,-.0515);return o,fl
def lagerfeuer():
    g=G()
    for q in range(14):a=q/14*math.tau;g.ell((1.5*math.cos(a),1.5*math.sin(a),.12),(.28,.24,.20),'stone',V('#8d8a86',.12),12)
    for q in range(7):a=q/7*math.tau;g.tube([(1.0*math.cos(a),1.0*math.sin(a),.05),(.1*math.cos(a+2.6),.1*math.sin(a+2.6),1.0)],.12,'wood','#5f3a1e',9)
    return g.mesh('lager')
def laden(FT,FI,name,c1,c2,art,w=6.2):
    """Laden mit Markise, Theke, Schild und Aushang; Front bei y=-1.6"""
    o=_e();g=G();R.seed(hash(name)%99);h=3.3
    g.box((0,1.4,h/2),(w,.25,h),'matte',c2,.03)
    for s in(-1,1):g.box((s*(w/2-.1),.1,h/2),(.25,2.8,h),'matte',c2,.03);g.box((s*(w/2-.1),-1.32,h/2),(.34,.34,h),'wood' if art!='perle' else 'gold',c1 if art!='perle' else '#ffc64a',.04)
    g.box((0,.1,.06),(w+.3,3.1,.12),'wood','#b98a55',.03);g.box((0,0,h+.1),(w+.35,3.3,.24),'matte',c1,.05)
    g.box((0,-1.05,.62),(w-1.5,.62,1.1),'matte',c1,.05);g.box((0,-1.08,1.2),(w-1.3,.80,.09),'wood','#e6c48f',.03)
    n=12;L_=w+.1
    for q in range(n):   # Markise
        x=-L_/2+(q+.5)*L_/n;g.add([(x-L_/n/2,-1.45,2.95),(x+L_/n/2,-1.45,2.95),(x+L_/n/2,-2.45,2.5),(x-L_/n/2,-2.45,2.5)],[(0,1,2,3)],'cloth',c1 if q%2 else '#ffffff',False);g.ell((x,-2.45,2.49),(L_/n/2,.02,.15),'cloth',c1 if q%2 else '#ffffff',12)
    for z in(1.5,2.1,2.7):g.box((0,1.15,z),(w-.8,.36,.05),'wood','#d9b27c',.01)
    def reihe(z,f,m=11):
        for q in range(m):f(-(w-1.4)/2+q*(w-1.4)/(m-1),1.1,z)
    fl_=lambda col:(lambda x,y,z:(g.lathe([(.07,0),(.075,.02),(.075,.22),(.03,.27),(.03,.32)],'shell',R.choice(col),12,(x,y,z))))
    if art=='perle':
        for q in range(13):a=(q-6)*.19;g.tube([(0,-1.5,h+.15),(1.2*math.sin(a),-1.52,h+.15+1.2*math.cos(a)),(1.8*math.sin(a),-1.5,h+.15+1.75*math.cos(a))],[.08,.20,.15],'shell',V('#fff0d8' if q%2 else '#ffd98a',.03),10)
        g.ell((0,-1.75,h+.75),.42,'shell','#ffffff',28)
        for z in(1.55,2.15):reihe(z,lambda x,y,z:g.ell((x,y,z+.13),.12,'shell',R.choice(['#ffffff','#ffe9c4','#ffd1e2']),12),9)
        for q in range(5):g.box((-1.7+q*.85,-1.05,1.34),(.5,.36,.03),'matte',['#ff4f86','#3fb5f0','#ffd23f','#7ad04f','#a46bff'][q],.01);g.tube([(-1.7+q*.85-.12+.06*k,-1.05,1.37) for k in range(5)],.03,'shell','#fff',6)
    if art=='markt':
        for z in(1.55,2.15,2.75):reihe(z,lambda x,y,z:g.box((x,y,z+.14),(.24,.2,.28),'matte',R.choice(['#ff5d5d','#ffd23f','#3fb5f0','#7ad04f','#ff9a3f']),.02),12)
        for k,c in enumerate(('#e3322f','#ff9a1f','#6bbf3f','#ffd84a')):
            x=-1.9+k*1.25;g.box((x,-1.05,1.33),(.95,.6,.18),'wood','#a5723f',.02);[g.ell((x+R.uniform(-.36,.36),-1.05+R.uniform(-.2,.2),1.47+R.uniform(0,.08)),.095,'skin',V(c,.1),10) for _ in range(16)]
    if art=='pflege':
        for z in(1.55,2.15,2.75):reihe(z,fl_(['#ffffff','#8fe3cf','#ffd1e2','#ffe27a','#9fd8ff']),14)
        for q in range(6):g.lathe([(.10,0),(.11,.03),(.11,.30),(.05,.36),(.05,.44)],'shell',['#8fe3cf','#ffd1e2','#ffe27a'][q%3],14,(-1.8+q*.72,-1.08,1.25))
    if art=='haare':
        for x in(-1.5,0,1.5):g.box((x,1.2,2.0),(1.05,.06,1.35),'win','#dff4ff',.05);g.tube([(x+.56*math.cos(q/24*math.tau),1.14,2.0+.72*math.sin(q/24*math.tau)) for q in range(24)],.05,'gold','#ffc64a',8,closed=True)
        for q in range(4):x=-1.6+q*1.05;g.tube([(x,-1.05,1.42),(x+.32,-1.05,1.46)],[.10,.085],'matte',['#ff4f86','#ffd23f','#3fb5f0','#a46bff'][q],14);g.tube([(x+.05,-1.05,1.42),(x,-1.05,1.24)],.04,'matte','#2b2f3a',8)
    if art=='matcha':
        for z in(1.55,2.15,2.75):reihe(z,lambda x,y,z:g.lathe([(.05,0),(.085,.05),(.095,.16)],'shell',R.choice(['#fffaf0','#a8cf7a','#d9ecc0']),12,(x,y,z)),12)
        for q in range(5):x=-1.8+q*.9;g.lathe([(.09,0),(.12,.30)],'shell','#ffffff',16,(x,-1.05,1.25));g.ell((x,-1.05,1.55),(.115,.115,.03),'cloth','#8fc456',14);g.tube([(x+.03,-1.05,1.5),(x+.09,-1.05,1.85)],.013,'matte','#ff4f86',6)
    ob(g.mesh('laden'),None,o);g=G();zz=h+.62 if art!='perle' else h+.2;g.box((0,-1.72,zz-.02),(w*.86,.14,.86),'matte','#ffffff' if art!='perle' else '#5a1030',.08);ob(g.mesh('ls'),None,o);schrift(name,FT,.62,w*.76,c1 if art!='perle' else '#ffd870',T(0,-1.80,zz-.03),o,.03,mat('gold') if art=='perle' else None,.0)
    return o
