"""Neue Modelle für Tag 12: Kronen-Karpfen in Badehose, offenes Palasttor, Tauziehen, Kommentar-Blase, Sticker"""
WER.update({'nele.west0':(.978,'#a8714a','#b5651d',.15,'schwanz',GN,'#35558c','#c9b27c',None,'#a8743c',1,'f1'),'dilara.kss1':(1.023,'#e2b08a','#c96a2a',.15,'schwanz',GN,'#3b7a48','#f08cb4',None,'#8a9099',1,'f2'),'lennardplegt':(1.043,'#5a3620','#4a2c16',.085,'tolle',BR,'#d8343c','#2fb6bd',None,'#2fc0c8',1,'m1'),
'laura.ngynn':(.994,'#f3c9a0','#1a1a1a',.44,'',GN,'#26262c',None,'#26262c','#a8743c',0,'f3'),'lona.js':(1.042,'#f6d2b4','#6b3f1d',.085,'dutt',BL,'#ff9bc0','#2b2b2f',None,'#2fc0c8',0,'f1'),'k3sandrak3':(1.007,'#f3c9a0','#1a1a1a',.15,'schwanz',BR,'#9aa0a8','#f08cb4',None,'#a8743c',1,'f2'),
'alekskabhv':(1.001,'#5a3620','#3b2412',.080,'stachel',BR,'#9fd0f0','#7b8088',None,'#a8743c',0,'m3'),'laura_lumpi':(1.059,'#a8714a','#c96a2a',.21,'',GN,'#f4f4f4','#c9b27c',None,'#8a9099',0,'f3'),'lp_art18':(1.054,'#f6d2b4','#c96a2a',.090,'',BR,'#2a2a30','#6b7a3f',None,'#e5383b',1,'m2'),'p1a.sc':(1.038,'#d9a07a','#4a2c16',.44,'',GN,'#ff9fc4',None,'#ff9fc4','#2f5fa8',0,'f1')})
CREW=['nele.west0','lennardplegt','dilara.kss1','lp_art18','lona.js','alekskabhv','k3sandrak3','laura.ngynn','laura_lumpi','p1a.sc'];VERMISST=CREW
# ---------------- Kronen-Karpfen ----------------
_U=[0,.03,.10,.20,.34,.50,.66,.78,.86,.92,.96,1.];_RZ=[.10,.26,.44,.60,.71,.74,.73,.66,.54,.36,.23,.17];_RX=[.10,.27,.44,.57,.64,.66,.66,.61,.50,.31,.17,.10]
def _rund(u):
    from scipy.interpolate import PchipInterpolator as P_
    return P_(_U,_RX)(u),P_(_U,_RZ)(u)
def karpfen(brille=False,krone_=True):
    """dicker Kronen-Karpfen: Nase -Y, 2,6 m lang, Mitte im Ursprung, gepunktete Badehose; Gelenke root, schwanz, finL/R, maul, brille, krone"""
    J={};r=_e();J['root']=r;n1,m=170,150;us=np.linspace(0,1,n1+1);RX,RZ=_rund(us);a=np.arange(m)/m*math.tau;ca,sa=np.cos(a),np.sin(a);U,A_=np.meshgrid(us,a,indexing='ij')
    h0,h1=.60,.885;ho=(U>h0)&(U<h1)   # Badehose
    q=U*19;row=np.floor(q);k=(A_/math.tau*22+.5*(row%2));fx=q-row;fk=(k-np.floor(k)-.5)*2;d=np.sqrt(np.clip(fx,0,1)**2+(fk*.9)**2);rand=np.clip((d-.72)/.28,0,1);sch=(U>.27)&(U<h0)|(U>h1)&(U<.97)
    disp=np.where(sch,.013*(1-rand)*(1-.5*fx),0)+np.where(ho,.022,0);X=((RX[:,None]+disp)*ca);Z=((RZ[:,None]+disp)*sa)+.05*np.sin(U*math.pi);Y=-1.3+2.6*U
    k_=np.clip((sa+.55)/1.0,0,1)[None,:]*np.ones_like(U);b=np.array(C('#ffe7b0'));o=np.array(C('#ff8a12'));o2=np.array(C('#e04a08'));g_=np.array(C('#ffb627'));col=b+(g_-b)*np.clip(k_*2.2,0,1)[...,None];col=col+(o-col)*np.clip(k_*2-.75,0,1)[...,None];col=col+(o2-col)*(np.clip(k_*3-2.1,0,1)*.8)[...,None]
    col=np.where(sch[...,None],col*(1.08-.42*rand)[...,None],col)
    rot,weis=np.array(C('#e3143f')),np.array(C('#ffffff'));vv=(U-h0)/(h1-h0)*3.3;zl=np.floor(vv);kk=A_/math.tau*11+.5*(zl%2);dp=np.hypot((vv-zl-.5)*.28,(kk-np.floor(kk)-.5)*.36)<.082;col=np.where(ho[...,None],np.where(dp[...,None],weis,rot),col)
    vs=np.stack([X,Y,Z],-1).reshape(-1,3);F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n1) for j in range(m)];vs=np.concatenate([vs,[(0,-1.315,0),(0,1.31,0)]]);N_=len(vs);F+=[((j+1)%m,j,N_-2) for j in range(m)]+[(n1*m+j,n1*m+(j+1)%m,N_-1) for j in range(m)]
    c_=np.clip(np.concatenate([col.reshape(-1,3),col[0,:2].reshape(2,3)]),0,1);g=G();g.add([tuple(v) for v in vs.tolist()],F,'shell',[tuple(v) for v in c_.tolist()]);ob(g.mesh('karpfen'),None,r)
    def ringu(u,dr,t,c,mt='cloth'):
        x,z=_rund(u);g.tube([((x+dr)*math.cos(w),-1.3+2.6*u,(z+dr)*math.sin(w)+.05*math.sin(u*math.pi)) for w in(j/64*math.tau for j in range(64))],t,mt,c,8,closed=True)
    g=G();ringu(h0,.022,.030,'#ffffff');ringu(h1,.018,.022,'#ffffff');zx,zz=_rund(h0)
    zt=zz+.05*math.sin(h0*math.pi);ys=-1.3+2.6*h0;ob(g.mesh('bund'),None,r)
    def fl(P,c1,c2,par,M=None,rip=.016):   # Flosse aus Strahlen, wellig
        g=G();v=[];cc=[];m2=8
        for q,(a_,b_) in enumerate(P):
            a_,b_=Vector(a_),Vector(b_)
            for j in range(m2+1):u=j/m2;v.append(tuple(a_.lerp(b_,u)));x=C(c1),C(c2);cc.append(tuple(x[0][e]*(1-u)+x[1][e]*u for e in range(3)))
        L=m2+1;g.add(v,[(q*L+j,q*L+j+1,(q+1)*L+j+1,(q+1)*L+j) for q in range(len(P)-1) for j in range(m2)],'leaf',cc,False);[g.tube([a_,Vector(a_).lerp(Vector(b_),.985)],[rip,rip*.35],'shell',c1,6) for a_,b_ in P];return ob(g.mesh('flosse'),M,par)
    c1,c2='#f06a10','#ffd98a';top=lambda y:float(_rund((y+1.3)/2.6)[1])+.05*math.sin((y+1.3)/2.6*math.pi)
    fl([((.012*(-1)**q,y:=-.38+.062*q,top(y)-.05),(.05*math.sin(q*1.1),y+.20+.006*q,top(y)+.50*math.sin(.45+q*.235)**.8)) for q in range(12)],c1,c2,r)
    t=_e(T(0,1.24,.0),r);J['schwanz']=t;W=17;fl([((0,-.03,.15*(q-8)/8),(.05*math.sin(q*1.25),.50+.50*(abs(q-8)/8)**1.5,(.80*(q-8)/8))) for q in range(W)],c1,c2,t,None,.018)
    for s,nm in((-1,'L'),(1,'R')):f=_e(T(s*.55,-.46,-.24),r);J['fin'+nm]=(f,s);fl([((0,.035*q,.02*q),(s*(.66-.045*q),.22+.085*q,-.34+.10*q)) for q in range(8)],c1,c2,f,None,.014)
    # Gesicht: große Augen vorn, schwere Lider, breites Maul mit Gelenk
    J['lid']=[]
    for s in(-1,1):
        g=G();c=(s*.285,-1.005,.335);g.ell(c,(.185,.165,.205),'eye','#fffdf4',32);ob(g.mesh('auge'),None,r);e=_e(T(*c),r);J['pu'+('L' if s<0 else 'R')]=(e,c);g=G();g.ell((s*.030*-1,-.118,.0),(.100,.060,.120),'eye','#3a1a06',26);g.ell((s*.030*-1,-.150,.0),(.066,.036,.084),'eye','#050302',22);g.ell((s*.030*-1+.030,-.178,.045),(.024,.012,.028),'glow','#fff',12);ob(g.mesh('pupille'),None,e)
        li=_e(T(*c),r);J['lid'].append((li,c,s));g=G();g.lathe([(.001,.218)]+[(.200*math.sin(w),.218*math.cos(w)) for w in(.25,.5,.75,1.,1.25,1.5)]+[(.187,.008),(.17,.02)],'shell','#ff8a12',36);ob(g.mesh('lid'),T(0,0,0,0,0,0,(1,.93,1)),li)
        g=G();g.tube([(s*.14,-1.05,.60),(s*.28,-1.10,.625),(s*.43,-1.03,.585)],[.020,.032,.016],'shell','#a83204',10);b_=_e(None,r);ob(g.mesh('braue'),None,b_);J['br'+('L' if s<0 else 'R')]=(b_,s)
        g=G();g.tube([(s*.33,-1.13,-.12),(s*.50,-1.27,-.17),(s*.60,-1.24,-.34),(s*.70,-1.27,-.40)],[.034,.028,.018,.006],'shell','#e8620e',9);g.ell((s*.44,-1.01,.02),(.09,.05,.06),'skin','#ff7a6a',16);ob(g.mesh('bart'),None,r)
    for s in(-1,1):g=G();g.ell((s*.075,-1.285,.10),(.022,.014,.016),'matte','#7a2a06',10);ob(g.mesh('nase'),None,r)
    MA=_e(T(0,-1.20,-.10),r);J['maul']=MA;P=[];w=.34
    for q in range(40):a_=q/40*math.tau;x=w*math.cos(a_);z=(.045 if a_<math.pi else .175)*math.sin(a_)+.11*(x/w)**2;P.append((x,-.075+.20*(x/w)**2*.9,z))
    g=G();g.tube(P,.042,'skin','#ff6f61',12,closed=True);ob(g.mesh('lippe'),None,MA);N2=len(P);g=G();g.add([(x*.99,y+.035,z*.99) for x,y,z in P]+[(0,.02,-.02)],[((q+1)%N2,q,N2) for q in range(N2)],'matte','#3a0410');ob(g.mesh('schlund'),None,MA)
    g=G();zt=[(x:=-.27+.54*q/12,-.062+.20*(x/w)**2*.9,.030+.11*(x/w)**2) for q in range(13)];g.add([p for x,y,z in zt for p in((x,y,z),(x,y+.004,z-.058))],[(2*q,2*q+1,2*q+3,2*q+2) for q in range(12)],'shell','#ffffff');ob(g.mesh('zaehne'),None,MA);g=G();g.ell((0,-.020,-.105),(.15,.045,.050),'skin','#ff8fa0',18);ob(g.mesh('zunge'),None,MA)
    if krone_:K=_e(T(0,-.56,top(-.56)-.055,.10),r);J['krone']=K;kron(.40,K)
    if brille:
        B=_e(None,r);J['brille']=B;g=G()
        for s in(-1,1):
            c=(s*.285,-1.245,.335);g.ell(c,(.245,.030,.20),'shell','#0b0c15',34);g.tube([(c[0]+.248*math.cos(w),c[1]-.004,c[2]+.203*math.sin(w)) for w in(q/40*math.tau for q in range(40))],.026,'gold','#ffc64a',10,closed=True);g.tube([(s*.52,-1.235,.38),(s*.66,-1.0,.40),(s*.70,-.72,.38)],.022,'gold','#ffc64a',8);g.ell((c[0]-.08,c[1]-.032,c[2]+.075),(.055,.005,.035),'glow','#fff',12)
        g.tube([(-.06,-1.255,.36),(0,-1.275,.385),(.06,-1.255,.36)],.026,'gold','#ffc64a',8);ob(g.mesh('sonnenbrille'),None,B)
    return J
def karp(J,i,t,M,sch=.5,v=11.,maul=0.,lid=.25,braue=0.,blick=(0,0),fin=.45,hoch=0.,zorn=0.):
    """maul 0 = Grinsen, 1 = weit offen; sch = Schwanzschlag; hoch = Schwanz nach oben"""
    key(J['root'],i,M);key(J['schwanz'],i,T(0,1.24,0,hoch,0,sch*math.sin(t*v)))
    for nm in'LR':f,s=J['fin'+nm];key(f,i,T(s*.55,-.46,-.24,0,s*(.05+fin*math.sin(t*v*.8)),0));e,c=J['pu'+nm];key(e,i,T(*c,-blick[1]*.5,0,blick[0]*.5));b,s=J['br'+nm];key(b,i,T(0,0,.06*braue))
    for l,c,s in J['lid']:key(l,i,T(*c,zw(-.55,1.35,lid),0,0))
    key(J['maul'],i,T(0,-1.20-.03*maul,-.10-.02*maul,0,0,0,(1-.20*maul,1,1+1.3*maul)))
# ---------------- Palast mit offenem Tor ----------------
TY=-1.55;TZ=7.55   # Tormitte
def torpalast(auf=True,nachts=False):
    import bmesh
    me,tx=palace(FT)
    if auf:
        bm=bmesh.new();bm.from_mesh(me);W_=[f for f in bm.faces if abs((c:=f.calc_center_median()).x)<2.02 and -6.5<c.y<-5.42 and 4.2<c.z<9.25];bmesh.ops.delete(bm,geom=W_,context='FACES');bm.to_mesh(me);bm.free()
    r=_e(T(0,4,1));ob(me,None,r);ob(tx,T(0,-7.62,2.6,math.pi/2),r)
    if auf:
        g=G();g.add([(-1.9,-5.43,4.2),(1.9,-5.43,4.2),(1.9,-5.43,9.3),(-1.9,-5.43,9.3)],[(0,1,2,3)],'matte','#fff');o=ob(nurmat(g.mesh('innen'),neon('#ff9a3a',.55)),None,r);TO=[]
        for s in(-1,1):
            e=_e(T(s*1.92,-5.62,0),r);g=G();g.box((-s*.95,0,6.65),(1.88,.14,4.85),'wood','#a0622c',.04);[g.box((-s*(.24+.47*q),s*0-.09,6.65),(.42,.06,4.7),'wood',V('#b57238'),.03) for q in range(4)];[g.box((-s*.95,-.13,z),(1.8,.05,.26),'gold','#e9a93a',.02) for z in(5.1,8.2)];g.ell((-s*1.65,-.20,6.6),(.13,.13,.13),'gold','#ffd77a',16);ob(g.mesh('fluegel'),None,e);key(e,0,T(s*1.92,-5.62,0,0,0,s*1.95));TO.append((e,s))
        return r,TO
    return r,[]
def platz12(nah=True,laternen_=True,links=True):
    f=fountain();[ob(f,T(s*19,-17,1)) for s in(-1,1)];l=lantern()
    if laternen_:
        for k in range(24):a=k/24*math.tau+.13;ob(l,T(40.5*math.cos(a),40.5*math.sin(a),1,s=1.15))
    [ob(l,T(s*6.2,y,1,s=1.05)) for s in(-1,1) for y in(-14.5,-21.5) if links or s>0];[ob(bed_(),T(s*12.5,-15.5,1,0,0,s*.25,.62)) for s in(-1,1)]
TR_Z=lambda y:1+max(.1,4.1-.45*max(0,math.ceil((-(y-4)-8.3)/.62))) if y>-9.3 else 1.07   # Treppenhöhe bei Welt-y
def popo(J,i,t,k=1.,s=3.2,tief=0.,maul=0):   # Karpfen steckt mit dem Kopf im Tor, Po nach draußen
    w=math.sin(t*7.5);karp(J,i,t,T(.10*w*k,TY+.55-tief+.05*math.sin(t*15)*k,TZ+.06*math.sin(t*9)*k,-.06+.05*math.sin(t*11)*k,.07*math.sin(t*6.2)*k,PI_+.10*w*k,(s,s*.92,s)),.62*k,7.5,fin=.2,hoch=.12)
def zug(L_,SE,i,t,y0=-13.2,dy=.95,ruck=0.,lach=.5,xs=.46,z=1.07):
    """Tauziehen: Blick zum Palast (+y), lehnen sich nach hinten; ruck 0..1"""
    for q,J in enumerate(L_):
        s=-1 if q%2==0 else 1;y=y0-dy*q-.28*ruck;w=math.sin(t*16+q*1.7);ne=-.20-.26*ruck+.02*w;steh(J,i,t,(s*xs,y,z),PI_+s*.30,(.10+.10*ruck,.05*w,-s*.05),ne,J['gr'],0,(-1.12-.2*ruck,.22+.12*(1-ruck),0,.20),(-1.12-.2*ruck,.22+.12*(1-ruck),0,-.20),(-.42-.25*ruck,.35+.1*ruck),(.10,.30),roll=.02*w);mimik(J['F'],i,t,dict(lach=lach,oh=.35*ruck),1.,.80 if ruck<.5 else .55,(0,0),-.5*ruck)
def zugleine(A_fn,y0=-12.6,y1=-22.6,zh=2.02):   # Seil vom Schwanz zu den Händen, je Bild neu
    o=ob(bpy.data.meshes.new('tau'))
    def f(i):
        bpy.context.view_layer.update();a=A_fn();g=G();P=[a.lerp(Vector((0,y0,zh)),q/14)-Vector((0,0,.5*4*q/14*(1-q/14)*.25)) for q in range(14)]+[Vector((0,y0+(y1-y0)*q/14,zh-.05*q/14)) for q in range(15)]+[Vector((.1,y1-.35,1.5)),Vector((.15,y1-.6,1.12)),Vector((-.1,y1-1.1,1.12))];zugseil(g,P,.055);old=o.data;o.data=g.mesh('tau');bpy.data.meshes.remove(old)
    HOOK.append(f);return o
def plumps(J,i,t,p,a,q=0):   # sitzt verdutzt auf dem Po, Beine nach vorn
    w=math.sin(t*3+q);steh(J,i,t,(p[0],p[1],p[2]-.50*J['gr']),a,(-.10+.05*w,.16*w,.15*math.sin(t*1.7+q)),-.16,J['gr'],0,(.45,.25,0,-.30),(.45,.25,0,.30),(-1.45,.12),(-1.50,.20),boden=False)
def blase(tx='ICH',w=1.9,h=1.05,c='#ffffff',ct='#e3143f'):
    e=_e();g=G();pille(g,(0,0,0),w,h,'shell',c,.16);g.add([(-.50,-.05,-h/2+.06),(-.10,-.05,-h/2+.04),(-.62,-.05,-h/2-.34),(-.50,.05,-h/2+.06),(-.10,.05,-h/2+.04),(-.62,.05,-h/2-.34)],[(0,2,1),(3,4,5),(0,3,5,2),(2,5,4,1)],'shell',c,False);ob(g.mesh('blase'),None,e);ob(text(tx,FT,h*.66,.03,w-.4,ct,None,.005),T(0,-.13,-.01,PI_/2),e);return e
def sticker12():
    ST=_e();g=G();g.lathe([(.001,.0),(.80,.0),(.80,.05),(.001,.05)],'shell','#ffffff',64);ob(g.mesh('st1'),T(0,0,0,math.pi/2),ST);g=G();g.lathe([(.001,.05),(.72,.05),(.72,.065),(.001,.065)],'shell','#7a2fc0',64);g.tube([(.72*math.cos(a),.72*math.sin(a),.055) for a in(k/64*math.tau for k in range(64))],.028,'gold','#ffc64a',8,closed=True);ob(g.mesh('st2'),T(0,0,0,math.pi/2),ST);kron(.29,ST,T(0,-.20,.05,.30));[ob(text(s,FT,h_,.015,1.2,c_,None,.003),T(0,-.09,z,math.pi/2),ST) for s,h_,c_,z in(('PALAST-FEST',.20,'#ffffff',-.22),('2027',.20,'#ffe14a',-.44))];return ST
def huepfweg(t,f,h):w=(t*f)%1;return h*4*w*(1-w),(1-2*w)   # Höhe, Neigung eines Hüpfers
