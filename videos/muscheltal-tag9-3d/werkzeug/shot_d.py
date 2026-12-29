exec(open(HIER+'/vorspann8.py').read())
NETZ=TYM
def court9():
    nacht(.72);insel();meer(.6);platz();dorf(keep=lambda x,y:-76<y<-40 and abs(x)<60 and abs(x)>3)
    PC=tennisplatz(2,schrift_=False);PP=[palm(7,k) for k in(1,2,3)];[ob(PP[k%3],T(x,TYM+y,.97,0,0,k*1.7,1.)) for k,(x,y) in enumerate(((-7.,18.5),(7.4,18.),(-10,17.),(10.4,17.5)))];return PC
if SHOT=='d1':    # Lana fängt den Schmetterball lässig aus der Luft, ihre Katze schaut kaum hin
    PC=court9();flutlicht(PC,[[(0,1.)]]*4,3600);YL=TYM+5.6;L=bewohner('l4n4.2202');K=pelztier('katze',pose='steh' if 0 else 'sitz',q=1.,var=1);J=cappy(dicht=1.35);TF=WO('V1','unser')-.06;BA=ob(tennisball(.095));licht((-2.,YL-4.4,3.4),330,(1.,.88,.72),.9);licht((2.6,YL+2.6,3.2),150,(.5,.6,1.),.8);ZU=[];T_F=.78
    PL=_e()
    def arm(t):u=S_(T_F-.30,T_F-.03,t);d=S_(T_F+.55,T_F+.95,t);r_=math.exp(-max(0,t-T_F)*11)*(t>=T_F);return(-.12-1.72*u+1.0*d,.22+.10*u+.75*d-.0,0,.05+.10*u),r_
    SPU=ob(bpy.data.meshes.new('sg'));SPU.visible_shadow=False;AN=Vector((-.4,TYM-7.5,4.6));FP=[None]
    def f(i,t):
        A,r_=arm(t);bl=S_(T_F+.25,T_F+.5,t);steh(L,i,t,(-.05,YL,1.05),.10*bl+.05*r_,(.02,.10*bl,.34*(1-bl)+.0),.02+.07*r_,L['gr']*1.05,0,(-.12,.95,0,-.35),A,(-.06,.12),(.05,.10));mund(L,i,t,trocken=False,lach=.75,off=.80 if t<T_F else .9)
        h=hand(L,'R');FP[0]=h;w=t-T_F
        if w<0:
            sc.frame_set(i);u=max(0,1+w/.32);p=AN.lerp(FZ,u) if w>-.32 else Vector((0,0,-60))
        else:p=h+Vector((0,-.045,.0))
        key(BA,i,T(p.x,p.y,p.z,t*20*(w<0),0,0));s=S_(TF-.2,TF+.1,t);leben(K,i,t,(.84,YL-.55,1.05),.25,.6,1.15,0,-.2,.06)
        cap(J,i,t,(-1.25,YL-.35,1.05),.62,maul=max(spr('V1',t),.8*S_(T_F,T_F+.05,t)*(1-S_(T_F+.3,T_F+.45,t))),kopf=(-.20,0,.35),braue=.9,ohr=1.7,hop=.12*abs(math.sin(t*8))*S_(TF,TF+.1,t),blinz=False,blick=(.5,.3));blatt(J,i,t,.9)
    A,_=arm(T_F);steh(L,0,T_F,(-.05,YL,1.05),0,(0,0,0),.02,L['gr']*1.05,0,(-.12,.95,0,-.35),A,(-.06,.12),(.05,.10));FZ=hand(L,'R')+Vector((0,-.045,0));runde(f)
    def sph(f_):
        t=f_/24;g=G();g.ell((0,0,-60),.01,'glow','#fff',5)
        if -.32<t-T_F<.10:u=min(1,1+(t-T_F)/.32);P=[tuple(AN.lerp(FZ,max(0,u-.030*k))) for k in range(12)];g.tube(P,[.085*(1-k/12)+.003 for k in range(12)],'glow','#eaff6a',8)
        old=SPU.data;SPU.data=g.mesh('sg');bpy.data.meshes.remove(old)
    HOOK.append(sph);HOOK.append(funken(tuple(FZ),34,3,'#f4ff9a',.55,T_F,.4,.8,.018));fahrt(lambda u:(lambda t:((.30-.2*u,YL-4.5+.45*S_(.5,1.1,t)+.03*math.sin(t*60)*math.exp(-max(0,t-T_F)*8)*(t>T_F),1.95),(-.08,YL,2.30)))(u*(n-1)/FPS),25)
if SHOT=='d2':    # „War ER es?“ – hinter ihnen hebt der Schatten langsam den Schläger
    lib.NIGHT[0]=1.;himmel(hx('#060a24'),hx('#1a2c5e'),hx('#4a4a8a'),.5,-2.5,(.55,.68,1.),1.6,stren=.62,glow=(.3,.4,.8),cl=(.15,.18,.36),cl2=(.03,.035,.10),clouds=.46,stars=1.8,ge=.0);gelaende(huetten=False);tennisplatz(2,schrift_=False);X=smash();SY_=TYM-4.4;licht((0,SY_-5.,4.4),1500,(.60,.72,1.),1.5);nebel(26,(-10,10,-16,-3.2),(-.2,.8),2.6,.38,5,.7);J=cappy(dicht=1.6);L=bewohner('l4n4.2202');YC=TYM+3.3;licht((1.7,YC+3.0,2.9),165,(1.,.86,.70),.6);licht((-2.4,YC+2.4,2.6),70,(.6,.7,1.),.6);TE=WO('V1','er')
    def f(i,t):
        r_=S_(TE+.25,TE+1.0,t);steh(X,i,t,(.05,SY_,1.05),math.pi,(.04,0,.05*math.sin(t*2)),0,1.75,0,(-.18,.3,0,-.12),(-.35-2.15*r_,.45-.30*r_,0,.20),(-.08,.1),(.1,.1));smashlebt(X,i,t,.25+.75*S_(TE+.2,TE+.35,t))
        dr=S_(TE+.35,TE+.75,t);cap(J,i,t,(-.62,YC,1.05),math.pi-.35-.0*dr,maul=spr('V1',t)*.55,kopf=(.02,.08*math.sin(t*3),-.12-.95*dr),braue=.4+.6*dr,trau=.5,lid=.10,ohr=.9+dr,blick=(-.75*(1-dr),0),blinz=False);blatt(J,i,t,.7)
        steh(L,i,t,(.82,YC-.1,1.05),math.pi+.22,(-.02,0,-.10-.65*dr),.02,L['gr'],0,(-.12,.95,0,-.35),(-.12,.95,0,.35),(-.06,.12),(.05,.10));mund(L,i,t,lach=.35*(1-dr),oh=.7*dr,off=.95)
    runde(f);fahrt(lambda u:((.05,YC+4.0-.45*u,1.95),(.08,TYM-1.,2.42+.10*u)),27)
if SHOT=='d3':    # Der Schläger zeigt auf den Palast. Hinter einem Fenster flackert Licht
    PC=court9();X=smash();SY_=TYM+6.2;licht((-2.,SY_-3.,4.),260,(.55,.66,1.),1.);licht((0,SY_+8,3.),260,(.6,.7,1.),1.4);T_P=WO('P0','palast');BLK=licht((0,-6.,8.),0,(1.,.6,.9),1.);F_=[licht((x,-9.5,z),0,(1.,.7,.35),.8) for x,z in((-6,7.),(6,7.),(0,13.))]
    for q,l in enumerate(F_):
        for i in range(-1,n+1):t=i/FPS;l.data.energy=9000*S_(T_P-.1+.05*q,T_P+.05+.05*q,t)*(.65+.35*math.sin(t*31+q*2));l.data.keyframe_insert('energy',frame=i)
    def f(i,t):r_=S_(-.35,.10,t);steh(X,i,t,(-.95,SY_,1.05),.0+.02*math.sin(t),(.0,0,.0),0,1.35,0,(-.18,.3,0,-.12),(-.2-1.45*r_,.35*(1-r_)+.06,0,.10),(-.08,.1),(.1,.1),);smashlebt(X,i,t,0)
    BA_X=math.pi
    def f2(i,t):r_=1.;steh(X,i,t,(.64,SY_,1.05),math.pi+.10,(-.02,0,.0),0,1.35,0,(-.18,.3,0,-.12),(-1.62-.03*math.sin(t*3),.05,0,.72),(-.08,.1),(.1,.1));smashlebt(X,i,t,0)
    runde(f2);fahrt(lambda u:((-.30+.1*u,SY_-4.3+.5*u,2.35),(.05,-30,8.6-.5*u)),27)
