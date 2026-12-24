# Figuren und Requisiten für „Das Haus über Nacht“
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read());KOKOS[0]=True;HY=-103.5
def farbe(J,alt,neu):   # Farbe in den Kopfteilen (Mütze) austauschen
    a,b=np.array(C(alt)),C(neu)
    for o in J['head'].children:
        if o.type=='MESH' and o.data.name.startswith('head'):
            at=o.data.color_attributes['Col'];x=np.zeros(len(at.data)*4,np.float32);at.data.foreach_get('color',x);x=x.reshape(-1,4);k=np.abs(x[:,:3]-a).sum(1)<.12;x[k,:3]=b;at.data.foreach_set('color',x.ravel())
def ich():
    J=human(None,'#f3c4a0','#7a4a22','#8fc7f2','#8fc7f2',hat=True,wer='m2');farbe(J,'#d3203a','#2f63cf');beuge(J)
    g=G();rr=random.Random(3)
    for k in range(9):a=rr.random()*6.28;z=.50+.05*rr.random();r=.262-.5*(z-.50);[g.tube([(r*math.cos(a)+.018*math.cos(q*2.51),r*math.sin(a)*1.02,z+.018*math.sin(q*2.51)),(r*math.cos(a),r*math.sin(a),z)],.006,'cloth','#ffe27a',5) for q in range(5)]
    ob(g.mesh('stern'),None,J['head']);return J
def tasse(col='#ff7a2e'):
    g=G();g.lathe([(.02,0),(.062,0),(.068,.02),(.068,.15),(.058,.15),(.056,.125),(.01,.122)],'shell',col,24);g.lathe([(.01,.126),(.055,.126)],'wood','#3a1d0c',20);g.tube([(.066,0,.12),(.115,0,.11),(.115,0,.05),(.066,0,.035)],.012,'shell',col,8);return g.mesh('tasse')
def uwe(nah=True):
    J=human(None,'#e8ab7c','#5a3a22','#7d8f4e','#6b5a45',wer='m3');beuge(J);g=G()
    for s in(-1,1):g.tube([(0,-.262,.152),(s*.035,-.262,.150),(s*.075,-.240,.132),(s*.100,-.215,.138)],[.018,.021,.015,.004],'cloth','#4a2c17',10)
    g.tube([(0,-.196,1.10-1.2),(0,-.2,.99-1.2)],.001,'cloth','#fff',4);ob(g.mesh('bart'),None,J['head'])
    e=_e(T(-.235,-.03,.17),J['head']);J['tag']=e;g=G();g.tube([(0,0,.03),(.01,-.01,-.05),(.02,-.02,-.12)],.004,'cloth','#ffffff',5);w,h=.115,.15;P=[(-w,-.12-2*h),(w,-.12-2*h),(w,-.12-.05),(w*.45,-.12),(-w*.45,-.12),(-w,-.17)];g.add([(x+.02,-.03,z) for x,z in P]+[(x+.02,-.018,z) for x,z in P],[tuple(range(6)),tuple(range(11,5,-1))]+[(q,(q+1)%6,(q+1)%6+6,q+6) for q in range(6)],'matte','#fff3c4',False);ob(g.mesh('preis'),None,e)
    ob(text('9,99',FT,.105,.003,.21,'#d3203a'),T(.02,-.032,-.27,math.pi/2),e);ob(text('NEU',FT,.055,.003,.2,'#1d2433'),T(.02,-.032,-.37,math.pi/2),e);return J
def brille(J,z=.262,x=.098,y=-.262,r=.066,c='#3a2a5a'):
    g=G()
    for s in(-1,1):g.tube([(s*x+r*math.cos(a),y-.004+.05*abs(s*x+r*math.cos(a)),z+r*math.sin(a)) for a in[q/24*math.tau for q in range(24)]],.0075,'shell',c,8,closed=True);g.tube([(s*(x+r),y+.01,z),(s*.215,-.05,z+.02)],.006,'shell',c,6)
    g.tube([(-.034,y-.006,z+.01),(0,y-.016,z+.018),(.034,y-.006,z+.01)],.007,'shell',c,6);ob(g.mesh('brille'),None,J['head'])
def oma():
    J=human(None,'#f3c9a8','#dcdce4','#b58be0','#6f4f8f',wer='f2');beuge(J);brille(J);g=G();g.ell((0,.10,.56),(.13,.12,.11),'cloth','#d2d2dc',20);[g.tube([(.13*math.cos(a+q*.8),.10+.12*math.sin(a+q*.8),.50+.035*q) for q in range(5)],.012,'cloth','#e8e8f0',6) for a in(0,1.57,3.14,4.7)];ob(g.mesh('dutt'),None,J['head'])
    g=G();g.tube([(0,0,-.62),(0,0,.10),(0,-.03,.17),(0,-.10,.18),(0,-.13,.13)],.016,'wood','#7a4a22',10);J['stock']=ob(g.mesh('stock'),T(-.055,-.055,-.47),J['armL']);return J
def postbote():
    J=human(None,'#e8ab7c','#2b1a10','#ffcc1f','#2b3a5a',wer='m1');beuge(J);g=G();g.lathe([(.235,.36),(.252,.38),(.262,.47),(.22,.53),(.02,.55)],'cloth','#ffcc1f',28);g.lathe([(.254,.375),(.262,.39),(.262,.415)],'cloth','#2b3a5a',28)
    m=16;P=[(.21*math.cos(math.pi+math.pi*q/m)*1.05,-.10+.30*math.sin(math.pi+math.pi*q/m),.385-.02*math.sin(math.pi*q/m)) for q in range(m+1)];g.add(P+[(x*.98,y,z+.018) for x,y,z in P],[tuple(range(m+1)),tuple(range(2*m+1,m,-1))]+[(q,q+1,q+m+2,q+m+1) for q in range(m)],'cloth','#2b3a5a',False);ob(g.mesh('kappe'),T(0,.005,.0),J['head']);return J
def arme(J,i,L,R_):   # (Schulter hx, Ellbogen, ry, rz)
    glied(J,i,'armL',*L);glied(J,i,'armR',*R_)
def steh(J,i,t,p,a,kopf=(0,0,0),neig=0.,s=1.,dz=0.,L=None,R_=None,bein=None):
    key(J['root'],i,T(p[0],p[1],p[2]+dz,0,0,a,s));key(J['body'],i,T(0,0,0,neig,.012*math.sin(t*2.6),.02*math.sin(t*1.7)));key(J['head'],i,T(0,0,1.2,kopf[0]+.015*math.sin(t*3),kopf[1],kopf[2]));arme(J,i,L or(-.10,.12,0,.06),R_ or(-.10,.12,0,-.06))
    for q in('legL','legR'):glied(J,i,q,*(bein or(0,0)))
NEU_=dict(lach=.0,auf=0,ruf=0,oh=0);TROCKEN=dict(lach=.02,angst=.22);STARR=dict(lach=1.,auf=.12)
def buschkleid():return bush(2)
class Haus:
    """Kokos-Hütte mit Deckel: schießt aus dem Sand, Deckel geht auf, Bewohner schaut heraus"""
    def __init__(s,x,y,k=1,gr=1.18,rz=0.):s.x,s.y,s.gr,s.rz=x,y,gr,rz;w,d=kokoshuette(k,True);s.w,s.d=ob(w),ob(d)
    def an(s,i,t,t0=-9,auf=0.,wack=0.):
        u=t-t0;h=0. if u<0 else 1-math.exp(-u*17)*math.cos(u*15);q=.16*math.exp(-u*6)*math.cos(u*24) if u>0 else 0;z=1-4.9*(1-h) if u<.5 else 1;k=s.gr;M=T(s.x,s.y,z if u>0 else -6,0,wack,s.rz)
        key(s.w,i,M@T(s=(k*(1-q*.5),k*(1-q*.5),k*(1+q))));key(s.d,i,M@T(0,.25*auf,1.35*auf,-.42*auf,0,0,(k*(1-q*.5),k*(1-q*.5),k*(1+q))));s.z=z;return z
    oben=property(lambda s:s.gr*2.62)
def sandspritz(x,y,t0,r0=2.4,m=150,seed=1,hoch=6.5,farbe_='#e9c98f'):
    r=random.Random(seed);g=G();[g.ell((r.gauss(0,.10),r.gauss(0,.10),r.gauss(0,.10)),r.uniform(.05,.11),'matte',farbe_,7) for _ in range(9)];me=g.mesh('sand');L=[(ob(me),r.random()*6.28,r.uniform(.75,1.15)*r0,r.uniform(.6,3.6),r.uniform(.35,1.)*hoch,r.uniform(.5,1.5)) for _ in range(m)]
    for i in range(-1,n+1):
        t=i/FPS-t0
        for o,a,q,v,h,s in L:
            z=1+h*t-6.8*t*t
            if t<0 or (z<1 and t>.1):
                key(o,i,T(x+q*math.cos(a)*(1+0),y+q*math.sin(a),.4,s=.001) if t<0 else T(x+(q+v*h/6.8)*math.cos(a),y+(q+v*h/6.8)*math.sin(a),1.0,s=s*.6));continue
            key(o,i,T(x+(q+v*t)*math.cos(a),y+(q+v*t)*math.sin(a),z,t*4,t*3,a,s))
def helm(col='#ffc21a'):
    g=G();g.lathe([(.225,-.012),(.222,.012),(.172,.022),(.166,.07),(.13,.135),(.07,.17),(.005,.18)],'shell',col,36);g.lathe([(.172,.0),(.168,-.005),(.225,-.012)],'shell',col,36)
    for s in(-1,0,1):g.tube([(s*.055,-.155*math.cos(a)*(1-.1*abs(s)),.035+.155*math.sin(a)) for a in[q/12*math.pi for q in range(13)]],.012,'shell',tuple(min(1,q*1.15) for q in C(col)),6)
    return g.mesh('helm')
def capy(chef=False):
    J=capybara();ob(helm('#ffffff' if chef else '#ffc21a'),T(0,.045,.175,.10,0,0,(1.,1.12,1.)),J['head']);J['orange'].matrix_basis=T(0,.03,.395,.1);[l.__setattr__('matrix_basis',T(*l.matrix_basis.translation,s=.001)) for l in J['lid']]
    J['lp']=[tuple(l.matrix_basis.translation) for l in J['lid']]
    if chef:
        g=G()
        for s in(-1,1):g.tube([(s*.150+.052*math.cos(a)*.62,-.232+.030*s*math.cos(a)*1.,.098+.062*math.sin(a)) for a in[q/24*math.tau for q in range(24)]],.0065,'shell','#1d2433',8,closed=True);g.tube([(s*.182,-.20,.10),(s*.20,-.02,.13)],.0055,'shell','#1d2433',6)
        g.tube([(-.118,-.262,.10),(0,-.275,.128),(.118,-.262,.10)],.0065,'shell','#1d2433',6);ob(g.mesh('brille'),None,J['head'])
    return J
def klon(J):   # ganze Figur kopieren, Netze und Fell werden geteilt
    m={}
    def f(o,p):
        c=o.copy();sc.collection.objects.link(c);c.parent=p;c.matrix_parent_inverse=o.matrix_parent_inverse.copy();c.animation_data_clear();m[o.name]=c;[f(q,c) for q in list(o.children)];return c
    f(J['root'],None);return {k:(m[v.name] if hasattr(v,'name') else [m[q.name] for q in v] if k=='lid' else v) for k,v in J.items() if k!='F'}
def capyan(J,i,t,p,a,ph=0.,s=1.,watschel=0.,nick=0.,dreh=0.,kipp=0.,rx=0.,zu=None):
    w=t*9.5+ph;key(J['root'],i,T(p[0],p[1],p[2]+.05*watschel*abs(math.sin(w)),rx,0,a,s));key(J['body'],i,T(0,0,0,.02*math.sin(t*2.2+ph),.055*watschel*math.sin(w),.05*watschel*math.cos(w)))
    key(J['head'],i,T(0,-.24,.92,nick+.02*math.sin(t*2+ph)+.03*watschel*math.sin(2*w),kipp,dreh));tb=(t+ph*1.3)%2.7;b=zu if zu is not None else max(0,1-abs(tb-1.7)/.10)
    for l,e in zip(J['lid'],J['lp']):key(l,i,T(*e,s=1.06 if b>.35 else .001))
def kisten():pass
def dorfbau(nacht_=False,mitte=True):
    HG=[kokoshuette(k) for k in(4,5)];insel();meer();dorf(keep=lambda x,y:-100<y<-40 and abs(x)<60 and abs(x)>6,H=HG);strand((-2.4,-.75),16,6,lambda x,y:abs(x)<12);HB=[ob(kokoshuette(k),T(x,y,1)) for x,y,k in((-8.6,HY+1.5,1),(8.6,HY+1.8,2))]
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,y,1,0,0,k,.9)) for k,(x,y) in enumerate(((-5.4-3.2*(SHOT=='h2'),HY+4.4),(5.6+3.2*(SHOT=='h2'),HY+4.6),(-14.,HY-1.),(14.2,HY-.5)))]
    l=lantern();[(ob(l,T(x,y,1)),nacht_ and licht((x,y-.3,3.9),90,(1.,.62,.28),.25)) for x,y in((-5.0,HY-4.6),(5.0,HY-4.6))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(3.4,9),HY-rr.uniform(-1,7.),.99,0,0,q)) for q in range(60)]
    g=G();rr=random.Random(6);r_=3.3;g.lathe([(.02,.03),(r_*.8,.035),(r_,.0)],'matte','#e9c98f',60);[g.ell((r_*math.sqrt(rr.random())*math.cos(a:=rr.random()*6.28),r_*math.sqrt(rr.random())*math.sin(a),.02),(rr.uniform(.1,.4),rr.uniform(.1,.4),.035),'matte',V('#e3bf85',.06),9) for _ in range(90)];mitte and ob(g.mesh('sandplatz'),T(0,HY,1))
