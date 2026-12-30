# Story „Vermissten-Brett + heute Nacht“ (29.12.): s1 Brett mit deinem Steckbrief, s2 Steg: links Sternschnuppen, rechts Regen
exec(open(HIER+'/vorspann8.py').read())
if SHOT=='s1':
    nacht(.62);insel();meer(.6);platz();YB=-21.;R_=_e(T(0,YB,1.));g=G();rr=random.Random(3)
    for s in(-1,1):g.tube([(s*2.62,.05,-.1),(s*2.62,.05,4.55)],[.13,.115],'wood','#6f4322',16);g.ell((s*2.62,.05,4.58),(.16,.16,.11),'gold','#ffc64a',18);[g.ell((s*2.62+rr.uniform(-.3,.3),rr.uniform(-.25,.2),.04),(.13,.12,.09),'stone','#b9ad98',12) for _ in range(6)]
    for q in range(6):g.box((rr.uniform(-.03,.03),0,.98+q*.565),(5.62,.11,.545),'wood',['#8a552b','#7d4b25','#8f5a2f','#784722','#87532a','#80502a'][q],.03);[g.ell((s*2.55,-.06,.98+q*.565),(.035,.02,.035),'gold','#c9ced4',10) for s in(-1,1)]
    g.box((0,.05,2.4),(5.5,.04,3.3),'wood','#4a2a14',.01);g.box((0,-.05,4.46),(5.9,.20,.92),'wood','#b97a3e',.07);g.box((0,-.13,4.46),(5.6,.10,.70),'wood','#7d4a22',.05)
    for s in(-1,1):
        st=[]
        for q in range(10):a=math.pi/2+q*math.pi/5;r_=.23 if q%2==0 else .10;st.append((s*2.44+r_*math.cos(a),-.21,4.46+r_*math.sin(a)))
        g.add(st+[(x,-.17,z) for x,_,z in st],[tuple(range(10))]+[(q,(q+1)%10,(q+1)%10+10,q+10) for q in range(10)],'shell','#ff3b4e',False)
    ob(g.mesh('brett'),None,R_)
    rr=random.Random(5)
    def blatt9(nm,p,w,s=1.):
        e=_e(T(p[0],p[1],p[2],-.02,w,0,s),R_);ob(bildflaeche(PROJ+f'/assets/brett/story_{nm}.png',.98,1.503,.30 if nm=='du' else .16),T(0,-.012,0),e);g=G();g.box((0,0,0),(.98,.016,1.503),'cloth','#e6c88e',.004);g.ell((0,-.03,.69),(.035,.025,.035),'shell','#e3263a',14);ob(g.mesh('blatt9'),None,e)
    for z_ in(0,1):
        for k in(0,1,3,4):blatt9('ab'[(k+z_)%2],(-2.12+1.06*k,-.085,3.27-1.60*z_),(-1)**(k+z_)*rr.uniform(.02,.06))
    blatt9('du',(0,-.30,2.52),.035,1.62)
    [ob(lantern(),T(s*3.35,YB-.5,1.,s=.95)) for s in(-1,1)]
    licht((-2.4,YB-3.6,4.6),300,(1.,.86,.66),.7);licht((2.6,YB-3.2,3.8),210,(1.,.84,.70),.7);licht((0,YB-3.4,2.9),95,(1.,.93,.80),.4);licht((0,YB-6.5,3.2),130,(.55,.66,1.),1.)
    J=cappy(dicht=1.5);cap(J,2,.4,(-1.50,YB-3.5,1.),.40,1.42,.85,(-.12,.04,.12),blinz=False,braue=1.,ohr=1.6,blick=(.25,.1))
    fahrt(lambda u:((.05,YB-7.7,2.05),(0,YB,3.12)),29)
if SHOT=='s2':
    lib.NIGHT[0]=1.;himmel(hx('#050a34'),hx('#152a86'),hx('#8a45b8'),.5,-2.5,(.70,.78,1.),1.05,stren=.55,glow=(.5,.4,.8),cl=(.30,.30,.62),cl2=(.08,.10,.30),clouds=.60,stars=5.,ge=.0);EXPO=.16
    insel(paths=False);meer(.75);YC=-137.6;ZP=1.72;ob(pier(14,2.3),T(0,-126,.35,0,0,-math.pi/2))
    J=cappy(dicht=1.5);cap(J,2,.4,(-.15,YC-.15,ZP),0.,1.18,.95,(-.30,.0,.0),blinz=False,braue=1.,ohr=1.8,blick=(.15,.3))
    P0=Vector((.80,YC-.75,ZP+.12));AN=_e(T(*P0,-.42,0,.28,1.));angel(AN,2.3);bpy.context.view_layer.update();SP=AN.matrix_world@Vector((0,-2.3,.92))
    g=G();g.lathe([(.11,0),(.11,.22),(.075,.24),(.075,0)],'wood','#5a3418',18);ob(g.mesh('halter'),T(P0.x-.02,P0.y,ZP))
    # flauschige Regenwolke rechts
    rr=random.Random(4);g=G()
    for x,z,r_ in((-1.05,0,.52),(-.45,.30,.66),(.30,.38,.74),(.98,.08,.56),(0,-.05,.60),(-.7,-.12,.42),(.65,-.14,.44)):
        g.ell((x,0,z),(r_*.93,)*3,'snowm','#c9d3f6',32)
        for q in range(70):
            u=rr.uniform(-1,1);a=rr.random()*math.tau;c=math.sqrt(1-u*u);k=r_*rr.uniform(.13,.24);g.ell((x+r_*.86*c*math.cos(a),r_*.86*c*math.sin(a),z+r_*.86*u),(k,)*3,'snowm','#dbe2fb' if u>-.2 else '#9aa8e2',16)
    CX,CZ=1.95,4.52;ob(g.mesh('wolke'),T(CX,YC+.3,CZ,s=.98));g=G()
    for q in range(420):
        x,y,z=CX+rr.uniform(-1.35,1.35),YC+.3+rr.uniform(-1.3,.8),rr.uniform(.45,4.5);l=rr.uniform(.22,.42);g.tube([(x-.05*l*3,y,z),(x,y,z+l)],[.0052,.0022],'glow','#fff',6)
    ob(nurmat(g.mesh('regen'),neon('#a9dcff',1.0)))
    F=ob(fisch('#6a3cff','#ffd84a'),None) if 0 else edelfisch('kosmos');FP=Vector((2.18,YC-1.5,2.48));FM=T(*FP,-.62,0,-1.12,.66);edel(F,2,.4,FM,13.,.55)
    MP=FM@Vector((0,-1.30,.02));g=G();g.tube([SP.lerp(MP,k/12)-Vector((0,0,.10*4*k/12*(1-k/12))) for k in range(13)],.006,'glow','#fff',6);ob(nurmat(g.mesh('schnur'),neon('#e6f6ff',1.2)));print('SPITZE',SP,MP)
    tropfen((2.25,YC-1.5,.45),.02,90,6.5,3,.036,(.05,-.05,1.));licht((1.7,YC-3.4,3.3),170,(1.,.84,.60),.4)
    licht((-1.9,YC-3.6,4.2),240,(1.,.88,.70),.7);licht((2.6,YC-1.2,3.6),90,(.6,.74,1.),.8);licht((CX,YC-2.6,CZ+1.2),120,(.80,.86,1.),.8);licht((-.2,YC+2.2,4.2),150,(.7,.8,1.),.6)
    fahrt(lambda u:((.35,YC-6.1,2.45),(.45,YC,3.02)),27)
# ---- Story „Wunsch-Laternen“ (29.12.): Laternen-Bogen am Nordstrand, Cappy lässt ihren Wunsch steigen
def papier():
    def f(m,n,b,o,P):
        c=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];n.set(b,'Base Color',c);n.set(b,'Roughness',.8);n.set(b,'Emission Color',c);n.set(b,'Emission Strength',.78)
    return eigen('papier9',f)
def laterne(c,s=1.):   # Papierlaterne wie im Spiel: unten schmal und hell, oben bauchig
    PR=[(.60,-1.18),(.70,-.95),(.84,-.60),(.96,-.20),(1.04,.20),(1.05,.55),(.98,.88),(.78,1.14),(.45,1.32),(.02,1.40)];m=64;g=G();PR=[tuple(.5*(2*b[k]+(c_[k]-a[k])*t+(2*a[k]-5*b[k]+4*c_[k]-d[k])*t*t+(3*b[k]-a[k]-3*c_[k]+d[k])*t**3) for k in(0,1)) for a,b,c_,d in((PR[max(0,i-1)],PR[i],PR[i+1],PR[min(len(PR)-1,i+2)]) for i in range(len(PR)-1)) for t in(0,.25,.5,.75)]+[PR[-1]];vs=[];co=[];F=[];K=[C('#ffe9a0'),C('#ffc860'),C(c),C(c)]
    for q,(r,z) in enumerate(PR):
        u=q/(len(PR)-1)*3;a=min(2,int(u));w=u-a
        for j in range(m):
            t=j/m*math.tau;k=1-.045*(math.cos(t*8)>.86);R=r*(1-.025*math.cos(t*8));vs.append((R*math.cos(t),R*math.sin(t),z));x=lerp(K[a],K[a+1],w);co.append(tuple(min(1,e*k*(1 if q<32 else .90)) for e in x))
    for q in range(len(PR)-1):
        for j in range(m):i=(j+1)%m;F.append((q*m+j,q*m+i,(q+1)*m+i,(q+1)*m+j))
    g.add(vs,F,'cloth',co);e=_e();ob(nurmat(g.mesh('papier'),papier()),None,e);g=G();g.tube([(.61*math.cos(a),.61*math.sin(a),-1.19) for a in(k/40*math.tau for k in range(40))],.045,'wood','#8a4a1c',10,closed=True);[g.tube([(.6*math.cos(a),.6*math.sin(a),-1.19),(0,0,-1.19)],.02,'wood','#8a4a1c',6) for a in(0,math.pi/2,math.pi,-math.pi/2)]
    ob(g.mesh('ring'),None,e);g=G();g.ell((0,0,-1.0),(.17,.17,.26),'glow','#fff',16);ob(nurmat(g.mesh('flamme'),neon('#ffe08a',9.)),None,e);return e
def partyhut(J):
    H=ob(None,T(.02,.03,.27,-.12,.10),J['head']) if 0 else _e(T(.02,.03,.27,-.12,.10),J['head']);g=G();n=40;vs=[];co=[];F=[];FA=[C('#ff3f8f'),C('#ffd23f'),C('#3fc8ff'),C('#8a5cff')]
    for q in range(25):
        u=q/24
        for j in range(n):a=j/n*math.tau;rr_=.185*(1-u)+.004;vs.append((rr_*math.cos(a),rr_*math.sin(a),.46*u));co.append(FA[int((u*5+j/n*2)%2*2)%4])
    for q in range(24):
        for j in range(n):i=(j+1)%n;F.append((q*n+j,q*n+i,(q+1)*n+i,(q+1)*n+j))
    g.add(vs,F,'shell',co);g.tube([(.187*math.cos(a),.187*math.sin(a),.005) for a in(k/40*math.tau for k in range(40))],.018,'gold','#ffd77a',8,closed=True);r2=random.Random(3)
    for q in range(60):u=r2.uniform(-1,1);a=r2.random()*math.tau;c=math.sqrt(1-u*u);g.tube([(0,0,.47),(.085*c*math.cos(a),.085*c*math.sin(a),.47+.085*u)],[.012,.006],'cloth','#fff2a8',5)
    ob(g.mesh('hut'),None,H)
if SHOT=='s3':
    lib.NIGHT[0]=1.;himmel(hx('#060a38'),hx('#1b2f94'),hx('#c25aa8'),.5,-2.5,(.70,.78,1.),.6,stren=.60,glow=(.5,.35,.7),cl=(.55,.38,.70),cl2=(.10,.12,.34),clouds=.60,stars=3.4,ge=.0);EXPO=.18
    insel(paths=False);meer(.7,wave=.6);CY=-125.4;Z=lambda x,y:hoehe(x,y);GZ=Z(0,CY);PI_=math.pi;LF=['#ff9a1f','#ff4f3a','#ff4f9a','#ffc21f','#8a5cff','#2fb4ff']
    # Bogen aus Treibholz (Blick +Y zur Kamera)
    YB=CY-2.0;B=_e(T(0,YB,Z(0,YB)-.05,0,0,PI_));g=G();holz=lambda P,r0,c:g.tube(P,r0,'wood',c,18)
    qb=lambda a,b,c,n=14:[tuple((1-u)**2*a[k]+2*u*(1-u)*b[k]+u*u*c[k] for k in range(3)) for u in(i/n for i in range(n+1))]
    for s in(-1,1):
        holz(qb((s*2.35,0,-.3),(s*2.62,.05,2.),(s*2.28,0,4.15)),[.20-.05*k/14 for k in range(15)],'#a9794a')
        for z in(3.72,3.82,3.92):g.tube([(s*2.31+.21*math.cos(a),.21*math.sin(a),z+.03*math.cos(a)) for a in(k/20*math.tau for k in range(20))],.035,'cloth','#e9d3a0',8,closed=True)
        for k in range(9):a=k/9*math.tau;g.ell((s*2.4+.38*math.cos(a),.34*math.sin(a),.06),(.14,.12,.10),'shell' if k%3==0 else 'stone',['#ff9fb0','#cfc6b6','#e5ddcd','#ffd0a0'][k%4],14)
    top=lambda x:3.86+.62*(1-(x/2.95)**2);holz([(x/10,.0,top(x/10)) for x in range(-29,30,2)],[.17]*30,'#b58650')
    ob(g.mesh('bogen'),None,B);g=G()
    for k in range(27):x=-2.6+k*.2;g.ell((x,-.2,top(x)-.20-.10*abs(math.sin(k*.78))),(.045,.045,.055),'glow','#fff',12)
    ob(nurmat(g.mesh('kette'),neon('#ffd98a',5.)),None,B);g=G()
    for x,l,k,i in((-1.82,.62,.36,0),(1.82,.62,.36,2)):
        g.tube([(x,0,top(x)),(x,0,top(x)-l)],.014,'wood','#5a3a1c',6);e=laterne(LF[i]);e.parent=B;e.matrix_basis=T(x,0,top(x)-l-1.40*k,0,0,0,k)
    for x in(-1.0,1.0):g.tube([(x,0,top(x)),(x,0,4.05)],.018,'wood','#5a3a1c',6)
    g.box((0,0,3.47),(2.62,.14,1.20),'gold','#ffc64a',.10);g.box((0,-.03,3.47),(2.48,.14,1.06),'shell','#1b2466',.09);ob(g.mesh('schild'),None,B)
    for s_,z in(('WUNSCH-',3.71),('LATERNEN',3.25)):ob(nurmat(text(s_,FT,.46,.018,2.25,'#ffe9a8',None,.003),neon('#ffe9a8',1.4)),T(0,-.125,z,PI_/2),B)
    # Cappy schaut ihrer Laterne nach
    K=cappy(dicht=1.6,blatt=False);partyhut(K);cap(K,2,.4,(-.25,CY+2,Z(0,CY+2)),PI_+.10,1.30,.85,(-.34,.05,-.42),blinz=False,braue=.95,ohr=1.7,blick=(-.30,.35))
    e=laterne(LF[0]);e.matrix_basis=T(1.25,CY+2.3,GZ+1.95,.05,.10,0,.42);licht((1.25,CY+2.8,GZ+1.6),70,(1.,.74,.38),.4)
    rr=random.Random(11);P=[(-3.9,-131,5.6,.62,2),(3.9,-131.5,6.3,.62,4),(-4.6,-134,3.5,.55,0),(4.9,-134.5,3.9,.55,5),(-3.4,-136,8.1,.66,5),(2.9,-137,8.6,.66,1),(-6.3,-139,6.0,.75,4),(6.6,-140,7.2,.75,2),(-.6,-141,9.6,.75,3)]
    for q in range(34):
        d=rr.uniform(18,75);yy=-131-d;x=rr.uniform(-1,1)*(d+13)*.31;P.append((x,yy,1.9+(d+13)*rr.uniform(-.01,.27),rr.uniform(.65,.95),q%6))
    for x,y,z,s,i in P:e=laterne(LF[i]);e.matrix_basis=T(x,y,GZ+max(1.6,z-GZ),rr.uniform(-.08,.08),rr.uniform(-.10,.10),0,s)
    for x,y in((-4.6,-134),(4.9,-134.5),(0,-137),(-8,-142),(8,-142)):licht((x,y,1.5),240,(1.,.62,.26),.5)
    PA=[palm(8,k) for k in(1,2)]
    for k,(x,y,r,s) in enumerate(((-5.3,-128.2,.16,.60),(5.4,-128.6,-.16,.58))):ob(PA[k],T(x,y,Z(x,y)-.1,0,r,k*2.3,s))
    for q,(x,yy) in enumerate(((-2.2,CY+1.2),(2.1,CY+1.4),(-1.3,CY+2.3),(1.4,CY+2.5))):ob(strandkram()[q%5],T(x,yy,Z(x,yy),0,0,q*1.7,1.3))
    licht((-2.4,CY+6.6,GZ+3.0),300,(.80,.82,1.),1.2);licht((2.6,CY+6.2,GZ+2.4),300,(1.,.80,.56),1.);licht((0,YB+.9,GZ+3.9),170,(1.,.74,.42),.6);licht((0,YB-2.5,GZ+3.),160,(.9,.6,.9),.8)
    fahrt(lambda u:((0,CY+12.9,GZ+1.9),(0,CY,GZ+1.22)),26)
