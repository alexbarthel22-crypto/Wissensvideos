exec(open(HIER+'/gemein.py').read());EXPO=.25   # Kulissen für „Cappy ist live“ – CL_KAM=a|b, CL_HAUS=0..5 (so viele Häuser stehen), CL_NUR=k (nur Haus k, durchsichtig)
KAM=os.environ.get('CL_KAM','a');HN=int(os.environ.get('CL_HAUS','5'));NUR=os.environ.get('CL_NUR')
CX,CY=-6.2,-124.6;pol=lambda d,g:(CX+d*math.cos(math.radians(g)),CY+d*math.sin(math.radians(g)))
HP=[(*pol(36,25),math.radians(25-90),0),(*pol(41,17.5),math.radians(17-90),0),(*pol(23,13.5),math.radians(13-90)-.2,0),(*pol(25,35),math.radians(35-90)+.25,0),(*pol(14.5,42),math.radians(42-90)+.3,0)]
tag(-math.pi/2+.1 if KAM=='a' else .35,.75,4.6)
HU=[hut(False,1),hut(True,2),hut(False,3),hut(True,4),hut(False,5)]
if NUR is not None:
    sc.render.film_transparent=True;k=int(NUR);x,y,w,d=HP[k];ob(HU[k],T(x,y,hoehe(x,y)-.05,0,0,w))
else:
    insel();meer()
    from mathutils.bvhtree import BVHTree
    _me=[o for o in bpy.data.objects if o.data and o.data.name=='insel'][0].data;_B=BVHTree.FromPolygons([v.co for v in _me.vertices],[q.vertices for q in _me.polygons]);hoehe=lambda x,y:_B.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))[0].z
    PP=[palm(8,k) for k in(1,2,3)];BB=bush(1)
    for d,g_,q,sc_ in((19,28.5,0,.95),(31,10.5,1,1.1),(33,30,2,1.1),(30,42,1,1.2),(47,21,0,1.2),(17,8,2,.8)):x,y=pol(d,g_);ob(PP[q],T(x,y,hoehe(x,y)-.15,.05,-.06,g_,sc_));ob(BB,T(x+.8,y+.5,hoehe(x,y)-.05,0,0,g_,.8))
    for _ in range(70):
        d_,g_=R.uniform(3.2,16),R.uniform(6,48);x,y=pol(d_,g_)
        if d_<8.5 and 14<g_<39:continue
        ob(R.choice(strandkram()),T(x,y,hoehe(x,y)-.01,0,0,R.random()*6,R.uniform(.7,1.4)))
    [ob(PP[q],T(x,y,hoehe(x,y)-.15,rx,ry,k_,sc_)) for x,y,q,rx,ry,k_,sc_ in((-1.4,-121.5,0,.10,-.12,1.,.8),(6.2,-119.5,1,.05,.14,3.,.95))] if KAM=='b' else 0
    for k in range(HN):x,y,w,d=HP[k];ob(HU[k],T(x,y,hoehe(x,y)-.05,0,0,w))
    B=boat();ob(B,T(30,-168,-.2,0,0,2.2,1.2))
if KAM=='a':fahrt(lambda u:((CX,CY,2.2),(CX+9,CY+4.45,2.75)),26)
else:fahrt(lambda u:((-4.,-113.5,2.6),(4,-126.5,3.0)),26)
