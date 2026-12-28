exec(open(HIER+'/vorspann7.py').read())
# Muschelpalast, Thronsaal: leer. Nur eine Krabbe thront.
himmel(hx('#3a78c8'),hx('#8cc0e8'),hx('#ffd9a8'),.5,-2.3,(1.,.84,.62),1.5,stren=.55,ge=0.);thronsaal();g=G();g.box((0,3.4,14),(40,.2,40),'matte','#eec3a6',.01);ob(g.mesh('wandoben'));licht((0,-3.2,5.2),260,(1.,.84,.62),.6);licht((-2.6,-5.,3.),95,(1.,.62,.66),.6)
def scheinwerfer(p,z,e=5200,c=(1.,.86,.55)):
    l=licht(p,e,c,.15);l.data.type='SPOT';l.data.spot_size=.55;l.data.spot_blend=.35;l.rotation_mode='QUATERNION';l.rotation_quaternion=(Vector(z)-Vector(p)).to_track_quat('-Z','Y');return l
if SHOT=='g1':
    K=krabbe();TL=WO('P1','leer');TG=WO('P1','gesucht');TB=WO('P1','bürger');TE_=WO('P1','eine');TE2=[x['start']-C_ for z in TI['lines'] if z['id']=='P1' for x in z['words'] if x['display']=='EINE'][0];kr=_e();goldkrone(kr,T(s=1.5));SW=scheinwerfer((0,-3.2,7.8),(0,-.1,1.9));SW.data.energy=0;SW.data.keyframe_insert('energy',frame=TG*FPS-1);SW.data.energy=6500;SW.data.keyframe_insert('energy',frame=TG*FPS+2);BN=[_e() for _ in range(2)];g=G()
    banner(BN[0],[('GESUCHT!',.34,'#ffe08a',-.42),('Bürger-',.36,'#ffffff',-1.02),('meister',.36,'#ffffff',-1.42)],1.75,1.95);banner(BN[1],[('1 WOCHE',.34,'#ffffff',-.42),('1 REGEL',.40,'#ffe08a',-.98),('im Spiel!',.34,'#ffffff',-1.50)],1.75,1.95,'#5b2f9e')
    L_=[figur(k,NM) for k,NM in((1,'_bxsti7'),(4,'wilma.bchmn'),(8,'nxemi.blk'),(9,'buddiesmum91'))];PO=[(-2.3,.55,1),(2.3,.55,-1),(-2.55,-.75,1),(2.55,-.75,-1)];HOOK.append(funken((0,-.1,3.2),70,3,'#ffe28a',1.3,TG,1.2,.8,.03))
    def f(i,t):
        w=t-TL;h=.55*max(0,math.sin(min(math.pi,max(0,w)*7)));u=S_(TL+.45,TG+.1,t);kra(K,i,t,(0+2.3*u,-.15-.7*u,1.0+(1.12 if u<=0 else max(0,1.12-1.12*(u/.35)**2 if u<.35 else 0))+h*(u<=0)),math.pi/2*.0+.9*u,1.25,ph=t*14*(u>0),arm=.5+.5*math.sin(t*5))
        z=S_(TG,TG+.5,t);key(kr,i,T(0,-.05,4.9-1.95*z+.05*math.sin(t*2.4),.10*math.sin(t*1.7),0,t*1.3,s=max(.001,min(1,z*3))))
        for q,(b,t0) in enumerate(((BN[0],TB-.12),(BN[1],TE2-.35))):e=t-t0;fa=S_(0,.24,e);key(b,i,T((-1,1)[q]*.80,-.95,5.05+(1-fa)*4.6-.07*math.exp(-max(0,e-.24)*7)*math.cos(max(0,e-.24)*22)*(e>.24),.05*math.sin(t*3+q)*fa,.02*math.sin(t*2+q),(-.06,.06)[q],.80))
        for q,J in enumerate(L_):x,y,s=PO[q];r=S_(TL+.1*q,TL+.35+.1*q,t);steh(J,i,t,(x+s*.42*r,y,1.),s*(-.35)+(-.0)*s+s*.55,(-.12,.10*s*r,s*.7),0,1.,0,(-.3-1.1*r,1.4*r+.1,0,.2*(1 if s<0 else -.4)),(-.3-1.1*r,1.4*r+.1,0,-.2));mund(J,i,t,lach=.25,oh=.75*r,off=1.05,br=.02)
    runde(f)
    def k(u):t=u*(n-1)/FPS;a=S_(-.25,TL+.05,t);b_=S_(TG-.1,TB+.1,t);b=.03*math.exp(-abs(t-TL)*6);return (.9*math.sin(1.5*(1-a))*(1-a)+.12*math.sin(t*.8)+b*math.sin(t*60),-15.5+9.6*a+.55*b_-.10*t,2.9-.75*a+.25*b_+b),(0,-.2,3.4-1.15*a+.95*b_)
    fahrt(k,25)
if SHOT=='g2':    # Cappy sitzt sofort drauf; „Fast.“ – die Krone rutscht ihr über die Augen
    J=cappy(dicht=1.25);TF=WO('P1b','fast');KR=_e(None,J['head']);goldkrone(KR,T(s=1.62));licht((-1.4,-3.2,3.6),120,(1.,.82,.62),.5);SW=scheinwerfer((0,-3.2,7.4),(0,-.1,2.6),3800);HOOK.append(funken((0,-.3,3.2),80,3,'#ffe28a',1.5,.05,1.0,.8,.03));TW=WO('C5','was')
    def f(i,t):
        an_=1-S_(0,.16,t);w=t-TF;m=spr('C5',t);r=S_(TF,TF+.16,t);cap(J,i,t,(0,-.12,2.14-1.1*an_),0,maul=(m*1.15 if t<TF-.1 else .10+.20*math.exp(-max(0,w)*3)),kopf=(-.10*(1-r)+.10*r-.12*S_(TW,TW+.1,t)*(1-r),.12*math.sin(t*6)*(1-r),.16*math.sin(t*4)*(1-r)),braue=.9*(1-r),trau=.5*r,lid=.0,hop=.18*max(0,math.sin((t-TW)*9))*(TW<t<TF-.05),sq=.12*math.exp(-abs(t-.16)*16)+.06*math.exp(-abs(w-.05)*20),ohr=1.,blinz=False);blatt(J,i,t,.2,-.4)
        b=.05*math.exp(-max(0,w-.16)*8)*math.cos(max(0,w-.16)*26)*(w>.16);key(KR,i,T(0,.03-.13*r,.24-.165*r+b,-.10+.20*r,.10*(1-r)+.05*r,0))
    runde(f);fahrt(lambda u:((.55-.75*u,-4.2+.55*u,3.05),(0,-.3,2.98)),29)
