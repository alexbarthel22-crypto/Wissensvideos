# „Tag 5“: alle Einstellungen. Zeiten sind Sekunden ab Szenenbeginn; C0 = Beginn im Film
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
WARM=(1.,.78,.52);HY=-103.5
def arme(J,i,L,R_):glied(J,i,'armL',*L);glied(J,i,'armR',*R_)
def steh(J,i,t,p,a,kopf=(0,0,0),neig=0.,s=1.,dz=0.,L=None,R_=None,bL=(0,0),bR=(0,0),roll=0.,sq=0.,boden=True):
    if boden and max(-bL[0],-bR[0])<1.25:dz+=(max(beinhoehe(*bL),beinhoehe(*bR))-.62)*s   # tiefster Fuß steht auf dem Sand
    key(J['root'],i,T(p[0],p[1],p[2]+dz,0,0,a,(s*(1+.4*sq),s*(1+.4*sq),s*(1-sq))));key(J['body'],i,T(0,0,0,neig+.010*math.sin(t*2.1),.012*math.sin(t*2.6)+roll,.02*math.sin(t*1.7)));key(J['head'],i,T(0,0,1.2,kopf[0]+.015*math.sin(t*3),kopf[1],kopf[2]));arme(J,i,L or(-.10,.16,0,.06),R_ or(-.10,.16,0,-.06));glied(J,i,'legL',*bL);glied(J,i,'legR',*bR)
def tanz(J,i,t,p,a,b,g=1.,hoch=.15,arm=0,kopf=(0,0,0)):
    """Hüpfen im Takt: in die Knie, abdrücken, strecken, weich landen; b = Taktzeit"""
    w=abs(math.sin(math.pi*b));s=math.sin(math.pi*b)*g;h=(1-w)**1.4;luft=max(0,w-.30)/.70;hk=(-.52*h-.05,.95*h+.10)
    A=[((-2.65-.30*s,.25,0,-.40),(-2.65+.30*s,.25,0,.40)),((-1.5-.9*s,1.0,0,.5),(-1.5+.9*s,1.0,0,-.5))][arm]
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

NAMEN=['haithem.amo', 'anna_bttr_', 'flo123355', 'lilou.mgd', 'max054285', 'celi_grs', 'its_bac0n0', 'luisa_guenni', 'tahaxtr', 'marie.pr024', 'floridx_3', 'emmaabbylaw', 'vico_drks', 'enna_louise', 'wolfpfote15', 'somiiiprime', 'haithem.amo', 'hxt.pxline', 'insa.t_sp']
# echte Avatar-Farben aus dem Spiel
def dilara(blau=False):return human(None,'#6a4128','#c96a2a','#1f6fd0' if blau else '#3fa0e8','#2b3a67',True,wer='f1')
def luisa(blau=False):return human(None,'#f3c9a0','#e0b860','#1f6fd0' if blau else '#8a5a44','#2b3a67',True,wer='f2')
def buddy():return human(None,'#8a5633','#6b3f1d','#f4a51c','#2b3a67',wer='m1')
_sch=schuerze
def schuerze(J,col='#ffffff'):_sch(dict(body=J['rumpf']),col)
def tf(J,name,z=1.99):e=tafel(J,name,FI);e.location.z=z;return e
def strohdorf(feld=(-7.5,7.5,-13.2,-1.2),spuren=(),keep=None,sonne=True):
    if sonne:tag()
    IN=insel();sandflaeche(IN,feld[0],feld[1],HY+feld[2],HY+feld[3],lambda X,Y:1.+.055*S__(HY-4.6,HY-3.9,Y),spuren=list(spuren)+spurweg(-2.7,HY-11.5,.25,9)+spurweg(2.4,HY-9.8,-.15,8));meer();dorf(keep=keep or (lambda x,y:-98<y<-40 and abs(x)<60));strand((-2.4,-.75),16,6,lambda x,y:abs(x)<12)
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,y,1,0,0,k,.9)) for k,(x,y) in enumerate(((-5.4,HY+4.2),(5.2,HY+3.9),(-12.5,HY-.6),(12.4,HY-.4)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(3.2,8.8),HY-rr.uniform(-1.6,2.6),.99,0,0,q)) for q in range(44)]
def ladenplatz(name,art,dorf_=True):
    tag();IN=insel(paths=False);meer()
    if dorf_:dorf(keep=lambda x,y:-92<y<-40 and abs(x)<60)
    c={'meer':('#cfd3da','#dfe3e8'),'fris':('#ffc9dd','#fff0f6'),'mode':('#e9d9c6','#f6eadb')}[art];fliesen(-6.4,6.4,HY-9.6,HY,1.03,*c);PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k*1.7,.95)) for k,(x,y) in enumerate(((-5.9,1.2),(6.0,1.4),(-8.2,-3.),(8.4,-2.5)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(6.6,9.5),HY-rr.uniform(-1.6,8),.99,0,0,q)) for q in range(50)];licht((-2.2,HY-6.,3.6),110,(1,.93,.85),.8);return geschaeft(T(0,HY,.99),name,FI,art)
def wolke(P,t0,n_=22,seed=1,c='#ffffff',r=.30,dauer=.55,spr=1.2):   # Puff beim Verwandeln
    rr=random.Random(seed);g=G();[g.ell((r*.62*math.cos(a)*math.cos(b_),r*.62*math.sin(a)*math.cos(b_),r*.62*math.sin(b_)),r*rr.uniform(.42,.66),'matte',c,14) for a,b_ in[(rr.random()*6.28,rr.uniform(-1.2,1.4)) for _ in range(11)]];me=g.mesh('puff')
    for q in range(n_):
        o=ob(me);d=Vector((rr.gauss(0,1),rr.gauss(0,.7),rr.gauss(.2,1))).normalized()*rr.uniform(.5,1.)*spr;s0=rr.uniform(.6,1.2)
        for i in range(-1,n+1):
            u=(i/FPS-t0)/dauer
            key(o,i,T(P[0]+d.x*(1-(1-u)**3),P[1]+d.y*(1-(1-u)**3),P[2]+d.z*(1-(1-u)**3),0,0,q,max(.001,s0*(1-u)**.7*min(1,u*9))) if 0<=u<1 else T(0,0,-50,s=.001))
def sterne(P,t0,m=26,seed=3,v=3.2):
    rr=random.Random(seed);L_=[]
    for q in range(m):g=G();c=REGEN[q%6];g.box((0,0,0),(.07,.012,.07),'cloth',c,.004);a=rr.random()*6.28;L_.append((ob(g.mesh('kf')),t0,P,(v*rr.uniform(.3,1)*math.cos(a),-abs(v*.5*rr.random()),rr.uniform(2.,5.)),(rr.uniform(-15,15),rr.uniform(-9,9),rr.uniform(-9,9))))
    wurfteile(L_,0,n,FPS)
def umzieh(L_,i,t,ZT,stell):   # L_ Figuren, ZT Wechselzeiten; nur eine ist sichtbar
    k=sum(t>=z for z in ZT)
    for q,J in enumerate(L_):
        stell(J,q,q==k)
        if q!=k:weg_(J,i)
        J['_v']=1
# ---------------- „Deine Hütte“: neue Bauteile ----------------
import inspect,figuren3d as F3
def huetteoffen(dome=False,seed=1):
    """Hütte mit echter Türöffnung, warmem Innenraum und schwenkbarem Türblatt -> (Wand, Dach, Tür)"""
    q=inspect.getsource(F3.hut);k=q.index("    for q in range(5):g.box(((q-2)*.19,-1.86,.95)");e=q.index("    for sg in(-1,1):g.tube([(sg*.56,-1.9,.1)");q=q[:k]+q[e:]
    k=q.index("    for k in range(18):");e=q.index("    for sg in(-1,1):\n        g.tube([(sg*1.15,-2.55,0)");q=q[:k]+q[e:]
    q=q.replace("g.lathe([(1.68,.1),(1.68,1.95)],'win','#ffffff',28,sm=True)","innen(g)").replace("def hut(","def hut2(")
    def innen(g):
        for j in range(56):
            a0,a1=[(j+z)/56*math.tau-math.pi/2 for z in(0,1)];am=(j+.5)/56*math.tau;d=abs(((am+math.pi)%math.tau)-math.pi)
            if d<.34:continue
            g.add([(1.68*math.cos(a),1.68*math.sin(a),z) for z in(.1,1.95) for a in(a0,a1)],[(0,1,3,2)],'win' if abs(d-.95)<.24 else 'matte','#ffffff' if abs(d-.95)<.24 else '#b98652',False)
        g.lathe([(.001,.19),(1.7,.19)],'wood','#a87442',32);g.lathe([(.001,.20),(.75,.20),(.78,.205)],'cloth','#d9695a',32);g.box((.0,1.25,.62),(1.25,.55,.12),'wood','#8a5a2c',.02);[g.box((sg*.5,1.25,.38),(.1,.45,.4),'wood','#7a4c26',.02) for sg in(-1,1)]
        g.ell((-.35,1.2,.80),(.11,.11,.13),'shell','#35b6c9',14);[g.tube([(-.35,1.2,.88),(-.35+.10*math.cos(u),1.2+.06*math.sin(u),1.18)],.010,'leaf','#4f9a35',5) for u in(0,1.3,2.6,3.9,5.2)];[g.box((.05+.09*u,1.2,.80),(.07,.22,.26),'cloth',('#e0508a','#3f8fe0','#f2b52e','#12a594')[u],.01) for u in range(4)]
        g.ell((0,.2,1.72),(.13,.13,.13),'glow','#ffd9a0',14);g.box((0,1.60,1.35),(.62,.04,.42),'matte','#fff3dc',.02);g.box((0,1.58,1.35),(.52,.04,.32),'shell','#4fb7d8',.01)
    ns=dict(F3.__dict__);ns['innen']=innen;exec(q,ns);w,d=ns['hut2'](dome,seed,True);g=G()
    for u in range(5):g.box((.09+u*.19,0,.95),(.18,.07,1.5),'wood',V(('#3f9b62'),.1),.02)
    for z in(.5,1.4):g.box((.47,-.05,z),(.9,.04,.09),'wood','#2f7549',.015)
    g.ell((.85,-.10,.95),.045,'gold','#ffcf5a',12);g.ell((.85,.08,.95),.045,'gold','#ffcf5a',12)
    return w,d,g.mesh('tuerblatt')
def hoffen(dome,seed,x,y,auf=1.9,HM=None):   # fertige Hütte an Ort und Stelle; liefert Türgelenk
    w,d,t=HM or huetteoffen(dome,seed);r=_e(T(x,y,1));ob(w,None,r);ob(d,None,r);e=_e(T(-.47,-1.80,0,0,0,-auf),r);ob(t,None,e);licht((x,y-.1,2.35),70,(1,.74,.44),.18);return e
def tuerkey(e,i,w):key(e,i,T(-.47,-1.80,0,0,0,-w))
def geh(J,i,t,p,a,ph,k=1.,**w):   # ruhiger Gang, ein Doppelschritt = 2*pi
    def b(q):return(-.44*k*math.sin(q),.10+.80*k*max(0,math.cos(q))**1.6)
    steh(J,i,t,p,a,(-.03,0,-.06*k*math.sin(ph)),.03,1.,0.,(.42*k*math.sin(ph),.32,0,.05),w.get('R_') or (-.42*k*math.sin(ph),.32,0,-.05),b(ph),b(ph+math.pi),.025*k*math.sin(ph))
def wink(t,v=11.):return(-2.55,.55+.30*math.sin(t*v),0,.20+.16*math.sin(t*v))
def qualm():   # weiche Rauch-/Staubballen
    def f(m,n,b,o,P):
        fr=n.n('ShaderNodeLayerWeight',i={'Blend':.5}).outputs['Facing'];w=n.n('ShaderNodeObjectInfo').outputs['Color'];se=n.n('ShaderNodeSeparateColor',i={0:w}).outputs;q=n.ss(n.noise(P,3.2,5),.25,.75);al=n.math('MULTIPLY',n.math('MULTIPLY',n.ss(fr,.95,.25),n.math('MULTIPLY_ADD',q,.7,.3)),se[0]);n.set(b,'Base Color',n.mix(se[1],(.62,.48,.32),(.20,.17,.16)));n.set(b,'Roughness',1.);tr=n.n('ShaderNodeBsdfTransparent').outputs[0];mx=n.n('ShaderNodeMixShader',i={0:al,1:tr,2:b.outputs[0]});n.L.new(mx.outputs[0],o.inputs[0])
    return eigen('qualm',f)
def staubstoss(P,t0,m=60,R0=9.,seed=5,hoch=2.2,dauer=1.5,gr=1.):
    """Druckwelle aus Sandstaub: rollt flach nach außen, dazu eine aufsteigende Wolke"""
    rr=random.Random(seed);g=G();[g.ell((rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(-.25,.35)),rr.uniform(.45,.7),'matte','#888',18) for _ in range(5)];me=nurmat(g.mesh('qualm'),qualm())
    for q in range(m):
        o=ob(me);o.visible_shadow=False;ring=q<m*.62;a=rr.random()*6.28;v=R0*rr.uniform(.75,1.1) if ring else R0*rr.uniform(.05,.35);s0=gr*rr.uniform(.6,1.15);d=dauer*rr.uniform(.6,1.);z1=rr.uniform(.2,.7) if ring else hoch*rr.uniform(.6,1.8);du=rr.random()*(.2 if ring else .8)
        for i in range(-1,n+1):
            w=(i/FPS-t0)/d
            if 0<=w<1:u=1-(1-w)**3.2;key(o,i,T(P[0]+v*u*math.cos(a),P[1]+(.75 if math.sin(a)>0 else .34)*v*u*math.sin(a),P[2]+z1*u+.15,q+w,q*2.,a,s0*(.35+1.5*u)));o.color=(min(1,w*14)*(1-w)**1.4*.62,du,0,1);o.keyframe_insert('color',frame=i)
            else:key(o,i,T(0,0,-60,s=.001))
def truemmer(P,t0,m=90,seed=8):   # Sandfontäne, Bretter und Stroh
    rr=random.Random(seed);L_=[]
    for q in range(m):
        g=G();k=q%6
        if k<3:g.ell((0,0,0),(rr.uniform(.03,.09),rr.uniform(.03,.08),rr.uniform(.03,.07)),'matte',V('#d2b382',.12),8)
        elif k==3:g.box((0,0,0),(.07,.03,rr.uniform(.3,.7)),'wood',V('#8a5a2c',.15),.008)
        else:g.tube([(0,0,0),(.02,0,rr.uniform(.2,.5))],.008,'straw','#d8b25e',5)
        a=rr.random()*6.28;v=rr.uniform(1.5,8.5);L_.append((ob(g.mesh('tr')),t0,(P[0]+.8*math.cos(a),P[1]+.6*math.sin(a),P[2]),(v*math.cos(a),v*math.sin(a)*.8,rr.uniform(3.5,11.)),(rr.uniform(-14,14),rr.uniform(-9,9),rr.uniform(-9,9))))
    wurfteile(L_,0,n,FPS)
def strahlmat():
    def f(m,n,b,o,P):
        z=n.n('ShaderNodeSeparateXYZ',i={0:P}).outputs[2];fr=n.n('ShaderNodeLayerWeight',i={'Blend':.35}).outputs['Facing'];w=n.math('MULTIPLY',n.math('POWER',n.math('SUBTRACT',1.,fr),1.6),n.ss(z,16.,2.));e=n.n('ShaderNodeEmission',i={'Color':(1.,.62,.18,1.),'Strength':1.7}).outputs[0];tr=n.n('ShaderNodeBsdfTransparent').outputs[0]
        mx=n.n('ShaderNodeMixShader',i={0:n.math('MULTIPLY',w,.30 if SHOT=='y1' else .13),1:tr,2:e});n.L.new(mx.outputs[0],o.inputs[0])
    return eigen('strahl',f)
def strahl():   # Lichtkegel vom Himmel samt Scheinwerfer
    r=_e();g=G();g.lathe([(3.1,.0),(2.2,7.),(1.2,16.)],'glow','#ffffff',48,sm=True);o=ob(nurmat(g.mesh('kegel'),strahlmat()),None,r)
    for a in('visible_shadow','visible_diffuse','visible_glossy'):setattr(o,a,False)
    l=licht((0,0,9.),1500,(1,.82,.50),.9);l.parent=r;l.data.type='SPOT';l.data.spot_size=.85;l.data.spot_blend=.4;l.data.shadow_soft_size=.4;l.rotation_euler=(0,0,0);l.location=(0,0,13.);l.data.energy=9000;return r
def blase(s='HÜTTE!',col='#ff2f7d',w=2.3,h=.95,fluegel=True):
    """Fliegender Kommentar: Sprechblase mit Flügeln, Blick -Y"""
    r=_e();g=G();g.box((0,0,0),(w,.30,h),'shell',col,.15);g.box((0,.04,0),(w+.13,.24,h+.13),'shell','#ffffff',.18);g.add([(-w*.28,-.12,-h/2+.02),(-w*.05,-.12,-h/2+.02),(-w*.36,-.06,-h/2-.42),(-w*.28,.12,-h/2+.02),(-w*.05,.12,-h/2+.02)],[(0,1,2),(4,3,2),(1,4,2),(3,0,2)],'shell',col,False);ob(g.mesh('blase'),None,r)
    ob(text(s,FT,h*.60,.035,w-.32,'#ffffff',None,.006),T(0,-.17,0,math.pi/2),r);F=[]
    if fluegel:
        for sg in(-1,1):
            e=_e(T(sg*(w/2-.05),.12,.18),r);g=G();[g.ell((sg*(.24+.17*k),.0,.20-.13*k+.0),(.34-.03*k,.05,.15),'cloth','#ffffff',20) for k in range(4)];ob(g.mesh('fl'),T(0,0,0,0,sg*-.35),e);F.append((e,sg))
    return r,F
def flieg(B,i,t,M,v=26.):
    key(B[0],i,M)
    for e,sg in B[1]:e_=.75*math.sin(t*v);key(e,i,T(sg*(1.10),.12,.18,0,sg*-e_,sg*.25*math.cos(t*v)))
def huepf(t,t0,h=.55,d=.42):   # Hüttenhüpfer: (Höhe, Stauchung)
    w=t-t0
    if w<0:return 0.,0.
    if w<d:return h*math.sin(math.pi*w/d),-.10*math.sin(math.pi*w/d)
    return 0.,.16*math.exp(-(w-d)*9)*math.cos((w-d)*28)
def hstell(o,i,x,y,z=0.,sq=0.,s=1.,rz=0.,rx=0.,ry=0.):key(o,i,T(x,y,1+z,rx,ry,rz,(s*(1+.6*sq),s*(1+.6*sq),s*(1-sq))))
_mini=[None]
def minihaus(par,s=.15):   # Hütte als Schneckenhaus auf dem Krabbenrücken; Dach als eigenes Gelenk
    if not _mini[0]:_mini[0]=hut(False,3,True)
    r=_e(T(0,.40,.44,-.06,0,0,s),par);ob(_mini[0][0],None,r);d=_e(None,r);ob(_mini[0][1],None,d);return d
def abendlicht(x=0,y=None,k=1.):
    y=HY-5. if y is None else y;licht((x-2.8,y-3.2,3.6),330*k,(1,.78,.55),.9);licht((x+3.2,y-2.2,3.0),190*k,(.80,.70,1.),.9)
def dorfplatz(feld=(-13,13,-25,-1.2),keep=None,palmen=((-6.4,3.4),(6.5,3.0),(-11.5,-.6),(11.4,-.4)),gras_frei=3.4):   # Strand der Haupt-Insel am Abend, Dorf dahinter
    abend(1.10);IN=insel();sm_=sandflaeche(IN,feld[0],feld[1],HY+feld[2],HY+feld[3],lambda X,Y:1.+.055*S__(HY-4.6,HY-3.9,Y),schritt=.034,mulden=1500,spuren=spurweg(-3.4,HY-11.5,.25,7));m=IN.data.materials[0].copy()
    for x in m.node_tree.nodes:   # überall Sand, keine Wiesenecken im Vordergrund
        if x.type=='TEX_IMAGE':im=bpy.data.images.new('nursand',4,4,float_buffer=True);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(np.tile(np.array([0,1,0,1],np.float32),16));im.update();x.image=im
    sm_.materials.clear();sm_.materials.append(m);meer();dorf(keep=keep or (lambda x,y:-98<y<-40 and abs(x)<60))
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,HY+y,1,0,0,k,.95)) for k,(x,y) in enumerate(palmen)]
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4);
    for q in range(330):   # dichte Wiese zwischen den Hütten, zum Sand hin einzelne Büschel
        x,y=rr.uniform(-14,14),rr.uniform(-1.4,13)
        if y<2.4 and abs(x)<gras_frei:continue
        ob(TT[q%3],T(x,HY+y,.985,0,0,q,rr.uniform(.85,1.2)))
    KL=tuft(9,46,.22,.34,False);[ob(KL,T((-1)**q*rr.uniform(gras_frei+.2,12),HY-rr.uniform(1.2,3.6),1.0,0,0,q,rr.uniform(.6,1.1))) for q in range(26)]
LEUTE=[('#f0c39c','#d9a441','#ff7a59','#2f4f8a',True,'f2'),('#8a5633','#2a1a10','#35b6c9','#f2efe6',False,'m1'),('#f3c9a0','#7a3d1c','#7ad04f','#3b3f6a',True,'f1'),('#d9a178','#1f140e','#ffb52e','#2b3a67',False,'m2')]
def leut(k):a=LEUTE[k%4];return human(None,a[0],a[1],a[2],a[3],a[4],wer=a[5])
if SHOT=='y1':    # HOOK: brennende Hütte schlägt ein wie ein Meteor, Druckwelle, dann sucht der Lichtstrahl
    HOOK.append(lambda f:setattr(sc.cycles,'transparent_max_bounces',16));dorfplatz(keep=lambda x,y:-79<y<-40 and abs(x)<60);abendlicht(k=1.2);TE=.29;TD=WO('A1','dir');P=[(0,.6),(-5.9,3.2),(5.9,3.4),(-3.1,9.6),(3.3,9.9),(-8.8,10.8),(9.0,11.),(0,16.6),(-6.2,17.4),(6.3,17.2)];M_=[hut(False,1),hut(True,2),hut(False,3)];H=[ob(M_[k%3]) for k in range(len(P))];ST=strahl()
    F_=[3,4,1,7,2,3,7,4,1,3,4,2];ZF=[1.16+.125*k for k in range(11)];FOLGE=[z for z in zip(ZF,F_) if z[0]<TD-.12]+[(TD-.05,0)]
    b,tx=schild('? ? ?',FI,w=2.0,sz=.42);SM=T(1.45,HY-3.0,1,0,0,-.12,.95);fall(ob(b),SM,TE+.55,5.,.22,.2);fall(ob(tx),SM@T(0,-.06,.72,math.pi/2),TE+.55,5.,.22,0.)
    fp=lambda t:Vector((-5.5,HY+7.,14.)).lerp(Vector((0,HY+.6,1.)),min(1,max(0,(t+.20)/(TE+.20)))**1.25)
    hp=lambda t:fp(t)+Vector((0,-.4,2.6));tau=lambda i:i/FPS;spur(hp,TE,tau,n,FPS,60,.030,1.1);feuerball(hp,TE,tau,n,FPS);feuerball(lambda t:hp(t)+Vector((1.2,-1.2,.9)),TE+.05,tau,n,FPS);feuerball(lambda t:hp(t)+Vector((-1.3,-1.,1.6)),TE+.10,tau,n,FPS)
    staubstoss((0,HY-.6,1.),TE+.03,80,12.,5,3.4,.82,1.2);truemmer((0,HY-1.6,1.1),TE,130);funken((0,HY-2.,1.8),90,3,'#ffb347',4.2,TE,.95,5.,.05);funken((0,HY-2.,1.5),60,4,'#ff6a2a',3.0,TE+.04,.8,5.,.06);BL_=licht((0,HY-3.4,2.6),0,(1,.55,.2),1.2);sterne((0,HY-2.,2.4),TD,40,5,3.6)
    def f(i,t):
        bl=0 if t<TE-.02 else 16000*math.exp(-(t-TE)*7);BL_.data.energy=max(bl,1200*(t<TE));BL_.data.keyframe_insert('energy',frame=i);v=hp(t) if t<TE else Vector((0,HY-3.4,2.6));key(BL_,i,Matrix.Translation(v+Vector((0,-2.4 if t<TE else 0,0))))
        ak=[z for z in FOLGE if z[0]<=t];z0,k0=ak[-1] if ak else (0,None)
        for k,o in enumerate(H):
            x,y=P[k];z=sq=rx=ry=0.
            for zt,q in FOLGE:
                if q==k and 0<=t-zt<1.2:a_,b_=huepf(t,zt,.95+.05*y if k else 1.0,.34 if k else .36);z=max(z,a_);sq=b_ if abs(b_)>abs(sq) else sq
            if k==0:
                if t<TE:p=fp(t);u=min(1,(t+.20)/(TE+.20));key(o,i,T(p.x,p.y,p.z,.55*(1-u),-.75*(1-u),1.6*(1-u)));continue
                w=t-TE
                if w<.8:sq=.42*math.exp(-w*7)*math.cos(w*23);ry=.10*math.exp(-w*5)*math.sin(w*19)
            else:   # Druckwelle reißt die Nachbarn hoch
                w=t-TE-.045*math.hypot(x,y)*.55;d=.62
                if 0<w<d+.5:
                    hf=2.6/(1+.09*math.hypot(x,y))
                    if w<d:u=w/d;z=max(z,4*hf*u*(1-u));ry=(.42 if x>0 else -.42)*math.sin(math.pi*u);rx=-.25*math.sin(math.pi*u);sq=-.08
                    else:sq=.20*math.exp(-(w-d)*9)*math.cos((w-d)*26)
            hstell(o,i,x,HY+y,z,sq,1.,0.,rx,ry)
        if k0 is None:key(ST,i,T(0,0,-60,s=.001))
        else:
            vor=[z for z in FOLGE if z[0]<z0];x1,y1=P[k0];x0,y0=P[vor[-1][1]] if vor else P[k0];u=sm(0,.085,t-z0);key(ST,i,T(zw(x0,x1,u),HY+zw(y0,y1,u)-.4,1.02))
    runde(f)
    def kam(u):
        t=u*n/FPS;k=1-math.exp(-max(0,t-TE)*5.5);a=sm(.80,1.45,t);c=sm(TD-.32,TD+.10,t);e=Vector((.5,HY-10.4,1.5)).lerp(Vector((.9,HY-14.2,2.7)),k).lerp(Vector((3.4-3.6*(t-.9),HY-17.6+1.1*t,9.4-1.3*(t-.8))),a).lerp(Vector((.45,HY-10.2,2.4)),c);z=Vector((-1.6,HY+1.,7.2)).lerp(Vector((0,HY,3.6)),sm(0,TE,t)).lerp(Vector((0,HY+6.5,2.9)),a).lerp(Vector((.45,HY,3.55)),c);return e+beben(t,[TE,TE+.10],.85,5)+beben(t,[TD+.30],.20,6),z+beben(t,[TE+.02],.5,5)
    fahrt(kam,27)
if SHOT=='y2':    # jeder hat seine eigene: drei Nachbarn an ihren Hütten, Kamera schwenkt von Tür zu Tür
    X=[-7.4,0.,7.4];dorfplatz(keep=lambda x,y:-91<y<-40 and abs(x)<60,palmen=((-3.7,2.6),(3.8,2.9),(-11.8,1.),(11.6,1.4)),gras_frei=0.);T1=WO('A2','hier')-.10;T2=WO('A2','sogar')-.12;NM=['haithem.amo','marie.pr024','enna_louise'];HM=[huetteoffen(True,2),huetteoffen(False,1),huetteoffen(False,3)];D=[hoffen(0,0,X[k],HY,1.9,HM[k]) for k in range(3)];J=[leut(1),leut(0),leut(2)]
    for k in range(3):
        b,tx=schild('@'+NM[k],FI,w=2.55,sz=.36);SM=T(X[k]+.98,HY-2.95,1,0,0,-.10,.74);ob(b,SM);ob(tx,SM@T(0,-.06,.72,math.pi/2));y=HY-6.4;licht((X[k]-2.0,y-.4,2.9),260,(1,.80,.58),.8);licht((X[k]+2.4,y+.6,2.8),95,(.82,.74,1.),.8)
    def f(i,t):
        # links: lehnt entspannt neben der Tür, stößt sich ab und winkt
        w=sm(.10,.45,t);steh(J[0],i,t,(X[0]-.62,HY-3.25,1),.14,(-.04,.06*math.sin(t*3),-.10),0.,1.,0.,(-.10,.25,0,.10),(zw(-.2,-2.55,w),.5+.30*w*math.sin(t*11),0,-.10*(1-w)+w*(.62+.20*math.sin(t*11))),(-.10,.12),(.05,.04),-.02);mimik(J[0]['F'],i,t,dict(lach=.95,auf=.25*w),1.,.86);tuerkey(D[0],i,.55)
        # Mitte: kommt aus der offenen Tür nach vorn gelaufen und winkt
        q=t-T1;g_=sm(-.05,1.05,q);ph=q*8.4;geht=1-sm(.80,1.08,q);w=sm(.75,1.05,q);tuerkey(D[1],i,zw(.05,1.95,sm(-.35,-.02,q)));y=zw(HY-1.0,HY-3.5,g_);hz=1.0+.17*(1-sm(HY-2.75,HY-2.6,-(-y)) if y<HY-2.6 else 1);hz=1.17 if y>HY-2.70 else 1.17-.17*sm(0,.25,(HY-2.70)-y)
        geh(J[1],i,t,(X[1]-.55*g_-.0,y,hz),.05,ph,max(.0,geht),R_=(zw(-.42*geht*math.sin(ph),-2.55,w),.32+(.23+.30*math.sin(t*11))*w,0,w*(.62+.20*math.sin(t*11))-.05*(1-w)));mimik(J[1]['F'],i,t,dict(lach=.95,auf=.30*w),1.,.86)
        # rechts: lehnt im Türrahmen, tritt auf die Stufe, zeigt stolz auf das Schild
        q=t-T2;w=sm(.20,.55,q);tuerkey(D[2],i,1.9);steh(J[2],i,t,(X[2]-.30-.45*sm(.1,.6,q),zw(HY-2.15,HY-3.05,sm(.05,.6,q)),1.17-.17*sm(.35,.6,q)),.12+.12*w,(-.03,.04*math.sin(t*4),.22*w),0.,1.,0.,(-.12,.30,0,.10),(-.95*w-.10,.18,0,.55*w-.04),(-.30*math.sin(math.pi*sm(.05,.6,q)),.55*math.sin(math.pi*sm(.05,.6,q))),(.06,.05),.02);mimik(J[2]['F'],i,t,dict(lach=.95,auf=.28*w),1.,.86)
    runde(f)
    def kam(u):
        t=u*n/FPS;a=sm(T1-.17,T1+.10,t);c=sm(T2-.17,T2+.10,t);x=X[0]+(X[1]-X[0])*a+(X[2]-X[1])*c;l=t-(T1 if a>.5 else 0)-(T2-T1 if c>.5 else 0);return(x+.50-.22*l,HY-9.0+.35*l,2.15),(x+.27,HY-1.,2.55)
    fahrt(kam,28)
if SHOT=='y3':    # Riesen-Handy am Strand, Krabbe hüpft H-Ü-T-T-E
    dorfplatz();Y0=HY-6.4;abendlicht(y=Y0,k=1.);TS=WO('B1','hütte');o,fl=handy(FT,FI);HM=T(0,Y0+1.75,1.0,-.07,0,0,(3.1,3.1,2.36));key(o,0,HM);gr=neon('#b9bfcc',.35);hg=neon('#c9ced9',.4);ro=neon('#ff2f5f',1.6)
    ob(text('Kommentare',FT,.125,.004,.7,'#1a1c24'),T(0,-.058,1.86,math.pi/2,0,0,(1,1.31,1)),o)
    for k in range(2):fl(-.36,1.70-.13*k,.09,.115,neon(('#ff9ec0','#8fd3ff','#ffd98a')[k],.8),.044,-.056);fl(-.02,1.725-.13*k,.50-.09*k,.035,gr,.015,-.056);fl(-.09,1.675-.13*k,.36+.06*k,.03,hg,.012,-.056)
    for k in range(4):z=1.02-.24*k;fl(-.34,z,.15,.115*1.3/1.31*1.0,neon(('#b9a5ff','#9be8b4','#ffc08f','#ff9ec0')[k],.8),.055,-.056);fl(.06,z+.035,.52-.10*(k%2),.045,gr,.02,-.056);fl(-.02,z-.035,.36+.08*(k%3),.038,hg,.016,-.056)
    fl(-.08,1.30,.70,.32,gr,.10,-.056);fl(-.08,1.30,.67,.29,neon('#ffffff',1.0),.09,-.058);SB=_e(None,o);kn=fl(.365,1.30,.15,.20,ro,.07,-.060);kn.parent=SB;ob(text('➤' if 0 else '>',FT,.13,.004,.12,'#ffffff'),T(.367,-.064,1.30,math.pi/2,0,0,(1,1.31,1)),SB)
    WT=['','H','HÜ','HÜT','HÜTT','HÜTTE'];TX=[ob(text(w or '|',FT,.185,.004,.60,'#c80050' if w else '#9aa0ac'),None,o) for w in WT]
    ZT=[TS-1.95,TS-1.55,TS-1.15,TS-.78,TS-.42];XK=[-1.36,-.68,0,.68,1.36];TT_=[]
    for k,c in enumerate('HÜTTE'):r=_e();g=G();g.box((0,0,.15),(.60,.60,.30),'shell',('#ff5d8f','#ffb52e','#35b6c9','#7a5cff','#4fc46a')[k],.08);ob(g.mesh('taste'),None,r);ob(text(c,FT,.40,.02,.5,'#ffffff'),T(0,-.01,.305),r);ob(text(c,FT,.24,.01,.5,'#ffffff'),T(0,-.305,.15,math.pi/2),r);TT_.append(r)
    LT=[]
    for k,c in enumerate('HÜTTE'):   # leuchtende Zwillinge der Tasten samt Lichtschein
        q=('#ff1f6e','#ff9a00','#00c8ea','#6a3cff','#25d050')[k];g=G();g.box((0,0,.15),(.62,.62,.31),'shell',q,.08);o1=ob(nurmat(g.mesh('hell'),neon(q,1.15)),None,TT_[k]);o2=ob(text(c,FT,.40,.02,.5,'#ffffff',neon('#ffffff',2.)),T(0,-.01,.312),TT_[k]);o3=ob(text(c,FT,.24,.01,.5,'#ffffff',neon('#ffffff',2.)),T(0,-.318,.15,math.pi/2),TT_[k]);l=licht((XK[k],Y0-1.15,1.45),0,lib.C(q)[:3] if len(lib.C(q))>2 else (1,1,1),.35);LT.append((o1,o2,o3,l))
    K=krabbe();minihaus(K['body']);B=blase();sterne((0,Y0+1.2,3.4),TS+.02,44,5,3.4)
    WEG=[(-.9,0,1.03)]+[(ZT[k],XK[k],1.33) for k in range(5)]+[(TS-.04,1.0,3.55)]
    def f(i,t):
        m_=sum(t>=z for z in ZT)
        for k,o_ in enumerate(TX):   # ein-/ausschalten statt wegschieben, sonst verwischt das Wort
            if i<=0:key(o_,i,T(-.08,-.062,1.30,math.pi/2,0,0,(1,1.31,1)))
            o_.hide_render=not(k==m_ and t<TS);o_.keyframe_insert('hide_render',frame=i)
        for k,(o1,o2,o3,l) in enumerate(LT):
            w=t-ZT[k];an=w>=-.02 and w<.42 or (t>=TS and (t-TS)<.9 and int((t-TS)*10+k)%2==0)
            for q in(o1,o2,o3):q.hide_render=not an;q.keyframe_insert('hide_render',frame=i)
            l.data.energy=(85*max(.35,1-1.5*max(0,w)) if w<.42 else 30) if an else 0;l.data.keyframe_insert('energy',frame=i)
        for k,r in enumerate(TT_):w=t-ZT[k];d=.20*sm(-.02,.03,w)*(1-sm(.10,.30,w));key(r,i,T(XK[k],Y0-.55,1.03-d*.9,0,0,0,(1+.12*d,1+.12*d,1-.6*d)))
        # Krabbe: Sprung von Taste zu Taste, zuletzt auf „Senden“
        q=max(j for j,z in enumerate(WEG) if z[0]<=t+1e-6 or j==0);z0,x0,h0=WEG[q];y0=Y0-.55
        if q<len(WEG)-1:
            z1,x1,h1=WEG[q+1];dt=.30 if q<5 else .32;u=max(0,min(1,(t-(z1-dt))/dt));p=(zw(x0,x1,u),y0+(0 if q<5 else 1.15*u),zw(h0 if q else 1.03,h1,u)+(.55 if q<5 else .75)*math.sin(math.pi*u));w=t-z0;p=(p[0],p[1],p[2]-.14*math.exp(-max(0,w)*12)*(q>0))
        if q==0:
            z1,x1,h1=WEG[1];u=max(0,min(1,(t-(z1-.42))/.42));a=sm(0,.62,t);xa=zw(-3.6,.35,a);p=(zw(xa,x1,u),zw(y0-1.25,y0,u),zw(1.03,h1,u)+1.0*math.sin(math.pi*u)+.10*abs(math.sin(t*(20 if a<1 else 8)))*(u==0))
        elif q<len(WEG)-1:pass
        else:w=t-z0;p=(x0+.25*w,y0+1.15-1.5*w,max(1.03,h0+1.6*w-9*w*w))
        kra(K,i,t,p,.10*math.sin(t*3),1.5,0.,1.0+.6*math.sin(t*14),-.15 if q==len(WEG)-1 else 0.)
        w=t-TS;key(SB,i,T(0,.02*(w>-.03 and w<.15),0))
        if w<0:flieg(B,i,t,T(0,0,-60,s=.001))
        else:u=1-math.exp(-w*9)*math.cos(w*16);flieg(B,i,t,T(-.25,Y0+1.2-1.9*sm(0,.4,w),4.1+.35*sm(0,.5,w),-.05,.05*math.sin(w*9),0,max(.01,1.05*u)))
    runde(f);fahrt(lambda u:(Vector((zw(-1.1,.35,sm(.0,.8,u)),Y0-zw(6.2,7.4,sm(0,.55,u)),zw(2.0,2.75,u)))+beben(u*n/FPS,[z for z in ZT]+[TS],.035,10),(0,Y0+.6,zw(3.0,3.3,u))),27)
if SHOT=='y4':    # der Kommentar flattert über die ganze Insel
    abend(1.10);IN=insel();meer();dorf();PP=[palm(7,k) for k in(1,2,3)];rr=random.Random(6);[ob(PP[q%3],T(x,y,1,0,0,q)) for q in range(46) for x,y in[(rr.uniform(-40,40),rr.uniform(-100,-46))] if frei(x,y)]
    B=blase();L_=licht((0,0,0),420,(1,.6,.75),.6);D=n/FPS;p=lambda t:Vector((3.2*math.sin(t*2.3),-101+24*t+3*t*t,8.6-1.5*math.sin(math.pi*min(1,t/D))+.25*math.sin(t*11)-2.3*sm(D-.45,D,t)))
    tr=[(ob((lambda g:(g.ell((0,0,0),(.06,.06,.06),'glow',REGEN[k%6],8),g.mesh('fk'))[1])(G())),k*.030,rr.gauss(0,.35),rr.gauss(0,.25)) for k in range(46)]
    def f(i,t):
        v=p(t+.05)-p(t-.05);flieg(B,i,t,Matrix.Translation(p(t))@T(0,0,0,-.10,-.45*v.x*.35,math.pi*0-.10*v.x),30.);key(L_,i,Matrix.Translation(p(t)+Vector((0,-2.2,1.2))))
        for o,z,a,b in tr:w=t-z;key(o,i,Matrix.Translation(p(z)+Vector((a,.4,b-.8*w*w)))@Matrix.Scale(max(.01,.9-.85*w),4) if 0<=w<1. else T(0,0,-60,s=.001))
    runde(f);fahrt(lambda u:(p(max(0,u*D-.10))*1.+Vector((-.8*math.sin(u*3),-5.2,1.5)),p(u*D)+Vector((0,5.,-1.0))),25)
if SHOT=='y5':    # ZACK: Kommentar landet, Licht an, Schild, Tür, Freude
    dorfplatz(keep=lambda x,y:-90<y<-40 and abs(x)<60);abendlicht(y=HY-5.5,k=1.);TZ=.07;HO=huetteoffen(False,3);H=_e();[ob(q,None,H) for q in HO[:2]];TU=_e(None,H);ob(HO[2],None,TU);licht((0,HY+.5,2.35),70,(1,.74,.44),.18);H2=[ob(hut(True,2),T(-6.4,HY+4.4,1)),ob(hut(False,1),T(6.4,HY+4.6,1))];ST=strahl();B=blase();J=ich();b,tx=schild('@dein.name',FI,w=2.5,sz=.40);SM=T(1.5,HY-2.75,1,0,0,-.20,1.);fall(ob(b),SM,TZ+.30,5.,.20,.18);fall(ob(tx),SM@T(0,-.06,.72,math.pi/2),TZ+.30,5.,.20,0.)
    wolke((0,HY-1.9,3.0),TZ,26,4,'#ffd0e2',.34,.6,2.6);sterne((0,HY-2.4,3.4),TZ,60,5,4.2);sterne((-1.6,HY-3,1.4),TZ+.5,36,8,3.4);KR=[krabbe()];[minihaus(k_['body']) for k_ in KR]
    def f(i,t):
        w=t-TZ;tuerkey(TU,i,zw(.02,1.95,sm(TZ+.02,TZ+.16,t)));hstell(H,i,0,HY+.6,0,.26*math.exp(-w*6)*math.cos(w*24) if w>0 else 0);key(ST,i,T(0,HY+1.7,1.02,0,0,0,(1.25,1.25,1)) if w>0 else T(0,0,-60,s=.001))
        u=min(1,(t+.10)/.17);flieg(B,i,t,Matrix.Translation(Vector((-.6,HY-8.,5.2)).lerp(Vector((0,HY-1.6,3.3)),u))@T(0,0,0,.3,0,0,1.) if w<=0 else T(0,0,-60,s=.001))
        a=sm(TZ+.18,TZ+.62,t);l=math.sin(math.pi*a);b_=max(0,t-TZ-.62)*2.3
        if a<1:steh(J,i,t,(-.95*a,zw(HY-1.0,HY-4.4,a),1+.75*l),-.05,(-.1,0,0),-.10*l,1.,0.,(-2.4*a,.3,0,-.4),(-2.4*a,.3,0,.4),(-.5*l,.9*l),(-.2*l,.5*l),boden=a in(0,1))
        else:tanz(J,i,t,(-.95,HY-4.4,1),0.,b_,1.,.22)
        mimik(J['F'],i,t,dict(lach=1.,auf=.65),1.,1.)
        for k,k_ in enumerate(KR):kra(k_,i,t,((.22,1.05)[k],HY-(6.1,5.2)[k],1+.16*abs(math.sin(t*9+k))),(.1,-.35)[k],.85,k,1.4+.5*math.sin(t*15+k))
    runde(f);fahrt(lambda u:(Vector((zw(-.7,.5,u),HY-zw(10.2,11.,sm(0,.5,u)),zw(2.0,2.5,u)))+beben(u*n/FPS,[TZ,TZ+.5],.18,7),(.1,HY,zw(3.8,3.6,u))),27)
if SHOT=='y6':    # Aufruf: überall ploppen Kommentare auf, HÜTTE kracht in den Sand
    dorfplatz(keep=lambda x,y:-76<y<-40 and abs(x)<60);Y0=HY-7.2;abendlicht(y=Y0,k=1.25);TH=WO('D1','hütte');TK=WO('D1','kommentier');P=[(0,1.),(-6.,2.8),(6.,3.),(-3.2,9.4),(3.3,9.7),(-9.2,10.),(9.2,10.4),(0,16.4),(-6.4,17.2),(6.4,17.),(-3.,24.),(3.4,24.4)];M_=[hut(False,1),hut(True,2),hut(False,3)];H=[ob(M_[k%3]) for k in range(len(P))];ORD=[4,1,7,2,3,9,0,8,6,5,10,11];ZP=[.10+.115*k for k in range(12)];FC=['#ff2f7d','#7a5cff','#12a594','#ff8c2f']
    BL=[blase('Hütte!',FC[k%4],1.9,.80,False) for k in range(12)];BU=[ob(text(c,FT,1.95,.20,9,'#ffffff',farb('#ef1464'),.03)) for c in 'HÜTTE'];XB=[-2.6,-1.25,0.,1.15,2.25];[wolke((XB[k],Y0+.35,1.1),TH+.045*k-.04,7,3+k,'#c9a877',.18,.5,1.2) for k in range(5)];sterne((0,Y0,2.6),TH+.05,60,6,4.6)
    def f(i,t):
        for k,o in enumerate(H):
            j=ORD.index(k);a_,b_=huepf(t,ZP[j],.55,.32);c_,d_=huepf(t,TH+.10+.01*P[k][1],.45,.30);hstell(o,i,P[k][0],HY+P[k][1],max(a_,c_),b_ if t<TH else d_);w=t-ZP[j];s=0.001 if w<0 else max(.01,1-math.exp(-w*9)*math.cos(w*17));key(BL[k][0],i,T(P[k][0]+.25,HY+P[k][1]-1.2,6.35+max(a_,c_)+.10*math.sin(t*4+k),0,.05*math.sin(t*5+k),0,s*1.15) if w>=0 else T(0,0,-60,s=.001))
        for k,o in enumerate(BU):
            w=t-(TH+.045*k-.04);u=w/.15+1;v=max(0,w);e=.20*math.exp(-v*8)*math.cos(v*26) if v>0 else -.10
            key(o,i,T(XB[k],Y0-.2,1.90+7*max(0,1-u*u),math.pi/2,0,(-1)**k*.05,(1+e,1-1.2*e,1+e)) if u>=0 else T(0,0,-60,s=.001))
    runde(f);fahrt(lambda u:(Vector((zw(.7,-.1,u),HY-zw(16.9,17.3,u),zw(6.2,4.7,u)))+beben(u*n/FPS,[TH+.045*k for k in range(0,5,2)],.16,7),(0,HY+1.5,zw(4.1,4.0,u))),26)
