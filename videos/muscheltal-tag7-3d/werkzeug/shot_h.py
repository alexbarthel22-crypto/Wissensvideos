exec(open(HIER+'/vorspann7.py').read())
if SHOT=='h1':    # Palast-Fest: der Muschelpalast bei Nacht, Feuerwerk, alle tanzen
    lib.NIGHT[0]=.8;nachthimmel(mond=2.2);insel();meer(.6);platz();Y0=-28.;TW=WO('P2','wann');TF=WO('P2','palast-fest');BU=[(TF-.05+.21*q,(((q*37)%44)-22,-2+((q*23)%22),25+((q*11)%9)),['#ff4f9a','#ffc23a','#4fd8ff','#a46bff','#7ad04f'][q%5],10,120) for q in range(11)];FW=feuerwerk(BU);fo=ob(FW(-9));me_=fo.data
    def hf(fr):
        global fo
        old=fo.data;fo.data=FW(fr/24);bpy.data.meshes.remove(old)
    HOOK.append(hf);NM=CAST+['johanna_8.12','e.l0780'];L_=[figur(q,NM[q],q in(1,4,7)) for q in range(11)];J=cappy(dicht=.9);WA=[licht((x,Y0-6.,6.),900,c,1.) for x,c in((-5,(1.,.62,.38)),(5,(.8,.55,1.)))];licht((0,-9.,3.),2600,(1.,.60,.42),1.);PO=[(-1.7,-3.4),(1.8,-3.1),(-.75,-1.6),(.95,-1.3),(-2.6,-.4),(2.7,-.2),(-1.4,1.),(1.3,1.4),(-3.5,2.4),(3.4,2.7),(0,3.1)]
    HOOK.append(konfetti((0,Y0-1,1.),(10,8,9),260,7,1.4))
    def f(i,t):
        b=t*2.25;s_=math.sin(math.pi*b);h=abs(s_);cap(J,i,t,(0,Y0-4.,1.),math.pi+.4*s_+0,maul=.6,kopf=(-.35,.2*s_,.0),hop=.30*h,sq=.12*(1-h)**2,ohr=2.) if 0 else cap(J,i,t,(.05,Y0-4.2,1.),.25*s_,maul=.7,kopf=(-.16,.22*s_,0),braue=.9,hop=.30*h,sq=.12*(1-h)**2,ohr=2.);blatt(J,i,t,1.)
        for q,M in enumerate(L_):p=PO[q];up=t>TF;tanz(M,i,t,(p[0],Y0+p[1],1.),-.12*p[0]*.6,b+(q%3)*.04,1.,.22,q%2 if not up else 0);mund(M,i,t,trocken=False,lach=1.,ruf=.6,off=1.05)
    runde(f)
    def k(u):t=u*(n-1)/FPS;a=S_(TW-.2,TF+.45,t);return (1.6*math.sin(-.6+.5*u),Y0-8.9-3.6*a,2.0+.9*a),(0,Y0-1.+14.*a,2.6+7.4*a)
    fahrt(k,26)
if SHOT=='h3':    # Seltene Fische: der goldene Kronen-Karpfen springt über den Fest-Steg, die Angel mit dran
    ZP=1.36;X0=rad(0)*.94;L=30;XE=X0+L;nachthimmel(mond=2.8);insel(paths=False);meer(.7);dorf(keep=lambda x,y:x>40 and abs(y)<46);strand((-.5,.5),14,4,lambda x,y:abs(y)<4);ob(pier(L,3.4),T(X0,0,0));CX=XE-4.;g=G()
    for s in(-1,1):
        for q in range(8):g.tube([(X0+1.6+q*4.,s*1.62,1.3),(X0+1.6+q*4.,s*1.62,4.6)],.05,'wood','#7a4c26',10)
    ob(g.mesh('masten'));[lichterkette((X0+1.6+q*4.,s*1.62,4.5),(X0+5.6+q*4.,s*1.62,4.5),.4,8,r=.075,k0=q) for s in(-1,1) for q in range(3,7)];E=edelfisch('krone');L_=[figur(k,NN,k==1) for k,NN in((0,'nele.west0'),(1,'_bxsti7'),(3,'val3n14tina'),(8,'nxemi.blk'))];J=cappy(dicht=1.);TS=WO('P2','seltenen')-.45;D=1.5;A=Vector((CX+1.3,-5.6,-1.2));B=Vector((CX+.4,5.2,-1.2));KL=licht((0,0,-50),0,(1.,.78,.35),.4);[licht((CX-1.+3.*q,-3.6,4.6),300,(1.,.72,.42),.7) for q in(0,1)];HOOK.append(funken((CX+1.,0,4.6),90,4,'#ffe28a',2.2,TS+.70,1.1,1.6,.04));TF_=WO('P2','fischen')
    def bahn(t):u=(t-TS)/D;return A.lerp(B,u)+Vector((0,0,4*5.4*u*(1-u)))
    def f(i,t):
        p=bahn(t);v=bahn(t+.03)-bahn(t-.03);M=Matrix.Translation(p)@Matrix.Rotation(math.atan2(v.z,v.y),4,'X')@T(rz=math.pi)@T(ry=.30*math.sin(t*3),s=1.12);edel(E,i,t,M if TS-.2<t<TS+D+.2 else T(0,0,-60),9.,.5);key(KL,i,T(p.x+1.4,p.y,p.z));KL.data.energy=130*max(0,min(1,p.z));KL.data.keyframe_insert('energy',frame=i)
        b=S_(TS,TS+.5,t);bl=max(-.9,min(.9,p.y*.3));cap(J,i,t,(CX+.2,0,ZP),math.pi/2+bl*.3,maul=.9*b,kopf=(-.45*b,0,bl),braue=1.,lid=0,blick=(bl,.6*b),ohr=.8);blatt(J,i,t,.4)
        for q,Z in enumerate(L_):x,y=((-.9,-1.1),(-1.1,1.1),(-2.2,-.8),(-2.4,.85))[q];steh(Z,i,t,(CX+x,y,ZP),math.pi/2+bl*.4,(-.40*b,0,bl*.8),dz=.14*abs(math.sin(t*8+q))*b,L=(-.5-2.*b,.5,0,-.2),R_=(-.5-2.*b,.5,0,.2),boden=False);mund(Z,i,t,trocken=False,lach=.6,oh=.7*b,ruf=.4*b,off=1.12,br=.02)
    runde(f);[tropfen((bahn(TS+x).x,bahn(TS+x).y,.1),TS+x,54,3.6,3+q,.030,(0,s*.25,1.7)) for q,(x,s) in enumerate(((.10,1),(1.38,1)))]
    fahrt(lambda u:((CX+8.8-.6*u,-1.3+1.8*u,1.75+.25*u),(CX,.0,3.05+.25*math.sin(math.pi*u))),25)
if SHOT=='h2':    # Verlosung: Lostrommel voller echter Namen, zwei goldene Lose fliegen heraus
    markt(baum=False,feld=(-13,13,-15,-1.2));platzlicht(1.05);CY=HY-4.8;TD,DR=lostrommel();TB=_e(T(0,CY,1.));g=G();g.lathe([(.001,0),(1.75,0),(1.75,.30),(1.68,.36),(.001,.36)],'stone','#fff6e4',56);g.lathe([(1.76,.24),(1.80,.30),(1.76,.36)],'gold','#ffc64a',56);ob(g.mesh('buehne'),None,TB);key(TD,0,T(0,CY,1.36,0,0,0,1.05));TA=WO('P3','ausge');TU=WO('P3','unter');NL=CAST+['johanna_8.12','e.l0780','miolone','miriamm.296','frosiafrosiafrosia','seraina_mausi','nakima.__'];rr=random.Random(7);LO=[(loszettel(NL[q%17],None,False,.72),rr.uniform(-.62,.62),rr.uniform(.30,.80),rr.random()*6.28,rr.uniform(.8,1.3)) for q in range(30)];GO=[loszettel(s,None,True,1.55) for s in('BÜRGERMEISTER','PALAST-LEITUNG')];J=cappy(dicht=1.);L_=[figur(k,NM_,k==8) for k,NM_ in((0,'nele.west0'),(5,'l4n4.2202'),(8,'nxemi.blk'),(3,'val3n14tina'),(6,'minuscha99'))]
    HOOK.append(funken((0,CY-.6,3.4),110,4,'#ffe28a',1.8,TA,1.2,1.2,.035))
    def f(i,t):
        w=7.5*min(t,TA)+2.2*max(0,t-TA);key(DR,i,T(0,0,1.55,w));C0_=Vector((0,CY,1.36+1.63))
        for o,x,r,ph,v in LO:
            a=ph+w*.55*v+.5*math.sin(t*5+ph);rr_=r*(.80+.2*math.sin(t*6*v+ph));key(o,i,T(x*1.0+.08*math.sin(t*4+ph),C0_.y+rr_*math.cos(a),C0_.z+rr_*math.sin(a),.8*math.sin(t*3*v+ph),1.2*math.sin(t*2.6+ph*2),ph+t*2.*v))
        for q,o in enumerate(GO):
            u=S_(TA-.05+.10*q,TA+.55+.10*q,t);s=(-1,1)[q];X=Vector((s*.2,CY-.3,3.0)).lerp(Vector((0,CY-1.9,4.52-.62*q)),u)+Vector((s*.9*math.sin(math.pi*u),0,.5*math.sin(math.pi*u)));key(o,i,T(X.x,X.y,X.z+.03*math.sin(t*4+q),0,.05*math.sin(t*3+q*2),(1-u)*9,max(.001,u)))
        cap(J,i,t,(1.80,CY-.45,1.36-.36),-1.05,maul=.35,kopf=(-.10+.10*math.sin(w*1.0),0,-.15),braue=.7,beine=(-.55-.35*math.sin(w),-.55-.35*math.sin(w),0,0),ohr=.6);blatt(J,i,t,.5)
        for q,Z in enumerate(L_):x,y=((-2.25,.15),(-1.85,1.7),(-.6,2.3),(.9,2.2),(2.2,1.75))[q];h=S_(TU,TU+.3,t);steh(Z,i,t,(x,CY+y,1.),-.30*x,(-.18,0,0),dz=.12*abs(math.sin(t*9+q)),L=(-1.5-1.1*h,1.6-1.2*h,0,-.35+.2*h),R_=(-1.5-1.1*h,1.6-1.2*h,0,.35-.2*h));mund(Z,i,t,trocken=False,lach=.9,ruf=.4*h,off=1.1,br=.02)
    runde(f);fahrt(lambda u:((-.8+1.1*u,CY-7.9+.8*u,2.75),(0,CY-.2,3.02)),29)
