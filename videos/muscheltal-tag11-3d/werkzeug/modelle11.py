"""Neue Modelle für Tag 11: Bühne am Nachtstrand, Mond mit Pflaster, Teetisch, Abzeichen, Uhr in Rente, Mond-Mantel, Stufen-Sofa, Oma im Schwimmring, Keks-Mond"""
WER.update({'nurmalgucken24':(1.049,'#f6d2b4','#1a1a1a',.085,'dutt',BR,'#e5383b','#2b2b2f',None,'#9b5de5',0,'f3'),'jxn.hg21':(1.01,'#f6d2b4','#e0b860',.090,'',BR,'#7d8a4a','#3a5a8a',None,'#222222',0,'m1'),'lotta.xo4':(1.053,'#e2b08a','#6b3f1d',.44,'',BR,'#3b7a48','#f08cb4',None,'#3fb6d8',1,'f1'),
'flx.0304':(1.099,'#e2b08a','#c96a2a',.46,'',GN,'#ff9bc0','#3a5a8a',None,'#2fc0c8',0,'f2'),'hon.qd':(.866,'#e2b08a','#a0522d',.090,'',GN,'#9aa0a8','#f08a2c',None,'#1b1b1f',0,'m3'),'johanna.shiva':(.875,'#f3c9a0','#a0522d',.26,'zopf',BR,'#e6d3a8',None,'#4fae46','#a8743c',0,'f1'),
'jonas130202':(1.079,'#7a4a2a','#a0522d',.090,'',BR,'#f4f4f4','#d8383a',None,'#a8743c',0,'m2'),'louisw145':(1.111,'#f6d2b4','#c96a2a',.085,'tolle',BR,'#9aa0a8','#f1ece0',None,'#8a9099',0,'m1'),'sonnenschein_20008':(1.076,'#a8714a','#a0522d',.085,'tolle',BR,'#2fc0c8','#1f3560',None,'#a8743c',0,'m3'),'angelina_03183':(1.175,'#e2b08a','#3b2412',.44,'',GN,'#ffd23f',None,'#ffd23f','#9b5de5',0,'f3')})
VERMISST=['nurmalgucken24','jxn.hg21','lotta.xo4','flx.0304','hon.qd','johanna.shiva','jonas130202','louisw145','sonnenschein_20008','angelina_03183']
ART.update({'nurmalgucken24':'koko','jxn.hg21':'koko','lotta.xo4':'rund','flx.0304':'koko','hon.qd':'spitz','johanna.shiva':'spitz','jonas130202':'spitz','louisw145':'rund','sonnenschein_20008':'koko','angelina_03183':'rund'})
GZ=hoehe(0,FY+2);WU=_e(T(0,FY+2.,GZ,0,0,PI_));W3=WU.matrix_basis.copy();L3=lambda *p:tuple(W3@Vector(p))   # lokaler Bühnenraum: Kamera bei -y, Meer bei +y
def hl(x,y):q=W3@Vector((x,y,0));return hoehe(q.x,q.y)-GZ
def kam(fn,lens=25):   # fn(t) -> (Auge, Ziel) im Bühnenraum
    fahrt(lambda u:(lambda e,z:(tuple(W3@Vector(e)),tuple(W3@Vector(z))))(*fn(u*(n-1)/FPS)),lens)
def licht3(p,e,c,r=.6):return licht(L3(*p),e,c,r)
def nachtstrand(hell=1.,kette=True):
    lib.NIGHT[0]=1.;himmel(hx('#070c3e'),hx('#20389f'),hx('#d060a8'),.5,-2.5,(.70,.78,1.),.6,stren=.62*hell,glow=(.5,.35,.7),cl=(.55,.38,.70),cl2=(.10,.12,.34),clouds=.62,stars=3.4,ge=.0);insel(paths=False);meer(.7,wave=.6);PA=[palm(8,k) for k in(1,2)]
    for k,(x,y,r_,s) in enumerate(((-4.9,4.2,.16,.62),(4.9,4.6,-.16,.60))):q=W3@Vector((x,y,0));ob(PA[k],T(q.x,q.y,hoehe(q.x,q.y)-.1,0,-r_,k*2.3,s))
    for q,(x,y) in enumerate(((-2.6,.8),(2.5,.5),(-1.9,-1.1),(2.3,-.9),(-3.1,2.6),(3.4,2.4))):p=W3@Vector((x,y,0));ob(strandkram()[q%5],T(p.x,p.y,hoehe(p.x,p.y),0,0,q*1.7,1.3))
def weltblitz(KF):   # Himmel hellt schlagartig auf (Wetterleuchten)
    s=[q for q in sc.world.node_tree.nodes if q.type=='BACKGROUND'][0].inputs['Strength'];s0=s.default_value
    for t,k in KF:s.default_value=s0*k;s.keyframe_insert('default_value',frame=t*FPS)
def mondkugel(r,pflaster=True,k=2.6):
    e=_e();o=mond((0,0,0),r,k);o.parent=e;g=G()
    for a in(.70,-.70):
        c,s=math.cos(a),math.sin(a);vs=[];F=[]
        for i in range(15):
            for j in range(5):u=(i/14-.5)*1.05*r;v=(j/4-.5)*.24*r;x=u*c-v*s;z=u*s+v*c;x+=.18*r;z+=.22*r;vs.append((x,-math.sqrt(max(.01,(1.022+(.006 if a>0 else 0))**2*r*r-x*x-z*z)),z))
        for i in range(14):
            for j in range(4):F.append((i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1))
        g.add(vs,F,'cloth','#f0b27a')
    pflaster and ob(nurmat(g.mesh('pfl'),neon('#e8a06a',.9)),None,e);return e
def tasse(par=None):
    e=_e(None,par);g=G();g.lathe([(.001,.012),(.085,.012),(.10,.0),(.115,.018),(.15,.10),(.172,.20),(.178,.262),(.170,.268),(.160,.255),(.150,.20),(.13,.10),(.001,.03)],'shell','#f7f4ff',48);g.tube([(.150+.115*math.sin(q/14*PI_),0,.215-.135*q/14) for q in range(15)],.017,'shell','#f7f4ff',12);g.lathe([(.001,-.008),(.15,-.008),(.26,.012),(.265,.022),(.15,.004),(.001,.004)],'shell','#ff8fb8',48)
    for q in range(9):a=q/9*math.tau;g.ell((.158*math.cos(a),.158*math.sin(a),.13),(.020,.020,.022),'shell',('#ff5fa8','#ffd23f','#3fc8ff')[q%3],10)
    ob(g.mesh('tasse'),None,e);g=G();g.lathe([(.001,.222),(.155,.222)],'shell','#b5651d',40);ob(g.mesh('tee'),None,e);return e
def teetisch(par=None,M=None):
    e=_e(M,par);g=G();g.lathe([(.001,.50),(.52,.50),(.56,.525),(.56,.555),(.53,.575),(.001,.575)],'wood','#b0733c',56);[g.tube([(.30*math.cos(a),.30*math.sin(a),.50),(.40*math.cos(a),.40*math.sin(a),-.1)],[.045,.032],'wood','#8a5426',12) for a in(.6,2.2,3.8,5.4)];g.lathe([(.001,.577),(.40,.577),(.40,.583),(.001,.583)],'cloth','#fff2dc',48);[g.ell((.40*math.cos(a),.40*math.sin(a),.580),(.022,.022,.004),'cloth','#ff5fa8',8) for a in(k/28*math.tau for k in range(28))];ob(g.mesh('tisch'),None,e);t=tasse(e);t.matrix_basis=T(0,0,.592,s=1.15);return e,t
def loeffel(par):g=G();g.tube([(0,0,.0),(0,0,.40)],[.009,.013],'gold','#dfe4ec',10);g.ell((0,0,-.03),(.034,.012,.048),'gold','#dfe4ec',16);return ob(g.mesh('loeffel'),None,par)
def dampf(P,m=9,s=.05):   # feiner Teedampf
    rr=random.Random(4);g=G();[g.ell((rr.uniform(-.3,.3),rr.uniform(-.3,.3),rr.uniform(-.3,.3)),rr.uniform(.4,.65),'matte','#888',14) for _ in range(4)];me=nurmat(g.mesh('dampf'),feuermat());O=[ob(me) for _ in range(m)];[setattr(o,'visible_shadow',False) for o in O]
    def an(i,t):
        for q,o in enumerate(O):w=((t+9)*.55+q/m)%1;p=W3@Vector((P[0]+.05*math.sin(q*2+w*5),P[1],P[2]+.55*w));key(o,i,T(p.x,p.y,p.z,q,q*2,w,s*(1+2.2*w)));o.color=(.20*min(1,w*7)*(1-w)**1.4,0,0,1);o.keyframe_insert('color',frame=i)
    return an
def cappy11(par=None,dicht=1.5,hut_=False):J=cappy(par=par or WU,dicht=dicht,blatt=False);hut_ and partyhut(J['head']);return J
def abzeichen():
    """goldenes Abzeichen SILVESTER, Blick -y, Mitte im Ursprung, Radius 1"""
    e=_e();g=G();P=[]
    for q in range(120):a=q/120*math.tau;r_=1.0+.025*math.cos(a*20);P.append((r_*math.cos(a),r_*math.sin(a)))
    for z0,z1,k,c,m_ in((.10,-.06,1.,'#ffc23a','gold'),):
        vs=[(x,z1,y) for x,y in P]+[(x,z0,y) for x,y in P]+[(0,z0,0)];N_=len(P);g.add(vs,[(q,(q+1)%N_,N_+(q+1)%N_,N_+q) for q in range(N_)]+[(N_+q,N_+(q+1)%N_,2*N_) for q in range(N_)],m_,c)
    g.tube([(.93*math.cos(a),-.06,.93*math.sin(a)) for a in(k/72*math.tau for k in range(72))],.070,'gold','#ffc23a',12,closed=True);g.tube([(.80*math.cos(a),-.05,.80*math.sin(a)) for a in(k/72*math.tau for k in range(72))],.024,'gold','#fff0b0',8,closed=True);ob(g.mesh('abz'),None,e)
    g=G();N_=72;g.add([(.86*math.cos(k/N_*math.tau),-.045,.86*math.sin(k/N_*math.tau)) for k in range(N_)]+[(0,-.045,0)],[((k+1)%N_,k,N_) for k in range(N_)],'shell','#151b5e');ob(g.mesh('abzf'),None,e)
    for q,(x,z,r_,c) in enumerate(((0,.30,.40,'#ff5fa8'),(-.42,.12,.20,'#5fd0ff'),(.42,.14,.20,'#ffe14a'))):   # Feuerwerk
        g=G()
        for k in range(16 if q==0 else 12):a=k/(16 if q==0 else 12)*math.tau;g.tube([(x+.25*r_*math.cos(a),-.070,z+.25*r_*math.sin(a)),(x+r_*math.cos(a),-.075,z+r_*math.sin(a))],[.006,.018],'glow','#fff',7);g.ell((x+r_*1.08*math.cos(a),-.075,z+r_*1.08*math.sin(a)),(.024,.014,.024),'glow','#fff',8)
        ob(nurmat(g.mesh('fw'),neon(c,3.)),None,e)
    g=G();vs=[];N_=30
    for k in range(N_+1):x=-1.22+2.44*k/N_;y=-.16-.06*(1-(x/1.22)**2);z=-.36-.10*(1-(x/1.22)**2)+.10;vs+=[(x,y,z-.19),(x,y,z+.19)]
    g.add(vs,[(2*k,2*k+2,2*k+3,2*k+1) for k in range(N_)],'cloth','#e3204f');[g.tube(vs[o::2],.018,'gold','#ffd35a',7) for o in(0,1)]
    for s in(-1,1):g.add([(s*1.05,-.06,-.30),(s*1.05,-.06,-.62),(s*1.52,-.02,-.66),(s*1.38,-.02,-.48),(s*1.52,-.02,-.30)],[(0,1,2,3,4)],'cloth','#a5133a',False)
    ob(g.mesh('banner'),None,e);ob(nurmat(text('SILVESTER',FT,.34,.02,2.0,'#fff',None,.004),neon('#fff6d8',1.3)),T(0,-.235,-.36,PI_/2),e);return e
def uhr():
    """Palast-Uhr auf Beinen, steht auf z=0, Blick -y; Gelenke root, body, bL, bR, aL, aR, lid"""
    r=_e();J={'root':r};b=_e(T(0,0,1.05),r);J['body']=b;g=G();g.lathe([(.001,-.17),(.80,-.17),(.88,-.12),(.90,0),(.88,.10),(.80,.14),(.80,.09),(.001,.09)],'gold','#ffc23a',72);g.tube([(.86*math.cos(a),.86*math.sin(a),.12) for a in(k/72*math.tau for k in range(72))],.060,'gold','#ffd97a',12,closed=True);g.ell((0,0,.097),(.83,.83,.010),'cloth','#fff4d8',48)
    for k in range(60):a=k/60*math.tau;R1=.79;l=.10 if k%5==0 else .035;g.tube([(R1*math.cos(a),R1*math.sin(a),.112),((R1-l)*math.cos(a),(R1-l)*math.sin(a),.112)],.013 if k%5==0 else .006,'matte','#2a2140',6)
    ob(g.mesh('uhr'),T(0,0,0,PI_/2),b)
    for k,s in((12,'12'),(3,'3'),(6,'6'),(9,'9')):a=PI_/2-k/12*math.tau;ob(text(s,FT,.24,.006,.4,'#2a2140'),T(.56*math.cos(a),-.118,.56*math.sin(a),PI_/2),b)
    g=G();[g.ell((s*.62,-.02,.80),(.20,.16,.20),'gold','#ffc23a',28) for s in(-1,1)];g.tube([(-.62*math.cos(q/16*PI_),0,.98+.34*math.sin(q/16*PI_)) for q in range(17)],.035,'gold','#ffc23a',10);ob(g.mesh('glocken'),None,b)
    for nm,l,w,a in(('std',.40,.040,-math.tau*(11.98/12)),('min',.58,.028,-math.tau*(59/60))):
        h=_e(T(0,-.135,0,0,-a*-1,0),b);g=G();g.tube([(0,0,-.08),(0,0,l*.8),(0,0,l)],[w*.7,w,.004],'matte','#d6146c',10);ob(g.mesh(nm),None,h);J[nm]=h
    J['lid']=[];J['pup']=[]
    for s in(-1,1):
        e=_e(T(s*.25,-.13,.17),b);g=G();g.ell((0,0,0),(.135,.05,.15),'eye','#ffffff',26);ob(g.mesh('ua'),None,e);p=_e(None,e);g=G();g.ell((0,-.045,0),(.062,.020,.072),'eye','#120a20',20);g.ell((-.022,-.064,.028),(.018,.006,.020),'glow','#fff',10);ob(g.mesh('up'),None,p);J['pup'].append(p);l=_e(None,e);g=G();g.ell((0,-.004,.0),(.142,.060,.157),'gold','#e0a52e',24);ob(g.mesh('ul'),None,l);J['lid'].append(l)
    m=_e(T(0,-.13,-.24),b);J['maul']=m;g=G();g.tube([(-.17,0,.05),(-.09,-.01,-.01),(0,-.012,-.03),(.09,-.01,-.01),(.17,0,.05)],.018,'matte','#7a1030',8);ob(g.mesh('um'),None,m)
    for s,nm in((-1,'L'),(1,'R')):
        e=_e(T(s*.30,0,.36),r);J['b'+nm]=e;g=G();g.tube([(0,0,0),(0,0,-.30)],.036,'matte','#2a2140',10);g.ell((0,-.06,-.32),(.095,.17,.060),'shell','#e3263a',18);ob(g.mesh('ubein'),None,e)
        e=_e(T(s*.90,0,-.05),b);J['a'+nm]=e;g=G();g.tube([(0,0,0),(s*.16,-.02,-.20),(s*.14,-.06,-.42)],.030,'matte','#2a2140',10);g.ell((s*.14,-.06,-.46),(.065,.060,.070),'cloth','#ffffff',16);ob(g.mesh('uarm'),None,e)
    k=_e(T(-.14,-.06,-.52),J['aL']);g=G();g.box((0,0,-.24),(.52,.18,.38),'cloth','#a8602c',.04);[g.box((x,-.0,-.24),(.045,.19,.385),'cloth','#5a2f12',.01) for x in(-.16,.16)];g.tube([(-.09,0,-.05),(-.09,0,.01),(.09,0,.01),(.09,0,-.05)],.018,'cloth','#5a2f12',8);ob(g.mesh('koffer'),None,k);ob(text('RENTE',FT,.12,.006,.28,'#ffe14a'),T(0,-.105,-.24,PI_/2),k);J['kof']=k
    h=_e(T(0,-.02,.86),b);g=G();g.lathe([(.62,-.02),(.60,.0),(.34,.05),(.32,.20),(.24,.30),(.001,.33)],'straw','#f0d38a',48);g.lathe([(.345,.055),(.335,.13)],'cloth','#ff5fa8',48);ob(g.mesh('sonnenhut'),None,h);J['hut']=h;return J
def uhr_an(J,i,t,p,a,gang=None,lid=.2,blick=(0,0),wackel=0.,armL=0.,armR=0.,hut_=1.,neig=0.,hop=0.):
    g_=0 if gang is None else 1;s=math.sin(gang or 0);key(J['root'],i,T(p[0],p[1],p[2]+hop+.035*g_*abs(math.cos(gang or 0)),0,0,a));key(J['body'],i,T(0,0,1.05,neig,.07*g_*s+wackel,0));key(J['bL'],i,T(-.30,0,.36,.65*g_*s));key(J['bR'],i,T(.30,0,.36,-.65*g_*s));key(J['aL'],i,T(-.90,0,-.05,.4*g_*-s,-armL,0));key(J['aR'],i,T(.90,0,-.05,.0,armR,0))
    bl=max(0,1-abs((t+.4)%2.3-1.2)/.08);L=max(lid,bl)
    for l,q in zip(J['lid'],J['pup']):key(l,i,T(0,0,.30*(1-L)*0+.16*(1-L)*0,s=(1,1,1)) if L>.97 else T(0,-.0+.03*(1-L),.135*(1-L)+.02,s=(1,1,max(.05,L))));key(q,i,T(.05*blick[0],0,.05*blick[1]))
    key(J['hut'],i,T(0,-.02,.86,-.10,.06,0,max(.001,hut_)))
def kaesemond(r,preis=None):
    e=_e();g=G();g.ell((0,0,0),(r,r*.42,r),'cloth','#ffcf3f',36);rr=random.Random(int(r*1000))
    for k in range(9):a=k*2.4;q=.86*r*math.sqrt((k+.5)/9);x,z=q*math.cos(a),q*math.sin(a);y=-.42*math.sqrt(max(0,r*r-x*x-z*z));u=r*rr.uniform(.10,.20);g.ell((x,y,z),(u,u*.35,u),'matte','#d18a14',14)
    ob(g.mesh('kmond'),None,e)
    if preis:g=G();g.tube([(0,-.1*r,r*.9),(r*.3,-.45*r,r*.7)],.006,'cloth','#fff',5);g.box((r*.55,-.50*r,.45*r),(.95*r,.014,.52*r),'cloth','#ffffff',.01);ob(g.mesh('ps'),None,e);ob(text(preis,FT,r*.40,.003,r*.85,'#d6146c'),T(r*.55,-.50*r-.010,.45*r,PI_/2),e)
    return e
def mantel(J):
    """offener Trenchcoat an Günther: zwei Stoffbahnen mit Monden innen, klappen über die Gelenke auf"""
    b=J['body'];K=[]
    for s in(-1,1):
        e=_e(T(s*.30,-.10,.0),b);g=G();vs=[];F=[];n1,n2=10,14;X=lambda u,v:(s*(.02+.72*u),-.05*math.sin(u*5+v*3)*(.3+u*.4)-.02,1.02-.92*v-.05*u)
        for i in range(n2+1):
            for j in range(n1+1):vs.append(X(j/n1,i/n2))
        for i in range(n2):
            for j in range(n1):k=i*(n1+1)+j;F.append((k,k+1,k+n1+2,k+n1+1))
        g.add(vs,F,'cloth','#8a1f3c');m=ob(g.mesh('futter'),None,e);d=m.modifiers.new('d','SOLIDIFY');d.thickness=.02;g=G();[g.tube([X(q/12,v) for q in range(13)],.016,'cloth','#d8b074',7) for v in(0,1)];g.tube([X(1,q/14) for q in range(15)],.020,'cloth','#d8b074',7);ob(g.mesh('saum'),None,e)
        for q,(u,v,r_,p) in enumerate(((.34,.20,.115,'5€') if 0 else (.36,.20,.125,None),(.70,.42,.105,None),(.34,.62,.115,None),(.72,.80,.09,None))):x,y,z=X(u,v);k=kaesemond(r_);k.parent=e;k.matrix_basis=T(x,y-.10,z)
        K.append((e,s))
    return K
def sofa():
    """Stufen-Sofa auf Rollen: drei Reihen übereinander, Blick -y"""
    e=_e();g=G();c,d='#e0407a','#b82a60'
    for q,(y,z,w) in enumerate(((0,.0,3.1),(.86,.74,4.0),(1.72,1.48,3.7))):
        g.box((0,y+.02,z+.27),(w,.92,.34),'cloth',d,.05);[g.box((-w/2+(k+.5)*w/(4 if w>3.5 else 3),y-.04,z+.47),(w/(4 if w>3.5 else 3)-.04,.84,.18),'cloth',c,.07) for k in range(4 if w>3.5 else 3)];g.box((0,y+.44,z+.62),(w,.16,.52),'cloth',c,.07)
        for s in(-1,1):g.box((s*(w/2+.10),y+.02,z+.46),(.24,.94,.62),'cloth',d,.09)
        if q:g.box((0,y+.05,z/2),(w-.3,.80,z+.10),'wood','#7a4a24',.03)
    for x in(-1.35,1.35):
        for y in(-.30,1.0,2.0):g.tube([(x-.06,y+.14*math.cos(a),.03+.14*math.sin(a)) for a in(k/20*math.tau for k in range(20))],.05,'matte','#22252e',9,closed=True);g.ell((x-.06,y,.03),(.05,.07,.07),'gold','#dfe4ec',12)
    ob(g.mesh('sofa'),None,e);return e
SPL=[(-1.0,0,0),(0,0,0),(1.0,0,0),(-1.5,1,0),(-.5,1,0),(.5,1,0),(1.5,1,0),(-1.25,2,0),(0,2,0),(1.25,2,0)]   # Sitzplätze (x, Reihe)
SPW=['hon.qd','johanna.shiva','nurmalgucken24','lotta.xo4','jxn.hg21','flx.0304','louisw145','jonas130202','angelina_03183','sonnenschein_20008']
def sofaleute(hut_=False):
    TAGS.clear();S_o=sofa();S_o.parent=WU;L_=[]
    for q,nm in enumerate(SPW):J=bewohner(nm,True);J['root'].parent=S_o;L_.append(J);hut_ and partyhut(J['head'],T(.02,.03,.47,-.10,.08) if WER[nm][4]!='dutt' else T(.16,.0,.40,-.1,.45),q)
    for J,e,z in TAGS:e.scale=(1.32,)*3;e.location.z=z+(.24 if hut_ else 0)-.10+(.24 if L_.index(J)%2 else 0)
    return S_o,L_
def sitzt(J,i,t,q,jub=0.,ph=0.,kopf=(0,0,0)):
    """sitzt auf Platz q; jub 0 = Hände auf den Knien, 1 = Arme hoch"""
    x,r_,_=SPL[q];g_=J['gr'];w=math.sin(t*9+ph+q*1.3);A=lambda s:(zw(-.62,-2.55+.28*w*s,jub),zw(.55,.30,jub),0,s*-(.05+.33*jub));hoch=.07*jub*abs(w)
    steh(J,i,t,(x,.86*r_-.02,.74*r_+.58-.53*g_+hoch),0,(-.04+kopf[0],.05*w*jub+kopf[1],.10*math.sin(t*1.8+q)+kopf[2]),-.02,g_,0,(*A(1)[:3],-abs(A(1)[3])),(*A(1)[:3],abs(A(1)[3])),(-1.48,1.42),(-1.48,1.42),boden=False)
def sbrille(J,s=1.):
    """große Sonnenbrille für Cappy; Gelenk zum Aufsetzen"""
    e=_e(None,J['head']);g=G()
    for q in(0,1):x,y,z=[float(v) for v in J['lid'][q][1]];sg=-1 if q==0 else 1;g.ell((x*1.02,y-.075,z-.005),(.098,.020,.085),'shell','#0c0d16',26);g.tube([(x*1.02+.100*math.cos(a),y-.074,z-.005+.087*math.sin(a)) for a in(k/32*math.tau for k in range(32))],.013,'gold','#ff3f8f',9,closed=True);g.tube([(x*1.02+sg*.098,y-.07,z+.02),(sg*.262,y+.10,z+.045),(sg*.255,.06,z+.075)],.011,'gold','#ff3f8f',8);g.ell((x-.035,y-.093,z+.035),(.022,.004,.016),'glow','#fff',10)
    x,y,z=[float(v) for v in J['lid'][1][1]];g.tube([(-x*.36,y-.080,z+.01),(0,y-.095,z+.025),(x*.36,y-.080,z+.01)],.013,'gold','#ff3f8f',8);ob(g.mesh('sbrille'),None,e);return e
def oma11(helm=False,ring_=True):
    J=human(None,'#f3c9a8','#dcdce4','#b58be0','#6f4f8f',wer='f2');beuge(J);g=G()
    for s in(-1,1):x,z,r=.098,.262,.066;g.tube([(s*x+r*math.cos(a),-.266+.05*abs(s*x+r*math.cos(a)),z+r*math.sin(a)) for a in[q/24*math.tau for q in range(24)]],.0085,'shell','#d6146c',8,closed=True);g.tube([(s*(x+r),-.252,z),(s*.215,-.05,z+.02)],.006,'shell','#d6146c',6)
    g.tube([(-.034,-.268,z+.01),(0,-.278,z+.018),(.034,-.268,z+.01)],.007,'shell','#d6146c',6);ob(g.mesh('brille'),None,J['head'])
    if helm:g=G();g.lathe([(.285,.30),(.300,.36),(.280,.46),(.21,.56),(.10,.62),(.001,.635)],'shell','#ff3f5f',48,(0,.03,0));[g.tube([(.055*q,.03-.27,.36),(.05*q,.03-.20,.52),(.03*q,.03,.625),(.05*q,.03+.20,.52),(.055*q,.03+.27,.36)],.020,'shell','#ffffff',8) for q in(-2,0,2)];[g.tube([(s*.27,.03,.33),(s*.20,-.10,.04),(0,-.15,-.03)],.010,'cloth','#2a2140',7) for s in(-1,1)];ob(g.mesh('helm'),None,J['head'])
    else:
        dutt(J['head'],(0,.08,.575),.120,'#dcdce4',4)
    if ring_:
        g=G();m=56;k_=14;vs=[];co=[];F=[]
        for i in range(m):
            a=i/m*math.tau
            for j in range(k_):b_=j/k_*math.tau;r=.40+.165*math.cos(b_);vs.append((r*math.cos(a),r*math.sin(a)*.95,.80+.150*math.sin(b_)));co.append(C('#ffffff') if (i//7)%2 else C('#ff3f5f'))
        for i in range(m):
            for j in range(k_):F.append((i*k_+j,((i+1)%m)*k_+j,((i+1)%m)*k_+(j+1)%k_,i*k_+(j+1)%k_))
        g.add(vs,F,'shell',co);J['ring']=ob(g.mesh('schwimmring'),None,J['root'])
    return J
def strickzeug(par):   # Nadeln und langer Schal, hängt vor dem Bauch
    e=_e(None,par);g=G();[g.tube([(s*.17,-.0,-.02),(s*-.10,-.02,.10)],[.010,.007],'wood','#c98a4a',8) for s in(-1,1)];[g.ell((s*.17,0,-.02),.018,'shell','#ff5fa8',10) for s in(-1,1)];ob(g.mesh('nadeln'),None,e);g=G();N_=60;vs=[];co=[]
    for q in range(N_+1):u=q/N_;y=-.05-.06*math.sin(u*9)*u;z=.04-1.75*u;x=.10*math.sin(u*6)*u;co+=[C(('#ff5fa8','#ffe14a','#3fc8ff','#7ad04f')[int(u*12)%4])]*2;vs+=[(x-.12,y,z),(x+.12,y,z)]
    g.add(vs,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(N_)],'cloth',co);o=ob(g.mesh('schal'),None,e);d=o.modifiers.new('d','SOLIDIFY');d.thickness=.025;return e
def waschmaschine():
    e=_e();g=G();g.box((0,0,0),(1.,.9,1.2),'shell','#f4f6fb',.07);g.box((0,-.46,.47),(.92,.03,.18),'shell','#c9d2e2',.02);g.tube([(.31*math.cos(a),-.47,-.10+.31*math.sin(a)) for a in(k/40*math.tau for k in range(40))],.045,'gold','#dfe4ec',10,closed=True);g.ell((0,-.44,-.10),(.29,.06,.29),'shell','#3f8fe0',28);[g.ell((x,-.485,.47),(.045,.03,.045),'shell',c,14) for x,c in((.32,'#ff5fa8'),(.18,'#ffe14a'))];[g.ell((.13*math.cos(k*2.1),-.50,-.10+.13*math.sin(k*2.1)),(.06,.02,.05),'cloth',('#ff5fa8','#ffffff','#ffe14a')[k],10) for k in range(3)];ob(g.mesh('wm'),None,e);return e
def leuchtkeks(k=.55):   # wärmer Selbstleuchtender Keks für den Himmel
    m=keksmat();b=[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0];b.inputs['Emission Color'].default_value=(1.,.62,.24,1);b.inputs['Emission Strength'].default_value=k
def halo(P,r,k=1.2,c=(1.,.72,.40)):   # weicher Schein hinter dem Ersatz-Mond
    me=bpy.data.meshes.new('halo');me.from_pydata([(-r,0,-r),(r,0,-r),(r,0,r),(-r,0,r)],[],[(0,1,2,3)])
    m,N_,b,o=newmat('halo%.1f%.1f'%(r,P[0]));x=N_.n('ShaderNodeSeparateXYZ',i={0:N_.n('ShaderNodeTexCoord').outputs['Object']}).outputs;d=N_.math('DIVIDE',N_.math('SQRT',N_.math('ADD',N_.math('MULTIPLY',x[0],x[0]),N_.math('MULTIPLY',x[2],x[2]))),r);a=N_.math('POWER',N_.math('MAXIMUM',N_.math('SUBTRACT',1.,d),0.),2.2)
    e=N_.n('ShaderNodeEmission',i={'Color':(*c,1),'Strength':k}).outputs[0];mx=N_.n('ShaderNodeMixShader',i={0:a,1:N_.n('ShaderNodeBsdfTransparent').outputs[0],2:e});N_.L.new(mx.outputs[0],o.inputs[0]);me.materials.append(m);h=ob(me,T(*P),WU);h.visible_shadow=False;h.visible_diffuse=False;return h
def schlagarm(u):   # u: 0 ausgeholt, 1 Treffer, 2 durchgezogen
    s=min(1,u);d=max(0,u-1);return (-3.05+.15*s+1.9*d,.35+1.7*(1-s)*(1-d),0,.10)
SPOT=Vector((0,34,17.5))   # Platz am Himmel, wo der Mond hing
