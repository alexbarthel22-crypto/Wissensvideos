"""Neue Figuren und Requisiten für Tag 6: Riesenschnauzer, Riesenfisch, Schattengestalt, Socke, Muffins, Flohmarktstand, Angel, Lichterketten zum Einschalten"""
from cappy3d import _faerb,_A
def nachthimmel(st=.95,mond=2.6):
    lib.NIGHT[0]=.8;return himmel(hx('#070f42'),hx('#2135a0'),hx('#a45fb4'),.55,-2.62,(.70,.80,1.),mond,stren=st,glow=(.55,.50,1.),cl=(.62,.55,.95),cl2=(.12,.14,.40),clouds=.52,stars=1.6,ge=.0)
abend=lambda st=1.:nachthimmel()
BUNT=['#ff3b4a','#ffc22e','#38c6ff','#59f07a','#ff6ad5']
def lichterkette(P0,P1,sag=.6,m=11,t0=None,dt=.03,r=.085,k0=0):
    """bunte Weihnachtskette; t0 = Zeit, ab der die Birnen nacheinander angehen"""
    a,b=Vector(P0),Vector(P1);PT=[a.lerp(b,q/(m*2))-Vector((0,0,4*sag*(q/(m*2))*(1-q/(m*2)))) for q in range(m*2+1)];g=G();g.tube([tuple(p) for p in PT],.016,'leaf','#173b26',5);dn=G()
    for q in range(1,m):
        p=PT[q*2]-Vector((0,0,.09));c=BUNT[(q+k0)%5];g.lathe([(.001,.10),(.028,.09),(.030,.05),(.02,.04)],'gold','#c9a13a',8,tuple(p))
        if t0 is None:o=G();o.ell((0,0,0),(r*.8,r*.8,r*1.2),'shell',c,12);ob(nurmat(o.mesh('b'),neon(c,3.2)),T(*p))
        else:
            dn.ell(tuple(p),(r*.72,r*.72,r*1.1),'shell',tuple(x*.25 for x in C(c)),10);o=G();o.ell((0,0,0),(r*.8,r*.8,r*1.2),'shell',c,12);e=ob(nurmat(o.mesh('b'),neon(c,3.6)));z=t0+dt*q
            for i in range(-1,n+1):
                t=i/FPS
                if i<0 or -.06<t-z<.4:key(e,i,T(*p,s=.001 if t<z else 1+.9*max(0,1-(t-z)/.3)))
    ob(g.mesh('kabel'));dn.v and ob(dn.mesh('aus'))
def tannenbaum(x,y,h=4.2,an=None):
    g=G();R.seed(5);xtree(g,(0,0,0),h,True);o=ob(g.mesh('baum'),T(x,y,1));return o
def geschenke(L_):
    for k,(x,y,s) in enumerate(L_):c=[('#e3263a','#ffd257'),('#2f9e5a','#fff3dc'),('#3f8fe0','#ffffff'),('#ffc22e','#e3263a'),('#b05ad6','#ffe3f4')][k%5];ob(paket(s,s*.8,*c),T(x,y,1.,0,0,k*.7))
def platzlicht(k=1.,y=None):
    y=HY-5. if y is None else y;licht((-3.4,y-3.4,4.2),520*k,(1.,.72,.42),1.1);licht((3.8,y-2.6,3.4),300*k,(.62,.62,1.),1.);licht((0,y+4.2,4.6),380*k,(1.,.60,.34),.8)
def markt(ketten_an=None,baum=True,keep=None,feld=(-13,13,-25,-1.2),frei_=3.6):
    dorfplatz(feld,keep=keep or (lambda x,y:-80<y<-40 and abs(x)<56),palmen=((-6.2,-1.6),(6.4,-1.4),(-11.,1.5),(11.,1.5)),gras_frei=frei_);H=[]
    for k,(x,y) in enumerate(((-4.6,3.2),(4.7,3.4),(0,8.2),(-7.6,10.6),(7.7,11.),(-3.2,15.8),(3.4,16.2))):r=_e(T(x,HY+y,1,0,0,(.3 if x<0 else -.3 if x>0 else 0)));ob(hut(k%3==1,k+1),None,r);H.append((r,x,HY+y,(.3 if x<0 else -.3 if x>0 else 0)))
    z=ketten_an
    for k,(a,b,s) in enumerate((((-6.2,-1.6,6.6),(6.4,-1.4,6.6),1.5),((-6.2,-1.6,5.6),(-4.6,3.2,4.6),.5),((6.4,-1.4,5.6),(4.7,3.4,4.6),.5),((-6.,3.4,3.5),(-3.1,2.4,3.5),.35),((3.2,2.6,3.5),(6.2,3.6,3.5),.35),((-1.6,7.0,3.5),(1.6,7.0,3.5),.35),((-11,1.5,6.),(-6.2,-1.6,6.),.9),((6.4,-1.4,6.),(11,1.5,6.),.9),((-7.6,10.,6.2),(0,7.6,5.),.9),((0,7.6,5.),(7.7,10.4,6.2),.9))):
        lichterkette((a[0],HY+a[1],a[2]),(b[0],HY+b[1],b[2]),s,15 if k==0 else 9,None if z is None else z+.05*k,.02,.12 if k in(0,8,9) else .085,k)
    if baum:tannenbaum(-2.6,HY+5.4,4.6);geschenke(((-3.4,HY+4.6,.5),(-1.9,HY+4.5,.42),(-2.7,HY+4.1,.36)))
    return H
# ---------------- Riesenschnauzer ----------------
def schnauzer():
    """sitzender schwarzer Riesenschnauzer, 2,4 m hoch: Kastenkopf, buschige Brauen, grauer Bart, Kippohren, Weihnachtsschleife. Blick -Y"""
    J={};root=_e();J['root']=root;b=_e(None,root);J['body']=b;sw,gr,hl=_A('#26262e'),_A('#8b8d97'),_A('#c9ccd4')
    B=[((0,.50,.46),(.50,.52,.46)),((0,.12,.86),(.40,.40,.52)),((0,-.06,1.18),(.33,.32,.36))]
    BE=lambda s:[((s*.24,-.22,.50),(.125,.13,.46)),((s*.24,-.30,.09),(.14,.20,.095))]
    for s in(-1,1):B+=(BE(s) if s<0 else [((.24,-.14,.86),(.14,.15,.18))])+[((s*.44,.34,.28),(.20,.38,.28)),((s*.46,-.02,.09),(.13,.24,.09))]
    me=huelle(B,.032,8);ob(_faerb(me,'#1a1a20'),None,b)
    def cb(p,rg):n=len(p);u=rg.random(n)[:,None];c=sw*(1-u*.25)+gr*u*.25;q=np.clip((.42-p[:,2])/.25,0,1)[:,None]*(p[:,1]<.1)[:,None];c=c*(1-q*.6)+gr*q*.6;return c*rg.uniform(.7,1.3,n)[:,None],p[:,2]>.012
    fell(me,95000,lambda p:.050+.045*(p[:,2]<.35)+.03*((p[:,1]<-.2)&(p[:,2]>.7)),lambda p:np.stack([.25*np.sin(p[:,2]*31+p[:,1]*17),.5+.2*np.sin(p[:,0]*37),-1.+0*p[:,0]],1),cb,b,.0026,1)
    pf=_e(T(.24,-.16,.90),b);J['pfote']=pf;mp=huelle([((x-.24,y+.16,z-.90),q) for (x,y,z),q in BE(1)],.024,8);ob(_faerb(mp,'#1a1a20'),None,pf);fell(mp,20000,lambda p:.050+.045*(p[:,2]<-.55),lambda p:np.tile([0,.5,-1.],(len(p),1)),lambda p,rg:cb(p+np.array([.24,-.16,.90]),rg),pf,.0026,21)
    t=_e(T(0,.98,.40),b);J['tail']=t;m=huelle([((0,.05*k,.07*k),(.075-.004*k,)*3) for k in range(6)],.016,3);ob(_faerb(m,'#1a1a20'),None,t);fell(m,5000,lambda p:.06+0*p[:,0],lambda p:np.tile([0,.7,.8],(len(p),1)),lambda p,rg:(sw*rg.uniform(.7,1.4,len(p))[:,None],np.ones(len(p),bool)),t,.0026,3)
    h=_e(T(0,-.12,1.56),b);J['head']=h;H=[((0,.03,.15),(.255,.29,.235)),((0,-.26,.045),(.165,.27,.145)),((0,-.46,.035),(.150,.14,.128))]+[((s*.105,-.22,-.01),(.115,.22,.12)) for s in(-1,1)]
    mh=huelle(H,.018,6);ob(_faerb(mh,'#1a1a20'),None,h);co=pkt(mh);ti=lambda x,z:co[np.hypot(co[:,0]-x,co[:,2]-z)<.03][:,1].min();ER=.062;ex,ez=.135,.215;ey=ti(ex,ez)+.028;EY=[np.array([s*ex,ey,ez]) for s in(-1,1)];ny=ti(0,.09)
    def ch(p,rg):
        n=len(p);c=np.tile(sw,(n,1));q=np.clip((-.16-p[:,1])/.10,0,1)[:,None]*np.clip((.17-p[:,2])/.05,0,1)[:,None];c=c*(1-q)+gr*q;k=np.ones(n,bool)
        for e in EY:k&=np.linalg.norm(p-e,axis=1)>ER+.005
        k&=~((np.hypot(p[:,0]/.07,(p[:,2]-.10)/.055)<1)&(p[:,1]<-.4));return c*rg.uniform(.75,1.3,n)[:,None],k
    fell(mh,60000,lambda p:.022+.085*np.clip((-.20-p[:,1])/.1,0,1)*np.clip((.07-p[:,2])/.05,0,1),lambda p:np.stack([p[:,0]*2.,.35+0*p[:,0],-.9+(p[:,2]>.15)*1.1],1),ch,h,.0022,2)
    J['lid']=[];J['auge']=[];J['braue']=[]
    for i,s in enumerate((-1,1)):
        e=EY[i];g=G();g.ell(e,(ER,ER*.95,ER*1.05),'eye','#fffaf0',28);ob(g.mesh('ball'),None,h);a=_e(T(*e),h);J['auge'].append((a,e));g=G();q=np.array([0,-ER*.40,0]);g.ell(q,(ER*.74,ER*.60,ER*.78),'eye','#7a4a1c',28);g.ell(q+np.array([0,-ER*.17,0]),(ER*.50,ER*.46,ER*.54),'eye','#050201',24);g.ell(q+np.array([-.016,-ER*.58,.022]),(.014,.005,.016),'glow','#ffffff',12);ob(g.mesh('iris'),None,a)
        l=_e(T(*e),h);J['lid'].append((l,e,s));g=G();vs=[];F=[];R0=ER*1.10
        for u in range(9):
            for v in range(19):th=-math.pi/2+math.pi*v/18;ph=math.pi*.5*u/8;vs.append((R0*math.sin(th),-R0*1.04*math.cos(th)*math.sin(ph),R0*1.05*math.cos(th)*math.cos(ph)))
        for u in range(8):
            for v in range(18):k=u*19+v;F.append((k,k+1,k+20,k+19))
        g.add(vs,F,'cloth','#33333c');ob(g.mesh('lid'),None,l)
        w=_e(T(e[0],ti(ex,ez+.075)-.012,ez+.085),h);J['braue'].append((w,s,tuple(w.location)));mb=huelle([((s*x_,.012-.0*x_,.012-3.2*x_*x_),(.034,.024,.017)) for x_ in(-.045,-.015,.015,.045)],.007,4);ob(_faerb(mb,'#6f717b'),None,w);fell(mb,5200,lambda p:.050+.045*np.clip((p[:,0]*s+.07)/.14,0,1),lambda p,s=s:np.stack([.45*s+3.*p[:,0],-.9+0*p[:,0],-.35-.0*p[:,0]],1),lambda p,rg:((gr+(hl-gr)*rg.random((len(p),1)))*rg.uniform(.75,1.15,len(p))[:,None],np.ones(len(p),bool)),w,.0019,31+i)
        o=_e(T(s*.225,.04,.36,0,s*.15,0),h);J['ohr%d'%i]=(o,s);m=huelle([((s*-.010,.0,.0),(.055,.075,.055)),((s*.022,-.012,.040),(.050,.078,.026)),((s*.066,-.030,.012),(.026,.076,.046)),((s*.088,-.046,-.050),(.021,.064,.050)),((s*.100,-.058,-.112),(.018,.046,.045)),((s*.106,-.066,-.165),(.014,.028,.036)),((s*.108,-.070,-.205),(.011,.013,.022))],.0095,4);ob(_faerb(m,'#1a1a20'),None,o);fell(m,11000,lambda p:.017+0*p[:,0],lambda p:np.tile([0,-.2,-1.],(len(p),1)),lambda p,rg:(sw*rg.uniform(.7,1.4,len(p))[:,None],np.ones(len(p),bool)),o,.002,5+i)
    g=G();g.ell((0,ny+.0,.10),(.068,.045,.046),'eye','#101014',22);ob(g.mesh('nase'),None,h)
    # Maul mit Kiefer und Bart
    g=G();g.ell((0,-.36,-.085),(.128,.19,.045),'matte','#3a0c14',24);ob(g.mesh('rachen'),None,h)
    k=_e(T(0,-.08,-.06),h);J['kiefer']=k;m=huelle([((0,-.29,-.060),(.128,.215,.052)),((0,-.05,-.03),(.145,.12,.06))],.015,5);ob(_faerb(m,'#6f717b'),None,k)
    fell(m,52000,lambda p:.045+.135*np.clip((-.20-p[:,1])/.14,0,1)*(p[:,2]<-.050),lambda p:np.stack([p[:,0]*.7+.05*np.sin(p[:,0]*60),-.22+.05*np.sin(p[:,0]*47),-1.+0*p[:,0]],1),lambda p,rg:((gr+(hl-gr)*rg.random((len(p),1))*.8)*rg.uniform(.75,1.15,len(p))[:,None],(p[:,2]<-.045)|(np.abs(p[:,0])>.12)),k,.0021,9)
    g=G();[g.lathe([(.017,0),(.013,.03),(.001,.060)],'shell','#fffdf4',10,(s*.085,-.44,-.02)) for s in(-1,1)];[g.ell((s*(.03+.0*q),-.475+.012*abs(q),-.005),(.013,.010,.018),'shell','#fffdf4',8) for q in(0,) for s in(-1,0,1)];ob(g.mesh('zaehne'),None,k);zu=_e(T(0,-.16,-.004),k);J['zunge']=zu;g=G();g.tube([(0,.04,-.01),(0,-.10,.012),(0,-.22,.008),(0,-.30,-.02)],[.050,.066,.062,.022],'skin','#ff7f95',14);ob(g.mesh('zunge'),None,zu)
    c=_e(T(0,-.05,1.36,.20),b);g=G();g.lathe([(.335,-.035),(.355,0),(.335,.035)],'cloth','#d3203a',36);g.ell((0,-.37,-.02),(.05,.045,.05),'shell','#ffc64a',16)
    for s in(-1,1):g.ell((s*.13,-.36,.0),(.12,.045,.085),'cloth','#e3263a',18,(0,s*.35,0));g.tube([(s*.03,-.38,-.03),(s*.09,-.40,-.16),(s*.13,-.40,-.27)],[.02,.038,.045],'cloth','#c41c34',8)
    ob(g.mesh('schleife'),None,c);return J
def schn(J,i,t,p,a,s=1.,maul=0.,kopf=(0,0,0),lid=.1,braue=0.,blick=(0,0),wedel=0.,neig=0.,sq=0.,pfote=0.,hechel=0.,schuettel=0.,dreh=0.):
    """hechel = Hecheln mit Zunge, pfote 0..1 = Pfötchen heben, schuettel = Hundeschütteln (Kopf voraus, Körper zieht nach, Ohren schlackern)"""
    he=hechel*math.sin(t*math.tau*3.4);sw=schuettel*math.sin(t*math.tau*5.2);swk=schuettel*math.sin(t*math.tau*5.2-.9);wa=math.sin(t*12.5)*wedel
    key(J['root'],i,T(p[0],p[1],p[2],0,0,a+.02*wa,(s*(1+.4*sq),s*(1+.4*sq),s*(1-sq))));br=.013*math.sin(t*2.6)+.012*he;key(J['body'],i,T(.012*wa,0,0,neig+.012*he,.14*swk+.018*math.sin(t*1.1),.05*swk+.02*wa,(1+br,1+1.4*br,1+.5*br)))
    kx=kopf[0]+.022*math.sin(t*2.1)+.015*math.sin(t*3.7+1)+.030*he;ky=kopf[1]+.55*sw+.015*math.sin(t*1.7);kz=kopf[2]+.02*math.sin(t*1.3+2)+.10*sw
    key(J['head'],i,T(0,-.12,1.56+.012*he,kx,ky,kz));m=max(0,maul+.10*he);key(J['kiefer'],i,T(0,-.08,-.06,.62*m,0,-.12*sw));key(J['zunge'],i,T(0,-.16-.10*hechel*min(1,m*2),-.004,.10*hechel+.22*hechel*(.5+.5*math.sin(t*math.tau*3.4-.8)),0,.05*math.sin(t*9)*hechel+.3*sw));key(J['tail'],i,T(0,.98,.40,0,.0,.62*wa))
    key(J['pfote'],i,T(.24,-.16,.90,-1.05*pfote-.06*pfote*math.sin(t*9),0,.10*pfote))
    # Ohren: träge Masse an Federn, folgen der Kopfbewegung verspätet; dazu einzelnes Zucken
    k0=J.get('_k',(kx,ky,kz)) if i>0 else (kx,ky,kz);J['_k']=(kx,ky,kz);vx,vy,vz=[(q-w)*FPS for q,w in zip((kx,ky,kz),k0)]
    bz=max(0,1-abs((t+.4)%2.7-2.4)/.07);L=max(lid,bz)
    for k in(0,1):
        l,e,sg=J['lid'][k];key(l,i,T(*e,1.45*L-.62*(1-L),sg*.18*braue,0));a_,e=J['auge'][k];key(a_,i,T(*e,-blick[1]*.5,0,blick[0]*.5));w,sg,q=J['braue'][k];key(w,i,T(q[0],q[1],q[2]+.03*max(0,braue)-.02*max(0,-braue)+.008*math.sin(t*2.3+k*2),.05*sw,sg*.35*braue,.25*sw))
        o,sg=J['ohr%d'%k];ex,ev=J.get('_o%d'%k,(0.,0.)) if i>0 else (0.,0.);F=-.050*vx*6-sg*.045*vy*6-170*ex-9*ev;ev+=F/FPS;ex=max(-.7,min(1.1,ex+ev/FPS));J['_o%d'%k]=(ex,ev);zu_=.30*max(0,1-abs((t*(1+.13*k)+k*.9)%2.3-1.1)/.09)
        key(o,i,T(sg*.175,.05,.335,ex*.9+.6*zu_-.08*max(0,braue),-sg*(.10+.18*abs(ex)+.5*abs(sw)+.25*zu_)+.45*sw,-sg*.10))
# ---------------- Riesenfisch ----------------
def riesenfisch():
    """7 m langer, dicker Zackenbarsch mit Glotzaugen, dicken Lippen und Weihnachtsmütze; Blick -Y, Mitte im Ursprung"""
    J={};r=_e();J['root']=r;n1,m=46,44
    def rumpf(teil):   # teil: 0 = Körper, Farben Rücken/Bauch
        g=G();vs=[];co=[];F=[]
        for i in range(n1+1):
            u=i/n1;y=-2.55+u*5.3;w=1.45*(math.sin(math.pi*min(1,(u*.90+.115)))**.62)*(1-.70*sm(.55,1.,u));w=max(w,.16);hh=w*1.12
            for j in range(m):
                a=j/m*math.tau;cz=math.sin(a);x=w*.80*math.cos(a);z=hh*cz;vs.append((x,y,z));k=sm(-.55,.35,cz);c=lerp(C('#ffe2a8'),C('#1f9fb8'),k);fl=noise.noise(Vector((x*1.7+3,y*1.7,z*1.7)));c=tuple(q*(1.-.38*(fl>.22)*k) for q in c);st=.10*(math.sin(y*9+math.cos(a)*2)>.7)*k;co.append(tuple(min(1,q+st) for q in c))
        for i in range(n1):
            for j in range(m):k=(j+1)%m;F.append((i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j))
        g.add(vs,F,'shell',co);return g
    ob(rumpf(0).mesh('rumpf'),None,r);g=G()
    def flosse(P,c1,c2,dick=.03):
        vs=[];co=[];k=len(P)
        for p,q in P:vs+=[p,q];co+=[C(c1),C(c2)]
        g.add(vs,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(k-1)],'leaf',co,False);[g.tube([p,q],[dick,.008],'shell',c1,6) for p,q in P]
    flosse([((0,-1.0+.32*k,1.42-.02*k*k*.5),(0,-.8+.36*k,2.15+.25*math.sin(k*.5+.4)-.03*k*k)) for k in range(9)],'#16829a','#ff8c42',.045);ob(g.mesh('rflosse'),None,r)
    t=_e(T(0,2.55,0),r);J['schwanz']=t;g=G();flosse([((0,.0,.32*(k-4)/4),(0,1.55+.35*abs(k-4)/4,1.75*(k-4)/4)) for k in range(9)],'#16829a','#ff8c42',.05);ob(g.mesh('schwanz'),None,t)
    for s,nm in((-1,'L'),(1,'R')):
        f=_e(T(s*1.02,-.55,-.35),r);J['fin'+nm]=(f,s);g=G();flosse([((0,.0+.06*k,.05*k),(s*(.95-.05*k),.55+.17*k,-.55+.22*k)) for k in range(6)],'#16829a','#ff8c42',.035);ob(g.mesh('fin'),None,f)
        e=_e(T(s*.83,-1.72,.72),r);J['auge'+nm]=(e,s);g=G();g.ell((0,0,0),(.36,.40,.42),'eye','#fffdf2',30);g.ell((s*.20,-.18,.02),(.19,.21,.23),'eye','#0a0806',26);g.ell((s*.34,-.30,.11),(.06,.06,.07),'glow','#ffffff',12);ob(g.mesh('auge'),None,e)
    # Maul: Rachen, Ober- und Unterlippe
    g=G();g.ell((0,-2.35,-.05),(.86,.55,.66),'matte','#7a1a2e',30);ob(g.mesh('rachen'),None,r)
    lp=lambda z0,z1:[(1.02*math.sin(a),-2.35-.50*math.cos(a),z0+z1*math.cos(a)) for a in(-1.5+k*.25 for k in range(13))]
    o=_e(T(0,0,0),r);J['ober']=o;g=G();g.tube(lp(.30,.30),[.12]+[.20]*11+[.12],'skin','#ff8fa0',14);ob(g.mesh('ol'),None,o)
    k=_e(T(0,-1.4,-.30),r);J['kiefer']=k;g=G();g.tube([(x,y+1.4,z+.30) for x,y,z in lp(-.45,-.12)],[.14]+[.23]*11+[.14],'skin','#ff7f94',14);g.ell((0,-.62,-.18),(.86,.72,.30),'shell','#ffe2a8',26);g.ell((0,-.70,.06),(.50,.50,.12),'skin','#ff6f86',18);ob(g.mesh('ul'),None,k)
    h=_e(T(0,-.95,1.42,.25),r);J['muetze']=h;g=G();g.tube([(.55*math.cos(a),.55*math.sin(a),0) for a in(q/24*math.tau for q in range(24))],.13,'snowm','#ffffff',12,closed=True);g.tube([(0,0,.02),(0,.05,.45),(.05,.25,.85),(.25,.60,1.05),(.45,.95,.95)],[.55,.44,.30,.18,.07],'cloth','#d3203a',24);g.ell((.50,1.05,.90),.17,'snowm','#ffffff',16);ob(g.mesh('mz'),None,h);return J
def rf(J,i,t,M,maul=0.,sch=.3,v=9.,bl=0.):
    key(J['root'],i,M);key(J['schwanz'],i,T(0,2.55,0,0,0,sch*math.sin(t*v)));key(J['kiefer'],i,T(0,-1.4,-.30,.75*maul));key(J['ober'],i,T(0,0,.22*maul,-.10*maul))
    for nm in'LR':f,s=J['fin'+nm];key(f,i,T(s*1.02,-.55,-.35,0,s*(.2+.5*math.sin(t*v*.9)),0));e,s=J['auge'+nm];key(e,i,T(s*.83,-1.72,.72,.25*bl,0,s*-.45*bl))
# ---------------- Schattengestalt auf dem Tuning-Roller ----------------
def schatten():
    J=human(None,'#15151d','#0b0b10','#17171f','#101018',wer='m1');g=G();g.lathe([(.225,-.16),(.262,.02),(.255,.20),(.19,.36),(.08,.46),(.001,.49)],'cloth','#1b1b26',32,(0,.035,.10));ob(g.mesh('kapuze'),None,J['head']);g=G()
    g.ell((0,-.05,.18),(.205,.17,.215),'matte','#050507',26);ob(g.mesh('dunkel'),None,J['head'])
    for s in(-1,1):e=G();e.ell((s*.085,-.222,.20),(.040,.016,.026),'glow','#ffffff',16,(0,s*.35,0));ob(nurmat(e.mesh('blick'),neon('#ffe14a',5.)),None,J['head'])
    return J
def rollerfahrt(J,i,t,p,a,lean=0.,s=1.):   # steht auf dem Trittbrett
    key(J['root'],i,T(p[0],p[1],p[2]+.20,0,lean,a,s));key(J['body'],i,T(0,0,0,.30+.03*math.sin(t*13)));key(J['head'],i,T(0,0,1.2,-.24));glied(J,i,'legL',-.42,.62);glied(J,i,'legR',.10,.45);glied(J,i,'armL',-1.10,.35,0,.0);glied(J,i,'armR',-1.10,.35,0,.0)
def tuningroller(neonfarbe='#19f0ff'):
    r=_e();ob(scooter('#1c1c28'),None,r);g=G();g.box((0,.02,.095),(.20,.80,.018),'shell',neonfarbe,.006);[g.tube([(s*.105,-.38,.17),(s*.105,.40,.17)],.012,'shell',neonfarbe,8) for s in(-1,1)];ob(nurmat(g.mesh('neon'),neon(neonfarbe,7.)),None,r);l=licht((0,0,.25),55,C(neonfarbe),.15);l.parent=r
    g=G();[g.tube([(s*.06,.40,.12),(s*.06,.60,.13)],[.032,.040],'gold','#d8dce4',12) for s in(-1,1)];ob(g.mesh('auspuff'),None,r);return r
def flammen(par,seed=0):   # Auspuffflammen als Gelenk
    e=_e(T(0,.60,.13),par);g=G();g.lathe([(.05,0),(.085,.12),(.05,.34),(.001,.62)],'glow','#ff8a1c',14);ob(nurmat(g.mesh('fl'),neon('#ff7a1c',5.)),T(-.06,0,0,-math.pi/2),e);ob(nurmat(g.mesh('fl'),neon('#ff7a1c',5.)),T(.06,0,0,-math.pi/2),e);return e
# ---------------- Kleinkram ----------------
def socke():
    g=G();P=[(0,0,.0),(0,0,-.10),(0,0,-.20),(0,0,-.30),(0,0,-.40),(0,0,-.50),(0,-.03,-.60),(0,-.12,-.68),(0,-.24,-.71),(0,-.34,-.70)];n_=len(P)-1
    for q in range(n_):
        for h in range(3):a=Vector(P[q]).lerp(Vector(P[q+1]),h/3);b=Vector(P[q]).lerp(Vector(P[q+1]),(h+1.15)/3);c='#e3263a' if (q*3+h)//2%2 else '#fff6ea';g.tube([tuple(a),tuple(b)],[.088 if q<6 else .096]*2,'cloth',c,18)
    g.ell((0,-.36,-.70),(.096,.09,.094),'cloth','#2f9e5a',18);g.ell((0,.03,-.62),(.10,.085,.10),'cloth','#2f9e5a',18);[g.ell((.10*math.cos(q),.10*math.sin(q),.0+.02*math.sin(q*3)),.045,'snowm','#ffffff',10) for q in(k/12*math.tau for k in range(12))];return g.mesh('socke')
_mf={}
def muffin(k=0):
    if k in _mf:return _mf[k]
    g=G();fr=['#ff8fc0','#fff3dc','#7a4424','#8fe0d0','#ffd257'][k%5];pc=['#e3263a','#2f9e5a','#3f8fe0'][k%3];vs=[];F=[];m=36
    for z,r in((0,.085),(.11,.125)):
        for j in range(m):a=j/m*math.tau;q=r*(1+.045*(j%2));vs.append((q*math.cos(a),q*math.sin(a),z))
    F=[(j,(j+1)%m,m+(j+1)%m,m+j) for j in range(m)];g.add(vs,F,'cloth',pc,False);g.ell((0,0,.115),(.135,.135,.05),'stone','#c98a4a',24)
    P=[((.095-.088*u)*math.cos(u*15),(.095-.088*u)*math.sin(u*15),.14+.135*u) for u in(q/44 for q in range(45))];g.tube(P,[.045*(1-.55*q/44) for q in range(45)],'shell',fr,10);g.ell((0,0,.30),.034,'shell','#e3122e',14)
    rr=random.Random(k)
    for _ in range(26):a=rr.random()*6.28;u=rr.uniform(.1,.8);r=.125-.085*u;g.ell((r*math.cos(a),r*math.sin(a),.165+.12*u),(.006,.006,.014),'shell',rr.choice(BUNT),6,(rr.random()*3,rr.random()*3,0))
    _mf[k]=g.mesh('muffin');return _mf[k]
def stand(c1='#e3263a',c2='#fff6e8',titel=None,w=3.4,ware='muffin',seed=1):
    """Flohmarktstand mit gestreifter Markise, Lichterkette und Ware; Vorderkante -Y"""
    g=G();g.box((0,0,.88),(w,1.0,.08),'wood','#b98549',.02);g.box((0,-.48,.44),(w,.05,.86),'wood','#8a5a2c',.02);[g.box((-w/2+.2+q*(w-.4)/9,-.515,.44),(.05,.02,.80),'wood','#6b4322',.008) for q in range(10)]
    for sx in(-1,1):
        for y,z in((-.55,2.25),(.5,2.65)):g.tube([(sx*w/2,y,0),(sx*w/2,y,z if ware!='tisch' else .9)],.045,'wood','#7a4c26',10)
    k=12 if ware!='tisch' else 0
    for q in range(k):
        x0,x1=-w/2-.12+(w+.24)*q/k,-w/2-.12+(w+.24)*(q+1)/k;c=c1 if q%2 else c2;g.add([(x0,.6,2.72),(x1,.6,2.72),(x1,-.85,2.22),(x0,-.85,2.22)],[(0,1,2,3)],'cloth',c,False);xm=(x0+x1)/2;g.add([(x0,-.85,2.22),(x1,-.85,2.22),(x1,-.86,2.05),(xm+.06,-.86,1.98),(xm-.06,-.86,1.98),(x0,-.86,2.05)],[(0,1,2,3,4,5)],'cloth',c,False)
    if k:kette(g,(-w/2,-.90,2.02),(w/2,-.90,2.02),.14,12,.045);rr=random.Random(seed)
    if ware=='kram':
        for q in range(9):
            x=-w/2+.25+q*(w-.5)/8;c=rr.choice(['#ff7a59','#35b6c9','#f2b52e','#e0508a','#7ad04f','#b98cff']);u=q%4
            if u==0:g.lathe([(.001,0),(.09,0),(.13,.12),(.07,.26),(.09,.32),(.08,.32),(.06,.26)],'shell',c,20,(x,rr.uniform(-.25,.2),.92))
            elif u==1:g.box((x,rr.uniform(-.2,.2),1.02),(.24,.20,.20),'shell',c,.02)
            elif u==2:g.ell((x,0,1.05),(.13,.11,.13),'cloth',c,18);[g.ell((x+s*.09,0,1.16),.05,'cloth',c,12) for s in(-1,1)]
            else:g.lathe([(.06,0),(.02,.05),(.02,.22),(.14,.24),(.10,.42)],'glow',c,16,(x,.05,.92))
    r=_e();ob(g.mesh('stand'),None,r)
    if ware=='muffin':
        q=0
        for z,m in((0,7),(1,6),(2,4)):
            for j in range(m):ob(muffin(q),T((j-(m-1)/2)*.30,.02*(j%2)-.05,.92+z*.27,0,0,q),r);q+=1
    if titel:ob(text(titel,FT,.30,.02,w-.4,'#fff6e0',None,.004),T(0,-.90,2.44,math.pi/2) if k else T(0,-.55,.46,math.pi/2),r)
    return r
def angel(par=None,L=3.):
    g=G();g.tube([(0,.35,-.05),(0,-.25,.10),(0,-L*.6,L*.32),(0,-L,L*.40)],[.026,.022,.013,.005],'wood','#7a4c26',8);g.tube([(0,.35,-.05),(0,.05,.02)],.032,'cloth','#2a1a10',10);g.lathe([(.055,-.03),(.055,.03)],'gold','#c9ccd4',16,(0,-.02,-.02));return ob(g.mesh('angel'),None,par)
def haken():
    g=G();g.tube([(0,0,.10),(0,0,-.05),(.01,-.0,-.12),(.05,0,-.155),(.09,0,-.12),(.095,0,-.07)],[.011,.011,.011,.011,.010,.002],'gold','#dfe3ea',10);g.ell((0,0,.12),(.022,.022,.022),'gold','#dfe3ea',10);return g.mesh('haken')
def schnur(A,B_fn,off=(0,0,0)):   # Angelschnur zwischen zwei bewegten Punkten; je Bild neu
    me=bpy.data.meshes.new('schnur');me.materials.append(neon('#dff6ff',.8));o=ob(me)
    def f(i):
        bpy.context.view_layer.update();a,b=A(),B_fn();me.clear_geometry();vs=[];m=14
        for q in range(m+1):
            p=a.lerp(b,q/m)-Vector((0,0,.10*4*q/m*(1-q/m)));vs+=[p+Vector((-.0028,0,-.0028)),p+Vector((.0028,0,-.0028)),p+Vector((0,0,.0035))]
        me.from_pydata(vs,[],[(q*3+j,q*3+(j+1)%3,q*3+3+(j+1)%3,q*3+3+j) for q in range(m) for j in range(3)]);me.update()
    HOOK.append(f);return o
def muetzchen(J,sherlock=True):   # Detektivmütze für Cappy
    g=G();g.lathe([(.285,.0),(.30,.05),(.275,.14),(.17,.215),(.001,.235)],'cloth','#8a6a3a',36);
    for q in range(12):a=q/12*math.tau;g.tube([(.290*math.cos(a)*r,.290*math.sin(a)*r,z) for r,z in((1.02,.05),(.94,.145),(.60,.215),(.05,.24))],.008,'cloth','#5a3f1e',6)
    for s in(-1,1):
        vs=[];F=[];m=14
        for q in range(m+1):
            a=math.pi*q/m
            for u in(0,1):r=.275+.17*u*math.sin(a);vs.append((r*math.cos(a)*(1 if u==0 else .92),s*r*math.sin(a) if u==0 else s*(.275*math.sin(a)+.17*math.sin(a)),.03-.05*u))
        F=[(q*2,q*2+1,q*2+3,q*2+2) for q in range(m)];g.add(vs,F,'cloth','#7a5a2e')
    g.ell((0,0,.245),(.035,.035,.025),'cloth','#c8452e',14);return ob(g.mesh('sherlock'),T(0,.06,.285,-.05),J['head'])
def lupe(M=None,par=None):
    e=_e(M,par);g=G();g.tube([(.16*math.cos(a),0,.16*math.sin(a)) for a in(q/32*math.tau for q in range(32))],.022,'gold','#ffc64a',12,closed=True);g.tube([(0,0,-.17),(0,0,-.44)],[.022,.032],'wood','#5a2f18',12);ob(g.mesh('lupe'),None,e);g=G();g.ell((0,0,0),(.15,.018,.15),'shell','#fff',28);ob(nurmat(g.mesh('glas'),glasmat()),None,e);return e
def stapfen(L_,c='#8a6a44',s=1.):   # Pfotenabdrücke als dunkle Mulden im Sand
    g=G()
    for x,y,a in L_:
        ca,sa=math.cos(a),math.sin(a);f=lambda u,v:(x+(u*ca-v*sa)*s,y+(u*sa+v*ca)*s,.956)
        g.ell(f(0,-.05),(.115*s,.080*s,.012),'matte',c,18,(0,0,a));[g.ell(f(u,v),(.036*s,.052*s,.012),'matte',c,14,(0,0,a)) for u,v in((-.145,.085),(-.05,.155),(.05,.155),(.145,.085))]
    return ob(g.mesh('stapfen'))
CAST=['nele.west0','l4n4.2202','sxsi_muc','luana.mus1c','wilma.bchmn','_bxsti7','minuscha99','val3n14tina','nxemi.blk','buddiesmum91']
LOOK=[('#f0c39c','#d9a441','#ff7a59','#2f4f8a',True,'f2'),('#8a5633','#2a1a10','#35b6c9','#f2efe6',False,'m1'),('#f3c9a0','#7a3d1c','#7ad04f','#3b3f6a',True,'f1'),('#d9a178','#1f140e','#ffb52e','#2b3a67',False,'m2'),('#f5d0ae','#b5502a','#b98cff','#2f4f8a',True,'f1'),('#c98a5c','#1c120d','#e3263a','#f2efe6',False,'m2'),('#e8ab7c','#2b1a10','#3f8fe0','#3b3f6a',True,'f2'),('#f0c39c','#5a2f18','#12a594','#2b3a67',True,'f1'),('#8a5633','#140d0a','#f2b52e','#2f4f8a',True,'f2'),('#f3c4a0','#74451f','#e0508a','#3b3f6a',False,'m1')]
TAGS=[]
def _tags(f):   # Namensschilder drehen sich immer zur Kamera
    bpy.context.view_layer.update()
    for J,e,z in TAGS:M=J['root'].matrix_world;d=co.matrix_world.translation-M.translation;e.matrix_basis=T(0,0,z+J.get('taghoch',0),0,0,math.atan2(d.x,-d.y)-M.to_euler().z)
HOOK.append(_tags)
def leute(K,hat=(),tag_=True):
    O=[]
    for k in K:a=LOOK[k];J=human(None,a[0],a[1],a[2],a[3],a[4],hat=k in hat,wer=a[5]);J['nr']=k;tag_ and TAGS.append((J,tf(J,CAST[k],2.12 if k in hat else 1.99),2.12 if k in hat else 1.99));O.append(J)
    return O
