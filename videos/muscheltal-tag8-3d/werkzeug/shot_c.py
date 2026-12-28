exec(open(HIER+'/vorspann8.py').read())
MY=-13.5;NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
def rauch(P,m,t0,dt,hoch=4.,gr=.9,dk=.8,seed=2):   # aufsteigende Rauchballen, fortlaufend
    rr=random.Random(seed);g=G();[g.ell((rr.uniform(-.35,.35),rr.uniform(-.35,.35),rr.uniform(-.3,.3)),rr.uniform(.4,.65),'matte','#888',18) for _ in range(6)];me=nurmat(g.mesh('rauch8'),feuermat())
    for q in range(m):
        o=ob(me);o.visible_shadow=False;z0=t0+q*dt;dx,dy=rr.gauss(0,.6),rr.gauss(0,.4);D=1.5
        for i in range(-1,n+1):
            w=(i/FPS-z0)/D
            if 0<=w<1:key(o,i,T(P[0]+dx*w*1.6+rr.uniform(-.0,.0),P[1]+dy*w,P[2]+hoch*w,q+w,q*2,q*3+w,gr*(.25+1.2*w)));o.color=(dk*min(1,w*8)*(1-w)**1.2,.30*(1-w)**4,0,1);o.keyframe_insert('color',frame=i)
            else:key(o,i,T(0,0,-90,s=.001))
def funkschrift(s,P,b,h,t0,nf=1500,seed=4,D0=.42):   # Feuerwerk schreibt einen Namen: Funken fliegen aus der Mitte an ihren Platz und glitzern
    me=text(s,FT,h,.002,b,'#fff');me.calc_loop_triangles();vv=[v.co.copy() for v in me.vertices];tr=[t_ for t_ in me.loop_triangles if abs(t_.normal.z)>.9 and sum(vv[k].z for k in t_.vertices)>=0];ar=np.array([t_.area for t_ in tr]);rr=random.Random(seed);ci=np.cumsum(ar/ar.sum());Q=[]
    for q in range(nf):
        t_=tr[min(len(tr)-1,int(np.searchsorted(ci,(q+rr.random())/nf)))];a,b_=rr.random(),rr.random()
        if a+b_>1:a,b_=1-a,1-b_
        v=vv[t_.vertices[0]]*(1-a-b_)+vv[t_.vertices[1]]*a+vv[t_.vertices[2]]*b_;Q.append((Vector((v.x,rr.uniform(-.15,.15),v.y)),rr.random(),rr.choice(('#ffd84a','#fff1b0','#ffb52e','#ff9ad0')),rr.uniform(.75,1.3)))
    o=ob(bpy.data.meshes.new('fs'));o.visible_shadow=False;C0=Vector(P)
    def hk(f):
        t=f/24-t0;g=G()
        if t>=0:
            u=1-(1-min(1,t/D0))**3;r_=h*.0165
            for v,a,c,s_ in Q:
                p=C0+v*u+Vector((0,0,-.10*max(0,t-.9)**2));fl=.70+.45*math.sin(t*17+a*40);k=r_*s_*fl
                if t<D0:q0=C0+v*(1-(1-max(0,min(1,(t-.06)/D0)))**3);g.tube([tuple(q0),tuple(p)],[k*.3,k*1.1],'glow',c,4)
                else:g.ell(tuple(p),(k,k,k),'glow',c,6)
        else:g.ell((0,0,-60),.01,'glow','#fff',5)
        old=o.data;o.data=g.mesh('fs');bpy.data.meshes.remove(old)
    HOOK.append(hk)
def szene(k=1.,nk=143):himmel8(k);insel();palastplatz();return losmaschine(T(0,MY,1.),nk)
if SHOT=='c1':    # Die Maschine klemmt: rüttelt, raucht, Schrauben fliegen
    LM=szene();TK=WO('P1','klemmt')-.12;licht((-3.4,MY-7.5,6.),1200,(1.,.76,.52),1.);licht((4.,MY-5.,4.),600,(.62,.60,1.),1.);RO=licht((0,MY-3.,4.4),0,(1.,.10,.05),.6);J=cappy(dicht=1.05);L_=[figur(q,NM8[q]) for q in range(6)];PO=[(-2.2,-5.2),(2.5,-5.4),(-3.6,-4.2),(3.9,-4.0),(-1.2,-6.6),(1.6,-7.0)]
    rauch((0,MY-1.2,8.2),16,TK,.09,4.2,1.0);rauch((-1.5,MY-2.2,4.0),12,TK+.05,.11,3.,.62,.7,5);rr=random.Random(3);SR_=[]
    for q in range(18):
        g=G();g.lathe([(.001,.10),(.11,.10),(.12,.06),(.12,.02),(.045,.0),(.045,-.24),(.001,-.25)],'gold','#dfe3ea',12);[g.tube([(.048*math.cos(a+k*.7),.048*math.sin(a+k*.7),-.02-.028*k) for a in(j/10*math.tau for j in range(11))],.010,'gold','#aeb4c0',5) for k in range(8)];a=rr.uniform(-1,1);SR_.append((ob(g.mesh('schraube')),TK+.05+rr.random()*.9,(a*2.,MY-2.2,rr.uniform(3.4,5.)),(a*4.5,rr.uniform(-6,-3),rr.uniform(2.5,6.5)),(rr.uniform(-14,14),rr.uniform(-14,14),6.)))
    wurfteile(SR_,0,n,FPS)
    def f(i,t):
        k=S_(TK,TK+.08,t);d=math.sin(t*52)*.07*k;key(LM['root'],i,T(d,MY,1.+.04*k*abs(math.sin(t*37)),.0,.035*k*math.sin(t*31),.02*k*math.sin(t*43)));ph=min(t,TK)*8.+.12*k*math.sin(t*45);wirbel(LM,i,t,1.,ph);lauf(LM,i,t,10 if t<TK else 40);RO.data.energy=k*900*(.55+.45*math.sin(t*22));RO.data.keyframe_insert('energy',frame=i)
        cap(J,i,t,(.35,MY-7.9+.35*S_(TK,TK+.2,t),1.),2.75-.6*S_(TK+.3,TK+.6,t),maul=.2+.5*k,kopf=(-.40,.2*k,.2),braue=.9,hop=.20*math.sin(math.pi*min(1,max(0,(t-TK)/.25))),ohr=1.5+k,lid=0);blatt(J,i,t,.5+k)
        for q,Z in enumerate(L_):x,y=PO[q];e=S_(TK,TK+.2,t);steh(Z,i,t,(x,MY+y-.5*e,1.),math.pi+x*.13+.5*e*(1 if x<0 else -1),(-.35,0,0),-.10*e,L=(-.5-1.3*e,.8+1.0*e,0,.1),R_=(-.5-1.3*e,.8+1.0*e,0,-.1));mund(Z,i,t,trocken=False,lach=.7*(1-e),oh=.7*e,off=1.15)
    runde(f);fahrt(lambda u:((1.9-.7*u+.05*math.sin(u*190)*(u>(TK/(n/FPS))),MY-12.0+1.3*u,2.7),(0,MY,5.2-.2*u)),25)
if SHOT=='c2':    # „Ich mach das.“ Cappy holt aus und tritt nach hinten aus
    LM=szene(1.,143);X=2.55;Y=MY-3.05;J=cappy(dicht=1.35);TT=WO('C3','das')+.34;licht((X-1.9,Y-3.2,3.4),190,(1.,.80,.60),.6);licht((2.6,Y-1.,2.8),130,(1.,.35,.2),.6);rauch((0,MY-2.,3.4),14,-1.2,.12,2.6,.6,.6,5);HOOK.append(funken((X-.15,MY-2.25,1.7),70,3,'#ffe28a',1.6,TT+.08,.6,3.,.03))
    def f(i,t):
        k=S_(TT-.22,TT,t);v=S_(TT,TT+.09,t)*(1-S_(TT+.22,TT+.45,t));w=t-TT-.08;b=.12*math.exp(-w*5)*math.sin(w*55) if w>0 else .012*math.sin(t*50);key(LM['root'],i,T(b,MY+.02,1.,.10*math.exp(-w*4)*math.sin(w*20) if w>0 else 0,0,0));wirbel(LM,i,t,1.,2.+.1*math.sin(t*45));lauf(LM,i,t,40)
        cap(J,i,t,(0,0,0),0,maul=spr('C3',t)*.6+.2*v,kopf=(.10-.25*v+.2*k*(1-v),.10*(1-k),.22*(1-k)),braue=-.9,lid=.30,blinz=False,beine=(.05,.05,-.55*k*(1-v)+1.5*v,-.55*k*(1-v)+1.5*v),ohr=.6);key(J['root'],i,T(X,Y-.10*k-.06*v,1.+.10*v,0,0,-.10)@T(rx=.42*v-.07*k*(1-v)))  ;blatt(J,i,t,.4+v)
    runde(f);fahrt(lambda u:((X+1.05-.15*u,Y-2.75,1.70),(X-.42,Y+.35,1.92)),29)
if SHOT=='c3':    # Die Kugel schießt wie eine Rakete hoch, das Feuerwerk schreibt den Namen
    lib.NIGHT[0]=.8;nachthimmel(.75);insel();palastplatz();LM=losmaschine(T(0,MY,1.),70);T0=.06;TX=WO('P2','lucia')-.05;CX_=Vector((0,MY+9.,24.));K=loskugel(0,'?',.55,True);KL=licht((0,0,0),2500,(1.,.65,.25),.4);L_=[figur(q,NM8[q]) for q in range(6)];PO=[(-1.9,-5.2),(1.8,-5.6),(-3.1,-4.),(3.3,-4.2),(-.7,-6.6),(.9,-6.8)];FL=licht((0,MY-3.,19.),0,(1.,.78,.42),3.);licht((-3.,MY-8.,5.),500,(1.,.76,.52),1.)
    funkschrift('@lucia.krschbr',CX_,17.5,4.2,TX,3600);fw=feuerwerk([(TX+.10,(-6.5,MY+14,36.),'#ff4fa0',7,110),(TX+.35,(7,MY+14,37.),'#4dd4ff',7,110),(TX+.6,(-8,MY+14,17.),'#6bff7a',6,90),(TX+.85,(8.5,MY+14,17.5),'#b98cff',6,90)]);FO=ob(bpy.data.meshes.new('fw'));FO.visible_shadow=False
    def fh(f_):old=FO.data;FO.data=fw(f_/24);bpy.data.meshes.remove(old)
    HOOK.append(fh);SPU=ob(bpy.data.meshes.new('sp'));SPU.visible_shadow=False;p0=Vector((-1.3,MY-1.8,4.3));rr=random.Random(6);SK=[(rr.random(),Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(0,1)))) for _ in range(170)]
    def kp(t):u=max(0,min(1,(t-T0)/(TX-T0)));u=u**1.25;p=p0.lerp(CX_,u);p.x+=1.8*math.sin(u*math.pi)*math.sin(u*9);return p
    def sp(f_):
        t=f_/24;g=G();g.ell((0,0,-60),.01,'glow','#fff',5)
        for a,v in SK:
            tt=T0+(TX-T0)*a;w=t-tt
            if 0<=w<.45:q_=kp(tt)+v*(.10+w*.9)-Vector((0,0,3*w*w));g.ell(tuple(q_),.075*(1-w/.45)+.004,'glow','#ffb54a' if a*7%1>.4 else '#ffe9b0',6)
        old=SPU.data;SPU.data=g.mesh('sp');bpy.data.meshes.remove(old)
    HOOK.append(sp)
    def f(i,t):
        p=kp(t);key(K,i,T(p.x,p.y,p.z,t*9,t*5,0) if t<TX else T(0,0,-90,s=.001));key(KL,i,T(p.x,p.y-.9,p.z));KL.data.energy=2500 if t<TX else 0;KL.data.keyframe_insert('energy',frame=i);FL.data.energy=26000*S_(TX-.02,TX+.04,t)*(.35+.65*math.exp(-max(0,t-TX)*2.2));FL.data.keyframe_insert('energy',frame=i);wirbel(LM,i,t,1.,t*6);lauf(LM,i,t,16)
        for q,Z in enumerate(L_):x,y=PO[q];e=S_(TX,TX+.25,t);h=.16*abs(math.sin(t*7.5+q))*e;steh(Z,i,t,(x,MY+y,1.),math.pi+x*.05,(-.62,0,0),-.06,1.,h,(-.9-1.7*e,.6-.3*e,0,-.2),(-.9-1.7*e,.6-.3*e,0,.2),boden=h<.02);mund(Z,i,t,trocken=False,lach=.9,ruf=.7*e,off=1.1)
    runde(f)
    def k(u):t=u*(n-1)/FPS;w=S_(T0,TX+.05,t);return (.5-.5*u,MY-19.5-1.8*w,2.4+.3*u),(0,MY+4.*w,6.+12.2*w)
    fahrt(k,30)
if SHOT=='c4':    # Lucia auf der Palasttreppe: Palast-Fest, Lichterketten, Feuerwerk, großer goldener Zeiger auf „JETZT!“
    lib.NIGHT[0]=.8;nachthimmel(.95);insel();platz();YS=-24.5;A=human(None,'#f0c39c','#5a2f18','#ffc22e','#2f4f8a',True,wer='f1');TW=WO('P3','wann')-.1;TF_=WO('P3','palast-f')-.05;TD=WO('P3','dringend')
    g=G();m=18;P=[];[P.append((.215*math.cos(a),-.02+.165*math.sin(a),.86+.20*math.cos(a-.35))) for a in(q/36*math.tau for q in range(37))];g.tube(P,.028,'cloth','#d6146c',8,closed=True);g.ell((-.03,-.195,.97),(.055,.02,.055),'gold','#ffc64a',20);
    GS=goldschild('@lucia.krschbr',None,2.75,.64);g=G();[g.tube([(s*1.05,.05,-1.1),(s*1.05,.05,.0)],.04,'gold','#ffc64a',10) for s in(-1,1)];ob(g.mesh('pf'),None,GS)
    # Fest-Uhr: große goldene Uhr, Zeiger dreht wild und bleibt auf dem Stern stehen
    UH=_e(T(0,YS+3.2,1.));g=G();g.tube([(0,.1,0),(0,.1,2.6)],.10,'gold','#ffc64a',14);g.lathe([(.001,0),(.7,0),(.6,.12),(.14,.22)],'gold','#ffc64a',32,(0,.1,0));ob(g.mesh('uf'),None,UH);g=G();h=G();h.lathe([(.001,0),(1.30,0),(1.42,.06),(1.42,.20),(.001,.22)],'gold','#ffc64a',72);g.add([(v[0],-v[2]+.16,v[1]) for v in h.v],[t_[::-1] for t_ in h.f],'gold','#ffc64a');h=G();h.lathe([(.001,0),(1.27,0),(1.27,.03),(.001,.031)],'matte','#fff',72);g.add([(v[0],-v[2]-.045,v[1]) for v in h.v],[t_[::-1] for t_ in h.f],'matte','#fff6e2')
    for q in range(12):a=q/12*math.tau;g.ell((1.08*math.sin(a),-.09,1.08*math.cos(a)),(.075 if q%3 else .11,.03,.075 if q%3 else .11),'shell',KF[q%7],16)
    ob(g.mesh('uz'),T(0,0,3.75),UH);ob(text('FEST',FT,.40,.02,1.3,'#d6146c'),T(0,-.10,3.42,math.pi/2),UH);ZE=_e(T(0,-.13,3.75),UH);g=G();g.tube([(0,0,-.16),(0,0,.66)],[.055,.045],'shell','#d6146c',12);g.add([(-.15,0,.62),(.15,0,.62),(0,0,.94),(0,-.05,.66)],[(0,1,3),(1,2,3),(2,0,3)],'shell','#d6146c',False);g.ell((0,0,0),(.12,.06,.12),'gold','#ffc64a',20);ob(g.mesh('zeiger'),None,ZE)
    [lichterkette((-7,YS+4.+q*2.,6.4+q*.3),(7,YS+4.+q*2.,6.4+q*.3),1.1,17,None,.03,.12,q) for q in range(2)];licht((-2.4,YS-4.2,4.2),430,(1.,.80,.58),.8);licht((2.8,YS-2.,3.2),260,(.72,.66,1.),.7);FL=licht((0,YS+1.,13.),0,(1.,.70,.60),2.5);fw=feuerwerk([(TF_-.05,(-9,14,25.),'#ff4fa0',8,120),(TF_+.18,(9,14,27.),'#ffd23f',8,120),(TF_+.5,(-4,18,31.),'#4dd4ff',8,120),(TF_+.9,(8,16,22.),'#6bff7a',7,110),(TF_+1.3,(-9,15,23.),'#b98cff',8,120),(TF_+1.7,(5,16,30.),'#ff8c42',8,120),(TF_+2.2,(-6,15,27.),'#ffd23f',8,120)]);FO=ob(bpy.data.meshes.new('fw'));FO.visible_shadow=False
    def fh(f_):old=FO.data;FO.data=fw(f_/24);bpy.data.meshes.remove(old)
    HOOK.append(fh);L_=[figur(q,NM8[q],q==1) for q in range(8)];PO=[(-1.7,.3),(1.75,.35),(-2.6,1.2),(2.6,1.3),(-1.55,1.7),(1.6,1.8),(-3.4,2.3),(3.4,2.4)];J=cappy(dicht=1.05);HOOK.append(konfetti((0,YS,1.),(9,7,8),200,9,1.4,TF_))
    def f(i,t):
        z=S_(TW-.05,TF_+.1,t);wi=(1-(1-z)**2)*math.tau*3+.10*math.exp(-max(0,t-TF_-.1)*5)*math.sin(max(0,t-TF_-.1)*22)-.0;key(ZE,i,T(0,-.13,3.75,0,wi,0));e=S_(TF_,TF_+.2,t);dr=S_(TD-.25,TD,t);h=.10*abs(math.sin(t*7.4))*e*(1-dr);steh(A,i,t,(0,YS-.7,1.),.05*math.sin(t*2),(-.10,.06*math.sin(t*3),.05),0,1.12,h,(-2.3*e*(1-dr)-.9*(1-e)-.6*dr,.35+1.1*(1-e)*(1-dr)+.9*dr,0,-.25),(-2.5*e*(1-dr)-.35-1.4*dr,.30+.5*dr,0,.22),boden=h<.02);mund(A,i,t,trocken=False,lach=1.,ruf=.5*e,off=1.1)
        key(GS,i,T(0,YS-1.45,1.42,-.10,.012*math.sin(t*3),0,.98));cap(J,i,t,(-1.25,YS-1.05,1.),.40,maul=.5+.2*math.sin(t*8),kopf=(-.22,.1*math.sin(t*4),.3),braue=.8,hop=.16*abs(math.sin(t*8))*e,ohr=1.+e);blatt(J,i,t,.8);FL.data.energy=3000*sum(math.exp(-(t-a)*4) for a in(TF_-.05,TF_+.18,TF_+.5,TF_+.9,TF_+1.3,TF_+1.7,TF_+2.2) if t>=a);FL.data.keyframe_insert('energy',frame=i)
        for q,Z in enumerate(L_):p=PO[q];tanz(Z,i,t,(p[0],YS+p[1],1.),-.10*p[0],t*2.4+q*.13,.4+.6*e,.06+.14*e,0 if e>.5 else 1);mund(Z,i,t,trocken=False,lach=1.,ruf=.7*e,off=1.05)
    runde(f);fahrt(lambda u:((-1.1+1.8*u,YS-6.4+.7*u,2.1),(0,YS+.6,2.85)),26)
