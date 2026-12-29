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
