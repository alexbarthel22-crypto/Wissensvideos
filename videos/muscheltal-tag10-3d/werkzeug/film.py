"""Muschel-Tal 3D-Film. Aufruf: python film.py <shot> <f0> <f1> <schritt> <ausgabeordner> [prozent] [samples]"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *;import lib;from lib import _e;from figuren3d import *;from tiere3d import *;import csv,time
from kit4 import *;from pelztiere import *;from bauten3d import *;from kokos3d import *;from neu3d import *;from mensch3d import *;from extra3d import *
HIER=os.path.dirname(os.path.abspath(__file__));PROJ=os.path.dirname(HIER);FPS=24
sc=bpy.context.scene
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
SHOT=sys.argv[1];F0,F1,STEP=map(int,sys.argv[2:5]);OUT=sys.argv[5];PCT=int(sys.argv[6]) if len(sys.argv)>6 else 100;SPP=int(sys.argv[7]) if len(sys.argv)>7 else 40
exec(open(HIER+"/tag5_3d.py").read())
import json;LEN={k:v for k,v in json.load(open(HIER+'/schnitt.json'))['neu'].items()};LEN['td']=2;LEN['cl']=2
n=LEN.get(SHOT,24);F1=min(F1,n-1)
FT=bpy.data.fonts.load(PROJ+'/assets/fonts/LilitaOne.ttf');FI=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
# ---------- Insel ----------
def rad(a,seed=0,base=135):return base*(1+.05*math.sin(2*a+1+seed)+.035*math.sin(3*a+2.2*seed)+.022*math.sin(5*a+.7)+.012*math.sin(9*a+3))
def radnp(a,seed=0,base=135):return base*(1+.05*np.sin(2*a+1+seed)+.035*np.sin(3*a+2.2*seed)+.022*np.sin(5*a+.7)+.012*np.sin(9*a+3))
def hoehe(x,y,seed=0,base=135):
    r=math.hypot(x,y)/rad(math.atan2(y,x),seed,base)
    return 1.0 if r<.86 else 1.0-1.0*sm(.86,1.0,r)-(6*(r-1) if r>1 else 0)
PX,PY,PW=32,27,4.4;PLAZA=43
def img(name,arr):
    h,w=arr.shape[:2];im=bpy.data.images.new(name,w,h,alpha=True,float_buffer=False);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(np.concatenate([arr,np.ones((h,w,1),np.float32)],2).astype(np.float32).ravel()) if arr.shape[2]==3 else im.pixels.foreach_set(arr.astype(np.float32).ravel());im.pack();return im
KOKOS=[False]
def insel(seed=0,base=135,snow=False,paths=True):
    q=4096 if paths and SHOT!='td' else 1024;ex=170;ax=(np.arange(q)+.5)/q*2*ex-ex;X,Y=np.meshgrid(ax.astype(np.float32),ax.astype(np.float32));D=np.hypot(X,Y);rn=D/radnp(np.arctan2(Y,X),seed,base)
    st=lambda a,b,x:np.clip((x-a)/(b-a),0,1)
    wob=.35*np.sin(X*.9+np.sin(Y*.5)*2)+.25*np.sin(Y*1.3+X*.3)
    if paths:
        dx=np.abs((X+PX/2)%PX-PX/2);dy=np.abs((Y+PY/2)%PY-PY/2);dd=np.minimum(dx,dy)+wob*.35;pa=1-st(PW/2-.25,PW/2+.25,dd);edge=1-st(.25,.6,np.abs(dd-PW/2))
        pl=1-st(PLAZA-.2,PLAZA+.2,D);pa=np.maximum(pa*(rn<.93),pl);lin=np.maximum((np.abs((D+3)%6-3)<.09),(np.abs(np.sin(np.arctan2(Y,X)*18))*D/18<.09))*pl
        edge=edge*(1-pl)*(rn<.93)+(np.abs(D-PLAZA)<.35)
        if KOKOS[0]:
            ddx=np.abs((X+PX/2)%PX-PX/2);ddy=np.abs((Y+PY/2)%PY-PY/2);pa=np.minimum(ddx,ddy)<PW/2;pa=(pa*(rn<.95)*(1-pl)).astype(np.float32);lin=np.where(ddx<PW/2,(Y%.7)<.11,(X%.7)<.11)*pa;edge=(np.abs(np.minimum(ddx,ddy)-PW/2)<.16)*(1-pl)*(rn<.95);PLZ=pl
    else:pa=X*0;lin=pa;edge=pa
    sand=st(.865,.885,rn+wob*.006);A=np.stack([pa,np.maximum(sand,PLZ) if KOKOS[0] else sand,np.clip(lin*.55+edge*.45,0,1)*(1.6 if KOKOS[0] else 1)],2);im=img('ins%d'%seed,A)
    vs=[];F=[];na,nr=220,90
    for i in range(nr+1):
        p=(i/nr)**.75*1.28
        for j in range(na):
            a=j/na*math.tau;r=rad(a,seed,base)*p;x,y=r*math.cos(a),r*math.sin(a);z=hoehe(x,y,seed,base)
            if snow:z+=.55*noise.noise(Vector((x*.06,y*.06,3)))*(1 if p>.2 else 0)*(1-sm(.8,.95,p))
            elif p>.86:z+=.22*noise.noise(Vector((x*.12,y*.12,3)))
            vs.append((x,y,z))
    for i in range(nr):
        for j in range(na):k=(j+1)%na;F.append((i*na+j,(i+1)*na+j,(i+1)*na+k,i*na+k))
    me=bpy.data.meshes.new('insel');me.from_pydata(vs,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F))
    if snow:me.materials.append(mat('snowm'));return ob(me)
    m,N_,b,o=newmat('boden');P=N_.n('ShaderNodeTexCoord').outputs['Object'];mp=N_.n('ShaderNodeMapping',i={'Vector':P,'Scale':(1/(2*ex),)*3,'Location':(.5,.5,0)}).outputs[0]
    t=N_.n('ShaderNodeTexImage',i={'Vector':mp});t.image=im;t.extension='EXTEND';s=N_.n('ShaderNodeSeparateColor',i={0:t.outputs[0]}).outputs
    g1=N_.noise(P,.07,4);g2=N_.noise(P,3.,6);gras=N_.mix(N_.ss(g1,.35,.65),hx('#4d7a2b'),hx('#7f9c48'));gras=N_.mix(N_.ss(g2,.3,.75),N_.mix(1.,gras,(.62,.7,.55),'MULTIPLY'),gras)
    sn=N_.noise(P,5.,8);sd=N_.mix(N_.ss(sn,.25,.8),hx('#c9ab7c'),hx('#ecd8ae'));hh=N_.n('ShaderNodeSeparateXYZ',i={0:P}).outputs[2];sd=N_.mix(N_.ss(N_.noise(P,.55,4),.35,.7),N_.mix(1.,sd,(.90,.86,.80),'MULTIPLY'),sd);k1=N_.noise(P,150.,3);k2=N_.noise(P,75.,2);korn=lambda q:N_.mix(N_.math('MULTIPLY',N_.ss(k2,.66,.72),.55),N_.mix(N_.math('MULTIPLY',N_.ss(k1,.57,.70),.42),N_.mix(N_.math('MULTIPLY',N_.ss(k1,.45,.32),.40),N_.mix(1.,q,(1.10,1.02,.90),'MULTIPLY'),(1.,.93,.76)),(.50,.31,.14)),(1.,.97,.90));sd=N_.mix(N_.ss(hh,.28,.02),sd,hx('#cba06a'))
    c=N_.mix(s[1],gras,sd);pc=N_.mix(N_.ss(sn,.25,.8),hx('#a06a38'),hx('#c48a50')) if KOKOS[0] else N_.mix(N_.ss(sn,.25,.8),hx('#c4a677'),hx('#e8d3a8'));c=N_.mix(s[0],c,pc);c=N_.mix(s[2],c,hx('#5a3618') if KOKOS[0] else hx('#b98f5c'));c=N_.mix(N_.math('MAXIMUM',s[0],s[1]),c,korn(c))
    N_.set(b,'Base Color',c);b.inputs['Roughness'].default_value=.85;N_.set(b,'Normal',N_.bump(k1,.75,.007,N_.bump(N_.math('MULTIPLY_ADD',N_.noise(P,1.6,4),.8,N_.noise(P,24.,5)),.5,.03)))
    N_.set(b,'Specular IOR Level',.25);me.materials.append(m);return ob(me)
# ---------- Meer ----------
def meer(tint=1.,seed=0,base=135,wave=1.,near=None):
    q=1024;ex=420;ax=((np.arange(q)+.5)/q*2*ex-ex).astype(np.float32);X,Y=np.meshgrid(ax,ax);d=np.hypot(X,Y)-radnp(np.arctan2(Y,X),seed,base);im=img('see',np.repeat(np.clip(d/200+.1,0,1)[...,None],3,2))
    m,N_,b,o=newmat('meer');P=N_.n('ShaderNodeNewGeometry').outputs['Position'];mp=N_.n('ShaderNodeMapping',i={'Vector':P,'Scale':(1/(2*ex),)*3,'Location':(.5,.5,0)}).outputs[0]
    t=N_.n('ShaderNodeTexImage',i={'Vector':mp});t.image=im;t.extension='EXTEND';D=N_.math('MULTIPLY',N_.math('SUBTRACT',t.outputs[0],.1),200.)
    W=N_.n('ShaderNodeValue');w=W.outputs[0]
    for f in(0,n):w.default_value=f/FPS;w.keyframe_insert('default_value',frame=f)
    for fc in fcurves(m.node_tree):
        for k in fc.keyframe_points:k.interpolation='LINEAR'
    D2=N_.math('ADD',D,N_.math('MULTIPLY',N_.math('SUBTRACT',N_.noise(P,.06,3),.5),14.))
    c=N_.mix(N_.ss(D2,-1.,16.),hx('#8ff0e2'),hx('#23c4c8'));c=N_.mix(N_.ss(D2,12.,75.),c,hx('#0583a5'));c=N_.mix(N_.ss(D2,70.,190.),c,hx('#064f7c'));c=N_.mix(1.,c,(tint,)*3,'MULTIPLY')
    wt=N_.math('MULTIPLY',w,.35);n1=N_.noise(P,.22,4,wt);n2=N_.noise(P,1.3,4,N_.math('MULTIPLY',w,.8));n3=N_.noise(P,6.,2,N_.math('MULTIPLY',w,1.5))
    ph=N_.math('ADD',N_.math('MULTIPLY',D,.95),N_.math('ADD',N_.math('MULTIPLY',w,.9),N_.math('MULTIPLY',N_.noise(P,.12,2),7.)));sw=N_.ss(N_.math('SINE',ph),.72,1.);nah=N_.ss(D,13.,.5)
    br=N_.ss(N_.noise(P,1.8,6,N_.math('MULTIPLY',w,.3)),.42,.62);foam=N_.math('MULTIPLY',N_.math('MULTIPLY',sw,nah),br);rand=N_.math('MULTIPLY',N_.ss(D,1.8,-.2 if not near else -3.),N_.ss(N_.noise(P,2.5 if not near else 1.1,6,wt),.3 if not near else .36,.55));foam=N_.math('MAXIMUM',foam,rand)
    N_.set(b,'Base Color',N_.mix(foam,c,(.92,.97,1.)));N_.set(b,'Roughness',N_.math('MULTIPLY_ADD',foam,.5,.06));b.inputs['IOR'].default_value=1.33;b.inputs['Subsurface Weight'].default_value=0
    h=N_.math('ADD',N_.math('MULTIPLY',n1,2.2*wave),N_.math('ADD',N_.math('MULTIPLY',n2,.55*wave),N_.math('MULTIPLY',n3,.08)));N_.set(b,'Normal',N_.bump(h,.75,.35))
    L=6000;me=bpy.data.meshes.new('see');z=0
    me.from_pydata([(-L,-L,z),(L,-L,z),(L,L,z),(-L,L,z)],[],[(0,1,2,3)]);me.materials.append(m);o_=ob(me)
    if near:
        o_.location.z=-2.2;g=bpy.data.meshes.new('oz');x=bpy.data.objects.new('ozean',g);sc.collection.objects.link(x);md=x.modifiers.new('o','OCEAN');md.geometry_mode='GENERATE';md.resolution=12;md.viewport_resolution=12;md.spatial_size=60;md.size=1;md.repeat_x=near[0];md.repeat_y=near[1];md.wave_scale=near[3];md.choppiness=1.1;md.wind_velocity=7;md.wave_alignment=.3;md.random_seed=2;x.location=near[2]
        g.materials.append(m)
        for f in(0,n):md.time=f/FPS*1.1;md.keyframe_insert('time',frame=f)
        for fc in fcurves(x):
            for k in fc.keyframe_points:k.interpolation='LINEAR'
    return o_
def fcurves(id_):
    a=id_.animation_data.action if id_.animation_data else None
    if not a:return []
    if hasattr(a,'fcurves'):return a.fcurves
    return [fc for l in a.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
# ---------- Himmel ----------
def himmel(top,mid,hor,sun_el,sun_az,sun_col,sun_e,size=.02,stren=1.,cl=(1,.95,.92),cl2=(.6,.65,.8),clouds=.52,stars=0,glow=(1,.6,.3),ge=1.):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N_=N(t);v=N_.n('ShaderNodeTexCoord').outputs['Generated'];x=N_.n('ShaderNodeSeparateXYZ',i={0:v}).outputs
    c=N_.mix(N_.ss(x[2],-.02,.22),hor,mid);c=N_.mix(N_.ss(x[2],.15,.75),c,top)
    sd=Vector((math.cos(sun_el)*math.sin(sun_az),math.cos(sun_el)*math.cos(sun_az),math.sin(sun_el)));dt=N_.n('ShaderNodeVectorMath',operation='DOT_PRODUCT',i={0:v,1:sd}).outputs['Value']
    gl=N_.math('POWER',N_.math('MAXIMUM',dt,0.),14.);c=N_.mix(N_.math('MULTIPLY',gl,.75),c,glow);c=N_.mix(N_.math('MULTIPLY',N_.math('POWER',N_.math('MAXIMUM',dt,0.),260.),ge),c,(sun_col[0]*3,sun_col[1]*3,sun_col[2]*3),'ADD')
    # Wolken auf Ebene projiziert
    iz=N_.math('DIVIDE',1.,N_.math('ADD',N_.math('MAXIMUM',x[2],0.),.12));P=N_.n('ShaderNodeCombineXYZ',i={0:N_.math('MULTIPLY',x[0],iz),1:N_.math('MULTIPLY',x[1],iz),2:0.}).outputs[0]
    q=N_.noise(P,.9,9,None,.58);cv=N_.ss(q,clouds,clouds+.2);q2=N_.noise(N_.n('ShaderNodeVectorMath',operation='ADD',i={0:P,1:(sd.x*.12,sd.y*.12,0)}).outputs[0],.9,9,None,.58)
    li=N_.ss(N_.math('SUBTRACT',q,q2),-.05,.09);cc=N_.mix(li,cl2,cl);cv=N_.math('MULTIPLY',cv,N_.ss(x[2],.0,.12));c=N_.mix(N_.math('MULTIPLY',cv,.92),c,cc)
    if stars:
        vo=N_.n('ShaderNodeTexVoronoi',i={'Vector':v,'Scale':150.}).outputs[0];s_=N_.math('MULTIPLY',N_.ss(vo,.09,.03),N_.math('MULTIPLY',N_.ss(x[2],.03,.3),N_.math('SUBTRACT',1.,cv)));c=N_.mix(s_,c,(stars,stars,stars*1.1),'ADD')
    bg=N_.n('ShaderNodeBackground',i={0:c,1:stren});o=N_.n('ShaderNodeOutputWorld');t.links.new(bg.outputs[0],o.inputs[0])
    if sun_e:
        l=bpy.data.lights.new('sonne','SUN');l.energy=sun_e;l.color=sun_col;l.angle=size;a=bpy.data.objects.new('sonne',l);sc.collection.objects.link(a);a.rotation_mode='QUATERNION';a.rotation_quaternion=sd.to_track_quat('Z','Y')
    return sd
def licht(p,e,col,r=.3):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);sc.collection.objects.link(o);o.location=p;return o
# ---------- Dorf ----------
def namen():
    r=[x['name'] for x in csv.DictReader(open(PROJ+'/../../muscheltal/daten/einwohner.csv'))];r=[x.strip().lstrip('@') for x in r];return [x for x in r if 4<len(x)<14 and x.replace('_','').replace('.','').isalnum()]
def dorf(signs=None,rs=40,tufts=None,rt=30,keep=None,H=None):
    H=H or [hut(False,1),hut(True,2),hut(False,3)];NM=namen();random.Random(5).shuffle(NM);k=0;RR=random.Random(9);pos=[]
    sm_=None
    for i in range(-5,6):
        for j in range(-6,7):
            for a in range(4):
                for b_ in range(3):
                    x=i*PX+PX/2+(a-1.5)*6.7;y=j*PY+PY/2+(b_-1)*7.2;r=math.hypot(x,y)
                    if r<PLAZA+6 or r/rad(math.atan2(y,x))>.84 or (keep and not keep(x,y)):continue
                    w=RR.uniform(-.06,.06);s=RR.uniform(.95,1.06);ob(RR.choice(H),T(x,y,1,0,0,w,s));pos.append((x,y));k+=1
                    if signs and math.hypot(x-signs[0],y-signs[1])<rs:
                        s1,s2=sign(NM[k%len(NM)],FI) if sm_ is None else (sm_,text('@'+NM[k%len(NM)],FI,.34,.012,2.3,'#3a2410'));sm_=s1;ob(s1,T(x+1.75,y-3.05,1,0,0,w));ob(s2,T(x+1.75,y-3.05-.06,1.62,math.pi/2,0,w))
    return pos
def frei(x,y):
    dx=abs((x+PX/2)%PX-PX/2);dy=abs((y+PY/2)%PY-PY/2);return min(dx,dy)>PW/2+.5 and math.hypot(x,y)>PLAZA+1.5 and math.hypot(x,y)/rad(math.atan2(y,x))<.86
def gras(c,r,dens=1.,seed=3):
    TT=[tuft(k,260 if r<40 else 160,1.5,.27) for k in range(4)];RR=random.Random(seed);m=int(r*r*3.1/5*dens)
    for _ in range(m):
        a=RR.random()*6.283;q=r*math.sqrt(RR.random());x,y=c[0]+q*math.cos(a),c[1]+q*math.sin(a)
        if frei(x,y) and frei(x+1.2,y) and frei(x-1.2,y) and frei(x,y+1.2) and frei(x,y-1.2):ob(RR.choice(TT),T(x,y,1,0,0,RR.random()*6.28,RR.uniform(.8,1.15)))
def platz():
    p,t=palace(FT);ob(p,T(0,4,1));ob(t,T(0,4-7.62,3.6,math.pi/2))
    f=fountain();
    for s in(-1,1):ob(f,T(s*19,-17,1));ob(bed_(),T(s*28,-20,1,0,0,s*.35))
    l=lantern()
    for k in range(24):a=k/24*math.tau+.13;ob(l,T(40.5*math.cos(a),40.5*math.sin(a),1,s=1.15))
    g=G();cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
    for k in range(24):
        a0,a1=k/24*math.tau+.13,(k+1)/24*math.tau+.13;p0=Vector((40.5*math.cos(a0),40.5*math.sin(a0),4.6));p1=Vector((40.5*math.cos(a1),40.5*math.sin(a1),4.6));P=[p0.lerp(p1,t/10)-Vector((0,0,4*1.1*t/10*(1-t/10))) for t in range(11)];g.tube(P,.05,'leaf','#2c8038',6)
        for t in range(1,10):g.ell(P[t]-Vector((0,0,.1)),.11,'glow',cs[(t+k)%5],7)
    ob(g.mesh('girl'))
_b=[]
def bed_():
    if not _b:_b.append(bed())
    return _b[0]
def laternen(near=None):
    l=lantern();o=[]
    for i in range(-4,5):
        for j in range(-5,6):
            x,y=i*PX+PW/2+.4,j*PY+PW/2+.4;r=math.hypot(x,y)
            if r>PLAZA+3 and r/rad(math.atan2(y,x))<.84:
                ob(l,T(x,y,1))
                if near and math.hypot(x-near[0],y-near[1])<near[2]:licht((x,y,3.9),60*NIGHT[0]+1,(1.,.6,.25),.2)
_sk=[]
def strandkram():
    if not _sk:
        for c in('#ffb3c6','#fff0dc','#f3c08a'):
            g=G();[g.tube([(0,0,.03),(.10*math.sin((q-3)*.30),.11*math.cos((q-3)*.30),.055)],[.010,.022],'shell',V(c,.1),7) for q in range(7)];g.ell((0,-.004,.028),(.035,.022,.022),'shell',c,8);_sk.append(g.mesh('muschel'))
        g=G();[g.tube([(0,0,.03),(.075*math.cos(q*1.2566),.075*math.sin(q*1.2566),.035),(.15*math.cos(q*1.2566),.15*math.sin(q*1.2566),.02)],[.040,.030,.008],'stone','#ff8552',8) for q in range(5)];_sk.append(g.mesh('stern'))
        g=G();[g.ell((R.uniform(-.2,.2),R.uniform(-.2,.2),.02),(R.uniform(.03,.08),R.uniform(.03,.07),R.uniform(.02,.045)),'stone',V('#b9ab98',.2),9) for _ in range(6)];_sk.append(g.mesh('kiesel'))
        g=G();g.tube([(-.45,0,.05),(-.1,.05,.08),(.25,-.03,.06),(.5,.06,.12)],[.05,.06,.045,.015],'wood','#b39a7c',8);g.tube([(.05,.02,.08),(.16,.18,.17)],[.03,.01],'wood','#b39a7c',6);_sk.append(g.mesh('treibholz'))
        for sd in(1,2):
            g=G();[g.add([(x:=R.gauss(0,.10),y:=R.gauss(0,.10),0),(x+.018,y,0),(x+R.gauss(0,.16),y+R.gauss(0,.16),l:=R.uniform(.25,.55))],[(0,1,2)],'leaf',[(.10,.16,.05),(.10,.16,.05),(.42,.52,.18)]) for _ in range(70)];_sk.append(g.mesh('duenengras'))
    return _sk
def strand(rng,cnt,seed=2,exclude=None,smin=.85,smax=1.25):
    PP=[palm(8,k) for k in(1,2,3)];BB=bush(1);RR=random.Random(seed)
    for k in range(cnt):
        a=rng[0]+(rng[1]-rng[0])*(k+RR.random()*.7)/cnt;r=rad(a)*RR.uniform(.875,.945);x,y=r*math.cos(a),r*math.sin(a)
        if exclude and exclude(x,y):continue
        ob(RR.choice(PP),T(x,y,hoehe(x,y)-.15,RR.uniform(-.08,.08),RR.uniform(-.08,.08),RR.random()*6.28,RR.uniform(smin,smax)))
        for _ in range(9):
            u,v=x+RR.gauss(0,3.2),y+RR.gauss(0,3.2);ru=math.hypot(u,v)/rad(math.atan2(v,u))
            if .872<ru<.985:ob(RR.choice(strandkram()),T(u,v,hoehe(u,v)+.0,RR.uniform(-.2,.2),RR.uniform(-.2,.2),RR.random()*6.28,RR.uniform(.7,1.5)))
        if RR.random()<.6:ob(BB,T(x+RR.uniform(-2,2),y+RR.uniform(-2,2),hoehe(x,y)-.05,0,0,RR.random()*6,RR.uniform(.7,1.3)))
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);sc.collection.objects.link(co);sc.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=32;cam.clip_end=9000;cam.clip_start=.05
def shake(t,a=.02,s=0):return Vector([a*noise.noise(Vector((t*.9,s+k*7.3,1.7))) for k in range(3)])
def fahrt(fn,lens=28,f=None,dof=None):
    cam.lens=lens
    for i in range(-1,n+1):
        t=i/FPS;e,z=fn(t/((n-1)/FPS));key(co,i,look(Vector(e)+shake(t),Vector(z)+shake(t,.03,5)))
        if dof:cam.dof.use_dof=True;cam.dof.aperture_fstop=dof[0];cam.dof.focus_distance=dof[1](t) if callable(dof[1]) else dof[1];cam.dof.keyframe_insert('focus_distance',frame=i)
ANZ[0]=int(os.environ.get('HAARE','22000'));EXPO=0.;HOOK=[]
exec(open(HIER+'/shot_'+SHOT[0]+'.py').read())
# ---------- Rendern ----------
r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';r.resolution_x=1080;r.resolution_y=int(os.environ.get('HOCH','1920'));r.resolution_percentage=PCT;r.fps=FPS
c=sc.cycles;c.samples=SPP;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.adaptive_min_samples=3;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.denoising_prefilter='FAST'
c.max_bounces=3;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=26 if SHOT=='c2' else 8;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False;c.use_light_tree=True;c.blur_glossy=1.
r.use_persistent_data=True;r.use_motion_blur=True;r.motion_blur_shutter=.12 if SHOT=='z1' else .45;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=EXPO
r.image_settings.file_format='PNG';r.image_settings.color_depth='16';os.makedirs(OUT,exist_ok=True)
sc.view_layers[0].use_pass_mist=False
[setattr(m.cycles,'emission_sampling','NONE') for m in bpy.data.materials]
print('OBJ',len(bpy.data.objects),'POLY',sum(len(m.polygons) for m in bpy.data.meshes),flush=True)
for f in range(F0,F1+1,STEP):
    p=f'{OUT}/{SHOT}_{f:04d}.png'
    if os.path.exists(p):continue
    t0=time.time();sc.frame_set(f);[h(f) for h in HOOK];r.filepath=p[:-4]+'_tmp.png';bpy.ops.render.render(write_still=True);os.rename(p[:-4]+'_tmp.png',p);print('BILD',SHOT,f,round(time.time()-t0,1),flush=True)
