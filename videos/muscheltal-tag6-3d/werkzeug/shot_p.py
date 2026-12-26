exec(open(HIER+'/vorspann6.py').read())
nachthimmel(mond=3.0);IN=insel(paths=False);X0=rad(0)*.94;L=30;XE=X0+L;ZP=1.36;meer(near=None);dorf(keep=lambda x,y:x>40 and abs(y)<46);strand((-.5,.5),14,4,lambda x,y:abs(y)<4)
XB=XE-13.   # ab hier bricht der Steg später
WEG=pier(L-13,3.4);ob(WEG,T(X0,0,0));BR=ob(pier(13,3.4),T(XB,0,0)) if SHOT!='p3' else None;XM=XE-3.2;AN=[0,1,2,3,4]
def deko_steg(par=None):
    g=G();
    for s in(-1,1):
        for q in range(4):x=.6+q*3.6;g.tube([(x,s*1.62,1.3),(x,s*1.62,4.45)],.05,'wood','#7a4c26',10)
    ob(g.mesh('masten'),None,par)
    r=[]
    for s in(-1,1):
        for q in range(3):x=.6+q*3.6;lichterkette((XB+x,s*1.62,4.4),(XB+x+3.6,s*1.62,4.4),.35,8,r=.07,k0=q)
ME=_e(T(XB,0,0));SHOT!='p3' and deko_steg(ME);[licht((XB+2.+4.2*q,.2,3.5),150,(1.,.66,.34),.35) for q in range(3)];licht((XM,-8.,4.4),520,(1.,.80,.60),1.2)
def haengt(M,par=None):   # der Haken steckt in der Frucht: Schaft geht oben hinein, die Spitze mit Widerhaken kommt daneben wieder heraus
    e=_e(M,par);h=_e(T(-.075,0,.17,0,0,0,1.5),e);ob(haken(),None,h);g=G();g.tube([(.095,0,-.085),(.078,0,-.100)],[.009,.001],'gold','#dfe3ea',8);ob(g.mesh('wh'),None,h)
    v=set(bpy.data.objects);mandarine(e,T(0,0,-.10),False,True,1.55)
    for o in set(bpy.data.objects)-v:
        if o.type=='MESH':q=o.modifiers.new('g','SUBSURF');q.levels=q.render_levels=2
    g=G();[g.lathe([(.030,-.010),(.036,.004),(.026,.009),(.015,.002)],'matte','#c95a00',16,(x,0,z)) for x,z in((-.072,-.022),(.062,-.018))];g.ell((.075,-.018,-.030),(.010,.008,.016),'shell','#ffb84a',10);ob(g.mesh('stich'),None,e);return e
AUG=Vector((-.075,0,.385))
if SHOT=='p1':    # Angel Fieber: an allen Ruten vorbei bis zum Haken mit der Mandarine
    L_=leute((0,1,2,3,4),(1,4));XX=[XE-11.6+2.15*q for q in range(5)];T1=WO('S4','da');T2=WO('S4','haken');RU=[]
    for q,J in enumerate(L_):e=_e();ob_=angel(e,2.4);RU.append((e,_e(T(0,-2.4,.96),e)))
    MD=haengt(None);PO=[_e() for _ in L_];FI_=ob(fisch(),T(0,0,-50));g=G();g.ell((0,0,0),(.07,.07,.09),'shell','#e3122e',14);[ob(g.mesh('pose'),None,PO[q]) for q in range(4)];HP=lambda t:Vector((XX[4]+.78,-3.75+.10*math.sin(t*2.2),2.12+.04*math.sin(t*3)))
    def f(i,t):
        for q,J in enumerate(L_):
            r=.05*math.sin(t*2.4+q*1.7)+(.22*max(0,math.sin(t*7))*S_(.3,.6,t)*(1-S_(1.9,2.2,t)) if q==1 else 0);sc=S_(T1,T1+.35,t);steh(J,i,t,(XX[q],-1.05,ZP),.10*math.sin(t*1.3+q),(.12-.05*sc,0,(.55*sc if q<4 else 0)+.15*math.sin(t*1.7+q)*(1-sc)),L=(-1.0+r*.4,.75,0,.30),R_=(-1.0+r*.4,.75,0,-.30));mund(J,i,t,trocken=False,lach=.8*(1-sc),oh=.8*sc,off=.9+.15*sc);key(RU[q][0],i,T(XX[q],-1.45,ZP+.92,-r-.05,0,.10*math.sin(t*1.3+q)*(q<4)+(.33 if q==4 else 0)))
            if q<4:key(PO[q],i,T(XX[q],-4.6-.3*(q%2),.05+.04*math.sin(t*3+q)-(.12*max(0,math.sin(t*7)) if q==1 else 0)))
        pe=.16*math.sin(t*2.6);key(MD,i,Matrix.Translation(HP(t)+Vector((0,0,.9)))@T(ry=pe,rx=.05*math.sin(t*1.9))@T(0,0,-.9,0,0,.25*math.sin(t*1.1)+.15))
    runde(f)
    for q in range(4):schnur(lambda q=q:RU[q][1].matrix_world.translation.copy(),lambda q=q:PO[q].matrix_world.translation+Vector((0,0,.08)))
    schnur(lambda:RU[4][1].matrix_world.translation.copy(),lambda:MD.matrix_world@AUG);gl=licht((XX[4]-.9,-5.3,2.6),75,(1.,.72,.36),.3)
    def k(u):
        t=u*(n-1)/FPS;a=S_(0.,T1+.15,t);z=S_(T2-.05,T2+.10,t);x=XX[0]-1.4+(XX[4]-XX[0]+.9)*a;E=Vector((x,-6.9+.5*a,2.45));Z=Vector((x+1.0-.6*a,-1.3-1.2*a,2.12));H=Vector((XX[4]+.66,-3.75,2.08));Z=Z.lerp(H,S_(T1-.2,T1+.45,t));E=E.lerp(H+Vector((-.35,-2.6,.12)),S_(T1-.1,T1+.8,t)*.75);E=E.lerp(H+Vector((-.10,-1.25,.03)),z);return E,Z.lerp(H,z)
    fahrt(k,29)
if SHOT=='p2':    # Zeitlupe: Cappy galoppiert über den Steg, Herzen in den Augen
    J=cappy(dicht=1.1);L_=leute((0,1,2,3),(1,));licht((XE-1.2,-1.4,3.),150,(1.,.80,.6),.5);HZ=[]
    for q in range(9):g=G();[g.ell((s*.055,0,.03),(.078,.03,.075),'shell','#ff3d78',14,(0,s*.5,0)) for s in(-1,1)];g.lathe([(.001,-.115),(.075,-.02),(.085,.01),(.001,.03)],'shell','#ff3d78',16);HZ.append(ob(nurmat(g.mesh('herz'),neon('#ff3d78',.35))))
    def f(i,t):
        x=XE-8.6+1.75*t;ph=t*6.6;g1,g2=math.sin(ph),math.sin(ph-1.1);cap(J,i,t,(x,0,ZP),math.pi/2,maul=max(spr('C5',t),.35),kopf=(-.16+.10*math.cos(ph),.10*math.sin(t*2),0),braue=1.,trau=.8,beine=(-.75*g1,-.60*g1,.85*g2,.70*g2),hop=.26*max(0,math.sin(ph+.6)),neig=.10*math.cos(ph),ohr=5,blinz=False);blatt(J,i,t,1.2)
        for q,o in enumerate(HZ):w=(t*.55+q/9)%1;key(o,i,T(x-.1-1.1*w,(-1)**q*(.30+.75*w+.12*(q%3)),ZP+1.25+1.1*w,0,0,math.pi/2+.4*math.sin(t*4+q),max(.001,1.25*math.sin(math.pi*w))))
        for q,M in enumerate(L_):s=(-1)**q;xx=XE-4.6-1.5*q;steh(M,i,t,(xx,s*1.22,ZP),(.75 if s>0 else math.pi-.75),(-.05,0,0),L=(-2.4-.3*math.sin(t*8+q),.5,0,-.2),R_=(-2.4+.3*math.sin(t*8+q),.5,0,.2));mund(M,i,t,trocken=False,ruf=.7,lach=.8,off=1.)
    runde(f);fahrt(lambda u:((XE-8.6+1.75*u*(n-1)/FPS+3.7-.5*u,-.55+.5*u,ZP+1.0),(XE-8.6+1.75*u*(n-1)/FPS,0,ZP+1.12)),30)
if SHOT=='p3':    # Riesenfisch schnappt die Mandarine und zerlegt den Steg
    F=riesenfisch();J=cappy(dicht=.7);L_=leute((0,1,2,3,4),(1,4));XX=[XE-11.6+2.15*q for q in range(5)];TG=.34;TH=WO('S5','und')-.18;H=Vector((XM-.6,-3.75,2.12));MD=haengt(None);VP=[(H.x,H.y),(H.x-.4,-.3)]
    zf=lambda t:-6.2+(H.z+3.1-1.6+4.6)*S_(0.02,TG+.05,t) if t<TG else None
    def fz(t):   # Mitte des Fischs: Wurfparabel vom Zuschnappen bis zum Aufprall
        T_=TH-TG;u=(t-TG)/T_;z0,z1=-.75,2.55;h=8.6;b=4*h-(z0-z1)*0;return z0+(z1-z0)*u+4*h*u*(1-u)
    ROL=-1.15
    def fm(t):
        if t<TG:u=(t-.02)/(TG-.02);z=-7.+6.25*max(0,u);return T(H.x,H.y,z,-math.pi/2)@T(ry=ROL)
        if t<TH:u=(t-TG)/(TH-TG);return Matrix.Translation((H.x-.6*u,H.y+3.2*u,fz(t)))@T(rx=-math.pi/2+(math.pi/2+.10)*S_(.25,1.,u)-.0,rz=.75*u)@T(ry=ROL*(1-S_(.35,.95,u)))
        w=t-TH;return Matrix.Translation((H.x-.6-.0*w,H.y+3.2-1.2*w,2.55-1.2*w-6.*w*w))@T(rx=.10+.8*w,rz=.75)
    # der ganze Steg besteht aus Einzelteilen und bricht vom Einschlag aus nach außen: Bretter, Balken, Pfeiler, Masten, Seile, Lichter
    XI=H.x-.6;TEI=[];rr=random.Random(3);R.seed(4)
    def teil(o,c,art,M0=None):TEI.append((o,Vector(c),art,M0))
    for q in range(int(13/.42)):
        yb=rr.uniform(-.55,.55);dy=R.uniform(-.06,.06);c_=V('#a4703c',.2)
        for y0,y1 in((-1.7,yb),(yb,1.7)):
            g=G();h=(y1-y0)/2;g.box((0,0,0),(.38,2*h,.12),'wood',c_,.02);[g.tube([((k-1.5)*.10,(h if y1==yb else -h)*.96,0),((k-1.5)*.11,(h if y1==yb else -h)+(.05+.10*rr.random())*(1 if y1==yb else -1)*0,.0)],[.05,.012],'wood','#d9a868',5) for k in range(4)];teil(ob(g.mesh('br')),(XB+q*.42+.2,(y0+y1)/2+dy,1.3),'brett')
    for s in(-1,1):
        for q in range(6):g=G();g.box((0,0,0),(13/6,.2,.18),'wood','#6b4322',.03);teil(ob(g.mesh('ba')),(XB+13/6*(q+.5),s*3.4*.38,1.17),'balken')
        for q in range(4):
            x=min(12.7,q*4+.3);g=G();g.tube([(0,0,-1.9),(0,0,-1.6),(0,0,1.2)],[.05,.17,.17],'wood','#7a5030',14);[g.lathe([(.18,z),(.21,z+.03),(.18,z+.06)],'cloth','#e8d7a8',12) for z in(.6,.66,.72)];teil(ob(g.mesh('pf')),(XB+x,s*1.7,.9),'pfeiler')
            if q:g=G();P=[(-2+4*w,0,(2.0-1.8*w*(1-w))-1.7) for w in[k/8 for k in range(9)]];g.tube(P,.04,'cloth','#e8d7a8',6);teil(ob(g.mesh('seil')),(XB+x-2,s*1.7,1.7),'seil')
            xm=.6+q*3.6;g=G();g.tube([(0,0,-1.57),(0,0,1.57)],.05,'wood','#7a4c26',10);teil(ob(g.mesh('ma')),(XB+xm,s*1.62,2.87),'mast')
        for q in range(3):
            v=set(bpy.data.objects);x=XB+.6+q*3.6;lichterkette((x,s*1.62,4.4),(x+3.6,s*1.62,4.4),.35,8,r=.07,k0=q)
            for o in set(bpy.data.objects)-v:bpy.context.view_layer.update();c=o.matrix_world.translation.copy();teil(o,c if c.length>1 else Vector((x+1.8,s*1.62,4.1)),'birne' if c.length>1 else 'kabel',o.matrix_world.copy())
    BEW=[]
    for o,c,art,M0 in TEI:
        dx=c.x-XI;d=abs(dx);tb=TH+.050*d+rr.uniform(0,.03);k=math.exp(-d/4.5);sg=1 if dx>0 else -1;yy=1 if c.y>0 else -1
        v=Vector((sg*(1.0+2.6*k)*rr.uniform(.5,1.3),rr.gauss(-.3,1.3),(2.4+6.8*k)*rr.uniform(.7,1.25)));om=rr.uniform(2.5,7.);ax=Vector((rr.gauss(0,.6),-sg,rr.gauss(0,.35))).normalized()
        if d<1.5 and art in('brett','balken'):v.z=rr.uniform(-6.,-3.);v.xy=Vector((rr.gauss(0,1.),rr.gauss(0,1.)))   # direkt unter dem Fisch: nach unten durchgeschlagen
        if art=='pfeiler':v=Vector((sg*(.8+1.6*k),yy*rr.uniform(.4,1.4),2.2+5.*k));om=rr.uniform(2.,3.6);ax=Vector((-yy*.5,-0+sg*1.,0)).normalized();tb+=.05
        if art=='mast':v=Vector((sg*(.6+1.5*k),yy*rr.uniform(.2,1.2),1.6+4.*k));om=rr.uniform(1.8,3.2);ax=Vector((-yy*.6,sg*1.,0)).normalized();tb+=.05
        if art in('seil','kabel'):v=Vector((sg*.5,yy*.4,.8+1.5*k));om=rr.uniform(.6,1.5);tb+=.05
        if art=='birne':v=Vector((sg*rr.uniform(0,1.2),rr.gauss(0,.8),rr.uniform(0,2.5)));tb+=.05
        zW={'pfeiler':.02,'mast':.03,'balken':.03,'brett':.05,'birne':.05}.get(art,-.4);D_=v.z**2+19.6*(c.z-zW);tl=(v.z+math.sqrt(D_))/9.8;steht_=art in('pfeiler','mast');fl=Quaternion((0,0,1),rr.random()*6.28)@(Quaternion((1,0,0),math.pi/2) if steht_ else Quaternion());BEW.append((tb,v,om,ax,tl,fl,rr.random()*6,zW))
    def steg(i,t):
        for (o,c,art,M0),(tb,v,om,ax,tl,fl,ph,zW) in zip(TEI,BEW):
            w=t-tb
            if w<0:
                e=max(0,t-TH);z=-.10*math.sin(min(1,e*9)*math.pi)*math.exp(-abs(c.x-XI)/3) if e>0 else 0
                if i<1 or t>TH-.1:key(o,i,Matrix.Translation((0,0,z))@(M0 or Matrix.Translation(c)))
                continue
            if w<tl:q=Quaternion(ax,om*w);p=c+v*w+Vector((0,0,-4.9*w*w))
            else:
                u=w-tl;q=Quaternion(ax,om*tl).slerp(fl,S_(0,.45,u));p=c+v*tl;p.xy=p.xy+v.xy*.35*(1-math.exp(-2.5*u));tief=1.1 if art=='pfeiler' else .55;p.z=zW-tief*math.exp(-3.2*u)*math.sin(min(math.pi,u*4.2))+.05*math.sin(t*2.6+ph);q=q@Quaternion((1,0,0),.06*math.sin(t*2.2+ph))
            M=Matrix.Translation(p)@q.to_matrix().to_4x4();key(o,i,M@Matrix.Translation(-c)@M0 if M0 else M)
    PL=[]
    for q in range(34):g=G();g.box((0,0,0),(rr.uniform(.05,.14),rr.uniform(.15,.5),.04),'wood',V('#c08a4e',.2),.008);x=XI+rr.gauss(0,2.);PL.append((ob(g.mesh('pl')),Vector((x,rr.uniform(-.8,.8),1.4)),Vector(((x-H.x)*.7+rr.gauss(0,1.2),rr.gauss(-1.2,3.2),rr.uniform(4.,10.))),Vector((rr.uniform(-9,9),rr.uniform(-9,9),rr.uniform(-4,4)))))
    SP=[]
    for q in range(300):
        g=G();r=.03+.13*rr.random()**2.2;g.ell((0,0,0),(r*.8,r*.8,r*1.7),'snowm','#eefaff',9);w=q<120;a=rr.random()*6.28;c=(H.x,H.y) if w else (H.x-.6+rr.uniform(-4.5,4.5),-1.6+rr.uniform(-1.6,2.4));v=rr.uniform(.6,3.2);SP.append((ob(g.mesh('gi') if q%3 else nurmat(g.mesh('gi'),wassermat())),(TG-.22) if w else TH+rr.random()*.14,Vector((c[0]+math.cos(a)*.9,c[1]+math.sin(a)*.9,.1)),Vector((v*math.cos(a),v*math.sin(a),rr.uniform(3.,8.5) if w else rr.uniform(4.,12.)))))
    def f(i,t):
        w=t-TH;M=fm(t);rf(F,i,t,M,maul=(1.25 if t<TG else 1.25*(1-S_(TG,TG+.10,t))),sch=.45,v=14,bl=.4);key(MD,i,T(*(H if t<TG else (M@Vector((0,-2.2,0)))),0,.1,0,1. if t<TG+.03 else .001));steg(i,t)
        for o,p,v,r in PL:
            if w<0:key(o,i,T(0,0,-60));continue
            z=p.z+v.z*w-4.9*w*w;tl=(v.z+math.sqrt(v.z**2+19.6*1.35))/9.8;u=min(w,tl);q=p+v*u;key(o,i,T(q.x,q.y,max(.06+.04*math.sin(t*3+p.x),z) if w<tl else .06+.04*math.sin(t*3+p.x),*( (r.x*u,r.y*u) if w<tl else (0,0)),r.z*u))
        for o,t0,p,v in SP:
            q=t-t0;z=p.z+v.z*q-4.9*q*q
            if q<0 or z<-.4:(i<0 or -.1<q<3.4) and key(o,i,T(0,0,-60,s=.001))
            else:key(o,i,T(p.x+v.x*q,p.y+v.y*q,z,s=max(.05,1-.35*q)))
        # Cappy springt ab, prallt ab, plumpst ins Wasser und treibt mit leerem Blick
        c0=Vector((H.x,-.9,ZP));u=S_(0,.36,t)
        if t<.42:P_=c0.lerp(Vector((H.x-.0,-2.5,ZP+.55)),u);cap(J,i,t,tuple(P_),0,maul=1.,kopf=(-.35,0,0),braue=1.,trau=.6,beine=(-1.2,-1.2,.9,.9),blinz=False)
        elif t<TH:q=min(1,(t-.42)/.45);P_=Vector((H.x,-2.5,ZP+.55)).lerp(Vector((H.x-3.0,-.3,ZP)),q)+Vector((0,0,1.1*math.sin(math.pi*q)));cap(J,i,t,tuple(P_),math.pi*2*q-.35*(q>=1),maul=.25,kopf=(-.55*S_(.9,1.2,t),0,.25),braue=1.,lid=0,sq=.10*math.exp(-((t-.92)*12)**2),blick=(0,.8),blinz=False)
        else:
            tl=.95;q=min(1,w/tl);z=ZP+4.6*q*(1-q)*1.6 if q<1 else 0;zw_=-.98+.06*math.sin(t*3.2);P_=Vector((H.x-3.,-.3,ZP)).lerp(Vector((H.x-1.9,-4.4,zw_)),q);cap(J,i,t,(P_.x,P_.y,P_.z+(5.2*q*(1-q) if q<1 else 0)),-.25,maul=.8*(q<1),kopf=(-.12,0,0),braue=.1,lid=.32 if q>=1 else 0,beine=(-.6,-.6,.6,.6),neig=.35*math.sin(t*9)*(q<1),blinz=False)
        blatt(J,i,t,.5)
        for k,X_ in enumerate(L_):
            s=(-1)**k
            if t<TH:up=S_(.45,.8,t);steh(X_,i,t,(XX[k]-(.9 if k==4 else 0),.55,ZP),(-.5 if k>2 else .5)*.6,(-.62*up,0,0),-.10*up,L=(-.5-1.6*up,1.2,0,-.2),R_=(-.5-1.6*up,1.2,0,.2));mund(X_,i,t,lach=0,oh=1.,off=1.1,br=.02)
            else:
                tl=.80+.07*k;q=min(1,w/tl);z=(ZP+6.6*q*(1-q)*1.5-(ZP+.62)*q*1.) if q<1 else -.70+.05*math.sin(t*3+k);xx=XX[k]+(XX[k]-H.x)*.12*q;y=.55-(3.6+.6*(k%2))*q
                if q<1:panik(X_,i,t,(xx,y,z),.3*s,k*1.4,16.,lean=.1)
                else:steh(X_,i,t,(xx,y,z),.2*s,(-.08,0,.2*math.sin(t*2+k)),L=(-1.3,.5,0,-.9+.2*math.sin(t*6+k)),R_=(-1.3,.5,0,.9-.2*math.sin(t*6+k)),boden=False)
                mund(X_,i,t,lach=0,ruf=.9*(q<1),oh=.35,angst=.7,off=1.05,br=.02)
    runde(f)
    def k(u):
        t=u*(n-1)/FPS;b=.35*math.exp(-abs(t-TH)*6)+.12*math.exp(-abs(t-TG)*9);w=t-TH;a=S_(TG,TG+.55,t);c=S_(TH-.30,TH+.05,t);z=1.8+4.9*a*(1-c);d=9.4+4.2*a-5.6*S_(TH+.45,TH+1.15,t);return (H.x-1.2+b*math.sin(t*50),-3.2-d,2.1+1.0*a+b*math.cos(t*46)),(H.x-.9*a,-1.,z-.95*S_(TH+.45,TH+1.1,t))
    fahrt(k,25)
