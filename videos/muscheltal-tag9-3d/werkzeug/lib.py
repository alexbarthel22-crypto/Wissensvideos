"""Geometrie- und Material-Baukasten für den Muschel-Tal-3D-Film (Blender/bpy, Cycles)."""
import bpy,math,random
import numpy as np
from mathutils import Vector,Matrix,Euler,noise
R=random.Random(7)
MATS=['matte','wood','straw','leaf','gold','shell','glow','win','skin','stone','eye','cloth','snowm','spray','needle']
def hx(h,g=2.2):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(q*2 for q in h);return tuple((int(h[i:i+2],16)/255)**g for i in(0,2,4))
def C(c): return hx(c) if isinstance(c,str) else c
def T(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1):
    s=(s,)*3 if isinstance(s,(int,float)) else s
    return Matrix.LocRotScale(Vector((x,y,z)),Euler((rx,ry,rz)),Vector(s))
class G:
    def __init__(s): s.v=[];s.f=[];s.m=[];s.c=[];s.sm=[];s.M=Matrix()
    def add(s,vs,fs,mat,col,sm=True):
        o=len(s.v);s.v+=[tuple(s.M@Vector(p)) for p in vs]
        if isinstance(col,list): s.c+=col
        else: s.c+=[C(col)]*len(vs)
        k=MATS.index(mat)
        s.f+=[tuple(i+o for i in f) for f in fs];s.m+=[k]*len(fs);s.sm+=[sm]*len(fs)
    def box(s,c,d,mat,col,b=.04,rz=0):
        hx_,hy,hz=[a/2 for a in d];b=min(b,hx_*.9,hy*.9,hz*.9);vs=[];ix={}
        ro=Matrix.Rotation(rz,3,'Z')
        for i,(sx,sy,sz) in enumerate([(a,e,g) for a in(-1,1) for e in(-1,1) for g in(-1,1)]):
            for k,q in enumerate([(sx*hx_,sy*(hy-b),sz*(hz-b)),(sx*(hx_-b),sy*hy,sz*(hz-b)),(sx*(hx_-b),sy*(hy-b),sz*hz)]):
                ix[(sx,sy,sz,k)]=len(vs);vs.append(tuple(ro@Vector(q)+Vector(c)))
        F=[]
        for k in range(3):
            for sg in(-1,1):
                o=[a for a in range(3) if a!=k];q=[]
                for e,g in[(-1,-1),(1,-1),(1,1),(-1,1)]:
                    t=[0,0,0];t[k]=sg;t[o[0]]=e;t[o[1]]=g;q.append(ix[(*t,k)])
                F.append(q)
            for e in(-1,1):
                for g in(-1,1):
                    o=[a for a in range(3) if a!=k];q=[]
                    for ax,kk in[(-1,0),(1,0),(1,1),(-1,1)]:
                        t=[0,0,0];t[k]=ax;t[o[0]]=e;t[o[1]]=g;q.append(ix[(*t,o[kk])])
                    F.append(q)
        for sx in(-1,1):
            for sy in(-1,1):
                for sz in(-1,1): F.append([ix[(sx,sy,sz,k)] for k in range(3)])
        s.add(vs,F,mat,col,False)
    def lathe(s,pr,mat,col,seg=32,c=(0,0,0),sm=True):
        vs=[];F=[];n=len(pr)
        for r,z in pr:
            for j in range(seg):
                a=j/seg*math.tau;vs.append((c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]+z))
        for i in range(n-1):
            for j in range(seg):
                k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
        if pr[0][0]>1e-4:F.append(tuple(range(seg))[::-1])
        if pr[-1][0]>1e-4:F.append(tuple((n-1)*seg+j for j in range(seg)))
        s.add(vs,F,mat,col,sm)
    def ell(s,c,r,mat,col,seg=20,rot=(0,0,0)):
        r=(r,)*3 if isinstance(r,(int,float)) else r;ro=Euler(rot).to_matrix();vs=[];F=[];n=max(6,seg//2)
        for i in range(n+1):
            p=math.pi*i/n
            for j in range(seg):
                a=j/seg*math.tau;vs.append(tuple(Vector(c)+ro@Vector((r[0]*math.sin(p)*math.cos(a),r[1]*math.sin(p)*math.sin(a),-r[2]*math.cos(p)))))
        for i in range(n):
            for j in range(seg):
                k=(j+1)%seg;F.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
        s.add(vs,F,mat,col)
    def tube(s,pts,rad,mat,col,seg=10,cap=True,closed=False):
        P=[Vector(p) for p in pts];n=len(P);rad=[rad]*n if isinstance(rad,(int,float)) else rad;vs=[];F=[];u=None
        for i,p in enumerate(P):
            t=(P[(i+1)%n]-P[i-1]) if closed else P[min(i+1,n-1)]-P[max(i-1,0)]
            t.normalize()
            if u is None:u=t.orthogonal().normalized()
            u=(u-t*u.dot(t));u=u.normalized() if u.length>1e-6 else t.orthogonal().normalized();w=t.cross(u)
            for j in range(seg):
                a=j/seg*math.tau;vs.append(tuple(p+(u*math.cos(a)+w*math.sin(a))*rad[i]))
        for i in range(n if closed else n-1):
            q=(i+1)%n
            for j in range(seg):
                k=(j+1)%seg;F.append((i*seg+j,i*seg+k,q*seg+k,q*seg+j))
        if cap and not closed:F+=[tuple(range(seg))[::-1],tuple((n-1)*seg+j for j in range(seg))]
        s.add(vs,F,mat,col)
    def mesh(s,name):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f)
        for m in MATS:me.materials.append(mat(m))
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',s.sm)
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array([(*c[:3],1) for c in s.c],dtype=np.float32).ravel())
        me.update();return me
def ob(me,M=None,par=None,name=None):
    o=bpy.data.objects.new(name or me.name,me);bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    if M is not None:o.matrix_local=M if par else M;o.matrix_basis=M
    return o
def _e(M=None,par=None):
    o=bpy.data.objects.new('E',None);bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    if M is not None:o.matrix_basis=M
    return o
_m={};NIGHT=[0.]
class N:
    """kleiner Node-Helfer"""
    def __init__(s,tree): s.t=tree;s.L=tree.links
    def n(s,typ,**k):
        x=s.t.nodes.new(typ)
        ins=k.pop('i',{})
        for a,b in k.items():setattr(x,a,b)
        for a,b in ins.items():s.set(x,a,b)
        return x
    def set(s,x,a,b):
        so=x.inputs[a]
        if hasattr(b,'is_output'):s.L.new(b,so)
        else:so.default_value=(*b,1) if (isinstance(b,tuple) and len(b)==3 and so.type=='RGBA') else b
    def math(s,op,a,b=0.,c=0.,cl=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=cl,i={0:a,1:b});
        if op in('MULTIPLY_ADD','SMOOTH_MIN'):s.set(x,2,c)
        return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode);s.set(x,0,f);s.set(x,6,a);s.set(x,7,b);return x.outputs[2]
    def noise(s,vec,sc,det=3,w=None,ro=.55):
        x=s.n('ShaderNodeTexNoise',i={'Scale':float(sc),'Detail':float(det),'Roughness':ro})
        if w is not None:x.noise_dimensions='4D';s.set(x,'W',w)
        if vec is not None:s.set(x,'Vector',vec)
        return x.outputs[0]
    def ss(s,x,a,b):
        return s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP',i={0:x,1:a,2:b}).outputs[0]
    def bump(s,h,st,d=.05,nrm=None):
        x=s.n('ShaderNodeBump',i={'Strength':st,'Distance':d,'Height':h})
        if nrm:s.set(x,'Normal',nrm)
        return x.outputs[0]
def newmat(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();n=N(t)
    b=n.n('ShaderNodeBsdfPrincipled');o=n.n('ShaderNodeOutputMaterial');t.links.new(b.outputs[0],o.inputs[0]);return m,n,b,o
def mat(k):
    if k in _m:return _m[k]
    m,n,b,o=newmat(k);_m[k]=m
    col=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];P=n.n('ShaderNodeTexCoord').outputs['Object'];S=lambda a,v:n.set(b,a,v)
    rnd=n.n('ShaderNodeObjectInfo').outputs['Random']
    if k=='wood':
        mp=n.n('ShaderNodeMapping',i={'Vector':P,'Scale':(9.,9.,1.1)}).outputs[0];q=n.noise(mp,2.5,6)
        S('Base Color',n.mix(n.ss(q,.3,.7),n.mix(1.,col,(.5,.42,.36),'MULTIPLY'),n.mix(1.,col,(1.25,1.2,1.1),'MULTIPLY')));S('Roughness',.62);S('Normal',n.bump(q,.55,.03))
    elif k=='straw':
        q=n.noise(P,6,4);v=n.n('ShaderNodeHueSaturation',i={'Value':n.math('MULTIPLY_ADD',rnd,.35,.82),'Color':col}).outputs[0]
        S('Base Color',n.mix(n.ss(q,.25,.75),n.mix(1.,v,(.6,.55,.45),'MULTIPLY'),v));S('Roughness',.7);S('Sheen Weight',.25)
    elif k in('leaf','needle'):
        q=n.noise(P,2.5,3);c=n.mix(n.ss(q,.3,.7),n.mix(1.,col,(.65,.75,.6),'MULTIPLY'),col);S('Base Color',c);S('Roughness',.42 if k=='leaf' else .7)
        tr=n.n('ShaderNodeBsdfTranslucent',i={'Color':n.mix(1.,c,(1.6,1.7,.7),'MULTIPLY')});mx=n.n('ShaderNodeMixShader',i={0:.3 if k=='leaf' else .12,1:b.outputs[0],2:tr.outputs[0]});n.L.new(mx.outputs[0],o.inputs[0])
    elif k=='gold':S('Base Color',n.mix(.7,(1.,.62,.18),col));S('Metallic',1.);S('Roughness',n.math('MULTIPLY_ADD',n.noise(P,3,3),.2,.13))
    elif k=='shell':
        S('Base Color',col);S('Roughness',.28);S('Coat Weight',.6);S('Coat Roughness',.08);S('Subsurface Weight',.18);S('Subsurface Radius',(.6,.3,.25));S('Normal',n.bump(n.noise(P,1.6,5),.12,.05))
    elif k=='glow':S('Base Color',col);S('Emission Color',col);S('Emission Strength',1.5+.5*NIGHT[0])
    elif k=='win':
        S('Base Color',n.mix(NIGHT[0],(.06,.2,.34),(.5,.28,.08)));S('Roughness',.08);S('Emission Color',(1.,.52,.16));S('Emission Strength',.15+2.6*NIGHT[0])
    elif k=='skin':S('Base Color',col);S('Roughness',.48);S('Subsurface Weight',.22);S('Subsurface Radius',(.08,.03,.02))
    elif k=='stone':
        q=n.noise(P,1.3,8);S('Base Color',n.mix(n.ss(q,.3,.75),n.mix(1.,col,(.78,.76,.74),'MULTIPLY'),col));S('Roughness',.75);S('Normal',n.bump(n.noise(P,7,6),.25,.03))
    elif k=='eye':S('Base Color',col);S('Roughness',.05);S('Coat Weight',1.)
    elif k=='cloth':S('Base Color',col);S('Roughness',.85);S('Sheen Weight',.4);S('Normal',n.bump(n.noise(P,60,2),.15,.004))
    elif k=='snowm':S('Base Color',(.86,.91,.98));S('Roughness',.6);S('Subsurface Weight',.3);S('Subsurface Radius',(.25,.3,.4));S('Normal',n.bump(n.noise(P,3,6),.3,.06))
    elif k=='spray':S('Base Color',(.85,.95,1.));S('Roughness',.1);S('Transmission Weight',.6);S('IOR',1.33);S('Emission Color',(.8,.93,1.));S('Emission Strength',.12)
    else:
        q=n.noise(P,4,4);S('Base Color',n.mix(n.ss(q,.2,.8),n.mix(1.,col,(.86,.85,.84),'MULTIPLY'),col));S('Roughness',.6)
    return m
def key(o,f,M):
    o.rotation_mode='QUATERNION';l,q,s=M.decompose()
    if '_q' in o:
        p=o['_q']
        if sum(a*b for a,b in zip(p,q))<0:q.negate()
    o['_q']=list(q);o.location=l;o.rotation_quaternion=q;o.scale=s
    for d in('location','rotation_quaternion','scale'):o.keyframe_insert(d,frame=f)
def look(eye,tgt,roll=0):
    e=Vector(eye);d=(Vector(tgt)-e).normalized();return Matrix.Translation(e)@d.to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
def sm(a,b,x):
    x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def catm(P,t):
    n=len(P)-1;x=min(max(t,0),.99999)*n;i=int(x);u=x-i;p=[Vector(P[max(0,min(n,i+k))]) for k in(-1,0,1,2)]
    return .5*((2*p[1])+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
