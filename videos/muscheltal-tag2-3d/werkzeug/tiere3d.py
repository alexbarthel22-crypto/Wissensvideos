"""Capybara mit echtem Fell, Delfin, Fisch, Winter-Bauten, Feuerwerk"""
from lib import *;import lib;from lib import _e;from figuren3d import V,xtree,xtree as _x,text,disc,ring
def huelle(ells,vox,it=14):
    g=G()
    for c,r,*q in ells:g.ell(c,r,'skin','#fff',28,q[0] if q else (0,0,0))
    o=ob(g.mesh('h'));m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.iterations=it;s.factor=.5
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);return me
def fell(me,n,L,comb,colf,par,rad=.0016,seed=1):
    rg=np.random.default_rng(seed);me.calc_loop_triangles();tv=np.zeros(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',tv);tv=tv.reshape(-1,3);co=np.zeros(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);no=np.zeros_like(co).ravel();me.vertices.foreach_get('normal',no);no=no.reshape(-1,3)
    a,b,c=co[tv[:,0]],co[tv[:,1]],co[tv[:,2]];ar=np.linalg.norm(np.cross(b-a,c-a),axis=1);t=rg.choice(len(tv),n,p=ar/ar.sum());u=rg.random(n);v=rg.random(n);f=u+v>1;u[f]=1-u[f];v[f]=1-v[f];w=(1-u-v)[:,None];u=u[:,None];v=v[:,None]
    p=a[t]*w+b[t]*u+c[t]*v;N_=no[tv[t,0]]*w+no[tv[t,1]]*u+no[tv[t,2]]*v;N_/=np.linalg.norm(N_,axis=1)[:,None]
    d=comb(p);d=d-N_*(d*N_).sum(1)[:,None];d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;d+=rg.normal(0,.22,d.shape);ln=L(p)*rg.uniform(.6,1.25,n);col,keep=colf(p,rg);k=5;P=np.zeros((n,k,3))
    for i in range(k):
        s=i/(k-1);P[:,i]=p+(N_*(.55*s-.28*s*s)[...,None] if 0 else N_*(.55*s-.28*s*s)+d*(.25*s+.75*s*s))*ln[:,None]-N_*.004*(i==0)
    P=P[keep];col=col[keep];n=len(P);hc=bpy.data.hair_curves.new('fell');hc.add_curves([k]*n);hc.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
    ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([1,.95,.8,.5,.08])*rad,n).astype(np.float32))
    ca=hc.attributes.new('Col','FLOAT_COLOR','CURVE');ca.data.foreach_set('color',np.concatenate([col,np.ones((n,1))],1).astype(np.float32).ravel())
    if 'fell' not in lib._m:
        m,N0,b_,o=newmat('fell');c0=N0.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];ic=N0.n('ShaderNodeHairInfo').outputs['Intercept'];N0.set(b_,'Base Color',N0.mix(ic,N0.mix(1.,c0,(.45,.42,.4),'MULTIPLY'),N0.mix(1.,c0,(1.35,1.28,1.15),'MULTIPLY')));b_.inputs['Roughness'].default_value=.42;b_.inputs['Specular IOR Level'].default_value=.4
        tr=N0.n('ShaderNodeBsdfTranslucent',i={'Color':c0});mx=N0.n('ShaderNodeMixShader',i={0:.28,1:b_.outputs[0],2:tr.outputs[0]});N0.L.new(mx.outputs[0],o.inputs[0]);lib._m['fell']=m
    hc.materials.append(lib._m['fell']);return ob(hc,None,par,'fell')
def capybara(par=None):
    J={};root=_e(None,par);J['root']=root
    B=[((0,.62,.52),(.36,.52,.40)),((0,.15,.55),(.31,.42,.37)),((0,-.12,.70),(.23,.28,.30),(.5,0,0)),((0,.95,.42),(.31,.28,.33))]
    for s in(-1,1):B+=[((s*.19,-.10,.22),(.095,.11,.25)),((s*.19,-.17,.04),(.085,.13,.05)),((s*.26,.85,.28),(.15,.25,.24)),((s*.27,.70,.05),(.085,.20,.055))]
    b=_e(None,root);J['body']=b;me=huelle(B,.022);br,dk,lt=map(lambda c:np.array(C(c)),('#8f6a42','#4a3423','#c9a273'))
    me.materials.clear();me.materials.append(mat('cloth'));a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile([*C('#7a4d2a'),1],len(me.vertices)));ob(me,None,b)
    def cb(p,rg):
        n=len(p);u=rg.random(n)[:,None];c=br*(1-u*.5)+lt*u*.5;q=np.clip((.3-p[:,2])/.3,0,1)[:,None];c=c*(1-q*.6)+dk*q*.6;return c*rg.uniform(.75,1.2,n)[:,None],p[:,2]>.03
    fell(me,85000,lambda p:.055+.012*(p[:,2]>.3),lambda p:np.tile([0,1.,-.55],(len(p),1)),cb,b,.0015,1)
    h=_e(T(0,-.24,.92),b);J['head']=h
    H=[((0,.02,.02),(.185,.22,.19)),((0,-.16,.0),(.155,.22,.155)),((0,-.31,-.035),(.128,.13,.125)),((0,-.385,-.01),(.105,.055,.085)),((0,-.28,-.12),(.10,.14,.05)),((0,.14,-.12),(.19,.2,.22))]
    for s in(-1,1):H+=[((s*.085,-.30,-.05),(.07,.12,.085)),((s*.115,-.13,.10),(.055,.075,.055))]
    mh=huelle(H,.012,10);mh.materials.clear();mh.materials.append(mat('cloth'));a=mh.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile([*C('#7a4d2a'),1],len(mh.vertices)));ob(mh,None,h)
    EY=[np.array([s*.138,-.175,.095]) for s in(-1,1)];NO=[np.array([s*.048,-.436,.012]) for s in(-1,1)]
    def ch(p,rg):
        n=len(p);u=rg.random(n)[:,None];c=br*(1-u*.45)+lt*u*.45;q=np.clip((-.27-p[:,1])/.14,0,1)[:,None];c=c*(1-q*.72)+dk*q*.72;k=np.ones(n,bool)
        for e in EY:
            de=np.linalg.norm(p-e,axis=1);k&=de>.047;r=np.clip(1-(de-.047)/.03,0,1)[:,None];c=c*(1-r*.55)+lt*r*.55*.9
        for e in NO:k&=np.linalg.norm(p-e,axis=1)>.026
        k&=~((np.abs(p[:,2]+.098)<.007)&(p[:,1]<-.27));return c*rg.uniform(.78,1.2,n)[:,None],k
    fell(mh,80000,lambda p:.010+.026*np.clip((p[:,1]+.42)/.4,0,1),lambda p:np.stack([p[:,0]*.8,np.ones(len(p)),-.25-0*p[:,0]],1),ch,h,.00095,2)
    J['lid']=[]
    for i,s in enumerate((-1,1)):
        g=G();e=EY[i];g.ell(e-np.array([s*.006,0,0]),(.040,.044,.045),'eye','#2b1609',28);g.ell(e+np.array([s*.012,-.031,.006]),(.022,.012,.024),'eye','#070302',20);g.ell(e+np.array([s*.012,-.036,.022]),.0085,'glow','#ffffff',8);ob(g.mesh('auge'),None,h)
        l=_e(T(*e),h);g=G();g.ell((-s*.004,0,0),(.043,.048,.049),'cloth','#8a5a34',20);ob(g.mesh('lid'),None,l);J['lid'].append(l)
        g=G();n=NO[i];g.ell(n+np.array([0,.005,0]),(.019,.010,.012),'matte','#0c0705',14);ob(g.mesh('nase'),None,h)
        ea=_e(T(s*.135,.07,.175,-.25,s*.35,0),h);J['ohr%d'%i]=ea;me=huelle([((0,0,.02),(.045,.022,.058))],.006,4);me.materials.clear();me.materials.append(mat('cloth'));a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile([*C('#5a3820'),1],len(me.vertices)));ob(me,None,ea)
        fell(me,3500,lambda p:.022+0*p[:,0],lambda p:np.tile([0,.6,.8],(len(p),1)),lambda p,rg:((dk*.6+br*.5)*rg.uniform(.8,1.3,len(p))[:,None],np.ones(len(p),bool)),ea,.0011,3+i)
        for k in range(7):
            g=G();a_=(k-3)*.16;p0=Vector((s*.1,-.36+.012*(k%3),-.05-.012*(k%2)));g.tube([p0+Vector((s*.17*t,-.05*t,a_*.16*t-.05*t*t)) for t in(0,.35,.7,1)],[.0011,.0009,.0006,.0002],'cloth','#e8dcc8',4);ob(g.mesh('bart'),None,h)
    # Mandarine
    o=_e(T(0,.015,.262,.12),h);J['orange']=o;m,N0,b_,_=newmat('orange');P=N0.n('ShaderNodeTexCoord').outputs['Object'];vo=N0.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':95.}).outputs[0];N0.set(b_,'Base Color',N0.mix(N0.noise(P,14,3),hx('#ff7a00'),hx('#ff9d1c')));b_.inputs['Roughness'].default_value=.33;b_.inputs['Subsurface Weight'].default_value=.2;b_.inputs['Subsurface Radius'].default_value=(.05,.02,.005);b_.inputs['Coat Weight'].default_value=.3;N0.set(b_,'Normal',N0.bump(N0.ss(vo,.0,.5),.35,.0025))
    g=G();g.lathe([(.001,-.066),(.05,-.056),(.082,-.02),(.086,.012),(.07,.045),(.035,.062),(.012,.057),(.001,.055)],'skin','#fff',48);me=g.mesh('orange');me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',[0]*len(me.polygons));ob(me,None,o)
    g=G();g.tube([(0,0,.052),(.003,0,.072),(.01,.002,.085)],.0055,'wood','#5b6b2a',8)
    for s,a0 in((1,.3),(-1,.1)):
        vs=[];F=[];n=9
        for i in range(n+1):
            u=i/n;w=.026*math.sin(u*math.pi)**.8;x=s*u*.095;z=.072+.035*math.sin(u*2.6)
            vs+=[(x,-w+a0*x,z+.006),(x,a0*x,z),(x,w+a0*x,z+.006)]
        for i in range(n):F+=[(i*3,i*3+3,i*3+4,i*3+1),(i*3+1,i*3+4,i*3+5,i*3+2)]
        g.add(vs,F,'leaf','#3f9c3a')
    ob(g.mesh('blatt'),None,o);return J
def delfin():
    g=G();P=[];rr=[];n=30;top=C('#4c7fa6');bel=C('#eef6fa')
    prof=[(0,.0),(.03,.045),(.10,.062),(.14,.10),(.2,.2),(.32,.285),(.48,.29),(.65,.21),(.82,.105),(.95,.05),(1,.03)]
    vs=[];co=[];F=[];seg=24
    for i in range(n+1):
        u=i/n;r=np.interp(u,[p[0] for p in prof],[p[1] for p in prof]);x=(u-.45)*2.7;z=-.55*(u-.45)**2*1.5+(-.05 if u<.13 else 0)
        for j in range(seg):
            a=j/seg*math.tau;vs.append((x,r*.9*math.sin(a),z+r*math.cos(a)));t=sm(-.35,-.05,math.cos(a)+.25*math.sin(u*5));co.append(lerp(bel,top,t))
    for i in range(n):
        for j in range(seg):k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    g.add(vs,F,'shell',co)
    def fl(p,q,r,th):
        p,q,r=map(Vector,(p,q,r));k=(q-p).cross(r-p).normalized()*th;c=(p+q+r)/3;g.add([p,q,r,c+k,c-k],[(0,1,3),(1,2,3),(2,0,3),(1,0,4),(2,1,4),(0,2,4)],'shell',top)
    fl((-.1,0,.24),(.38,0,.22),(.36,0,.62),.05);z=-.55*.55**2*1.5
    for s in(-1,1):fl((1.32,0,z),(1.5,s*.02,z),(1.78,s*.46,z),.03);fl((-.62,s*.16,-.1),(-.38,s*.17,-.12),(-.2,s*.52,-.36),.03);g.ell((-.93,s*.155,.02),.026,'eye','#0c0c10',10)
    return g.mesh('delfin')
def delfin2(seed=0):
    """Großer Tümmler: glatter Körper mit Schnabel, Melone, geschwungener Finne, Fluke; Formschlüssel 'bogen' (Körper krümmt sich) und 'fluke'."""
    g=G();n=64;seg=36;top=C('#3f6a8c');mid=C('#7fa6bf');bel=C('#f1f6f8');vs=[];co=[];F=[]
    pr=[(0,.004,0),(.012,.030,0),(.05,.042,0),(.095,.050,.004),(.125,.075,.018),(.15,.125,.030),(.19,.170,.026),(.27,.222,.012),(.38,.258,0),(.48,.255,0),(.60,.205,.004),(.72,.140,.010),(.83,.083,.012),(.92,.050,.010),(1,.022,.006)]
    U=[p[0] for p in pr]
    for i in range(n+1):
        u=(i/n)**.85;r=np.interp(u,U,[p[1] for p in pr]);dz=np.interp(u,U,[p[2] for p in pr]);x=(u-.44)*2.7
        for j in range(seg):
            a=j/seg*math.tau;c=math.cos(a);fl=.86 if u<.7 else lerp((.86,),(.55,),(u-.7)/.3)[0];vs.append((x,r*fl*math.sin(a),r*c+dz));k=c+.22*math.sin(u*6.5+.5)-.18*(u>.72)
            t=sm(-.52,-.30,k);q=sm(.05,.42,k);co.append(lerp(lerp(bel,mid,t),top,q))
    for i in range(n):
        for j in range(seg):k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    g.add(vs,F,'shell',co)
    def flosse(P,Q_,dick,col,m=9):
        """Fläche zwischen Vorder- und Hinterkante mit Profil"""
        V_=[];F_=[];w=8
        for i in range(m+1):
            t=i/m;a=catm(P,t);b=catm(Q_,t);nrm=dick(t)
            for j in range(w):
                q=j/(w)*math.tau;k=.5-.5*math.cos(q);h=math.sin(q)*(1-.45*k);V_.append(a.lerp(b,k)+nrm*h)
        for i in range(m):
            for j in range(w):k=(j+1)%w;F_.append((i*w+j,i*w+k,(i+1)*w+k,(i+1)*w+j))
        g.add(V_,F_,'shell',col)
    flosse([(-.10,0,.235),(.10,0,.40),(.26,0,.50),(.40,0,.545)],[(.36,0,.215),(.33,0,.33),(.36,0,.45),(.42,0,.54)],lambda t:Vector((0,.030*(1-t)+.004,0)),top)
    for s_ in(-1,1):
        flosse([(1.36,0,.012),(1.44,s_*.16,.012),(1.56,s_*.30,.010),(1.72,s_*.41,.005)],[(1.60,0,.012),(1.63,s_*.12,.012),(1.68,s_*.26,.010),(1.74,s_*.41,.005)],lambda t:Vector((0,0,.030*(1-t)+.004)),top)
        flosse([(-.70,s_*.135,-.10),(-.60,s_*.24,-.21),(-.47,s_*.33,-.30),(-.30,s_*.39,-.36)],[(-.42,s_*.17,-.13),(-.38,s_*.25,-.21),(-.33,s_*.33,-.29),(-.28,s_*.39,-.355)],lambda t:Vector((0,.012,.022))*(1-t)+Vector((0,0,.004)),top)
        g.ell((-.755,s_*.122,.012),.024,'eye','#0b0b0e',12);g.ell((-.763,s_*.143,.022),.006,'glow','#ffffff',6)
        g.tube([(-1.175,s_*.018,-.006),(-1.08,s_*.040,-.006),(-.95,s_*.052,-.004),(-.84,s_*.092,.010)],.0045,'shell','#2c4a62',5)
    me=g.mesh('delfin2');o=ob(me);o.shape_key_add(name='Basis');B=o.shape_key_add(name='bogen');Fl=o.shape_key_add(name='fluke')
    K=.42
    for i,v in enumerate(me.vertices):
        x,y,z=v.co;a=x*K;B.data[i].co=(math.sin(a)*(1/K+z),y,math.cos(a)*(1/K+z)-1/K)   # Kreisbogen: Kopf und Fluke nach unten
        t=max(0,x-.55);w=t*.62;Fl.data[i].co=(x-t*(1-math.cos(w)),y,z+math.sin(w)*t*.75)
    return o,B,Fl
def sprung(t0,x,y,L,H,hd,s,n,seed=1,W=-.12,roll=0.):
    """Ein Delfin-Sprung nach den Fallgesetzen: Flugzeit aus der Höhe, Körper folgt der Bahn und krümmt sich, Tropfen, Spritzkrone, Schaum."""
    g_=9.81;v=math.sqrt(2*g_*H);D=2*v/g_;c,d=math.cos(hd),math.sin(hd);o,B,Fl=delfin2();rr=random.Random(seed);vx=L/D
    for i in range(-1,n+1):
        t=i/24-t0
        if -.55<t<D+.55:
            z=W+v*t-.5*g_*t*t if 0<=t<=D else (W+v*t*.80 if t<0 else W-v*(t-D)*.80);an=math.atan2((v-g_*min(D,max(0,t))),vx);an*=.96 if 0<=t<=D else .9
            key(o,i,T(x+(vx*t-L/2)*c,y+(vx*t-L/2)*d,z,rz=hd)@T(ry=-an,s=s)@T(rx=roll*sm(0,D,t))@T(rz=math.pi));u=t/D
            B.value=min(1.15,max(-.35,-.35+1.5*sm(-.05,.55,u)));Fl.value=.9*math.sin(u*7+.6)*max(0,1-abs(u-.1)*1.6)-.5*sm(.55,1.,u)
        else:key(o,i,T(x,y,-25));B.value=0;Fl.value=0
        for k in(B,Fl):k.keyframe_insert('value',frame=i)
    TR=[];
    for r_ in(.007,.012,.020):g=G();g.ell((0,0,0),(r_,r_,r_*1.25),'spray','#fff',7);TR.append(g.mesh('trpf'))
    def tr(p,v_,ts,s0=1.,dauer=1.2):
        d_=ob(rr.choice(TR),T(0,0,-30));a=int(ts*24)
        if a>n or ts+dauer<0:bpy.data.objects.remove(d_);return
        for i in range(max(-1,a-1),min(n,int(a+dauer*24))+1):
            w=i/24-ts;q=Vector(p)+Vector(v_)*w-Vector((0,0,4.9*w*w));key(d_,i,T(*q,s=s0) if w>=0 and q.z>-.4 else T(0,0,-30))
    for k in range(110):   # Wasser läuft am Körper ab
        t=rr.random()**1.6*D*.75;p=(x+(vx*t-L/2-rr.uniform(0,1.3)*s)*c+rr.gauss(0,.14),y+(vx*t-L/2-rr.uniform(0,1.3)*s)*d+rr.gauss(0,.14),W+v*t-.5*g_*t*t-.15);tr(p,(vx*c*.75+rr.gauss(0,.25),vx*d*.75+rr.gauss(0,.25),(v-g_*t)*.75+rr.gauss(0,.3)),t0+t,rr.uniform(.5,1.1),.9)
    for t_,m,st in((-.04,190,1.),(D-.02,300,1.25)):   # Austritt / Eintauchen
        px,py=x+(vx*t_-L/2)*c,y+(vx*t_-L/2)*d
        for k in range(m):
            a=rr.random()*math.tau;r0=rr.uniform(.05,.32);sp=rr.uniform(.4,1.7)*st;tr((px+r0*math.cos(a),py+r0*math.sin(a),W),(sp*math.cos(a)+vx*c*.28,sp*math.sin(a)+vx*d*.28,rr.uniform(1.,4.1)*st*(1 if k%3 else .6)),t0+t_+rr.uniform(0,.16),rr.uniform(.6,1.7),1.1)
        g=G()   # Schaumteppich
        for k in range(520):a=rr.random()*math.tau;q=rr.random()**.6*(1+.25*math.sin(a*5));g.ell((q*math.cos(a),q*math.sin(a),rr.uniform(-.01,.02)),(rr.uniform(.006,.030),rr.uniform(.006,.030),.008),'snowm','#fff',6)
        f_=ob(g.mesh('schaum'))
        for i in range(-1,n+1):
            w=i/24-(t0+t_);key(f_,i,T(px+vx*c*.1*max(0,w),py,W+.13,0,0,a,s=(.35+1.5*(1-math.exp(-2.4*w)),.35+1.3*(1-math.exp(-2.4*w)),1.*max(.05,1-w/2.2))) if w>=0 else T(px,py,-20))
def fisch(c1='#ff9d1c',c2='#ffe08a'):
    g=G();n=20;seg=20;vs=[];co=[];F=[]
    for i in range(n+1):
        u=i/n;r=.17*math.sin(min(1,u*1.08)**.75*math.pi)**.75+.012;x=(u-.45)*.85
        for j in range(seg):a=j/seg*math.tau;vs.append((x,r*.55*math.sin(a),r*math.cos(a)));k=.85+.25*(math.sin(u*46)*math.sin(j*1.9)>0);co.append(tuple(min(1,q*k) for q in lerp(C(c2),C(c1),sm(-.7,.5,math.cos(a)))))
    for i in range(n):
        for j in range(seg):k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    g.add(vs,F,'shell',co)
    for z in(-1,1):g.add([(.42,0,0),(.72,.01,z*.24),(.60,0,z*.02)],[(0,1,2)],'leaf','#ff5a2a',False)
    g.add([(-.12,0,.14),(.24,0,.1),(.16,0,.30),(-.02,0,.27)],[(0,1,2,3)],'leaf','#ff5a2a',False)
    for s in(-1,1):g.ell((-.27,s*.062,.035),.03,'eye','#ffffff',12);g.ell((-.275,s*.084,.035),.018,'eye','#111',10);g.add([(-.12,s*.09,0),(.06,s*.17,-.08),(.02,s*.1,.03)],[(0,1,2)],'leaf','#ff5a2a',False)
    return g.mesh('fisch')
def haus(w,d,h,wand,font=None,schrift=None):
    g=G();n=int(h/.3)
    for i in range(n):
        z=.15+i*.3
        for s in(-1,1):g.tube([(-w/2-.2,s*d/2,z),(w/2+.2,s*d/2,z)],.165,'wood',V(wand,.1),10);g.tube([(s*w/2,-d/2-.2,z+.05),(s*w/2,d/2+.2,z+.05)],.165,'wood',V(wand,.1),10)
    g.box((0,0,h/2),(w-.1,d-.1,h),'wood',wand,.02);rh=w*.42
    for s in(-1,1):g.add([(-w/2,s*d/2,h),(w/2,s*d/2,h),(0,s*d/2,h+rh)],[(0,1,2)],'wood',wand,False)
    for s in(-1,1):
        vs=[];F=[];k=12;m=8
        for lay,zz in((0,.0),(1,.38)):
            for i in range(k+1):
                for j in range(m+1):
                    u=i/k;v=j/m;x=s*(w/2+.6)*(1-u);y=(v-.5)*(d+1.3);z=h+rh*1.0-(rh+.25)*(1-u)*1.02+.12+(zz+.1*noise.noise(Vector((x,y,s*3))))*(min(1,8*(1-abs(2*v-1))+.35))*(min(1,(1-u)*0+.3+u*4) if lay else 1);vs.append((x,y,z))
        a=(k+1)*(m+1);q=lambda i,j,l:l*a+i*(m+1)+j
        for i in range(k):
            for j in range(m):F+=[(q(i,j,1),q(i+1,j,1),q(i+1,j+1,1),q(i,j+1,1)),(q(i,j,0),q(i,j+1,0),q(i+1,j+1,0),q(i+1,j,0))]
        for i in range(k):
            for j in(0,m):F.append((q(i,j,0),q(i+1,j,0),q(i+1,j,1),q(i,j,1)))
        for j in range(m):F.append((q(0,j,0),q(0,j+1,0),q(0,j+1,1),q(0,j,1)))
        g.add(vs,F,'snowm','#fff')
        for i in range(16):g.lathe([(.05,0),(.03,-.16),(.003,-R.uniform(.25,.5))],'spray','#fff',6,(s*(w/2+.55),(i/15-.5)*(d+1),h-.12))
    y=-d/2-.17
    g.box((0,y-.02,1.05),(1.25,.14,2.1),'wood','#2f7549',.03);g.ell((.42,y-.13,1.05),.06,'gold','#ffc64a',8)
    for x in((-w*.32,w*.32) if w<9 else (-w*.38,-w*.2,w*.2,w*.38)):
        g.box((x,y-.02,1.45),(1.35,.12,1.25),'matte','#fff6e6',.04);g.box((x,y-.06,1.45),(1.12,.1,1.02),'win','#fff',.02);g.box((x,y-.12,1.45),(.07,.05,1.05),'matte','#fff6e6',.01);g.box((x,y-.12,1.45),(1.12,.05,.07),'matte','#fff6e6',.01);g.box((x,y-.12,.86),(1.45,.3,.13),'snowm','#fff',.05)
    cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0'];m=int(w*2.6)
    for s in(-1,1):
        for i in range(m):u=i/m;g.ell((s*(w/2+.6)*(1-u),-d/2-.72,h+rh-(rh+.25)*(1-u)*1.02+.02),.085,'glow',cs[i%5],8)
    g.box((w*.25,d*.1,h+rh*.8),(.9,.9,1.8),'stone','#a8543c',.05);g.box((w*.25,d*.1,h+rh*.8+1),(1.1,1.1,.28),'snowm','#fff',.1)
    o=ob(g.mesh('haus'))
    if schrift:
        gg=G();gg.box((0,y-.35,h+.55),(w*.72,.16,1.15),'wood','#8a1f2c',.06);gg.box((0,y-.32,h+.55),(w*.74,.12,1.3),'gold','#ffc64a',.06);ob(gg.mesh('schild'),None,o);ob(text(schrift,font,.85,.04,w*.66,'#ffd77a',mat('gold'),.012),T(0,y-.46,h+.55,math.pi/2),o)
    return o
def zucker(h=3.2):
    g=G();n=70;P=[]
    for i in range(n+1):
        u=i/n;L=h+1.9
        s=u*L;P.append((0,0,s) if s<h else (.6-.6*math.cos((s-h)/.6),0,h+.6*math.sin((s-h)/.6)))
    seg=16;vs=[];co=[];F=[];up=Vector((0,1,0))
    for i,p in enumerate(P):
        t=(Vector(P[min(i+1,n)])-Vector(P[max(i-1,0)])).normalized();w=t.cross(up)
        for j in range(seg):a=j/seg*math.tau;vs.append(tuple(Vector(p)+(up*math.cos(a)+w*math.sin(a))*.16));co.append(C('#d9142f') if ((i/5+j/seg)%1)<.5 else C('#ffffff'))
    for i in range(n):
        for j in range(seg):k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    g.add(vs,F,'shell',co);return g.mesh('zucker')
def schneemann():
    g=G()
    for z,r in((.62,.68),(1.55,.48),(2.22,.34)):g.ell((0,0,z),(r,r,r*.95),'snowm','#fff',32)
    for s in(-1,1):g.ell((s*.12,-.31,2.3),.042,'eye','#111',10);g.tube([(s*.42,0,1.65),(s*.8,-.12,1.95),(s*1.05,-.2,2.25)],[.035,.028,.015],'wood','#5a3a22',6)
    g.tube([(0,-.3,2.2),(0,-.68,2.15)],[.06,.005],'matte','#ff8c1f',12)
    for k in range(5):g.ell(((k-2)*.065,-.325+.012*abs(k-2),2.08+.016*(k-2)**2),.02,'eye','#111',7)
    for z in(1.4,1.62):g.ell((0,-.47,z),.045,'eye','#111',8)
    g.lathe([(.36,1.9),(.42,1.96),(.36,2.04)],'cloth','#d3203a',24);g.tube([(.2,-.36,1.98),(.26,-.5,1.7),(.27,-.52,1.45)],[.08,.09,.09],'cloth','#d3203a',8);g.lathe([(.46,2.48),(.46,2.53),(.29,2.54),(.28,2.98),(.0,2.99)],'cloth','#1f1f28',28);g.lathe([(.295,2.56),(.295,2.66)],'cloth','#d3203a',28)
    return g.mesh('schneemann')
def feuerwerk(BU):
    """BU: (t0,pos,farbe,radius,n). Liefert Funktion(t)->Mesh"""
    rr=random.Random(4);D=[]
    for t0,p,c,r,n in BU:
        vs=[]
        for i in range(n):
            z=1-2*(i+.5)/n;a=i*2.39996;q=math.sqrt(1-z*z);vs.append(Vector((q*math.cos(a),q*math.sin(a),z))*r*rr.uniform(.88,1.08))
        D.append((t0,Vector(p),c,vs,r))
    def f(t):
        g=G();g.v=[]
        for t0,p,c,vs,r in D:
            u=t-t0
            if -.75<u<0:
                pt=[p+Vector((.6*math.sin((u-q)*9),0,-(p.z-4)*((-(u-q))/.8)**1.5)) for q in(0,.04,.08,.12,.16)];g.tube(pt,[.13,.1,.07,.04,.01],'glow','#ffe6b0',5)
            if 0<=u<2.1:
                fa=1-sm(1.0,2.1,u);col=C(c)
                for i,v in enumerate(vs):
                    if u>1.2 and rr.random()<.35:continue
                    pp=[]
                    for q in(0,.06,.13,.22):
                        w=max(0,u-q);pp.append(p+v*(1-math.exp(-2.9*w))-Vector((0,0,2.1*w*w)))
                    k=.17*fa*(r/11)+.015;hot=max(0,1-u*2.2);cc=tuple(x*(1-hot)+hot for x in col);g.tube(pp,[k,k*.8,k*.5,k*.1],'glow',cc,4,cap=False)
        if not g.v:g.ell((0,0,-50),.1,'glow','#fff',5)
        return g.mesh('fw')
    return f
