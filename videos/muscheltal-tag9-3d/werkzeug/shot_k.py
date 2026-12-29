exec(open(HIER+'/vorspann8.py').read())
# Vermissten-Brett vor dem Muschelpalast (neu im Spiel): zehn Steckbriefe mit den echten Porträts
nacht(.62);insel();meer(.6);platz();YB=-21.;R_=_e(T(0,YB,1.));g=G();rr=random.Random(3)
for s in(-1,1):g.tube([(s*2.62,.05,-.1),(s*2.62,.05,4.55)],[.13,.115],'wood','#6f4322',16);g.ell((s*2.62,.05,4.58),(.16,.16,.11),'gold','#ffc64a',18);[g.ell((s*2.62+rr.uniform(-.3,.3),rr.uniform(-.25,.2),.04),(.13,.12,.09),'stone','#b9ad98',12) for _ in range(6)]
for q in range(6):g.box((rr.uniform(-.03,.03),0,.98+q*.565),(5.62,.11,.545),'wood',['#8a552b','#7d4b25','#8f5a2f','#784722','#87532a','#80502a'][q],.03);[g.ell((s*2.55,-.06,.98+q*.565),(.035,.02,.035),'gold','#c9ced4',10) for s in(-1,1)]
g.box((0,.05,2.4),(5.5,.04,3.3),'wood','#4a2a14',.01);g.box((0,-.05,4.46),(5.9,.20,.92),'wood','#b97a3e',.07);g.box((0,-.13,4.46),(5.6,.10,.70),'wood','#7d4a22',.05)
for s in(-1,1):
    st=[]
    for q in range(10):a=math.pi/2+q*math.pi/5;r_=.23 if q%2==0 else .10;st.append((s*2.44+r_*math.cos(a),-.21,4.46+r_*math.sin(a)))
    g.add(st+[(x,-.17,z) for x,_,z in st],[tuple(range(10))]+[(q,(q+1)%10,(q+1)%10+10,q+10) for q in range(10)],'shell','#ff3b4e',False)
ob(g.mesh('brett'),None,R_);ob(nurmat(text('VERMISST',FT,.66,.05,3.9,'#ffd23f',None,.010),neon('#ffc02e',1.1)),T(0,-.21,4.45,math.pi/2),R_)
RF=[['val3n14tina','xaq.marinaa','eva_lisches','n0t.antoniaa','the0fficial.aylin'],['charlie._.pink','l1nus7785','vikaaaa_kopp','lionaaa013','besteperson29.04.2015']];PL=[]
for z_,Q in enumerate(RF):
    for k,nm in enumerate(Q):
        e=_e(None,R_);ob(bildflaeche(PROJ+f'/assets/brett/plakat_{nm}.png',.98,1.503,.22),T(0,-.012,0),e);g=G();g.box((0,.0,0),(.98,.016,1.503),'cloth','#e6c88e',.004);g.ell((0,-.03,.69),(.035,.025,.035),'shell','#e3263a',14);ob(g.mesh('blatt9'),None,e);PL.append((e,(-2.12+1.06*k,-.085,3.27-1.60*z_),(-1)**(k+z_)*rr.uniform(.01,.05)))
TB=WO('B1','vermi')-.03;TH=WO('B1','hol')-.05;TZ=WO('B1','beide')-.04;TM=WO('B1','muschel')-.05;LT=[ob(lantern(),T(s*3.45,YB-.35,1.,s=.95)) for s in(-1,1)]
licht((-2.4,YB-3.6,4.6),330,(1.,.86,.66),.7);licht((2.6,YB-3.2,3.8),230,(1.,.84,.70),.7);licht((0,YB-6.5,3.2),130,(.55,.66,1.),1.);J=cappy(dicht=1.4);MU=[ob(muenze(.36)) for _ in(0,1)];HOOK.append(funken((0,YB-1.6,2.9),90,5,'#ffe28a',1.5,TZ,1.3,1.2,.030))
def f(i,t):
    for q,(e,p,w_) in enumerate(PL):
        t0=.10+.085*q;u=max(0,min(1,(t-t0)/.13));k=1-u;wd=.05*math.exp(-max(0,t-t0-.13)*5)*math.sin(max(0,t-t0)*24);key(e,i,T(p[0],p[1]-1.5*k,p[2]+.4*k,-.25*k+wd*.6,w_+.5*k,0,1+.35*k) if t>t0 else T(0,0,-60,s=.001))
    lauf=S_(0.,.75,t);z=S_(TZ-.1,TZ+.1,t);x=-2.0+.95*lauf;cap(J,i,t,(x,YB-2.35,1.),2.55-2.25*z,maul=.5*(1-z)*S_(.8,.95,t)*(.6+.4*math.sin(t*9))+.85*z,kopf=(-.16*(1-z),.05*math.sin(t*3),.25*math.sin(t*1.9)*(1-z)),braue=.8,ohr=1.3,gang=t*17 if lauf<1 else None,hop=.17*abs(math.sin((t-TZ)*8))*z,blick=(0,0));blatt(J,i,t,.8)
    for q,o in enumerate(MU):   # zwei Taler: einer für dich, einer für die gerettete Person
        w=t-TZ-.16*q;k=0 if w<=0 else min(1,w/.12)*(1+.3*math.exp(-w*8)*math.cos(w*24));key(o,i,T((-.05+1.15*q),YB-2.6,2.55+.5*(1-math.exp(-max(0,w)*7))+.05*math.sin(t*5+q),0,0,4*math.pi*(1-math.exp(-w*3.2))+.16*math.sin(t*4+q),1.25*k) if k>.01 else T(0,0,-60,s=.001))
runde(f)
def k(u):
    t=u*(n-1)/FPS;a=S_(TB-.25,TB+.25,t);h=S_(TB+.15,TZ-.25,t);z=S_(TZ-.32,TZ+.02,t);b=.04*math.exp(-max(0,t-TZ)*6)*(t>TZ)
    p0,z0=Vector((.7-.3*t,YB-8.2+.5*t,1.95)),Vector((-.15,YB,3.35));p1,z1=Vector((-1.1+2.35*h,YB-3.55,2.95)),Vector((-1.25+2.5*h,YB,2.62-.10*h));p2,z2=Vector((.3,YB-7.9,2.05)),Vector((.05,YB,3.05))
    p=p0.lerp(p1,a).lerp(p2,z);q=z0.lerp(z1,a).lerp(z2,z);return (p.x+b*math.sin(t*50),p.y,p.z+b*math.cos(t*43)),tuple(q)
fahrt(k,24)
