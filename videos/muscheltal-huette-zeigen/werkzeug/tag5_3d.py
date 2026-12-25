# Modelle für Tag 5: Einhorn, Horn im Dach, Meerkauf, Föhn & Flut, Coast & Cotton, Regalware, Schatzkarte
REGEN=['#ff5d8f','#ff9f43','#ffe04a','#4fd98a','#46b8ff','#a77bff']
def horn(L=1.,r=.2,par=None,M=None):
    """gedrehtes Einhorn-Horn entlang +Z, rosa-weiß geringelt"""
    g=G();n=64;m=40;vs=[];F=[];co=[]
    for i in range(n+1):
        u=i/n
        for j in range(m):
            a=j/m*math.tau;w=(a/math.tau+u*4.5)%1;rr=r*(1-u)**.92*(1+.10*math.cos(w*math.tau))+.002;vs.append((rr*math.cos(a),rr*math.sin(a),L*u));co.append(C('#ff6fae') if w<.5 else C('#fff0f6'))
    for i in range(n):
        for j in range(m):k=(j+1)%m;F.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
    g.add(vs,F,'shell',co);return ob(g.mesh('horn'),M,par)
def straehnen(g,W,L,n,seed=1,r=.02,fall=1.):
    """Mähne/Schweif: Strähnen von Wurzeln W (Punkt, Richtung), Regenbogenverlauf"""
    rr=random.Random(seed)
    for q in range(n):
        u=(q+rr.random())/n;x=u*(len(W)-1);k=min(len(W)-2,int(x));f=x-k;p=Vector(W[k][0]).lerp(Vector(W[k+1][0]),f);d=Vector(W[k][1]).lerp(Vector(W[k+1][1]),f);l=L*rr.uniform(.75,1.15);c=REGEN[int(u*6*.999+rr.uniform(-.35,.35))%6];s=rr.uniform(-1,1);P=[];ph=rr.random()*6
        for i in range(8):
            v=i/7;P.append(tuple(p+d*l*(v*.75)+Vector((s*.10*v+.035*math.sin(v*6+ph)*v,.05*s*v+.03*math.cos(v*5+ph)*v,-l*.70*v*v*fall))))
        g.tube(P,[r*.7,r*1.15,r*1.2,r*1.1,r,r*.8,r*.5,.002],'shell',V(c,.10),7)
def einhorn(par=None,mitHorn=True):
    """Pummeliges Trickfilm-Einhorn, Schulter ~1 m, Blick -Y. Gelenke root, body, head, maul, tail, l0..3"""
    root=_e(None,par);J={'root':root};b=_e(None,root);J['body']=b;ws='#fdf6fb'
    me=huelle([((0,.40,1.02),(.30,.33,.31)),((0,.05,.98),(.29,.40,.30)),((0,-.28,1.05),(.25,.26,.29)),((0,-.42,1.28),(.17,.18,.26)),((0,-.50,1.48),(.14,.15,.20))]+[((s*.15,y,.86),(.115,.13,.20)) for s in(-1,1) for y in(-.28,.44)],.018,9);P=pkt(me);nurmat(me,mat('skin'));c=np.tile(np.array(C(ws)),(len(P),1));t=np.clip((.86-P[:,2])/.25,0,1)[:,None];faerb(me,c*(1-t*.5)+np.array(C('#ffd9ea'))*t*.5);ob(me,None,b)
    h=_e(T(0,-.50,1.50),b);J['head']=h
    me=huelle([((0,-.10,.20),(.235,.25,.235)),((0,-.34,.08),(.165,.17,.140)),((0,-.02,.05),(.15,.16,.16))],.012,9);P=pkt(me);nurmat(me,mat('skin'));c=np.tile(np.array(C(ws)),(len(P),1));t=np.clip((-.30-P[:,1])/.10,0,1)[:,None];c=c*(1-t)+np.array(C('#ffb8d2'))*t
    for s in(-1,1):d=np.linalg.norm(P-np.array([s*.19,-.24,.10]),axis=1);w=np.clip(1-d/.07,0,1)[:,None]*.7;c=c*(1-w)+np.array(C('#ff8fb8'))*w
    faerb(me,c);ob(me,None,h);g=G()
    for s in(-1,1):
        g.ell((s*.055,-.500,.115),(.020,.012,.024),'eye','#c9527f',10);g.tube([(s*.13,.02,.38),(s*.17,.0,.50),(s*.18,-.01,.60)],[.060,.055,.008],'skin',ws,12);g.tube([(s*.135,-.03,.40),(s*.168,-.045,.50),(s*.178,-.035,.565)],[.030,.030,.005],'skin','#ffb8d2',10)
        g.ell((s*.120,-.285,.255),(.076,.060,.094),'eye','#ffffff',26);[g.tube([(s*(.12+.074*math.cos(a)),-.295-.03*math.sin(a),.255+.094*math.sin(a)) for a in(.15+k*.28 for k in range(10))],.009,'eye','#2a1636',6)]
        for k in range(3):a=.35+.38*k;p=Vector((s*(.12+.074*math.cos(a)),-.30,.255+.094*math.sin(a)));g.tube([tuple(p),tuple(p+Vector((s*.05*math.cos(a),-.02,.055*math.sin(a)+.015)))],[.008,.002],'eye','#2a1636',5)
    ob(g.mesh('ekopf'),None,h)
    for s,nm in((-1,'L'),(1,'R')):
        e=_e(T(s*.120,-.285,.255),h);J['iris'+nm]=(e,s);g=G();g.ell((s*.004,-.050,0),(.044,.018,.054),'eye','#7a3fd0',24);g.ell((s*.004,-.062,0),(.026,.010,.034),'eye','#0a0410',18);g.ell((s*.004+.016,-.071,.022),(.012,.005,.014),'glow','#ffffff',10);ob(g.mesh('iris'),None,e)
    m=_e(T(0,-.40,.015),h);J['maul']=m;g=G();g.ell((0,-.03,-.035),(.085,.060,.075),'eye','#5a0f24',22);g.ell((0,-.060,-.070),(.050,.035,.026),'skin','#ff6f91',14);g.box((0,-.077,.020),(.075,.022,.030),'shell','#ffffff',.008);ob(g.mesh('emaul'),None,m)
    g=G();straehnen(g,[((0,-.18,.42),(0,-.5,.5)),((0,-.02,.44),(.0,-.1,.7)),((0,.12,.34),(0,.5,.4)),((0,.16,.14),(0,.8,.1)),((0,.18,-.06),(0,.9,.0))],.42,150,3,.019);ob(g.mesh('maehne'),None,h)
    if mitHorn:J['horn']=horn(.62,.068,h,T(0,-.17,.40,.42))
    t=_e(T(0,.70,1.12),b);J['tail']=t;g=G();straehnen(g,[((-.03,0,0),(-.15,1,.35)),((.03,0,.02),(.15,1,.45))],.80,90,5,.021,1.25);ob(g.mesh('schweif'),None,t)
    for k,(x,y) in enumerate(((-.15,-.30),(.15,-.30),(-.15,.46),(.15,.46))):l=_e(T(x,y,.90),root);J['l%d'%k]=(l,x,y);q=G();q.tube([(0,0,.02),(0,.015,-.30),(0,0,-.70)],[.115,.088,.082],'skin',ws,20);q.lathe([(.001,-.90),(.100,-.90),(.104,-.86),(.086,-.72),(.001,-.70)],'gold','#ffc64a',26);ob(q.mesh('ebein'),None,l)
    return J
def ein(J,i,t,M,beine=(0,0,0,0),kopf=(0,0,0),maul=0.,blick=(0,0),schw=0.,neig=0.,gr=1.):
    key(J['root'],i,M);key(J['body'],i,T(0,0,0,neig));key(J['head'],i,T(0,-.50,1.50,*kopf));key(J['maul'],i,T(0,-.40,.015,0,0,0,(.5+.7*maul,1,max(.02,maul*1.25))));key(J['tail'],i,T(0,.70,1.12,schw,0,.35*math.sin(t*6)))
    for k in range(4):l,x,y=J['l%d'%k];key(l,i,T(x,y,.90,beine[k],0,0))
    for nm in 'LR':e,s=J['iris'+nm];key(e,i,T(s*.120+blick[0]*.03,-.285-.074*(1-gr)-.004,.255+blick[1]*.03,0,0,0,gr))
def regenbogen(pts,b=.09):
    g=G()
    for q,c in enumerate(REGEN):g.tube([tuple(Vector(p)+Vector(((q-2.5)*b*1.75,0,0))) for p in pts],[b*(.5+.5*min(1,k/3)) for k in range(len(pts))],'glow',c,10)
    return ob(g.mesh('rb'))
def halme(n=240,seed=2):
    rr=random.Random(seed);M_=[]
    for k in range(10):g=G();l=rr.uniform(.18,.5);g.tube([(0,0,-l/2),(.02,0,0),(0,.01,l/2)],[.012,.016,.006],'straw',V(rr.choice(STRAW),.2),5);M_.append(g.mesh('halm'))
    return [ob(M_[q%10]) for q in range(n)]
HD=Vector((-.86,-.22,.46)).normalized()
def hornhuette(x,y,z=1.,rz=0.,name=None,loch=False,par=None):
    """Strohhütte von buddiesmum91: rosa Horn wächst links schräg aus dem Dach (hier als Gelenk, damit es herausschießen kann)"""
    r=_e(T(x,y,z,0,0,rz),par);ob(hut(False,4),None,r);e=_e(T(),r);M=Matrix.Translation(Vector((-1.12,-.62,2.62)))@HD.to_track_quat('Z','Y').to_matrix().to_4x4();e.matrix_basis=M;h=horn(2.1,.40,e);g=G();rr=random.Random(5)
    for q in range(60):a=q/60*math.tau;l=rr.uniform(.18,.40);g.tube([(.36*math.cos(a),.36*math.sin(a),-.02),(.47*math.cos(a+.1),.47*math.sin(a+.1),l*.55),(.60*math.cos(a+.1),.60*math.sin(a+.1),l)],[.022,.022,.004],'straw',V(rr.choice(STRAW),.2),5)
    ob(g.mesh('kranz'),None,e)
    if loch:
        g=G();g.ell((0,-1.93,1.0),(.52,.055,.60),'matte','#160b06',40);ob(g.mesh('loch'),None,r);g=G()
        for q in range(22):a=q/22*math.tau;p=Vector((.50*math.cos(a),-1.98,1.0+.58*math.sin(a)));l=rr.uniform(.10,.26);g.tube([tuple(p*1.0),tuple(Vector((p.x*(1-l*.7),-2.03-.10*rr.random(),1.0+(p.z-1.0)*(1-l*.7))))],[.045,.004],'wood',rr.choice(('#3f9b62','#e0b67c','#5cb87c')),5)
        ob(g.mesh('splitter'),None,r)
    return r,e,M
def fliesen(x0,x1,y0,y1,z,c1,c2,d=.8):
    g=G();nx=int((x1-x0)/d);ny=int((y1-y0)/d)
    for a in range(nx):
        for b in range(ny):g.box((x0+(a+.5)*d,y0+(b+.5)*d,z-.05),(d*.975,d*.975,.10),'stone',V(c1 if (a+b)%2 else c2,.04),.015)
    return ob(g.mesh('fliesen'))
def geschaeft(M,name,FI,art):
    """Ladenfront nach -Y (Wand bei y=0, Breite 8,4)"""
    o=_e(M);g=G();w,h=8.4,3.7;K=dict(meer=('#dfe6ee','#1c63b0','#ffffff'),fris=('#c9a7f0','#7a3fc0','#ff8fc0'),mode=('#efe0cd','#b4583a','#fff3e4'))[art];wd,ak,a2=K
    for s in(-1,1):g.box((s*(w/2-1.55),.9,h/2),(3.1,1.8,h),'matte',wd,.03)
    g.box((0,.9,h-.55),(2.4,1.8,1.1),'matte',wd,.02);g.box((0,1.7,h/2),(2.4,.1,h),'matte','#ffe9c4',.01);rr=random.Random(7);[g.box((-1.0+q*.29,1.55,z+.16),(.22,.20,.32),'matte',rr.choice(('#ff4d6d','#ffd23f','#35b56a','#3fb5f0','#ff8c42','#a77bff')),.02) for q in range(8) for z in(.55,1.15,1.75)];[g.box((0,1.55,z-.03),(2.3,.30,.05),'wood','#d9ab6e',.01) for z in(.55,1.15,1.75)];g.ell((0,.9,2.92),(.34,.34,.05),'glow','#fff3d0',20);g.box((0,.9,h+.12),(w+.3,2.1,.26),'matte',ak,.05);g.box((0,-.02,.16),(w+.1,.16,.32),'stone',ak,.02)
    for s in(-1,1):   # Schaufenster
        x=s*2.75;g.box((x,-.035,1.50),(2.55,.12,1.75),'wood',ak,.03);g.box((x,-.085,1.50),(2.32,.06,1.52),'glow',{'meer':'#fff0cf','fris':'#ffe3f4','mode':'#fff1dc'}[art],.01)
    if art=='meer':
        rr=random.Random(4)
        for s in(-1,1):
            for z in(.86,1.34,1.80):
                g.box((s*2.75,-.17,z-.02),(2.3,.20,.035),'wood','#ffffff',.005)
                for q in range(13):c=rr.choice(['#ff4d6d','#ffd23f','#35b56a','#3fb5f0','#ff8c42','#a77bff']);x=s*2.75-1.05+q*.175;(g.lathe([(.055,0),(.06,.02),(.06,.20),(.03,.25),(.03,.29)],'shell',c,12,(x,-.18,z)) if rr.random()<.5 else g.box((x,-.18,z+.13),(.12,.11,.25),'matte',c,.01))
        for s,cs in((-1,('#ff7a2f','#7ac943','#ffd23f')),(1,('#e8344a','#ffb347','#8e5bd0'))):   # Obstkisten
            for k in range(3):
                x=s*(1.75+k*.78);g.box((x,-.85,.42),(.72,.60,.34),'wood',V('#c08a50',.08),.02);[g.box((x+u*.28,-.85+v*.22,.12),(.06,.06,.26),'wood','#8a5a2c',.01) for u in(-1,1) for v in(-1,1)]
                for q in range(22):g.ell((x+rr.uniform(-.28,.28),-.85+rr.uniform(-.22,.22),.62+rr.uniform(0,.10)),.088,'shell',V(cs[k],.12),12)
    if art=='fris':
        for s in(-1,1):   # Barbierstangen, Föhnhauben, Perückenköpfe
            x=s*1.32;n=40
            for k in range(3):g.tube([(x+.085*math.cos(q/n*9+k*2.09),-.22+.085*math.sin(q/n*9+k*2.09),.75+1.5*q/n) for q in range(n+1)],.040,'shell',('#ff4d6d','#ffffff','#4a7dff')[k],8)
            g.ell((x,-.22,2.36),.13,'gold','#ffd35a',18);g.ell((x,-.22,.68),.13,'gold','#ffd35a',18)
            for k,c in enumerate(('#ff6fae','#5a2f18','#ffd23f')):
                x=s*(2.0+k*.75);g.lathe([(.12,.0),(.05,.10),(.055,.22)],'shell','#ffffff',16,(x,-.20,.80));g.ell((x,-.20,1.16),(.13,.13,.17),'skin','#f3c9a8',20);g.ell((x,-.16,1.24),(.175,.155,.165),'cloth',c,20);[g.ell((x+u*.13,-.16,1.10),(.055,.08,.16),'cloth',c,12) for u in(-1,1)]
    if art=='mode':
        for s in(-1,1):
            for k,c in enumerate(('#ff5d8f','#ffcf3f','#3fb5a8')):x=s*(2.0+k*.75);g.lathe([(.05,.72),(.05,.80)],'gold','#ffd35a',12,(x,-.20,0));g.lathe([(.27,.85),(.25,.90),(.12,1.35),(.155,1.62),(.10,1.78),(.05,1.82)],'cloth',c,28,(x,-.20,0));g.ell((x,-.20,1.93),(.075,.075,.10),'shell','#f0dcc4',16)
    n=26;L=w+.2   # Markise
    for q in range(n):
        x=-L/2+(q+.5)*L/n;c=ak if q%2 else a2;g.add([(x-L/n/2,-.05,2.95),(x+L/n/2,-.05,2.95),(x+L/n/2,-1.05,2.50),(x-L/n/2,-1.05,2.50)],[(0,1,2,3)],'cloth',c,False);g.ell((x,-1.05,2.49),(L/n/2,.02,.15),'cloth',c,12)
    ob(g.mesh('laden'),None,o);T_=[]
    for s in(-1,1):   # Schiebetür
        e=_e(T(s*.55,-.02,0),o);q=G();q.box((0,0,1.22),(1.08,.05,2.36),'win','#cfefff',.01);[q.box((u*.52,0,1.22),(.06,.09,2.40),'shell',ak,.01) for u in(-1,1)];[q.box((0,0,z),(1.08,.09,.07),'shell',ak,.01) for z in(.05,2.40)];q.tube([(-s*.38,-.09,.95),(-s*.38,-.09,1.55)],.025,'gold','#ffd35a',10);ob(q.mesh('stuer'),None,e);T_.append(e)
    q=G();q.box((0,-.30,h+.02),(4.9,.22,1.02),'shell',ak if art!='mode' else '#fff6ea',.16);q.box((0,-.36,h+.02),(4.66,.14,.80),'shell',{'meer':'#2f86d8','fris':'#ff8fc0','mode':'#b4583a'}[art],.12);ob(q.mesh('schild'),None,o)
    ob(text(name,FI,.62,.03,3.5 if art=='meer' else 4.2,'#ffffff',bevel=.012),T(.42 if art=='meer' else 0,-.46,h+.02,math.pi/2),o)
    if art=='meer':q=G();q.ell((-1.82,-.46,h+.02),(.30,.06,.19),'shell','#8ff0ff',22);q.add([(-2.05,-.46,h+.02),(-2.32,-.46,h+.20),(-2.32,-.46,h-.16)],[(0,1,2)],'shell','#8ff0ff',False);q.ell((-1.66,-.53,h+.07),.036,'eye','#0b1a30',10);ob(q.mesh('fi'),None,o)
    return o,T_
def tueren(T_,i,k):
    for e,s in zip(T_,(-1,1)):key(e,i,T(s*(.55+.95*k),-.02+.10*0,0))
def wagen():
    """Einkaufswagen, Griff bei +Y"""
    o=_e();g=G();c='#c9d3de'
    for z,(a,b0,b1) in((.95,(.32,-.55,.42)),(.52,(.25,-.42,.36))):P=[(-a,b0,z),(a,b0,z),(a,b1,z),(-a,b1,z)];g.tube(P,.018,'gold',c,8,closed=True)
    for q in range(8):
        u=q/7
        for s in(-1,1):g.tube([(s*.32,-.55+.97*u,.95),(s*.25,-.42+.78*u,.52)],.009,'gold',c,6)
        x=(u-.5)*2;g.tube([(x*.32,-.55,.95),(x*.25,-.42,.52)],.009,'gold',c,6);g.tube([(x*.32,.42,.95),(x*.25,.36,.52)],.009,'gold',c,6);g.tube([(x*.25,-.42,.52),(x*.25,.36,.52)],.009,'gold',c,6)
    for s in(-1,1):g.tube([(s*.25,.36,.52),(s*.25,.40,.18),(s*.25,-.40,.15)],.018,'gold',c,8);g.tube([(s*.32,.42,.95),(s*.32,.60,1.06)],.016,'gold',c,8);[g.ell((s*.25,y,.075),(.035,.075,.075),'matte','#23262f',16) for y in(-.40,.40)]
    g.tube([(-.34,.60,1.06),(.34,.60,1.06)],.030,'shell','#1c63b0',12);ob(g.mesh('wagen'),None,o);return o
def schaufel():
    g=G();g.tube([(0,0,.42),(0,0,1.36)],.030,'wood','#c98d50',14);g.tube([(-.13,0,1.44),(-.10,0,1.36),(0,0,1.33),(.10,0,1.36),(.13,0,1.44)],.024,'shell','#e8344a',12);g.tube([(-.14,0,1.45),(.14,0,1.45)],.032,'shell','#e8344a',12);g.lathe([(.040,.36),(.046,.50),(.036,.56)],'shell','#e8344a',18)
    n=14;vs=[];F=[]
    for i in range(n+1):
        z=.44-.44*i/n;w=.17*(1-max(0,(i/n-.45)/.55)**2.2)**.6+.002
        for j in range(9):x=(j/4-1)*w;vs.append((x,-.055*(1-(j/4-1)**2)-.015*math.sin(i/n*3),z))
    for i in range(n):
        for j in range(8):a=i*9+j;F.append((a,a+1,a+10,a+9))
    g.add(vs+[(x,y+.016,z) for x,y,z in vs],F+[tuple(k+len(vs) for k in f[::-1]) for f in F],'gold','#b9c4cf');return g.mesh('schaufel')
def ticket(FI,gold=False):
    o=_e();g=G();c='#ffc93f' if gold else '#d5dfea';g.box((0,0,0),(.86,.022,.44),'gold',c,.01);[g.ell((s*.43,-.002,0),(.055,.030,.055),'eye','#4a3420',16) for s in(-1,1)];g.box((0,-.014,0),(.70,.008,.34),'shell','#2fa9d8' if not gold else '#e8467c',.01);[g.box((.20,-.02,-.15+q*.05),(.012,.006,.025),'shell','#ffffff',.002) for q in range(7)]
    g.add([(-.26,-.020,-.03),(.08,-.020,-.03),(.02,-.020,-.10),(-.20,-.020,-.10)],[(0,3,2,1)],'shell','#ffffff',False);g.box((-.08,-.022,.02),(.16,.006,.06),'shell','#ffffff',.004);g.box((-.10,-.022,.08),(.03,.006,.06),'shell','#ffffff',.002);ob(g.mesh('ticket'),None,o);return o
def koederglas(FI):
    """Glas voller Würmer; ein Wurm (Gelenk) schaut oben raus"""
    o=_e();g=G();g.lathe([(.23,.0),(.26,.03),(.26,.48),(.21,.55),(.21,.60)],'win','#d8f4ff',36);ob(g.mesh('glas'),None,o);g=G();rr=random.Random(3)
    for q in range(34):a=rr.random()*6.28;r=.15*math.sqrt(rr.random());z=.06+.36*rr.random();P=[(r*math.cos(a)+.06*math.sin(k*1.4+q),r*math.sin(a)+.06*math.cos(k*1.7+q),z+.02*math.sin(k+q)) for k in range(7)];g.tube(P,.026,'shell',V(rr.choice(('#ff8fa8','#e86f8c','#ffb0a0')),.1),8)
    g.box((0,-.262,.27),(.30,.012,.20),'matte','#ffd23f',.01);ob(g.mesh('wuermer'),None,o);ob(text('KÖDER',FI,.10,.004,.26,'#7a2010'),T(0,-.272,.27,math.pi/2),o)
    e=_e(T(.03,0,.46),o);g=G();g.tube([(0,0,0),(.02,0,.10),(-.02,0,.20),(.0,-.01,.30)],[.045,.050,.050,.044],'shell','#ff8fa8',14);g.ell((0,-.015,.33),(.062,.058,.060),'shell','#ff8fa8',18)
    for s in(-1,1):g.ell((s*.026,-.066,.350),(.021,.014,.026),'eye','#ffffff',14);g.ell((s*.026,-.079,.350),(.010,.006,.014),'eye','#0a0410',10)
    g.tube([(-.018,-.072,.308),(0,-.076,.300),(.018,-.072,.308)],.005,'eye','#7a1f3a',5);ob(g.mesh('wurm'),None,e);return o,e
def karte3(offen=1.):
    """Schatzkarte: gewelltes Pergament (Blick -Y), Rückseite gerollt. Kein X, keine Lösung zu sehen"""
    g=G();n=26;m=34;vs=[];co=[];rr=random.Random(6)
    for i in range(n+1):
        for j in range(m+1):
            u=i/n;v=j/m;x=(u-.5)*1.0;z=(v-.5)*1.36;rand=min(u,1-u,v,1-v);rs=.018*math.sin(v*31)+.014*math.sin(u*27+2) if rand<.001 else 0;vs.append((x+(rs if u in(0,1) else 0),.035*math.sin(u*7)+.03*math.sin(v*6+1),z+(rs if v in(0,1) else 0)));d=max(0,1-rand/.10);q=.5+.5*noise.noise(Vector((u*5,v*7,1)));co.append(tuple(a*(1-.45*d)*(.86+.2*q) for a in C('#efd49a')))
    F=[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)];g.add(vs,F,'cloth',co)
    y=lambda x,z:.035*math.sin((x+.5)*7)+.03*math.sin((z/1.36+.5)*6+1)-.012
    P=[(-.34,.40),(-.20,.46),(-.02,.38),(.10,.20),(-.02,.04),(-.16,-.08),(-.10,-.24),(.08,-.30),(.24,-.22)]
    for a,b in zip(P,P[1:]):
        for k in range(3):q=(k+.2)/3;q2=(k+.72)/3;A=(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q);B=(a[0]+(b[0]-a[0])*q2,a[1]+(b[1]-a[1])*q2);g.tube([(A[0],y(*A),A[1]),(B[0],y(*B),B[1])],.011,'matte','#7a3a1c',6)
    for cx,cz,r in((-.30,.18,.10),(.30,.44,.08),(-.28,-.42,.09)):g.tube([(cx+r*math.cos(a/16*math.tau)*(1+.2*math.sin(a)),y(cx,cz),cz+r*.7*math.sin(a/16*math.tau)) for a in range(16)],.008,'matte','#7a3a1c',5,closed=True)
    for s in(-1,1):g.tube([(-.52,0,s*.70),(.52,0,s*.70)],.055,'cloth','#d9b676',16)
    return g.mesh('karte')
def dreh(J,i,f,p,a,s=1.):key(J['root'],i,T(p[0],p[1],p[2],0,0,a,s))
def weg_(J,i):key(J['root'],i,T(0,0,-40,s=.001))
def konst(o):
    for fc in fcurves(o):
        for kp in fc.keyframe_points:kp.interpolation='CONSTANT'
