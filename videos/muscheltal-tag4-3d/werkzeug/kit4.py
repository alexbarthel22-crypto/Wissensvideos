"""Neue Bauteile Tag 4: Riesen-Döner mit Feuerschweif, Salatregen, Rauch"""
from lib import *;import lib;from lib import _e;from figuren3d import V,text
def _nz(p,s=1.,o=0.):return noise.noise(Vector((p[0]*s+o,p[1]*s,p[2]*s)))
def doener_riesig(FT=None,W=5.6,H=3.9):
    """Fladenbrot-Tasche, prall gefüllt, unten Papier mit Schleife. Breite W, Öffnung oben bei z=0, unten z=-H, Front -Y"""
    r=random.Random(12);o=_e();g=G();nu,nv=110,72;D=1.05
    def unten(s):return -H*max(.0,1-abs(s)**2.6)**.62
    def flaeche(dicke,zl,zr,v0=-1.,v1=1.):
        vs=[]
        for i in range(nu+1):
            s=-1+2*i/nu;x=W/2*s*.985;zb=unten(s)+dicke;d=(D-dicke)*(1-abs(s)**5)**.5
            for j in range(nv+1):
                v=v0+(v1-v0)*j/nv;a=v*math.pi/2;top=(zl if v<0 else zr)+.10*math.sin(s*5+v)*(1-abs(s))-.55*abs(s)**3
                z=top+(zb-top)*math.cos(a)**.55 if zb<top else top;y=d*math.sin(a)*(1-.22*math.cos(a)**4);vs.append((x,y,z))
        return vs
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    A=flaeche(0.,-.12,.42);B=flaeche(.20,-.10,.44);co=[];VA=[]
    for p in A:
        n1=_nz(p,1.7);n2=_nz(p,6.,3);n3=_nz(p,.8,9);k=sm(-.15,.45,n1+.5*n2);c=lerp(hx('#f0b866'),hx('#b9672a'),k);c=lerp(c,hx('#74350f'),.75*sm(.22,.5,n3+.35*n2));b=.05*n1+.022*n2;VA.append((p[0],p[1]+(-b if p[1]<0 else b),p[2]));co.append(c)
    g.add(VA,F,'skin',co);g.add(B,[f[::-1] for f in F],'skin',[lerp(hx('#fff0cf'),hx('#f3d299'),sm(-.2,.4,_nz(p,3))) for p in B])
    for j in(0,nv):   # wulstiger Brotrand
        P=[Vector(A[i*(nv+1)+j]).lerp(Vector(B[i*(nv+1)+j]),.5) for i in range(nu+1)];g.tube([p+Vector((0,0,.02*_nz(p,4))) for p in P],[.125+.02*_nz(p,3) for p in P],'skin','#d9984a',12)
    for _ in range(330):   # Sesam und schwarze Körner
        i,j=r.randrange(4,nu-4),r.randrange(2,nv-2);p=Vector(VA[i*(nv+1)+j]);q=Vector((0,-1 if p.y<0 else 1,-.2));g.ell(p+q*.02,(.045,.022,.030),'shell',r.choice(['#fff3d2','#fbe3ae','#fff3d2','#2a1d14']),7,(r.random()*3,r.random()*3,r.random()*3))
    ob(g.mesh('brot'),None,o)
    f=G();rand=lambda s:(-.55*abs(s)**3)
    def streif(P,w,mt,c,wn=None):
        vs=[];n=len(P);t0=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
        for i,p in enumerate(P):
            t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();sd=t.cross(t0).normalized();no=t.cross(sd)
            for a,b in((-1,.0),(-.4,.035),(.4,.035),(1,.0)):vs.append(p+sd*a*w*(1-.5*abs(2*i/(n-1)-1)**3)+no*b)
        cols=[tuple(q*(1+.45*_nz(p,5)) for q in C(c)) for p in vs];f.add(vs,[(i*4+k,(i+1)*4+k,(i+1)*4+k+1,i*4+k+1) for i in range(n-1) for k in range(3)],mt,cols)
    for k in range(620):   # Fleischstreifen
        s=r.uniform(-.88,.88);x=W/2*s;y=r.uniform(-.68,.72);h=.62*(1-s*s)**.6*(1-.5*abs(y));c=Vector((x,y,rand(s)-.10+h*r.uniform(.3,1.45)));L=r.uniform(.22,.50);a=r.random()*6.28;d=Vector((math.cos(a),math.sin(a)*.8,r.uniform(-.35,.35)));wv=r.uniform(.03,.11);ph=r.random()*6
        streif([c+d*L*(q/6-.5)*2+Vector((0,0,wv*math.sin(q*1.9+ph)-.10*(q/6-.5)**2*4)) for q in range(7)],r.uniform(.06,.115),'shell',r.choice(['#8f4a20','#a85c2a','#7a3a17','#bd7436','#6a2f12','#c98444']))
    for k in range(120):   # Salat: gekräuselte Blätter, quellen vorn über den Rand
        s=r.uniform(-.92,.92);x=W/2*s;v=r.random()<.62;y=(-.93 if v else r.uniform(-.5,.9));b=rand(s)+(-.02 if v else .30*(1-s*s));w=r.uniform(.22,.42);c=r.choice(['#7cc23a','#a4d84e','#5da62c','#c4e67a','#8fcf45']);vs=[];m=9;h_=r.uniform(.28,.55)
        for i in range(m+1):
            for q in range(4):u=i/m-.5;e=q/3;vs.append((x+u*w*2,y-(.34*e if v else .1*e)+.07*math.sin(i*2.3+k)*e,b-.15+h_*e*(1. if not v else .75-.55*e)+.08*math.sin(i*2.9+k*1.3)*e))
        f.add(vs,[(i*4+q,(i+1)*4+q,(i+1)*4+q+1,i*4+q+1) for i in range(m) for q in range(3)],'leaf',[lerp(C(c),(.85,.95,.55),.45*(1-(i%4)/3)) for i in range(len(vs))])
    def scheibe(c,rot,R_,cols):
        M=Euler(rot).to_matrix();n=30;vs=[];cs=[]
        for rr,cc in((0,cols[0]),(.35,cols[0]),(.62,cols[1]),(.88,cols[1]),(1.,cols[2])):
            for j in range(n):a=j/n*math.tau;vs.append(Vector(c)+M@Vector((rr*R_*math.cos(a),rr*R_*math.sin(a),.035*(1-rr**6))));cs.append(lerp(C(cc),C(cols[0]),.6 if .3<rr<.7 and j%5==0 else 0))
        k=len(vs);vs+=[Vector(v)-M@Vector((0,0,.07)) for v in vs];cs+=cs;F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)];F+=[tuple(q+k for q in f_)[::-1] for f_ in F]+[(4*n+j,4*n+(j+1)%n,4*n+(j+1)%n+k,4*n+j+k) for j in range(n)];f.add(vs,F,'shell',cs)
    for x,y,z,R_,rx,ry in((-1.75,-.80,.10,.52,1.15,.25),(-.55,-.88,.30,.56,1.2,-.12),(.75,-.86,.26,.55,1.22,.18),(1.85,-.78,.02,.48,1.1,-.35),(-1.2,.15,.62,.42,.5,.4)):scheibe((x,y,z),(rx,ry,x),R_,('#ff8a5c','#e8311f','#c41712'))
    for x,y,z,rx in((-2.15,-.72,-.02,1.1),(.1,-.92,.18,1.3),(1.3,-.88,.42,1.05),(-1.2,-.86,.45,1.25)):scheibe((x,y,z),(rx,.2,x*2),.34,('#eef6c4','#cfe89a','#3f8a34'))
    for k in range(34):   # Zwiebelringe
        s=r.uniform(-.8,.8);R_=r.uniform(.17,.34);M=Euler((r.uniform(.3,1.5),r.uniform(-.6,.6),r.random()*6)).to_matrix();c=Vector((W/2*s,r.uniform(-.95,.6),rand(s)+r.uniform(.15,.62)*(1-s*s*.6)));a0,a1=r.random()*6,r.uniform(3.4,6.2);n=20;f.tube([c+M@Vector((R_*math.cos(a0+a1*q/n),R_*math.sin(a0+a1*q/n),0)) for q in range(n+1)],.032,'shell',r.choice(['#d9a3d6','#b65fae','#f7e6f4']),8)
    for y0,ph,c in((-.72,0,'#fffaf0'),(-.35,2.1,'#fffaf0'),(-.95,1.,'#d8321c')):   # Soße in Schlangenlinien + Tropfen
        P=[Vector((W/2*s,y0+.16*math.sin(s*17+ph),rand(s)+(.64*(1-s*s)**.6 if y0>-.9 else .10)+.07*math.sin(s*23+ph))) for s in[-.8+1.6*q/110 for q in range(111)]];f.tube(P,[.060+.018*math.sin(q*.7) for q in range(111)],'shell',c,10)
        for k in range(5):s=-.66+k*.33+ph*.03;x=W/2*s;L=r.uniform(.35,.85);y=-D*(1-abs(s)**5)**.5-.05;P=[Vector((x+.03*math.sin(q),y-.03*q*(q<3)-.05,rand(s)-.05-L*q/8)) for q in range(9)];y0<-.6 and f.tube(P,[.05,.055,.055,.05,.048,.05,.065,.085,.05],'shell',c,10)
    ob(f.mesh('fuellung'),None,o)
    h=G();vs=[];cs=[];n2=40;WP=flaeche(-.045,-2.35,-2.1)   # Papier mit rot-weißen Streifen
    for i in range(nu+1):
        s=-1+2*i/nu
        for j in range(nv+1):x,y,z=WP[i*(nv+1)+j];z=min(z,-2.30+.10*math.sin(i*.9)*(j in(0,nv)) if j<nv/2 else -2.05);w=.03*_nz((x,y,z),2.4);vs.append((x*1.012,y*(1.02+w),z));cs.append(C('#d8212f') if int((x*.75+z*.55+40)/.36)%2 else C('#fffaf0'))
    F2=[q for q in F if min(vs[a][2] for a in q)<-2.22 and max(abs(vs[a][0]) for a in q)<W/2*.99];h.add(vs,F2,'cloth',cs);P=[]
    for q in range(60):a=q/60*math.tau;s=math.cos(a);x=W/2*.80*s;P.append((x*.985,(D+.02)*math.sin(a)*(1-.35*abs(s)**4),-2.62))
    vs=[];[vs.extend([(x,y,z-.16),(x,y*1.03,z),(x,y,z+.16)]) for x,y,z in P];h.add(vs,[(q*3+k,((q+1)%60)*3+k,((q+1)%60)*3+k+1,q*3+k+1) for q in range(60) for k in(0,1)],'gold','#ffcf4a')
    y=-D-.05
    for sg in(-1,1):   # große goldene Schleife
        for (w,hh,t_) in((.95,.52,.0),(.60,.32,-.08)):
            vs=[];m=22
            for q in range(m+1):a=q/m*math.tau;rx=(1-math.cos(a))/2;p=(sg*w*rx,y+t_-.16*math.sin(rx*3.1),-2.62+hh*math.sin(a)*(.35+.65*rx)*.8);vs+=[(p[0],p[1]-.16*(.4+rx),p[2]),(p[0],p[1]+.16*(.4+rx),p[2])]
            h.add(vs,[(q*2,q*2+2,q*2+3,q*2+1) for q in range(m)],'gold','#ffd35a')
        vs=[];[vs.extend([(sg*(.1+.55*u)-.14,y-.05*math.sin(u*6),-2.67-1.05*u),(sg*(.1+.55*u)+.14,y-.05*math.sin(u*6),-2.67-1.05*u-(.14 if u==1 else 0))]) for u in[q/10 for q in range(11)]];h.add(vs,[(q*2,q*2+2,q*2+3,q*2+1) for q in range(10)],'gold','#ffd35a')
    h.ell((0,y-.10,-2.62),(.20,.16,.20),'gold','#ffd35a',18);ob(h.mesh('papier'),None,o);return o
def _flamme(nm,c1,c2,st):
    m,n,b,o=newmat(nm);P=n.n('ShaderNodeTexCoord').outputs['Object'];x=n.n('ShaderNodeSeparateXYZ',i={0:P}).outputs;lw=n.n('ShaderNodeLayerWeight',i={0:.35}).outputs[1];tm=n.n('ShaderNodeValue');w=tm.outputs[0];mp=n.n('ShaderNodeMapping',i={'Vector':P,'Scale':(1.6,1.6,.55)});so=n.n('ShaderNodeCombineXYZ',i={0:0.,1:0.,2:n.math('MULTIPLY',w,-3.2)}).outputs[0];n.set(mp,'Location',so);q=n.noise(mp.outputs[0],1.5,4)
    u=n.ss(x[2],0.,4.6);a=n.math('MULTIPLY',n.ss(n.math('ADD',q,n.math('MULTIPLY',u,-.42)),.18,.52),n.ss(lw,.92,.25));a=n.math('MULTIPLY',a,n.math('MULTIPLY',n.ss(u,1.,.72),n.ss(x[2],-.6,1.3)))
    n.set(b,'Base Color',(0,0,0,1));n.set(b,'Emission Color',n.mix(u,c1,c2));n.set(b,'Emission Strength',st);n.set(b,'Alpha',a);n.set(b,'Specular IOR Level',0.);return m,tm
def schweif(par,FPS,n_,tau):
    """Feuerschweif am Döner (zeigt nach +Z des Elternteils)"""
    A=[]
    for k,(r0,L,c1,c2,st) in enumerate(((2.15,7.5,(1.,.30,.02),(1.,.05,.0),1.5),(1.55,5.6,(1.,.62,.12),(1.,.16,.01),2.0),(2.75,6.4,(1.,.14,.01),(.6,.02,.0),1.1))):
        m,tm=_flamme('flamme%d'%k,c1,c2,st)
        for i in(-1,n_):tm.outputs[0].default_value=tau(i);tm.outputs[0].keyframe_insert('default_value',frame=i)
        g=G();nn=40;vs=[]
        for i in range(31):
            u=i/30
            for j in range(nn):a=j/nn*math.tau;w=1+.16*math.sin(a*3+u*7+k)+.10*math.sin(a*5-u*9);R_=r0*(1-u)**.75*(1+.25*math.sin(u*3.14))*w;vs.append((R_*1.18*math.cos(a),R_*.72*math.sin(a),-1.2+u*L))
        me=bpy.data.meshes.new('fl');me.from_pydata(vs,[],[(i*nn+j,(i+1)*nn+j,(i+1)*nn+(j+1)%nn,i*nn+(j+1)%nn) for i in range(30) for j in range(nn)]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);o=ob(me,None,par);o.visible_shadow=False;A.append(o)
    return A
def salatregen(P0,n=90,T0=0.,seed=3,v=(5.,9.),boden=1.03):
    """Salat, Tomate, Zwiebel und Fleisch fliegen beim Einschlag weg und bleiben liegen. Rückgabe: fn(i,tau)"""
    r=random.Random(seed);M=[]
    for c,kind in(('#e8311f','t'),('#ff6a45','t'),('#7cc23a','s'),('#a4d84e','s'),('#8f4a20','f'),('#b56a30','f'),('#d9a3d6','z')):
        g=G()
        if kind=='t':g.lathe([(.02,-.03),(.26,-.03),(.28,0),(.26,.03),(.02,.03)],'shell',c,20)
        if kind=='z':g.tube([(.2*math.cos(q/16*math.tau),.2*math.sin(q/16*math.tau),0) for q in range(16)],.028,'shell',c,7,closed=True)
        if kind in'sf':vs=[];[vs.extend([(-.3+.6*i/8,-.13+.03*math.sin(i*2),.06*math.sin(i*1.7)),(-.3+.6*i/8,.13+.04*math.sin(i*2.6),.07*math.cos(i*1.9))]) for i in range(9)];g.add(vs,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(8)],'leaf' if kind=='s' else 'shell',c)
        M.append(g.mesh('stk'))
    D=[]
    for k in range(n):
        a=r.random()*6.283;h=r.uniform(2.2,6.);w=Vector((math.cos(a)*h,math.sin(a)*h,r.uniform(*v)));D.append((ob(M[k%7]),Vector(P0)+Vector((r.uniform(-2,2),r.uniform(-.8,.8),r.uniform(-.3,.6))),w,r.uniform(3,14),Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(),r.uniform(.8,1.7)))
    def fn(i,t):
        t=t-T0
        for o,p,w,sp,ax,s in D:
            if t<0:key(o,i,T(0,0,-50));continue
            g_=9.;tl=(w.z+math.sqrt(w.z*w.z+2*g_*max(.01,p.z-boden)))/g_;u=min(t,tl);q=p+Vector((w.x*u,w.y*u,w.z*u-.5*g_*u*u));q.z=max(q.z,boden+.03);fl=u>=tl
            key(o,i,Matrix.Translation(q)@(Matrix.Rotation(sp*u,4,ax) if not fl else T(rx=.12,ry=.1,rz=sp))@T(s=s))
    return fn
# ---------- Weihnachts-Bauteile ----------
from figuren3d import human,FERN,xtree,disc,ring
def rentier(par=None,nase=False,decke='#d3203a'):
    """Rentier im Trickfilm-Stil, Schulter ~1,0 m, Blick -Y; Beine als Gelenke"""
    root=_e(None,par);J={'root':root};g=G();br='#9a6238';he='#e9c9a0';dk='#5a3520'
    g.tube([(0,.62,1.0),(0,.40,1.03),(0,.05,1.0),(0,-.32,1.06),(0,-.46,1.16)],[.20,.29,.28,.27,.18],'cloth',br,22);g.tube([(0,.45,.86),(0,.0,.82),(0,-.35,.90)],[.14,.20,.16],'cloth',he,16);g.tube([(0,-.36,1.12),(0,-.52,1.36),(0,-.60,1.62)],[.19,.145,.13],'cloth',br,18);g.ell((0,-.42,1.12),(.19,.17,.26),'snowm','#fff',16)
    g.ell((0,-.66,1.76),(.175,.20,.185),'cloth',br,22);g.ell((0,-.86,1.68),(.125,.17,.115),'cloth',he,18);g.ell((0,-1.02,1.72),(.075,.062,.062) if not nase else (.095,.085,.085),'shell' if not nase else 'glow','#2a1710' if not nase else '#ff2a1a',16)
    for s in(-1,1):
        g.ell((s*.115,-.815,1.82),(.052,.04,.066),'eye','#120b08',14);g.ell((s*.118,-.852,1.845),.015,'glow','#fff',7);g.ell((s*.235,-.60,1.86),(.115,.035,.065),'cloth',br,12,(0,s*-.35,0));P=[Vector(p) for p in((s*.07,-.60,1.90),(s*.20,-.55,2.10),(s*.34,-.52,2.30),(s*.36,-.58,2.52))];g.tube(P,[.034,.032,.027,.013],'wood','#d8b88a',9)
        for a,b in((P[1],(s*.16,-.74,2.28)),(P[2],(s*.50,-.62,2.40)),(P[2],(s*.24,-.70,2.46))):g.tube([a,b],[.026,.010],'wood','#d8b88a',8)
        g.tube([(s*.03,-.99,1.62),(s*.07,-.93,1.605)],.008,'eye','#2a1710',5)
    g.ell((0,.74,1.12),(.075,.08,.11),'snowm','#fff',12);g.tube([(.31*math.cos(a/20*math.tau),.02+.0*a,1.0+.33*math.sin(a/20*math.tau)) for a in range(20)],.045,'cloth',decke,8,closed=True);g.box((0,.10,1.30),(.52,.62,.05),'cloth',decke,.02);g.box((0,.10,1.32),(.44,.54,.04),'gold','#ffcf4a',.02)
    g.tube([(.175*math.cos(a/18*math.tau),-.50+.06*math.sin(a/18*math.tau),1.36+.13*math.sin(a/18*math.tau)) for a in range(18)],.036,'cloth',decke,8,closed=True);g.ell((0,-.63,1.24),.052,'gold','#ffd35a',10);ob(g.mesh('ren'),None,root)
    for k,(x,y) in enumerate(((-.15,-.30),(.15,-.30),(-.15,.46),(.15,.46))):l=_e(T(x,y,.90),root);J['l%d'%k]=(l,x,y);q=G();q.tube([(0,0,.05),(0,.02,-.35),(0,0,-.78)],[.095,.062,.048],'cloth',br,12);q.lathe([(.060,-.90),(.066,-.86),(.050,-.76)],'matte',dk,12);ob(q.mesh('rb'),None,l)
    return J
def galopp(J,f,t,M,ph=0.,v=8.,amp=.6):
    key(J['root'],f,M@T(0,0,.06*abs(math.sin(t*v+ph)),.05*math.sin(t*v+ph)));[key(l,f,T(x,y,.90,amp*math.sin(t*v+ph+(0 if k in(0,3) else 1.4 if k<2 else 3.1)))) for k,(l,x,y) in enumerate(J['l%d'%k] for k in range(4))]
def schlitten(c='#d3203a',gross=1.):
    g=G()
    for s in(-1,1):g.tube([(s*.34,.75,.06),(s*.34,-.60,.06),(s*.34,-.88,.14),(s*.34,-1.02,.36),(s*.34,-.92,.52)],.032,'gold','#ffcf4a',9);[g.tube([(s*.34,y,.06),(s*.30,y,.30)],.022,'gold','#ffcf4a',7) for y in(-.45,.1,.55)]
    vs=[];m=14
    for i in range(m+1):
        u=i/m;y=-.80+1.62*u;h=.30+.34*(1-min(1,u*2.4))**2+.55*max(0,u-.55)**1.3*2
        for x in(-.40,-.36,.36,.40):vs.append((x*(1+.12*u),y,h if abs(x)>.38 else h-.02))
    g.add(vs+[(x,y,.28) for x,y,z in vs],[(i*4+k,(i+1)*4+k,(i+1)*4+k+4*(m+1),i*4+k+4*(m+1)) for i in range(m) for k in(0,3)],'shell',c);g.box((0,0,.30),(.78,1.55,.07),'wood','#a5723f',.02);g.box((0,.72,.62),(.82,.09,.72),'shell',c,.04);g.box((0,-.72,.48),(.76,.07,.42),'shell',c,.03);g.tube([(-.43,.72,.99),(.43,.72,.99)],.035,'gold','#ffcf4a',8);return g.mesh('schl')
_pk={}
def paket(w,h,c1,c2,seed=0):
    k=(w,h,c1,c2)
    if k in _pk:return _pk[k]
    g=G();g.box((0,0,h/2),(w,w,h),'shell',c1,.04*w);g.box((0,0,h*.93),(w*1.07,w*1.07,h*.16),'shell',c1,.03*w)
    for a,b in((.16*w,w*1.085),(w*1.085,.16*w)):g.box((0,0,h*.505),(a,b,h*1.012),'shell',c2,.01)
    for s in(-1,1):
        for r_ in(0,1):
            vs=[];m=16
            for q in range(m+1):a=q/m*math.tau;rx=(1-math.cos(a))/2;x,z=s*.36*w*rx,h*1.02+.20*w*(math.sin(a)*.5+.55*rx);vs+=[((x,-.075*w,z) if not r_ else (-.075*w,x,z)),((x,.075*w,z) if not r_ else (.075*w,x,z))]
            g.add(vs,[(q*2,q*2+2,q*2+3,q*2+1) for q in range(m)],'shell',c2)
    g.ell((0,0,h*1.02+.05*w),.075*w,'shell',c2,12);_pk[k]=g.mesh('paket');return _pk[k]
def fallschirm(c='#e3263a'):
    g=G();n=16;m=8;vs=[];cs=[];F=[]
    for i in range(m+1):
        for j in range(n*2+1):a=j/(n*2)*math.tau;p=i/m*1.35;r=1.5*math.sin(p)*(1+.05*(j%2)*(i/m));vs.append((r*math.cos(a),r*math.sin(a),2.9+1.15*math.cos(p)-.06*(1-j%2)*(i/m)))
    o=0
    for i in range(m):
        for j in range(n*2):q=[vs[i*(2*n+1)+j],vs[(i+1)*(2*n+1)+j],vs[(i+1)*(2*n+1)+j+1],vs[i*(2*n+1)+j+1]];g.add(q,[(0,1,2,3)],'cloth',c if (j//4)%2 else '#fffaf0')
    for j in range(8):a=j/8*math.tau;g.tube([(1.46*math.cos(a),1.46*math.sin(a),3.12),(.0,.0,1.05)],.010,'cloth','#fffaf0',4)
    return g.mesh('schirm')
class Kiste:
    """riesiges Geschenk: plumpst herunter, wackelt, Wände klappen auf, Deckel fliegt weg. B = Elternteil, Boden bei z=0"""
    def __init__(s,B,c1,c2,W=4.8,H=4.0):
        s.H=H;s.W=W;s.r=_e(None,B);g=G();g.box((0,0,.10),(W,W,.20),'matte',c1,.05);ob(g.mesh('kb'),None,s.r);s.w=[]
        for k in range(4):
            e=_e(None,s.r);g=G();g.box((0,0,H/2),(W-.02,.12,H),'matte',c1,.03);[g.ell((W*(a-.5)*.84,-.07,H*b),(.16,.02,.16),'shell','#ffffff',14) for a in(.08,.30,.70,.92) for b in(.14,.38,.62,.86)];g.box((0,-.04,H/2),(.72,.10,H),'shell',c2,.02);ob(g.mesh('kw'),None,e);s.w.append(e)
        s.d=_e(None,s.r);me=paket(W*1.04,.8,c1,c2);ob(me,None,s.d)
    def an(s,i,t,t0,t1,h0=12.,d=.32,rz=0.):
        """t0 Aufprall, t1 Aufklappen"""
        z=h0*(1-sm_(t,t0-d,t0)) if t<t0 else 0;w=t-t0;q=(.16*math.exp(-w*6)*math.cos(w*22) if w>=0 else -.05);za=max(0,min(1,(t-t0-.4)/max(.1,t1-t0-.4)));wk=(.03+.05*za)*math.sin(t*34)*(t>t0+.35)*(t<t1);key(s.r,i,T(0,0,z,wk*.5,wk,rz,(1+q*.6,1+q*.6,1-q)))
        u=t-t1;a=0 if u<0 else 1.5708*(1-math.exp(-u*7.5)*math.cos(u*9))*1.03
        for k,e in enumerate(s.w):key(e,i,T(rz=k*math.pi/2)@T(0,-s.W/2+.06,.16,a))
        v=max(0,u);key(s.d,i,T(1.6*v*1.5,2.5*v*2.2,s.H+.05+13*v-6*v*v,3.2*v,2.1*v,0) if u<2 else T(0,0,-60))
def sm_(t,a,b):u=max(0,min(1,(t-a)/(b-a)));return u*u
def karussell():
    """liefert (fest, drehend, [Tier-Gelenke]) Radius 4"""
    f=G();f.lathe([(4.7,0),(4.7,.22),(4.4,.32),(4.3,.32)],'wood','#c8456a',48);f.lathe([(.9,.3),(.9,.5),(.62,.6),(.62,3.9),(.95,4.1)],'gold','#ffcf4a',24);F=ob(f.mesh('kf'));D=_e();g=G();g.lathe([(4.25,.33),(4.25,.42),(.6,.42)],'wood','#e7bf86',48)
    n=24;vs=[]
    for j in range(n):
        a0,a1=j/n*math.tau,(j+1)/n*math.tau;P=lambda a,r,z:(r*math.cos(a),r*math.sin(a),z);c='#d3203a' if j%2 else '#fffaf0';g.add([P(a0,4.7,4.15),P(a1,4.7,4.15),P(a1,2.4,5.0),P(a0,2.4,5.0),P(a1,.05,6.5),P(a0,.05,6.5)],[(0,1,2,3),(3,2,4,5)],'cloth',c);g.add([P(a0,4.72,4.18),P(a1,4.72,4.18),P(a1,4.72,3.72),P((a0+a1)/2,4.72,3.52),P(a0,4.72,3.72)],[(0,1,2,3,4)],'cloth','#ffcf4a' if j%2 else '#d3203a',False);g.ell(P(a0,4.78,4.2),.10,'glow',['#ffe28a','#ff7ae0','#6bff7a','#4dd4ff'][j%4],8)
    g.ell((0,0,6.6),.28,'gold','#ffcf4a',14);T_=[]
    for j in range(8):a=j/8*math.tau;x,y=3.3*math.cos(a),3.3*math.sin(a);g.tube([(x,y,.4),(x,y,4.4)],.045,'gold','#ffcf4a',10);T_.append((x,y,a))
    ob(g.mesh('kd'),None,D);return F,D,T_
def buchstabe(s,font,h=.9,col='#ffcf4a'):return ob(text(s,font,h,.09,9,col,mat('gold'),.018))

def schweif2(par,FPS,n_,tau):
    """enge, gestreckte Flammenzungen direkt am Döner statt großer Feuerwolke"""
    for k,(r0,L,c1,c2,st) in enumerate(((2.05,5.2,(1.,.34,.03),(1.,.05,.0),2.2),(1.35,4.2,(1.,.72,.20),(1.,.22,.02),3.4))):
        m,tm=_flamme('fl2_%d'%k,c1,c2,st)
        for nd in m.node_tree.nodes:
            if nd.type=='MAPPING':nd.inputs['Scale'].default_value=(2.6,2.6,.42)
        for i in(-1,n_):tm.outputs[0].default_value=tau(i)*3.2;tm.outputs[0].keyframe_insert('default_value',frame=i)
        nn=48;vs=[]
        for i in range(31):
            u=i/30
            for j in range(nn):a=j/nn*math.tau;w=1+.20*math.sin(a*5+u*5+k)+.12*math.sin(a*9-u*7);R_=r0*(1-u)**.95*(1-.35*max(0,.12-u)/.12)*w;vs.append((R_*1.25*math.cos(a),R_*.62*math.sin(a),-1.6+u*L))
        me=bpy.data.meshes.new('fl2');me.from_pydata(vs,[],[(i*nn+j,(i+1)*nn+j,(i+1)*nn+(j+1)%nn,i*nn+(j+1)%nn) for i in range(30) for j in range(nn)]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);o=ob(me,None,par);o.visible_shadow=False
def spur(pos,TI,tau,N,FPS,m=60,dt=.034,gr=1.):
    """Rauchspur bleibt in der Luft stehen und quillt auf, dazu glühende Funken und mitgerissene Salatstücke"""
    r=random.Random(21);R0,n4,b4,o4=newmat('rauch');lw=n4.n('ShaderNodeLayerWeight',i={0:.5}).outputs[1];n4.set(b4,'Base Color',(.36,.30,.30,1));n4.set(b4,'Roughness',1.);n4.set(b4,'Specular IOR Level',0.);n4.set(b4,'Emission Color',(1.,.38,.16,1));n4.set(b4,'Emission Strength',.05);n4.set(b4,'Alpha',n4.math('MULTIPLY',n4.math('MULTIPLY',n4.ss(lw,.95,.10),n4.ss(n4.noise(n4.n('ShaderNodeTexCoord').outputs['Object'],2.2,5),.30,.62)),.50))
    g=G();[g.ell((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(-.4,.4)),r.uniform(.35,.6),'matte','#888',14) for _ in range(6)];me=g.mesh('rauch');me.materials.clear();me.materials.append(R0);me.polygons.foreach_set('material_index',[0]*len(me.polygons))
    A=[(ob(me),TI-.02-k*dt,r.random()*6,r.uniform(.7,1.15),Vector((r.gauss(0,.35),r.gauss(0,.35),r.gauss(0,.35)))) for k in range(m)]
    g=G();g.ell((0,0,0),.055,'glow','#ffb347',6);fk=g.mesh('fk');B=[(ob(fk),r.uniform(-1.2,TI),r.uniform(.35,.8),Vector((r.gauss(0,1.9),r.gauss(0,1.9),r.gauss(0,1.9))),Vector((r.uniform(-1.9,1.9),r.uniform(-.8,.8),r.uniform(-2.6,0)))) for _ in range(150)]
    ST=[]
    for c in('#e8311f','#7cc23a','#a4d84e','#fff3d2'):g=G();g.lathe([(.02,-.03),(.22,-.03),(.24,0),(.22,.03),(.02,.03)],'shell',c,14) if c=='#e8311f' else g.add([(-.26,-.12,0),(.26,-.10,.07),(.24,.12,-.05),(-.22,.13,.06)],[(0,1,2,3)],'shell',c);ST.append(g.mesh('sal'))
    S_=[(ob(ST[k%4]),r.uniform(.0,TI),Vector((r.gauss(0,1.2),r.gauss(0,1.2),r.uniform(-1,2.4))),Vector((r.uniform(-2.2,2.2),r.uniform(-.8,.8),r.uniform(-.6,.6))),r.uniform(5,12)) for k in range(46)]
    def f(i,t_):
        t=tau(i)
        for o,t0,a,s,d in A:
            w=t-t0
            if w<.17 or w>3.2:key(o,i,Matrix.Translation(pos(t0)-Vector((0,0,1.6))+d*(1+.8*max(0,w)))@T(s=.001));continue
            q=gr*s*sm(.17,.40,w)*(1.0+2.1*(1-math.exp(-1.5*w)))*(1-sm(1.4,3.2,w));p=pos(t0)-Vector((0,0,1.6))+d*(1+.8*w)+Vector((.25*w,0,.35*w));key(o,i,T(p.x,p.y,p.z,a+w*.5,a,a-w*.4,max(.001,q)))
        for o,t0,l,v,d in B:
            w=t-t0
            if w<0 or w>l or t0>TI:key(o,i,Matrix.Translation(pos(t0)+d+v*max(0,min(w,l)))@T(s=.001));continue
            p=pos(t0)+d+v*w-Vector((0,0,1.5*w*w));key(o,i,T(p.x,p.y,p.z,0,0,0,max(.001,(1-w/l))*gr))
        for o,t0,v,d,sp in S_:
            w=t-t0
            if w<0 or w>1.6:key(o,i,Matrix.Translation(pos(t0)+d*(w<0)-Vector((0,0,40*(w>=0))))@T(s=.001));continue
            e=(pos(t0+.02)-pos(t0))/.02;p=pos(t0)+d+(e*.55+v)*(1-math.exp(-1.6*w))/1.6-Vector((0,0,4.2*w*w));key(o,i,T(p.x,p.y,max(1.05,p.z),w*sp,w*sp*.7,sp))
    for i in range(-1,N+1):f(i,i/FPS)

from lib import sm
def feuerball(pos,TI,tau,N,FPS,knall=True):
    """lodernde Feuerballen direkt hinter dem fallenden Ding (kurzlebig) und kurzer Feuerball beim Aufprall"""
    r=random.Random(31);m,n4,b4,o4=newmat('lohe');lw=n4.n('ShaderNodeLayerWeight',i={0:.5}).outputs[1];q=n4.ss(n4.noise(n4.n('ShaderNodeTexCoord').outputs['Object'],2.6,4),.34,.62);n4.set(b4,'Base Color',(0,0,0,1));n4.set(b4,'Specular IOR Level',0.);n4.set(b4,'Emission Color',n4.mix(q,(1.,.03,.0),(1.,.22,.0)));n4.set(b4,'Emission Strength',1.25);n4.set(b4,'Alpha',n4.math('MULTIPLY',n4.ss(lw,.92,.12),n4.math('MULTIPLY_ADD',q,.75,.10)))
    g=G();[g.ell((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(-.4,.4)),r.uniform(.3,.6),'matte','#888',14) for _ in range(6)];me=g.mesh('lohe');me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',[0]*len(me.polygons))
    A=[]
    for k in range(70):o=ob(me);o.visible_shadow=False;A.append((o,TI-k*.030,r.random()*6,r.uniform(.75,1.2),Vector((r.gauss(0,.75),r.gauss(0,.45),r.gauss(0,.5)))))
    B=[]
    for k in range(18 if knall else 0):o=ob(me);o.visible_shadow=False;a=k/18*math.tau;B.append((o,Vector((math.cos(a)*r.uniform(1.5,3.2),math.sin(a)*r.uniform(.6,1.4)-.6,r.uniform(-.6,1.8))),r.uniform(1.2,2.1),r.random()*6,r.uniform(.30,.55)))
    for i in range(-1,N+1):
        t=tau(i)
        for o,t0,a,s,d in A:
            w=t-t0
            if w<0 or w>.42:key(o,i,Matrix.Translation(pos(t0)-Vector((0,0,1.7))+d)@T(s=.001));continue
            p=pos(t0)-Vector((0,0,1.7))+d+Vector((0,0,.8*w));key(o,i,T(p.x,p.y,p.z,a+w*3,a,a,max(.001,s*(1.95+1.6*w)*(1-(w/.42)**2.2))))
        for o,d,s,a,l in B:
            w=t-TI
            if w<0 or w>l:key(o,i,Matrix.Translation(pos(TI)-Vector((0,0,2.4))+d*(w>0))@T(s=.001));continue
            u=w/l;p=pos(TI)-Vector((0,0,2.4))+d*(1-(1-u)**2.5);key(o,i,T(p.x,p.y,p.z,a+w*4,a,a,max(.001,s*(.35+1.1*u**.4)*(1-u**2.2))))
def pizza(R0=3.6):
    """Riesen-Pizza, flach in XY, Belag oben (+Z)"""
    r=random.Random(5);o=_e();g=G();n=72;Z=[(0,.10),(.5,.11),(1.2,.10),(2.,.12),(2.8,.10),(3.05,.12)]
    f=R0/3.6;vs=[];cs=[]
    for a,z in Z:
        for q in range(n):w=q/n*math.tau;p=(a*f*math.cos(w),a*f*math.sin(w),z*f+.05*_nz((a*math.cos(w),a*math.sin(w),0),2.2));vs.append(p);k_=_nz(p,1.1,4);cs.append(lerp(hx('#ffd35a'),hx('#ff9a2e'),sm(-.1,.4,k_)) if a<2.9 else hx('#d8391c'))
    g.add(vs,[(i*n+q,(i+1)*n+q,(i+1)*n+(q+1)%n,i*n+(q+1)%n) for i in range(len(Z)-1) for q in range(n)],'shell',cs)
    g.tube([(3.28*f*math.cos(q/n*math.tau),3.28*f*math.sin(q/n*math.tau),.10*f+.04*_nz((math.cos(q/n*math.tau)*3,math.sin(q/n*math.tau)*3,0),2)) for q in range(n)],[(.34+.06*_nz((q*.4,1,0),1.))*f for q in range(n)],'skin','#d08a3e',14,closed=True);g.lathe([(.02,-.10),(3.2*f,-.12),(3.3*f,0)],'skin','#c98a45',n)
    for k in range(15):
        a=k*2.4;q=.55+2.15*math.sqrt((k+.5)/15);x,y=q*f*math.cos(a),q*f*math.sin(a);g.lathe([(.02,.21),(.36,.20),(.42,.17),(.43,.12)],'shell',['#c3251a','#b51f1c'][k%2],24,(x,y,0));[g.ell((x+r.uniform(-.28,.28),y+r.uniform(-.28,.28),.21),(.05,.05,.012),'shell','#e8776a',7) for _ in range(6)]
    for k in range(13):a=r.random()*6.28;q=r.uniform(.4,2.7)*f;x,y=q*math.cos(a),q*math.sin(a);w=r.random()*6;g.add([(x+.34*math.cos(w),y+.34*math.sin(w),.24),(x+.13*math.cos(w+1.57),y+.13*math.sin(w+1.57),.33),(x-.34*math.cos(w),y-.34*math.sin(w),.26),(x-.13*math.cos(w+1.57),y-.13*math.sin(w+1.57),.31)],[(0,1,2,3)],'leaf','#3f8f2c')
    for k in range(16):a=r.random()*6.28;q=r.uniform(.4,2.8)*f;g.tube([(q*math.cos(a)+.13*math.cos(w),q*math.sin(a)+.13*math.sin(w),.24) for w in[e/12*math.tau for e in range(12)]],.055,'shell','#2a2230',7,closed=True)
    ob(g.mesh('pizza'),None,o);return o
def faehre(FT,FI,titel='WINTER-HERZ'):
    """kleine Fähre, Länge 11 m, Bug +Y, Heck zur Kamera (-Y)"""
    g=G();n=22;vs=[];cs=[];P=[(-.55,.62),(.15,.86),(.62,.95),(1.15,1.04)]
    for i in range(n+1):
        u=i/n;y=-5.5+11*u;w=2.3*min(1,(.80+.9*u))*(1-max(0,(u-.55)/.45)**2.2);h=.55*max(0,(u-.5)/.5)**2
        for z,k in P:
            for s in(-1,1):vs.append((s*max(.02,w*k),y+(.5*max(0,z) if u>.8 else 0),z+h*(z>0)));cs.append(C('#e23a4a') if z<.1 else C('#f8f4ea') if z<1.1 and z>.5 else C('#2467b8'))
    m=len(P)*2;F=[]
    for i in range(n):
        for k in range(len(P)-1):
            for s in(0,1):a=i*m+k*2+s;f=(a,a+m,a+m+2,a+2);F.append(f if s else f[::-1])
        F.append((i*m+6,i*m+7,(i+1)*m+7,(i+1)*m+6))
    g.add(vs,F,'shell',cs);g.add([vs[k] for k in(0,2,4,6,7,5,3,1)],[tuple(range(8))],'shell','#2467b8',False)
    g.box((0,1.3,2.15),(2.9,3.6,2.0),'wood','#fffaf0',.12);g.box((0,1.3,3.25),(3.4,4.2,.22),'shell','#d3203a',.08);g.box((0,1.9,3.95),(1.9,1.9,1.2),'wood','#fffaf0',.10);g.box((0,1.9,4.62),(2.3,2.3,.18),'shell','#d3203a',.06)
    for x in(-.95,0,.95):g.lathe([(.02,0),(.30,0),(.34,-.05)],'glow','#ffe1a0',18,(0,0,0)) if 0 else g.box((x,-.52,2.35),(.62,.06,.62),'glow','#ffdf9a',.05)
    g.tube([(0,2.9,4.6),(0,2.9,6.1)],[.34,.30],'shell','#d3203a',18);g.tube([(0,2.9,5.55),(0,2.9,5.85)],.335,'snowm','#ffffff',18)
    for s in(-1,1):
        for q in range(7):y=-5.3+q*.95;g.tube([(s*2.2,y,1.1),(s*2.2,y,1.95)],.04,'snowm','#ffffff',6)
        g.tube([(s*2.2,-5.3,1.95),(s*2.2,.4,1.95)],.05,'wood','#c98548',8)
        for q in(0,1):g.tube([(s*2.36,-3.6+q*2.4+.33*math.sin(a),.95+.33*math.cos(a)) for a in[e/16*math.tau for e in range(16)]],.09,'shell','#ff7a2e' if q else '#ffffff',8,closed=True)
    g.box((0,-5.62,.42),(3.0,.10,.62),'wood','#7a4a24',.05);b=ob(g.mesh('faehre'));t=ob(text(titel,FT,.46,.03,2.7,'#ffe9b0'),T(0,-5.69,.40,math.pi/2),b);return b
