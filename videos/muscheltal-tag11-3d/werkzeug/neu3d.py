"""Neu für „Die Taube will Pommes“: Kokos-Hütte mit Vorbau und echter Tür, Günther (Taube im Anzug), Fisch im Glas, Kartoffel, Papa Frita, Pommes, Requisiten"""
from lib import *;import lib;from lib import _e;from figuren3d import V,text;from tiere3d import huelle,fell
from mathutils.bvhtree import BVHTree
def eigen(nm,fn):
    if nm not in lib._m:m,n,b,o=newmat(nm);fn(m,n,b,o,n.n('ShaderNodeTexCoord').outputs['Object']);lib._m[nm]=m
    return lib._m[nm]
def nurmat(me,m):me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',[0]*len(me.polygons));return me
def faerb(me,c):
    a=me.color_attributes.get('Col') or me.color_attributes.new('Col','FLOAT_COLOR','POINT');c=np.asarray(c,np.float32);c=np.tile(c,(len(me.vertices),1)) if c.ndim==1 else c;a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1),np.float32)],1).astype(np.float32).ravel())
def pkt(me):p=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',p);return p.reshape(-1,3)
def glasmat():
    def f(m,n,b,o,P):
        fr=n.n('ShaderNodeLayerWeight',i={'Blend':.22}).outputs['Facing'];gl=n.n('ShaderNodeBsdfGlossy',i={'Color':(1.,1.,1.),'Roughness':.03}).outputs[0];tr=n.n('ShaderNodeBsdfTransparent',i={'Color':(.98,1.,1.)}).outputs[0]
        mx=n.n('ShaderNodeMixShader',i={0:n.math('MULTIPLY_ADD',n.math('POWER',fr,2.2),.75,.05),1:tr,2:gl});n.L.new(mx.outputs[0],o.inputs[0])
    return eigen('glas',f)
def wassermat():
    def f(m,n,b,o,P):
        fr=n.n('ShaderNodeLayerWeight',i={'Blend':.3}).outputs['Facing'];gl=n.n('ShaderNodeBsdfGlossy',i={'Color':(.75,.95,1.),'Roughness':.05}).outputs[0];tr=n.n('ShaderNodeBsdfTransparent',i={'Color':(.88,.98,1.)}).outputs[0]
        mx=n.n('ShaderNodeMixShader',i={0:n.math('MULTIPLY',fr,.35),1:tr,2:gl});n.L.new(mx.outputs[0],o.inputs[0])
    return eigen('wasser',f)
def pommesmat():
    def f(m,n,b,o,P):
        q=n.noise(P,2.2,6);q2=n.noise(P,26.,4);c=n.mix(n.ss(q,.30,.72),hx('#f6b93b'),hx('#ffd873'));c=n.mix(n.math('MULTIPLY',n.ss(q2,.58,.74),.55),c,hx('#c97a1c'));z=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];c=n.mix(1.,c,z,'MULTIPLY')
        vo=n.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':34.}).outputs[0];c=n.mix(n.ss(vo,.13,.07),c,(1.,1.,1.));n.set(b,'Base Color',c);n.set(b,'Roughness',.42);n.set(b,'Subsurface Weight',.25);n.set(b,'Subsurface Radius',(.12,.06,.02));n.set(b,'Coat Weight',.25);n.set(b,'Normal',n.bump(n.math('ADD',q2,n.math('MULTIPLY',q,.7)),.45,.02))
    return eigen('pommes',f)
# ---------- Hütte ----------
RB,H_=2.2,3.3;YF=-2.66;TB,TH=.66,1.22   # Vorbau-Front, halbe Türbreite, Höhe bis zum Bogen
_pr=[(RB*math.sin(math.pi*(.13+.87*u))**.86,H_*(1-math.cos(math.pi*(.13+.87*u)))/2-.12) for u in[i/44 for i in range(45)]]
fl=lambda z:float(np.interp(z,[p[1] for p in _pr],[p[0] for p in _pr]))
def bogen(r,h,n=24,z0=.10):return [(-r,z0)]+[(-r*math.cos(math.pi*q/n),h+r*math.sin(math.pi*q/n)) for q in range(n+1)]+[(r,z0)]
def tuer(farbe='#12a594',nr='7'):
    """Türblatt, Scharnier bei x=0 (links), öffnet um z; Bretter, Rundfenster, Beschläge, Knauf"""
    g=G();w=2*TB-.05;K=[(x*(TB-.025)/TB+w/2,z) for x,z in bogen(TB,TH,24,.13)];m=len(K)
    for y0,y1,s in((-.045,.045,1.),):
        g.add([(x,y0,z) for x,z in K]+[(x,y1,z) for x,z in K],[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(q,q+m,(q+1)%m+m,(q+1)%m) for q in range(m)],'wood',farbe,False)
    top=lambda x:TH+math.sqrt(max(0,(TB-.03)**2-(x-w/2)**2));dk=tuple(q*.45 for q in C(farbe));hl=tuple(min(1,q*1.35+.02) for q in C(farbe))
    for sy in(-1,1):
        for q in range(1,6):x=w*q/6;zt=top(x)-.02;[g.tube([(x,sy*.047,a),(x,sy*.047,b)],.010,'wood',dk,5) for a,b in(((.14,zt),) if abs(x-w/2)>.24 else ((.14,1.18),(1.66,zt)))]
        g.tube([(x,sy*.05,z) for x,z in K[1:-1]],.022,'wood',hl,7)
        for z in(.42,1.02):
            g.tube([(.00,sy*.062,z),(.30,sy*.062,z+.0),(.52,sy*.060,z+.02)],[.034,.028,.006],'gold','#ffc64a',8);[g.ell((x,sy*.075,z),.017,'gold','#ffe08a',8) for x in(.08,.20,.32)]
        c=(w/2,1.42);g.add([(c[0],sy*.056,c[1])]+[(c[0]+.19*math.cos(a),sy*.056,c[1]+.19*math.sin(a)) for a in[q/28*math.tau for q in range(28)]],[(0,q+1,(q+1)%28+1) for q in range(28)],'win','#fff',False)
        g.tube([(c[0]+.20*math.cos(q/28*math.tau),sy*.06,c[1]+.20*math.sin(q/28*math.tau)) for q in range(28)],.030,'shell','#fff4e2',9,closed=True);g.tube([(c[0]-.18,sy*.066,c[1]),(c[0]+.18,sy*.066,c[1])],.014,'shell','#fff4e2',6);g.tube([(c[0],sy*.066,c[1]-.18),(c[0],sy*.066,c[1]+.18)],.014,'shell','#fff4e2',6)
        g.lathe([(.045,0),(.048,.012),(.02,.02),(.018,.05),(.045,.065),(.052,.09),(.036,.115),(.005,.12)],'gold','#ffc64a',18,(0,0,0)) if 0 else None
        g.ell((w-.14,sy*.060,.92),(.055,.014,.055),'gold','#e0a030',16);g.tube([(w-.14,sy*.05,.92),(w-.14,sy*.12,.92)],.018,'gold','#ffc64a',8);g.ell((w-.14,sy*.145,.92),.050,'gold','#ffd76a',16)
        g.box((w/2,sy*.052,.70),(.30,.02,.075),'gold','#ffc64a',.008);g.box((w/2,sy*.060,.70),(.24,.01,.022),'matte','#2a1a0a',.002)
    return g.mesh('tuer')
def palmkrone(g,top,L0=(1.75,2.25),nb=13,mulde=.36,s=1.):
    for k in range(nb):
        a=k*2.399;L=R.uniform(*L0);el=1.15-1.0*(k/nb);p=Vector((0,0,top-.05));d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));pts=[p.copy()];m=16
        for i in range(m):
            d.z-=.125+.020*i/m;d.normalize();p=p+d*(L/m);rr=math.hypot(p.x,p.y);p.z=max(p.z,top+.03-max(0,rr-.2)**2*mulde);pts.append(p.copy())
        g.tube(pts,[.045*(1-i/(m+2)) for i in range(m+1)],'leaf','#8fae48',6);col=R.choice(['#3f9c3a','#2f8a35','#56ad3e'])
        for i in range(1,m+1):
            t=(pts[i]-pts[i-1]).normalized();sd=t.cross(Vector((0,0,1))).normalized();up=sd.cross(t);u=i/m;ll=.62*math.sin(min(1,.25+u)*math.pi*.93)+.08
            for sg in(-1,1):
                for q in(0,.33,.66):o=pts[i]-(t*L/m*q);e=o+(sd*sg*.86+t*.6-up*.16)*ll;mm=(o+e)/2+up*.05;w=t*.034;g.add([o-w,o+w,mm-w*1.4,mm+w*1.4,e],[(0,1,3,2),(2,3,4)],'leaf',V(col,.16))
    g.ell((0,0,top),(.22,.22,.16),'wood','#8a5a34',14)
class Huette:
    """echte Kokosnuss mit feinen Fasern, Rundfenstern, Vorbau und Tür (tuer=Gelenk, auf(i,winkel))"""
    def __init__(s,M,seed=1,farbe='#12a594',fein=True,matte='NÖ.',font=None,offen=True):
        s.M=M;s.root=_e(M);R.seed(seed);g=G();seg=72;vs=[];F=[];n_=len(_pr);br=np.array(C('#6b4122'))
        for i,(r,z) in enumerate(_pr):
            for j in range(seg):a=j/seg*math.tau;vs.append((r*math.cos(a),r*math.sin(a),z))
        loch=lambda p:abs(p[0])<TB+.10 and p[1]<0 and p[2]<TH+TB+.02
        for i in range(n_-1):
            for j in range(seg):
                k=(j+1)%seg;q=(i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j);c=np.mean([vs[v] for v in q],0)
                if not loch(c):F.append(q)
        g.add(vs,F,'wood',tuple(br));sh=g.mesh('schale');ob(sh,None,s.root)
        g=G();g.add([(x*.955,y*.955,z*.97+.03) for x,y,z in vs],[q[::-1] for q in F],'matte','#fff3df');g.lathe([(.01,.11),(1.95,.11)],'wood','#b98452',48);ob(g.mesh('innen'),None,s.root)   # weißes Kokosfleisch
        FE=[]
        g=G()
        for sg in(-1,1):   # Fenster
            a=-math.pi/2+sg*.90;z=1.66;r=fl(z);c=Vector((r*math.cos(a),r*math.sin(a),z));nn=Vector((math.cos(a),math.sin(a),.10)).normalized();t=Vector((-math.sin(a),math.cos(a),0));u=nn.cross(t);FE.append(np.array(c))
            for rr,o,mt,co in((.50,.05,'shell','#fff4e2'),(.39,.085,'win','#ffffff')):g.add([tuple(c+nn*o)]+[tuple(c+nn*o+(t*math.cos(q/36*math.tau)+u*math.sin(q/36*math.tau))*rr) for q in range(36)],[(0,q+1,(q+1)%36+1) for q in range(36)],mt,co,False)
            g.tube([tuple(c+nn*.07+(t*math.cos(q/36*math.tau)+u*math.sin(q/36*math.tau))*.45) for q in range(36)],.075,'shell','#fff4e2',12,closed=True)
            for w in(t,u):g.tube([tuple(c+nn*.11-w*.4),tuple(c+nn*.11+w*.4)],.024,'shell','#fff4e2',7)
            for sd in(-1,1):g.add([tuple(c+nn*.092+t*sd*.37*x+u*zz) for x,zz in((.98,.02),(.35,.36),(.55,.05),(.95,-.22))],[(0,1,2,3)],'cloth','#ff8fae',False)
            P=[tuple(c+nn*(.10+.13*k)+t*q-Vector((0,0,.56))) for k in(0,1) for q in(-.42,.42)];g.box(tuple(c+nn*.17-Vector((0,0,.60))),(.92,.26,.16),'wood','#c98d50',.03,rz=a+math.pi/2)
            for q in range(9):o=(q-4)*.10;b=c+nn*(.17+.05*(q%2))+t*o-Vector((0,0,.47+.03*(q%3)));g.ell(tuple(b-Vector((0,0,.03))),.07,'leaf','#4fa83a',8);[g.ell(tuple(b+nn*.04+Vector((0,0,.03))+t*.028*math.cos(k*1.256)+Vector((0,0,.028*math.sin(k*1.256)))),.022,'cloth',['#ff5d8f','#ffd23f','#ffffff'][q%3],7) for k in range(5)]
        # Vorbau: Bogen aus hellem Holz
        A,B_=bogen(TB+.20,TH),bogen(TB,TH);m=len(A);y0,y1=YF,-1.55;vs=[(x,y0,z) for x,z in A]+[(x,y0,z) for x,z in B_]+[(x,y1,z) for x,z in A]+[(x,y1,z) for x,z in B_]
        for q in range(m-1):g.add([vs[k] for k in(q,q+1,m+q+1,m+q, 2*m+q,2*m+q+1,3*m+q+1,3*m+q)],[(0,1,2,3),(0,4,5,1),(3,2,6,7)],'wood',V('#e9c793',.06),False)
        g.tube([(x,YF-.012,z) for x,z in bogen(TB+.19,TH)],.040,'wood','#d8ab6c',9);g.tube([(x,YF-.012,z) for x,z in bogen(TB+.015,TH)],.026,'wood','#d8ab6c',9)
        for q in range(-4,5):   # Muschel-Schlusssteine
            a=q*.34;g.ell(((TB+.10)*math.sin(a),YF-.03,TH+(TB+.10)*math.cos(a)),(.058,.030,.058),'shell',['#ffd1de','#fff4e2','#ffe0a8'][q%3],12)
        g.box((0,YF-.62,.03),(2.5,1.35,.14),'wood','#c08a50',.03);[g.box((0,YF-1.22+.235*q,.108),(2.44,.215,.03),'wood',V('#d6a063',.07),.01) for q in range(6)];g.box((0,YF-1.46,-.03),(1.9,.34,.08),'wood','#b07c45',.02)
        g.box((0,YF-.50,.135),(1.02,.58,.035),'straw','#8a5a30',.012)
        for sg in(-1,1):   # Blumentöpfe, Laterne
            x=sg*1.02;y=YF-.42;g.lathe([(.10,.12),(.15,.14),(.185,.40),(.205,.41),(.205,.46),(.17,.46),(.16,.42)],'matte','#e8784a',24,(x,y,0));[g.tube([(x,y,.40),(x+.16*math.cos(q*.7),y+.16*math.sin(q*.7),.72+.10*math.sin(q*2.)),(x+.36*math.cos(q*.7),y+.36*math.sin(q*.7),.66+.08*math.sin(q*3))],[.030,.045,.004],'leaf',V('#3f9c3a',.15),6) for q in range(9)]
            [g.ell((x+.12*math.cos(q*1.3),y+.12*math.sin(q*1.3),.74+.05*(q%2)),.052,'cloth',['#ff5d8f','#ffd23f'][q%2],9) for q in range(5)]
            x=sg*(TB+.33);g.tube([(x,YF+.35,1.75),(x,YF-.12,1.84),(x,YF-.12,1.70)],.018,'gold','#c08a3a',7);g.lathe([(.03,0),(.085,.03),(.085,.20),(.03,.26)],'glow','#ffd58a',14,(x,YF-.12,1.42));g.lathe([(.095,.0),(.10,.03),(.09,.04)],'gold','#c08a3a',14,(x,YF-.12,1.41));g.lathe([(.10,.0),(.03,.07)],'gold','#c08a3a',14,(x,YF-.12,1.62))
        g.ell((TB+.10,YF-.03,.98),(.040,.022,.040),'gold','#ffc64a',12);g.ell((TB+.10,YF-.05,.98),.017,'shell','#ff5a5a',9)   # Klingel
        cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0'];z=2.52;r=fl(z)+.10;P=[(r*math.cos(q/90*math.tau),r*math.sin(q/90*math.tau),z-.12*abs(math.sin(q/90*math.tau*4.5))) for q in range(90)];g.tube(P,.013,'leaf','#2c5f34',6,closed=True);[g.ell((P[q][0]*1.02,P[q][1]*1.02,P[q][2]-.06),.055,'glow',cs[q//4%5],10) for q in range(1,90,4)]
        # Palmblatt-Vordach
        for q in range(11):
            a=(q-5)*.27;b=Vector(((TB+.12)*math.sin(a),YF+.45,TH+(TB+.16)*math.cos(a)));d=Vector((math.sin(a)*.55,-1.,.10+.25*math.cos(a)));P=[b+d*(.95*k/7)-Vector((0,0,.55*(k/7)**2)) for k in range(8)];g.tube(P,[.026*(1-k/9) for k in range(8)],'leaf','#8fae48',5)
            for k in range(1,8):
                tt=(P[k]-P[k-1]).normalized();sd=tt.cross(Vector((math.sin(a),0,math.cos(a)))).normalized();ll=.30*math.sin((.2+.75*k/7)*math.pi)+.04
                for sg in(-1,1):o=P[k];e=o+(sd*sg*.9+tt*.7)*ll;mm=(o+e)/2;w=tt*.035;g.add([o-w,o+w,mm-w*1.3,mm+w*1.3,e],[(0,1,3,2),(2,3,4)],'leaf',V('#46a03c',.18))
        palmkrone(g,H_-.12);ob(g.mesh('hdeko'),None,s.root)
        if font and matte:ob(text(matte,font,.30,.004,.8,'#fff4e2'),T(0,YF-.52,.156),s.root)
        if fein:
            def cf(p,rg):
                n=len(p);u=rg.random(n)[:,None];c=np.array(C('#6a3f20'))*(1-u)+np.array(C('#a87340'))*u;ho=rg.random(n)<.10;c[ho]=np.array(C('#d2a468'));k=~((np.abs(p[:,0])<TB+.17)&(p[:,1]<0)&(p[:,2]<TH+TB+.16))&(p[:,2]>.0)
                for e in FE:k&=np.linalg.norm(p-e,axis=1)>.52
                return c*rg.uniform(.75,1.2,n)[:,None],k
            fell(sh,60000,lambda p:.16+.10*np.sin(p[:,0]*3+p[:,2]*2)**2,lambda p:np.stack([.35*np.sin(p[:,2]*4+p[:,0]*2),.35*np.cos(p[:,2]*3+p[:,1]*2),-np.ones(len(p))],1),cf,s.root,.0042,seed)
        s.t=_e(T(-TB+.025,YF+.10,0),s.root);ob(tuer(farbe),None,s.t)
    def auf(s,i,w):key(s.t,i,T(-TB+.025,YF+.10,0,0,0,w))
# ---------- Günther ----------
def feder(g,p,d,u,L,W,c,mt='cloth',bieg=.12):
    """flache Vogelfeder: p Ansatz, d Richtung, u Fläche nach oben"""
    d=Vector(d).normalized();u=Vector(u);u=(u-d*u.dot(d)).normalized();s_=d.cross(u);c=C(c);vs=[];co=[];F=[];n=8
    for i in range(n+1):
        t=i/n;w=W*(math.sin(math.pi*min(1,.16+.80*t)))**.7*(1 if t<.97 else .35);z=u*(-bieg*L*t*t);m=Vector(p)+d*L*t+z
        for k,h in((-1,-.10),(0,.10),(1,-.10)):vs.append(tuple(m+s_*w*k+u*W*h));f=(1.12 if k==0 else .86+.12*(i%2));co.append(tuple(min(1,q*f*(1-.15*t)) for q in c))
    for i in range(n):F+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
    g.add(vs,F,mt,co)
KETTE=[None]
def guenther(helm=False):
    """dicke Taube im Nadelstreifen, Höhe ~1,55; Gelenke root, body, head, kiefer, flL, flR, beinL, beinR"""
    root=_e();J={'root':root};b=_e(None,root);J['body']=b;navy=np.array(C('#27315a'))
    me=huelle([((0,.04,.62),(.35,.35,.36)),((0,-.08,.80),(.29,.29,.27)),((0,-.03,1.00),(.19,.19,.18)),((0,.20,.50),(.24,.26,.22))],.016,10);P=pkt(me);x,y,z=P.T
    vv=(y<-.02)&(np.abs(x)<np.clip((z-.56)*.36,0,.125));st=(np.abs(((x*np.where(y<0,1,1)+.004)%.055)-.0275)>.0245)
    c=np.tile(navy,(len(P),1));c[st]=navy*1.9+.05;c[z<.36]=C('#1c2442');c[vv]=C('#fdfaf2');nurmat(me,mat('cloth'));faerb(me,c);me.update();ob(me,None,b)
    bv=BVHTree.FromPolygons([tuple(v) for v in P],[tuple(p.vertices) for p in me.polygons])
    def fr(x_,z_,o=.012):h=bv.ray_cast(Vector((x_,-2,z_)),Vector((0,1,0)));return Vector((x_,(h[0].y if h[0] else -.3)-o,z_))
    g=G()
    for s in(-1,1):   # Revers
        A=[(.13,.975),(.155,.90),(.20,.86),(.150,.83),(.09,.70),(.012,.575)];I=[(.125,.965),(.115,.88),(.10,.83),(.085,.79),(.045,.68),(.006,.578)];vs=[fr(s*a,z_,.022) for a,z_ in A]+[fr(s*a,z_,.020) for a,z_ in I];g.add(vs,[(q,q+1,q+7,q+6) for q in range(5)],'cloth','#1a2140',False);g.tube(vs[:6],.0065,'cloth','#3a4678',5)
        g.add([(s*.02,-.232,1.055),(s*.135,-.175,1.075),(s*.120,-.215,.985),(s*.045,-.262,.965)],[(0,1,2,3)],'cloth','#ffffff',False)
    g.tube([(.200*math.cos(q/28*math.tau),-.03+.198*math.sin(q/28*math.tau),1.040+.012*math.sin(q/28*math.tau)) for q in range(28)],.030,'cloth','#ffffff',9,closed=True)
    K=[(.030,.985),(.040,.955),(.026,.935),(.052,.70),(.0,.60)];vs=[];[vs.extend([fr(-w,z_,.030),fr(0,z_,.046),fr(w,z_,.030)]) for w,z_ in K];g.add(vs,[(q*3+k,q*3+k+1,q*3+k+4,q*3+k+3) for q in range(4) for k in(0,1)],'cloth','#e02440');g.ell(tuple(fr(0,.965,.040)),(.034,.026,.028),'cloth','#c81a34',12)
    for z_ in(.52,.44):g.ell(tuple(fr(.0,z_,.012)),(.020,.012,.020),'gold','#ffc64a',12)
    a_,b_=fr(.02,.50,.022),fr(.21,.52,.022);g.tube([tuple(a_.lerp(b_,q/10)+Vector((0,-.012,-.10*4*q/10*(1-q/10)))) for q in range(11)],.0075,'gold','#ffd35a',6)
    p=fr(-.19,.83,.012);g.add([tuple(p+Vector(v)) for v in((-.045,0,0),(.045,0,0),(.050,-.004,.055),(.012,-.006,.030),(-.022,-.004,.066))],[(0,1,2,3,4)],'cloth','#ff5d8f',False)
    for q in range(7):feder(g,(.05*(q-3),.36,.52),((q-3)*.10,1.,-.42),(0,.4,1),.52,.062,'#59617c' if q%2 else '#6d7794')
    for q in range(5):feder(g,(.05*(q-2),.34,.55),((q-2)*.12,1.,-.32),(0,.4,1),.34,.060,'#8f9ab5')
    if KETTE[0]:
        for q in range(41):u=q/20-1;g.ell(tuple(fr(.172*u,.655+.335*abs(u)**1.7,.050 if abs(u)<.55 else .034)),(.0135,.0110,.0135),'gold','#ffcf4a',10)
        p=fr(0,.600,.066);g.box(tuple(p),(.330,.028,.120),'shell','#14151d',.016);ob(__import__('figuren3d').text('MIETE',KETTE[0],.112,.009,.29,'#ffd35a'),T(p.x,p.y-.017,p.z,math.pi/2),b)
    ob(g.mesh('anzug'),None,b)
    for s,nm in((-1,'L'),(1,'R')):   # Flügel-Arme mit Ärmel
        e=_e(T(s*.29,-.02,.92),b);J['fl'+nm]=e;g=G();g.tube([(0,0,.02),(s*.09,0,-.10),(s*.12,-.02,-.24),(s*.12,-.04,-.34)],[.10,.105,.095,.088],'cloth',tuple(navy),16);g.tube([(s*.12+.088*math.cos(q/20*math.tau),-.04+.088*math.sin(q/20*math.tau),-.345) for q in range(20)],.016,'cloth','#ffffff',7,closed=True);g.ell((s*.205,-.03,-.335),.014,'gold','#ffc64a',8)
        for q in range(6):t=(q-2.5)/2.5;feder(g,(s*(.12+.01*t),-.04+.045*t,-.33),(s*(.10+.06*abs(t)),t*.62,-1.),(s,0,0.15),.40-.05*abs(t),.050,['#59617c','#7683a3','#8f9ab5'][q%3])
        for q in range(4):t=(q-1.5)/1.5;feder(g,(s*(.135),-.04+.040*t,-.33),(s*.16,t*.5,-1.),(s,0,.15),.24,.046,'#a4aec6')
        ob(g.mesh('fluegel'),None,e)
        l=_e(T(s*.14,.03,.36),root);J['bein'+nm]=l;g=G();g.tube([(0,0,.04),(0,0,-.10)],[.105,.080],'cloth','#1c2442',16);g.tube([(0,0,-.08),(0,.015,-.20),(0,0,-.325)],[.030,.024,.030],'skin','#f0708a',12)
        [g.tube([(-.026,-.004+.0,-.13-.035*q),(.026,-.004,-.13-.035*q)],.027,'skin','#d95d78',8) for q in range(5)];g.box((0,-.050,-.349),(.180,.310,.022),'matte','#fff6ea',.010)
        for q in(-1,1):g.ell((q*.034,-.150,-.268),(.0135,.010,.0160),'eye','#0a0608',12);g.ell((q*.034-.004,-.159,-.262),.004,'glow','#fff',6);g.tube([(q*.028,-.085,-.255),(q*.044,-.070,-.190),(q*.062+(.03 if q*s>0 else 0),-.075,-.135-(.02 if q*s>0 else 0))],[.020,.027,.010],'cloth','#ff9cc4',12);g.tube([(q*.030,-.099,-.240),(q*.045,-.090,-.190),(q*.058,-.092,-.155)],[.007,.012,.004],'cloth','#ffe3ee',8)
        g.ell((0,-.182,-.290),(.014,.010,.010),'skin','#e0406e',10);ob(g.mesh('bein'),None,l);H=huelle([((0,-.095,-.305),(.084,.098,.048)),((0,.000,-.310),(.078,.100,.040)),((0,.020,-.285),(.070,.075,.040))],.010,6);nurmat(H,mat('cloth'));faerb(H,C('#ff86b6'));ob(H,None,l);fell(H,5200,lambda p:.017+0*p[:,0],lambda p:(p-np.array([0,-.04,-.32]))*np.array([1,.7,1.6]),lambda p,rg:(np.array(C('#ff9cc4'))*rg.uniform(.82,1.2,len(p))[:,None],(p[:,2]>-.335)&~((p[:,1]<-.135)&(np.abs(np.abs(p[:,0])-.034)<.017)&(p[:,2]>-.292))),l,.0015,5)
    # Hals und Kopf mit Gefieder
    h=_e(T(0,-.04,1.10),b);J['head']=h;H=huelle([((0,.01,.02),(.155,.155,.15)),((0,-.01,.20),(.150,.160,.145)),((0,-.10,.17),(.10,.09,.085))],.012,8);nurmat(H,mat('cloth'));faerb(H,C('#4b5673'));ob(H,None,h)
    EY=[np.array([s*.098,-.112,.225]) for s in(-1,1)]
    def cf(p,rg):
        n=len(p);u=rg.random(n)[:,None];c=np.array(C('#6f7d9e'))*(1-u*.4)+np.array(C('#93a0bd'))*u*.4;t=np.clip((.14-p[:,2])/.09,0,1)[:,None];w=.5+.5*np.sin(p[:,0]*22+p[:,2]*30+rg.normal(0,.5,n))[:,None];ir=np.array(C('#12a06a'))*w+np.array(C('#9a3fc0'))*(1-w);c=c*(1-t)+ir*t;k=p[:,2]>-.09
        for e in EY:k&=np.linalg.norm(p-e,axis=1)>.058
        k&=~((p[:,1]<-.150)&(np.abs(p[:,0])<.055)&(np.abs(p[:,2]-.165)<.05));return c*rg.uniform(.85,1.15,n)[:,None],k
    fell(H,42000,lambda p:.018+.024*np.clip((.14-p[:,2])/.1,0,1),lambda p:np.stack([p[:,0]*.5,np.ones(len(p))*.6,-np.ones(len(p))],1),cf,h,.0021,4)
    J['lid']=[]
    for i,s in enumerate((-1,1)):
        e=EY[i];g=G();g.ell(e,(.058,.060,.060),'cloth','#d9dfea',22);g.ell(e+np.array([s*.010,-.012,0]),(.053,.054,.054),'eye','#ff7a14',24);g.ell(e+np.array([s*.016,-.050,.0]),(.026,.018,.028),'eye','#050304',18);g.ell(e+np.array([s*.006,-.066,.016]),.0085,'glow','#fff',8);ob(g.mesh('tauge'),None,h)
        l=_e(T(*e),h);J['lid'].append((l,[float(v) for v in e],s));g=G();n1=22;vs=[];F=[]
        for a in range(9):
            for q in range(n1+1):th=a/8*math.pi*.5;ph=q/n1*math.tau;vs.append((s*.006+.071*math.sin(th)*math.cos(ph),-.008+.078*math.sin(th)*math.sin(ph),.073*math.cos(th)))
        for a in range(8):
            for q in range(n1):F.append((a*(n1+1)+q,a*(n1+1)+q+1,(a+1)*(n1+1)+q+1,(a+1)*(n1+1)+q))
        g.add(vs,F,'cloth','#58647f');ob(g.mesh('tlid'),None,l)
        br=_e(T(s*.082,-.165,.300),h);J['br'+'LR'[i]]=(br,s);g=G();[g.tube([(s*(-.052+.011*q),0,0),(s*(-.046+.012*q),-.016,.012+.004*math.sin(q)),(s*(-.034+.0125*q),-.018,.030)],[.009,.008,.002],'cloth','#20263c',6) for q in range(10)];ob(g.mesh('tbraue'),None,br)
    g=G();vs=[]
    for i in range(9):
        t=i/8;w=.040*(1-t)**.65+.003;hh=.034*(1-t)**.6+.003;c=Vector((0,-.165-.135*t,.172-.030*t*t));[vs.append(tuple(c+Vector((w*math.cos(a),0,hh*max(0,math.sin(a)) if math.sin(a)>0 else hh*.12*math.sin(a))))) for a in[q/18*math.tau for q in range(18)]]
    g.add(vs,[(i*18+j,i*18+(j+1)%18,(i+1)*18+(j+1)%18,(i+1)*18+j) for i in range(8) for j in range(18)],'shell','#4a4452');[g.ell((s*.022,-.178,.200),(.026,.034,.020),'matte','#fbf6ee',14) for s in(-1,1)];ob(g.mesh('oschn'),None,h)
    k=_e(T(0,-.150,.166),h);J['kiefer']=k;g=G();vs=[]
    for i in range(8):
        t=i/7;w=.034*(1-t)**.65+.002;c=Vector((0,-.130*t,-.004));[vs.append(tuple(c+Vector((w*math.cos(a),0,-.022*(1-t)**.6*max(0,-math.sin(a)) if math.sin(a)<0 else 0)))) for a in[q/16*math.tau for q in range(16)]]
    g.add(vs,[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(7) for j in range(16)],'shell','#3a3542');g.ell((0,-.045,.004),(.018,.050,.007),'skin','#e2506a',12);ob(g.mesh('uschn'),None,k);g=G();g.ell((0,-.135,.158),(.034,.030,.028),'skin','#7a1f30',14);ob(g.mesh('rachen'),None,h)
    if helm:
        g=G();g.ell((0,-.05,.18),(.36,.38,.36),'shell','#fff',44);ob(nurmat(g.mesh('hglas'),glasmat()),None,h);g=G();g.tube([(.265*math.cos(q/36*math.tau),-.03+.265*math.sin(q/36*math.tau),-.075) for q in range(36)],.040,'gold','#e8ecf4',12,closed=True);ob(g.mesh('hring'),None,h)
    else:
        g=G();g.lathe([(.205,.0),(.215,.008),(.200,.018),(.122,.022),(.125,.040),(.122,.11),(.10,.15),(.05,.17),(.004,.174)],'cloth','#1a1c28',40);g.lathe([(.126,.024),(.129,.030),(.128,.052),(.125,.056)],'cloth','#e02440',40);J['hut']=_e(T(0,.012,.312,-.07,.05),h);ob(g.mesh('melone'),None,J['hut'])
    return J
def gan(J,i,t,p,a,s=1.,schnabel=0.,lid=.35,wut=.6,fl=((.10,.05),(.10,.05)),kopf=(0,0,0),neig=0.,watschel=0.,hop=0.,sq=0.,bein=(0,0),bz=(0,0)):
    """fl = (heben zur Seite, nach vorn) für links/rechts"""
    w=t*7.;key(J['root'],i,T(p[0],p[1],p[2]+hop+.03*watschel*abs(math.sin(w)),0,0,a,(s*(1+.6*sq),s*(1+.6*sq),s*(1-sq))));key(J['body'],i,T(0,0,0,neig,.09*watschel*math.sin(w),.05*math.sin(t*1.9)));key(J['head'],i,T(0,-.04,1.10,kopf[0]+.05*watschel*math.cos(2*w)+.012*math.sin(t*3),kopf[1],kopf[2]))
    key(J['kiefer'],i,T(0,-.150,.166,1.15*schnabel));
    for q,(nm,sg) in enumerate((('L',-1),('R',1))):key(J['fl'+nm],i,T(sg*.29,-.02,.92,-fl[q][1],-sg*fl[q][0]));key(J['bein'+nm],i,T(sg*.14,.03,.36+bz[q],.5*watschel*math.sin(w)*sg+bein[q]))
    bl=max(0,1-abs((t+.7)%3.3-1.9)/.09);L=max(lid*.62,bl)
    for l,e,sg in J['lid']:key(l,i,T(*e,1.62*L-.35,-sg*.30*wut*(1-bl)))
    for q in'LR':b,sg=J['br'+q];key(b,i,T(sg*.082,-.165,.300-.022*wut-.016*(1-wut),0,sg*.50*wut))
# ---------- Fisch im Glas ----------
def fischglas(FT):
    """Goldfisch mit Krawatte im Kugelglas auf dem E-Scooter (Lenker nach -Y)"""
    from bauten3d import scooter
    root=_e();J={'root':root};ob(scooter('#e9edf5'),T(s=1.5),root);gl=_e(T(0,-.56,1.58),root);J['glas']=gl;R0=.40;pr=[(R0*math.sin(a),R0*(1-math.cos(a))) for a in[.30+q/22*(2.28-.30) for q in range(23)]];pr=[(.06,.044-.026)]+pr+[(pr[-1][0]+.02,pr[-1][1]+.015)]
    g=G();g.lathe(pr,'shell','#fff',56);ob(nurmat(g.mesh('kugel'),glasmat()),None,gl);g=G();g.tube([(pr[-1][0]*math.cos(q/40*math.tau),pr[-1][0]*math.sin(q/40*math.tau),pr[-1][1]) for q in range(40)],.014,'shell','#e8fbff',8,closed=True);ob(g.mesh('rand'),None,gl)
    g=G();w=[(r*.965,z+.008) for r,z in pr if z<.55];g.lathe(w+[(.002,w[-1][1])],'shell','#fff',56);ob(nurmat(g.mesh('was'),wassermat()),None,gl)
    g=G();rr=random.Random(2);[g.ell((.20*math.sqrt(rr.random())*math.cos(a:=rr.random()*6.28),.20*math.sqrt(rr.random())*math.sin(a),.045+rr.random()*.02),rr.uniform(.015,.03),'stone',['#ff8fb0','#fff0d8','#7fd8e8'][q%3],8) for q in range(70)];[g.tube([(.18*c,.10,.05),(.18*c+.02,.11,.17),(.18*c-.015,.10,.30)],[.012,.014,.003],'leaf','#3fae5a',6) for c in(-1,.9,-.75)];ob(g.mesh('kies'),None,gl)
    f=_e(T(0,0,.30),gl);J['fisch']=f;me=huelle([((0,.02,0),(.115,.155,.125)),((0,-.09,.01),(.098,.090,.095)),((0,.17,0),(.045,.075,.060))],.008,8);P=pkt(me);t=np.clip((P[:,2]+.10)/.16,0,1)[:,None];sch=(np.sin(P[:,1]*95)*np.sin(P[:,2]*95+P[:,0]*60)>.25)[:,None]*(P[:,1:2]>-.05);c=np.array(C('#ffd98a'))*(1-t)+np.array(C('#ff6a12'))*t;c=c*(1-.18*sch);nurmat(me,mat('shell'));faerb(me,c);ob(me,None,f)
    g=G()
    for s in(-1,1):
        g.ell((s*.082,-.115,.055),(.047,.047,.049),'eye','#ffffff',22);g.ell((s*.090,-.140,.055),(.026,.024,.028),'eye','#1a7fb5',18);g.ell((s*.092,-.154,.055),(.016,.013,.018),'eye','#040405',14);g.ell((s*.086,-.164,.066),.006,'glow','#fff',7)
        g.tube([(s*.088+.052*math.cos(q/24*math.tau),-.170+.012*abs(math.cos(q/24*math.tau)),.055+.050*math.sin(q/24*math.tau)) for q in range(24)],.0060,'shell','#16181f',7,closed=True);g.tube([(s*.140,-.160,.060),(s*.128,-.02,.065)],.005,'shell','#16181f',6);g.box((s*.085,-.150,.122),(.080,.022,.016),'cloth','#8a2f08',.005)
    g.tube([(-.036,-.172,.060),(0,-.180,.066),(.036,-.172,.060)],.006,'shell','#16181f',6);g.add([(0,-.13,.125),(0,.10,.125),(0,.13,.215),(0,-.02,.235)],[(0,1,2,3)],'leaf','#ff8a2a',False)
    g.add([(-.018,-.165,-.060),(.018,-.165,-.060),(.030,-.150,-.150),(0,-.150,-.180),(-.030,-.150,-.150)],[(0,1,2,3,4)],'cloth','#2447b8',False);g.ell((0,-.168,-.055),(.022,.014,.016),'cloth','#1c3690',10);ob(g.mesh('fkram'),None,f)
    m=_e(T(0,-.178,-.012),f);J['maul']=m;g=G();g.tube([(.026*math.cos(q/16*math.tau),0,.018*math.sin(q/16*math.tau)) for q in range(16)],.0105,'skin','#ff8f5a',8,closed=True);g.ell((0,.006,0),(.024,.008,.016),'skin','#5a1018',12);ob(g.mesh('fmaul'),None,m)
    s_=_e(T(0,.21,0),f);J['schwanz']=s_;g=G()
    for z in(-1,1):K=[(0,0,z*.01),(0,.10,z*.12),(.012*z,.22,z*.17),(.0,.17,z*.055),(0,.10,0)];g.add(K,[(0,1,2,3,4)],'leaf','#ff7a20',False)
    ob(g.mesh('fschw'),None,s_)
    for s,nm in((-1,'L'),(1,'R')):e=_e(T(s*.100,-.02,-.035),f);J['fin'+nm]=e;g=G();g.add([(0,-.02,0),(0,.03,.0),(s*.085,.05,-.030),(s*.105,.01,-.02),(s*.080,-.03,-.008)],[(0,1,2,3,4)],'leaf','#ff8a2a',False);ob(g.mesh('flosse'),None,e)
    k=_e(T(.0,-.74,1.36),root);J['koffer']=k;g=G();g.box((0,0,0),(.52,.13,.36),'cloth','#7a3f1c',.035);g.box((0,-.068,.03),(.53,.012,.022),'gold','#ffc64a',.004);[g.box((s*.17,-.074,.03),(.05,.02,.05),'gold','#ffc64a',.008) for s in(-1,1)];g.tube([(-.09,0,.18),(-.08,0,.245),(.08,0,.245),(.09,0,.18)],.016,'cloth','#54290f',8);ob(g.mesh('koffer'),T(0,0,-.30),k);ob(text('FINANZAMT',FT,.085,.004,.44,'#ffe9b8'),T(0,-.072,-.40,math.pi/2),k);return J
def fan(J,i,t,p,a,s=1.,maul=0.,blick=0.,neig=0.):
    key(J['root'],i,T(p[0],p[1],p[2],0,0,a,s));key(J['glas'],i,T(0,-.56,1.58,neig,.03*math.sin(t*2.7)));key(J['fisch'],i,T(.012*math.sin(t*2.1),.0,.30+.014*math.sin(t*3.),.05*math.sin(t*2.3),.05*math.sin(t*1.7),blick+.10*math.sin(t*1.9)));key(J['schwanz'],i,T(0,.21,0,0,0,.55*math.sin(t*8)));q=maul;key(J['maul'],i,T(0,-.178,-.012,s=(1-.25*q,1,.35+1.35*q)))
    for sg,nm in((-1,'L'),(1,'R')):key(J['fin'+nm],i,T(sg*.100,-.02,-.035,0,sg*(.3+.45*math.sin(t*7)),0))
    key(J['koffer'],i,T(.0,-.74,1.36,0,.09*math.sin(t*4.3)+neig))
# ---------- Kartoffel, Pommes, Papa Frita ----------
def augen(g,s_,y,z,r,ir='#6b3a14',vor=.0):
    for s in(-1,1):g.ell((s*s_,y,z),(r,r*.72,r*1.10),'eye','#ffffff',24);g.ell((s*(s_-r*.12),y-r*.50,z-r*.02),(r*.56,r*.30,r*.62),'eye',ir,20);g.ell((s*(s_-r*.14),y-r*.68,z-r*.02),(r*.34,r*.18,r*.38),'eye','#050304',16);g.ell((s*(s_-r*.14)-r*.16,y-r*.86,z+r*.22),(r*.13,r*.05,r*.13),'glow','#fff',8)
def kartoffel():
    """Knolle, Ø ~.36; Blick nach -Y; Gelenke root, maul"""
    root=_e();J={'root':root};me=huelle([((0,0,0),(.150,.135,.190)),((.035,0,-.07),(.140,.130,.120)),((-.03,.01,.08),(.120,.115,.110))],.010,10);P=pkt(me);c=np.tile(C('#c9964f'),(len(P),1));rr=np.random.default_rng(3)
    for _ in range(16):d=rr.normal(0,1,3);d/=np.linalg.norm(d);q=P[(P@d).argmax()];k=np.exp(-(np.linalg.norm(P-q,axis=1)/.022)**2)[:,None];c=c*(1-.55*k)
    def f(m,n,b,o,Q):q=n.noise(Q,9.,6);co=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];n.set(b,'Base Color',n.mix(n.ss(q,.35,.72),n.mix(1.,co,(.72,.62,.52),'MULTIPLY'),co));n.set(b,'Roughness',.62);n.set(b,'Subsurface Weight',.12);n.set(b,'Subsurface Radius',(.04,.02,.01));n.set(b,'Normal',n.bump(n.noise(Q,38.,5),.35,.006))
    nurmat(me,eigen('knolle',f));faerb(me,c);ob(me,None,root);g=G();[g.ell((q*.058,-.118,.055),(.050,.036,.055),'eye','#ffffff',24) for q in(-1,1)];J['pup']=[]
    for q in(-1,1):e=_e(T(),root);h=G();h.ell((q*.052,-.143,.054),(.028,.015,.031),'eye','#6b3a14',20);h.ell((q*.051,-.152,.054),(.017,.009,.019),'eye','#050304',16);h.ell((q*.051-.008,-.161,.065),(.0065,.0025,.0065),'glow','#fff',8);ob(h.mesh('pup'),None,e);J['pup'].append(e)
    [g.tube([(s*.02,-.142,.128),(s*.058,-.146,.140),(s*.10,-.128,.122)],[.006,.009,.004],'cloth','#5a3510',7) for s in(-1,1)];ob(g.mesh('kauge'),None,root)
    m=_e(T(0,-.134,-.045),root);J['maul']=m;g=G();g.ell((0,0,0),(.036,.012,.024),'skin','#5a1420',16);g.ell((0,-.006,-.010),(.020,.009,.010),'skin','#ee6f7f',12);g.tube([(.037*math.cos(q/18*math.tau),-.004,.025*math.sin(q/18*math.tau)) for q in range(18)],.005,'skin','#8a5a2a',6,closed=True);ob(g.mesh('kmaul'),None,m)
    g=G();[g.tube([(.02*q,0,.18),(.02*q+.02*q,.0,.225),(.05*q,-.01,.25)],[.007,.008,.002],'leaf','#7ac04a',6) for q in(-1,.2,1)];ob(g.mesh('keim'),None,root);return J
def kblick(K,i,dx=0.,dz=0.):
    for e in K['pup']:key(e,i,T(.017*dx,.004*(dx*dx+dz*dz),.017*dz))
def pomm(L=.62,W=.075,seed=1,g=None):
    rr=random.Random(seed);own=g is None;g=g or G();b=rr.uniform(-.09,.09);tw=rr.uniform(-.25,.25);vs=[];co=[];F=[];n=10;m=12
    for i in range(n+1):
        t=i/n;z=(t-.5)*L;e=1. if 0<i<n else .72;c=(b*L*math.sin(t*math.pi),0);k=.78+.22*min(1,min(t,1-t)*7)
        for j in range(m):a=j/m*math.tau+math.pi/12;q=max(abs(math.cos(a)),abs(math.sin(a)))**.82;x,y=W/2*e*math.cos(a)/q,W/2*e*math.sin(a)/q;r=tw*t;vs.append((c[0]+x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r),z));co.append((k,k*.94,k*.86))
    for i in range(n):F+=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for j in range(m)]
    F+=[tuple(range(m))[::-1],tuple(n*m+j for j in range(m))];g.add(vs,F,'skin',co)
    return nurmat(g.mesh('pomm'),pommesmat()) if own else g
def tuete(FT,n=26,seed=1):
    """rote Pommestüte mit Pommes, Höhe ~.75"""
    o=_e();g=G();vs=[];m=28
    for z,r,h in((0,.17,0),(.42,.25,.0)):vs+=[(r*math.cos(q/m*math.tau),.62*r*math.sin(q/m*math.tau),z+(.10*max(0,math.sin(q/m*math.tau)) if z else 0)-(.06*max(0,-math.sin(q/m*math.tau)) if z else 0)) for q in range(m)]
    g.add(vs,[(q,(q+1)%m,m+(q+1)%m,m+q) for q in range(m)]+[tuple(range(m))[::-1]],'cloth',[C('#e3202f') if (q%4)<2 else C('#fffaf0') for _ in(0,1) for q in range(m)]);ob(g.mesh('tuete'),None,o);rr=random.Random(seed)
    for k in range(n):a=rr.random()*6.28;r=.17*math.sqrt(rr.random());ob(pomm(.50,.058,seed*50+k),T(r*math.cos(a),.6*r*math.sin(a),.42+rr.uniform(-.03,.10),rr.uniform(-.12,.12)-.25*r*math.sin(a),.9*r*math.cos(a)+rr.uniform(-.05,.05),rr.random()*3),o)
    return o
def papafrita():
    """Riesen-Pommes mit Gesicht, Sonnenbrille, Armen und Beinen; Höhe 2,6 (skalieren)"""
    root=_e();J={'root':root};b=_e(T(0,0,.62),root);J['body']=b;g=G();W=.62;D=.50;L=1.95;vs=[];co=[];F=[];n=40;m=40
    for i in range(n+1):
        t=i/n;z=t*L;e=1-.30*max(0,1-t/.05)**2-.30*max(0,(t-.95)/.05)**2;k=.74+.26*min(1,min(t,1-t)*6)
        for j in range(m):a=j/m*math.tau;ca,sa=math.cos(a),math.sin(a);q=(abs(ca)**5+abs(sa)**5)**.2;w=1+.02*noise.noise(Vector((ca*1.4,sa*1.4,z*2.2)));vs.append((W/2*e*w*ca/q+.05*math.sin(t*math.pi),D/2*e*w*sa/q,z));co.append((k,k*.94,k*.85))
    for i in range(n):F+=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for j in range(m)]
    F+=[tuple(range(m))[::-1],tuple(n*m+j for j in range(m))];g.add(vs,F,'skin',co);k_=ob(nurmat(g.mesh('papa'),pommesmat()),None,b)
    g=G();x0=.045;[g.ell((x0+s*.145,-.262,1.42),(.118,.030,.092),'eye','#0b0c12',28) for s in(-1,1)]
    for s in(-1,1):g.tube([(x0+s*.145+.122*math.cos(q/28*math.tau),-.270,1.42+.096*math.sin(q/28*math.tau)) for q in range(28)],.014,'gold','#ffc64a',9,closed=True);g.tube([(x0+s*.262,-.262,1.44),(x0+s*.315,-.18,1.45),(x0+s*.318,.02,1.44)],.012,'gold','#ffc64a',7);g.tube([(x0+s*(.03),-.262,1.585),(x0+s*.13,-.272,1.625),(x0+s*.25,-.262,1.585)],[.016,.028,.008],'cloth','#8a4a10',9)
    g.tube([(x0-.03,-.268,1.44),(x0,-.282,1.45),(x0+.03,-.268,1.44)],.012,'gold','#ffc64a',7);ob(g.mesh('pbrille'),None,b)
    e=_e(T(x0,-.250,1.14),b);J['maul']=e;g=G();g.ell((0,0,0),(.165,.030,.105),'skin','#4a0f18',30);g.ell((0,-.014,-.050),(.090,.022,.045),'skin','#f06a7a',18);g.box((0,-.020,.068),(.200,.022,.040),'eye','#ffffff',.010);g.tube([(.168*math.cos(q/30*math.tau),-.010,.108*math.sin(q/30*math.tau)) for q in range(30)],.016,'skin','#d98a2a',8,closed=True);ob(g.mesh('pmaul'),None,e)
    for s,nm in((-1,'L'),(1,'R')):
        a=_e(T(x0+s*.30,0,.98),b);J['arm'+nm]=a;g=G();g.tube([(0,0,0),(s*.16,0,-.20)],[.050,.044],'skin','#e6a23a',12);ob(g.mesh('parm'),None,a);u=_e(T(s*.16,0,-.20),a);J['ua'+nm]=u;g=G();g.ell((0,0,0),.046,'skin','#e6a23a',12);g.tube([(0,0,0),(s*.04,-.02,-.30)],[.044,.040],'skin','#e6a23a',12);g.tube([(s*.04,-.02,-.29),(s*.042,-.02,-.34)],.062,'cloth','#ffffff',14);g.ell((s*.045,-.022,-.41),(.075,.060,.080),'cloth','#ffffff',18);[g.tube([(s*(.045)+(q-1.)*.045,-.025,-.45),(s*.045+(q-1.)*.058,-.030,-.53)],[.032,.026],'cloth','#ffffff',10) for q in range(3)];g.tube([(s*.0,-.05,-.40),(-s*.045,-.085,-.44)],[.030,.024],'cloth','#ffffff',10);ob(g.mesh('phand'),None,u)
        l=_e(T(x0+s*.15,0,.66),root);J['bein'+nm]=l;g=G();g.tube([(0,0,.05),(0,0,-.30)],[.056,.050],'skin','#e6a23a',12);ob(g.mesh('pbein'),None,l);u=_e(T(0,0,-.30),l);J['ub'+nm]=u;g=G();g.ell((0,0,0),.051,'skin','#e6a23a',12);g.tube([(0,0,0),(0,0,-.26)],[.050,.044],'skin','#e6a23a',12);g.ell((0,-.07,-.305),(.090,.165,.075),'cloth','#e3202f',22);g.box((0,-.07,-.348),(.175,.33,.035),'matte','#ffffff',.015);[g.tube([(-.045,-.11-.035*q,-.245-.010*q),(.045,-.11-.035*q,-.245-.010*q)],.009,'cloth','#ffffff',6) for q in range(3)];ob(g.mesh('pschuh'),None,u)
    return J
def pan(J,i,p,a,s=1.,maul=.6,kipp=0.,neig=0.,armL=(0,0),armR=(0,0),beinL=(0,0),beinR=(0,0),hop=0.,sq=0.):
    """arm = (seitlich heben, Ellbogen), bein = (vor, Knie)"""
    key(J['root'],i,T(p[0],p[1],p[2]+hop,0,0,a,s));key(J['body'],i,T(0,0,.62-.10*sq,neig,kipp,0,(1+.12*sq,1+.12*sq,1-.14*sq)));key(J['maul'],i,T(.045,-.250,1.14,s=(1.08-.2*maul,1,.22+.95*maul)))
    for sg,nm,A,B in((-1,'L',armL,beinL),(1,'R',armR,beinR)):key(J['arm'+nm],i,T(.045+sg*.30,0,.98,0,-sg*A[0]));key(J['ua'+nm],i,T(sg*.16,0,-.20,0,-sg*A[1]));key(J['bein'+nm],i,T(.045+sg*.15,0,.66,-B[0]));key(J['ub'+nm],i,T(0,0,-.30,B[1]))
def talermat():return mat('gold')
def taler(r=.16):
    """Muschel-Taler: Goldmünze mit Muschel-Prägung"""
    g=G();g.lathe([(.001,-.022),(r*.98,-.022),(r,-.014),(r,.014),(r*.98,.022),(r*.86,.022),(r*.82,.012),(.001,.012)],'gold','#ffbf3a',40)
    for s in(1,-1):[g.tube([(0,-r*.42,s*.014),(r*.50*math.sin((q-3)*.36),-r*.42+r*.95*math.cos((q-3)*.36),s*.016)],[r*.03,r*.085],'gold','#ffe28a',8) for q in range(7)]
    return g.mesh('taler')

def huettenmesh(seed,farbe):
    """ganze Hütte als ein Netz (für den Hintergrund)"""
    h=Huette(T(),seed,farbe,fein=False);bpy.context.view_layer.update();L=[]
    def f(o):[f(c) for c in o.children];o.type=='MESH' and L.append(o)
    f(h.root);[(o.data.transform(o.matrix_world),) for o in L];[(setattr(o,'parent',None),setattr(o,'matrix_world',Matrix())) for o in L]
    for o in bpy.context.selected_objects:o.select_set(False)
    [o.select_set(True) for o in L];bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();me=L[0].data;bpy.data.objects.remove(L[0]);return me
def innenraum(FT,tuerfarbe='#12a594'):
    """Zimmer in der Kokosnuss: weißes Fruchtfleisch, Türöffnung nach -Y (Wand bei y=-3,1); Boden z=0"""
    g=G();n,m=40,96;vs=[];F=[];A,B,Cc=3.35,2.75,1.55
    for i in range(n+1):
        p=math.pi*i/n
        for j in range(m):a=j/m*math.tau;vs.append((A*math.sin(p)*math.cos(a),A*math.sin(p)*math.sin(a),Cc-B*math.cos(p)))
    for i in range(n):
        for j in range(m):
            k=(j+1)%m;q=(i*m+j,(i+1)*m+j,(i+1)*m+k,i*m+k);c=np.mean([vs[v] for v in q],0)
            if not(abs(c[0])<TB+.09 and c[1]<0 and c[2]<TH+TB+.06):F.append(q)
    g.add(vs,F,'matte','#fff1d9');ob(g.mesh('fleisch'));g=G()
    for q in range(-12,13):x=q*.27;l=math.sqrt(max(.1,3.2**2-x*x));g.box((x,0,-.03),(.262,2*l,.06),'wood',V('#c08a52',.10),.008)
    A_,B_=bogen(TB+.22,TH),bogen(TB,TH);k=len(A_)
    for y0,y1 in((-2.92,-3.45),):
        vs=[(x,y0,z) for x,z in A_]+[(x,y0,z) for x,z in B_]+[(x,y1,z) for x,z in A_]+[(x,y1,z) for x,z in B_]
        for q in range(k-1):g.add([vs[w] for w in(q,q+1,k+q+1,k+q,3*k+q,3*k+q+1,2*k+q,2*k+q+1)],[(3,2,1,0),(4,5,2,3),(0,1,7,6)],'wood',V('#e9c793',.06),False)
    g.tube([(x,-2.90,z) for x,z in bogen(TB+.21,TH)],.045,'wood','#d8ab6c',9)
    for sg in(-1,1):   # Bilderrahmen, Regal, Lampe
        c=(sg*1.75,-2.42,1.95);w=.62;M=T(*c,0,0,sg*.62);g.M=M;g.box((0,0,0),(.62,.06,.78),'gold','#ffc64a',.02);g.box((0,.035,0),(.50,.02,.66),'matte','#bfe8f2',.01);g.ell((0,.05,-.06),(.15,.03,.20),'skin','#c9964f',18);[g.ell((q*.055,.082,.02),.032,'eye','#ffffff',12) for q in(-1,1)];[g.ell((q*.055,.110,.02),.013,'eye','#050304',10) for q in(-1,1)];g.M=Matrix()
    g.lathe([(1.25,.012),(1.22,.030),(.01,.034)],'cloth','#ff8f7a',60);g.lathe([(.85,.036),(.84,.040),(.01,.042)],'cloth','#fff0d8',60);g.lathe([(.45,.043),(.44,.046),(.01,.048)],'cloth','#12a594',60)
    ob(g.mesh('zimmer'))
def feder_einzeln(c='#8f9ab5'):g=G();feder(g,(0,0,0),(0,1,0),(0,0,1),.34,.055,c,bieg=.35);g.tube([(0,-.07,0),(0,.30,-.02)],[.006,.002],'shell','#fff',5);return g.mesh('einzelfeder')
def wurfteile(L,f0,n,FPS,z0=1.03):
    """L=[(objekt,t0,start,geschw,drehung)]: fliegt ballistisch, bleibt am Boden liegen"""
    for o,t0,p,v,w in L:
        p,v=Vector(p),Vector(v);tl=(v.z+math.sqrt(max(0,v.z**2+2*9.*(p.z-z0))))/9.
        for i in range(-1,n+1):
            t=i/FPS-t0
            if t<0:
                if i<0 or t>-.09:key(o,i,T(0,0,-60,s=.001))
                continue
            u=min(t,tl);q=p+v*u+Vector((0,0,-4.5*u*u));k=max(0,1-t/tl) if tl>0 else 0;key(o,i,T(q.x,q.y,q.z,w[0]*u+(math.pi/2-w[0]*tl)*min(1,t/tl)**3,w[1]*u*k,w[2]*u))
            if t>tl+.05:break
