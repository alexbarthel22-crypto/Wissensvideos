exec(open(HIER+'/gemein.py').read());EXPO=.55;import lib;lib.NIGHT[0]=1.   # Standbild „Nachts zeigt Muschel-Tal seine Geheimnisse“
CX,CY=-4.,-113.3;AZ=math.atan2(8,-13)   # Blickrichtung aufs Meer
himmel(hx('#02051a'),hx('#0b1a58'),hx('#5b3aa8'),.25,AZ-.13,(.62,.78,1.),3.4,size=.03,stren=.62,glow=(.20,.30,.75),cl=(.40,.38,.72),cl2=(.07,.09,.26),clouds=.56,stars=4.5,ge=.0)
# Milchstraße: helles Band mit Staubwolken
wt_=sc.world.node_tree;N_=N(wt_);bg=[q for q in wt_.nodes if q.type=='BACKGROUND'][0];src=bg.inputs[0].links[0].from_socket;v=N_.n('ShaderNodeTexCoord').outputs['Generated']
F_=Vector((math.sin(AZ),math.cos(AZ),.45)).normalized();R_=F_.cross(Vector((0,0,1))).normalized();U_=R_.cross(F_);nn=(R_*.80+U_*.60).normalized()
dd=N_.math('ADD',N_.n('ShaderNodeVectorMath',operation='DOT_PRODUCT',i={0:v,1:nn}).outputs['Value'],-.10);dd=N_.math('ADD',dd,N_.math('MULTIPLY',N_.math('SUBTRACT',N_.noise(v,3.,5),.5),.16))
ba=N_.math('POWER',2.718,N_.math('MULTIPLY',N_.math('MULTIPLY',dd,dd),-55.));du=N_.ss(N_.noise(v,6.5,9,None,.62),.36,.66);hz=N_.ss(N_.n('ShaderNodeSeparateXYZ',i={0:v}).outputs[2],.03,.28)
k_=N_.math('MULTIPLY',N_.math('MULTIPLY',ba,du),hz);mc=N_.mix(N_.ss(N_.noise(v,2.4,4),.38,.62),(.30,.42,1.),(.95,.42,.85));c=N_.mix(N_.math('MULTIPLY',k_,.85),src,mc,'ADD')
st_=N_.n('ShaderNodeTexVoronoi',i={'Vector':v,'Scale':330.}).outputs[0];c=N_.mix(N_.math('MULTIPLY',N_.ss(st_,.16,.05),k_),c,(2.6,2.6,3.),'ADD');wt_.links.new(c,bg.inputs[0])
def leucht(name,col,st):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');o=t.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=st;t.links.new(e.outputs[0],o.inputs[0]);return m
insel();M_=meer(.55,wave=.8)
# Meeresleuchten: Schaumkronen und Wassersaum glühen türkis
nt=M_.data.materials[0].node_tree;b=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0];fo=b.inputs['Roughness'].links[0].from_node.inputs[0].links[0].from_socket
mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=6.;nt.links.new(fo,mu.inputs[0]);nt.links.new(mu.outputs[0],b.inputs['Emission Strength']);b.inputs['Emission Color'].default_value=(.01,.62,1.,1)
from mathutils.bvhtree import BVHTree
_me=[o for o in bpy.data.objects if o.data and o.data.name=='insel'][0].data;_B=BVHTree.FromPolygons([v.co for v in _me.vertices],[q.vertices for q in _me.polygons]);hoehe=lambda x,y:_B.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))[0].z
D=Vector((8,-13,0)).normalized();Q=Vector((-D.y,D.x,0));W_=lambda v,s:Vector((CX,CY,0))+D*v+Q*s   # vor, seitlich (+ = links im Bild)
# Mond
sd=Vector((math.cos(.25)*math.sin(AZ-.13),math.cos(.25)*math.cos(AZ-.13),math.sin(.25)))
me=bpy.data.meshes.new('mond');import bmesh;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=32,radius=265);bm.to_mesh(me);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
m=leucht('mond',(1.,.93,.78),1.7);N_=N(m.node_tree);P=N_.n('ShaderNodeTexCoord').outputs['Object'];c=N_.mix(N_.ss(N_.noise(P,.011,5),.40,.62),hx('#fff3d2'),hx('#b9ad9c'));m.node_tree.links.new(c,[q for q in m.node_tree.nodes if q.type=='EMISSION'][0].inputs[0]);me.materials.append(m);ob(me,Matrix.Translation(Vector((CX,CY,0))+sd*4200))
# Palmen als Rahmen, Lichterkette
PP=[palm(8,k) for k in(1,2,3)];BB=bush(1)
for v,s,q,rx,ry,k_,sc_ in((8.2,4.3,0,.08,.10,1.,.86),(9.5,-4.4,1,.05,-.12,3.,1.0),(13.,6.6,2,.0,.1,2.,1.)):p=W_(v,s);ob(PP[q],T(p.x,p.y,hoehe(p.x,p.y)-.15,rx,ry,k_,sc_));ob(BB,T(p.x+.7,p.y+.3,hoehe(p.x,p.y)-.05,0,0,k_,.8))
# Mondmuscheln: leuchtende Spur bis ans Wasser
ang=math.atan2(D.x,-D.y);rr=random.Random(12);LM=[]
for col in((.10,.75,1.),(.55,.28,1.),(1.,.30,.62),(1.,.62,.18)):
    N1=33;Vs=[(0,0,0)];Fs=[]
    for r_ in range(1,11):
        for a in range(N1):w=(a/(N1-1)-.5)*2.25;rr_=r_/10*(.135+.006*math.cos(w*15.5));ri=.010*math.cos(w*15.5)*(r_/10);Vs.append((rr_*math.sin(w),-.050*math.sin(r_/10*math.pi*.62)-ri,rr_*math.cos(w)))
    for a in range(N1-1):Fs.append((0,1+a,2+a))
    for r_ in range(9):
        for a in range(N1-1):q=1+r_*N1+a;Fs.append((q,q+N1,q+N1+1,q+1))
    me=bpy.data.meshes.new('mm');me.from_pydata(Vs,[],Fs);me.polygons.foreach_set('use_smooth',[True]*len(Fs))
    m,N_,b,_o=newmat('mm%s'%(col,));P=N_.n('ShaderNodeTexCoord').outputs['Object'];x=N_.n('ShaderNodeSeparateXYZ',i={0:P}).outputs;an=N_.math('ARCTAN2',x[0],x[2]);rip=N_.ss(N_.math('COSINE',N_.math('MULTIPLY',an,15.5)),-1.,1.)
    N_.set(b,'Base Color',N_.mix(rip,tuple(q*.5 for q in col),(.95,.92,1.)));N_.set(b,'Emission Color',N_.mix(rip,col,tuple(.55*q+.45 for q in col)));N_.set(b,'Emission Strength',N_.math('MULTIPLY_ADD',rip,1.15,.35));b.inputs['Roughness'].default_value=.3;me.materials.append(m);LM.append((me,col))
for k in range(46):
    u=rr.random()**.8;v=2.9+u*8.2;s=.5*math.sin(v*.75)+rr.gauss(0,.30+.10*v)
    p=W_(v,s);z=hoehe(p.x,p.y)
    if z<.05 or abs(v-6.2)<.35 and abs(s+.2)<.45:continue
    me,col=rr.choice(LM);ob(me,T(p.x,p.y,z-.012,-.55+rr.uniform(-.25,.2),rr.uniform(-.4,.4),ang+math.pi+rr.uniform(-.7,.7),rr.uniform(.75,1.35)))
    licht((p.x+D.x*-.12,p.y+D.y*-.12,z+.13),1.5,col,.05)
# Entdeckerin mit Laterne und Hund, von hinten
p=W_(6.2,-.25);z=hoehe(p.x,p.y);J=human(None,'#f0b98d','#6b3518','#ffb43f','#3a4a86',long=True)
key(J['root'],0,T(p.x,p.y,z-.01,0,0,ang));key(J['armR'],0,T(.185,0,1.05,-1.35,.25));key(J['armL'],0,T(-.185,0,1.05,-.1,-.12));key(J['head'],0,T(0,0,1.2,-.24,0,.12));key(J['legL'],0,T(-.09,0,.62,-.22));key(J['legR'],0,T(.09,0,.62,.20))
bpy.context.view_layer.update();h=J['armR'].matrix_world@Vector((.04,-.02,-.52));g=G();g.lathe([(.001,.0),(.075,.0),(.08,.03),(.07,.04)],'gold','#8a6a3a',16);g.lathe([(.07,.19),(.085,.20),(.03,.26),(.001,.265)],'gold','#8a6a3a',16);[g.tube([(.07*math.cos(a),.07*math.sin(a),.03),(.07*math.cos(a),.07*math.sin(a),.2)],.006,'gold','#8a6a3a',5) for a in(0,1.57,3.14,4.71)];g.tube([(-.05,0,.25),(0,0,.33),(.05,0,.25)],.006,'gold','#8a6a3a',5);ob(g.mesh('lat'),Matrix.Translation(h-Vector((0,0,.33))))
g=G();g.ell((0,0,0),(.035,.035,.055),'glow','#fff',10);me=g.mesh('fl');me.materials.clear();me.materials.append(leucht('fl',(1.,.62,.22),16));ob(me,Matrix.Translation(h-Vector((0,0,.22))));licht(tuple(h-Vector((0,0,.22))),46,(1.,.62,.28),.07)
P_=pelztier('hund','sitz',1.,None,0,3);p2=W_(6.0,.62);leben(P_,0,0,(p2.x,p2.y,hoehe(p2.x,p2.y)-.01),ang-.25,0,1.15)
# kleine Insel am Horizont mit warmen Lichtern
c=W_(118,20);g=G();g.ell((0,0,-1),(20,14,3.4),'matte','#26304f',40);ob(g.mesh('fern'),Matrix.Translation(c));HU=[hut(False,1),hut(True,2)]
for k,(a_,b_) in enumerate(((-8,3),(-1,5),(7,3),(2,-3))):q=c+Q*a_+Vector((0,0,1.7));ob(HU[k%2],T(q.x,q.y,1.6,0,0,ang+math.pi+.2*k,1.25));licht((q.x-D.x*6,q.y-D.y*6,4.5),900,(1.,.62,.28),1.);ob(PP[k%3],T(q.x+Q.x*4+D.x*4,q.y+Q.y*4+D.y*4,1.,0,0,k,1.1))
B=boat();q=W_(46,-11);ob(B,T(q.x,q.y,-.25,0,0,2.4,1.1));licht((q.x-D.x*2,q.y-D.y*2,2.6),160,(1.,.66,.32),.3)
# Glühwürmchen
g=G();g.ell((0,0,0),.011,'glow','#d8ff7a',6);GW=g.mesh('gw');GW.materials.clear();GW.materials.append(leucht('gw',(.72,1.,.25),9))
for k in range(48):p=W_(rr.uniform(3.2,12),rr.uniform(-4,4.5));ob(GW,T(p.x,p.y,rr.uniform(.8,4.3),s=rr.uniform(.7,1.5)))
p=W_(2.6,2.4);licht((p.x,p.y,3.6),42,(.55,.70,1.),.8)
fahrt(lambda u:((CX,CY,2.35),tuple(W_(10,0)+Vector((0,0,2.55)))),24)
