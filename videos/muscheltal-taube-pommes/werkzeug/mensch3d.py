"""Figuren aus einem Guss: Hemd und Hose als durchgehende Netze mit Skelett (Hüfte, Taille, Schultern, Knie beugen weich), Turnschuhe mit Profilsohle.
Ersetzt human()/beuge() aus figuren3d/gelenk4; gleiche Gelenknamen, J['body'] dreht jetzt um die Taille statt um den Boden."""
from lib import *;from lib import _e;from haar3d import haar;from kopf3d import kopf,FERN;from mathutils.bvhtree import BVHTree;import figuren3d as _f
TAILLE=.70;_ske=[None]
def _guss(fn,vox,it=8):
    g=G();fn(g);o=ob(g.mesh('g'));m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.iterations=it;s.factor=.5
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);return me
def _pk(me):p=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',p);return p.reshape(-1,3)
def _farbe(me,c,mt):
    if len(me.color_attributes)==0:me.color_attributes.new('Col','FLOAT_COLOR','POINT')
    n=len(me.vertices);c=np.asarray(c,np.float32);c=np.tile(c[:3],(n,1)) if c.ndim==1 else c;me.color_attributes[0].data.foreach_set('color',np.concatenate([c,np.ones((n,1),np.float32)],1).astype(np.float32).ravel());me.materials.clear();me.materials.append(mt);me.polygons.foreach_set('material_index',[0]*len(me.polygons));return me
S_=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def _stoff():
    """Stoff mit Webstruktur und weichen Falten"""
    if 'stoff' in _km:return _km['stoff']
    m,n,b,o=newmat('stoff');P=n.n('ShaderNodeTexCoord').outputs['Object'];c=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];mp=n.n('ShaderNodeMapping',i={'Vector':P,'Scale':(1.,1.,2.2)}).outputs[0];fa=n.noise(mp,5.5,3);we=n.noise(P,190.,2)
    n.set(b,'Base Color',n.mix(n.ss(fa,.30,.62),n.mix(1.,c,(.80,.78,.80),'MULTIPLY'),c));n.set(b,'Roughness',.88);n.set(b,'Sheen Weight',.45);n.set(b,'Normal',n.bump(we,.22,.002,n.bump(fa,.55,.022)));_km['stoff']=m;return m
_km={}
PHI=math.radians(58)   # Bindehaltung: Ärmel abgespreizt modelliert, damit er nicht mit dem Rumpf verschmilzt
def _ab(s):P=T(s*.185,0,1.05);return P@T(0,0,0,0,-s*PHI,0)@P.inverted()
def _av(s,p):return tuple(_ab(s)@Vector(p))
KN=['becken','brust','beinL','beinR','knieL','knieR','armL','armR','ellL','ellR']
def _skelett(root,Z):
    if _ske[0] is None:
        a=bpy.data.armatures.new('ske');o=bpy.data.objects.new('ske',a);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
        for k in KN:b=a.edit_bones.new(k);p=Vector(Z[k][1]);b.head=p;b.tail=p+Vector((0,.05,0));b.roll=0
        for k in('armL','armR','ellL','ellR'):b=a.edit_bones[k];b.matrix=_ab(-1 if k[-1]=='L' else 1)@Matrix.Translation(Vector(Z[k][1]))@(T().to_3x3().to_4x4())
        bpy.ops.object.mode_set(mode='OBJECT');_ske[0]=a
    else:o=bpy.data.objects.new('ske',_ske[0]);bpy.context.scene.collection.objects.link(o)
    o.parent=root;o.hide_render=True;bpy.context.view_layer.update()
    for k in KN:
        c=o.pose.bones[k].constraints.new('COPY_TRANSFORMS');c.target=Z[k][0]
        if k=='becken':c.influence=.30
    return o
def _haut(me,ske,W,root):
    o=ob(me,None,root);n=len(me.vertices)
    for k,w in W.items():
        vg=o.vertex_groups.new(name=k);w=np.round(np.clip(w,0,1),3)
        for q in np.unique(w):
            if q>0:vg.add(np.where(w==q)[0].tolist(),float(q),'REPLACE')
    m=o.modifiers.new('ske','ARMATURE');m.object=ske;m.use_deform_preserve_volume=True;return o
def _wo(p):   # Gewichte Oberteil
    x,y,z=p.T;W={};br=S_(.70,.94,z);rest=np.ones(len(p));o=np.array(_av(1,(.150,0,1.045)));e_=np.array(_av(1,(.232,-.006,.850)));d=(e_-o)/np.linalg.norm(e_-o)
    for s,k in((-1,'L'),(1,'R')):q=np.stack([x*s,y,z],1)-o;t=q@d;pe=np.linalg.norm(q-t[:,None]*d,axis=1);v=S_(-.035,.065,t)*S_(.125,.078,pe)*(x*s>.05);e=v*S_(.135,.195,t)*.45;W['arm'+k]=v-e;W['ell'+k]=e;rest=rest-v
    W['brust']=rest*br;W['becken']=rest*(1-br);return W
def _wh(p):   # Gewichte Hose
    x,y,z=p.T;W={};rest=np.ones(len(p));b=S_(.665,.50,z+.10*np.clip(y,0,1));kn=S_(.375,.285,z)
    for s,k in((-1,'L'),(1,'R')):v=b*S_(-.030,.030,x*s);W['bein'+k]=v*(1-kn);W['knie'+k]=v*kn;rest=rest-v
    W['becken']=np.clip(rest,0,1);return W
def _ring(g,f,n,t,c,mt='cloth',seg=6):g.tube([f(q/n*math.tau) for q in range(n)],t,mt,c,seg,closed=True)
_sch={}
def schuh(farbe,s):
    """Turnschuh; Ursprung Knöchelachse am Boden (z=0 = Sohle), Blick -Y"""
    k=(farbe,s)
    if k in _sch:return _sch[k]
    H=_guss(lambda g:(g.ell((0,-.118,.050),(.056,.064,.040),'cloth','#fff',28),g.ell((0,-.055,.062),(.052,.080,.044),'cloth','#fff',28),g.ell((0,.030,.066),(.047,.060,.050),'cloth','#fff',28),g.tube([(0,.020,.07),(0,.016,.125)],[.050,.052],'cloth','#fff',24)),.0065,6);p=_pk(H);w=np.tile(C('#fbfaf6'),(len(p),1));fc=np.array(C(farbe));x,y,z=p.T;w[(y>.045)|((np.abs(x)>.030)&(np.abs(y+.045-.55*(z-.06))<.013)&(z<.095))]=fc;w[z>.112]=fc*.75;w[y<-.150]=np.array(C('#ece7dc'));_farbe(H,w,mat('cloth'))
    g=G();N_=44
    def um(f):
        P=[]
        for q in range(N_):a=q/N_*math.tau;sn,cs=math.sin(a),math.cos(a);y=-.040+.140*sn;W=.047+.013*sm(.03,-.11,y)-.006*math.exp(-((y-.005)/.035)**2);xx=W*math.copysign(abs(cs)**.72,cs)*f+s*.006*sm(-.02,-.14,y);P.append((xx,-.040+(y+.040)*(1+(f-1)*.45)))
        return P
    Lz=[(.90,.0045,'#c58a45'),(.985,.0060,'#c58a45'),(1.03,.0125,'#c58a45'),(1.035,.0130,'#fffdf7'),(1.045,.027,'#fffdf7'),(1.03,.038,'#fffdf7'),(.95,.042,'#fffdf7')];vs=[];co=[]
    for f,z_,c in Lz:vs+=[(x_,y_,z_+.010*sm(-.10,-.19,y_)) for x_,y_ in um(f)];co+=[C(c)]*N_
    F=[(i*N_+j,(i*N_+(j+1)%N_),(i+1)*N_+(j+1)%N_,(i+1)*N_+j) for i in range(len(Lz)-1) for j in range(N_)]+[tuple(range(N_))[::-1],tuple((len(Lz)-1)*N_+j for j in range(N_))];g.add(vs,F,'matte',co)
    for q in range(17):   # Profil: Fischgrät
        y=-.165+q*.0150;W=(.047+.013*sm(.03,-.11,y)-.006*math.exp(-((y-.005)/.035)**2))*.80*math.sqrt(max(.1,1-((y+.040)/.150)**4))
        if abs(y-.012)<.012:continue
        zz=.0040+.010*sm(-.10,-.19,y);g.tube([(-W,y+.006,zz),(-W*.33,y-.006,zz),(W*.33,y+.006,zz),(W,y-.006,zz)],.0036,'matte','#8a5a28',5)
    g.tube([(sg_*.0001+x_,y_,z_) for sg_,(x_,y_,z_) in zip([0]*N_,[(a,b,.0205) for a,b in um(1.052)])],.0026,'matte',farbe,5,closed=True)
    g.ell((0,-.052,.108),(.026,.052,.012),'cloth','#ffffff',16,(.52,0,0));[g.tube([(-.030,-.092+.020*q,.092+.0095*q),(0,-.094+.020*q,.099+.0105*q),(.030,-.092+.020*q,.092+.0095*q)],.0042,'cloth',farbe,6) for q in range(4)]
    for sg_ in(-1,1):g.tube([(0,-.036,.131),(sg_*.022,-.052,.139),(sg_*.031,-.066,.128),(sg_*.012,-.046,.130)],.0034,'cloth',farbe,5)
    _sch[k]=(H,g.mesh('sohle'));return _sch[k]
_hd={}
def _unterarm(s,sk):
    """Unterarm mit Hand, Ursprung Ellbogen"""
    k=(s,sk)
    if k in _hd:return _hd[k]
    def f(g):
        g.tube([(0,0,.020),(s*.004,-.008,-.08),(s*.008,-.030,-.185),(s*.008,-.040,-.220)],[.043,.0415,.0335,.032],'skin',sk,20);g.ell((s*.008,-.046,-.246),(.029,.040,.042),'skin',sk,20)
        for q in range(4):y=-.046+(q-1.5)*.0215;l=(.050,.058,.056,.044)[q];g.tube([(s*.008,y,-.262),(s*.009,y-.003,-.262-l*.55),(s*.001,y-.008,-.262-l)],[.0125,.0120,.0100],'skin',sk,12)
        g.tube([(s*.000,-.070,-.232),(-s*.014,-.090,-.250),(-s*.020,-.095,-.272)],[.0145,.0130,.0105],'skin',sk,12)
    me=_guss(f,.0052,3);_hd[k]=_farbe(me,C(sk),mat('skin'));return me
def human(par,sk='#f0b98d',hair='#4a2a17',shirt='#ff5d8f',pants='#2f6fb5',long=False,hat=False,scale=1.,wer=None):
    """Figur ~1,55 m, Blick nach -Y. Gelenke: root, body (Taille), head, armL/R, legL/R, k_* (Ellbogen/Knie)"""
    root=_e(T(s=scale),par);J={'root':root};R.seed(hash(shirt+hair)%999);sh=C(shirt);hell=tuple(min(1,q*1.25+.10) for q in sh);dk=tuple(q*.62 for q in sh);pc=C(pants);pd=tuple(q*.66 for q in pc)
    hu=_e(T(0,0,TAILLE),root);bd=_e(T(),hu);J['body']=bd;b=_e(T(0,0,-TAILLE),bd);J['rumpf']=b;bk=_e(T(0,0,.62),b);Z={'becken':(bk,(0,0,.62)),'brust':(b,(0,0,0))}
    for s,nm in((-1,'L'),(1,'R')):
        a=_e(T(s*.185,0,1.05),b);J['arm'+nm]=a;l=_e(T(s*.09,0,.62),root);J['leg'+nm]=l;e=_e(T(s*.047,0,-.21),a);J['k_arm'+nm]=(e,s*.047,-.21);k=_e(T(0,0,-.30),l);J['k_leg'+nm]=(k,0,-.30);Z['arm'+nm]=(a,(s*.185,0,1.05));Z['ell'+nm]=(e,(s*.232,0,.84));Z['bein'+nm]=(l,(s*.09,0,.62));Z['knie'+nm]=(k,(s*.09,0,.32))
    ske=_skelett(root,Z)
    def ot(g):
        g.ell((0,0,.985),(.168,.142,.150),'cloth','#fff',36);g.ell((0,-.006,.840),(.166,.150,.170),'cloth','#fff',36);g.ell((0,0,.735),(.178,.158,.052),'cloth','#fff',36);g.tube([(0,0,1.08),(0,0,1.150)],[.110,.070],'cloth','#fff',28)
        for s in(-1,1):g.ell((s*.135,0,1.055),(.075,.080,.062),'cloth','#fff',24);g.tube([_av(s,(s*.150,0,1.045)),_av(s,(s*.205,-.002,.935)),_av(s,(s*.232,-.006,.850))],[.066,.064,.063],'cloth','#fff',24)
    me=_guss(ot,.0125,7);p=_pk(me);c=np.tile(sh,(len(p),1));mo=R.randrange(3)
    if mo==0:
        for z_ in(.86,.90,.94,.98):c[(np.abs(p[:,2]-z_)<.0095)&(np.abs(p[:,0])<.19)]=C('#fffaf0')
    _farbe(me,c,_stoff());_haut(me,ske,_wo(p),root);bv=BVHTree.FromPolygons([tuple(v) for v in p],[tuple(q.vertices) for q in me.polygons])
    def fr(x,z,o=.003):h=bv.ray_cast(Vector((x,-1,z)),Vector((0,1,0)));return (x,(h[0].y if h[0] else -.15)-o,z)
    def rund(z,o):
        P=[]
        for q in range(36):a=q/36*math.tau;d=Vector((math.cos(a),math.sin(a),0));h=bv.ray_cast(Vector((0,0,z))+d,-d);P.append(tuple((h[0] if h[0] else Vector((0,0,z))+d*.17)+d*o))
        return P
    g=G();[g.tube(rund(z_,.0005),.0052,'cloth',hell if z_>.72 else dk,6,closed=True) for z_ in(.712,.732)];_ring(g,lambda a:(.075*math.cos(a),.070*math.sin(a)-.002,1.150),22,.016,hell,seg=8)
    if mo==1:
        for z_ in(.86,.94,1.02):g.ell(fr(0,z_,.002),(.012,.007,.012),'eye','#fffaf0',10)
        g.tube([fr(.052,.985),fr(.052,.925),fr(.085,.910),fr(.118,.925),fr(.118,.985),fr(.052,.985)],.0045,'cloth',dk,6)
    elif mo==2:
        for q in range(5):g.tube([fr(0,.945,.004),fr(.050*math.sin((q-2)*.42),.945+.064*math.cos((q-2)*.42),.004)],[.007,.0125],'shell','#ffe2ec',7)
        g.ell(fr(0,.942,.003),(.024,.010,.014),'shell','#ffc6d8',10)
    for s in(-1,1):g.tube([_av(s,(s*.2335+.0635*math.cos(q/22*math.tau)*.97,-.006+.0635*math.sin(q/22*math.tau),.846+s*.0265*math.cos(q/22*math.tau))) for q in range(22)],.0080,'cloth',hell,7,closed=True)
    me=g.mesh('zier');_haut(me,ske,_wo(_pk(me)),root)
    g=G();g.tube([(0,0,1.10),(0,.004,1.26)],[.056,.054],'skin',sk,18);ob(g.mesh('hals'),None,b)
    def ho(g):
        g.ell((0,.004,.655),(.166,.146,.085),'cloth','#fff',36);g.ell((0,.004,.600),(.165,.140,.075),'cloth','#fff',32)
        for s in(-1,1):g.ell((s*.072,.050,.590),(.086,.092,.088),'cloth','#fff',26);g.tube([(s*.084,.002,.60),(s*.093,-.004,.46),(s*.094,-.002,.34),(s*.093,0,.262)],[.090,.078,.072,.074],'cloth','#fff',26)
    me=_guss(ho,.0115,5);p=_pk(me);c=np.tile(pc,(len(p),1));x,y,z=p.T;na=(np.abs(np.abs(x)-.150)<.0045)&(np.abs(y)<.05)&(z<.60);c[na]=pd;c[z<.275]=pd;_farbe(me,c,_stoff());_haut(me,ske,_wh(p),root);bv=BVHTree.FromPolygons([tuple(v) for v in p],[tuple(q.vertices) for q in me.polygons])
    g=G()
    for s in(-1,1):
        _ring(g,lambda a:(s*.093+.0765*math.cos(a),.0765*math.sin(a),.268),24,.0085,pd,seg=7);g.tube([fr(s*.060,.655),fr(s*.095,.628),fr(s*.128,.610)],.0042,'cloth',pd,5);g.tube([fr(s*.012,.690,.006),fr(s*.026,.655,.010),fr(s*.020,.605,.008)],.0052,'cloth','#fffaf0',6);g.ell(fr(s*.020,.600,.008),(.0075,.0075,.011),'cloth','#fffaf0',8)
    g.tube([fr(0,.66,.001),fr(0,.60,.001),fr(0,.555,.001)],.0032,'cloth',pd,5);me=g.mesh('hzier');_haut(me,ske,_wh(_pk(me)),root)
    h=_e(T(0,0,1.2),b);J['head']=h;kopf(J,h,sk,hair,long,wer)
    if hat:g=G();g.lathe([(.29,.40),(.30,.43),(.30,.47),(.28,.49)],'snowm','#ffffff',24);g.tube([(0,0,.46),(0,.02,.6),(.05,.08,.72),(.16,.14,.74)],[.275,.2,.11,.05],'cloth','#d3203a',20);g.ell((.2,.16,.71),.06,'snowm','#ffffff',12);ob(g.mesh('head'),T(0,.004,.030,0,0,0,(.90,.95,.97)),h)
    haar(h,hair,long,hat,R.randrange(9999),2200 if FERN[0] else None)
    for s,nm in((-1,'L'),(1,'R')):
        ob(_unterarm(s,sk),None,J['k_arm'+nm][0]);g=G();g.tube([(s*.004,0,-.06),(s*.030,0,-.14),(s*.047,0,-.21)],[.044,.044,.0435],'skin',sk,20);g.ell((s*.047,0,-.21),(.0445,.0450,.0445),'skin',sk,20);ob(g.mesh('oarm'),None,J['arm'+nm]);k=J['k_leg'+nm][0]
        if s<0:g=G();_ring(g,lambda a:(s*.008+.0375*math.cos(a),-.028+.0375*math.sin(a),-.178),18,.0075,'#ffcf3f','gold',7);ob(g.mesh('band'),None,J['k_armL'][0])
        g=G();g.ell((0,0,0),(.052,.052,.052),'skin',sk,18);g.tube([(0,0,0),(0,.012,-.075),(0,.006,-.150),(0,.012,-.225)],[.050,.052,.042,.036],'skin',sk,18);g.tube([(0,.010,-.165),(0,.014,-.245)],[.0425,.0415],'cloth','#fbf8f0',18);_ring(g,lambda a:(.042*math.cos(a),.010+.042*math.sin(a),-.168),20,.0055,'#fbf8f0');_ring(g,lambda a:(.0425*math.cos(a),.011+.0425*math.sin(a),-.188),20,.0040,shirt);ob(g.mesh('wade'),None,k)
        fu=_e(T(0,0,-.265),k);J['fu'+nm]=fu;A,B=schuh(shirt,s);ob(A,T(0,0,-.055),fu);ob(B,T(0,0,-.055),fu)
    return J
_f.human=human
