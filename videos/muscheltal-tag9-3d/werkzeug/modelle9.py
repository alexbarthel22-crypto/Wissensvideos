"""Neue Modelle für Tag 9: Straße mit schaltbaren Hütten, Türen, Festdeko, Schriftzüge"""
import kokos3d as K3
def gelaende(nacht=False,huetten=True):
    IN=insel(paths=False);meer();kk=[K3.kokoshuette(k) for k in(1,2,3)] if huetten else []
    for q,(x,y,a) in enumerate(((-9.5,20.5,.3),(-3.2,22.5,.1),(3.4,22.5,-.1),(9.8,20.5,-.3),(-15.5,16,.6),(15.8,16,-.6),(-7,29,.1),(0,30,0),(7,29,-.1))):
        if kk:ob(kk[q%3],T(x,TYM+y,1.,0,0,a,1.05))
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4)
    for q in range(420):
        x,y=rr.uniform(-15,15),rr.uniform(-17,20)
        if abs(x)<9.4 and y<16.2:continue
        ob(TT[q%3],T(x,TYM+y,.985,0,0,q,rr.uniform(.8,1.15)))
    return IN
def mond(P,r,k=5.):
    g=G();g.ell((0,0,0),(r,r,r),'glow','#fff',64)
    def fm(m,n_,b,o,Po):q=n_.ss(n_.noise(Po,1.3/r*2.2,5),.38,.62);e=n_.n('ShaderNodeEmission',i={'Color':n_.mix(q,(.60,.68,.86),(1.,.97,.86)),'Strength':k}).outputs[0];n_.L.new(e,o.inputs[0])
    o=ob(nurmat(g.mesh('mond'),eigen('mond8',fm)),T(*P));o.visible_shadow=False;return o
def grund(x,y,ohne=()):   # wahre Bodenhöhe per Strahl von oben
    for o in ohne:o.hide_viewport=True
    bpy.context.view_layer.update();ok,p,*_=sc.ray_cast(bpy.context.evaluated_depsgraph_get(),Vector((x,y,2.0)),Vector((0,0,-1)))
    for o in ohne:o.hide_viewport=False
    print('GRUND',round(x,2),round(y-TYM,2),ok,round(p.z,3),flush=True);return p.z
def _schalt(nm,farbe=None,st=6.,aus=(.02,.03,.05)):   # Leuchtmaterial, Helligkeit = Objektfarbe r
    def f(m,n,b,o,P):
        w=n.n('ShaderNodeSeparateColor',i={0:n.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0];c=(*farbe,1) if farbe else n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0]
        n.set(b,'Emission Color',c);n.set(b,'Emission Strength',n.math('MULTIPLY',w,st));n.set(b,'Base Color',aus if farbe else n.mix(.75,c,aus));n.set(b,'Roughness',.10 if farbe else .3)
    return eigen(nm,f)
def schalte(o,KF):   # [(t,k)] harte Wechsel
    for t,k in KF:o.color=(k,0,0,1);o.keyframe_insert('color',frame=t*FPS)
def _slot(me,alt,neu):
    for q,m in enumerate(me.materials):
        if m and m.name.startswith(alt):me.materials[q]=neu
_hm={}
def _hueten():
    """(Wand, Dach, Türblatt, Lichterkette) für Stroh spitz, Stroh rund, Kokos – Tür offen, Fenster und Ketten schaltbar"""
    if _hm:return _hm
    win=_schalt('win9',(1.,.56,.20),4.2);ket=_schalt('kette9',None,7.)
    src=inspect.getsource(F3.hut).replace("V('#3f9b62',.1)","'#6b4322'").replace("'#2f7549'","'#3a2412'")
    k=src.index("    # Lichterkette");e=src.index("    return (g0.mesh");src=src[:k]+src[e:]
    k=src.index("    for q in range(5):g.box(((q-2)*.19,-1.86,.95)");e=src.index("    for sg in(-1,1):g.tube([(sg*.56,-1.9,.1)");src=src[:k]+src[e:]
    k=src.index("    for k in range(18):");e=src.index("    for sg in(-1,1):\n        g.tube([(sg*1.15,-2.55,0)");src=src[:k]+src[e:]
    src=src.replace("g.lathe([(1.68,.1),(1.68,1.95)],'win','#ffffff',28,sm=True)","innen(g)").replace("def hut(","def hut9(")
    def innen(g):
        for j in range(56):
            a0,a1=[(j+z)/56*math.tau-math.pi/2 for z in(0,1)];am=(j+.5)/56*math.tau;d=abs(((am+math.pi)%math.tau)-math.pi)
            if d<.34:continue
            g.add([(1.68*math.cos(a),1.68*math.sin(a),z) for z in(.1,1.95) for a in(a0,a1)],[(0,1,3,2)],'win' if abs(d-.95)<.24 else 'matte','#ffffff' if abs(d-.95)<.24 else '#b98652',False)
        g.lathe([(.001,.19),(1.7,.19)],'wood','#a87442',32);g.lathe([(.001,.20),(.75,.20),(.78,.205)],'cloth','#d9695a',32);g.box((.0,1.25,.62),(1.25,.55,.12),'wood','#8a5a2c',.02);[g.box((sg*.5,1.25,.38),(.1,.45,.4),'wood','#7a4c26',.02) for sg in(-1,1)];g.box((0,1.1,.74),(1.05,.7,.12),'cloth','#fff3dc',.03);g.box((0,1.60,1.35),(.62,.04,.42),'matte','#fff3dc',.02)
    ns=dict(F3.__dict__);ns['innen']=innen;ns['deko']=lambda g,s:None;exec(src,ns);cs=['#ffd84a','#7fd4ff','#ff8ad0','#8affa0','#ffb05a']
    def tuer_(w,h,c='#6b4322',c2='#3a2412'):
        g=G();[g.box((.5*w/5+u*w/5,0,h/2+.1),(w/5-.008,.08,h),'wood',V(c,.1),.02) for u in range(5)];[g.box((w/2,-.055,z),(w*.96,.045,.10),'wood',c2,.015) for z in(.42,h-.18)];g.ell((w*.88,-.10,.90),.05,'gold','#ffcf5a',12);g.ell((w*.88,.08,.90),.05,'gold','#ffcf5a',12);return g.mesh('blatt9')
    def kette_(r,z,bo=9):
        g=G();P=[(r*math.cos(q/120*math.tau),r*math.sin(q/120*math.tau),z-.13*abs(math.sin(q/120*math.pi*bo))) for q in range(120)];g.tube(P,.014,'leaf','#2c5f34',5,closed=True);a=g.mesh('kabel9');g=G();[g.ell((P[q][0]*1.01,P[q][1]*1.01,P[q][2]-.07),(.062,.062,.080),'glow',cs[q//4%5],10) for q in range(0,120,4)];return a,nurmat(g.mesh('birnen9'),ket)
    for k,dome,seed in(('spitz',False,1),('rund',True,2)):
        w,d=ns['hut9'](dome,seed,True);_slot(w,'win',win);g=G();z0=4.1 if not dome else 4.0   # Strohkrone obendrauf
        [g.tube([(.10*math.cos(a),.10*math.sin(a),z0),(.20*math.cos(a),.20*math.sin(a),z0+.30),(.30*math.cos(a),.30*math.sin(a),z0+.52)],[.05,.05,.012],'straw','#d9ab52',7) for a in(q/9*math.tau for q in range(9))];g.tube([(.15*math.cos(a),.15*math.sin(a),z0+.14) for a in(q/20*math.tau for q in range(20))],.04,'straw','#a87a30',7,closed=True)
        _hm[k]=dict(w=w,d=d,kr=g.mesh('kr9'),t=tuer_(.96,1.55),ta=(-.48,-1.80),ke=kette_(2.92,1.72),tuerlicht=(0,-1.0,1.2))
    s=inspect.getsource(kokoshuette).replace("def kokoshuette(","def koko9(");s=s.replace("for r,yo,mt,c in((.66,-.05,'shell','#fff4e2'),(.50,-.12,'wood','#3f9b62')):","for r,yo,mt,c in():").replace("    g.ell((.34,y0(.34,.85)-.17,.85),.05,'gold','#ffcf5a',10)\n","")
    def vorbau(g):   # tiefer weißer Türbogen, Schwelle, dahinter ein echtes rundes Kokos-Zimmer
        yv,yh=-2.52,-1.05;B=lambda r,n=24:[(-r,.05)]+[(-r*math.cos(math.pi*q/n),1.12+r*math.sin(math.pi*q/n)) for q in range(n+1)]+[(r,.05)];A,I=B(.70),B(.52);k=len(A)
        g.add([(x,yv+.05,z) for x,z in A]+[(x,yv+.05,z) for x,z in I]+[(x,yh-.5,z) for x,z in A]+[(x,yh,z) for x,z in I],[f for q in range(k-1) for f in((q,q+1,k+q+1,k+q),(q,2*k+q,2*k+q+1,q+1),(k+q,k+q+1,3*k+q+1,3*k+q))],'shell','#fff4e2',False)
        for r_,w_ in((.695,.055),(.535,.045)):g.tube([(x,yv+.03,z) for x,z in B(r_)],w_,'shell','#fffaf0',10)
        g.tube([(x,yv-.005,z) for x,z in B(.615)],.028,'wood','#a87442',8)
        g.box((0,-2.62,.075),(1.42,.50,.13),'wood','#b98552',.03);g.box((0,-1.80,.105),(1.02,1.5,.06),'wood','#a87442',.01)
    def zimmer(g,fl,f_=.90):
        N_,M_=168,64;zs=[.12+2.75*q/M_ for q in range(M_+1)];vs=[];F=[]
        for z in zs:r=fl(z)*f_;vs+=[(r*math.cos(a/N_*math.tau),r*math.sin(a/N_*math.tau),z) for a in range(N_)]
        co=[(C('#8a5a2c') if z<.72 else C('#c98f4e') if z<.78 else C('#ffe9c6')) for z in zs for _ in range(N_)]
        for q in range(M_):
            for a in range(N_):
                b=(a+1)%N_;x=fl(zs[q])*f_*math.cos((a+.5)/N_*math.tau);y=math.sin((a+.5)/N_*math.tau)
                if y<0 and loch(x,(zs[q]+zs[q+1])/2,.55):continue
                F.append((q*N_+a,(q+1)*N_+a,(q+1)*N_+b,q*N_+b))
        g.add(vs,F,'matte',co);g.lathe([(.001,.14),(1.42,.14)],'wood','#a5713e',48);g.lathe([(.001,.150),(.60,.150),(.62,.16),(.74,.155)],'cloth','#e2607a',40,c=(0,-.35,0));g.lathe([(.001,.158),(.34,.158)],'cloth','#fff1da',32,c=(0,-.35,0))
        for q in range(9):x=-1.2+q*.3;g.box((x,-.2,.143),(.012,2.2,.006),'wood','#6b4322',.002)
        # Bett (ordentlich gemacht, leer), Nachttisch mit Lampe, Bild, Regal, Hängelampe
        g.box((.24,1.02,.36),(1.34,.70,.20),'wood','#8a5a2c',.04);g.box((.92,1.02,.62),(.09,.74,.74),'wood','#7a4c26',.04);[g.box((-.36+1.2*q,.72,.20),(.09,.09,.20),'wood','#6b4322',.02) for q in(0,1)];g.box((.18,1.00,.54),(1.22,.66,.18),'cloth','#fff8ea',.07);g.box((.0,.98,.58),(.84,.72,.18),'cloth','#35b6c9',.07);g.box((-.02,.615,.46),(.80,.03,.22),'cloth','#35b6c9',.014);g.ell((.66,1.0,.70),(.17,.26,.09),'cloth','#ffffff',22)
        g.lathe([(.001,.16),(.13,.16),(.03,.20),(.03,.52),(.20,.54),(.20,.58),(.001,.58)],'wood','#7a4c26',24,c=(-.72,.72,0));g.ell((-.72,.72,.66),(.07,.07,.09),'shell','#ff8fb3',18);[g.tube([(-.72,.72,.72),(-.72+.09*math.cos(u),.72+.05*math.sin(u*3),.90),(-.72+.17*math.cos(u),.72+.09*math.sin(u*3),.94)],[.010,.018,.004],'leaf','#4f9a3a',6) for u in(.2,.8,1.4,2.,2.7)]
        g.box((-.05,1.80,1.42),(.66,.05,.46),'wood','#8a5a2c',.02);g.box((-.05,1.77,1.42),(.55,.03,.35),'shell','#7fd4f2',.01);g.box((-.05,1.75,1.30),(.55,.02,.11),'shell','#f2d9a0',.005);g.ell((.08,1.745,1.47),(.05,.01,.05),'shell','#ffd23f',16)
        g.tube([(0,.05,2.8),(0,.05,1.78)],.010,'wood','#5a3a1c',6);g.lathe([(.05,1.80),(.12,1.74),(.24,1.56),(.235,1.55)],'cloth','#ffcf6a',28,c=(0,.05,0));g.ell((0,.05,1.58),(.085,.085,.085),'glow','#ffe2a0',18)
    loch=lambda x,z,r=.62:(abs(x)<r and z<1.12) or math.hypot(x,z-1.12)<r
    def schale(g,prof,fl):   # Kokosschale mit ausgeschnittener Türöffnung
        N_,q_=224,[];vs=[];F=[];zz=[p[1] for p in prof];zs=[zz[0]+(zz[-1]-zz[0])*(q/110) for q in range(111)]
        for z in zs:r=fl(z);vs+=[(r*math.cos(a/N_*math.tau),r*math.sin(a/N_*math.tau),z) for a in range(N_)]
        for q in range(110):
            for a in range(N_):
                b=(a+1)%N_;m=(a+.5)/N_*math.tau
                if math.sin(m)<0 and loch(fl(zs[q])*math.cos(m),(zs[q]+zs[q+1])/2):continue
                F.append((q*N_+a,q*N_+b,(q+1)*N_+b,(q+1)*N_+a))
        g.add(vs,F,'wood','#6b4023');zimmer(g,fl)
    s=s.replace("    g.lathe(prof,'wood',br,56)\n","    schale(g,prof,fl)\n")
    k=s.index("    for q in(-.25,0,.25):g.tube([(q,y0(q,.1)");e=s.index("    for sg in(-1,1):   # runde Fenster");s=s[:k]+'    vorbau(g)\n'+s[e:];k=s.index("    # Lichterkette rundum");e=s.index("    g0=g\n");s=s[:k]+s[e:];ns=dict(globals());ns['vorbau']=vorbau;import kokos3d as _k3;ns.update(_k3.__dict__);ns['vorbau']=vorbau;ns['schale']=schale;exec(s,ns);w,d=ns['koko9'](2,True)
    _slot(w,'win',win);g=G();bo=[(-.5,.05)]+[(-.5*math.cos(math.pi*q/18),1.12+.5*math.sin(math.pi*q/18)) for q in range(19)]+[(.5,.05)];m=len(bo);vs=[(x+.5,-.045,z) for x,z in bo]+[(x+.5,.045,z) for x,z in bo];g.add(vs,[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(q,q+m,(q+1)%m+m,(q+1)%m) for q in range(m)],'wood','#6b4322',False);[g.tube([(x,-.05,.08),(x,-.05,1.5 if abs(x-.5)<.2 else 1.38)],.010,'wood','#3a2412',5) for x in(.2,.4,.6,.8)];[g.box((.5,-.06,z),(.94,.04,.09),'wood','#3a2412',.012) for z in(.40,1.05)];g.ell((.86,-.10,.80),.05,'gold','#ffcf5a',12)
    _hm['koko']=dict(w=w,d=d,kr=None,t=g.mesh('kblatt9'),ta=(-.50,-2.56),ke=kette_(2.24,2.30,8),tuerlicht=(0,-.45,1.62));return _hm
def huette9(art,M,an=True):
    H=_hueten()[art];r=_e(M);w=ob(H['w'],None,r);d=ob(H['d'],None,r);H['kr'] and ob(H['kr'],None,r);ob(H['ke'][0],None,r);k=ob(H['ke'][1],None,r);t=_e(T(H['ta'][0],H['ta'][1],0),r);ob(H['t'],None,t);p=r.matrix_basis@Vector(H['tuerlicht']);l=licht(p,0,(1.,.70,.38),.25);[x.__setattr__('color',(1,0,0,1)) for x in(w,k)]
    lt=G();lt.box((0,0,.0),(.13,.13,.20),'win','#fff',.02);lm=lt.mesh('lat9');_slot(lm,'win',_schalt('win9'));ly=H['ta'][1]-.16 if art!='koko' else -2.44;lx=.80 if art!='koko' else .90;o=ob(lm,T(lx,ly,1.36),r);lt=G();[lt.box((0,0,z),(.17,.17,.03),'matte','#2a2018',.01) for z in(-.11,.11)];[lt.tube([(sx*.07,sy*.07,-.1),(sx*.07,sy*.07,.1)],.010,'matte','#2a2018',5) for sx in(-1,1) for sy in(-1,1)];lt.tube([(0,0,.12),(0,.06,.24),(0,.16,.24)],.012,'matte','#2a2018',6);ob(lt.mesh('lar9'),T(lx,ly,1.36),r)
    return dict(root=r,wand=w,dach=d,kette=k,tuer=t,ta=H['ta'],licht=l,lat=o,art=art)
def hlicht(H,KF,e=60):   # Fenster, Kette, Laterne und Innenlicht gemeinsam schalten
    [schalte(o,KF) for o in(H['wand'],H['kette'],H['lat'])]
    for t,k in KF:H['licht'].data.energy=e*k;H['licht'].data.keyframe_insert('energy',frame=t*FPS)
def htuer(H,i,w):key(H['tuer'],i,T(H['ta'][0],H['ta'][1],0,0,0,-w))
ART={'val3n14tina':'spitz','xaq.marinaa':'spitz','eva_lisches':'rund','n0t.antoniaa':'spitz','the0fficial.aylin':'spitz','charlie._.pink':'spitz','l1nus7785':'koko','vikaaaa_kopp':'koko','lionaaa013':'koko','besteperson29.04.2015':'koko'}
SY=[-101.,-96.4,-91.8,-87.2,-82.6]
def strasse(sterne_=True):
    """Dorfstraße zum Palast bei Nacht; links/rechts je fünf Hütten der Vermissten"""
    nacht(.62);insel();meer(.6);platz();dorf(keep=lambda x,y:-76<y<-40 and abs(x)<40 and abs(x)>3);mond((-15,-20,42),5.5,3.) if 0 else None;HH=[]
    for q,nm in enumerate(VERMISST):s=-1 if q%2==0 else 1;HH.append(huette9(ART[nm],T(s*4.15,SY[q//2],1.,0,0,s*-.80,.80)))
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4)
    for q in range(300):
        s=rr.choice((-1,1));x=s*rr.uniform(2.35,9);y=rr.uniform(-107,-78)
        if all(math.hypot(x-h['root'].location.x,y-h['root'].location.y)>1.9 for h in HH):ob(TT[q%3],T(x,y,.985,0,0,q,rr.uniform(.6,1.0)))
    PP=[palm(7,k) for k in(1,2,3)];[ob(PP[k%3],T(x,y,.97,0,0,k*1.7,.95)) for k,(x,y) in enumerate(((-7.6,-98),(7.8,-99),(-7.9,-90),(8.1,-89),(-8,-82),(7.8,-80)))];g=G()
    for q in range(26):
        for s in(-1,1):r_=rr.uniform(.09,.16);g.ell((s*(2.25+rr.uniform(-.06,.06)),-107+q*1.15+rr.uniform(-.2,.2),1.02),(r_*1.2,r_,r_*.75),'stone',V('#cbbfa8',.12),12)
    ob(g.mesh('rand'));return HH
def namenszug(name,g_=1.):   # leuchtender Name mit dunkler Platte, Mitte im Ursprung
    e=_e();t=text('@'+name,FI,.34*g_,.02,2.15*g_,'#fff',None,.003);w=max(v.co.x for v in t.vertices)-min(v.co.x for v in t.vertices);g=G();pille(g,(0,.05,0),w+.34*g_,.52*g_,'matte','#141a30',.07);ob(g.mesh('np'),None,e);g=G();h=.26*g_;P=[]
    for s in(1,-1):
        for i in range(13):a=(-90+i*15) if s>0 else (90+i*15);P.append((s*((w+.34*g_)/2-h)+h*math.cos(math.radians(a)),.0,h*math.sin(math.radians(a))))
    g.tube(P,.018*g_,'glow','#fff',6,closed=True);ob(nurmat(g.mesh('nr'),neon('#ffcf4a',5.)),None,e);ob(nurmat(t,neon('#fff6dc',1.5)),T(0,-.01,0,math.pi/2),e);return e
def plopp(o,i,t,t0,M,s=1.):   # Schild springt auf
    w=t-t0;k=0 if w<0 else min(1,w/.10)*(1+.35*math.exp(-w*9)*math.cos(w*26));key(o,i,M@T(s=s*k) if k>.01 else T(0,0,-70,s=.001))

exec(inspect.getsource(tanz).replace("def tanz(","def tanz9(").replace(",1.,hoch*luft",",J.get('gr',1.),hoch*luft")) if 0 else exec(open(HIER+'/buehne6.py').read().split("def tanz(")[1].join(["def tanz9(",""]).split("\ndef ich()")[0].replace(",1.,hoch*luft",",J.get('gr',1.),hoch*luft"))
def saal(party=True,an=None,band=True):
    """Palastsaal; geschmückt für das Fest. an = [(t,k)] Licht-Verlauf"""
    lib.NIGHT[0]=.8;himmel(hx('#050a2c'),hx('#17307c'),hx('#7a55c8'),.5,-2.5,(.62,.76,1.),.6,stren=.35,stars=3.);vor=set(bpy.data.objects);thronsaal()
    if party:
        for y,z in((-13.2,6.6),(-9.4,6.6),(-5.2,6.6)):lichterkette((-3.4,y,z+.5),(3.4,y,z+.4),.6,15)
        for q,y in enumerate((-12.4,-10.9)):   # Papiergirlanden
            g=G();a,b=Vector((-3.4,y,7.0)),Vector((3.4,y+.6,7.0));P=[a.lerp(b,k/40)-Vector((0,0,3.2*(k/40)*(1-k/40))) for k in range(41)]
            for k in range(40):
                c=('#ff5fa8','#ffd23f','#4dc8ff','#8a5cff')[(k//2+q)%4];p,r_=P[k],P[k+1];g.add([tuple(p+Vector((0,0,.0))),tuple(r_+Vector((0,0,.0))),tuple(r_+Vector((0,.05*(-1)**k,-.24))),tuple(p+Vector((0,.05*(-1)**(k+1),-.24)))],[(0,1,2,3)],'cloth',c,False)
            ob(g.mesh('gir9'))
        rr=random.Random(6)
        for s in(-1,1):   # Ballontrauben an den Säulen
            for y in(-10.7,-7.0,-3.3):
                g=G()
                for k in range(9):
                    a=k*2.4;p=(s*2.95+.30*math.cos(a)*(1-.03*k),y-.25+.30*math.sin(a),3.0+.20*k);g.ell(p,(.21,.21,.255),'shell',('#ff4f8b','#ffc62e','#36b6ff','#9a5bff','#ffffff')[k%5],22);g.tube([(p[0],p[1],p[2]-.25),(s*3.1,y-.1,2.6)],.006,'cloth','#ffffff',4)
                ob(g.mesh('ballons'))
        r=_e(T(0,-4.4,6.95) if band else T(0,40,-60));g=G();pille(g,(0,0,0),4.5,1.0,'gold','#ffc64a',.12);pille(g,(0,-.04,0),4.3,.80,'cloth','#b5123c',.12);ob(g.mesh('fb'),None,r);ob(text('PALAST-FEST',FT,.62,.03,3.9,'#fff2b8',None,.005),T(0,-.12,-.01,math.pi/2),r)
    L_=[o for o in set(bpy.data.objects)-vor if o.type=='LIGHT']
    if an:neon_dimm(an);licht_dimm(L_,an)
    return L_
STUFEN=[(-8.7,1.),(-7.6,2.05),(-6.5,3.12)]
REIHEN=[['val3n14tina','besteperson29.04.2015','lionaaa013'],['charlie._.pink','eva_lisches','xaq.marinaa'],['vikaaaa_kopp','l1nus7785','the0fficial.aylin','n0t.antoniaa']]
def gruppe():
    """alle zehn auf drei Stufen, gut lesbare Namen"""
    g=G()
    for y,z in STUFEN[1:]:g.box((0,y+1.6,(z+1.)/2),(6.2,4.3,z-1.+.02),'shell','#fff1da',.04);g.tube([(-3.1,y-.55,z-.01),(3.1,y-.55,z-.01)],.035,'gold','#ffc64a',8)
    ob(g.mesh('stufen'));O=[]
    for q,R_ in enumerate(REIHEN):
        m=len(R_)
        for k,nm in enumerate(R_):J=bewohner(nm);O.append((J,((k-(m-1)/2)*(1.22,1.36,1.20)[q],STUFEN[q][0],STUFEN[q][1]),q*3+k))
    return O

def bildflaeche(pfad,w,h,em=.35,uv=(0,0,1,1)):   # Bild als Fläche (steht, Blick -Y), Mitte im Ursprung
    me=bpy.data.meshes.new('bild9');me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);u=me.uv_layers.new(name='UVMap');a,b,c,d=uv
    for q,v in enumerate(((a,b),(c,b),(c,d),(a,d))):u.data[q].uv=v
    m,N_,b_,o=newmat('bild_'+os.path.basename(pfad));t=N_.n('ShaderNodeTexImage',i={'Vector':N_.n('ShaderNodeUVMap').outputs[0]});t.image=bpy.data.images.load(pfad);t.extension='EXTEND';N_.set(b_,'Base Color',t.outputs[0]);N_.set(b_,'Emission Color',t.outputs[0]);b_.inputs['Emission Strength'].default_value=em;b_.inputs['Roughness'].default_value=.8;me.materials.append(m);return me
def melone(r=.34,d=.13):   # Wassermelonen-Stück: Spitze oben, Schale unten
    g=G();W_=.62
    def ring(r0,r1,mt,c):
        vs=[];m=18
        for y in(-d/2,d/2):
            for rr_ in(r0,r1):vs+=[(rr_*math.sin(a),y,-rr_*math.cos(a)) for a in[-W_+2*W_*q/m for q in range(m+1)]]
        k=m+1;F=[]
        for q in range(m):F+=[(q,q+1,k+q+1,k+q),(2*k+q,3*k+q,3*k+q+1,2*k+q+1),(k+q,k+q+1,3*k+q+1,3*k+q),(q,2*k+q,2*k+q+1,q+1)]
        F+=[(0,k,3*k,2*k),(m,2*k+m,3*k+m,k+m)];g.add(vs,F,mt,c,False)
    ring(.004,r*.84,'shell','#ff3b4e');ring(r*.84,r*.90,'shell','#f4ffe0');ring(r*.90,r,'shell','#2f9a3a')
    for rr_,a in((.40,-.12),(.42,.20),(.62,-.36),(.62,.02),(.63,.38),(.76,-.18),(.76,.20)):
        for s_ in(-1,1):g.ell((rr_*r*math.sin(a),s_*d*.5,-rr_*r*math.cos(a)),(.013,.008,.022),'matte','#20120e',10)
    return g.mesh('melone')
