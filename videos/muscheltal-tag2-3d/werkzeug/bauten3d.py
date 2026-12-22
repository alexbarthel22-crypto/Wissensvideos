"""Gebäude und Requisiten Tag 2: Bizeps-Bucht, Tierheim Pfotenkuss, Dönerbude, Coco Bay, Schatztruhe, Podest, Scooter"""
from lib import *;import lib;from lib import _e;from figuren3d import V,thatch,text,disc,ring,ring_h
CS=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0']
def neon(col,st=3.):
    k='neon%s%s'%(col,st)
    if k not in lib._m:m,n_,b,_=newmat(k);b.inputs['Base Color'].default_value=(*C(col),1);b.inputs['Emission Color'].default_value=(*C(col),1);b.inputs['Emission Strength'].default_value=st;lib._m[k]=m
    return lib._m[k]
def schrift(s,font,size,maxw,col,M,par=None,ext=.02,mt=None,bev=0):return ob(text(s,font,size,ext,maxw,col,mt,bev),M@T(rx=math.pi/2),par)
def kette(g,a,b,sag=.4,n=9,r=.05,k0=0):
    a,b=Vector(a),Vector(b);P=[a.lerp(b,t/12)-Vector((0,0,sag*4*t/12*(1-t/12))) for t in range(13)];g.tube(P,.012,'matte','#2a2a30',5)
    for i in range(1,n):t=i/n;g.ell(a.lerp(b,t)-Vector((0,0,sag*4*t*(1-t)+r)),r,'glow',CS[(i+k0)%5],8)
def pille(g,c,w,h,mt,col,d=.16):
    """abgerundetes Schild in der XZ-Ebene"""
    r=h/2;P=[]
    for s in(1,-1):
        for i in range(13):a=(-90+i*15) if s>0 else (90+i*15);P.append((c[0]+s*(w/2-r)+r*math.cos(math.radians(a)),c[2]+r*math.sin(math.radians(a))))
    n=len(P);vs=[(x,c[1]-d/2,z) for x,z in P]+[(x,c[1]+d/2,z) for x,z in P];g.add(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],mt,col,False)
def pfote(g,c,r,col='#ff86ae'):
    x,y,z=c;g.ell((x,y,z-.25*r),(.5*r,.06,.42*r),'cloth',col,16)
    for a in(-55,-18,18,55):q=math.radians(a);g.ell((x+.72*r*math.sin(q),y,z+.62*r*math.cos(q)-.05*r),(.19*r,.06,.25*r),'cloth',col,12)
# ---------------- Gym ----------------
GZ=1.32
def scheibe(g,c,r,w,col):x,y,z=c;P=[(r*.2,-w),(r*.95,-w),(r,-w*.6),(r,w*.6),(r*.95,w),(r*.2,w)];s0=len(g.v);h=G();h.lathe(P,'matte',col,28);g.add([(x+q[2],y+q[0],z+q[1]) for q in h.v],h.f,'matte',col)
def hantel(L=1.9,r=.36,cols=('#23262f','#d3203a')):
    g=G();g.tube([(-L/2,0,0),(L/2,0,0)],.022,'gold','#c8ccd4',10)
    for s in(-1,1):scheibe(g,(s*(L/2-.12),0,0),r*.8,.035,cols[1]);scheibe(g,(s*(L/2-.22),0,0),r,.045,cols[0]);g.tube([(s*(L/2-.05),0,0),(s*(L/2+.03),0,0)],.035,'gold','#c8ccd4',10)
    return g.mesh('hantel')
def gym(FT,FI):
    """Liefert [(Objekt, Zielmatrix, Zeitversatz)], Ursprung = Mitte der Plattform, Front -Y"""
    W,D=8.2,5.4;Q=[];R.seed(12)
    def tl(g,name,d,p=(0,0,0)):o=ob(g.mesh(name),T(*p));Q.append((o,T(*p),d));return o
    g=G()
    for i in range(int(2*W/.42)+2):g.box((-W-.2+i*.42,0,GZ-.16),(.39,2*D+.9,.14),'wood',V('#b07a45',.16),.025)
    for x in(-W,-W/3,W/3,W):
        for y in(-D,D):g.tube([(x,y,-3.5),(x,y,GZ-.1)],.2,'wood','#6b4322',12);g.lathe([(.23,0),(.27,.05),(.23,.1)],'cloth','#e8d7a8',12,(x,y,.55))
    g.box((0,0,GZ-.05),(2*W-.5,2*D-.5,.08),'matte','#26304f',.02);g.box((0,-.2,GZ-.005),(1.7,2*D-1.,.02),'matte','#3c5088',.005)
    for k in range(8):
        y=-D+1.0+k*1.05
        for s in(-1,1):g.box((s*.26,y,GZ+.012),(.62,.11,.012),'glow','#ffb13b',.004,-s*.62)
    tl(g,'deck',0)
    g=G()
    for s in(-1,1):
        for y in(-D,-D/2,0,D/2,D):g.tube([(s*(W+.1),y,GZ-.2),(s*(W+.1),y,GZ+1.)],.07,'wood','#6b4322',8)
        for z in(.5,.95):g.tube([(s*(W+.1),-D,GZ+z),(s*(W+.1),D,GZ+z)],.05,'wood','#8a5a2c',8)
        for k in range(5):
            x0=1.3+k*(W-1.3)/4
            g.tube([(s*x0,-D-.1,GZ-.2),(s*x0,-D-.1,GZ+1.)],.07,'wood','#6b4322',8);g.ell((s*x0,-D-.1,GZ+1.12),.12,'glow',CS[k],12)
        for z in(.5,.95):g.tube([(s*1.3,-D-.1,GZ+z),(s*W,-D-.1,GZ+z)],.05,'wood','#8a5a2c',8)
    tl(g,'gel',.10)
    g=G();g.box((0,D-.1,GZ+1.75),(2*W,.14,3.5),'wood','#8a5a2c',.03);g.box((0,D-.2,GZ+1.85),(2*W-.5,.08,2.9),'win','#ffffff',.01)
    for k in range(9):g.box((-W+.3+k*(2*W-.6)/8,D-.26,GZ+1.85),(.06,.05,2.9),'gold','#d8dde6',.01)
    for x,w,c in((-4.4,1.9,'#3f9df0'),(-1.9,2.2,'#161a2c'),(3.1,2.6,'#161a2c')):g.box((x,D-.36,GZ+2.6),(w,.12,.86),'matte','#101322',.05);g.box((x,D-.43,GZ+2.6),(w-.12,.03,.74),'matte',c,.02)
    g.lathe([(.001,0),(.46,0),(.5,.03),(.46,.06)],'matte','#fff',28) if 0 else None;disc(g,(.35,D-.36,GZ+2.6),.46,'matte');ring(g,(.35,D-.34,GZ+2.6),.47,.04,'matte','#161a2c');g.tube([(.35,D-.5,GZ+2.6),(.35,D-.5,GZ+2.9)],.018,'matte','#111',6);g.tube([(.35,D-.5,GZ+2.6),(.56,D-.5,GZ+2.7)],.018,'matte','#d3203a',6)
    o=tl(g,'wand',.2)
    for x,w,s,c in((-4.4,1.6,'WORKOUT','#ffffff'),(-1.9,1.9,'NO PAIN','#ff5a4a'),(3.1,2.3,'DU SCHAFFST DAS','#5dff8a')):schrift(s,FI,.42,w,c,T(x,D-.47,GZ+2.6),o,.005,neon(c,1.6))
    # Schild
    g=G();[g.tube([(s*4.2,D-.05,GZ+3.2),(s*4.2,D-.05,GZ+4.4)],.12,'wood','#5a3418',10) for s in(-1,1)];g.box((0,D-.15,GZ+5.0),(11.6,.4,2.5),'glow','#ff6a2a',.18);g.box((0,D-.36,GZ+5.0),(11.1,.14,2.05),'matte','#1d2a4a',.12)
    o=tl(g,'schild',.86);schrift('BIZEPS-BUCHT',FT,1.25,7.4,'#ffffff',T(0,D-.47,GZ+5.28),o,.05,neon('#ffffff',1.1));schrift('FITNESS · @sam5961059',FI,.5,6.6,'#ffd23f',T(0,D-.47,GZ+4.42),o,.02,neon('#ffd23f',1.1))
    for s in(-1,1): # Bizeps
        g=G();sk='#ffc64a';P=[(-.75,0,-.45),(-.2,0,-.5),(.35,0,-.42),(.62,0,-.15),(.55,0,.35),(.42,0,.62)];g.tube([(p[0]*s,p[1],p[2]) for p in P],[.2,.24,.24,.2,.17,.13],'skin',sk,16);g.ell((-.12*s,0,-.22),(.33,.2,.3),'skin',sk,18);g.ell((.36*s,0,.74),(.23,.19,.2),'skin',sk,16);ob(g.mesh('biz'),T(s*4.65,D-.52,GZ+5.0),o)
    # Rack
    g=G()
    for s in(-1,1):
        for y in(-.45,.45):g.box((s*.85,y,1.2),(.1,.1,2.4),'matte','#d3203a',.02)
        g.box((s*.85,0,2.38),(.1,1.,.1),'matte','#d3203a',.02);g.box((s*.85,0,.05),(.12,1.2,.1),'matte','#23262f',.02)
    g.box((0,.45,2.38),(1.8,.1,.1),'matte','#d3203a',.02);g.box((0,-.45,2.38),(1.8,.1,.1),'matte','#d3203a',.02);g.box((0,0,.01),(2.6,1.9,.04),'matte','#11131c',.01);tl(g,'rack',.55,(-6.2,3.2,GZ))
    # Laufbänder
    for i,x in enumerate((-3.6,-2.2)):
        g=G();g.box((0,0,.13),(.85,1.9,.2),'matte','#23262f',.05);g.box((0,-.05,.24),(.58,1.75,.03),'cloth','#0d0e13',.01)
        for s in(-1,1):g.tube([(s*.4,.75,.2),(s*.4,.85,1.25),(s*.38,.45,1.3)],.035,'gold','#c8ccd4',10)
        g.box((0,.86,1.35),(.75,.12,.4),'matte','#161a2c',.04);g.box((0,.79,1.36),(.6,.02,.26),'glow','#3aa9ff',.01);tl(g,'lauf',.62+i*.08,(x,3.3,GZ))
    # Kabelzug + Boxsack
    g=G()
    for s in(-1,1):g.box((s*.7,0,1.35),(.12,.12,2.7),'gold','#aab0bc',.02);g.tube([(s*.7,0,2.6),(s*.35,-.1,1.7)],.012,'matte','#111',5);g.box((s*.33,-.1,1.65),(.2,.05,.07),'matte','#d3203a',.02)
    g.box((0,0,2.68),(1.5,.12,.12),'gold','#aab0bc',.02);[g.box((0,.05,.15+k*.13),(.6,.25,.11),'matte','#23262f',.02) for k in range(9)];tl(g,'zug',.74,(2.5,3.9,GZ))
    g=G();g.box((0,0,3.),(1.4,.12,.12),'matte','#3a3f4a',.02);g.tube([(.65,0,3.),(.65,.9,3.)],.06,'matte','#3a3f4a',8);g.tube([(.65,.9,3.),(.65,.9,0)],.08,'matte','#3a3f4a',10);tl(g,'galgen',.8,(4.5,2.9,GZ))
    g=G();g.tube([(0,0,0),(0,0,-.55)],.02,'gold','#c8ccd4',6);g.lathe([(.001,-1.85),(.2,-1.82),(.27,-1.7),(.28,-.75),(.2,-.6),(.001,-.55)],'shell','#c62a2a',28);g.lathe([(.283,-1.32),(.285,-1.25),(.283,-1.18)],'cloth','#fff',28);sack=ob(g.mesh('sack'),T(4.5,2.9,GZ+2.95));Q.append((sack,T(4.5,2.9,GZ+2.95),.82))
    # Spinde
    g=G()
    for k in range(4):c=['#3f9df0','#ff4f86'][k%2];g.box((k*.62,0,1.05),(.6,.6,2.1),'matte',c,.04);[g.box((k*.62,-.31,1.6+q*.09),(.34,.02,.03),'matte','#1d2a4a',.005) for q in range(3)];g.ell((k*.62+.2,-.32,1.05),.035,'gold','#ffc64a',8)
    tl(g,'spind',.7,(5.6,4.6,GZ))
    # Bank + Hantelregal
    g=G();g.box((0,0,.48),(.42,1.5,.14),'cloth','#d3203a',.05);[g.box((0,y,.22),(.5,.08,.42),'matte','#23262f',.02) for y in(-.5,.5)];g.box((0,0,.01),(1.7,2.1,.03),'matte','#11131c',.01);[g.box((s*.55,.6,.55),(.08,.08,1.1),'matte','#23262f',.02) for s in(-1,1)];tl(g,'bank',.66,(-6.3,.4,GZ))
    g=G();[g.box((s*1.25,0,.7),(.08,.5,1.4),'gold','#aab0bc',.02) for s in(-1,1)]
    for r,c in enumerate(('#6bff5a','#3ad0ff','#ff4f86')):
        g.box((0,0,.3+r*.45),(2.5,.45,.05),'gold','#aab0bc',.01)
        for k in range(6):
            x=-1.02+k*.41;g.tube([(x,-.16,.42+r*.45),(x,.16,.42+r*.45)],.03,'gold','#ddd',8)
            for s in(-1,1):g.ell((x,s*.15,.42+r*.45),(.1,.07,.1),'shell',c,10)
    tl(g,'regal',.85,(-6.4,-3.6,GZ))
    for i,(x,y,c) in enumerate(((-3.2,-1.4,'#24c08a'),(2.7,-.2,'#a46bff'),(2.7,-1.9,'#ff4f86'))):g=G();g.box((0,0,.02),(2.1,.8,.04),'cloth',c,.015);g.tube([(1.05,-.4,.07),(1.05,.4,.07)],.075,'cloth',c,14);tl(g,'matte%d'%i,.9+i*.06,(x,y,GZ))
    # Räder
    for i,(y,c) in enumerate(((1.3,'#24c08a'),(-.1,'#ffd23f'))):
        g=G();g.tube([(-.5,0,.05),(.5,0,.05)],.06,'matte','#23262f',10);s0=[];g.tube([(.38+.3*math.cos(a/20*math.tau),0,.42+.3*math.sin(a/20*math.tau)) for a in range(20)],.06,'matte',c,10,closed=True);g.tube([(.38,0,.42),(-.1,0,.6),(-.28,0,1.)],.05,'matte',c,10);g.tube([(.38,0,.42),(.5,0,1.15)],.05,'matte',c,10);g.box((-.3,0,1.04),(.34,.2,.08),'matte','#111',.03);g.box((.5,0,1.18),(.1,.5,.06),'matte','#111',.02);g.box((.56,0,1.32),(.04,.26,.18),'glow','#3aa9ff',.01);tl(g,'rad%d'%i,.88+i*.07,(6.4,y,GZ))
    # Shake-Bar
    g=G();g.box((0,0,.5),(3.2,.9,1.),'matte','#1d2a4a',.05);g.box((0,-.02,1.05),(3.5,1.1,.12),'wood','#ffb13b',.04)
    for k,c in enumerate(('#7a4a2a','#fff1cf','#5dff8a','#ff86ae','#ff9d1c')):
        x=-1.1+k*.42;g.lathe([(.08,0),(.11,.3),(.115,.31)],'spray','#fff',14,(x,0,1.11));g.lathe([(.075,.01),(.10,.27),(.001,.28)],'skin',c,14,(x,0,1.11));g.tube([(x,0,1.3),(x+.06,0,1.55)],.012,'matte','#ff4f86',6)
    g.lathe([(.16,0),(.14,.12),(.11,.14),(.14,.5),(.10,.52)],'gold','#d8dde6',16,(1.25,0,1.11));o=tl(g,'bar',1.,(5.6,-3.4,GZ));schrift('SHAKE BAR',FT,.5,2.4,'#fff',T(0,-.47,.55),o,.01,neon('#ffffff',1.2))
    return Q,sack
# ---------------- Tierheim ----------------
def zaun(g,a,b,h=.95):
    a,b=Vector(a),Vector(b);L=(b-a).length;n=int(L/.27);d=(b-a)/n;w=(b-a).normalized();rz=math.atan2(w.y,w.x)
    for i in range(n+1):p=a+d*i;g.box((p.x,p.y,p.z+h/2),(.15,.05,h),'matte','#ffffff',.02,rz);g.ell((p.x,p.y,p.z+h),(.075,.03,.09),'matte','#ffffff',8,(0,0,rz))
    for z in(.3,.7):q=(a+b)/2;g.box((q.x,q.y,q.z+z),(L,.04,.09),'matte','#f3f0ea',.01,rz)
def hundehaus(FT,name):
    g=G();g.box((0,0,.55),(1.3,1.4,1.1),'wood','#b5713a',.04);[g.box((0,-.72,.16+k*.2),(1.32,.03,.17),'wood',V('#c07f42'),.01) for k in range(5)]
    g.add([(-.66,-.7,1.1),(.66,-.7,1.1),(0,-.7,1.62),(-.66,.7,1.1),(.66,.7,1.1),(0,.7,1.62)],[(0,1,2),(4,3,5)],'wood','#b5713a',False)
    for s in(-1,1):
        for k in range(5):u=k/5;g.box((s*(.86*(1-u)-.08),0,1.02+.62*u+.06),(.24,1.75,.05),'shell',V('#c0502f'),.015)
    g.lathe([(.001,0)],'matte','#000',8) if 0 else None;g.box((0,-.745,.38),(.56,.03,.7),'matte','#3a1f12',.01);disc(g,(0,-.75,.72),.28,'matte','#3a1f12');g.box((0,-.80,1.22),(.85,.05,.26),'matte','#fffaf0',.02);o=ob(g.mesh('hh'));schrift(name,FT,.2,.7,'#5a2a14',T(0,-.835,1.22),o,.006);return o
def tierheim(FT,FI):
    R.seed(21);g=G();W,Dp,H=8.6,5.,5.;wd='#f8e3bf'
    g.box((0,0,H/2),(W,Dp,H),'stone',wd,.06);g.box((0,-.02,.25),(W+.2,Dp+.2,.5),'stone','#d9b98a',.05);g.box((0,-Dp/2-.03,2.62),(W+.1,.1,.18),'wood','#e6c79a',.02)
    rh=2.3
    for s in(-1,1):g.add([(s*W/2,-Dp/2,H),(s*W/2,Dp/2,H),(s*W/2,0,H+rh)],[(0,1,2)],'stone',wd,False)
    for s in(-1,1):
        for r in range(9):
            u=r/9
            for k in range(26):x=-W/2-.45+(k+.5)*(W+.9)/26;y=s*(Dp/2+.55)*(1-u);z=H-.2+(rh+.3)*u;g.ell((x,y-s*.12,z+.10),(.2,.24,.07),'shell',V('#cf5a36',.10),10,(s*.75,0,0))
    g.tube([(-W/2-.5,0,H+rh+.15),(W/2+.5,0,H+rh+.15)],.16,'shell','#b34a2b',10);g.box((2.7,.9,H+1.9),(.8,.8,1.8),'stone','#c9764f',.05)
    y=-Dp/2
    for z in(1.55,3.85):
        for x in((-2.9,2.9) if z<2 else (-2.9,0,2.9)):
            g.box((x,y-.03,z),(1.6,.12,1.35),'matte','#ffffff',.04);g.box((x,y-.08,z),(1.36,.08,1.12),'win','#fff',.02);g.box((x,y-.13,z),(.06,.04,1.12),'matte','#fff',.01);g.box((x,y-.2,z-.78),(1.75,.4,.16),'wood','#a5683a',.03)
            for k in range(11):g.ell((x-.75+k*.15,y-.24,z-.62+R.uniform(0,.08)),.10,'cloth',R.choice(['#ff5d8f','#ffd23f','#ffffff','#c77dff']),8)
    g.box((0,y-.05,1.2),(1.5,.16,2.2),'wood','#2f8f5a',.03);disc(g,(0,y-.12,2.25),.75,'wood','#2f8f5a');disc(g,(0,y-.22,2.3),.45,'win');ring(g,(0,y-.14,2.25),.77,.07,'wood','#7a4c26');[g.box((s*.78,y-.1,1.15),(.13,.16,2.25),'wood','#7a4c26',.03) for s in(-1,1)];g.ell((.48,y-.18,1.2),.07,'gold','#ffc64a',10);pfote(g,(0,y-.2,1.45),.34,'#ff86ae')
    g.box((0,y-.6,.12),(2.2,1.2,.24),'stone','#e9d5ac',.05)
    # Schild
    [g.tube([(s*2.6,-.3+y+.2,H),(s*2.6,y-.1,H+1.2)],.08,'wood','#5a3418',8) for s in(-1,1)]
    pille(g,(0,y-.22,H+1.45),8.3,1.95,'matte','#3a1f14',.22);pille(g,(0,y-.32,H+1.45),8.05,1.72,'matte','#ffffff',.2);pille(g,(0,y-.42,H+1.45),7.7,1.42,'shell','#c4623a',.2)
    for s in(-1,1):disc(g,(s*4.0,y-.52,H+1.45),.62,'matte');ring(g,(s*4.0,y-.5,H+1.45),.62,.07,'matte','#3a1f14');pfote(g,(s*4.0,y-.62,H+1.45),.42)
    for s in(-1,1):g.ell((s*.17,y-.42,H+2.72),(.25,.13,.42),'shell','#ff4f86',20,(0,s*.72,0))
    pass
    kette(g,(-4.8,y-.4,H+.1),(4.8,y-.4,H+.1),.35,20,.075)
    o=ob(g.mesh('tierheim'));schrift('TIERHEIM PFOTENKUSS',FT,.85,6.1,'#ffffff',T(0,y-.55,H+1.6),o,.03);schrift('Adoptieren · Kuscheln · Zuhause finden',FI,.3,5.2,'#ffe9b0',T(0,y-.55,H+1.02),o,.01);return o
def kratzbaum():
    g=G();g.box((0,0,.1),(1.5,1.2,.2),'cloth','#e9c9a3',.05);P=[(.0,0,z*.12+.2) for z in range(22)];g.tube(P,.16,'wood','#e0c08f',14)
    for k in range(22):g.tube([(.165*math.cos(a/12*math.tau),.165*math.sin(a/12*math.tau),.25+k*.115) for a in range(12)],.03,'cloth',V('#d9b27c'),6,closed=True)
    g.lathe([(.55,0),(.6,.06),(.55,.12)],'cloth','#7fd0d8',24,(0,0,2.75));g.lathe([(.4,0),(.45,.06),(.4,.12)],'cloth','#7fd0d8',24,(.42,0,1.6));g.tube([(.8,0,1.6),(.82,0,1.15)],.012,'cloth','#c33',5);g.ell((.82,0,1.08),.09,'cloth','#ff5d8f',12);return g.mesh('kb')
# ---------------- Dönerbude ----------------
def doener(FT,FI):
    R.seed(31);g=G();W=6.4
    g.box((0,0,-.04),(11,9,.1),'stone','#ead3a6',.02)
    for i in range(13):g.box((-5.4+i*.9,0,.015),(.04,9,.01),'stone','#cdb084',.002)
    for i in range(11):g.box((0,-4.4+i*.88,.015),(11,.04,.01),'stone','#cdb084',.002)
    g.box((0,2.2,1.9),(W,.2,3.8),'matte','#fff3da',.03);[g.box((s*W/2,1.1,1.9),(.2,2.4,3.8),'matte','#fff3da',.03) for s in(-1,1)];g.box((0,1.1,3.85),(W+.5,2.9,.22),'matte','#3a1f14',.05)
    g.box((0,2.05,2.),(W-.5,.1,2.6),'matte','#7a6a55',.02);g.box((0,-.05,.55),(W+.1,.75,1.1),'wood','#8a5a2c',.04);[g.box((-W/2+.2+k*.4,-.44,.55),(.36,.05,.95),'wood',V('#9c6a36'),.02) for k in range(17)];g.box((0,-.1,1.14),(W+.4,.95,.12),'stone','#fff3da',.04)
    n=14
    for k in range(n):
        x0=-W/2-.2+k*(W+.4)/n;w=(W+.4)/n;c=['#e23a2f','#ffffff'][k%2];vs=[];F=[]
        for i in range(9):
            u=i/8;y=-.35-1.25*u;z=3.75-.75*u-.12*math.sin(u*3.1);vs+=[(x0,y,z),(x0+w,y,z)]
        for i in range(7):a=i/6*math.pi;vs.append((x0+w/2-w/2*math.cos(a),-1.61,3.0-.26*math.sin(a)))
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]+[tuple(range(18,25))];g.add(vs,F,'cloth',c,False)
    for s in(-1,1):g.tube([(s*(W/2+.1),-1.5,3.),(s*(W/2+.1),-.3,2.4)],.04,'matte','#3a1f14',8)
    pille(g,(0,-.3,5.05),5.6,1.9,'matte','#2a1510',.3) if 0 else (g.box((0,-.2,5.),(5.6,.32,1.9),'matte','#2a1510',.2),g.box((0,-.38,5.),(5.25,.12,1.56),'glow','#ffc21f',.12))
    kette(g,(-W/2-.2,-1.6,3.1),(W/2+.2,-1.6,3.1),.0,17,.07)
    for x,c in((-1.9,'#e3263a'),(-1.6,'#ffd23f'),(-1.35,'#ffffff')):g.lathe([(.07,0),(.075,.24),(.03,.3),(.012,.38)],'shell',c,14,(x,-.2,1.2))
    for k,x in enumerate((.9,1.5,2.1)): # Döner im Papier
        g.lathe([(.02,0),(.13,.28),(.15,.3)],'matte','#ffffff',16,(x,-.25,1.2));g.ell((x,-.25,1.54),(.16,.13,.1),'cloth','#e0a55a',14)
        for q in range(12):g.ell((x+R.uniform(-.12,.12),-.25+R.uniform(-.1,.05),1.6+R.uniform(0,.06)),.035,'leaf',R.choice(['#6bbf3f','#e3322f','#fff3e0','#8a4c22']),7)
    o=ob(g.mesh('doener'));schrift('DÖNER',FT,1.65,4.7,'#c8281e',T(0,-.46,5.),o,.05)
    sp=G();sp.tube([(0,0,-.1),(0,0,2.1)],.035,'gold','#c8ccd4',10);sp.lathe([(.4,-.08),(.42,-.04),(.4,0)],'gold','#c8ccd4',24)
    for k in range(17):
        r=.2+.24*(k/16)**.8;z=.06+k*.1
        for j in range(16):a=j/16*math.tau+k*.3;sp.ell((r*.62*math.cos(a),r*.62*math.sin(a),z+R.uniform(-.02,.02)),(r*.45,r*.45,.065),'shell',V(R.choice(['#8a4a22','#a35a2a','#6f3818','#b8743c']),.15),8)
    sp.ell((0,0,1.84),(.17,.17,.12),'shell','#e3322f',16);S=ob(sp.mesh('spiess'),T(-.35,1.1,1.25),o);g=G();g.box((0,0,.9),(.8,.12,1.9),'matte','#23262f',.03);[g.box((0,-.07,.25+k*.4),(.6,.03,.24),'glow','#ff6a1f',.01) for k in range(4)];ob(g.mesh('grill'),T(-.35,1.7,1.2),o);return o,S
def schirm(c1,c2):
    g=G();g.tube([(0,0,0),(0,0,2.7)],.045,'wood','#fff',10);n=12
    for k in range(n):
        a0,a1=k/n*math.tau,(k+1)/n*math.tau;vs=[(0,0,2.75)]
        for i in(1,2,3,4):
            for a in(a0,(a0+a1)/2,a1):r=1.6*i/4;vs.append((r*math.cos(a),r*math.sin(a),2.75-.62*(i/4)**1.6-(.05 if a not in(a0,a1) else 0)*0))
        F=[(0,1,2),(0,2,3)]
        for i in range(3):F+=[(1+i*3,4+i*3,5+i*3,2+i*3),(2+i*3,5+i*3,6+i*3,3+i*3)]
        g.add(vs,F,'cloth',c1 if k%2 else c2)
    g.lathe([(.7,0),(.74,.03),(.7,.06)],'wood','#c08a4e',24,(0,0,.85));[g.lathe([(.25,0),(.27,.05),(.25,.1)],'wood','#8a5a2c',18,(1.15*math.cos(a),1.15*math.sin(a),.5)) or g.tube([(1.15*math.cos(a),1.15*math.sin(a),0),(1.15*math.cos(a),1.15*math.sin(a),.5)],.06,'wood','#6b4322',8) for a in(.3,2.4,4.4)];return g.mesh('schirm')
def schuerze(J,col='#ffffff',tuch=None):
    g=G();g.add([(-.12,-.2,1.02),(.12,-.2,1.02),(.17,-.205,.8),(.17,-.215,.5),(-.17,-.215,.5),(-.17,-.205,.8)],[(0,5,2,1),(5,4,3,2)],'cloth',col,False);g.tube([(-.12,-.195,1.02),(-.09,-.12,1.15)],.012,'cloth',col,6);g.tube([(.12,-.195,1.02),(.09,-.12,1.15)],.012,'cloth',col,6);ob(g.mesh('sch'),None,J['body'])
def mund(J,k=1.):
    m=_e(T(0,0,0),J['head']);g=G();g.ell((0,-.213,.118),(.058,.028,.052),'matte','#5a1018',20);g.ell((0,-.226,.090),(.036,.018,.020),'skin','#ff6f80',14);g.tube([(.058*math.cos(q/22*math.tau),-.226-.008*math.sin(q/22*math.tau)**2,.118+.052*math.sin(q/22*math.tau)) for q in range(22)],.0062,'skin','#c4524e',6,closed=True);[g.box(((q-1.5)*.019,-.2365,.1535-.002*abs(q-1.5)),(.0175,.010,.0165),'eye','#ffffff',.004) for q in range(4)];ob(g.mesh('mund'),None,m);m.location=(0,0,0);return m
# ---------------- Coco Bay ----------------
def cocobay(FT):
    R.seed(41);g=G();W=6.6
    g.box((0,0,-.5),(W+2.4,5.2,1.),'wood','#b98a55',.05);[g.box((-W/2-1.1+k*.42,0,.02),(.39,5.2,.05),'wood',V('#c2925c'),.015) for k in range(22)]
    for x in(-W/2,-W/6,W/6,W/2):
        for y in((-1.2,1.9) if abs(x)>2 else (1.9,)):g.tube([(x,y,0),(x+.04,y,1.5),(x,y,3.1)],.12,'wood','#d9b56b',10);[g.lathe([(.125,z),(.14,z+.03),(.125,z+.06)],'wood','#a5803f',10,(x,y,0)) for z in(.6,1.2,1.8,2.4)]
    g.box((0,1.95,1.5),(W,.12,3.),'wood','#5a3418',.03)
    for z in(1.35,2.1):
        g.box((0,1.7,z),(W-.5,.4,.07),'wood','#a4703c',.02)
        for k in range(15):x=-W/2+.5+k*.4;c=R.choice(['#5fe0c0','#ffd23f','#ff7ab0','#7fb8ff','#c9a2ff','#ff9d4a']);g.lathe([(.075,0),(.08,.26),(.03,.36),(.03,.48)],'shell',c,12,(x,1.7,z+.04))
    g.box((0,-1.15,.55),(W+.2,.7,1.1),'wood','#a4703c',.04);[g.tube([(-W/2+.1+k*.34,-1.52,.05),(-W/2+.1+k*.34,-1.52,1.08)],.16,'wood',V('#c99a5e'),8) for k in range(20)];g.box((0,-1.25,1.15),(W+.7,1.1,.13),'wood','#e2b878',.05)
    g.M=T(0,.4,0,0,0,0,(1.32,.92,1));thatch(g,3.7,2.3,2.95,9,False,110);g.M=Matrix()
    for x,c in((-2.3,'#ff5d8f'),(-.95,'#2fd0c0'),(1.1,'#ff8c42'),(2.4,'#ff5d8f')):kokos(g,(x,-1.4,1.22),c)
    for k in range(4):x=-2.4+k*1.6;g.tube([(x,-2.35,0),(x,-2.35,.78)],.06,'wood','#6b4322',10);g.lathe([(.27,0),(.3,.05),(.27,.12)],'shell','#ff8a5c',22,(x,-2.35,.78))
    # Schild
    [g.tube([(s*1.2,-2.35,3.3),(s*1.2,-2.35,4.6)],.07,'wood','#6b4322',8) for s in(-1,1)];pille(g,(0,-2.45,4.9),5.3,1.75,'wood','#8a5a2c',.25);pille(g,(0,-2.56,4.9),4.95,1.42,'matte','#fff6e4',.2);kokos(g,(1.75,-2.85,4.55),'#ff7ab0',1.9)
    o=ob(g.mesh('coco'));schrift('COCO',FT,.88,2.5,'#ff6a3d',T(-.75,-2.68,5.12),o,.03);schrift('BAY',FT,.52,1.5,'#12a3a0',T(-.75,-2.68,4.52),o,.03);return o
def kokos(g,c,sc,s=1.):
    x,y,z=c;g.lathe([(.02,0),(.13*s,.05*s),(.165*s,.15*s),(.15*s,.25*s)],'wood','#5a3418',20,c);g.lathe([(.148*s,.25*s),(.13*s,.255*s),(.12*s,.21*s),(.001,.2*s)],'matte','#fffaf0',20,c);g.tube([(x+.02,y,z+.2*s),(x+.10*s,y,z+.5*s)],.012*s,'matte',sc,6);g.ell((x-.1*s,y-.04*s,z+.29*s),(.06*s,.06*s,.05*s),'cloth',sc,10)
    for k in range(5):g.ell((x-.1*s+.05*s*math.cos(k*1.257),y-.07*s,z+.29*s+.05*s*math.sin(k*1.257)),.03*s,'cloth','#ffffff',8)
def fackel():
    g=G();g.tube([(0,0,0),(0,0,1.9)],.05,'wood','#6b4322',8);g.lathe([(.08,1.85),(.14,2.1),(.12,2.12)],'wood','#8a5a2c',12);return g.mesh('fackel')
def flamme():
    g=G();g.lathe([(.001,0),(.11,.1),(.12,.22),(.06,.42),(.001,.62)],'glow','#ff9a2a',14);g.lathe([(.001,.02),(.06,.12),(.06,.2),(.001,.36)],'glow','#ffe28a',12);return g.mesh('flamme')
def surf(c,c2):
    g=G();n=20;vs=[];F=[]
    for i in range(n+1):
        u=i/n;w=.3*math.sin(min(1,u*1.02)**.8*math.pi)**.55+.005
        for s in(-1,1):vs+=[(s*w,-.03,u*2.4),(s*w,.03,u*2.4)]
    for i in range(n):a=i*4;F+=[(a,a+4,a+6,a+2),(a+1,a+3,a+7,a+5),(a,a+1,a+5,a+4),(a+2,a+6,a+7,a+3)]
    g.add(vs,F,'shell',c);g.box((0,-.035,1.2),(.05,.02,2.1),'shell',c2,.005);return g.mesh('surf')
# ---------------- Münze, Truhe, Podest, Scooter, Konfetti ----------------
def muenze(r=.16):
    g=G();d=.12*r;h=G();h.lathe([(.001,-d),(r*.86,-d),(r*.9,-d*1.7),(r*.98,-d*1.7),(r,-d),(r,d),(r*.98,d*1.7),(r*.9,d*1.7),(r*.86,d),(.001,d)],'gold','#ffc21f',40);g.add([(v[0],v[2],v[1]) for v in h.v],h.f,'gold','#ffc21f')
    for s in(-1,1):
        for k in range(7):a=math.radians(-66+22*k);g.tube([(0,s*d,-r*.45),(r*.5*math.sin(a),s*(d+r*.10),r*.12*math.cos(a)*1.),(r*.66*math.sin(a),s*d*1.1,-r*.42+r*.98*math.cos(a))],[r*.05,r*.115,r*.07],'gold','#fff0a0',8)
        g.box((0,s*d,-r*.52),(r*.42,r*.14,r*.14),'gold','#fff0a0',.01)
    return g.mesh('muenze')
def truhe():
    g=G();W,D_,H=1.5,.95,.7
    for k in range(5):g.box((0,-D_/2,.07+k*.14),(W,.09,.13),'wood',V('#8a5226'),.015);g.box((0,D_/2,.07+k*.14),(W,.09,.13),'wood',V('#8a5226'),.015);[g.box((s*W/2,0,.07+k*.14),(.09,D_,.13),'wood',V('#8a5226'),.015) for s in(-1,1)]
    g.box((0,0,.04),(W,D_,.08),'wood','#5a3418',.01)
    for x in(-.55,.55):g.box((x,-D_/2-.05,H/2),(.13,.03,H+.04),'gold','#ffc64a',.01)
    g.tube([(-W/2-.03,-D_/2-.03,H),(W/2+.03,-D_/2-.03,H)],.04,'gold','#ffc64a',8);[g.tube([(s*(W/2+.03),-D_/2,H),(s*(W/2+.03),D_/2,H)],.04,'gold','#ffc64a',8) for s in(-1,1)]
    u=ob(g.mesh('truhe'));g=G();n=12
    for i in range(n):
        a=(i+.5)/n*math.pi;y,z=-D_/2*math.cos(a)-D_/2,D_/2*math.sin(a)*.85;m0=len(g.v);h=G();h.box((0,0,0),(W,.135,.07),'wood',V('#96592a'),.012);ro=Matrix.Rotation(math.pi/2-a,3,'X');g.add([tuple(ro@Vector(v)+Vector((0,y,z))) for v in h.v],h.f,'wood',h.c)
    for x in(-.55,.55):g.tube([(x,-D_/2*math.cos(a/14*math.pi)-D_/2,D_/2*.85*math.sin(a/14*math.pi)+.04) for a in range(15)],.05,'gold','#ffc64a',8)
    for s in(-1,1):g.add([(s*W/2,-D_/2,0)]+[(s*W/2,-D_/2*math.cos(a/14*math.pi)-D_/2,D_/2*.85*math.sin(a/14*math.pi)) for a in range(15)],[tuple([0,i+1,i+2]) for i in range(14)],'wood','#7a4520')
    d=_e(T(0,D_/2,H),u);ob(g.mesh('deckel'),None,d);g=G();g.box((0,-D_-.06,-.02),(.3,.08,.34),'gold','#ffd77a',.03);g.ell((0,-D_-.11,-.0),(.045,.02,.045),'matte','#2a1510',12);g.box((0,-D_-.11,-.07),(.035,.02,.1),'matte','#2a1510',.005);ob(g.mesh('schloss'),None,d);return u,d
def podest(FT):
    o=_e()
    for x,h,c,s in((0,1.5,'#ffc64a','1'),(-2.1,1.0,'#dfe5ee','2'),(2.1,.7,'#d98a4a','3')):
        g=G();g.box((x,0,h/2),(2.05,1.9,h),'stone','#fff6e4',.07);g.box((x,0,h-.05),(2.15,2.,.16),'gold' if s!='2' else 'shell',c,.04);g.box((x,0,.08),(2.15,2.,.16),'gold' if s!='2' else 'shell',c,.04);g.box((x,-.6,h+.045),(1.9,.7,.02),'cloth','#c81f3c',.005) if 0 else None;ob(g.mesh('pod'),None,o);schrift(s,FT,.85,1.,c,T(x,-1.0,h/2+.02),o,.06,mat('gold') if s!='2' else None,.015)
    return o
def krone():
    g=G();g.lathe([(.20,0),(.21,.02),(.205,.08),(.215,.10)],'gold','#ffc64a',32)
    for k in range(7):a=k/7*math.tau;x,y=.208*math.cos(a),.208*math.sin(a);t=(-math.sin(a)*.085,math.cos(a)*.085);g.add([(x+t[0],y+t[1],.09),(x-t[0],y-t[1],.09),(x*1.12,y*1.12,.26)],[(0,1,2)],'gold','#ffc64a',False);g.ell((x*1.12,y*1.12,.27),.025,'shell','#ff3b6b',10);g.ell((x*1.02,y*1.02,.05),.02,'eye',CS[k%5],8)
    return g.mesh('krone')
def scooter(c='#24c08a'):
    g=G();g.box((0,0,.14),(.17,.75,.05),'matte',c,.02);g.box((0,0,.17),(.14,.6,.012),'cloth','#161a22',.004)
    for y in(-.47,.45):g.tube([(0,y+.09*math.cos(a/18*math.tau),.10+.09*math.sin(a/18*math.tau)) for a in range(18)],.028,'matte','#14161c',8,closed=True);g.box((0,y,.10),(.05,.09,.09),'gold','#c8ccd4',.02)
    g.tube([(0,-.36,.15),(0,-.44,.24),(0,-.36,1.02)],.026,'matte','#23262f',10);g.tube([(-.23,-.36,1.03),(.23,-.36,1.03)],.018,'matte','#14161c',8);g.ell((0,-.42,.9),(.035,.03,.035),'glow','#fff6d0',10);g.box((0,-.36,1.05),(.08,.07,.03),'glow','#3aa9ff',.01);return g.mesh('scooter')
def konfetti(c,sz,n=350,seed=1,v=1.2,t0=-1.,up=0.):
    """fallende Papierschnipsel als ein Netz je Bild; Rückgabe: Hook"""
    r=random.Random(seed);cols=[C(x) for x in('#ff4d6d','#ffd23f','#4dd4ff','#6bff7a','#b98cff','#ff8c42','#ffffff')];D=[(r.random(),r.random(),r.random(),r.uniform(.7,1.3)*v,r.uniform(2,8),r.random()*6.3,r.choice(cols),r.uniform(.035,.07)) for _ in range(n)];o=ob(bpy.data.meshes.new('kf'))
    def h(f):
        t=f/24;g=G()
        for a,b,c_,vv,w,p,col,s in D:
            z=(c_*sz[2]-vv*(t-t0))
            z=z%sz[2] if not up else z
            P=Vector((c[0]+(a-.5)*sz[0]+.25*math.sin(t*1.7+p),c[1]+(b-.5)*sz[1]+.25*math.cos(t*1.3+p),c[2]+z));m=Euler((t*w+p,p*2,t*w*.6)).to_matrix();u,q=m@Vector((s,0,0)),m@Vector((0,s*1.5,0));g.add([P-u-q,P+u-q,P+u+q,P-u+q],[(0,1,2,3)],'cloth',col,False)
        old=o.data;o.data=g.mesh('kf');bpy.data.meshes.remove(old)
    return h
def funken(P,n=40,seed=2,col='#ffe28a',r0=.6,T0=0.,D0=.9,g0=1.2,s0=.03):
    """Goldfunken-Ausbruch bei P ab T0"""
    r=random.Random(seed);V_=[Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(.6,1))).normalized()*r.uniform(.5,1.3)*r0 for _ in range(n)];o=ob(bpy.data.meshes.new('fk'))
    def h(f):
        t=f/24-T0;g=G()
        if 0<=t<D0:
            k=t/D0
            for v in V_:p=Vector(P)+v*(1-math.exp(-4*k))*1.5-Vector((0,0,g0*t*t*.5));g.ell(p,s0*(1-k)+.002,'glow',col,6)
        else:g.ell((0,0,-60),.01,'glow',col,5)
        old=o.data;o.data=g.mesh('fk');bpy.data.meshes.remove(old)
    return h
def bizepsarme(J,sk):
    for s,nm in((-1,'L'),(1,'R')):g=G();g.ell((s*.035,0,-.06),(.10,.10,.115),'skin',sk,16);g.ell((s*.045,-.015,-.18),(.075,.085,.10),'skin',sk,16);g.ell((s*.052,-.03,-.33),(.06,.062,.10),'skin',sk,14);ob(g.mesh('biz'),None,J['arm'+nm])
    g=G();[g.ell((s*.085,-.10,.98),(.10,.085,.085),'cloth','#222',16) for s in ()];
def jubel(J,f,t,pos,ang,ph=0.,hoch=.22,sp=4.4,arme=2,s=1.,m=None,neig=0.):
    j=abs(math.sin(t*sp+ph))*hoch;key(J['root'],f,T(pos[0],pos[1],pos[2]+j,0,0,ang,s));a=2.65+.28*math.sin(t*9+ph)
    key(J['armL'],f,T(-.185,0,1.05,-a if arme else -.4,-.30));key(J['armR'],f,T(.185,0,1.05,-a if arme>1 else -.5,.30));u=min(1,j/.1) if hoch>0 else 0
    key(J['legL'],f,T(-.09,0,.62,.45*u,.06));key(J['legR'],f,T(.09,0,.62,-.25*u,-.06));key(J['head'],f,T(0,0,1.2,-.10+.05*math.sin(t*4+ph)+neig,.09*math.sin(t*3+ph),.1*math.sin(t*2+ph)));key(J['body'],f,T(0,0,0,.0,.05*math.sin(t*4+ph),0))
    if m:key(m,f,T(0,0,0) if 0 else Matrix.Translation((0,-.213,.118))@T(s=(1,1,.75+.3*abs(math.sin(t*7+ph))))@Matrix.Translation((0,.213,-.118)))
