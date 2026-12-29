"""Bewohner genau wie im Spiel (Werte aus tools/spielfiguren.cjs): Haut, Haare, Frisur, Augen, Kleidung, Schuhe, Größe"""
import mensch3d as _M,haar3d as _H,kopf3d as _K
LNG=[None];GER=[.05];SCHUH=[None];NACKT=[False]
_q=inspect.getsource(_H.haar).replace("ln=.50 if lang else .082","ln=LNG[0] or (.50 if lang else .082)")
_w=inspect.getsource(_H._wege).replace("pony,.62+schwung,.10)","pony,GER[0],.10)").replace("seite*(.95-.25*z)","seite*(.95-.25*z)*np.where(pony,.12,1.)").replace("(.165 if lang else .125)+.05*np.abs(x-S)","(.150 if lang else .128)+.0*x")
_H.LNG=LNG;_H.GER=GER;exec(_w,_H.__dict__);exec(_q,_H.__dict__);_M.haar=_H.haar
_h=inspect.getsource(_M.human).replace("mo=R.randrange(3)","mo=9").replace("schuh(shirt,s)","schuh(SCHUH[0] or shirt,s)")
_h=_h.replace("c[na]=pd;c[z<.275]=pd;_farbe(me,c,_stoff())","c[na]=pc if NACKT[0] else pd;c[z<.275]=pc if NACKT[0] else pd;_farbe(me,c,mat('skin') if NACKT[0] else _stoff())")
_h=_h.replace("[.090,.078,.072,.074]","[.086,.070,.056,.050] if NACKT[0] else [.090,.078,.072,.074]").replace("me=g.mesh('hzier');_haut(me,ske,_wh(_pk(me)),root)","me=g.mesh('hzier');NACKT[0] or _haut(me,ske,_wh(_pk(me)),root)")
_h=_h.replace("h=_e(T(0,0,1.2),b);J['head']=h","J['ske']=ske;h=_e(T(0,0,1.2),b);J['head']=h")
assert 'NACKT[0] or' in _h and "J['ske']" in _h
_h=_h.replace("(s*.093,0,.262)],","(s*.093,0,.262)]+([] if NACKT[0] else [(s*.093,.004,.18),(s*.093,.008,.100)]),").replace("[.090,.078,.072,.074]","[.090,.077,.070,.068,.066,.068]").replace("c[z<.275]=pc if NACKT[0] else pd","c[z<.112]=pc if NACKT[0] else pd").replace("(s*.093+.0765*math.cos(a),.0765*math.sin(a),.268)","(s*.093+.070*math.cos(a),.008+.070*math.sin(a),.104)")
_s=inspect.getsource(_M.schuh).replace("w=np.tile(C('#fbfaf6'),(len(p),1));fc=np.array(C(farbe))","w=np.tile(C(farbe),(len(p),1));fc=np.array(C('#fbfaf6'))").replace("w[z>.112]=fc*.75","w[z>.112]=np.array(C(farbe))*.7")
exec(_s,_M.__dict__);_M.SCHUH=SCHUH;_M.NACKT=NACKT;_n=dict(_M.__dict__);exec(_h,_n);_human9=_n['human']
def strang(par,P,r0,farbe,n=1500,zopf=0.,seed=1,spitz=.35):
    """Haarstrang aus feinen Haaren entlang der Punkte P; zopf>0 = Flechtzopf mit so vielen Windungen"""
    rg=np.random.default_rng(seed);K=34;s=np.linspace(0,1,K);PP=np.array(P,float);u=np.linspace(0,1,len(PP));C_=np.stack([np.interp(s,u,PP[:,k]) for k in range(3)],1)
    for _ in range(3):C_[1:-1]=(C_[:-2]+2*C_[1:-1]+C_[2:])/4
    d=np.gradient(C_,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];a=np.cross(d,[0,1.,.01]);a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(d,a);A=rg.random(n)*math.tau;q=np.sqrt(rg.random(n));w=np.where(s<.90,1-.25*s,(1-(s-.90)/.10*(1-spitz))*.775)*np.clip(.55+s*9,0,1)
    if zopf:
        g=rg.integers(0,3,n)*math.tau/3;ph=math.tau*zopf*s[None,:]+g[:,None];ox=.62*np.sin(ph);oy=.42*np.sin(2*ph);fx=ox+.50*(q*np.cos(A))[:,None];fy=oy+.50*(q*np.sin(A))[:,None]
    else:fx=(q*np.cos(A))[:,None]*np.ones(K);fy=(q*np.sin(A))[:,None]*np.ones(K)
    X=C_[None]+(fx*w*r0)[...,None]*a[None]+(fy*w*r0)[...,None]*b[None]+rg.normal(0,.0016,(n,1,3))
    return _curv(par,X,farbe,rg,.0019 if n<2500 else .0015)
def _curv(par,X,farbe,rg,r):
    n,K,_=X.shape;c=np.array(C(farbe))*1.35;col=np.clip(c*rg.uniform(.75,1.2,(n,1))+rg.uniform(0,.012,(n,1)),0,1);hc=bpy.data.hair_curves.new('strang');hc.add_curves([K]*n);hc.attributes['position'].data.foreach_set('vector',X.astype(np.float32).ravel());ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.interp(np.linspace(0,1,K),[0,.9,1],[1,1,.25])*r,n).astype(np.float32))
    ca=hc.attributes.new('Col','FLOAT_COLOR','CURVE');ca.data.foreach_set('color',np.concatenate([col,np.ones((n,1))],1).astype(np.float32).ravel());hc.materials.append(lib._m['haar']);return ob(hc,None,par,'strang')
def dutt(par,p,r,farbe,seed=1):
    rg=np.random.default_rng(seed);n=1500;K=20;ax=rg.normal(0,1,(n,3))*[1,.5,1];ax/=np.linalg.norm(ax,axis=1)[:,None];u=np.cross(ax,[.3,.2,1]);u/=np.linalg.norm(u,axis=1)[:,None];v=np.cross(ax,u);t=np.linspace(0,4.2,K);rr=r*rg.uniform(.80,1.02,(n,1,1));X=np.array(p)+rr*(u[:,None]*np.cos(t)[None,:,None]+v[:,None]*np.sin(t)[None,:,None]);g=G();g.ell(p,(r*.86,)*3,'cloth',tuple(q*.5 for q in C(farbe)),20);ob(g.mesh('dutt'),None,par);return _curv(par,X,farbe,rg,.0018)
def rock(J,farbe,guertel=True):
    """Faltenrock ab der Taille, schwingt mit den Beinen"""
    m=96;nz=9;vs=[];F=[];co=[];c0=np.array(C(farbe))
    for i in range(nz):
        u=i/(nz-1);z=.735-.335*u;r=.182+.098*u**.8
        for j in range(m):a=j/m*math.tau;f=math.cos(a*14);k=r+.016*u*f;vs.append((k*math.cos(a),k*math.sin(a)*.93,z));co.append(tuple(c0*(1.-.30*u*max(0,-f))))
    for i in range(nz-1):
        for j in range(m):k=(j+1)%m;F.append((i*m+j,(i+1)*m+j,(i+1)*m+k,i*m+k))
    me=bpy.data.meshes.new('rock');me.from_pydata(vs,[],F);me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([np.array(co),np.ones((len(co),1))],1).astype(np.float32).ravel());me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(_M._stoff());p=np.array(vs);x,y,z=p.T;b=np.clip((.70-z)/.30,0,1)*.62;t=np.clip(x/.12*.5+.5,0,1);W=dict(beinR=b*t,beinL=b*(1-t),becken=1-b);o=_M._haut(me,J['ske'],W,J['root']);s=o.modifiers.new('d','SOLIDIFY');s.thickness=.008;o.modifiers.new('g','SUBSURF').render_levels=1
    g=G();g.tube([(.183*math.cos(a),.170*math.sin(a),.735) for a in(k/48*math.tau for k in range(48))],.0135,'cloth',tuple(q*.55 for q in C(farbe)),8,closed=True);guertel and g.ell((0,-.183,.735),(.022,.010,.018),'gold','#ffc64a',14);me=g.mesh('gurt');_M._haut(me,J['ske'],dict(becken=np.ones(len(me.vertices))),J['root'])
BR,GN,BL=(.20,.085,.030),(.10,.34,.08),(.05,.20,.62)
#  Name: (Größe, Haut, Haare, Haarlänge, Frisur, Augen, Oberteil, Hose oder None, Rock/Kleid, Schuhe, lange Ärmel, Kopf)
WER={'val3n14tina':(.84,'#e2b08a','#f3dc92',.44,'',BR,'#24406e',None,'#24406e','#2f5fa8',0,'f1'),'lionaaa013':(.924,'#a8714a','#e0b860',.090,'',GN,'#e6d3a8','#3a5a8a',None,'#a8743c',0,'m1'),'xaq.marinaa':(.883,'#5a3620','#2a1b12',.21,'',BR,'#222222','#6b7a3f',None,'#f4f4f4',0,'f2'),
'eva_lisches':(.935,'#d9a07a','#6b3f1d',.26,'zopf',BL,'#ff9bc0','#2b2b2f',None,'#2fc0c8',0,'f2'),'l1nus7785':(1.164,'#e2b08a','#4a2c16',.100,'',BR,'#ff9a3c','#d8383a',None,'#8a9099',0,'m2'),'vikaaaa_kopp':(1.028,'#e2b08a','#4a2c16',.21,'',BR,'#ffd23f',None,'#ffd23f','#a8743c',0,'f3'),
'besteperson29.04.2015':(.842,'#5a3620','#e0b860',.090,'',BL,'#9b5de5','#f08a2c',None,'#222222',0,'m3'),'n0t.antoniaa':(1.008,'#b97a52','#4a2c16',.21,'',GN,'#ff9a3c','#dcc79a',None,'#f4f4f4',0,'f1'),'the0fficial.aylin':(1.085,'#b97a52','#2a1b12',.15,'schwanz',BL,'#3b7a48','#c9b27c',None,'#9b5de5',1,'f3'),
'charlie._.pink':(.848,'#f3c9a0','#b5651d',.46,'',BL,'#9b5de5',None,'#9b5de5','#a8743c',0,'f2'),'l4n4.2202':(1.115,'#d9a07a','#6b3f1d',.48,'',BR,'#ff9bc0','#2b2b2f',None,'#4a3426',0,'f1'),'lucia.krschbr':(.972,'#e2b08a','#a0522d',.15,'schwanz',BR,'#222222',None,'#ffcf33','#2f5fa8',0,'f3'),
'minuscha99':(1.008,'#f6d2b4','#3b2412',.26,'zopf',BR,'#ffffff','#3a5a8a',None,'#4a3426',0,'f1'),'ilvana.esn45':(1.094,'#a8714a','#6b3f1d',.44,'',BR,'#d8343c','#f08cb4',None,'#e5383b',1,'f2'),'wilma.bchmn':(1.009,'#f3c9a0','#e0b860',.15,'schwanz',BR,'#222222','#2b2b2f',None,'#2f5fa8',0,'f3'),'_bxsti7':(.971,'#f3c9a0','#c96a2a',.090,'',GN,'#e5383b','#f1ece0',None,'#a8743c',0,'m1')}
WER.update({'priv.greto.2':(.927,'#f6d2b4','#a0522d',.085,'tolle',GN,'#d8343c','#c9b27c',None,'#a8743c',1,'m1'),'seyit.koyuncu7':(.873,'#f6d2b4','#4a2c16',.085,'tolle',BR,'#ff9a3c','#f1ece0',None,'#2fc0c8',0,'m2'),'ju1e_smt':(.90,'#f6d2b4','#e0b860',.080,'stachel',BR,'#f4f4f4','#1f3560',None,'#e5383b',0,'m3'),
'elikk.xxn':(.925,'#b97a52','#1a1a1a',.090,'',BR,'#f6ecd2','#2fb6bd',None,'#a8743c',0,'m1'),'emma_nagel10':(.90,'#7a4a2a','#4a2c16',.26,'zopf',BR,'#35558c','#f08a2c',None,'#f4f4f4',1,'f1'),'just.elina57':(1.09,'#a8714a','#6b3f1d',.34,'',BL,'#ff9fc4',None,'#ff9fc4','#ff9bc0',0,'f2'),
'ann4.lg':(.917,'#f6d2b4','#1a1a1a',.085,'dutt',BL,'#e5383b','#f1ece0',None,'#2fc0c8',0,'f3'),'m_hmb1307':(1.08,'#5a3620','#a0522d',.080,'stachel',BR,'#ff9a3c','#1f3560',None,'#f4f4f4',0,'m2'),'mimposible':(.977,'#b97a52','#a0522d',.40,'',BL,'#d9bd8f',None,'#d9bd8f','#e5383b',0,'f1'),'emma_lou117':(1.12,'#b97a52','#6b3f1d',.40,'',BL,'#24406e',None,'#24406e','#ff9bc0',0,'f3')})
VERMISST=['emma_nagel10','priv.greto.2','just.elina57','ju1e_smt','mimposible','seyit.koyuncu7','ann4.lg','elikk.xxn','emma_lou117','m_hmb1307']
def bewohner(name,schild=True):
    gr,sk,hc,ln,fr,ir,sh,ho,ro,su,lang,kf=WER[name];LNG[0]=ln;SCHUH[0]=su;NACKT[0]=ho is None;_K.IRIS[hc]=ir;frau=kf[0]=='f';J=_human9(None,sk,hc,sh,ho or sk,frau or ln>.10,wer=kf);h=J['head'];J['gr']=gr
    if ro:rock(J,ro)
    if lang:
        for nm in'LR':g=G();s=-1 if nm=='L' else 1;g.tube([(0,0,.02),(s*.004,-.008,-.08),(s*.008,-.026,-.165),(s*.008,-.032,-.190)],[.060,.058,.050,.047],'cloth',sh,20);g.tube([(s*.008+.047*math.cos(a),-.032+.047*math.sin(a),-.190) for a in(k/20*math.tau for k in range(20))],.009,'cloth',tuple(q*.8 for q in C(sh)),7,closed=True);ob(g.mesh('aermel'),None,J['k_arm'+nm][0])
    for s in(-1,1):
        if fr=='schwanz':
            strang(h,[(s*.215,.045,.300),(s*.270,.050,.285),(s*.305,.045,.18),(s*.312,.035,.04),(s*.318,.02,-.09)],.052,hc,1600,0,5+s);g=G();g.ell((s*.243,.048,.294),(.036,.052,.052),'cloth','#ff5fa8',20);ob(g.mesh('gummi'),None,h)
        if fr=='zopf':
            dutt(h,(s*.200,.055,.470),.078,hc,3+s);strang(h,[(s*.225,.08,.42),(s*.262,.09,.30),(s*.268,.09,.12),(s*.262,.09,-.06),(s*.258,.085,-.18)],.056,hc,1700,3.2,9+s);g=G();g.ell((s*.258,.085,-.155),(.034,.034,.020),'cloth',tuple(q*.5 for q in C(hc)),14);ob(g.mesh('gummi'),None,h)
    if fr=='dutt':dutt(h,(0,.05,.600),.105,hc,4);g=G();g.tube([(.075*math.cos(a),.05+.075*math.sin(a),.525) for a in(k/20*math.tau for k in range(20))],.018,'cloth',tuple(q*.6 for q in C(hc)),7,closed=True);ob(g.mesh('gummi'),None,h)
    if fr=='stachel':   # Igelfrisur wie im Spiel
        for q in range(26):
            u=(q+.5)/26;th=.16+1.02*math.sqrt(u);a=q*2.399;d=Vector((math.sin(th)*math.cos(a),math.sin(th)*math.sin(a)*.92+.10,math.cos(th))).normalized()
            if d.y<-.62 and d.z<.55:continue
            c=Vector((0,.02,.27));strang(h,[c+d*.225,c+d*.30,c+d*.385+Vector((0,0,.010))],.058,hc,340,0,30+q,.02)
    if fr=='tolle':   # Haartolle, zur Seite gekämmt
        for q in range(5):y=-.10+.055*q;strang(h,[(.10,y,.490),(.02,y-.01,.555),(-.10,y-.01,.572),(-.215,y+.01,.500)],.060,hc,700,0,40+q,.12)
    if schild:zz=(1.99,2.14)[fr in('dutt','stachel')] if fr!='zopf' else 2.02;TAGS.append((J,tf(J,name,zz),zz))
    J['name']=name;LNG[0]=None;SCHUH[0]=None;NACKT[0]=False;return J
