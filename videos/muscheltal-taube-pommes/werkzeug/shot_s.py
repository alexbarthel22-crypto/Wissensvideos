# „Die Taube will Pommes“: alle Einstellungen. Zeiten sind Sekunden ab Szenenbeginn; C0 = Beginn im Film
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read())
RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C0={};_q=0
for a_,_,m_ in RE:C0[a_]=_q/24;_q+=m_
C_=C0[SHOT];TI=json.load(open(PROJ+'/assets/voice/timings_roh.json'))
def WO(l,w):return [x['start'] for z in TI['lines'] if z['id']==l for x in z['words'] if x['display'].lower().strip('„“').startswith(w)][0]-C_
def redezeit(l,t):   # spricht Zeile l gerade?
    for z in TI['lines']:
        if z['id']==l:return any(x['start']-.02<=t+C_<=min(x['end'],x['start']+.75) for x in z['words'])
def insel_mat():
    k=insel(paths=False);m=k.data.materials[0];nt=m.node_tree;bpy.data.objects.remove(k)
    for x in nt.nodes:
        if x.type=='TEX_IMAGE':nt.links.remove(nt.nodes['Separate Color'].inputs[0].links[0]) if 0 else None;im=x.image;a=np.ones(len(im.pixels),np.float32);a.reshape(-1,4)[:,0]=0;a.reshape(-1,4)[:,2]=0;im.pixels.foreach_set(a);im.update()
        if x.type=='SEPXYZ' :pass
    return m
def blau(F_,FPS,n):   # Blaulicht am Lenker, dreht
    e=_e(T(.27,-.55,1.50),F_['root']);g=G();g.lathe([(.070,0),(.070,.03),(.062,.035)],'shell','#20242e',20);ob(g.mesh('bls'),None,e);A=[]
    for c in('#2a6bff','#0d1c4a'):g=G();g.lathe([(.058,.030),(.058,.075),(.045,.105),(.001,.115)],'glow' if c[1]=='2' else 'shell',c,20);A.append(ob(g.mesh('blk'),None,e))
    for i in range(-1,n+1):q=(i/FPS*5)%1<.5;key(A[0],i,T(s=1. if q else .001));key(A[1],i,T(s=.001 if q else 1.))
    for o in A:[setattr(kp,'interpolation','CONSTANT') for fc in fcurves(o) for kp in fc.keyframe_points]
WARM=(1.,.78,.52);HY=-103.5;SEIN=SHOT
def arme(J,i,L,R_):glied(J,i,'armL',*L);glied(J,i,'armR',*R_)
def steh(J,i,t,p,a,kopf=(0,0,0),neig=0.,s=1.,dz=0.,L=None,R_=None,bL=(0,0),bR=(0,0),roll=0.,sq=0.,boden=True):
    if boden and max(-bL[0],-bR[0])<1.25:dz+=(max(beinhoehe(*bL),beinhoehe(*bR))-.62)*s   # tiefster Fuß steht auf dem Sand
    key(J['root'],i,T(p[0],p[1],p[2]+dz,0,0,a,(s*(1+.4*sq),s*(1+.4*sq),s*(1-sq))));key(J['body'],i,T(0,0,0,neig+.010*math.sin(t*2.1),.012*math.sin(t*2.6)+roll,.02*math.sin(t*1.7)));key(J['head'],i,T(0,0,1.2,kopf[0]+.015*math.sin(t*3),kopf[1],kopf[2]));arme(J,i,L or(-.10,.16,0,.06),R_ or(-.10,.16,0,-.06));glied(J,i,'legL',*bL);glied(J,i,'legR',*bR)
def tanz(J,i,t,p,a,b,g=1.,hoch=.15,arm=0,kopf=(0,0,0)):
    """Hüpfen im Takt: in die Knie, abdrücken, strecken, weich landen; b = Taktzeit"""
    w=abs(math.sin(math.pi*b));s=math.sin(math.pi*b)*g;h=(1-w)**1.4;luft=max(0,w-.30)/.70;hk=(-.52*h-.05,.95*h+.10)
    A=[((-2.55-.30*s,.45,0,.26),(-2.55+.30*s,.45,0,-.26)),((-1.5-.9*s,1.0,0,.5),(-1.5+.9*s,1.0,0,-.5))][arm]
    steh(J,i,t,p,a+.16*s,(-.06+.10*h+kopf[0],.10*s,kopf[2]),.16*h-.05*luft,1.,hoch*luft,*A,(hk[0]-.28*luft*max(0,s),hk[1]+.55*luft*max(0,s)),(hk[0]-.28*luft*max(0,-s),hk[1]+.55*luft*max(0,-s)),.10*s)
def ich():J=human(None,'#f3c4a0','#74451f','#ffb21f','#2f4f8a',wer='m2');beuge(J);return J
def mund(J,i,t,l=None,trocken=True,off=.86,blick=(0,0),**k):
    d=dict(lach=.04 if trocken else .55);d.update(k)
    if l and redezeit(l,t):q=redet(t*1.15);d.update({a:v*(.80 if trocken else 1.) for a,v in q.items()})
    mimik(J['F'],i,t,d,1.,off,blick,k.get('br',0.))
def hand(J,s,i=None):   # Handpunkt in Welt
    bpy.context.view_layer.update();e=J['k_arm'+s][0];return e.matrix_world@Vector((.008*(-1 if s=='L' else 1),-.05,-.27))
def anhand(i,J,s,o,M):
    sc.frame_set(i);bpy.context.view_layer.update();e=J['k_arm'+s][0];key(o,i,Matrix.LocRotScale(e.matrix_world@Vector((.008*(-1 if s=='L' else 1),-.06,-.29)),None,None)@M)
PF_=['#12a594','#ff7a59','#3f8fe0','#e0508a','#f2b52e']
def aussen(nah=True,haupt=True,tuer=False,xs=(-7.6,7.6),spuren=(),feld=None):
    KETTE[0]=FT;tag();IN=insel();sandflaeche(IN,*(feld or (-6.2,6.2,HY-12.6,HY-2.05)),lambda X,Y:1.+.055*S__(HY-4.6,HY-3.9,Y),spuren=list(spuren)+spurweg(-2.7,HY-11.5,.25,9)+spurweg(2.4,HY-9.8,-.15,8));meer();H=[huettenmesh(k+3,PF_[k%5]) for k in range(4)];dorf(keep=lambda x,y:-100<y<-40 and abs(x)<60 and abs(x)>6,H=H);strand((-2.4,-.75),16,6,lambda x,y:abs(x)<12)
    HB=[Huette(T(x,HY+1.7,1,0,0,-.10*np.sign(x)),5+k,PF_[1+k],font=FT) for k,x in enumerate(xs)] if nah else [];h0=Huette(T(0,HY,1),1,font=FT) if haupt else None
    if h0:h0.auf(0,0.);tuer or key(h0.t,0,T(0,0,-9));tuer and flicken(h0.t)
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,y,1,0,0,k,.9)) for k,(x,y) in enumerate(((-4.6,HY+3.6),(4.7,HY+3.8),(-12.5,HY-.6),(12.4,HY-.4)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(2.9,8.5),HY-rr.uniform(-1.4,3.2),.99,0,0,q)) for q in range(46)]
    return h0
def strandbuehne(cx=0.):   # freie Bühne am Südstrand, Blick aufs Meer (+Y ist Insel, Kamera schaut nach -Y)
    KETTE[0]=FT;tag(az=.55,el=.62);IN=insel();meer();a=-math.pi/2;y0=-rad(a)*.93+2.4
    sandflaeche(IN,-7.5,7.5,y0-8.5,y0+8.2,lambda X,Y:1.-1.35*S__(y0-3.7,y0-7.2,Y),spuren=spurweg(-2.2,y0+6.6,math.pi-.2,8)+spurweg(2.,y0+5.8,math.pi+.15,6));return y0
def salz(c,sz,n_=500,v=3.,s=.02,t0=0.):
    r=random.Random(4);D=[(r.random(),r.random(),r.random(),r.uniform(.7,1.4)*v,r.uniform(.6,1.4)*s) for _ in range(n_)];o=ob(bpy.data.meshes.new('salz'))
    def h(f):
        t=f/24-t0;g=G()
        if t>0:
            for a,b,z,vv,w in D:
                q=c[2]+sz[2]*(1.1+z)-vv*t-1.5*t*t
                while q<c[2] and t>.4:q+=sz[2]*1.1
                if q<c[2]+sz[2]:x,y=c[0]+(a-.5)*sz[0],c[1]+(b-.5)*sz[1];g.add([(x-w,y,q),(x+w,y,q),(x,y-w,q+w),(x,y+w,q+w)],[(0,1,2),(0,1,3),(0,2,3),(1,2,3)],'snowm','#ffffff',False)
        else:g.ell((0,0,-60),.01,'matte','#fff',5)
        old=o.data;o.data=g.mesh('salz');bpy.data.meshes.remove(old)
    return h
NAMEN=['haithem.amo', 'anna_bttr_', 'flo123355', 'lilou.mgd', 'max054285', 'celi_grs', 'its_bac0n0', 'luisa_guenni', 'tahaxtr', 'marie.pr024', 'floridx_3', 'emmaabbylaw', 'vico_drks', 'enna_louise', 'wolfpfote15', 'somiiiprime', 'windyoat', 'hxt.pxline', 'insa.t_sp']
def tuerfall(t,om=2.6,al=11.,y=-3.12,y1=.45,dr=.10,th0=0.):
    """Tür kippt um die Unterkante nach innen, schlägt auf, federt kurz nach; liefert Lage und Aufschlagzeit"""
    q=math.pi/2-.028;TL=(-om+math.sqrt(om*om+2*al*(q-th0)))/al
    if t<=0:th=th0
    elif t<TL:th=th0+om*t+.5*al*t*t
    else:w=t-TL;th=q-.10*abs(math.sin(w*15))*math.exp(-w*7.5)
    k=sm(0,TL*1.25,t);return T(-TB+.025+.05*k,y+y1*k,-.115+.17*sm(.2,1.,th/q),-th,0,0)@T(TB,0,0,0,0,0)@T(0,0,0,0,0,0)@T(-TB,0,0)@T(0,0,0,0,dr*k*0,0),TL
if SHOT in('s1','s2','s10'):
    KETTE[0]=FT;tag(az=2.6,el=.50,e=4.6);sandflaeche(None,-7,7,-14.,-3.3,lambda X,Y:0*X-.06,schritt=.04,spuren=[(x_,y_,a_) for x_,y_,a_ in spurweg(.1,-9.,.0,9)]);bpy.data.objects['sand'].data.materials.append(insel_mat());g=G();g.box((0,-4.0,-.02),(2.4,1.3,.12),'wood','#c08a50',.03);ob(g.mesh('stufe'));innenraum(FT);PP=[palm(7,k) for k in(1,2)];ob(PP[0],T(-2.6,-11.,0));ob(PP[1],T(2.9,-13.,0,0,0,2.));H=huettenmesh(4,PF_[1]);ob(H,T(-5.5,-17,0,0,0,math.pi-.3));ob(H,T(4.4,-20,0,0,0,math.pi+.2))
    licht((0,.6,3.3),130,(1.,.86,.66),.7);licht((-1.8,-.9,2.4),60,(1.,.9,.8),.6);licht((1.9,-.7,2.),50,(1.,.85,.7),.6);TU=_e();ob(tuer(),None,TU)
    def splitter(t0,m=26,kraft=1.,seed=3):   # Holzsplitter aus dem Türrahmen, fallen und bleiben liegen
        rr=random.Random(seed);L_=[]
        for _ in range(m):
            g=G();l=rr.uniform(.05,.24);w=rr.uniform(.008,.024);g.tube([(0,0,0),(rr.uniform(-.01,.01),0,l*.5),(0,0,l)],[w*.6,w,.001],'wood',rr.choice(('#e0b67c','#caa06a','#12a594','#f0d2a2')),4);sg=rr.choice((-1,1));L_.append((ob(g.mesh('spl')),t0,(sg*rr.uniform(.55,.85),-3.0,rr.uniform(.4,2.)),(sg*rr.uniform(-.6,1.3)*kraft,rr.uniform(1.,4.6)*kraft,rr.uniform(-.5,3.2)*kraft),(rr.uniform(-14,14),rr.uniform(-9,9),rr.uniform(-6,6))))
        wurfteile(L_,0,n,FPS,.02)
    def staubring(t0,m=120,y0=-2.7,y1=-.7,seed=6):   # Staub und Krümel, die unter der Tür herausgepresst werden
        rr=random.Random(seed);g=G();g.ell((0,0,0),.010,'matte','#e2c79a',6);me=g.mesh('krm');L_=[]
        for _ in range(m):sg=rr.choice((-1,1));L_.append((ob(me),t0,(sg*.72,rr.uniform(y0,y1),.05),(sg*rr.uniform(.4,2.6),rr.uniform(-.6,1.6),rr.uniform(.4,2.4)),(1,1,1)))
        wurfteile(L_,0,n,FPS,.01)
if SHOT=='s1':    # HOOK: ab Bild 0 tritt Günther die Tür ein, sie kippt ins Zimmer, er stampft drauf und brüllt
    J=guenther();FE=[ob(feder_einzeln(c)) for c in('#8f9ab5','#59617c','#d9dfea')*5];rr=random.Random(3);FD=[(rr.choice((-1,1))*rr.uniform(.95,1.5),rr.uniform(-2.7,-2.2),rr.uniform(1.4,2.9),rr.random()*6,rr.uniform(.5,1.)) for _ in FE];_,TL=tuerfall(0,th0=.20);splitter(-.05,34);staubring(TL,130);TS2=WO('L1','sofort');AUF=TL+.17
    def f(i,t):
        key(TU,i,tuerfall(max(0,t)+1e-4,th0=.20)[0]);tr=1-sm(.20,AUF+.02,t);k=sm(.12,AUF+.03,t);k2=sm(TS2-.12,TS2+.06,t);st=max(0,1-abs(t-AUF-.03)/.10)
        v1=min(1,max(0,(t+.05)/.10))*max(0,1-max(0,t-.62)/.12);v2=min(1,max(0,(t-TS2+.02)/.08))*max(0,1-max(0,t-TS2-.72)/.18);sch=max(v1,v2)*(.88+.12*math.sin(t*62));zit=.022*math.sin(t*88)*max(v1,v2)
        gan(J,i,t,(0,zw(-3.98,-3.02,k)+.42*k2,zw(.0,.10,k)),math.pi,1.22,sch,.08 if sch>.3 else .44,1.,((zw(.75,.35,k)+.65*k2+.09*math.sin(t*38)*sch,.35+.35*k2),(zw(.95,.35,k)+.65*k2+.09*math.cos(t*35)*sch,.35+.35*k2)),(-.12*sch+.10*k2,zit,zit),-.24*tr+.13*sch*k,0.,0.,.07*st,(0.,-1.42*tr-.05),(0.,.10*tr))
        for o,(a,b,c,w,s_) in zip(FE,FD):v=max(0,t-.02);key(o,i,T(a*(1-math.exp(-v*5))+.12*math.sin(t*2.5+w),-3.1+(b+3.1)*(1-math.exp(-v*4)),1.4+(c-1.4)*(1-math.exp(-v*5))-.32*v,.5*math.sin(t*3+w),.6*math.cos(t*2.6+w),w+t,s_*1.2))
    runde(f);fahrt(lambda u:(Vector((zw(.50,.10,sm(.15,.8,u)),zw(.62,-.72,sm(.15,.95,u)),zw(1.30,1.62,sm(.15,.85,u))))+beben(u*n/FPS,[0.,TL,AUF+.02,TS2,TS2+.15],.085,6),(0,-3.2,zw(.98,1.36,sm(.05,.75,u)))),26)
if SHOT=='s2':    # ich, völlig ungerührt; die Tür liegt am Boden, Günther watschelt drüber; unter dem Hut wohnt ein kleiner Günther
    I=ich();J=guenther();M_=guenther();M_['root'].parent=J['head'];TM_=WO('L2b','miete');TV_=WO('L2','vermieter');key(TU,0,T(.12,-.72,.055,-math.pi/2+.012,0,0)@T(0,0,0));key(TU,0,T(.14,-1.15,.050,-math.pi/2,0,0));licht((.5,-2.3,2.5),80,(1,.93,.85),.6);FEX=[ob(feder_einzeln(c)) for c in('#8f9ab5','#59617c')]
    def f(i,t):
        k=sm(.15,1.0,t);w=(1-sm(.92,1.05,t))*sm(.1,.2,t);hu=sm(TM_-.34,TM_-.10,t)*(1-sm(TM_+.72,TM_+.86,t));sch=sm(TM_-.03,TM_+.05,t)*(1-sm(TM_+.50,TM_+.66,t))
        steh(I,i,t,(-.46,.10,0),.0,(.02*0,.05*hu,.10-.32*sm(.5,.85,t)),0.);mund(I,i,t,'L2',off=zw(.72,.80,k)+.18*hu,blick=(.28*sm(.4,.7,t),.10*hu),braue=.8*hu)
        gan(J,i,t,(zw(2.35,.66,k),.05,.095),-.20-.55*(1-k),1.06,0.,.42 if hu<.5 else .30,1.,((.12,.1),(.12+.9*hu*0,.1)),(.10*(1-hu),.06*k,.22*(1-hu)),0.,w)
        key(J['hut'],i,T(.0+.10*hu,.012,.312+.42*hu+.012*math.sin(t*40)*sch,-.07,.05+.55*hu));gan(M_,i,t+2.,(0,.01,.255+.085*hu),0,.235*max(.001,hu),sch*(.8+.2*math.sin(t*60)),.05,1.,((1.3+.35*math.sin(t*34),.3),(1.3+.35*math.cos(t*31),.3)),(-.10*sch,.03*math.sin(t*70)*sch,0),0.)
        for q,o in enumerate(FEX):u=min(1,t/(1.3+.4*q));key(o,i,T(-.62+(.42+.2*q)*math.cos(t*4+q*3)*(1-.4*u),-.62-.2*q,2.45-(1.3+.4*q)*u,.25,.5*(1-u)*math.sin(t*7),1.2+q))
    runde(f);fahrt(lambda u:((.16+.08*u,-3.55+.45*u,1.62),(.20,0,zw(.98,1.22,sm(.4,.75,u)))),28)
if SHOT=='s3':    # Taler weggeschlagen
    H0=aussen();I=ich();J=guenther();M_=ob(taler(.15));Y0=HY-5.0;TS=WO('L3','geld')+.06;licht((-1.6,Y0-3.,3.),90,(1,.93,.85),.7);licht((0,HY-.3,2.5),70,WARM,.5)
    def f(i,t):
        steh(I,i,t,(-.62,Y0,1),.42,(0,0,.28),.0,1.,0.,None,(-1.42,.35,0,.18) if t<TS+.1 else (zw(-1.42,-.5,sm(TS+.1,TS+.35,t)),.35,0,.10));mund(I,i,t,'L3',off=.8,blick=(.25,0));w=sm(TS-.20,TS-.08,t);h=sm(TS-.05,TS+.05,t);gan(J,i,t,(.68,Y0+.1,1),-.42,1.18,0.,.44,1.,((.95*w-.75*h+.15,.2+1.15*w),(.12,.05)),(.05,0,-.15-.3*h),0.)
    runde(f)
    for i in range(-1,n+1):
        t=i/FPS
        if t<TS:anhand(max(0,i),I,'R',M_,T(.02,-.05,-.12,math.pi/2,0,.35))
        else:u=t-TS;key(M_,i,T(-.25+.9*u,Y0-.55-5.5*u,1.92+2.2*u-3.5*u*u,1.6+14*u,9*u,0))
    fahrt(lambda u:((.05,Y0-3.95+.15*u,2.28),(.03,Y0,1.98)),32)
if SHOT=='s4':    # Günther inhaliert Pommes
    H0=aussen(nah=True);J=guenther();TT_=tuete(FT,24);Y0=HY-5.2;PO=[ob(pomm(.42,.055,k)) for k in range(16)];licht((-1.6,Y0-2.6,3.1),95,(1,.93,.85),.7);TP=WO('L3','günther')
    TA=[.16+.085*k for k in range(16)]
    def f(i,t):
        a=sm(.05,.2,t);sch=a*(.55+.45*math.sin(t*36)) if t<1.45 else 0;gan(J,i,t,(.05,Y0,1),.0,1.3,sch,.0 if a>.5 else .4,.1,((.35,1.25),(.35,1.25)),(-.22*a+.05*math.sin(t*36)*a,.0,.0),0.);key(TT_,i,T(.05,Y0-.62,1.74+.02*math.sin(t*30)*a,-.1,0,0,.92))
        for k,(o,t0) in enumerate(zip(PO,TA)):
            u=(t-t0)/.17
            if u<0 or u>1:key(o,i,T(0,0,-30,s=.001))
            else:p=Vector((.05+.10*math.sin(k*2.4),Y0-.62,2.35)).lerp(Vector((.05,Y0-.40,2.63)),u);key(o,i,T(p.x,p.y-.10*math.sin(u*math.pi),p.z+.22*math.sin(u*math.pi),-1.1*u,.6*math.sin(k)*(1-u),0,1-.5*max(0,u-.7)/.3))
    runde(f);fahrt(lambda u:((.05,Y0-2.75+.35*u,2.42),(.05,Y0,2.34)),33)
if SHOT=='s5':    # endlose Rechnung
    H0=aussen();J=guenther();I=ich();Y0=HY-4.7;W=1.5;L_=6.6;o=ob(bpy.data.meshes.new('rolle'));TR=.10;licht((-2,Y0-3.,3.4),110,(1,.93,.85),.7)
    TX=[('RECHNUNG',.30,'#1d2433',1.0),('KARTOFFEL-LUFT   40',.15,'#4a5266',1.75),('MOND-BLICK   60',.15,'#4a5266',2.20),('ATMEN   300',.15,'#4a5266',2.65),('400',1.05,'#d3203a',3.55),('POMMES',.44,'#d3203a',4.35)];TO=[(_e(),y) for _,_,_,y in TX]
    for (s,gr,c,y),(e,_) in zip(TX,TO):ob(text(s,FT,gr,.004,1.32,c),T(),e)
    P0=Vector((.45,Y0-.55,1.95))
    def weg(s):   # vom Flügel zum Boden, dann auf die Kamera zu
        if s<.95:u=s/.95;return Vector((.45-.40*u,Y0-.55-.35*u,1.95-.895*u**1.3))
        return Vector((.05,Y0-.90-(s-.95),1.055+.004*math.sin(s*9)))
    def h(fr):
        t=fr/24;l=.55+L_*sm(TR,TR+.80,t);g=G();m=46;vs=[]
        for q in range(m+1):p=weg(l*q/m);vs+=[(p.x-W/2,p.y,p.z),(p.x+W/2,p.y,p.z)]
        g.add(vs,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(m)],'cloth','#fffdf4');e=weg(l);r=.05+.15*(1-sm(TR,TR+.80,t));g.tube([(e.x-W/2,e.y-r*.5,e.z+r),(e.x+W/2,e.y-r*.5,e.z+r)],r,'cloth','#f3ecd8',20);old=o.data;o.data=g.mesh('rolle');bpy.data.meshes.remove(old)
    HOOK.append(h)
    def f(i,t):
        l=.55+L_*sm(TR,TR+.80,t);gan(J,i,t,(.45,Y0,1),-.05,1.22,0.,.42,.9,((.35,1.05),(.35,1.05)),(.12,0,.12),.02);steh(I,i,t,(-1.02,Y0-.1,1),.25,(.30,0,.35),.10);mund(I,i,t,'L3',off=1.,blick=(.1,-.25),oh=.45 if not redezeit('L3',t) else 0)
        for (s,gr,c,y),(e,_) in zip(TX,TO):q=weg(y+.55);key(e,i,T(q.x,q.y,q.z+.012,0,0,0) if l>y+.75 else T(0,0,-30,s=.001))
    runde(f);fahrt(lambda u:((.05,Y0-zw(6.3,7.0,sm(0,.7,u)),zw(2.7,3.9,sm(0,.7,u))),(.05,Y0-zw(1.4,3.3,sm(0,.7,u)),zw(1.35,1.0,sm(0,.7,u)))),29)
if SHOT=='s6':    # alle schwimmen in Muschel-Talern
    H0=aussen(nah=True);me=taler(.17);Y0=HY-5.4;rr=random.Random(8);berg=lambda r:1.25*math.exp(-(r/1.25)**2)
    for q in range(620):a=rr.random()*6.28;r=2.9*math.sqrt(rr.random());ob(me,T(r*math.cos(a),Y0+r*math.sin(a)*.8,1.02+berg(r)*rr.uniform(.86,1.02),rr.uniform(-.7,.7),rr.uniform(-.7,.7),rr.random()*6))
    for q in range(330):w=rr.random()**1.5;ob(me,T(rr.uniform(-2.7,2.7),Y0-1.9-3.6*w,1.025,rr.uniform(-.16,.16),rr.uniform(-.16,.16),rr.random()*6))
    g=G();vs=[(2.7*q/12*math.cos(a),2.15*q/12*math.sin(a),berg(2.7*q/12)*.93) for q in range(13) for a in[k/40*math.tau for k in range(40)]];g.add(vs,[(q*40+k,q*40+(k+1)%40,(q+1)*40+(k+1)%40,(q+1)*40+k) for q in range(12) for k in range(40)],'gold','#ffb32e');ob(g.mesh('berg'),T(0,Y0,1.0))
    NA=NAMEN[:6];PS=[(-1.72,-.75,.25),(1.72,-.70,-.25),(-2.0,1.0,.3),(2.0,1.05,-.3),(-.95,1.9,.1),(0,.18,0)];JJ=[]
    for k,(x,y,a) in enumerate(PS):p=PAL[(k*3+1)%len(PAL)];J=human(None,*p,k%2==1);JJ.append(J);tafel(J,NA[k],FI,1.).location.z=2.45 if k in(2,3) else 1.99;J['tw']=1
    FL=[(ob(me),rr.uniform(-3,3),rr.uniform(-3.6,1.9),rr.random()*3.6,rr.uniform(2.6,4.2),rr.uniform(3,9),rr.random()*6) for _ in range(80)];licht((0,Y0-4.,3.6),170,(1,.9,.7),.9)
    def f(i,t):
        for k,(J,(x,y,a)) in enumerate(zip(JJ,PS)):tanz(J,i,t,(x,Y0+y,1.0+(berg(math.hypot(x,y))*.93-.55 if k==5 else .0)),a,t*2.1+k*.37,1.,.02 if k==5 else .16,k%3==2);mimik(J['F'],i,t,dict(lach=.9,auf=.45+.3*math.sin(t*9+k)),1.,.95)
        for o,x,y,z,v,w,q in FL:h=(z*1.6+4.-v*t)%4.6;key(o,i,T(x,Y0+y,1.15+h,t*w+q,t*w*.6,q))
    runde(f);fahrt(lambda u:((zw(-1.0,.8,sm(0,1,u)),Y0-zw(7.7,6.9,u),zw(2.6,2.3,u)),(0,Y0,2.12)),28)
if SHOT=='s7':    # ich hab eine Kartoffel
    H0=aussen();I=ich();K=kartoffel();Y0=HY-5.6;TK=WO('L4','ich');licht((-1.3,Y0-2.6,2.9),75,(1,.93,.85),.6);g=G();[g.tube([(.24*math.sin(a+q)*math.cos(b),.24*math.cos(a+q),.24*math.sin(a+q)*math.sin(b)) for q in[k/14*5 for k in range(15)]],.008,'straw','#b88a4a',5) for a,b in[(R.random()*6,R.random()*6) for _ in range(26)]];BU=ob(g.mesh('busch'))
    def f(i,t):
        k=sm(TK-.05,TK+.28,t);steh(I,i,t,(0,Y0,1),.0,(zw(.16,-.02,k),0,zw(-.25,.0,sm(.2,.5,t))),0.,1.,0.,(-.12,.15,0,.05),(zw(-.80,-1.36,k),zw(.40,.42,k),0,zw(.12,.16,k)));mund(I,i,t,'L4',trocken=t<TK,off=.72 if t<TK else .95,blick=(0,0),**(dict(lach=.85) if t>TK else {}));key(BU,i,T(-3.2+4.2*t,Y0+1.7,1.25+.16*abs(math.sin(t*7)),0,t*8,0))
        key(K['maul'],i,T(0,-.134,-.045,s=(1.,1,.5+.7*sm(TK+.35,TK+.5,t))))
    runde(f)
    for i in range(0,n+1):anhand(i,I,'R',K['root'],T(-.03,-.06,.16,0,.10*math.sin(i/24*9),.05,.92))
    fahrt(lambda u:((.18,Y0-zw(3.5,2.7,sm(.35,.62,u)),2.28),(.13,Y0,zw(2.12,2.17,u))),33)
HITS=[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)]
if SHOT in('sh1','sh2'):    # HUSS HUSS HUSS: Kartoffel dribbeln, bei jedem Schlag spritzen Pommes
    H0=aussen(nah=SHOT=='sh2');I=ich();K=kartoffel();OFF=0. if SHOT=='sh1' else 1.94;Y0=HY-5.9;rr=random.Random(5);AN=[h-OFF for h in HITS];PX_=.46;PY_=Y0-.42;licht((-1.8,Y0-2.8,2.7),110,WARM,.6)
    def ball(t):   # Höhe: am Boden genau auf dem Schlag, dazwischen Wurfbogen zur Hand
        v=[a for a in AN if a<=t];w=[a for a in AN if a>t];a=v[-1] if v else AN[0]-.35;b=w[0] if w else a+.5;u=(t-a)/(b-a);return (4*u*(1-u))**.75*min(.66,.40+.7*(b-a)),min(t-a,b-t)
    TE=[];PO=[pomm(.46,.060,k) for k in range(8)]
    for h in AN:
        if h>-.2:
            for q in range(9 if SHOT=='sh1' else 14):a=rr.random()*6.28;v=rr.uniform(.8,2.6);TE.append((ob(rr.choice(PO)),h,(PX_,PY_,1.12),(v*math.cos(a),v*math.sin(a)*.8,rr.uniform(3.2,6.4)),(rr.uniform(-12,12),rr.uniform(-9,9),rr.uniform(-5,5))))
    wurfteile(TE,0,n,FPS)
    if SHOT=='sh2':
        LG=[ob(rr.choice(PO)) for _ in range(420)];LP=[]
        for q,o in enumerate(LG):a=rr.random()*6.28;r=1.5*math.sqrt(rr.random());hz=1.9*max(0,1-(r/1.55)**1.4);LP.append((q/420,T(-1.35+r*math.cos(a),Y0+1.35+r*math.sin(a)*.8,1.03+hz*rr.uniform(.55,1.),rr.uniform(-1.8,1.8),rr.uniform(-1.8,1.8),rr.random()*6)))
        G_=guenther();ZU=[(1.72,1.0,-.35),(2.05,2.3,-.4)];ZJ=[]
        for k,p in enumerate(ZU):J=human(None,*PAL[(k*2+3)%len(PAL)],k%2==0);tafel(J,NAMEN[6+k],FI).location.z=2.5 if k else 1.99;ZJ.append(J)
        for o,(q,M) in zip(LG,LP):
            t0=AN[6]+(AN[11]-AN[6])*max(0,(q-.35)/.65) if q>.35 else -1
            for i in(-1,*[k for k in range(0,n+1) if abs(k/24-t0)<.3]):
                t=i/24;u=min(1,max(0,(t-t0)/.16)) if t0>=0 else 1;key(o,i,Matrix.Translation((0,0,1.4*(1-u)))@M@T(s=max(.001,u)))
    def f(i,t):
        z,d=ball(t);s_=max(0,1-d/.05);key(K['root'],i,T(PX_,PY_,1.20+z-.05*s_,3*math.sin(t*3),0,.3*math.sin(t*9),(1.05*(1+.30*s_),1.05*(1+.30*s_),1.05*(1-.38*s_))));key(K['maul'],i,T(0,-.134,-.045,s=(1.2,1,1.5)))
        w=min(1,z/.66);tief=1-w;steh(I,i,t,(0,Y0+.02,1),.16,(-.20-.06*w,.03*math.sin(t*5),-.18),.40+.10*tief,1.,0.,(-.45+.16*math.sin(t*6),1.05,0,.42),(-.62-.34*w,.24+.52*w,0,-.06),(-.92-.08*tief,1.28+.12*tief),(-.42-.08*tief,1.10+.12*tief));mund(I,i,t,None,off=.84,blick=(-.05,-.25),angst=.35,oh=.85*max(0,1-d/.09))
        if SHOT=='sh2':
            gan(G_,i,t,(.75,Y0+1.75,1),-.12,1.2,0.,.40,.7,((.15,.9),(.15,.9)),(.16*max(0,1-d/.09),0,.1));
            for k,(J,(x,y,a)) in enumerate(zip(ZJ,ZU)):an(J,i,t,(x,Y0+y,1),a,kopf=(.20*max(0,1-d/.09),0,.2));mimik(J['F'],i,t,dict(lach=0,oh=.8),1.,1.)
    runde(f)
    if SHOT=='sh1':fahrt(lambda u:(Vector((zw(-.55,.85,sm(0,1,u)),Y0-2.65,1.42))+beben(u*n/FPS,AN,.03,12),(.12,Y0-.1,1.62)),29)
    else:fahrt(lambda u:(Vector((zw(.4,-.2,u),Y0-zw(4.6,6.0,sm(0,1,u)),zw(2.3,2.75,u)))+beben(u*n/FPS,AN,.04,12),(.32,Y0+.5,1.95)),28)
def haufen(cx,cy,R0,Hh,nn,seed=3,z0=1.03):
    rr=random.Random(seed);PO=[pomm(.46,.060,k) for k in range(8)]
    for _ in range(nn):a=rr.random()*6.28;r=R0*math.sqrt(rr.random());hz=Hh*max(0,1-(r/R0)**1.4);ob(rr.choice(PO),T(cx+r*math.cos(a),cy+r*math.sin(a)*.8,z0+hz*rr.uniform(.55,1.),rr.uniform(-1.8,1.8),rr.uniform(-1.8,1.8),rr.random()*6))
def naschkartoffel(sc_=1.):
    K=kartoffel();P=ob(pomm(.26,.055,5),None,K['root']);return K,P
def nasche(K,P,i,t,p,a,s=1.,kau=1.,rest=1.,dx=0.,dz=0.,hop=0.):   # Pommes steckt im Mund, wird kürzer
    m=.5+.5*math.sin(t*17);key(K['root'],i,T(p[0],p[1],p[2]+hop,0,.03*math.sin(t*8.5)*kau,a,(s*(1+.025*m*kau),s*(1+.025*m*kau),s*(1-.035*m*kau))));key(K['maul'],i,T(0,-.136,-.045,s=(1.25-.3*m*kau,1,.75+.55*m*kau)));kblick(K,i,dx,dz);L=.13*rest;key(P,i,T(.0,-.150-L*.80,-.050-.03*rest+.006*m*kau,math.pi/2+.22,0,0,max(.001,rest)))
if SHOT=='s8':    # Pommes 399 … und die letzte?
    H0=aussen(nah=False);I=ich();K,PK=naschkartoffel();P1=ob(pomm(.50,.066,3));Y0=HY-5.8;haufen(-.2,Y0+1.75,2.2,2.3,760);TS=WO('L5','wo');licht((-1.5,Y0-2.6,3.),90,(1,.93,.85),.6);SW=G();SW.ell((0,0,0),(.012,.008,.018),'spray','#dff6ff',10);SW=SW.mesh('tr')
    def f(i,t):
        k=sm(.05,.35,t);q=sm(1.30,1.62,t);steh(I,i,t,(0,Y0,1),0,(-.10*k*(1-q)+.12*q,0,zw(.12,-.35+.6*sm(1.75,2.1,t),q)),.05,1.,0.,(-.15-.5*q,.35+.9*q,0,.10+.12*q),(-2.55*k-.2,.25,0,-.12));mund(I,i,t,'L5',off=zw(.96,.80,q),blick=(.1-.4*q+.5*sm(1.75,2.1,t),.12-.3*q),lach=.45*(1-q),angst=.2+.4*q);nasche(K,PK,i,t,(-.72,Y0-.25,1.20),.30,1.05,1.,1.,.2,.0)
    runde(f);[ob(SW,T(x,-.247-.012*q,z),I['head']) for q,(x,z) in enumerate(((-.13,.42),(.10,.45),(.165,.30)))]
    for i in range(0,n+1):anhand(i,I,'R',P1,T(0,-.02,.16,.15,.10,.2))
    fahrt(lambda u:((.0,Y0-zw(4.4,3.1,sm(0,.7,u)),2.05),(-.04,Y0,zw(2.20,2.18,u))),31)
if SHOT=='s9':    # dramatischer Zoom: Kartoffel kaut
    H0=aussen(nah=False);K,PK=naschkartoffel();Y0=HY-5.6;haufen(.5,Y0+1.9,2.0,1.9,620);licht((-.9,Y0-2.2,2.5),46,(1,.93,.85),.5);TW=WO('L5','wo');TE_=TI['lines'][[z['id'] for z in TI['lines']].index('L5')]['end']-C_;STO=[TE_+.12,TE_+.52,TE_+.92]
    def f(i,t):
        kau=1-sm(STO[0]-.05,STO[0]+.02,t);nasche(K,PK,i,t,(0,Y0,1.205),0.,1.,kau,1.,zw(.75*math.sin(t*2.2),.0,sm(STO[0],STO[0]+.08,t))+(-1.05*sm(STO[1]+.16,STO[1]+.22,t)+1.05*sm(STO[2]-.02,STO[2]+.04,t)),0.)
    runde(f)
    def ka(u):
        t=u*(n-1)/FPS;st=sum(t>=x for x in STO);d=(2.55-.30*sm(0,STO[0],t),1.55,1.05,.72)[st]-.02*(t if st else 0);h=(1.62,1.42,1.34,1.30)[st];return Vector((.05*(3-st),Y0-d,h))+beben(t,STO,.035,12),(0,Y0-.1,(1.42,1.27,1.255,1.250)[st])
    fahrt(ka,33)
    for i in range(1,n+1):   # harte Sprünge der Kamera, kein Gleiten zwischen den Stufen
        if any((i-1)/FPS<x<=i/FPS for x in STO):[setattr(kp,'interpolation','CONSTANT') for fc in fcurves(co) for kp in fc.keyframe_points if abs(kp.co[0]-(i-1))<.1]
if SHOT=='s9b':   # KARTOFFEL! Das war dein Cousin!
    H0=aussen(nah=False);I=ich();K,PK=naschkartoffel();Y0=HY-5.7;haufen(.2,Y0+1.9,2.2,2.2,700);licht((-1.3,Y0-2.4,2.9),85,(1,.93,.85),.6);TD=WO('L5b','das')
    def f(i,t):
        s1=sm(-.02,.10,t);q=sm(TD-.18,TD+.12,t);z_=.03*math.sin(t*46)*(1-q)
        steh(I,i,t,(-.10,Y0,1),.10*q,(.02+.20*q,z_,.05+.32*q),-.10+.30*q,1.,0.,(-1.36*(1-q)*s1-.75*q,2.02*(1-q)+.9*q,-.50*(1-q),.34*(1-q)+.1*q),(-1.36*(1-q)*s1-1.32*q,2.02*(1-q)+.10*q,.50*(1-q),-.34*(1-q)+.02),(-.30*q,.55*q),(-.12*q,.38*q));mund(I,i,t,'L5b',trocken=False,off=1.,blick=(.10*q,-.25*q),lach=0.,angst=.9,br=.02)
        nasche(K,PK,i,t,(.62,Y0-.42,1.205+.0),-.35+.9*q*0,1.05,1.,1.,-.9,.75)
    runde(f);fahrt(lambda u:(Vector((zw(.02,.12,u),Y0-zw(1.95,3.35,sm(.30,.52,u)),zw(2.36,2.15,sm(.3,.52,u))))+beben(u*n/FPS,[.02,.2,.4],.03,9),(zw(-.08,.14,sm(.3,.52,u)),Y0,zw(2.42,2.05,sm(.3,.52,u)))),33)
if SHOT=='s9c':   # Lecker.
    H0=aussen(nah=False);K,PK=naschkartoffel();Y0=HY-5.6;haufen(.5,Y0+1.9,2.0,1.9,620);licht((-.9,Y0-2.2,2.5),46,(1,.93,.85),.5);TL_=WO('L5c','lecker')
    def f(i,t):
        r=1-sm(-.02,TL_-.0+.02,t);re_=redezeit('L5c',t);nasche(K,PK,i,t,(0,Y0,1.205+.05*max(0,math.sin(min(1,max(0,(t-TL_-.45)/.16))*math.pi))),0.,1.,1. if t<TL_ else 0.,r,0.,.0+.1)
        if t>=TL_:key(K['maul'],i,T(0,-.136,-.045,s=(1.45-.3*re_,1,.45+1.0*re_*(.5+.5*math.sin(t*30)))))
    runde(f);fahrt(lambda u:((.0,Y0-zw(1.05,.92,u),1.36),(0,Y0-.1,1.262)),33)
if SHOT=='s10':    # es klingelt: die angelehnte Tür kippt einfach um, dahinter der Fisch mit Blaulicht
    F_=fischglas(FT);I=ich();TO_=WO('L6','ein')-.50;licht((.4,-4.6,2.6),90,(1,.93,.85),.6);_,TL=tuerfall(0,1.2,7.,th0=.05);staubring(TO_+TL,110);blau(F_,FPS,n)
    def f(i,t):
        key(TU,i,tuerfall(t-TO_,1.2,7.,th0=.05-.012*math.sin(t*70)*(t<.5)*(t>.05))[0]);k=sm(TO_+TL*.55,TO_+TL+.35,t);fan(F_,i,t,(.0,zw(-5.0,-4.15,k),-.0),math.pi,.80,0.,.0);steh(I,i,t,(1.02,-.55,0),math.pi+.45,(0,0,0),0.,1.);mimik(I['F'],i,t,dict(lach=0),1.,.8)
    runde(f);fahrt(lambda u:(Vector((-.30,zw(.9,-1.35,sm(.42,.92,u)),zw(1.72,1.50,sm(.42,.92,u))))+beben(u*n/FPS,[TO_+TL],.05,8),(.03,-3.8,zw(1.02,1.30,sm(.42,.92,u)))),27)
if SHOT=='s11':    # Finanzfisch mit Krabben-Bodyguards, dann ganz nah
    H0=aussen(nah=False);F_=fischglas(FT);KA=[krabbe(),krabbe()];Y0=HY-5.;licht((-.9,Y0-2.4,3.5),95,(1,.95,.9),.35);TB2=WO('L6','bodyguards');T7=WO('L7','sind');TV=WO('L7','versteuert');blau(F_,FPS,n);k1=T7-.10
    def f(i,t):
        a=.5+.5*math.sin(t*27);an_=sm(TB2-.10,TB2+.20,t);fan(F_,i,t,(0,Y0,1),.0,1.,a if redezeit('L7',t) else .05,.10*math.sin(t*3),.02*math.sin(t*8));j=max(0,1-abs(t-TV-.95)/.12)
        for q,(K,sg) in enumerate(zip(KA,(-1,1))):kra(K,i,t,(sg*zw(2.9,.86,an_),Y0-.30,1+.10*abs(math.sin(t*16))*(1-an_)*(an_>0)),-sg*(.18+.9*(1-an_)),1.10,q*1.7,.25+.55*sm(TB2+.25,TB2+.4,t)*(1-sm(k1,k1+.2,t)))
    runde(f);tt=(n-1)/FPS;fahrt(lambda u:((.10,Y0-zw(zw(5.7,5.3,u),1.80,(k:=sm(k1-.05,k1+.55,u*tt)))-0*k,zw(1.95,2.92,k)),(.0,Y0-.56*k,zw(1.95,2.88,k))),35)
if SHOT=='s12':    # Moment …
    H0=aussen(nah=False);I=ich();K=kartoffel();F_=fischglas(FT);G_=guenther();Y0=HY-5.8;haufen(-1.9,Y0+2.2,1.7,1.7,420);licht((-1.2,Y0-2.4,2.9),80,(1,.93,.85),.6);TH_=WO('L8','heute');blau(F_,FPS,n);KA=krabbe()
    def f(i,t):
        k=sm(.15,.45,t);steh(I,i,t,(0,Y0,1),0,(.02,0,zw(-.55,0.,k)),0.,1.);mund(I,i,t,'L8',off=.86+.14*sm(TH_-.1,TH_+.2,t),blick=(zw(-.3,0,k),0));fan(F_,i,t,(-1.22,Y0+.85,1),.30,1.,.0);gan(G_,i,t,(1.15,Y0+.85,1),-.28,1.15,0.,.40,.5,((.1,.1),(.1,.1)),(0,0,zw(-.1,.35,sm(.5,.8,t))));key(K['root'],i,T(.42,Y0-.35,1.20,0,0,-.15,1.05));key(K['maul'],i,T(0,-.134,-.045,s=(.7,1,.4)));kblick(K,i,-.8,.7);kra(KA,i,t,(-.62,Y0-.30,1),.25,.95,.5,.1)
    runde(f);fahrt(lambda u:((.0,Y0-zw(4.2,2.15,sm(.30,1.,u)),zw(2.2,2.42,u)),(0,Y0,zw(2.05,2.40,sm(.3,1.,u)))),30)
if SHOT=='s13':    # Kalender: FREITAG
    tag();g=G();g.box((0,.35,2.2),(9,.2,9),'matte','#fff0d6',.02);[g.box((q*.9,.24,2.2),(.86,.03,9),'wood',V('#c9925a',.08),.01) for q in range(-5,6)];g.box((0,.14,2.2),(2.0,.08,2.6),'matte','#ffffff',.03);g.box((0,.08,3.22),(2.0,.10,.56),'matte','#e3202f',.03);[g.tube([(x,.08,3.42),(x,-.02,3.55),(x,.12,3.62)],.030,'gold','#ffc64a',8) for x in(-.7,-.35,0,.35,.7)];ob(g.mesh('kal'));M=T(rx=math.pi/2);ob(text('DEZEMBER',FT,.30,.004,1.7,'#ffffff'),T(0,.025,3.20)@M);TF=WO('L8','freitag')
    A=_e();ob(text('25',FT,1.05,.01,1.5,'#e3202f'),T(0,.085,2.42)@M,A);W_=_e();ob(text('FREITAG',FT,.46,.05,1.75,'#1d2433',None,.008),M,W_);B=_e();g=G();g.box((0,0,-1.02),(1.9,.012,1.98),'cloth','#fffdf6',.004);ob(g.mesh('blatt'),None,B);ob(text('24',FT,1.05,.004,1.5,'#1d2433'),T(0,-.012,-.62)@M,B);ob(text('DONNERSTAG',FT,.30,.004,1.7,'#5a6478'),T(0,-.012,-1.5)@M,B);licht((-1.5,-3,4),160,(1,.95,.88),.6)
    def f(i,t):
        u=max(0,t-(TF-.22));key(B,i,T(-.9*u-2.2*u*u,.07-2.8*u,2.93+.9*u-2.*u*u,-2.6*u,1.3*u,.5*u));k=min(1,max(0,(t-TF+.04)/.10));key(W_,i,T(0,.07-1.6*(1-k),1.32,0,-.035,0,max(.001,(1+1.9*(1-k))*(k>0))))
    runde(f);fahrt(lambda u:(Vector((.0,zw(-3.9,-3.3,sm(0,1,u)),2.3))+beben(u*n/FPS,[TF+.05,TF+.55,TF+.80,TF+1.05,TF+1.25],.07,6),(0,0,2.08)),34)
BEAT=60/128
def takt(t):return (t+C_-C0['s14'])/BEAT
def wipp(t):return abs(math.sin(math.pi*takt(t)))
def spritzer(P,t0,nn=170,v0=(4,11),seed=2,r=.09):
    rr=random.Random(seed);g=G();g.ell((0,0,0),r,'spray','#e8fbff',8);me=g.mesh('tropf')
    for _ in range(nn):
        o=ob(me);a=rr.random()*6.28;v=rr.uniform(*v0);w=rr.uniform(.8,4.2);s=rr.uniform(.4,1.9)
        for i in range(-1,n+1):
            t=i/FPS-t0
            if t<0:
                if i<0 or t>-.1:key(o,i,T(0,0,-50,s=.001))
                continue
            z=.2+v*t-4.9*t*t
            if z<-.5:key(o,i,T(0,0,-50,s=.001));break
            key(o,i,T(P[0]+(1.1+w*t)*math.cos(a),P[1]+(1.1+w*t)*math.sin(a),z,s=(s,s,s*1.3)))
def oma():
    O=human(None,'#f3c9a8','#dcdce4','#b58be0','#6f4f8f',wer='f2');beuge(O);g=G()
    for s in(-1,1):x,z,r=.098,.262,.066;g.tube([(s*x+r*math.cos(a),-.266+.05*abs(s*x+r*math.cos(a)),z+r*math.sin(a)) for a in[q/24*math.tau for q in range(24)]],.0075,'shell','#3a2a5a',8,closed=True);g.tube([(s*(x+r),-.252,z),(s*.215,-.05,z+.02)],.006,'shell','#3a2a5a',6)
    g.tube([(-.034,-.268,z+.01),(0,-.278,z+.018),(.034,-.268,z+.01)],.007,'shell','#3a2a5a',6);ob(g.mesh('brille'),None,O['head']);du=huelle([((0,.10,.55),(.115,.11,.10))],.012,4);du.materials.clear();du.materials.append(mat('cloth'));faerb(du,C('#c8c8d2'));fell(du,9000,lambda p:.018+0*p[:,0],lambda p:np.stack([-(p[:,1]-.10),p[:,0],.3+0*p[:,0]],1),lambda p,rg:(np.array(C('#d6d6e0'))*rg.uniform(.75,1.2,len(p))[:,None],np.ones(len(p),bool)),O['head'],.0016,3);ob(du,None,O['head'])
    return O
def tanzarm(b,ph=0.):s=math.sin(math.pi*b+ph);return (1.75+.5*s,.6+.5*s),(1.75-.5*s,.6-.5*s)
if SHOT in('s14','s15','s16'):
    y0=strandbuehne();HOOK.append(salz((0,y0-3 if SHOT!='s14' else y0-9,.8),(16,14,9),700,3.2,.032,.25 if SHOT=='s14' else -2.));licht((0,y0+5,4.4),240,(1,.92,.82),.9);PP=[palm(7.5,k) for k in(1,2)];[ob(PP[k%2],T(x,y,.9,0,.12*np.sign(x),k)) for k,(x,y) in enumerate(((-5.2,y0-1.2),(5.4,y0-1.),(-7.4,y0+1.2),(7.6,y0+1.4)))]
    P_=papafrita()
if SHOT in('s14',):bpy.context.view_layer.update()
if SHOT=='s14':    # Papa Frita bricht aus dem Meer
    PYY=y0-15.;spritzer((0,PYY+1.5,0),.10,260,(7,21),2,.17);spritzer((0,PYY+2.5,0),.32,150,(4,13),5,.15);I=ich();K=kartoffel();G_=guenther()
    def f(i,t):
        u=max(0,t-.08);k=1-math.exp(-u*6.5)*math.cos(u*7);b=takt(t);A,B=tanzarm(b);pan(P_,i,(0,PYY,zw(-21,-3.4,k)),math.pi,7.4,.45+.55*wipp(t),.10*math.sin(math.pi*b)*sm(.5,.8,t),0.,(A[0]*min(1,k),A[1]),(B[0]*min(1,k),B[1]),(0,0),(0,0),0.,.10*(1-wipp(t))*sm(.5,.8,t))
        steh(I,i,t,(-.75,y0+1.6,1),math.pi+.1,(-.25,0,0),-.14,1.,0.,(-.5,.9,0,.3),(-.5,.9,0,-.3),(-.25,.45),(-.10,.35));gan(G_,i,t,(.85,y0+1.7,1),math.pi-.1,1.2,.0,.1,0.,((.6*sm(.2,.4,t),.1),(.6*sm(.2,.4,t),.1)),(-.25,0,0));key(K['root'],i,T(.05,y0+2.0,1.2+.25*abs(math.sin(t*10)),0,0,math.pi,1.1))
    runde(f);fahrt(lambda u:(Vector((zw(.4,-.2,u),y0+zw(7.6,6.9,u),1.75))+beben(u*n/FPS,[.10,.3,.5],.12,6),(0,y0-8,zw(3.2,5.6,sm(0,.4,u)))),21)
if SHOT=='s15':    # alle tanzen
    I=ich();G_=guenther();F_=fischglas(FT);KK=[kartoffel()];JJ=[];XX=[(-2.0,-.9),(2.1,-.8),(-2.75,-2.6),(2.85,-2.5),(-1.35,-3.0),(1.45,-3.0)]
    for k,(x,y) in enumerate(XX):J=human(None,*PAL[(k*3+2)%len(PAL)],k%2==0);tafel(J,NAMEN[9+k],FI).location.z=(1.99,2.55,3.05)[k//2];JJ.append(J)
    def f(i,t):
        b=takt(t);w=wipp(t);s=math.sin(math.pi*b);A,B=tanzarm(b);pan(P_,i,(0,y0-6.6,.3),math.pi,2.75,.35+.65*w,.13*s,0.,A,B,(.25*max(0,s),.5*max(0,s)),(.25*max(0,-s),.5*max(0,-s)),.35*w,.12*(1-w))
        tanz(I,i,t,(-.95,y0+.6,1),math.pi,b,1.,.15,0);mimik(I['F'],i,t,dict(lach=1.,auf=.35+.5*w),1.,.95)
        gan(G_,i,t,(.10,y0+.75,1),math.pi-.3*s,1.22,.25+.75*w,.15,0.,((1.5+.6*s,.2),(1.5-.6*s,.2)),(-.10,.25*s,0),0.,0.,.17*w,.07*(1-w));fan(F_,i,t,(1.28,y0+.55,1+.10*w),math.pi+.35*s,.92,w,0.,.10*s);key(KK[0]['root'],i,T(-.42,y0+1.75,1.2+.45*w,0,.35*s,math.pi+s,1.15*(1-.0)));key(KK[0]['maul'],i,T(0,-.134,-.045,s=(1.2,1,.6+.9*w)))
        for k,(J,(x,y)) in enumerate(zip(JJ,XX)):tanz(J,i,t,(x,y0+y,1),math.pi,b,1. if k%2 else -1.,.16,k%3==1);mimik(J['F'],i,t,dict(lach=1.,auf=.3+.5*w),1.,.95)
    runde(f);fahrt(lambda u:((zw(-1.0,.9,sm(0,1,u)),y0+zw(7.0,7.8,u),zw(2.1,2.7,u)),(0,y0-1.4,zw(2.6,3.0,u))),27)
if SHOT=='s16':    # Oma übertreibt
    O=oma()
    JJ=[];XX=[(-1.45,-1.2),(1.5,-1.1),(-2.35,-3.0),(2.4,-3.0)]
    for k,(x,y) in enumerate(XX):J=human(None,*PAL[(k*3+5)%len(PAL)],k%2==1);tafel(J,NAMEN[(15+k)%len(NAMEN)],FI).location.z=2.95 if k>1 else 1.99;JJ.append(J)
    TS_=1.62;g=G();rr=random.Random(3);KR=[]
    for q in range(11):
        a=q/11*6.28;P=[Vector((.35*math.cos(a),.35*math.sin(a),0))]
        for k in range(7):a+=rr.uniform(-.45,.45);P.append(P[-1]+Vector((math.cos(a),math.sin(a),0))*.42)
        g.tube(P,[.020*(1-k/9) for k in range(8)],'matte','#5a3a20',6)
    RI=ob(g.mesh('riss'))
    def f(i,t):
        b=takt(t);w=wipp(t);s=math.sin(math.pi*b);A,B=tanzarm(b);pan(P_,i,(0,y0-6.6,.3),math.pi,2.75,.35+.65*w,.13*s,0.,A,B,(0,0),(0,0),.3*w,.12*(1-w))
        sp=sm(.95,1.12,t);u=(t-1.05)/(TS_-1.05);h=1.9*4*u*(1-u) if 0<u<1 else 0;ld=max(0,1-abs(t-TS_-.05)/.12);v=1-sp
        steh(O,i,t,(0,y0+.9,1),math.pi+.35*s*v+(6.283*sm(1.05,TS_,t)),(-.05,.15*s*v,0),.0,1.05,.15*w*v+h-.16*ld,(-2.6-.35*s*v,.5,0,.2),(-2.6+.35*s*v,.5,0,-.2),(-.5*max(0,s)*v-1.1*(h>.3)-.7*ld,.7*max(0,s)*v+1.7*(h>.3)+1.2*ld),(-.5*max(0,-s)*v-1.1*(h>.3)-.7*ld,.7*max(0,-s)*v+1.7*(h>.3)+1.2*ld),.12*s*v,.10*ld);mimik(O['F'],i,t,dict(lach=1.,auf=.5+.4*w),1.,.98)
        for k,(J,(x,y)) in enumerate(zip(JJ,XX)):tanz(J,i,t,(x,y0+y,1),math.pi,b if t<TS_ else 1.5,1. if k%2 else -1.,.16*(t<TS_));key(J['root'],i,J['root'].matrix_basis if t<TS_ else T(x,y0+y,1+(.9*4*max(0,(t-TS_)/.6)*(1-max(0,(t-TS_)/.6)) if TS_<t<TS_+.6 else 0),0,0,math.pi));mimik(J['F'],i,t,dict(lach=1.,auf=.3+.5*w) if t<TS_ else dict(lach=0,oh=1.),1.,1.)
        key(RI,i,T(0,y0+.9,1.0+.012,0,0,0,(max(.001,1.6*sm(TS_,TS_+.12,t)),)*2+(1,)))
    runde(f);TE_=[];SK=G();SK.ell((0,0,0),.028,'matte','#e9c98f',7);SK=SK.mesh('korn');[TE_.append((ob(SK),TS_,(.3*math.cos(a),y0+.9+.3*math.sin(a),1.05),(v*math.cos(a),v*math.sin(a),rr.uniform(2,6)),(1,1,1))) for a,v in[(rr.random()*6.28,rr.uniform(.8,3.6)) for _ in range(190)]];wurfteile(TE_,0,n,FPS,1.0);fahrt(lambda u:(Vector((.1,y0+zw(6.8,6.0,u),zw(1.85,1.6,u)))+beben(u*n/FPS,[TS_,TS_+.1,TS_+.2],.20,6),(0,y0+.2,zw(2.15,2.45,u))),29)
def mond(z0=0.,r0=60.):
    m,N_,b,o=newmat('mond');P=N_.n('ShaderNodeTexCoord').outputs['Object'];q=N_.noise(P,.35,8);v=N_.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':.42});kr=N_.ss(v.outputs[0],.10,.34);kr2=N_.ss(N_.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':1.5}).outputs[0],.08,.30);N_.set(b,'Base Color',N_.mix(N_.math('MULTIPLY',kr,N_.ss(q,.2,.8)),hx('#8a8c9c'),hx('#d6d8e4')));N_.set(b,'Roughness',.95);h=N_.math('ADD',N_.math('MULTIPLY',kr,1.),N_.math('ADD',N_.math('MULTIPLY',kr2,.25),N_.math('MULTIPLY',N_.noise(P,5.,6),.12)));N_.set(b,'Normal',N_.bump(h,.9,.35));g=G();g.ell((0,0,-r0),r0,'stone','#fff',220);me=nurmat(g.mesh('mond'),m);ob(me,T(0,0,z0))
def all_():
    himmel((.002,.003,.012),(.004,.006,.024),(.008,.010,.04),.55,-2.4,(1.,.95,.88),4.2,stren=1.,ge=0.,clouds=1.4,stars=5.)
def erde(p,r):
    m,N_,b,o=newmat('erde');P=N_.n('ShaderNodeTexCoord').outputs['Object'];q=N_.noise(P,1.4/r*3,7);w=N_.noise(P,2.4/r*3,8);c=N_.mix(N_.ss(q,.50,.54),hx('#1467b8'),hx('#4c9a48'));c=N_.mix(N_.ss(w,.52,.66),c,(.95,.97,1.));N_.set(b,'Base Color',c);N_.set(b,'Roughness',.6);N_.set(b,'Emission Color',c);N_.set(b,'Emission Strength',.18);g=G();g.ell((0,0,0),r,'stone','#fff',90);ob(nurmat(g.mesh('erde'),m),T(*p,.4,.3,0))
if SHOT in('s17','s18'):
    KETTE[0]=FT;all_();mond();rr=random.Random(5);g=G()
    for _ in range(420):x,y=rr.uniform(-9,9),rr.uniform(-9,6);r=rr.choice((.012,.02,.03,.05,.09));g.ell((x,y,-(x*x+y*y)/120+r*.3),(r*rr.uniform(.8,1.4),r,r*.7),'stone',rr.choice(('#9a9cab','#7f8190','#c9cbd8')),8,(rr.random(),rr.random(),rr.random()*3))
    ob(g.mesh('geroell'))
if SHOT=='s17':    # Jetzt sind wir bei Elon Musk. Auf dem Mond.
    erde((-7.5,46,19),7.5);HU=Huette(T(-3.0,3.4,-.12,0,.10,.30),1,font=FT);HU.auf(0,0);flicken(HU.t);ob(rakete(),T(3.1,4.6,-.2,0,0,.2,.92));A_=astronaut(FT);I=ich();O=oma();G_=guenther(True);K=kartoffel();PO=[ob(pomm(.5,.07,k)) for k in range(26)];PD=[(rr.uniform(-5,5),rr.uniform(-1.5,5),rr.uniform(1.6,6),rr.random()*6,rr.uniform(-1,1)) for _ in PO];TJ=WO('L9','jetzt');TE=WO('L9','elon');TM=WO('L9','mond');licht((-2,-6.2,3.4),210,(1,.94,.88),.8);licht((1.6,-4.,2.4),60,(.85,.9,1.),.6);BL=G();BL.tube([(0,0,-.35),(.02,0,.30),(0,0,.62)],.012,'shell','#d5dae6',6);ST=_e();ob(BL.mesh('stiel'),None,ST);SB=G();SB.box((0,0,.78),(.62,.03,.36),'matte','#ffffff',.02);ob(SB.mesh('schild'),None,ST);ob(text('ELON',FT,.21,.006,.54,'#e0263c'),T(0,-.020,.705,math.pi/2),ST)
    def f(i,t):
        k=sm(TJ-.15,TJ+.35,t);e_=sm(TE-.25,TE+.15,t);hp=lambda ph,m=.16:m*abs(math.sin(t*2.3+ph))
        steh(I,i,t,(-.52,-2.7,-.03),0,(0,0,zw(.22,-.30*e_,k)),0.,1.,.10*k*(.6+.4*math.sin(t*2)),(-.35,.3,0,.18*k),(-.35,.3,0,-.18*k),(-.12*k,.25*k),(-.05*k,.35*k),0.,0.,False);mund(I,i,t,'L9',off=zw(.72,.86,e_),blick=(zw(.2,.35,e_),0))
        steh(O,i,t,(-1.28,-2.45,-.03),.10,(0,0,.1),0.,1.,.16*k*(.6+.4*math.sin(t*2+1)),(-2.4,.4,0,.35),(-.4,.5,0,-.15),(-.2*k,.4*k),(-.1*k,.3*k),0.,0.,False);mimik(O['F'],i,t,dict(lach=.95,auf=.35),1.,.95,(-.1,0))
        gan(G_,i,t,(1.75,-1.3,-.03+.35*k*(1+.2*math.sin(t*2))),-.30,1.0,.0,.38,.8,((.35,.1),(.35,.1)),(0,.10*k,0));key(K['root'],i,T(-.02,-3.05,.32+.55*k+.05*math.sin(t*3),.3*k*t,.35*k*t,-.1,1.05));kblick(K,i,.5,.3)
        wk=math.sin(t*10);steh(A_,i,t,(.72,-2.55,-.03),-.18,(0,.06*math.sin(t*5),.05),0.,1.,hp(.4)*k,(-.25,.35,0,.14),(-2.15,.35+.30*wk,0,-.62),(-.1,.2),(-.05,.25),0.,0.,False);mimik(A_['F'],i,t,0.)
        for o,(x,y,z,a,b) in zip(PO,PD):key(o,i,T(x+.2*math.sin(t+a),y,z+.15*math.sin(t*1.2+a),a+b*t,a*2+b*t*.7,a))
    runde(f)
    ST.matrix_basis=T(1.27,-2.80,.10,0,.05,-.12,1.15)
    tt=(n-1)/FPS;fahrt(lambda u:((zw(zw(-.85,.36,(k:=sm(TJ-.10,TJ+.45,u*tt))),.25,(q:=sm(TE+.4,TM+.3,u*tt))),zw(zw(-5.0,-6.1,k),-8.7,q),zw(1.55,1.75,q)),(zw(zw(-.85,.36,k),.12,q),-2.6,zw(1.32,2.15,q))),zw(31,31,0))
if SHOT=='s18':    # Mond: Miete. Der Astronaut hebt die Hände
    erde((-13,60,24),8.5);HU=Huette(T(0,0,-.05),1,font=FT);flicken(HU.t);G_=guenther(True);A_=astronaut(FT);licht((0,-1.2,1.9),55,(1.,.75,.45),.4);licht((-1.8,-6.,2.6),120,(.80,.88,1.),.7);TM=WO('L10','miete')
    for i in range(-1,n+1):HU.auf(i,-1.75*sm(.0,TM+.12,i/FPS))
    def f(i,t):
        s=max(0,min(1,(t-TM)/.12))*max(0,1-(t-TM-.75)/.2) if t>TM else 0;gan(G_,i,t,(-.12,zw(-1.55,-2.78,sm(.02,TM+.15,t)),.06),0,1.02,s*(.35+.25*math.sin(t*22)),.22,.85,((.12,.12),(.12,.12)),(.06,.0,.25*sm(TM-.1,TM+.2,t)));h=sm(TM+.10,TM+.38,t);steh(A_,i,t,(.93,-3.95,-.13),-.30,(.0,0,-.25+.2*h),-.06*h,1.,.05*h,(-.2-2.0*h,.3+.5*h,0,.10+.50*h),(-.2-2.0*h,.3+.5*h,0,-.10-.50*h));mimik(A_['F'],i,t,0.)
    runde(f);fahrt(lambda u:((.25,zw(-9.2,-6.9,sm(0,1.,u)),zw(1.7,1.5,u)),(.30,-2.4,zw(1.65,1.45,sm(0,1,u)))),31)
if SHOT=='s19':    # rausgeworfen, Hütte ist frei
    H0=aussen(tuer=True);I=ich();G_=guenther();K=kartoffel();Y0=HY-3.0;licht((-1.7,HY-9.6,3.2),120,(1,.93,.85),.7);B,TX=schild('dein.name',FI,w=2.3,sz=.36) if 0 else (None,None);S1=_e();b,t1=schild('Kartoffel-WG',FI,w=2.35,sz=.32);ob(b,None,S1);ob(t1,T(0,-.06,.72,math.pi/2),S1);t2=text('@dein.name',FI,.36,.012,2.1,'#d3203a');ob(t2,T(0,.13,.72,math.pi/2,0,math.pi),S1);g=G();g.box((0,.10,.72),(2.35,.03,.56),'matte','#fff3b8',.01);ob(g.mesh('rs'),None,S1);MT=G();MT.box((0,0,.02),(1.02,.72,.05),'straw','#8a5a30',.015);MT=ob(MT.mesh('matte'));TF_=WO('L11','frei');TH2=WO('L11','folg')
    for i in range(-1,n+1):t=i/FPS;H0.auf(i,-1.9*(1-math.exp(-max(0,t-.02)*22))+1.9*sm(.72,.88,t))
    def f(i,t):
        k=1-math.exp(-max(0,t-.06)*4.6);y=zw(HY-1.85,HY-6.35,k);auf_=0.;zi=.06*max(0,1-t/.7)*math.sin(t*40);key(MT,i,T(-.35*k,y,1.05,0,0,.18*k));w=sm(TH2-.1,TH2+.15,t);wk=math.sin(t*11)*w
        steh(I,i,t,(-.35*k,y+.10,1.05-.50),.18*k,(-.05,.03*math.sin(t*3),0),-.10-.12*(1-k),1.,zi,(-.35-.9*(1-k),.35+.5*(1-k),0,.35),(-.35-.9*(1-k)-1.85*w,.35+.6*w+.35*wk,0,-.35*(1-.5*w)),(-1.52,.10+.10*(1-k)),(-1.46,.16));mund(I,i,t,'L11',trocken=False,off=.96,blick=(0,.04),lach=.55)
        gan(G_,i,t,(0,HY-1.2-1.15*sm(.03,.15,t)+1.3*sm(.36,.68,t),1.10),0,1.02,0.,.4,.9,((.2,1.4*max(0,1-t/.3)),(.2,1.4*max(0,1-t/.3))),(0,0,0));d=sm(TF_-.12,TF_+.22,t);key(S1,i,T(1.50,HY-4.1,1.,0,0,-.18+math.pi*d,.80));key(K['root'],i,T(-1.17,HY-5.35,1.2+.22*abs(math.sin(t*7))*sm(TH2,TH2+.1,t),0,.1*math.sin(t*7),.25,1.12));key(K['maul'],i,T(0,-.134,-.045,s=(1,1,.5+.6*w)))
    runde(f);fahrt(lambda u:((zw(.5,.42,u),HY-zw(11.4,10.6,sm(0,1,u)),zw(2.35,2.15,u)),(.42,HY-4.6,zw(2.05,1.95,u))),30)
if SHOT=='s20':    # Und bring Pommes mit.
    H0=aussen(tuer=True);G_=guenther();K=kartoffel();TU_=n/FPS-.30;licht((-1.2,HY-6.6,3.),90,(1,.93,.85),.6);TT_=tuete(FT,0);TB_=WO('L11','und')
    for i in range(-1,n+1):t=i/FPS;H0.auf(i,-1.9*sm(.02,.28,t)+1.9*sm(TU_,TU_+.10,t))
    def f(i,t):
        gan(G_,i,t,(0,zw(HY-1.1,HY-2.95,sm(.20,.48,t))+1.75*sm(TU_-.30,TU_-.07,t),1.10),0,1.02,0.,.42,.8,((.25,1.15),(.25,1.15)),(.04,.22*sm(.75,.95,t),0));key(TT_,i,T(.0,zw(HY-1.1,HY-2.95,sm(.20,.48,t))-.52+1.75*sm(TU_-.30,TU_-.07,t),1.62,.0,0,0,.8));u=sm(.45,.70,t);key(K['root'],i,T(0,zw(HY-1.5,HY-3.36,sm(.20,.48,t))+1.75*sm(TU_-.30,TU_-.07,t),1.31+.0*u,0,0,0,1.0));key(K['maul'],i,T(0,-.134,-.045,s=(.8,1,.45)))
    runde(f);fahrt(lambda u:(Vector((.12,HY-zw(7.0,6.0,sm(0,1,u)),2.15))+beben(u*n/FPS,[TU_+.08],.09,9),(.08,HY-2.8,1.98)),32)
