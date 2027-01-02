exec(open(HIER+'/vorspann8.py').read())
# d1: „Er hat die KRONE!“ – Cappy auf dem Platz, hinter ihr sitzen alle verdutzt. d2: quer durch die Dönerbude. d3: alle hinterher, auf die Kamera zu
tag()
if SHOT=='d1':
    insel();meer();r_,TO=torpalast();platz12();L_=[bewohner(x) for x in CREW];J=cappy(dicht=1.5);CY=-25.2;licht((-3.,CY-4.,4.2),300,(1.,.92,.8),1.2);TK=WO('K1','krone')-.05;PO=[(-1.55,2.9),(1.6,3.1),(-2.75,4.6),(2.8,4.9),(-1.35,6.4),(1.45,6.6),(-3.3,7.6),(3.4,7.9),(-1.9,9.6),(2.0,9.8)]
    for J_,e,z in TAGS:e.scale=(1.12,)*3;J_['taghoch']=-.42
    def f(i,t):
        k=S_(TK,TK+.14,t);hp=.30*math.sin(PI_*max(0,min(1,(t-TK)/.28)));cap(J,i,t,(0,CY,1.07),.0,1.45,maul=max(1.25*spr('K1',t),.5*(1-k)*S_(.05,.15,t)*0),kopf=(-.34*(1-S_(.28,.46,t))-.06,.05*math.sin(t*30)*k,.55*(1-S_(.28,.46,t))+.05*math.sin(t*9)),braue=.9,trau=.35*k,ohr=1.9,hop=hp,blinz=False,blick=(0,.0));blatt(J,i,t,1.2)
        for q,J_ in enumerate(L_):x,y=PO[q];plumps(J_,i,t,(x,CY+y,1.07),-x*.05,q);mimik(J_['F'],i,t,dict(oh=.55+.2*math.sin(t*3+q)),1.,1.,(0,.6),.8)
    runde(f);fahrt(lambda u:(lambda t:((.25-.2*u,CY-5.4+1.1*S_(TK-.05,TK+.12,t),2.35),(0,CY+.6,2.15)))(u*(n-1)/FPS),25)
if SHOT=='d2':
    insel(paths=False);meer();BY=-103.;BU,S_p=doener(FT,FI);BU.matrix_basis=T(0,BY,1);dorf(keep=lambda x,y:-92<y<-50 and abs(x)<50);PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,BY+y,1,0,0,k*1.7,.95)) for k,(x,y) in enumerate(((-5.4,1.2),(5.6,1.4),(-8.2,3.),(8.4,2.5)))];F=karpfen(True);licht((-2.5,BY-7.,4.),420,(1.,.92,.8),1.4)
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(6,9.5),BY-rr.uniform(-1.6,6),.99,0,0,q)) for q in range(40)]
    TC=.62;VX=6.4;L_=[bewohner(x) for x in('lennardplegt','dilara.kss1','lp_art18')];DK=doener_riesig(FT);DK=DK['root'] if isinstance(DK,dict) else DK[0] if isinstance(DK,(tuple,list)) else DK;DW=_e();DK.parent=DW;bpy.context.view_layer.update();AL=[DK]+list(DK.children_recursive);LZ=1.0-.30*min((o.matrix_world@Vector(c)).z for o in AL if o.type=='MESH' for c in o.bound_box)
    for J_,e,z in TAGS:e.scale=(1.25,)*3
    FY_=BY-2.15
    def f(i,t):
        x=-5.2+VX*t;h,nn=huepfweg(t+.15,1.75,1.15);karp(F,i,t,T(x,FY_,1.0+1.08+h,0,0,PI_/2)@T(0,0,0,-.42*nn,.06*math.sin(t*20),-.38,1.15),.75,15.,.75*(t<TC),lid=.15,braue=.6,fin=.7)
        # Riesen-Döner: steht vor der Theke, fliegt beim Rammen in hohem Bogen auf den Kopf der Kamera zu
        w=t-TC;key(DW,i,T(-.45,BY-1.0,LZ,0,0,0,.30) if w<0 else T(-.45+2.6*w,BY-1.0-2.2*w,LZ+5.2*w-5.0*w*w,5*w,6*w,0,.30));key(S_p,i,T(-.35,1.1,1.25,0,0,t*(2+30*(t>TC))))
        for q,J_ in enumerate(L_):xx=x-3.0-1.15*q;sprint(J_,i,t*2.9+q*.37,(xx,FY_+.25-.55*(q%2),1.02),PI_/2,1.);mimik(J_['F'],i,t,dict(ruf=.8),1.,.95,(0,0),-.4)
    runde(f);truemmer((-.4,BY-1.2,2.2),TC,46,8) if 0 else None;rr=random.Random(5);W_=[]
    for q in range(60):
        g=G();c=('#6bbf3f','#e3322f','#fff3e0','#8a4c22','#ffffff')[q%5]
        if q%5==0:g.ell((0,0,0),(.10,.07,.018),'leaf',c,9)
        elif q%5==1:g.lathe([(.001,-.02),(.085,-.02),(.085,.02),(.001,.02)],'shell',c,16)
        elif q%5==2:g.tube([(.07*math.cos(a),.07*math.sin(a),0) for a in(k/10*math.tau for k in range(10))],.013,'shell',c,6,closed=True)
        else:g.box((0,0,0),(.13,.06,.03),'cloth',c,.01)
        W_.append((ob(g.mesh('zut')),TC+rr.random()*.05,(-.4+rr.uniform(-.7,.7),BY-.6,2.2),(rr.uniform(-1.,4.5),rr.uniform(-4.2,-.6),rr.uniform(2.,6.)),(rr.uniform(-12,12),rr.uniform(-9,9),rr.uniform(-9,9))))
    wurfteile(W_,0,n,FPS);HOOK.append(lambda i:[setattr(x[0],'hide_render',i/FPS<TC) for x in W_]);fahrt(lambda u:(lambda t:((-.9+2.1*S_(.1,1.7,t),BY-8.7,2.5+.10*math.exp(-max(0,t-TC)*6)*math.sin(t*60)*(t>TC)),(-.9+2.3*S_(.1,1.7,t),BY,3.0)))(u*(n-1)/FPS),24)
if SHOT=='d3':
    insel();meer();platz12(False);r_,TO=torpalast();dorf(keep=lambda x,y:-100<y<-40 and abs(x)<40);strandkram();F=karpfen(True);L_=[bewohner(x) for x in CREW];J=cappy(dicht=1.2);V_=6.2;Y0=-56.;licht((0,0,0),0,(1,1,1));KL=licht((-2.,Y0,5.),360,(1.,.93,.84),1.5)
    PO=[(-.75,0),(.80,.35),(-1.75,.9),(1.80,1.2),(-.05,1.55),(-1.05,2.3),(1.05,2.6),(2.2,3.0),(-2.1,3.1),(.1,3.6)]
    for q,(J_,e,z) in enumerate(TAGS):e.scale=(1.55,)*3;J_['taghoch']=.0+.045*PO[q][1]
    def f(i,t):
        y=Y0-V_*t;h,nn=huepfweg(t+.1,1.9,.95);karp(F,i,t,T(1.0+.2*math.sin(t*4),y-1.5,1.0+.80+h*.8,-.38*nn,.10*math.sin(t*12),.16*math.sin(t*4)-.1,1.0),.7,15.,.35+.3*math.sin(t*9),lid=.15,braue=.5,fin=.7);key(KL,i,T(-2.2,y-5.5,5.2))
        for q,J_ in enumerate(L_):a,b=PO[q];sprint(J_,i,t*2.9+q*.37,(a*.98-.25,y+1.2+b*1.25,1.0),.03*a,1.);mimik(J_['F'],i,t,dict(ruf=.55+.3*math.sin(t*6+q)),1.,.95,(0,0),-.3)
        galopp(J,i,t,(-1.75,y-1.2,1.0),.12,t*2.3,maul=1.15*spr('K1',t),kopf=(-.10,0,-.10),braue=.8,ohr=1.6,s=1.1);blatt(J,i,t,1.2)
    runde(f);fahrt(lambda u:(lambda t:((.35-.3*u,Y0-V_*t-7.3,4.1),(-.05,Y0-V_*t+1.2,1.75)))(u*(n-1)/FPS),25)
