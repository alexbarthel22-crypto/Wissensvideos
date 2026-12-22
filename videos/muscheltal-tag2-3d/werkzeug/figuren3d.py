"""Bauteile der Muschel-Tal-Welt: Hütten, Palmen, Palast, Figuren, Tiere …"""
from lib import *
from haar3d import haar,ANZ
STRAW=['#e2ad3f','#d59a2e','#efc256','#c98a26','#f2cd6b','#dba63a']
def V(c,a=.12):
    c=C(c);k=1+R.uniform(-a,a);return tuple(min(1,x*k) for x in c)
def thatch(g,r,h,z,layers,dome,n=95):
    """Strohdach: überlappende Lagen aus vielen Halmen (Spitzen hell, unter der Lage dunkel), Traufe aus Bündeln, Seile, Firstknoten"""
    def rad(u):return r*(math.cos(u*math.pi/2)**.8 if dome else (1-u)**1.08)
    g.lathe([(max(.001,rad(i/14)*.965),z+h*i/14) for i in range(15)],'straw','#7d5216',36);layers=layers+2;D_=(.42,.33,.2)
    for k in range(layers):
        u=k/layers;m=int(n*5.2*(1-u*.80));wl=R.uniform(0,6)
        for j in range(m):
            a=(j+R.random())/m*math.tau;zack=.022*math.sin(a*11+wl)+.014*math.sin(a*23+wl*2)+R.gauss(0,.012);u0=max(-.035,u-.035+zack);u1=min(1,u0+1.75/layers+.05);vs=[];co=[];w=R.uniform(.011,.026);c=V(R.choice(STRAW),.20);dr=R.gauss(0,.022);lf=R.random()**2*.05
            if R.random()<.05:c=V('#a9843e',.2)
            for q,lift,dk in((0,.135+lf,1.12),(.35,.105+lf*.6,1.),(.7,.055,.72),(1,.02,.40)):
                uu=max(-.02,u0+(u1-u0)*q);rr=rad(min(.995,max(0,uu)))+(-uu*r if uu<0 else 0)+lift*(1 if k else 1.25);zz=z+h*uu+lift*.42-(.11 if q==0 else 0);da=w*(1 if q else .35)/max(rr,.25);ja=a+dr*(1-q)
                vs+=[(rr*math.cos(ja-da),rr*math.sin(ja-da),zz),(rr*math.cos(ja+da),rr*math.sin(ja+da),zz)];cc=tuple(min(1,x*dk) for x in c);co+=[cc,cc]
            g.add(vs,[(0,1,3,2),(2,3,5,4),(4,5,7,6)],'straw',co,False)
    m=int(n*1.5)
    for j in range(m):   # Traufe: hängende Bündel
        a=(j+R.random()*.6)/m*math.tau;rr=rad(0)*R.uniform(.985,1.035);l=R.uniform(.15,.30);c=V(R.choice(STRAW),.2);g.tube([(rr*.97*math.cos(a),rr*.97*math.sin(a),z+.06),(rr*1.02*math.cos(a),rr*1.02*math.sin(a),z-l*.45),(rr*1.025*math.cos(a+.01),rr*1.025*math.sin(a+.01),z-l)],[.030,.026,.006],'straw',c,5)
    for uu in(.30,.62):   # Seilringe
        rr=rad(uu)+.135;g.tube([(rr*math.cos(q/40*math.tau),rr*math.sin(q/40*math.tau),z+h*uu+.03+.012*math.sin(q*2.2)) for q in range(40)],.021,'cloth','#8a6a36',6,closed=True)
    for j in range(10):
        a=j/10*math.tau;P=[]
        for q in range(5):uu=.30+.32*q/4;rr=rad(uu)+.13;aa=a+(.314 if j%2 else -.314)*q/4;P.append((rr*math.cos(aa),rr*math.sin(aa),z+h*uu+.03))
        g.tube(P,.015,'cloth','#94733d',5)
    g.lathe([(.24,z+h-.34),(.19,z+h-.05),(.10,z+h+.02),(.17,z+h+.26),(.02,z+h+.3)],'straw','#b77f20',18)
    for j in range(90):
        a=R.random()*math.tau;r1=R.uniform(.15,.24);c=V(R.choice(STRAW),.2);g.tube([(.07*math.cos(a),.07*math.sin(a),z+h+.0),(r1*.8*math.cos(a),r1*.8*math.sin(a),z+h+R.uniform(.18,.26)),(r1*1.25*math.cos(a),r1*1.25*math.sin(a),z+h+R.uniform(.22,.36))],[.016,.014,.003],'straw',c,4)
    for q in range(5):g.tube([((.125+.012*(q%2))*math.cos(w/18*math.tau),(.125+.012*(q%2))*math.sin(w/18*math.tau),z+h-.03+q*.026) for w in range(18)],.018,'cloth','#7a5a2c',6,closed=True)
def deko(g,seed):
    """Kleinkram vor der Hütte: Fass, Blumentöpfe, Surfbrett, Trittsteine, Laterne, Holzstapel, Grasbüschel"""
    g.lathe([(.24,0),(.31,.18),(.33,.34),(.31,.50),(.25,.68)],'wood',V('#9a6234'),18,(-2.42,-1.55,0));[g.lathe([(q,z0),(q+.015,z0+.03),(q,z0+.06)],'gold','#8f8a80',18,(-2.42,-1.55,0)) for z0,q in((.12,.30),(.50,.315))]
    for x,y,c,sz in((-.98,-2.72,'#c8643c',.15),(.98,-2.72,'#d9784a',.15),(-1.32,-2.35,'#5aa6b8',.12)):
        g.lathe([(sz*.68,0),(sz,sz*1.5),(sz*1.12,sz*1.55),(sz*1.12,sz*1.75),(sz*.9,sz*1.75)],'matte',c,16,(x,y,0))
        for i in range(26):a=R.random()*6.28;rr=R.random()*sz*1.25;h_=R.uniform(.12,.30);g.tube([(x+rr*.4*math.cos(a),y+rr*.4*math.sin(a),sz*1.7),(x+rr*math.cos(a),y+rr*math.sin(a),sz*1.7+h_)],[.012,.004],'leaf',V('#58a63c',.2),4);i%2 or g.ell((x+rr*math.cos(a),y+rr*math.sin(a),sz*1.7+h_),.038,'cloth',R.choice(['#ff5d8f','#ffd23f','#ffffff','#ff8c42','#c77dff']),7)
    c1,c2=[('#ff7aa8','#ffffff'),('#35b6c9','#fff3c8'),('#ffb52e','#ffffff')][seed%3];M0=g.M.copy();g.M=M0@T(-1.62,-2.42,.93,-.26,.10,.35);g.ell((0,0,0),(.25,.035,.95),'shell',c1,24);g.ell((0,-.012,0),(.075,.032,.92),'shell',c2,16);g.M=M0
    for k in range(5):g.lathe([(R.uniform(.20,.27),0),(R.uniform(.19,.23),.045),(.01,.05)],'stone',V('#bfb29a'),9,(R.uniform(-.12,.12),-2.95-k*.42,.0))
    for k in range(9):g.tube([(2.15+.13*(k%3)-.03*(k//3),.35,.08+.115*(k//3)),(2.15+.13*(k%3)-.03*(k//3),1.05,.08+.115*(k//3))],.062,'wood',V('#a5713f',.2),8)
    for k in range(420):
        a=R.random()*6.28
        if abs((a+math.pi/2+math.pi)%math.tau-math.pi)<.5:continue
        rr=R.uniform(2.15,2.75);x,y=rr*math.cos(a),rr*math.sin(a);l=R.uniform(.10,.30);dx,dy=R.gauss(0,.06),R.gauss(0,.06);c=V('#66b23e',.25);cd=tuple(q*.4 for q in c);g.add([(x-.014,y,0),(x+.014,y,0),(x+dx,y+dy,l)],[(0,1,2)],'leaf',[cd,cd,c])
    g.tube([(-.80,-2.52,1.78),(-.80,-2.52,1.62)],.012,'wood','#3a2a1c',5);g.ell((-.80,-2.52,1.52),(.075,.075,.10),'glow','#ffd27a',10);g.lathe([(.10,1.60),(.03,1.66)],'wood','#3a2a1c',10,(-.80,-2.52,0))
def hut(dome=False,seed=1,teile=False):
    R.seed(seed);g=G();g0=g;w1='#b9793f'
    g.lathe([(2.15,0),(2.2,.12),(2.1,.2)],'stone','#cdb48a',40)
    n=34
    for j in range(n):
        a=j/n*math.tau-math.pi/2;d=abs(((a+math.pi/2+math.pi)%math.tau)-math.pi)
        if d<.32:continue
        x,y=1.8*math.cos(a),1.8*math.sin(a);win=abs(d-.95)<.2
        for z0,z1 in(((.15,.8),(1.5,1.95)) if win else ((.15,1.95),)):
            g.tube([(x,y,z0),(x*1.004,y*1.004,(z0+z1)/2),(x,y,z1)],.172,'wood',V(w1,.18),8)
    g.lathe([(1.68,.1),(1.68,1.95)],'win','#ffffff',28,sm=True)
    for sg in(-1,1):
        a=-math.pi/2+sg*.95;x,y=math.cos(a),math.sin(a);t=(-y,x)
        for q in(-.38,.38):g.tube([(1.9*x+t[0]*q,1.9*y+t[1]*q,.75),(1.9*x+t[0]*q,1.9*y+t[1]*q,1.55)],.055,'wood','#6b4322',8)
        for z in(.78,1.15,1.52):g.tube([(1.92*x-t[0]*.4,1.92*y-t[1]*.4,z),(1.92*x+t[0]*.4,1.92*y+t[1]*.4,z)],.05 if z!=1.15 else .025,'wood','#6b4322',8)
        g.box((2.02*x,2.02*y,.68),(.85,.24,.18),'wood','#8a5a2c',.03,a+math.pi/2)
        for q in range(9):
            o=(q-4)*.09;g.ell((2.03*x+t[0]*o,2.03*y+t[1]*o,.82+R.uniform(0,.08)),.075,'cloth',R.choice(['#ff5d8f','#ffd23f','#ffffff','#ff8c42','#c77dff']),8)
            g.ell((2.03*x+t[0]*o,2.03*y+t[1]*o-.03,.76),.08,'leaf','#4fa83a',6)
    for q in range(5):g.box(((q-2)*.19,-1.86,.95),(.18,.09,1.5),'wood',V('#3f9b62',.1),.02)
    for z in(.5,1.4):g.box((0,-1.92,z),(.9,.04,.09),'wood','#2f7549',.015)
    g.ell((.33,-1.97,.95),.055,'gold','#ffcf5a',10)
    for sg in(-1,1):g.tube([(sg*.56,-1.9,.1),(sg*.56,-1.9,1.9)],.09,'wood','#7a4c26',8)
    g.tube([(-.62,-1.9,1.78),(.62,-1.9,1.78)],.08,'wood','#7a4c26',8)
    for k in range(18):
        a=k/18*math.tau;g.ell((.26*math.cos(a),-2.0,1.33+.26*math.sin(a)),.085,'leaf',V('#2f8a3c'),7)
        if k%6==1:g.ell((.26*math.cos(a),-2.08,1.33+.26*math.sin(a)),.045,'shell','#e02d3c',7)
    for sg in(-1,1):
        g.tube([(sg*1.15,-2.55,0),(sg*1.12,-2.5,2.02)],.075,'wood','#8a5a2c',8)
    g.box((0,-2.3,.1),(1.5,.9,.14),'wood','#b98a55',.03)
    for j in range(14):
        a=j/14*math.tau;g.tube([(1.5*math.cos(a),1.5*math.sin(a),2.3),(2.75*math.cos(a),2.75*math.sin(a),1.78)],.05,'wood','#7a4c26',6)
    if teile:g=G()
    thatch(g,2.78,2.5 if not dome else 2.35,1.8,9,dome)
    deko(g0,seed)
    # Lichterkette
    cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
    for j in range(26):
        a=j/26*math.tau;g.ell((2.92*math.cos(a),2.92*math.sin(a),1.66-.06*(j%2)),.045,'glow',cs[j%5],7)
    return (g0.mesh('wand'),g.mesh('dach')) if teile else g.mesh('hut')
def sign(name,font):
    g=G();g.box((0,0,.62),(2.5,.09,.5),'matte','#fffaf0',.04);g.box((0,.03,.62),(2.62,.08,.62),'wood','#8a5a2c',.04)
    for s in(-1,1):g.tube([(s*1.05,.09,0),(s*1.05,.09,.9)],.06,'wood','#7a4c26',8)
    return g.mesh('sign'),text('@'+name,font,.34,.012,2.3,'#3a2410')
def text(s,font,size,ext,maxw,col,mtl=None,bevel=0):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=font;c.size=size;c.extrude=ext;c.align_x='CENTER';c.align_y='CENTER';c.bevel_depth=bevel;c.bevel_resolution=3 if bevel else 0;c.resolution_u=6
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.update()
    w=o.dimensions.x;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    if w>maxw:me.transform(Matrix.Scale(maxw/w,4))
    me.materials.clear()
    if mtl is None:
        k='txt'+col
        if k not in _m:
            m,n,b,_=newmat(k);b.inputs['Base Color'].default_value=(*C(col),1);b.inputs['Roughness'].default_value=.6;_m[k]=m
        mtl=_m[k]
    me.materials.append(mtl);return me
from lib import _m,_e
def palm(h=8,seed=1,xmas=False):
    R.seed(seed);g=G();P=[];b=R.uniform(1.2,2.2);n=26
    for i in range(n+1):
        u=i/n;P.append((b*u**1.8,.25*math.sin(u*3),h*u))
    for i in range(n):
        a,c=Vector(P[i]),Vector(P[i+1]);r=.30-.14*i/n+(.12 if i<2 else 0)
        g.tube([a,(a+c)/2,c+(c-a)*.12],[r*.93,r,r*1.13],'wood',V('#a5835c',.14),12)
    top=Vector(P[-1])
    for i in range(6):
        a=i/6*math.tau;g.ell(top+Vector((.3*math.cos(a),.3*math.sin(a),-.2)),.2,'wood','#6d4524',12)
    for k in range(19):
        a=k*2.399+R.uniform(-.1,.1);el=1.05-1.35*(k/19)+R.uniform(-.1,.1);L=R.uniform(3.2,4.1)*h/8**.99;p=top.copy();d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));pts=[p.copy()];m=22
        for i in range(m):
            d.z-=.085+.03*i/m;d.normalize();p=p+d*(L/m);pts.append(p.copy())
        g.tube(pts,[.055*(1-i/(m+2)) for i in range(m+1)],'leaf','#8fae48',5)
        col=R.choice(['#3f9c3a','#2f8a35','#56ad3e','#48a545'])
        for i in range(2,m+1):
            t=(pts[i]-pts[i-1]).normalized();sd=t.cross(Vector((0,0,1))).normalized();up=sd.cross(t);u=i/m;ll=1.05*math.sin(min(1,.25+u)*math.pi*.93)*h/8+.12
            for s in(-1,1):
                for q in(0,.5):
                    o=pts[i]-(t*L/m*q);e=o+(sd*s*.86+t*.55-up*R.uniform(.12,.38))*ll;mm=(o+e)/2+up*.07*ll;w=t*.055
                    g.add([o-w,o+w,mm-w*1.3,mm+w*1.3,e],[(0,1,3,2),(2,3,4)],'leaf',V(col,.16))
    return g.mesh('palm')
def tuft(seed=1,n=240,s=1.6,h=.28,flowers=True):
    R.seed(seed);g=G()
    for i in range(n):
        x,y=R.uniform(-s,s),R.uniform(-s,s);a=R.random()*math.tau;l=h*R.uniform(.5,1.2);b=R.uniform(.05,.18);w=.016;dx,dy=math.cos(a),math.sin(a);c=V(R.choice(['#6fbf3f','#86cf4c','#5aa836','#9bd95a']),.12);cd=tuple(q*.45 for q in c)
        g.add([(x-dy*w,y+dx*w,0),(x+dy*w,y-dx*w,0),(x+dx*b*.4-dy*w*.8,y+dy*b*.4+dx*w*.8,l*.6),(x+dx*b*.4+dy*w*.8,y+dy*b*.4-dx*w*.8,l*.6),(x+dx*b,y+dy*b,l)],[(0,1,3,2),(2,3,4)],'leaf',[cd,cd,c,c,c])
    if flowers:
        for i in range(5):
            x,y=R.uniform(-s,s),R.uniform(-s,s);z=R.uniform(.2,.34);c=R.choice(['#ffffff','#ff7ab0','#ffd23f','#c9a2ff']);g.tube([(x,y,0),(x,y,z)],.008,'leaf','#4f9a35',4)
            for k in range(5):g.ell((x+.035*math.cos(k*1.257),y+.035*math.sin(k*1.257),z),(.028,.028,.012),'cloth',c,6)
            g.ell((x,y,z+.01),.018,'cloth','#ffc420',6)
    return g.mesh('tuft')
def bush(seed=1,col='#3f9440'):
    R.seed(seed);g=G()
    for i in range(900):
        d=Vector((R.gauss(0,1),R.gauss(0,1),abs(R.gauss(0,1)))).normalized();p=Vector((d.x*.75,d.y*.75,d.z*.7+.05))*R.uniform(.75,1.05);u=d.orthogonal().normalized();u=(Matrix.Rotation(R.random()*6.28,3,d)@u);w=d.cross(u)*.05;t=(u*.8+d*.6).normalized()*.16
        g.add([p,p+t*.5+w,p+t*.5-w,p+t],[(0,1,3),(0,3,2)],'leaf',V(col,.25))
    for i in range(16):
        d=Vector((R.gauss(0,1),R.gauss(0,1),abs(R.gauss(0,1)))).normalized();g.ell((d.x*.8,d.y*.8,d.z*.76+.05),.07,'cloth',R.choice(['#ff5d8f','#ff8fb8','#ffffff']),7)
    return g.mesh('bush')
def lantern():
    g=G();g.lathe([(.22,0),(.2,.25),(.09,.4),(.07,2.6),(.12,2.65),(.05,2.75)],'matte','#23323a',14)
    g.lathe([(.12,2.78),(.2,3.2)],'glow','#ffc97a',8,sm=False);g.lathe([(.28,3.2),(.2,3.32),(.05,3.5),(.03,3.62)],'matte','#23323a',8,sm=False)
    return g.mesh('lantern')
def palace(font):
    R.seed(3);g=G();cr='#fbeed2';pk='#ff86ae'
    # Sockel
    g.box((0,0,2),(38,15,4),'stone',cr,.35);g.box((0,0,4.05),(38.7,15.7,.35),'gold','#ffc64a',.12);g.box((0,0,.3),(38.8,15.8,.6),'stone','#d9c49c',.15)
    # Muschel
    N_=11;RR=13.2;cz=4.6
    def outl(u):
        l=u*N_%1;return RR*(1+.085*math.sqrt(max(0,1-(2*l-1)**2)))*(1-.12*abs(2*u-1)**6)
    A0,A1=math.radians(-7),math.radians(187);na,nr=N_*14,30
    for sd in(-1,1):
        vs=[];co=[];F=[]
        for i in range(na+1):
            u=i/na;a=A0+(A1-A0)*u;l=u*N_%1;rib=math.sqrt(max(0,1-(2*l-1)**2))
            for j in range(nr+1):
                p=.05+.95*j/nr;r=outl(u)*p;d=4.3*(1-p**2.4)**.7*(p**.35)+.75*rib*p**.8*(1-p**9)+.25
                vs.append((r*math.cos(a),sd*d+.3,cz+r*math.sin(a)*1.02))
                e=C('#ff6f9f');w=C('#fff0ea');t=min(1,(1-p)**.75*1.05+.42*(1 if .38<l<.62 else 0));band=.10*math.sin(p*22);co.append(tuple(min(1,max(0,x+(y-x)*min(1,max(0,t+band)))) for x,y in zip(e,w)))
        for i in range(na):
            for j in range(nr):
                q=i*(nr+1)+j;F.append((q,q+1,q+nr+2,q+nr+1))
        g.add(vs,F,'shell',co)
    ol=[];
    for i in range(na+1):
        u=i/na;a=A0+(A1-A0)*u;r=outl(u)+.05;ol.append((r*math.cos(a),.3,cz+r*math.sin(a)*1.02))
    g.tube(ol,.42,'gold','#ffc64a',12)
    for k in range(1,N_):
        u=k/N_;a=A0+(A1-A0)*u;pt=[]
        for j in range(24):
            p=.25+.75*j/23;r=outl(u)*p;d=4.3*(1-p**2.4)**.7*(p**.35)+.28;pt.append((r*math.cos(a),.3-d,cz+r*math.sin(a)*1.02))
        g.tube(pt,.11,'gold','#ffd77a',8)
    # Türme
    for s in(-1,1):
        x=s*14.6;c=(x,-1.5,4);g.lathe([(2.9,0),(2.9,.6),(2.55,.9),(2.5,10),(3.1,10.6),(3.1,11.5),(2.7,11.5)],'shell','#ffb3cb',40,c)
        for z in(.75,4.2,9.9):g.lathe([(2.6,z),(2.75,z+.08),(2.75,z+.3),(2.6,z+.38)],'gold','#ffc64a',40,c)
        for k in range(12):
            a=k/12*math.tau;g.box((x+2.9*math.cos(a),-1.5+2.9*math.sin(a),15.85),(.7,.7,.8),'stone',cr,.1,a)
        g.lathe([(3.0,11.5),(2.6,12.3),(1.6,14.3),(.7,16.3),(.12,17.6)],'shell',pk,40,c)
        for k in range(10):
            a=k/10*math.tau;g.tube([(x+r*math.cos(a),-1.5+r*math.sin(a),4+z) for r,z in((3.03,11.52),(2.63,12.32),(1.63,14.32),(.73,16.32),(.14,17.6))],.07,'gold','#ffd77a',6)
        g.ell((x,-1.5,21.8),.32,'gold','#ffc64a');g.tube([(x,-1.5,21.6),(x,-1.5,25)],.07,'gold','#ffd77a',8)
        for z,r in((12,.95),(7.6,.8)):
            g.lathe([(r,0),(r+.22,.1),(r+.22,.3),(r,.4)],'gold','#ffc64a',28) if 0 else None
            ring(g,(x,-4.05,z),r,.17);disc(g,(x,-4.1,z),r,'win')
        # Banner
        g.box((x,-4.3,9.9),(1.5,.06,2.0),'cloth','#6b3fb0',.02);g.box((x,-4.33,10.9),(1.7,.1,.12),'gold','#ffc64a',.03)
    # Flügel
    for s in(-1,1):
        x=s*25.5;g.box((x,.5,3.7),(17,10.5,7.4),'stone',cr,.2);g.box((x,.5,7.5),(17.8,11.3,.4),'gold','#ffc64a',.12);g.box((x,.5,3.9),(17.15,10.65,.25),'gold','#ffd77a',.06)
        h=[(x-9.1,-5.4,7.7),(x+9.1,-5.4,7.7),(x+9.1,6.4,7.7),(x-9.1,6.4,7.7),(x-5.2,.5,11.6),(x+5.2,.5,11.6)]
        g.add(h,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'shell',pk,False);g.tube([h[4],h[5]],.18,'gold','#ffc64a',8)
        for q in range(22):
            u=q/21;a=Vector(h[0]).lerp(h[1],u);b=Vector(h[4]).lerp(h[5],u);g.tube([a+Vector((0,-.04,.06)),b+Vector((0,-.04,.06))],.09,'shell','#ffa3c2',6)
        for z in(1.9,5.6):
            for k in range(5):
                wx=x+(k-2)*3.1
                g.box((wx,-4.78,z),(1.7,.2,2.2),'gold','#ffc64a',.08);g.box((wx,-4.86,z),(1.35,.14,1.85),'win','#fff',.05)
                g.box((wx,-4.95,z),(.09,.06,1.85),'gold','#ffd77a',.02);g.box((wx,-4.95,z+.2),(1.35,.06,.09),'gold','#ffd77a',.02);g.box((wx,-5.0,z-1.2),(2.0,.5,.18),'stone',cr,.05)
    # Bullaugen + Tor
    for a,r in((38,9.2),(66,9.6),(114,9.6),(142,9.2)):
        x,z=r*math.cos(math.radians(a)),cz+r*math.sin(math.radians(a));p=r/RR;y=.3-(4.3*(1-p**2.4)**.7*p**.35+.95);ring(g,(x,y-.2,z),1.0,.24);disc(g,(x,y-.28,z),1.0,'win')
    g.box((0,-4.6,6.7),(4.6,1.6,5.2),'gold','#e9a93a',.2);arch(g,-5.3,2.3,9.3,'gold','#ffc64a',.42);g.box((0,-5.45,6.6),(3.8,.2,4.9),'wood','#a0622c',.05)
    for k in range(-4,5):g.box((k*.43,-5.58,6.6),(.36,.08,4.7),'wood',V('#b57238'),.03)
    disc(g,(0,-5.4,9.25),1.9,'win');g.tube([(0,-5.72,4.3),(0,-5.72,9.1)],.05,'gold','#ffd77a',6)
    for k in range(40):
        a=k/40*math.tau;q=R.uniform(.95,1.2);g.ell((q*math.cos(a),-5.85,7.6+q*math.sin(a)),.24,'leaf',V('#2c8038',.2),8)
        if k%5==0:g.ell((1.08*math.cos(a),-6.08,7.6+1.08*math.sin(a)),.14,'shell','#e3263a',10)
    g.ell((0,-6.1,6.5),(.5,.18,.3),'cloth','#e3263a',12)
    # Wappen
    g.box((0,-5.2,12.6),(2.0,.3,1.7),'gold','#ffc64a',.12);g.box((0,-5.38,12.6),(1.6,.1,1.35),'shell','#2b5fc7',.08);g.ell((0,-5.5,12.6),(.45,.12,.4),'shell','#ffffff',12)
    for s in(-1,1):
        for x in(4.2,6.6):
            g.lathe([(.75,0),(.75,.3),(.5,.45),(.46,3.6),(.72,3.85),(.72,4.1)],'stone','#fff8ea',24,(s*x,-5.9,4.2));g.lathe([(.62,3.6),(.78,3.7),(.62,3.8)],'gold','#ffc64a',24,(s*x,-5.9,4.2))
        g.box((s*5.4,-5.9,8.5),(4.2,1.4,.4),'gold','#ffc64a',.1)
        xtree(g,(s*9.3,-6.2,4.2),3.4)
        for k in range(16):g.lathe([(.12,0),(.16,.3),(.1,.6),(.16,.9)],'stone','#fff8ea',10,(s*(3.4+k*.98),-7.4,4.2))
        g.box((s*10.7,-7.4,5.2),(15.6,.35,.2),'gold','#ffc64a',.06)
    # Krone + Perle
    g.lathe([(2.3,0),(2.4,.2),(2.35,1.0),(2.45,1.2)],'gold','#ffc64a',40,(0,.3,18.4))
    for k in range(9):
        a=k/9*math.tau;p=(2.35*math.cos(a),.3+2.35*math.sin(a));g.add([(p[0]+.75*math.sin(a),p[1]-.75*math.cos(a),19.5),(p[0]-.75*math.sin(a),p[1]+.75*math.cos(a),19.5),(p[0]*1.18,(p[1]-.3)*1.18+.3,21.2)],[(0,1,2)],'gold','#ffc64a',False);g.ell((p[0]*1.18,(p[1]-.3)*1.18+.3,21.25),.2,'shell','#ff5d8f',10)
    g.ell((0,.3,22),2.15,'shell','#f6efff',48)
    # Treppe + Teppich
    for k in range(9):g.box((0,-7.6-k*.62,(4.1-k*.45)/2),(11-0*k,1.4,4.1-k*.45),'stone','#fff3dc',.06);g.box((0,-7.75-k*.62,4.12-k*.45),(4,1.15,.05),'cloth','#c81f3c',.02);g.box((0,-8.31-k*.62,4.1-k*.45-.22),(4,.05,.5),'cloth','#c81f3c',.02)
    g.box((0,-17,.09),(4,9,.05),'cloth','#c81f3c',.02)
    for s in(-1,1):
        g.box((s*2.05,-17,.1),(.18,9,.06),'gold','#ffc64a',.02)
        lion(g,(s*7.6,-10.6,0))
    # Girlande mit Lichtern
    cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
    for k in range(76):
        x=(k-37.5)*.5
        if abs(x)<2.2:continue
        z=5.0-.55*abs(math.sin(k*.42));g.ell((x,-7.72,z),(.3,.17,.17),'leaf',V('#2c8038',.2),7);g.ell((x,-7.92,z-.06),.1,'glow',cs[k%5],8)
    me=g.mesh('palace');tx=text('MUSCHELPALAST',font,2.0,.12,20,'#c98a26',mat('gold'),.03)
    return me,tx
def ring(g,c,r,t,mt='gold',col='#ffc64a'):g.tube([(c[0]+r*math.cos(a/28*math.tau),c[1],c[2]+r*math.sin(a/28*math.tau)) for a in range(28)],t,mt,col,8,closed=True)
def disc(g,c,r,mt,col='#ffffff'):
    vs=[(c[0]+r*math.cos(a/28*math.tau),c[1],c[2]+r*math.sin(a/28*math.tau)) for a in range(28)];g.add(vs+[(c[0],c[1]-.1,c[2])],[(i,(i+1)%28,28) for i in range(28)],mt,col)
def arch(g,y,r,z,mt,col,t):
    g.tube([(-r,y,4.2),(-r,y,z)]+[(-r*math.cos(a/14*math.pi),y,z+r*math.sin(a/14*math.pi)) for a in range(1,14)]+[(r,y,z),(r,y,4.2)],t,mt,col,10)
def lion(g,c):
    x,y,z=c;k='#f0b13a';g.box((x,y,z+.8),(2.6,2.6,1.6),'stone','#fff3dc',.12)
    z+=1.6;g.ell((x,y+.2,z+.95),(.75,.85,1.0),'gold',k);g.ell((x,y-.3,z+1.35),(.6,.55,.8),'gold',k)
    for s in(-1,1):g.tube([(x+s*.36,y-.6,z+1.2),(x+s*.38,y-.85,z+.1)],[.22,.18],'gold',k);g.ell((x+s*.38,y-1.0,z+.12),(.24,.32,.14),'gold',k,12);g.ell((x+s*.62,y+.1,z+.35),(.35,.6,.4),'gold',k,12);g.ell((x+s*.45,y-.25,z+2.85),.17,'gold',k,10);g.ell((x+s*.2,y-1.0,z+2.35),.07,'eye','#1a120a',8)
    for i in range(14):a=i/14*math.tau;g.ell((x+.62*math.cos(a),y-.25,z+2.25+.62*math.sin(a)),.3,'gold','#d18a22',10)
    g.ell((x,y-.5,z+2.25),(.52,.5,.52),'gold',k);g.ell((x,y-.95,z+2.08),(.26,.22,.2),'gold',k,12);g.ell((x,y-1.15,z+2.17),(.1,.07,.07),'eye','#2a1a10',8)
def xtree(g,c,h,lights=True,snow=False,dens=1.):
    x,y,z=c;g.tube([(x,y,z),(x,y,z+h*.95)],[h*.045,h*.01],'wood','#6b4322',8);n=int(1500*dens)
    g.lathe([(h*.27,.16*h),(.02,h*.97)],'needle','#164a25',20,c)
    for i in range(n):
        u=1-math.sqrt(1-R.random()*.985);lay=(u*8)%1;rr=h*.36*(1-u)**.95*(1.12-.32*lay)+.03;a=R.random()*math.tau;zz=z+h*(.12+.87*u)
        o=Vector((x+rr*.45*math.cos(a),y+rr*.45*math.sin(a),zz+h*.02));e=Vector((x+rr*math.cos(a),y+rr*math.sin(a),zz-h*.035));t=(e-o);sd=Vector((-math.sin(a),math.cos(a),0));L=t.length;c1=V(R.choice(['#1f6b34','#2a7d3c','#185a2b']),.2)
        w=sd*L*.3
        g.add([o,(o+e)/2+w,(o+e)/2-w,e,(o+e)/2+Vector((0,0,L*.09))],[(0,1,4),(1,3,4),(3,2,4),(2,0,4)],'snowm' if snow and R.random()<.33 else 'needle',c1,False)
    if lights:
        cs=['#ff3b3b','#ffd23f','#4dc3ff','#ff7ae0','#fff1c4']
        for i in range(int(110*dens)):
            u=i/(110*dens)*.95;a=i*.62;rr=h*.36*(1-u)**.95*1.08+.03;p=(x+rr*math.cos(a),y+rr*math.sin(a),z+h*(.12+.87*u)-h*.03);g.ell(p,h*.0085,'glow',cs[i%5],7)
        for i in range(int(46*dens)):
            u=1-math.sqrt(1-R.random()*.9);a=R.random()*6.28;rr=h*.36*(1-u)**.95*1.05;g.ell((x+rr*math.cos(a),y+rr*math.sin(a),z+h*(.12+.87*u)-h*.045),h*.024*(1-u*.4),'gold' if i%3==0 else 'shell',R.choice(['#e3263a','#ffc64a','#ff86ae','#3fb5d8']),14)
        st=[]
        for k in range(10):
            a=k/10*math.tau+math.pi/2;r=h*(.085 if k%2==0 else .036);st.append((x+r*math.cos(a),y,z+h*1.03+r*math.sin(a)))
        g.add(st+[(x,y-h*.022,z+h*1.03),(x,y+h*.022,z+h*1.03)],[(k,(k+1)%10,10) for k in range(10)]+[((k+1)%10,k,11) for k in range(10)],'glow','#ffd24a',False)
def fountain():
    g=G();g.lathe([(4.2,0),(4.3,.75),(4.0,.9),(3.75,.8),(3.7,.35)],'stone','#fff3dc',56);ring_h(g,.86,4.05,.16)
    g.lathe([(3.72,.62),(.01,.62)],'win' if 0 else 'spray','#8fe8f5',48);g.lathe([(.6,.3),(.4,1.0),(.35,1.9),(1.7,2.3),(1.75,2.45),(.3,2.4),(.25,3.4),(.9,3.7),(.9,3.8),(.1,3.75)],'stone','#fff3dc',36);ring_h(g,2.45,1.74,.09);ring_h(g,3.8,.9,.06)
    for k in range(40):
        a=k/40*math.tau;g.tube([((1.7+.9*t)*math.cos(a),(1.7+.9*t)*math.sin(a),2.45+.5*t-2.35*t*t) for t in[i/7 for i in range(8)]],[.05-.02*i/7 for i in range(8)],'spray','#ffffff',5)
    for k in range(18):
        a=k/18*math.tau;g.tube([((.1+.85*t)*math.cos(a),(.1+.85*t)*math.sin(a),3.8+2.6*t-3.9*t*t) for t in[i/9 for i in range(10)]],.035,'spray','#ffffff',5)
    return g.mesh('fountain')
def ring_h(g,z,r,t):g.tube([(r*math.cos(a/48*math.tau),r*math.sin(a/48*math.tau),z) for a in range(48)],t,'gold','#ffc64a',8,closed=True)
def bed():
    R.seed(5);g=G();g.box((0,0,.25),(8,5,.5),'stone','#cdb48a',.15);g.box((0,0,.45),(7.4,4.4,.2),'matte','#5a3a22',.05)
    for r,cs in enumerate((['#ff4d8d','#ff2f6e'],['#ffffff','#fff2c9'],['#ffb52e','#ff8c2e'],['#b98cff','#9a63f0'])):
        for k in range(16):
            x=(k-7.5)*.45+R.uniform(-.06,.06);y=1.6-r*1.05+R.uniform(-.12,.12);z=.95+R.uniform(-.08,.1);c=V(cs[k%2],.08)
            g.tube([(x,y,.5),(x,y,z)],.03,'leaf','#4f9a35',5)
            for q in range(4):a=q*1.6+k;g.add([(x,y,.55),(x+.18*math.cos(a)-.06*math.sin(a),y+.18*math.sin(a)+.06*math.cos(a),.75),(x+.18*math.cos(a)+.06*math.sin(a),y+.18*math.sin(a)-.06*math.cos(a),.75),(x+.36*math.cos(a),y+.36*math.sin(a),.8)],[(0,1,3),(0,3,2)],'leaf',V('#4f9a35',.2))
            for q in range(7):a=q/7*math.tau;g.ell((x+.13*math.cos(a),y+.13*math.sin(a),z),(.1,.1,.05),'cloth',c,8,(0,-.5,a) if 0 else (0,0,0))
            g.ell((x,y,z+.05),.08,'cloth','#ffd23f',8)
    return g.mesh('bed')
def boat():
    g=G();L=4.2
    vs=[];F=[];n=16;m=8
    for i in range(n+1):
        u=i/n*2-1;w=1.15*(1-abs(u)**2.6)+.02;kz=.15+.55*u**4
        for j in range(m+1):
            a=j/m*math.pi;vs.append((u*L,-w*math.cos(a),1.05+.35*u*u-(1.05+.35*u*u-kz)*math.sin(a)**.7))
    for i in range(n):
        for j in range(m):q=i*(m+1)+j;F.append((q,q+m+1,q+m+2,q+1))
    g.add(vs,F,'wood','#fff4e2')
    for s in(0,m):g.tube([vs[i*(m+1)+s] for i in range(n+1)],.07,'wood','#8a4c22',8)
    g.box((0,0,.85),(6.4,1.8,.08),'wood','#c08a4e',.02);g.tube([(.4,0,.6),(.4,0,9)],[.1,.06],'wood','#8a5a2c',8)
    def sail(p,q,r,b,c1,c2):
        vs=[];co=[];F=[];n=12
        for i in range(n+1):
            for j in range(n+1):
                u,v=i/n,j/n;P=Vector(p).lerp(q,u*(1-v)).lerp(r,v) if 0 else (Vector(p)*(1-v)+Vector(r)*v)*(1-u)+(Vector(q)*(1-v)+Vector(r)*v)*u;P.y+=b*math.sin(u*math.pi)*math.sin(min(1,v+.15)*math.pi)*1;vs.append(P);co.append(C(c1 if int(v*6)%2 else c2))
        for i in range(n):
            for j in range(n):q_=i*(n+1)+j;F.append((q_,q_+1,q_+n+2,q_+n+1))
        g.add(vs,F,'cloth',co)
    sail((.25,0,1.9),(-3.6,0,1.9),(.3,0,8.7),.8,'#ffffff','#ff86ae');sail((.6,0,1.7),(3.9,0,1.5),(.5,0,8.0),.7,'#ffffff','#fff3e0');g.tube([(.4,0,1.8),(-3.7,0,1.8)],.05,'wood','#8a5a2c',6)
    return g.mesh('boat')
def pier(L,w):
    R.seed(4);g=G();n=int(L/.42)
    for i in range(n):g.box((i*.42+.2,R.uniform(-.06,.06),1.3+R.uniform(-.01,.01)),(.38,w,.12),'wood',V('#a4703c',.2),.025)
    for s in(-1,1):
        g.box((L/2,s*w*.38,1.17),(L,.2,.18),'wood','#6b4322',.03)
        for i in range(int(L/4)+1):
            x=min(L-.3,i*4+.3);g.tube([(x,s*w*.5,-3),(x,s*w*.5,2.1)],.17,'wood','#7a5030',12);
            for z in(1.5,1.56,1.62):g.lathe([(.18,z),(.21,z+.03),(.18,z+.06)],'cloth','#e8d7a8',12,(x,s*w*.5,0))
            if i:
                P=[(x-4+4*t,s*w*.5,2.0-.9*4*t*(1-t)*.5) for t in[q/8 for q in range(9)]];g.tube(P,.04,'cloth','#e8d7a8',6)
    return g.mesh('pier')
def human(par,sk='#f0b98d',hair='#4a2a17',shirt='#ff5d8f',pants='#2f6fb5',long=False,hat=False,scale=1.):
    """Figur ~1,55 m hoch, schaut nach -Y. Liefert Gelenk-Empties."""
    root=_e(T(s=scale),par);J={'root':root};R.seed(hash(shirt+hair)%999)
    g=G();g.lathe([(.02,.62),(.17,.64),(.185,.74),(.165,.88),(.19,1.0),(.185,1.08),(.11,1.15),(.06,1.17)],'cloth',shirt,24)
    g.lathe([(.055,1.12),(.055,1.24)],'skin',sk,14);g.lathe([(.02,.56),(.175,.58),(.185,.68),(.18,.72)],'cloth',pants,24);g.lathe([(.187,.70),(.193,.715),(.187,.735)],'cloth','#5a3a22',24)
    sh=C(shirt);hell=tuple(min(1,q*1.25+.10) for q in sh);dk=tuple(q*.62 for q in sh)
    g.tube([(.072*math.cos(q/18*math.tau),.066*math.sin(q/18*math.tau)-.002,1.158) for q in range(18)],.017,'cloth',hell,7,closed=True)
    for z_,r_ in((.752,.1865),(.775,.1845)):g.tube([(r_*math.cos(q/30*math.tau),r_*math.sin(q/30*math.tau),z_) for q in range(30)],.0065,'cloth',hell,5,closed=True)
    mo=R.randrange(3)
    if mo==0:
        for z_ in(.86,.90,.94,.98):rr=np.interp(z_,[.88,1.0],[.169,.192]);g.tube([(rr*math.cos(q/30*math.tau),rr*math.sin(q/30*math.tau),z_) for q in range(30)],.0085,'cloth','#fffaf0',5,closed=True)
    elif mo==1:
        for z_ in(.84,.92,1.0,1.08):g.ell((0,-np.interp(z_,[.84,.88,1.0,1.08],[.172,.169,.192,.187]),z_),(.012,.008,.012),'eye','#fffaf0',8)
        g.box((.085,-.176,.965),(.085,.02,.075),'cloth',dk,.008)
    else:
        for q in range(5):g.tube([(0,-.196,.945),(.052*math.sin((q-2)*.42),-.193,.945+.066*math.cos((q-2)*.42))],[.007,.013],'shell','#ffe2ec',6)
        g.ell((0,-.197,.942),(.024,.010,.014),'shell','#ffc6d8',8)
    for sg in(-1,1):g.ell((sg*.165,0,1.055),(.075,.082,.062),'cloth',shirt,14)
    pd=tuple(q*.7 for q in C(pants))
    for sg in(-1,1):g.tube([(sg*.075,-.176,.685),(sg*.125,-.150,.655),(sg*.165,-.090,.64)],.006,'cloth',pd,5);g.tube([(sg*.020,-.192,.705),(sg*.035,-.205,.66),(sg*.028,-.203,.615)],.006,'cloth','#fffaf0',5)
    b=_e(T(),root);J['body']=b;ob(g.mesh('torso'),None,b)
    h=_e(T(0,0,1.2),b);J['head']=h;g=G()
    g.ell((0,0,.26),(.255,.24,.265),'skin',sk,32);g.ell((0,-.05,.14),(.19,.17,.14),'skin',sk,24)
    for s in(-1,1):
        g.ell((s*.25,.01,.23),(.035,.055,.07),'skin',sk,12);g.ell((s*.095,-.205,.27),(.058,.035,.07),'eye','#ffffff',16);g.ell((s*.092,-.232,.268),(.036,.018,.045),'eye','#5a3418' if hair!='#f2cf72' else '#2f7fc0',14);g.ell((s*.092,-.243,.268),(.02,.012,.028),'eye','#0a0605',10);g.ell((s*.092+.013,-.251,.285),.009,'glow','#ffffff',6)
        g.tube([(s*.045,-.238,.365),(s*.09,-.245,.382),(s*.145,-.222,.362)],[.009,.014,.007],'cloth',hair,6);g.ell((s*.150,-.171,.172),(.042,.0085,.027),'skin',tuple(min(1,a*b) for a,b in zip(C(sk),(1.08,.80,.78))),14,(0,0,s*.62))
    li=tuple(q*.86 for q in C(sk));ir=(.16,.36,.62) if hair in('#f2cf72',) else ((.10,.30,.16) if hair in('#b5502a',) else (.20,.09,.035))
    for sg in(-1,1):
        ex=sg*.095;g.ell((sg*.092,-.2375,.268),(.030,.0150,.038),'eye',ir,16);g.ell((sg*.092-.012,-.2520,.252),.0045,'glow','#ffffff',6)
        g.tube([(ex+.060*math.cos(q),-.213-.027*math.sin(q)-.004,.274+.062*math.sin(q)) for q in[math.pi*(.04+.92*i/9) for i in range(10)]],[.004]+[.0115]*8+[.004],'skin',li,7)
        g.tube([(ex+.062*math.cos(q),-.222-.028*math.sin(q),.271+.060*math.sin(q)) for q in[math.pi*(.04+.92*i/9) for i in range(10)]],.0042,'cloth','#24140c',5)
        for i in range(3 if long else 1):q=math.pi*(.5-sg*(.24+.09*i));g.tube([(ex+.060*math.cos(q),-.236,.272+.060*math.sin(q)),(ex+.083*math.cos(q),-.247,.277+.084*math.sin(q))],[.005,.0015],'cloth','#24140c',4)
        g.tube([(ex+.045*math.cos(q),-.219-.018*abs(math.sin(q)),.268+.058*math.sin(q)) for q in[-math.pi*(.15+.7*i/7) for i in range(8)]],.0045,'skin',li,5)
        g.ell((sg*.268,-.008,.23),(.018,.030,.042),'skin',tuple(q*.72 for q in C(sk)),10)
    if R.random()<.55:
        for i in range(9):g.ell((R.choice([-1,1])*R.uniform(.05,.14),-.236+.02*R.random(),R.uniform(.165,.205)),.0045,'skin',tuple(q*.62 for q in C(sk)),5)
    g.ell((0,-.25,.2),(.026,.03,.024),'skin',sk,12);g.tube([(-.062,-.208,.135),(-.03,-.226,.112),(0,-.231,.106),(.03,-.226,.112),(.062,-.208,.135)],[.007,.013,.016,.013,.007],'skin','#b8433f',6)
    # Haare: feine Kurven (haar3d.py), darunter dunkle Kopfhaut
    kh=tuple(q*.42 for q in C(hair));g.ell((0,.036,.312),(.258,.236,.236),'cloth',kh,28)
    if hat:
        g.lathe([(.29,.40),(.30,.43),(.30,.47),(.28,.49)],'snowm','#ffffff',24);g.tube([(0,0,.46),(0,.02,.6),(.05,.08,.72),(.16,.14,.74)],[.275,.2,.11,.05],'cloth','#d3203a',20);g.ell((.2,.16,.71),.06,'snowm','#ffffff',12)
    ob(g.mesh('head'),None,h);haar(h,hair,long,hat,R.randrange(9999))
    for s,nm in((-1,'L'),(1,'R')):
        a=_e(T(s*.185,0,1.05),b);J['arm'+nm]=a;g=G();g.tube([(0,0,.02),(s*.035,0,-.1),(s*.045,-.005,-.2)],[.062,.066,.062],'cloth',shirt,12);g.tube([(s*.04,0,-.17),(s*.055,-.015,-.3),(s*.055,-.045,-.42)],[.043,.041,.034],'skin',sk,10);g.ell((s*.055,-.050,-.450),(.036,.042,.046),'skin',sk,12);[g.tube([(s*(.055+.0),-.050+(q-1.5)*.0225,-.470),(s*(.057),-.054+(q-1.5)*.026,-.505),(s*(.046),-.058+(q-1.5)*.026,-.530+.006*abs(q-1.5))],[.0135,.0130,.0095],'skin',sk,8) for q in range(4)];g.tube([(s*.040,-.082,-.445),(s*.020,-.100,-.462),(s*.014,-.104,-.485)],[.0145,.0135,.010],'skin',sk,8)
        g.tube([(s*.044+.062*math.cos(q/16*math.tau),-.004+.062*math.sin(q/16*math.tau),-.196) for q in range(16)],.0085,'cloth',hell,6,closed=True);nm=='L' and s==-1 and g.tube([(s*.055+.038*math.cos(q/14*math.tau),-.040+.038*math.sin(q/14*math.tau),-.395) for q in range(14)],.009,'cloth','#ffcf3f',6,closed=True);ob(g.mesh('arm'),None,a)
        l=_e(T(s*.09,0,.62),root);J['leg'+nm]=l;g=G();g.tube([(0,0,0),(0,-.005,-.18),(0,0,-.34)],[.092,.086,.078],'cloth',pants,14);g.lathe([(.082,-.36),(.085,-.33),(.08,-.3)],'cloth',tuple(c*.7 for c in C(pants)),14);g.tube([(0,0,-.3),(0,.005,-.55)],[.052,.042],'skin',sk,10);g.ell((0,-.04,-.575),(.062,.115,.05),'cloth','#ffffff',14);g.box((0,-.04,-.607),(.130,.242,.034),'matte','#d9d2c6',.015);g.lathe([(.050,-.535),(.056,-.52),(.050,-.47),(.046,-.465)],'cloth','#f7f4ee',14);g.box((0,-.04,-.592),(.133,.245,.008),'matte',shirt,.003);[g.tube([(-.026,-.072-.022*q,-.532-.004*q),(.026,-.078-.022*q,-.532-.004*q)],.0048,'cloth',shirt,5) for q in range(4)];g.ell((0,-.140,-.583),(.050,.028,.030),'matte','#ece6da',12);ob(g.mesh('leg'),None,l)
    return J
def walk(J,f,t,pos,ang,speed=1.35,amp=.62):
    ph=t*speed*math.pi*1.45;s=math.sin(ph)
    key(J['root'],f,T(pos[0],pos[1],pos[2]+abs(math.cos(ph))*.03,0,0,ang,s=J.get('sc',1)))
    key(J['legL'],f,T(-.09,0,.62,amp*s*.85));key(J['legR'],f,T(.09,0,.62,-amp*s*.85))
    key(J['armL'],f,T(-.185,0,1.05,-amp*s*.8,.08));key(J['armR'],f,T(.185,0,1.05,amp*s*.8,-.08));key(J['body'],f,T(0,0,0,-.03,0,.07*s));key(J['head'],f,T(0,0,1.2,.02*math.sin(ph*2),0,-.05*s))
def quad(par,col='#a5754a',kind='capy'):
    """einfaches Begleit-Tier (fern/mittel)"""
    root=_e(T(),par);J={'root':root};b=_e(T(),root);J['body']=b;g=G()
    if kind=='dog':
        g.ell((0,.05,.42),(.17,.32,.17),'cloth',col,20);g.ell((0,-.2,.46),(.15,.16,.18),'cloth','#ffffff',16);g.ell((0,-.36,.68),(.17,.17,.165),'cloth',col,20);g.ell((0,-.52,.62),(.09,.11,.075),'cloth','#ffffff',14);g.ell((0,-.625,.655),(.035,.025,.026),'eye','#120c0a',10);g.tube([(0,.33,.5),(0,.45,.62),(0,.44,.76)],[.05,.045,.015],'cloth',col,8);g.lathe([(.155,-.02),(.165,0),(.155,.02)],'cloth','#e3263a',18,(0,-.27,.55))
        g.ell((0,-.6,.555),(.03,.05,.015),'skin','#ff7a90',8)
        for s in(-1,1):g.ell((s*.15,-.33,.72),(.045,.07,.13),'cloth',tuple(c*.6 for c in C(col)),12,(0,-s*.3,0));g.ell((s*.07,-.505,.72),.03,'eye','#120c0a',10);g.ell((s*.075,-.53,.735),.008,'glow','#ffffff',6)
        hh=.38
    else:
        g.ell((0,.08,.45),(.24,.42,.25),'cloth',col,24);g.ell((0,-.42,.62),(.15,.22,.15),'cloth',col,20);g.ell((0,-.58,.58),(.115,.12,.115),'cloth',tuple(c*.8 for c in C(col)),16)
        for s in(-1,1):g.ell((s*.11,-.3,.77),(.03,.03,.045),'cloth',tuple(c*.6 for c in C(col)),10);g.ell((s*.125,-.46,.69),.025,'eye','#120c0a',10);g.ell((s*.04,-.695,.61),.016,'eye','#120c0a',8)
        g.ell((0,-.36,.84),.09,'shell','#ff9a1f',14);hh=.32
    ob(g.mesh('pet'),None,b);k=0
    for y in(-.2,.27):
        for s in(-1,1):
            l=_e(T(s*.1,y,hh),root);J['l%d'%k]=l;k+=1;g=G();g.tube([(0,0,.02),(0,0,-hh+.05)],[.06,.045],'cloth',col,10);g.ell((0,-.02,-hh+.04),(.05,.07,.04),'cloth','#ffffff' if kind=='dog' else tuple(c*.55 for c in C(col)),10);ob(g.mesh('leg'),None,l)
    J['hh']=hh;return J
def trot(J,f,t,pos,ang):
    ph=t*9.5;key(J['root'],f,T(pos[0],pos[1],pos[2],0,0,ang));key(J['body'],f,T(0,0,.025*abs(math.sin(ph)),.03*math.sin(ph)))
    k=0
    for y in(-.2,.27):
        for s in(-1,1):key(J['l%d'%k],f,T(s*.1,y,J['hh'],.55*math.sin(ph+(0 if k in(0,3) else math.pi))));k+=1
