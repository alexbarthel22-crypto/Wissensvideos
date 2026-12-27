# Story „Heute Abend & heute Nacht“ (27.12.): w1 Wall of Fame im Festlicht, w2 Sternschnuppen am Strand
exec(open(HIER+'/vorspann7.py').read())
CY=HY-5.
FS=bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf')
def flaeche(P,ext,bev,mt,col):   # gefüllte Umrisse (x,z), Blick -Y
    c=bpy.data.curves.new('fl','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ext;c.bevel_depth=bev;c.bevel_resolution=4;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for q,(x,z) in zip(s.points,P):q.co=(x,z,0,1)
    s.use_cyclic_u=True;o=bpy.data.objects.new('fl',c);sc.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    me.materials.clear();g=G();g.add([tuple(v.co) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],mt,col,False);return g.mesh('fl')
def bogen(d,k=.118):   # Umriss der Stele wie auf der Homepage
    W,H=12.4-d,29.;q=lambda a,b,c,n=10:[((1-u)**2*a[0]+2*u*(1-u)*b[0]+u*u*c[0],(1-u)**2*a[1]+2*u*(1-u)*b[1]+u*u*c[1]) for u in np.linspace(0,1,n)]
    P=[(-W,d*.4),(-W,H-7)]+q((-W,H-7),(-W,H-1.6-d*.6),(-6.4,H-1-d))+q((-6.4,H-1-d),(0,H+3.4-d),(6.4,H-1-d))+q((6.4,H-1-d),(W,H-1.6-d*.6),(W,H-7))+[(W,d*.4)];R=[]
    for x,z in P:
        if not R or math.hypot(R[-1][0]-x*k,R[-1][1]-z*k)>1e-3:R.append((x*k,z*k))
    return R
def monument(M):
    r=_e(M);g=G()
    for w,z,h,d in((2.45,0,.34,1.35),(2.12,.34,.28,1.08),(1.82,.62,.26,.82)):g.box((0,0,z+h/2),(w*2,d*2,h),'stone','#f6ecd8',.05);g.box((0,0,z+.035),(w*2+.03,d*2+.03,.05),'gold','#ffc64a',.01)
    ob(g.mesh('stufen'),None,r);Z=.88;X=math.pi/2
    ob(flaeche(bogen(0),.26,.07,'stone','#8d86a0'),T(0,0,Z,X),r);ob(flaeche(bogen(1.5),.30,.02,'stone','#443a6e'),T(0,-.02,Z,X),r)
    P=bogen(1.0);g=G();g.tube([(x,-.335,z+Z) for x,z in P],.040,'gold','#ffc64a',10,closed=True)
    for s in(-1,1):g.tube([(s*.18,-.34,Z+1.93),(s*.98,-.34,Z+1.93),(s*1.12,-.34,Z+2.0),(s*1.08,-.34,Z+2.10),(s*.99,-.34,Z+2.05)],.020,'gold','#ffc64a',8)
    g.ell((0,-.34,Z+1.93),(.07,.04,.09),'gold','#ffc64a',12);kr=(('#fff',0),);R=.36
    for k in range(4):
        mx=.58*(1 if k%2 else -1);mz=Z+(1.42 if k<2 else .62);g.tube([(mx+R*math.cos(a/40*math.tau),-.345,mz+R*math.sin(a/40*math.tau)) for a in range(40)],.034,'gold','#ffc64a',10,closed=True);g.ell((mx,-.32,mz),(R,.03,R),'shell','#5b4fc0',32);y=-.37
        if k==0:g.ell((mx-.03,y,mz-.04),(.17,.10,.17),'shell','#fff4fb',28);g.ell((mx+.17,y,mz+.12),(.05,.04,.05),'shell','#bfeaff',16);g.ell((mx+.09,y,mz+.23),(.035,.03,.035),'shell','#bfeaff',14)
        elif k==1:
            for x2,z2,w2,c2 in((0,-.17,.40,'#ff7a5c'),(-.02,-.05,.33,'#ffd23f'),(.03,.07,.26,'#4dd4a0')):g.box((mx+x2,y,mz+z2),(w2,.10,.105),'shell',c2,.025)
            g.ell((mx+.03,y,mz+.19),(.075,.06,.075),'wood','#6b4020',18)
        elif k==2:
            for q in range(5):a=-.95+q*.475;g.tube([(mx,y,mz-.20),(mx+.17*math.sin(a),y-.03,mz-.20+.17*math.cos(a)*1.1),(mx+.29*math.sin(a),y,mz-.20+.36*math.cos(a)*.98)],[.03,.055,.075],'shell','#ff9fc4' if q%2 else '#ffc2da',12)
            g.box((mx,y,mz-.22),(.16,.08,.07),'shell','#ff9fc4',.02)
        else:
            for q,c2 in((.27,'#fff4e6'),(.19,'#e8364f'),(.11,'#fff4e6'),(.05,'#e8364f')):g.ell((mx,y+.02-.02*(.27-q)/.05,mz),(q,.02,q),'shell',c2,28)
            g.tube([(mx,y-.09,mz),(mx+.27,y-.20,mz+.24)],.018,'gold','#ffc64a',8)
    ob(g.mesh('relief'),None,r)
    ob(text('WALL OF',FS,.44,.03,1.75,'#ffcf4a',neon('#ffc02e',.85),.006),T(0,-.35,Z+2.98,X),r);ob(text('FAME',FS,.72,.035,2.05,'#ffcf4a',neon('#ffc02e',.85),.008),T(0,-.35,Z+2.40,X),r);return r
if SHOT=='w1':
    markt(baum=False,feld=(-13,13,-17,-1.2));himmel(hx('#2a1170'),hx('#8a2f9e'),hx('#ff7a4a'),.5,-2.6,(1.,.80,.62),1.3,stren=.80,glow=(1.,.55,.5),cl=(1.1,.62,.80),cl2=(.45,.20,.50),clouds=.50,stars=1.2,ge=0.)
    platzlicht(.95);EXPO=.18;MY=CY+.4;monument(T(0,MY,1.,0,0,0,1.12))
    licht((-2.6,MY-4.2,4.6),420,(1.,.84,.58),.7);licht((2.6,MY-4.2,4.6),330,(1.,.72,.80),.7);licht((0,MY-2.2,1.5),35,(1.,.80,.45),.3);licht((0,MY+2.4,3.6),320,(1.,.62,.35),.5)
    K=cappy(dicht=1.4);cap(K,2,.4,(-1.98,MY-2.3,1.),.42,1.06,.75,(-.24,.05,.20),blinz=False,braue=.95,blick=(.25,.2),ohr=1.5)
    A=[dilara(),buddy(),ich(),luisa()]
    for J,x,y,rz,ar in((A[0],2.02,-1.9,-.32,0),(A[1],2.95,-.6,-.35,1),(A[2],-3.05,-.7,.35,1),(A[3],-3.95,.6,.4,0)):
        LR=[((-2.75,.35,0,-.38),(-2.60,.35,0,.38)),((-2.7,.3,0,-.3),(-1.35,1.1,0,-.3))][ar];steh(J,2,.3,(x,MY+y,1.),rz,(-.14,.05,-.3*np.sign(x)*.3),L=LR[0],R_=LR[1]);mund(J,2,.3,trocken=False,lach=1.,oh=.15,auf=.6)
    HOOK.append(konfetti((0,MY+1.8,1.2),(11,4,8),150,5,1.2));fahrt(lambda u:((0,MY-10.6,1.75),(0,MY,4.62)),27)
if SHOT=='w2':
    lib.NIGHT[0]=.75;himmel(hx('#050c40'),hx('#1c3fb4'),hx('#b45fd0'),1.05,.4,(.72,.84,1.),1.3,stren=.80,glow=(.45,.62,1.),cl=(.50,.62,1.05),cl2=(.10,.16,.46),clouds=.55,stars=2.6,ge=.0);EXPO=.20
    IN=insel(paths=False);meer(.7,wave=.6);CY=-126.6;Z=lambda x,y:hoehe(x,y);GZ=Z(0,CY);A=[palm(8,k) for k in(1,2,3)]
    for k,(x,y,r,s) in enumerate(((-4.6,-130.4,.12,.52),(4.7,-130.6,-.12,.50),(5.8,-129.4,.05,.42))):ob(A[k%3],T(x,y,Z(x,y)-.1,0,r,k*2.3,s))
    y=CY;K=cappy(dicht=1.5,frucht=True);cap(K,2,.5,(0,y+.35,Z(0,y+.35)),math.pi+.02,1.12,.80,(-.26,.03,0),blinz=False,braue=.95,blick=(.1,.35))
    for J,x,rz,L,R_ in((luisa(),-1.72,-.18,(-2.75,.25,0,-.34),(-.5,1.3,0,.1)),(buddy(),1.72,.18,(-.5,1.3,0,-.1),(-2.75,.25,0,.34))):
        steh(J,2,.35,(x,y,Z(x,y)),math.pi+rz,(-.24,.05,0),L=L,R_=R_,s=1.12);mund(J,2,.35,trocken=False,lach=.9,oh=.45,auf=.7,blick=(0,.35))
    for q,(x,yy) in enumerate(((-2.8,-124.7),(2.9,-124.6),(-3.3,-126.8),(3.4,-126.6))):ob(strandkram()[q%5],T(x,yy,Z(x,yy),0,0,q*1.7,1.3))
    licht((-2.6,CY+5.,GZ+2.8),430,(.74,.84,1.),1.2);licht((2.8,CY+4.4,GZ+2.2),470,(1.,.86,.66),1.);licht((0,CY-3.5,GZ+3.6),260,(1.,.88,.55),.6)
    # Sternschnuppen selbst kommen leuchtend in story.html dazu
    fahrt(lambda u:((0,CY+7.4,GZ+1.05),(0,CY,GZ+1.12)),33)
