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

NAMEN=['haithem.amo', 'anna_bttr_', 'flo123355', 'lilou.mgd', 'max054285', 'celi_grs', 'its_bac0n0', 'luisa_guenni', 'tahaxtr', 'marie.pr024', 'floridx_3', 'emmaabbylaw', 'vico_drks', 'enna_louise', 'wolfpfote15', 'somiiiprime', 'windyoat', 'hxt.pxline', 'insa.t_sp']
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
if SHOT=='x1':    # HOOK: ein Einhorn stürzt schreiend vom Himmel, buddiesmum91 schaut fassungslos hoch
    strohdorf();r,h,M=hornhuette(.55,HY+1.2);key(h,0,T(0,0,-9));E=einhorn();B=buddy();tf(B,'buddiesmum91',2.02);Y0=HY-4.4;TE=1.35;rb=None;licht((-1.6,Y0-2.4,2.6),95,(1,.93,.85),.7)
    A=Vector((.62,HY-4.0,5.05));Z=Vector((.50,HY-1.6,4.55));bahn=lambda u:A.lerp(Z,u)+Vector((0,0,1.0*math.sin(math.pi*u)*0));RB=[bahn(u) for u in[-1.4+1.4*k/12 for k in range(13)]]
    W=[_e() for _ in range(1)];rb=ob(bpy.data.meshes.new('rbx'))
    def hb(f):
        u=max(0,f/24)/TE;g=G()
        K0=bahn(u)+Vector((0,.55,.30));m=30;W=.88   # flaches, wehendes Band: sechs Farben nebeneinander, vorn schmal hinter dem Körper, hinten breit
        for q,c in enumerate(REGEN):
            vs=[]
            for k in range(m+1):
                v=k/m;b_=W*(.35+.65*v);p=K0+Vector((.9*v,3.6*v,5.2*v))+Vector((.22*math.sin(v*5+f*.35)*v,0,.16*math.sin(v*9-f*.5)*v))
                for e_ in(0,1):vs.append((p.x+((q+e_)/6-.5)*b_*1.5,p.y,p.z+.10*math.sin(((q+e_)/6)*3+f*.4)*v))
            g.add(vs,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(m)],'glow',c)
        old=rb.data;rb.data=g.mesh('rbx');bpy.data.meshes.remove(old)
    HOOK.append(hb)
    def f(i,t):
        u=t/TE;p=bahn(u);ein(E,i,t,Matrix.Translation(p)@T(0,0,0,.95+.10*math.sin(t*19),.26*math.sin(t*11),-.22+.14*math.sin(t*9))@T(0,0,-1.0),[1.0*math.sin(t*30+k*1.7)*(1 if k<2 else .8)+(-.7 if k<2 else .6) for k in range(4)],(.12+.10*math.sin(t*33),.12*math.sin(t*21),.10*math.sin(t*17)),.85+.15*math.sin(t*50),(-.1,-.35),-.7,0.,.72)
        z=.05*math.sin(t*46);steh(B,i,t,(-.95,Y0-.35,1),.30,(.42+.05*z,0,.10+z),-.14,1.,0.,(-2.45+.25*math.sin(t*31),.30,0,-.42),(-2.45+.25*math.cos(t*29),.30,0,.42),(-.10,.18),(.12,.10));mimik(B['F'],i,t,dict(ruf=.75+.2*math.sin(t*40),auf=.3),1.,1.,(0,.40),.028)
    runde(f);fahrt(lambda u:(Vector((-.35+.25*u,Y0-3.35,1.42))+beben(u*n/FPS,[0.,.45,.9],.05,6),(-.55+.55*u,Y0+2.6,zw(4.15,3.45,u))),24)
if SHOT=='x2':    # Einschlag: Stroh explodiert
    strohdorf();r,h,M=hornhuette(0,HY);key(h,0,T(0,0,-9));E=einhorn();B=buddy();tf(B,'buddiesmum91',2.02);TS=.16;HL=halme(300);rr=random.Random(3);L_=[]
    for o in HL:a=rr.random()*6.28;v=rr.uniform(1.,5.2);L_.append((o,TS,(.6*math.cos(a),HY+.6*math.sin(a),3.9),(v*math.cos(a),v*math.sin(a)-.8,rr.uniform(1.5,7.5)),(rr.uniform(-14,14),rr.uniform(-9,9),rr.uniform(-6,6))))
    wurfteile(L_,0,n,FPS);wolke((0,HY-.2,3.9),TS,46,2,'#ffe9b8',.27,.7,2.3);wolke((0,HY-.4,3.3),TS+.05,34,5,'#fff6e6',.22,.6,1.9);licht((-2,HY-5,3.),90,(1,.93,.85),.7)
    def f(i,t):
        u=t/TS;p=Vector((-.75,HY-.5,6.1)).lerp(Vector((0,HY,3.2)),u);ein(E,i,t,(Matrix.Translation(p)@T(0,0,0,1.15,0,-.4)@T(0,0,-1.)) if u<1.35 else T(0,0,-40,s=.001),[math.sin(t*40+k) for k in range(4)],maul=1.,gr=.7)
        w=max(0,t-TS);q=.10*math.exp(-w*6)*math.sin(w*34) if w>0 else 0;key(r,i,T(0,HY,1.0,0,q*.35,0,(1+q,1+q,1-1.6*q)))
        k=sm(TS,TS+.16,t);steh(B,i,t,(-1.25,HY-3.7,1),.75,(.10,0,-.10),.30*k,1.,0.,(-1.9*k,1.9*k,0,.35),(-1.9*k,1.9*k,0,-.35),(-.35*k,.75*k),(-.30*k,.70*k));mimik(B['F'],i,t,dict(ruf=.6,angst=.5),1.,.55 if k>.5 else 1.,(0,0),.02)
    runde(f);fahrt(lambda u:(Vector((-.55+.25*u,HY-9.3+.7*u,2.5))+beben(u*n/FPS,[TS,TS+.12],.26,6),(-.25,HY,2.75)),29)
if SHOT=='x3':    # Stille – dann schießt das Horn links aus dem Dach
    strohdorf();r,h,M=hornhuette(0,HY);B=buddy();tf(B,'buddiesmum91',2.02);TP=1.05;HL=halme(130,4);rr=random.Random(6);L_=[];p0=Vector((-1.4,HY-.75,3.9))
    for o in HL:v=HD*rr.uniform(1,6)+Vector((rr.gauss(0,1.1),rr.gauss(0,1.1),rr.uniform(0,2.4)));L_.append((o,TP,tuple(p0),tuple(v),(rr.uniform(-12,12),rr.uniform(-9,9),1.)))
    wurfteile(L_,0,n,FPS);wolke(tuple(p0+HD*.4),TP,16,3,'#fff0c4',.26,.5,1.1);sterne(tuple(p0+HD*1.6),TP+.05,30);licht((-2,HY-5,3.),90,(1,.93,.85),.7);HR=[ob(o.data) for o in HL[:26]];HRP=[(rr.uniform(-1.8,1.6),rr.uniform(-4.2,-2.2),rr.random()*3,rr.uniform(.5,.9)) for _ in HR]
    def f(i,t):
        k=1-math.exp(-max(0,t-TP)*16);w=max(0,t-TP);fe=1+.16*math.exp(-w*6)*math.sin(w*32);key(h,i,M@T(0,0,-1.95*(1-k),0,.05*math.exp(-w*4)*math.sin(w*30),0,(1/math.sqrt(fe) if k>.5 else 1,)*2+(fe if k>.5 else 1,)));zi=.018*math.sin(t*50)*sm(.55,1.0,t)*(t<TP);key(r,i,T(zi,HY,1.0,0,zi*.4,0))
        q=sm(TP,TP+.15,t);steh(B,i,t,(-.10,HY-4.35,1),zw(.10,-.35,q)+math.pi*0,(.20+.18*q,0,-.10-.30*q),-.06*q,1.,0.,(-.15,.2,0,.06),(-1.9*sm(TP+.3,TP+.5,t)-.1,1.5*sm(TP+.3,TP+.5,t)+.15,0,-.15));mimik(B['F'],i,t,dict(oh=.95*q+.2,auf=.0),1.,.80+.2*q,(-.30*q,.25*q),.030*q)
        for o,(x,y,p,v) in zip(HR,HRP):z=max(1.03,4.6-v*(t+p*.6));key(o,i,T(x+.12*math.sin(t*3+p),HY+y,z,p+t*(z>1.04),1.2,p))
    runde(f);fahrt(lambda u:(Vector((.10-.55*sm(.3,.6,u),HY-9.7+1.3*sm(.35,.75,u),2.35))+beben(u*n/FPS,[TP],.13,6),(-.25-.75*sm(.35,.6,u),HY,zw(2.55,2.95,sm(.3,.6,u)))),29)
if SHOT in('x4','xj'):    # das Einhorn steckt: vorne schaut der Po aus der Tür
    AB=SHOT=='xj'
    strohdorf(sonne=not AB)
    if AB:abend(1.05);licht((-2.4,HY-5.,3.),260,(1,.80,.58),.8);licht((2.6,HY-4.,2.4),120,(.75,.72,1.),.8)
    else:licht((-2,HY-5,3.),110,(1,.93,.85),.7)
    r,h,M=hornhuette(0,HY,loch=True);h.matrix_basis=M;E=einhorn();TT_=T(0,HY-1.72,.86,-.06,0,math.pi,.86)
    if AB:
        B=buddy();L=luisa(True);D=dilara(True);tf(B,'buddiesmum91',2.02);tf(L,'_luisa906',2.02);tf(D,'dilara.kss1',2.36);K=krabbe();TZ=WO('G1','rausziehen');TK=WO('G1','entsch');rr=random.Random(4)
    def f(i,t):
        if AB:zap=.45*math.sin(t*5)*(redezeit('G1',t) or 0);v=max(0,t-TZ-.45)
        else:zap=0;v=0
        a=[0,0]+[(.55*math.sin(t*(17 if not AB else 5)+k*3.1)+.10)*(1 if not AB else .45) for k in range(2)]
        ein(E,i,t,Matrix.Translation((0,0,0))@TT_@T(.03*math.sin(t*(21 if not AB else 4)),0,.02*math.sin(t*(26 if not AB else 5)),0,0,.07*math.sin(t*(19 if not AB else 4))),a,schw=(.3*math.sin(t*14) if not AB else -.1+.12*math.sin(t*5)))
        key(r,i,T(.012*math.sin(t*24)*(not AB),HY,1.0,0,.008*math.sin(t*24)*(not AB)))
        if AB:
            zieh=sm(TZ-.1,TZ+.25,t);ru=.05*math.sin(t*15)*zieh
            steh(B,i,t,(-1.08,HY-4.0-.12*zieh+ru,1),-.55-math.pi*0+2.35*0,(.05,0,.35),.10,1.,0.,(-.1,.2,0,.06),(-1.9,1.75,0,-.2));mimik(B['F'],i,t,dict(lach=.25,oh=.25*(1-zieh)),1.,.9,(.25,.05),.025)
            steh(L,i,t,(1.0,HY-4.1,1),.55,(.05,0,-.35),.05,1.,0.,(-1.0,1.9,0,.50),(-.1,.2,0,-.06));mimik(L['F'],i,t,dict(lach=.8,auf=.25*abs(math.sin(t*9))),1.,.8,(-.25,0))
            steh(D,i,t,(1.72,HY-3.2,1),.75,(.05,0,-.45),.05,1.,0.,(-.1,.2,0,.06),(-.1,.2,0,-.06));mimik(D['F'],i,t,dict(lach=.7),1.,.9,(-.25,0))
            kra(K,i,t,(.05,HY-3.72+ru*1.5-.05*zieh,1.0),math.pi+.0,1.0,0.,1.+.3*zieh,-.32*zieh)
    runde(f)
    if AB:fahrt(lambda u:((zw(.5,.15,u),HY-10.9+1.0*u,2.3),(.0,HY-.8,zw(2.15,2.35,u))),30)
    else:fahrt(lambda u:(Vector((.75-.25*u,HY-7.6+.6*u,1.75))+beben(u*n/FPS,[0.],.10,6),(.02,HY-1.2,2.25)),28)
if SHOT=='x5':    # buddiesmum91 zeigt stolz aufs Horn; davor kommt das echte Spielbild als Handy
    strohdorf();r,h,M=hornhuette(-.55,HY);h.matrix_basis=M;B=buddy();K=krabbe();licht((-2,HY-7,3.2),110,(1,.93,.85),.7);g=G();g.tube([(-.10,-.02,.70),(.10,-.02,.70)],.03,'shell','#ffd23f',8);TW=WO('H3','witz');V_=[]
    def f(i,t):
        steh(B,i,t,(1.12,HY-5.6,1),-.10,(.05,.06*math.sin(t*5),-.12),.0,1.,0.,(-1.45+.10*math.sin(t*9),.35,0,.55),(-.45,1.75,0,-.30));mund(B,i,t,'H3',False,.95,(-.15,.05),lach=.75);kra(K,i,t,(-2.35+.0*t,HY-5.2,1),.30+.3*math.sin(t*2),1.15,0.,.9+.7*math.sin(t*8),.0)
    runde(f);fahrt(lambda u:((.15-.25*u,HY-11.2+.5*u,2.45),(.0,HY-1.5,2.75)),30)
if SHOT=='x6':    # Tag 5: über der Insel regnet es Wünsche
    tag(az=-2.2,el=.6);insel();meer();dorf();strand((-2.4,-.75),16,6);PP=[palm(7,k) for k in(1,2,3)];rr=random.Random(5)
    for q in range(34):a=rr.uniform(-2.7,-.45);o=ob(PP[q%3],T((rad(a)-rr.uniform(8,20))*math.cos(a),(rad(a)-rr.uniform(8,20))*math.sin(a),1,0,0,q))
    W=[];EH=[einhorn() for _ in range(2)];DO=doener_riesig(FT);PZ=pizza();PK=[paket(1.,1.,c1,c2,k) for k,(c1,c2) in enumerate((('#ff4d6d','#ffd23f'),('#2fa9d8','#ffffff'),('#7ad04f','#ff5d8f')))];FS=fallschirm();SF=surf('#ff8fc0','#ffffff');GE=guenther()
    for q in range(34):
        P=_e();k=q%5;s=1.
        if k<2:o=ob(FS,None,P) if not isinstance(FS,tuple) else None;ob(PK[q%3] if not isinstance(PK[0],bpy.types.Object) else PK[q%3].data,T(0,0,-1.1),P)
        elif k==2:ob(SF,T(0,0,0,.4,.5),P)
        elif k==3:g=G();g.lathe([(.001,-.9),(.9,-.9),(1.,-.7),(.9,0),(.001,0)],'cloth',rr.choice(REGEN),24);ob(g.mesh('topf'),None,P)
        else:g=G();[g.ell((.5*math.cos(a),.5*math.sin(a),0),(.34,.34,.34),'shell',REGEN[int(a*2)%6],16) for a in(0,1.05,2.1,3.14,4.2,5.2)];ob(g.mesh('ball'),None,P)
        W.append((P,rr.uniform(-17,17),rr.uniform(-104,-74),rr.uniform(8,24),rr.uniform(3,6),rr.random()*6,rr.uniform(.9,1.5)))
    def f(i,t):
        for P,x,y,z,v,p,s in W:key(P,i,T(x+.8*math.sin(t*1.7+p),y,z-v*t*.8,.12*math.sin(t*2+p),.15*math.sin(t*2.4+p),p+t*.5,s))
        for k,E in enumerate(EH):ein(E,i,t,T((-5.2,5.6)[k]+(1.8,-1.4)[k]*t,(-112,-104)[k],(10.5,15.5)[k]-(1.7,1.9)[k]*t,.35+.1*math.sin(t*6+k),.15*math.sin(t*5+k),(.5,-.5)[k],(1.7,1.6)[k]),[.8*math.sin(t*17+q*1.7+k) for q in range(4)],maul=.8,gr=.8,schw=-.6)
        d=DO['root'] if isinstance(DO,dict) else DO[0] if isinstance(DO,tuple) else DO;key(d,i,T(10.5-1.2*t,-98,19-2.6*t,.5*t,.4+.6*t,.3,.8));z=PZ['root'] if isinstance(PZ,dict) else PZ[0] if isinstance(PZ,tuple) else PZ;key(z,i,T(-8+1.*t,-95,22-2.8*t,1.25,.25,2.2*t,.75))
        gan(GE,i,t,(1.4-.3*t,-115.5,9.6-.9*t),.1,1.5,.9*(redezeit('T5',t) or 0)+.1,.3,1.,((1.2+.9*math.sin(t*26),.2),(1.2+.9*math.sin(t*26),.2)),(0,.05*math.sin(t*9),0),0.)
    runde(f);fahrt(lambda u:((zw(-2.5,2.0,u),zw(-131,-125,u),zw(12.5,10.5,u)),(0,-92,zw(6.6,7.2,u))),27)
if SHOT in('x7','x8'):    # Meerkauf
    LA,TU=ladenplatz('MEERKAUF','meer')
if SHOT=='x7':    # ZACK: aus Fans werden Team-Mitglieder
    TZ=WO('M1','zack');TE_=WO('M1','eingest');D=[dilara(),dilara(True)];L=[luisa(),luisa(True)];Y0=HY-5.6;[schuerze(J,'#ffffff') for J in(D[1],L[1])];[tf(J,'dilara.kss1',2.02) for J in D];[tf(J,'_luisa906',2.02) for J in L];K=krabbe();WG=wagen();W2=wagen();[sterne((x,Y0-.2,1.9),TZ+.03,34,3+k,3.4) for k,x in enumerate((-.74,.74))]
    [wolke((x,Y0-.25,1.95),TZ-.03,22,7+k,'#ffffff',.30,.5,.9) for k,x in enumerate((-.74,.74))];g=G();g.lathe([(.16,0),(.17,.06),(.15,.12),(.001,.15)],'cloth','#1c63b0',24);g.add([(-.12,-.13,.02),(.12,-.13,.02),(.09,-.27,.0),(-.09,-.27,.0)],[(0,1,2,3)],'cloth','#1c63b0',False)
    FS_=[ob(fisch(c,'#ffe08a')) if not isinstance(fisch(c,'#ffe08a'),(tuple,dict)) else None for c in('#ff9d1c','#ff5d8f')]
    def f(i,t):
        tueren(TU,i,sm(TZ+.35,TZ+.7,t))
        for F_,nm,x,a,ph in((D,'D',-.74,.10,0.),(L,'L',.74,-.10,1.7)):
            h=.30*math.sin(math.pi*min(1,max(0,(t-TZ)/.42)));sp=sm(TZ-.12,TZ+.30,t)*math.tau
            for q,J in enumerate(F_):
                if (t>=TZ+.04)!=(q==1):weg_(J,i);continue
                if q==0:b=.5+.5*math.sin(t*7+ph);steh(J,i,t,(x,Y0,1),a+sp,(.02,.05*math.sin(t*4+ph),(-.25 if nm=='D' else .25)*sm(.3,.6,t)),.0,1.,.0,(-1.55-.2*b,1.9,0,-.25),(-1.55-.2*b,1.9,0,.25));mimik(J['F'],i,t,dict(lach=.7,oh=.25*b),1.,.98,(.15*(1 if nm=='D' else -1),0),.02)
                elif t<TE_+.55:steh(J,i,t,(x,Y0,1),a+sp,(-.02,0,0),0.,1.,h,(-2.65,.25,0,-.40),(-2.65,.25,0,.40),(-.2*(h>.02),.5*(h>.02)),(-.2*(h>.02),.6*(h>.02)));mimik(J['F'],i,t,dict(lach=1.,auf=.5),1.,.95,(0,0),.02)
                else:tanz(J,i,t,(x,Y0,1),a,t*2.0+ph*0,.8,.13,1);mimik(J['F'],i,t,dict(lach=1.,auf=.35+.25*math.sin(t*8+ph)),1.,.9)
        key(WG,i,T(-3.6+1.9*t*(t<1.) + 1.9*(t>=1.),HY-3.2,1.0,0,0,-math.pi/2));key(W2,i,T(3.3,HY-3.0,1.0,0,0,.4));kra(K,i,t,(-3.55+1.9*min(1.,t),HY-3.2,1.52),.0,.85,0.,1.+.6*math.sin(t*9),0.)
        for q,o in enumerate(FS_):
            if o:key(o,i,T(0,0,-40,s=.001))
    runde(f);fahrt(lambda u:(Vector((zw(.55,-.05,sm(0,.55,u)),HY-zw(10.3,9.55,sm(.42,.62,u)),2.35))+beben(u*n/FPS,[TZ],.09,7),(0,HY-2.,zw(2.55,2.70,u))),29)
if SHOT=='x8':    # Neu: einkaufen – mit dem Wagen durch die Schiebetür
    J=ich();tf(J,'dein.name',2.02).rotation_euler=(0,0,math.pi);WG=wagen();K=krabbe();D=dilara(True);schuerze(D);L=luisa(True);schuerze(L);tf(D,'dilara.kss1',2.02);tf(L,'_luisa906',2.02);SC=ob(schaufel(),None,None)
    def f(i,t):
        y=HY-7.4+2.35*t;ph=t*11;sprint(J,i,ph,(0.,y,.985),math.pi,1.);glied(J,i,'armL',-1.15,.45,0,.10);glied(J,i,'armR',-1.15,.45,0,-.10);mimik(J['F'],i,t,dict(lach=1.),1.,.9);key(WG,i,T(0,y+1.12,1.0,.02*math.sin(t*20),0,math.pi));kra(K,i,t,(0,y+1.15,1.50),math.pi+.4*math.sin(t*3),.85,0.,1.2,.10);tueren(TU,i,sm(.55,1.0,t));key(SC,i,T(0,0,-30))
        for F_,x,a in((D,-1.45,.55),(L,1.45,-.55)):s=1 if x<0 else -1;steh(F_,i,t,(x,HY-2.1,1),a,(.0,.05*math.sin(t*4),0),0.,1.,0.,(-2.5 if s>0 else -.1,.4+.35*math.sin(t*12) if s>0 else .2,0,-.40 if s>0 else .06),(-2.5 if s<0 else -.1,.4+.35*math.sin(t*12) if s<0 else .2,0,.40 if s<0 else -.06));mimik(F_['F'],i,t,dict(lach=1.,auf=.3),1.,.9)
    runde(f);fahrt(lambda u:((zw(2.1,.95,u),HY-zw(11.2,8.7,u),zw(2.7,2.35,u)),(0,HY-zw(5.2,2.2,u),zw(2.05,2.25,u))),29)
if SHOT in('x9','xa'):    # Ladenregal innen
    himmel(hx('#fff3dc'),hx('#fff3dc'),hx('#ffe9c8'),.9,-2.2,(1,.95,.86),1.2,stren=.75,clouds=.99,ge=0.);g=G();g.box((0,1.0,2.8),(12,.12,6.4),'matte','#e7f1fa',.01);g.box((0,-1.,-.06),(9,5,.12),'stone','#d9dde4',.01)
    for z in(.55,1.50,2.45):g.box((0,.50,z),(7.4,.90,.09),'wood','#d9ab6e',.03);g.box((0,.03,z),(7.4,.03,.15),'shell','#1c63b0',.01)
    for x in(-3.72,3.72):g.box((x,.50,1.6),(.12,.95,3.4),'wood','#b98452',.03)
    rr=random.Random(8)
    for z in(.60,2.50):
        x=-3.4
        while x<3.4:c=rr.choice(['#ff4d6d','#ffd23f','#35b56a','#3fb5f0','#ff8c42','#a77bff','#ffffff']);w=rr.uniform(.16,.30);h_=rr.uniform(.34,.60);(g.box((x+w/2,.42,z+h_/2),(w*.92,.34,h_),'matte',c,.02) if rr.random()<.6 else (g.lathe([(w*.42,0),(w*.45,.03),(w*.45,h_*.72),(w*.2,h_*.86),(w*.2,h_)],'shell',c,20,(x+w/2,.40,z)),g.box((x+w/2,.40-w*.46,z+h_*.38),(w*.5,.01,h_*.3),'matte','#fff6e0',.004)));x+=w+.02
    ob(g.mesh('regal'));[licht((x,-2.4,3.3),75,(1,.93,.82),.6) for x in(-2,0,2)];KG,WU=koederglas(FI);KG2,WU2=koederglas(FI);TK_=ticket(FI);TG=ticket(FI,True);SC=ob(schaufel())
    def ware(i,t,wu=0.):
        key(KG,i,T(-2.25,.18,1.545));key(KG2,i,T(-1.62,.38,1.545,0,0,.3));key(WU,i,T(.03+.02*math.sin(t*5),0,.46-.30*(1-wu),.10*math.sin(t*6),.20*math.sin(t*4),.30*math.sin(t*3)));key(WU2,i,T(.03,0,.16));key(TK_,i,T(-.42,.16,1.80,-.10,.06,.10));key(TG,i,T(.36,.10,1.86+.02*math.sin(t*3),-.10,-.08,-.10))
if SHOT=='x9':    # Regal ansehen, bezahlen, fertig
    J=ich();TA=tf(J,'dein.name',2.02);D=dilara(True);schuerze(D);tf(D,'dilara.kss1',2.02);M_=[ob(taler(.10)) for _ in range(9)];TP=WO('M2','mit');TF=WO('M2','fertig');g=G();g.box((0,0,.45),(1.5,.6,.9),'matte','#1c63b0',.04);g.box((0,0,.93),(1.6,.7,.07),'wood','#e6c48f',.02);TH=ob(g.mesh('theke'));g=G();g.box((0,0,.15),(.42,.30,.30),'shell','#ff6f91',.04);g.box((0,.10,.42),(.36,.05,.22),'shell','#ffffff',.02);KA=ob(g.mesh('kasse'));key(SC,0,T(2.05,-.06,1.56));sterne((.4,-1.3,1.6),TF,30,5,2.6)
    def f(i,t):
        ware(i,t,sm(.4,.7,t));a=sm(.75,1.15,t);TA.rotation_euler=(0,0,-zw(math.pi-.65,1.05,a));TA.keyframe_insert('rotation_euler',frame=i);x=zw(-1.25,-.55,a);steh(J,i,t,(x,-1.15,0),zw(math.pi-.65,1.05,a),(.05-.15*(1-a),0,.12*math.sin(t*3)*(1-a)),0.,1.,.0,(-.1,.2,0,.06),(-1.25*sm(TP-.2,TP,t)-.1,.6,0,-.1));mund(J,i,t,None,False,.95,(.1,0),lach=.9)
        steh(D,i,t,(1.05,-.80,0),-.75,(.05,.05*math.sin(t*4),-.1),0.,1.,0.,(-.85,1.0,0,.1),(-.85-1.5*sm(TF-.1,TF+.1,t),1.0-.6*sm(TF-.1,TF+.1,t),0,-.1));mimik(D['F'],i,t,dict(lach=.95,auf=.4*sm(TF,TF+.1,t)),1.,.9,(-.1,0));key(TH,i,T(.80,-1.45,0,0,0,-.25,.92));key(KA,i,T(1.38,-1.55,.88,0,0,-.25,.8))
        for q,o in enumerate(M_):u=(t-TP-.075*q)/.34;p=Vector((-.30,-1.60,1.12)).lerp(Vector((1.0,-1.45,1.18)),max(0,min(1,u)));key(o,i,T(p.x,p.y,p.z+.42*math.sin(math.pi*max(0,min(1,u))),1.57+u*9,0,u*5) if 0<=u<=1 else T(0,0,-30,s=.001))
    runde(f);fahrt(lambda u:((zw(-1.1,.25,sm(.1,.55,u)),zw(-4.6,-4.9,u),1.85),(zw(-1.35,.15,sm(.1,.5,u)),0,zw(1.75,1.62,u))),30)
if SHOT=='xa':    # Köder. Tickets. Eine SCHAUFEL?
    TS=WO('S1','schaufel');TI_=WO('S1','ticket');TW=WO('S1','wozu');L=luisa(True);K=krabbe();key(L['root'],0,T(0,0,-30));J=ich();gl=licht((2.05,-.9,2.3),0,(1,.85,.45),.3);gl.data.energy=0;gl.data.keyframe_insert('energy',frame=int(TS*24)-3);gl.data.energy=170;gl.data.keyframe_insert('energy',frame=int(TS*24)+2)
    def f(i,t):
        ware(i,t,sm(.15,.35,t));w=t-TS;key(SC,i,T(2.05,-.10,1.555+.05*max(0,math.sin(w*5))*(w>0),0,.10*math.exp(-max(0,w)*2)*math.sin(w*18)*(w>0),.35*sm(TS,TS+.3,t)*math.sin(w*2.2),1.0+.12*math.exp(-max(0,w)*5)*(w>0)))
        e=sm(TW-.25,TW+.05,t);steh(J,i,t,(zw(4.3,2.95,e),-.45,0),.42,(.05,.22*e,.42),.12*e,1.,0.,(-.95*e-.1,2.0*e+.1,0,.15),(-.95*e-.1,2.0*e+.1,0,-.75*e));mund(J,i,t,'S1',False,.88,(-.38,-.02),lach=.05,braue=.03);weg_(L,i)
        kra(K,i,t,(1.28,.05,1.545),.35*math.sin(t*1.5)+.5*e,.72,0.,.6+.8*e*abs(math.sin(t*7)),0.)
    runde(f);sp=lambda t:zw(zw(-1.95,.0,sm(TI_-.22,TI_+.08,t)),2.12,sm(TS-.25,TS+.03,t))
    fahrt(lambda u:(Vector((sp(u*n/FPS)+.12,-3.05+.25*sm(TS,TS+.4,u*n/FPS)-.55*sm(TW-.2,TW+.2,u*n/FPS),2.02))+beben(u*n/FPS,[TS],.07,7),(sp(u*n/FPS)+.10*sm(TW-.2,TW+.1,u*n/FPS),.3,2.02)),30)
if SHOT=='xb':    # Nacht auf Kokos-Küste: die Krabbe klaut die Schatzkarte
    nacht(1.05);IN=insel();KETTE[0]=FT;sandflaeche(IN,-6.5,6.5,HY-13.,HY-1.6,lambda X,Y:1.+.055*S__(HY-4.6,HY-3.9,Y),spuren=spurweg(1.4,HY-10.5,-.2,9));meer();H=[Huette(T(x,HY+y,1,0,0,a),4+k,PF_[k],font=FT) for k,(x,y,a) in enumerate(((-4.3,2.6,.25),(4.7,3.6,-.3)))];PP=[palm(7,k) for k in(1,2,3)];[ob(PP[k%3],T(x,HY+y,1,0,0,k*1.3,s)) for k,(x,y,s) in enumerate(((-2.3,-1.0,.9),(2.7,-.4,1.),(-6.5,-2.,1.),(6.6,-2.5,.95),(.6,5.,1.1)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(1.6,8.5),HY-rr.uniform(-1.4,3.6),.99,0,0,q)) for q in range(60)];J=ich();K=krabbe();KA=ob(karte3());TP=WO('S2','psst');TK=WO('S2','schatz');licht((-1.4,HY-7.6,2.7),260,(1,.72,.42),.5);licht((2.4,HY-6.,3.4),150,(.55,.68,1.),.9);gl=licht((.75,HY-5.4,1.7),70,(1,.80,.35),.2);LT=ob(lantern(),T(-1.95,HY-4.9,1.0,0,0,0,.55));g=G();g.ell((0,0,0),.020,'glow','#ffe27a',8);GW=[(ob(g.mesh('gw')),rr.uniform(-3.4,3.4),HY-rr.uniform(1.,7.5),rr.uniform(1.4,3.7),rr.random()*6) for _ in range(46)]
    g=G();g.ell((0,0,0),.028,'glow','#fff2b0',8);ST_=[(ob(g.mesh('fu')),rr.uniform(-.7,.7),rr.uniform(-.2,.9),rr.random()) for _ in range(20)]
    def f(i,t):
        d=t-TP-.28;we=max(0,d);x=.62+4.4*we**1.5;steh(J,i,t,(-.80,HY-5.5,1),.12+.0*t,(.10,.05,.30*sm(.2,.6,t)-.25*sm(TP-.2,TP,t)-.10*0),.16,1.,.0,(-.25,.4,0,.10),(-1.62*sm(TP-.3,TP-.05,t)-.15,2.02*sm(TP-.3,TP-.05,t)+.2,0,.62*sm(TP-.3,TP-.05,t)));mund(J,i,t,'S2',False,.95,(.30*(1-sm(TP-.2,TP,t))+.35*sm(.1,.4,d),-.05),lach=.35,braue=.022)
        z=1.0+.06*abs(math.sin(t*16))*(d>0);kra(K,i,t,(x,HY-5.2,z),.10 if d<0 else .75,1.25,0.,1.55,0.);w=.05*math.sin(t*3);key(KA,i,T(x,HY-5.28,z+1.52+.02*math.sin(t*4),.06,w,-.05+.20*math.sin(t*1.4),.86))
        for o,a,b,c,p in GW:key(o,i,T(a+.3*math.sin(t*.9+p),b,c+.25*math.sin(t*1.3+p*2),s=.5+.6*max(0,math.sin(t*2.4+p*3))))
        for o,a,b,p in ST_:u=(t*.8+p)%1;key(o,i,T(x+a,HY-5.45,z+1.1+b+.35*u,s=math.sin(math.pi*u)*(t>.3)+.001))
    runde(f);fahrt(lambda u:((zw(-.65,.0,sm(0,.6,u)),HY-zw(10.5,9.7,sm(0,.55,u)),2.2),(zw(-.10,-.02,u),HY-4.,zw(2.45,2.25,u))),30)
AUS=dict(sk='#f3c4a0',hair='#4a2a17',shirt='#e8467c',pants='#2b3a67')
if SHOT=='xc':    # Hautfarbe: die Krabbe malt, der Avatar wechselt
    strohdorf(feld=(-7.5,7.5,-13.2,-1.2));ob(hut(True,3),T(-2.6,HY+.8,1));ob(hut(False,6),T(2.9,HY+1.4,1));ANZ[0]=15000;SK=['#f6d3b8','#e3ad83','#b77848','#8a5230','#55311d'];F_=[human(None,s_,AUS['hair'],AUS['shirt'],AUS['pants'],wer='m2') for s_ in SK];[tf(J,'dein.name',2.02) for J in F_];K=krabbe();Y0=HY-5.8;T0=WO('A1','hautfarbe')-.45;ZT=[T0+.36*k for k in range(1,5)];g=G();g.lathe([(.55,0),(.58,.04),(.58,.16),(.54,.20),(.001,.20)],'wood','#c98d50',40);ob(g.mesh('podest'),T(.0,Y0,1.0));g=G();g.lathe([(.26,0),(.32,.35),(.26,.72),(.001,.72)],'wood','#9a6238',24);[g.lathe([(r_,z),(r_+.012,z+.03),(r_,z+.06)],'gold','#ffc64a',24) for r_,z in((.300,.16),(.300,.50))];ob(g.mesh('fass'),T(1.22,Y0-.05,1.0));g=G();g.tube([(0,0,-.1),(0,0,.42)],.022,'wood','#c98d50',10);g.lathe([(.035,.40),(.06,.44),(.075,.56),(.02,.68),(.001,.69)],'cloth','#ff8fc0',16);PI_=ob(g.mesh('pinsel'),T(0,-.03,.10),K['schL']);licht((-2,Y0-3.2,3.),105,(1,.93,.85),.7);TB_=WO('A1','dir');[wolke((0,Y0-.1,2.0),z-.04,12,3+k,('#ff8fc0','#ffd23f','#7fe0ff','#b7ff9a')[k],.17,.34,.75) for k,z in enumerate(ZT)]
    def f(i,t):
        def st(J,q,an):
            if not an:return
            z_=[z for z in ZT if z<=t];w=t-z_[-1] if z_ else 9;pt=sm(TB_-.12,TB_+.05,t)*(1-sm(TB_+.7,TB_+1.,t));lr=t>T0-.2;b=.5+.5*math.sin(t*6)
            steh(J,i,t,(0,Y0,1.2),.45*math.sin(max(0,t-T0)*3.1)*(lr),(.03,.05*math.sin(t*3),.0),0.,1.,.0,((-1.25*lr-.12),(1.55*lr+.2),0,.30*lr+.05),((-1.52*pt-.12-1.13*lr),(.12+.10*(1-pt)+1.45*lr),0,-.05-.25*lr),sq=.07*math.exp(-w*7)*math.sin(w*26));mund(J,i,t,None,False,.98,(0,-.18*lr),lach=.85,oh=.35*math.exp(-w*5))
        umzieh(F_,i,t,ZT,st);kra(K,i,t,(1.22,Y0-.08,1.72),.95,1.05,0.,1.0+.8*math.sin(t*17.4)*(t>T0),0.)
    runde(f);fahrt(lambda u:((zw(.50,.32,u),Y0-zw(4.9,4.2,sm(.1,.7,u)),2.25),(.28,Y0,zw(2.12,2.18,u))),30)
if SHOT=='xd':    # Föhn & Flut: vier Frisuren – die letzte ist eine Palme
    LA,TU=ladenplatz('FÖHN & FLUT','fris');ANZ[0]=17000;Y0=HY-5.3;TH=WO('A2','haare');TF=WO('A2','flut');TO=WO('A2','okay');Z0=TF-.70;ZT=[Z0,Z0+.42,Z0+.84,TO-.42];F_=[human(None,AUS['sk'],h_,AUS['shirt'],AUS['pants'],l_,wer='m2') for h_,l_ in(('#4a2a17',False),('#ff6fae',True),('#3fb5f0',False),('#f2cf72',True),('#4a2a17',False))];[tf(J,'dein.name',2.02) for J in F_[:4]];P=_e(T(0,.03,.44),F_[4]['head']);ob(palm(7,2),T(s=.165),P);g=G();[g.ell((.055*math.cos(a),.055*math.sin(a)+.0,.02),(.055,.055,.05),'leaf','#4fa83a',10) for a in(0,1.2,2.4,3.6,4.8)];ob(g.mesh('moos'),None,P);tf(F_[4],'dein.name',2.02).location.z=-9
    B=buddy();schuerze(B,'#c9a7f0');tf(B,'buddiesmum91',2.02);g=G();g.tube([(0,0,-.02),(0,0,.16)],.026,'shell','#7a3fc0',12);g.tube([(0,.05,.18),(0,-.10,.18),(0,-.20,.18)],[.055,.062,.048],'shell','#ff8fc0',18);FO=ob(g.mesh('foehn'));g=G();g.ell((0,0,0),.055,'wood','#6b4023',16);KN=ob(g.mesh('knuss'));TB_=TO+.55
    [wolke((-.35,Y0-.1,2.35),z-.05,14,5+k,('#ff8fc0','#7fe0ff','#ffe27a','#b7ff9a')[k],.20,.36,.8) for k,z in enumerate(ZT)]
    def f(i,t):
        tueren(TU,i,.0);w0=t-TB_
        def st(J,q,an):
            if not an:return
            z_=[z for z in ZT if z<=t];w=t-z_[-1] if z_ else 9;b=max(0,math.exp(-max(0,w0)*6)*(w0>0));steh(J,i,t,(-.35,Y0,1),.10+.55*math.sin(t*2.6)*(q in(1,2,3)),(.05-.30*(q==4)*(1-b)+.1*b,.10*math.sin(t*4)*(q!=4),0),0.,1.,.0,(-.12,.2,0,.06) if q<4 else (-1.1,1.6,0,-.35),(-1.9 if q in(1,2,3) else -.12,1.9 if q in(1,2,3) else .2,0,.10 if q in(1,2,3) else -.06) if q<4 else (-1.1,1.6,0,.35),sq=.07*math.exp(-w*7)*math.sin(w*26)+.08*b);mimik(J['F'],i,t,dict(lach=.9,auf=.2) if q<4 else dict(oh=.55,lach=0.),1.,.95,(0,.0 if q<4 else .42),.0 if q<4 else .028)
        umzieh(F_,i,t,ZT,st);u=max(0,t-TO+.2);key(P,i,T(0,.03,.44,.10*math.sin(t*5),.12*math.sin(t*4),0,1.))
        steh(B,i,t,(.82,Y0+.15,1),.55,(.05,.06*math.sin(t*5),-.30),.0,1.,0.,(-1.20+.10*math.sin(t*15),.75,0,-.10),(-.12-1.0*sm(TO,TO+.3,t),.2+1.6*sm(TO,TO+.3,t),0,-.10-.5*sm(TO,TO+.3,t)));mimik(B['F'],i,t,dict(lach=.85) if t<TO else dict(lach=.55,oh=.35),1.,.9,(-.30,.1*(t>TO)),.02*(t>TO))
        q0=Vector((-.35,Y0-.28,3.0));key(KN,i,T(q0.x,q0.y,q0.z-4.6*max(0,w0+.30)**2) if -.30<w0<0 else T(q0.x+.9*w0,q0.y-.7*w0,2.55+1.9*w0-4.6*w0*w0) if 0<=w0<.75 else T(0,0,-30,s=.001))
    runde(f)
    for i in range(0,n+1):anhand(i,B,'L',FO,T(0,0,0,0,0,.95))
    fahrt(lambda u:((zw(.55,.18,sm(0,.8,u)),Y0-zw(5.5,4.25,sm(.05,.75,u)),2.35),(.12,Y0,zw(2.55,2.42,sm(.05,.6,u)))),30)
if SHOT=='xe':    # Coast & Cotton: Outfit-Wechsel im Takt
    LA,TU=ladenplatz('COAST & COTTON','mode');ANZ[0]=15000;Y0=HY-5.2;ZT=[.42,.84,1.26,1.66];F_=[human(None,AUS['sk'],AUS['hair'],a_,b_,wer='m2') for a_,b_ in(('#e8467c','#2b3a67'),('#22b0a4','#f2e6cf'),('#ffd23f','#c84f6b'),('#7a5cff','#1d2433'),('#ff8c42','#2f7f5a'))];[tf(J,'dein.name',2.02) for J in F_];g=G();nn_=40
    for q in range(4):g.tube([(.34*math.cos(a),.30*math.sin(a),.0) for a in[(q/4+k/40)*math.tau for k in range(11)]],.105,'shell',('#ffd23f','#ffffff')[q%2],16)
    g.tube([(0,-.34,.03),(0,-.45,.12),(0,-.45,.20)],[.085,.070,.065],'shell','#ffd23f',16);g.ell((0,-.48,.27),(.115,.12,.105),'shell','#ffd23f',20);g.ell((0,-.61,.25),(.065,.06,.022),'shell','#ff8c1f',14);[g.ell((s*.052,-.575,.305),.019,'eye','#0a0410',10) for s in(-1,1)];ob(g.mesh('ente'),T(0,.02,.66),F_[4]['rumpf']);[wolke((0,Y0-.1,1.75),z-.05,14,5+k,('#ff8fc0','#7fe0ff','#ffe27a','#b7ff9a')[k],.20,.32,.8) for k,z in enumerate(ZT)]
    def f(i,t):
        tueren(TU,i,0.)
        def st(J,q,an):
            if not an:return
            z_=[z for z in ZT if z<=t];w=t-z_[-1] if z_ else 9;A_=[((-.12,.2,0,.06),(-.12,.2,0,-.06)),((-.35,1.5,0,.55),(-2.3,.6,0,-.45)),((-2.4,.5,0,.5),(-.35,1.5,0,-.55)),((-1.4,2.1,0,.35),(-1.4,2.1,0,-.35)),((-.9,.5,0,1.0),(-.9,.5,0,-1.0))][q];steh(J,i,t,(0,Y0,1),(.1,-.35,.35,0,.0)[q],(.0,(.0,.12,-.12,.0,.0)[q],0),0.,1.,0.,*A_,sq=.07*math.exp(-w*7)*math.sin(w*26));mimik(J['F'],i,t,dict(lach=.95,auf=.25*(q==4)),1.,.92 if q<4 else 1.)
        umzieh(F_,i,t,ZT,st)
    runde(f);fahrt(lambda u:((zw(-.35,.25,u),Y0-zw(5.2,4.6,u),2.25),(0,Y0,zw(2.38,2.32,u))),30)
if SHOT=='xf':    # Profil: Avatar im Riesen-Rahmen, Rahmen und Hintergrund wechseln
    strohdorf(feld=(-7.5,7.5,-13.2,-1.2));J=human(None,**AUS,wer='m2') if 0 else human(None,AUS['sk'],AUS['hair'],AUS['shirt'],AUS['pants'],wer='m2');Y0=HY-5.0;ZC=2.05;licht((-2,Y0-3.6,3.2),105,(1,.93,.85),.7);TR=WO('A4','rahmen');TT_=WO('A4','titel');TH=WO('A4','hinter');ZT=[TR+.02,TR+.02+.60,TH+.05,TH+.75,TH+1.35]
    def rahm(k):
        e=_e();g=G();r_=1.12;kr=lambda q,m,rr_:(rr_*math.cos(q/m*math.tau),0,rr_*math.sin(q/m*math.tau))
        if k==0:g.tube([kr(q,60,r_) for q in range(60)],.075,'wood','#b98452',14,closed=True);[g.tube([kr(q*5+w,60,r_+.075*math.cos(w*2.1)) for w in range(3)],.018,'cloth','#e9dcc0',6) for q in range(12)]
        if k==1:g.tube([kr(q,80,r_) for q in range(80)],.095,'gold','#ffc64a',18,closed=True);[g.ell(tuple(Vector(kr(q,16,r_))+Vector((0,-.10,0))),.048,'shell',('#ff4d6d','#46b8ff')[q%2],14) for q in range(16)]
        if k==2:[g.tube([kr(q,80,r_-.10+.045*c) for q in range(80)],.030,'glow',REGEN[c],10,closed=True) for c in range(6)]
        if k==3:
            for q in range(18):p=Vector(kr(q,18,r_));a=q/18*math.tau;[g.tube([tuple(p),tuple(p+Vector((.15*math.cos(a+(w-2)*.38),-.05,.15*math.sin(a+(w-2)*.38))))],[.014,.036],'shell',('#ffd9e6','#ff9dbf')[q%2],8) for w in range(5)]
            g.tube([kr(q,60,r_) for q in range(60)],.05,'shell','#fff4e2',12,closed=True)
        if k==4:g.tube([kr(q,80,r_) for q in range(80)],.10,'shell','#4a2a9a',18,closed=True);rr=random.Random(3);[g.ell(tuple(Vector(kr(rr.random()*60,60,r_+rr.uniform(-.06,.06)))+Vector((0,-.10,0))),rr.uniform(.012,.034),'glow',rr.choice(('#ffffff','#8ff0ff','#ff9df0','#ffe27a')),8) for _ in range(90)]
        ob(g.mesh('rahmen'),None,e);g=G();c=(('#f7e2b0','#6fd3ea'),('#ffb35c','#ff5d7a'),('#2fb6e8','#0b4fae'),('#ffd9a0','#ff7ab0'),('#120a3c','#6a3fd0'))[k];m=40;vs=[(0,.10,0)];co=[C(c[1])]
        for z_ in range(1,9):
            for q in range(m):a=q/m*math.tau;x,z=1.10*z_/8*math.cos(a),1.10*z_/8*math.sin(a);u=(z/1.1+1)/2;vs.append((x,.10,z));co.append(tuple(A_*(1-u)+B_*u for A_,B_ in zip(C(c[0]),C(c[1]))))
        F=[(0,1+(q+1)%m,1+q) for q in range(m)]+[(1+(z_*m)+q,1+(z_*m)+(q+1)%m,1+(z_+1)*m+(q+1)%m,1+(z_+1)*m+q) for z_ in range(7) for q in range(m)];co[0]=tuple((A_+B_)/2 for A_,B_ in zip(C(c[0]),C(c[1])));g.add(vs,F,'glow' if 0 else 'shell',co);rr=random.Random(k)
        if k==4 or k==2:[g.ell((.95*rr.random()**.5*math.cos(a),.06,.95*rr.random()**.5*math.sin(a)),rr.uniform(.01,.03),'glow','#ffffff',8) for a in[rr.random()*6.28 for _ in range(60)]]
        ob(g.mesh('grund'),None,e);return e
    RA=[rahm(k) for k in range(5)];[wolke((0,Y0-.2,ZC),z-.05,16,5+k,REGEN[k],.16,.36,1.35) for k,z in enumerate(ZT[:4])]
    def f(i,t):
        k=min(4,sum(t>=z for z in ZT[:4]));w=t-([0]+ZT)[k];b=1+.10*math.exp(-w*7)*math.cos(w*24)
        for q,e in enumerate(RA):key(e,i,T(0,Y0+.16,ZC,0,0,0,b) if q==k else T(0,0,-40,s=.001))
        A_=[((-.12,.2,0,.06),(-.12,.2,0,-.06)),((-1.4,2.1,0,.30),(-.12,.2,0,-.06)),((-2.3,.6,0,.45),(-2.3,.6,0,-.45)),((-.35,1.5,0,.55),(-2.3,.6,0,-.45)),((-1.5,1.9,0,-.15),(-1.5,1.9,0,.15))][k];steh(J,i,t,(0,Y0+.02,.98),(0,-.2,0,.25,0)[k],(0,(0,.12,0,-.12,.08*math.sin(t*6))[k],0),0.,1.,0.,*A_);mimik(J['F'],i,t,dict(lach=.95,auf=.2*(k%2)),1.,.92)
    runde(f);fahrt(lambda u:((zw(.30,-.12,u),Y0-zw(4.9,4.4,u),2.2),(0,Y0,zw(2.22,2.25,u))),29)
if SHOT=='xg':    # EINZUG! – Buchstaben krachen in den Sand
    strohdorf();ob(hut(True,3),T(-2.9,HY+1.8,1));ob(hut(False,6),T(3.0,HY+1.9,1));I=ich();TE_=WO('E1','einzug');TF=WO('E1','folg');Y0=HY-5.3;BU=[buchstabe(c,FI,1.05,REGEN[k]) for k,c in enumerate('EINZUG')];XB=[-1.17,-.80,-.45,.02,.56,1.10];licht((-1.8,Y0-4.,3.2),120,(1,.93,.85),.7);[wolke((XB[k],Y0-1.05,1.15),TE_+.045*k,9,k,'#ead9b4',.10,.5,.55) for k in range(6)];K=krabbe();KI_=[human(None,*PAL[(k*2+1)%len(PAL)],k%2==0) for k in range(2)]
    def f(i,t):
        zg=sm(TF-.1,TF+.1,t)*(1-sm(TE_-.25,TE_-.1,t));hu=t>=TE_-.02;w=t-TE_
        steh(I,i,t,(0,Y0,1),0,(.02,.04*math.sin(t*4),0),.05*zg,1.,.22*max(0,math.sin(max(0,w)*9))*(hu and w<1.05),(-.12,.2,0,.06) if not hu else (-2.65+.2*math.sin(t*20),.25,0,-.40),(-1.50*zg-.12,.12+.08*(1-zg),0,-.05) if not hu else (-2.65+.2*math.cos(t*20),.25,0,.40));mund(I,i,t,'E1',False,.96,(0,0),lach=.8,braue=.02)
        for k,o in enumerate(BU):
            q=(w-.045*k)/.13+1
            if q<0:key(o,i,T(0,0,-40,s=.001));continue
            v=max(0,(w-.045*k));s_=.18*math.exp(-v*8)*math.cos(v*26) if v>0 else -.1;key(o,i,T(XB[k],Y0-1.0,1.27+4.2*max(0,1-q),math.pi/2,0,(-1)**k*.06,(.74*(1+s_),.74*(1-1.3*s_),.74*(1+s_))))
        for k,J in enumerate(KI_):tanz(J,i,t,((-1.75,1.75)[k],Y0+.9,1),(.2,-.2)[k],t*2.1+k*.5,1.,.15,k);mimik(J['F'],i,t,dict(lach=.95,auf=.3),1.,.9)
        weg_(K,i)
    runde(f);fahrt(lambda u:(Vector((.22-.2*u,Y0-zw(5.3,6.2,sm(.45,.62,u)),2.15))+beben(u*n/FPS,[TE_+.045*k for k in range(0,6,2)],.07,7),(0,Y0,zw(2.25,2.12,u))),30)
if SHOT=='xh':    # über Nacht: Krabben hämmern, die Hütte wächst
    nacht(.95);strohdorf(sonne=False);TB1=.62;r=_e();ob(hut(False,7),None,r);H1=ob(hut(True,3),T(-5.2,HY+1.8,1));KR=[krabbe() for _ in range(4)];HM=[]
    for K in KR:g=G();g.tube([(0,0,-.1),(0,0,.40)],.024,'wood','#c98d50',10);g.box((0,0,.42),(.12,.26,.12),'gold','#9fb0bf',.02);ob(g.mesh('hammer'),T(0,-.03,.10),K['schR']);g=G();g.lathe([(.15,.0),(.145,.05),(.10,.12),(.001,.15)],'shell','#ffd23f',22);g.lathe([(.15,0),(.19,-.005),(.19,.01),(.15,.02)],'shell','#ffd23f',22);ob(g.mesh('helm'),T(0,.02,.52,0,0,0,1.),K['body'])
    b,tx=schild('@dein.name',FI,w=2.2,sz=.34);SM=T(0,HY-3.0,1,0,0,0,1.);fall(ob(b),SM,1.10,6,.22,.16);fall(ob(tx),SM@T(0,-.06,.72,math.pi/2),1.10,6,.22,0.);licht((-2.6,HY-5.,3.4),420,(1,.70,.40),.6);licht((3.,HY-4.5,3.),260,(1,.78,.5),.6);wolke((0,HY-1.4,1.7),.10,24,3,'#e9d6b0',.34,1.1,2.1);wolke((0,HY-1.6,2.6),TB1,24,4,'#fff3d8',.32,.6,2.2);sterne((0,HY-2.2,3.),TB1+.05,40,6,3.6)
    def f(i,t):
        u=min(1,t/TB1);w=max(0,t-TB1);s=.18+.72*(math.floor(u*4)/4+.25*sm(0,1,(u*4)%1)) if t<TB1 else 1+.14*math.exp(-w*7)*math.cos(w*22);key(r,i,T(0,HY,1.0-.9*(1-u)*0,0,.03*math.sin(t*60)*(t<TB1),0,(1+.10*(1-min(1,s)) if t<TB1 else 2-s,)*2+(max(.12,s),)))
        for k,K in enumerate(KR):x,y,a=((-2.35,-1.9,-1.2),(2.35,-1.9,1.2),(-1.55,-3.0,-.4),(1.6,-3.0,.45))[k];kra(K,i,t,(x,HY+y,1.),a+math.pi*(k<2)*0,1.25,k,1.0+1.0*math.sin(t*22+k*1.9) if t<TB1+.3 else 1.6+.4*math.sin(t*14+k),0.)
    runde(f);fahrt(lambda u:(Vector((zw(-1.0,.3,u),HY-zw(9.6,8.9,u),2.4))+beben(u*n/FPS,[TB1,1.32],.10,7),(0,HY,2.45)),29)
if SHOT=='xi':    # alle feiern vor der Einhorn-Hütte
    strohdorf();r,h,M=hornhuette(0,HY+1.2);h.matrix_basis=M;Y0=HY-5.2;licht((-2,Y0-4.,3.4),130,(1,.93,.85),.8);FG=[(buddy(),'buddiesmum91',0,0,1.99),(dilara(True),'dilara.kss1',-1.05,.15,2.0),(luisa(True),'_luisa906',1.05,.15,2.0)];[schuerze(a[0]) for a in FG[1:]]
    for k,(x,y) in enumerate(((-1.75,1.5),(1.75,1.5),(-.62,1.75),(.62,1.75))):FG.append((human(None,*PAL[(k*3+2)%len(PAL)],k%2==0),NAMEN[k+8],x,y,2.42+.24*(k>1)))
    [tf(J,nm,z) for J,nm,_,_,z in FG];K=krabbe();GE=guenther();kf=[]
    rr=random.Random(3);g=G()
    KO_=[]
    for q in range(110):g=G() if q<6 else g;(g.box((0,0,0),(.075,.012,.05),'cloth',REGEN[q],.003),KO_.append(g.mesh('k'))) if q<6 else None
    KP=[(ob(KO_[q%6]),rr.uniform(-3,3),rr.uniform(-2.2,3),rr.random()*4.5,rr.uniform(.9,1.7),rr.random()*6) for q in range(170)]
    def f(i,t):
        for k,(J,_,x,y,_) in enumerate(FG):tanz(J,i,t,(x,Y0+y,1),-.12*x,t*2.15+(k%2)*.0,1.,.17,k%3==1);mimik(J['F'],i,t,dict(lach=1.,auf=.35+.25*math.sin(t*9+k)),1.,.92)
        kra(K,i,t,(-1.45+.1*math.sin(t*3),Y0-.95,1+.12*abs(math.sin(t*6.7))),.35,1.1,0.,1.5+.6*math.sin(t*13),0.);gan(GE,i,t,(1.55,Y0-.8,1+.05*abs(math.sin(t*6.7))),-.4,.95,.5+.4*math.sin(t*13),.35,1.,((1.2+.7*math.sin(t*13),.2),(1.2+.7*math.cos(t*13),.2)),(0,.15*math.sin(t*6.7),0),0.)
        for o,x,y,z,v,p in KP:key(o,i,T(x+.2*math.sin(t*2+p),Y0+y,1.05+(z-v*t)%4.5,t*6+p,t*4,p))
    runde(f);fahrt(lambda u:((zw(-.9,.6,u),Y0-zw(6.9,6.1,u),zw(2.6,2.35,u)),(0,Y0+1.,zw(2.45,2.5,u))),29)
