# Kulissen und Figuren-Helfer (Tag 6). Zeiten sind Sekunden ab Szenenbeginn; C0 = Beginn im Film
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read())
RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C0={};_q=0
for a_,_,m_ in RE:C0[a_]=_q/24;_q+=m_
C_=C0.get(SHOT,0);TI=json.load(open(PROJ+'/assets/voice/timings_roh.json'))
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
        mx=n.n('ShaderNodeMixShader',i={0:n.math('MULTIPLY',w,.30 if 0 else .13),1:tr,2:e});n.L.new(mx.outputs[0],o.inputs[0])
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
