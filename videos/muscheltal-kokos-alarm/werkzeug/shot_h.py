# „Kokos-Alarm“ (26.12.): alle Einstellungen. Zeiten = Sekunden ab Szenenbeginn, C_ = Beginn im Film
exec(open(HIER+'/gemeinsam_y.py').read());sc.cycles.transparent_max_bounces=6
HOOK.append(lambda f:setattr(sc.cycles,'transparent_max_bounces',int(os.environ.get('TB','48'))))
KH=[None]
_dorf=dorf
def dorf(**k):
    KH[0]=KH[0] or [kokoshuette(q) for q in(4,5)];k.setdefault('H',KH[0]);return _dorf(**k)
NEU=['stella_16303','marla.1912','lucanagel27','mia_carolina8','jamieliam05','grxgor_mtb'];ALT=['miolone','e.l0780','frosiafrosiafrosia','anna.xx186']
LEUTE+=[('#6a4128','#1c120c','#ff5d8f','#2b3a67',True,'f1'),('#f0c39c','#8a4a22','#4fc46a','#33507a',False,'m2')]
def leut(k):a=LEUTE[k%6];return human(None,a[0],a[1],a[2],a[3],a[4],wer=a[5])
def nuss(seed=3):
    """Ganze Kokosnuss (Umriss wie die Kokos-Hütte) mit Fasern und drei „Augen“; Unterkante z=-.1"""
    R.seed(seed);g=G();H_=3.3;RB=2.2;prof=[(max(.004,RB*math.sin(math.pi*(.004+.992*u))**.86),H_*(1-math.cos(math.pi*(.004+.992*u)))/2-.12) for u in[i/34 for i in range(35)]];fl=lambda z:float(np.interp(z,[p[1] for p in prof],[p[0] for p in prof]));g.lathe(prof,'wood','#6b4023',56)
    for k in range(900):
        a=R.random()*math.tau;z=R.uniform(.02,3.12);l=R.uniform(.25,.9);P=[]
        for q in range(5):zz=max(-.1,z-l*q/4);aa=a+.06*math.sin(q+k);r=fl(zz)+R.uniform(.004,.07)*(1 if 0<q<4 else .2);P.append((r*math.cos(aa),r*math.sin(aa),zz))
        g.tube(P,[.008,.019,.022,.017,.005],'straw',V(R.choice(['#7d4d2a','#5a341b','#93613a','#a8764a']),.12),5)
    for x,z,q in((-.62,2.15,.27),(.62,2.15,.27),(0,1.30,.34)):
        y=-math.sqrt(max(.01,fl(z)**2-x*x));g.ell((x,y+.03,z),(q*1.25,.10,q*1.30),'wood','#c39a68',20);g.ell((x,y-.03,z),(q,.10,q*1.05),'eye','#120a06',20)
    return g.mesh('nuss')
import kokos3d as K3
def haustuerlos(k):   # Kokos-Hütte mit vorgesetztem Türbogen und echter Öffnung
    q=inspect.getsource(K3.kokoshuette);a=q.index("    for r,yo,mt,c in((.66");e=q.index("    for sg in(-1,1):   # runde Fenster");q=q[:a]+"    bogen(g)\n"+q[e:];q=q.replace("def kokoshuette(","def kh2(")
    def bogen(g):
        n_=20;K=lambda r,z0=.02:[(-r,z0)]+[(-r*math.cos(math.pi*v/n_),1.12+r*math.sin(math.pi*v/n_)) for v in range(n_+1)]+[(r,z0)]
        A,B=K(.66),K(.50);m=len(A);V_=[(x,y,z) for y in(TY_+.05,-1.1) for P in(A,B) for x,z in P]   # außen vorn, innen vorn, außen hinten, innen hinten
        F=[]
        for v in range(m-1):F+=[(v,v+1,m+v+1,m+v),(2*m+v,2*m+v+1,v+1,v),(m+v,m+v+1,3*m+v+1,3*m+v)]
        g.add(V_,F,'shell','#fff4e2',False);g.add([(x,TY_+.15,z) for x,z in B],[tuple(range(m))],'glow','#7a3c10',False)
        g.tube([(x*1.02,TY_+.04,z) for x,z in K(.58)],.075,'shell','#fff4e2',8)
    ns=dict(K3.__dict__);ns['bogen']=bogen;exec(q,ns);return ns['kh2'](k,True)
TX_,TY_=-.5,-2.42
def tuer():
    """Gerades Türblatt mit Bogen; Scharnier links"""
    r=.49;h=1.12;P=[(-r,.05)]+[(-r*math.cos(math.pi*q/20),h+r*math.sin(math.pi*q/20)) for q in range(21)]+[(r,.05)];m=len(P);g=G();vs=[(x-TX_,y,z) for y in(0,.08) for x,z in P];g.add(vs,[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(q,q+m,(q+1)%m+m,(q+1)%m) for q in range(m)],'wood','#3f9b62',False)
    for y in(-.006,.086):
        for x in(-.25,0,.25):g.tube([(x-TX_,y,.08),(x-TX_,y,h+math.sqrt(r*r-x*x)-.04)],.013,'wood','#2b6e44',5)
        for z in(.42,1.08):g.box((-TX_,y,z),(.90,.05,.10),'wood','#2f7549',.012)
    for o in(-.07,.15):g.ell((.36-TX_,o,.8),.05,'gold','#ffcf5a',12)
    return g.mesh('tblatt')
class Haus:
    """Kokos-Hütte aus Teilen: Wand, Palmdach, Tür mit Scharnier"""
    def __init__(s,k=1):
        w,d=haustuerlos(k);s.r=_e();ob(w,None,s.r);s.d=_e(None,s.r);ob(d,None,s.d);s.t=_e(T(TX_,TY_,0),s.r);ob(tuer(),None,s.t)
    def auf(s,i,w):key(s.t,i,T(TX_,TY_,0,0,0,-w))
    def dach(s,i,u,dz=0.):key(s.d,i,T(0,0,3.18*(1-u)+dz,0,0,2.2*(1-u),max(.001,u)))
def renn(J,i,t,p,a,ph,sp=1.,neig=.20):   # panischer Sprint, Arme in der Luft
    def b(q):return(-.80*math.sin(q),.18+1.25*max(0,math.cos(q))**1.3)
    s_=math.sin(ph);steh(J,i,t,p,a,(-.18,.10*s_,.10*math.sin(ph*.5)),neig,1.,.10*abs(math.cos(ph))**2,(-2.55-.35*s_,.45+.25*math.cos(ph*2),0,-.38),(-2.55+.35*s_,.45+.25*math.sin(ph*2),0,.38),b(ph),b(ph+math.pi),.06*s_)
def meteor(o,TE,P0,P1,gr=1.,m=60,dreh=1.8,kugeln=((0,0,0),),t_=lambda i:i/FPS):
    """Brennende Kokosnuss auf fester Bahn; liefert Mittelpunkt(t)"""
    fp=lambda t:Vector(P0).lerp(Vector(P1),min(1,max(0,t/TE))**1.2);hp=lambda t:fp(t)+Vector((0,0,1.6*gr))
    if m:spur(hp,TE,t_,n,FPS,m,.030,gr);[feuerball(lambda t,q=q:hp(t)+Vector(q),TE,t_,n,FPS) for q in kugeln]
    return fp
def alarmlicht(i,t,L_):   # rote Alarm-Lampen drehen sich über dem Strand (2 Umläufe je Sekunde)
    for k,l in enumerate(L_):a=t*2*math.pi*1.1+k*math.pi;l.data.energy=1500*max(0,math.sin(a))**2;l.data.keyframe_insert('energy',frame=i)
_mini[0]=kokoshuette(3,True)
def kplatz(**k):
    P=[(0,1.),(-6.2,3.4),(6.2,3.6),(-3.3,9.8),(3.4,10.2),(-9.6,10.6),(9.6,11.),(0,16.8),(-6.6,17.6),(6.6,17.4)];return P
if SHOT=='h1':   # HOOK: Kokosnuss-Meteore schlagen ein, alle rennen, die größte kommt direkt auf uns zu
    dorfplatz(keep=lambda x,y:-79<y<-40 and abs(x)<60);abendlicht(k=1.1);TE=.27;TH=WO('A1','himmel');P=kplatz()[1:];M_=[kokoshuette(1),kokoshuette(2)];H=[ob(M_[k%2]) for k in range(len(P))];NU=nuss();N1=ob(NU)
    f1=meteor(N1,TE,(-4.4,HY+6.,12.5),(-1.1,HY+1.0,.55),.8,22,kugeln=((0,0,0),(1.2,-1.2,.8),(-1.3,-1.,1.4)))
    staubstoss((-1.1,HY+.6,1.),TE+.02,26,10.,5,2.6,.50,.85);truemmer((-1.1,HY-1.4,1.1),TE,120);funken((-1.1,HY-1.8,1.8),90,3,'#ffb347',4.4,TE,.95,5.,.05);BL_=licht((0,HY-3,2.6),0,(1,.5,.18),1.2)
    KL=[(.92,(5.4,8.)),(1.32,(-6.4,9.)),(1.72,(1.6,12.)),(2.10,(-2.6,7.5))];NN=[]   # weitere Einschläge dahinter
    for q,(z,(x,y)) in enumerate(KL):
        o=ob(NU);NN.append((o,z,Vector((x,HY+y+8,19)),Vector((x,HY+y,.6))));funken((x,HY+y-2,2.2),40,20+q,'#ffb347',3.6,z,.8,5.,.06);staubstoss((x,HY+y-1.2,1.),z,8,5.,30+q,2.4,.6,.9);k_=licht((x,HY+y-3,3.),0,(1,.45,.15),1.)
        for i in range(-1,n+1):t=i/FPS;k_.data.energy=9000*math.exp(-(t-z)*6) if t>=z else 0;k_.data.keyframe_insert('energy',frame=i)
    for z,(x,y) in KL:   # Feuerschweif und Explosion für jede weitere Nuss
        a_,b_=Vector((x,HY+y+8,19)),Vector((x,HY+y,2.2));bahn=lambda t,a_=a_,b_=b_,z=z:a_+Vector((0,0,min(80,(z-.40-t)*300))) if t<z-.40 else a_.lerp(b_,min(1,(t-z+.40)/.40)**1.1);feuerball(bahn,z,lambda i:i/FPS,n,FPS)
    T3=TH+.30;N3=ob(NU);g3=lambda t:Vector((1.6,HY+9,17+min(80,(TH-.42-t)*300))) if t<TH-.42 else Vector((1.6,HY+9,17)).lerp(Vector((.35,HY-9.3,1.55)),max(0,min(1,(t-(TH-.42))/(T3-TH+.42)))**1.5)
    ta=lambda i:i/FPS;[feuerball(lambda t,q=q:g3(t)+Vector(q),T3,ta,n,FPS,False) for q in((0,1.6,2.6),(.9,2.2,3.2))];L3=licht((0,0,0),0,(1,.45,.15),1.)
    J=[leut(k) for k in(1,0,2,5)];NM=['miolone','stella_16303','marla.1912','lucanagel27'];[tafel(j,NM[k],FI) for k,j in enumerate(J)];ST=[(-1.55,-1.2,.34,4.3),(1.35,-.9,.42,4.6),(-3.2,.2,.62,4.4),(3.0,.4,.72,4.2)];AL_=[licht((-3.6,HY-7.4,3.2),0,(1,.03,.03),.7),licht((3.6,HY-7.0,3.2),0,(1,.03,.03),.7)];K=krabbe();minihaus(K['body'])
    def f(i,t):
        alarmlicht(i,t,AL_);bl=0 if t<TE-.02 else 16000*math.exp(-(t-TE)*7);BL_.data.energy=max(bl,1500*(t<TE));BL_.data.keyframe_insert('energy',frame=i);p=f1(t);w=t-TE;key(BL_,i,Matrix.Translation(p+Vector((0,-3.4,2.))))
        if w<0:key(N1,i,T(p.x,p.y,p.z,.8*(1-t/TE),-.9*(1-t/TE),.5*(1-t/TE)))
        else:q=.26*math.exp(-w*7)*math.cos(w*24);key(N1,i,T(-1.1,HY+1.,.55,-.10,.16+.08*math.exp(-w*5)*math.sin(w*19),.10,(1+.5*q,1+.5*q,1-q)))
        for q,(o,z,a,b) in enumerate(NN):
            u=(t-(z-.40))/.40
            if u<0:key(o,i,T(0,0,-60,s=.001));0
            elif u<1:v=a.lerp(b,u**1.1);key(o,i,T(v.x,v.y,v.z,t*9,t*7,q));
            else:c=.2*math.exp(-(t-z)*7)*math.cos((t-z)*24);key(o,i,T(b.x,b.y,b.z,-.1,.15*(-1)**q,0,(1+.5*c,1+.5*c,1-c)));0
        for k,o in enumerate(H):   # Druckwellen reißen die Hütten hoch
            x,y=P[k];z=ry=rx=sq=0.
            for z0,kx,ky in[(TE,-1.1,1.)]+[(z_,a_[0],a_[1]) for z_,a_ in KL]:
                r=math.hypot(x-kx,y-ky);w=t-z0-.035*r;d=.55;hf=2.4/(1+.16*r)
                if 0<w<d:u=w/d;z=max(z,4*hf*u*(1-u));ry=.36*(1 if x>kx else -1)*math.sin(math.pi*u)*min(1,hf);rx=-.2*math.sin(math.pi*u)*min(1,hf)
                elif d<=w<d+.5:sq+=.14*min(1,hf)*math.exp(-(w-d)*9)*math.cos((w-d)*26)
            hstell(o,i,x,HY+y,z,sq,1.,0.,rx,ry)
        for k,j in enumerate(J):   # Flucht auf die Kamera zu
            x,y,z0,v=ST[k];w=t-z0;s_=max(0,w)*v
            if w<0:key(j['root'],i,T(0,0,-60,s=.001))
            else:renn(j,i,t,(x*(1+.10*w),HY+y-s_,1),-.10*x*.4,k+w*17.);mimik(j['F'],i,t,dict(ruf=.95,auf=.5),1.,1.,(0,0),.03)
        kra(K,i,t,(-.1+.5*math.sin(t*5),HY-2.2-3.1*max(0,t-.5),1.+.10*abs(math.sin(t*22))),.2*math.sin(t*9),1.35,0.,1.3+.5*math.sin(t*20)) if t>.5 else key(K['root'],i,T(0,0,-60,s=.001))
        p=g3(t);key(N3,i,T(p.x,p.y,p.z,.35-1.2*(T3-t),.4*(T3-t),.2) if t>TH-.42 else T(0,0,-60,s=.001));key(L3,i,Matrix.Translation(p+Vector((0,-3.2,1.2))));L3.data.energy=1600 if t>TH-.42 else 0;L3.data.keyframe_insert('energy',frame=i)
    runde(f)
    def kam(u):
        t=u*n/FPS;k=1-math.exp(-max(0,t-TE)*5.);a=sm(.75,TH-.3,t);c=sm(TH-.35,TH+.1,t);e=Vector((.4,HY-10.2,1.5)).lerp(Vector((.7,HY-13.4,2.3)),k).lerp(Vector((.1,HY-16.4,2.0)),a);z=Vector((-1.9,HY+1.,6.6)).lerp(Vector((-.6,HY,3.6)),sm(0,TE,t)).lerp(Vector((0,HY+2,4.0)),a).lerp(Vector((.2,HY,4.6)),c);return e+beben(t,[TE,TE+.10]+[z_ for z_,_ in KL],.34,6)+beben(t,[TE],.5,5),z+beben(t,[TE+.02]+[z_ for z_,_ in KL],.22,6)
    fahrt(kam,26)
if SHOT=='h2':   # die Kokosnuss steckt im Sand, PLOPP, sie wird zum Haus: Dach, Tür, Schild
    dorfplatz(keep=lambda x,y:-90<y<-40 and abs(x)<60);abendlicht(y=HY-5.5,k=1.);TK=WO('A2','kokos');TT_=WO('A2','tür');TN=WO('A2','deinem');TD_=WO('A2','namen');TP=TT_-.34;NU=ob(nuss());HA=Haus(3);H2=[ob(kokoshuette(1),T(-6.6,HY+4.6,1)),ob(kokoshuette(2),T(6.6,HY+4.8,1))]
    staubstoss((0,HY-.4,1.),-.12,46,9.,6,2.6,1.0,1.1);truemmer((0,HY-1.6,1.1),-.10,70);funken((0,HY-1.8,2.),60,5,'#ffb347',3.6,-.05,.9,5.,.05);wolke((0,HY-1.3,2.2),TP,34,7,'#fff1d6',.5,.55,3.0);sterne((0,HY-2.4,3.0),TP+.04,60,5,4.4)
    b,tx=schild('@dein.name',FI,w=2.7,sz=.43);SM=T(1.62,HY-3.0,1,0,0,-.18,1.);fall(ob(b),SM,TN,5.,.20,.18);fall(ob(tx),SM@T(0,-.06,.72,math.pi/2),TN,5.,.20,0.);sterne((1.5,HY-3.2,1.8),TN+.20,34,8,3.2);J=ich();K=krabbe();minihaus(K['body']);gl=licht((0,HY-3.6,2.0),0,(1,.45,.15),1.)
    def f(i,t):
        gl.data.energy=1500*math.exp(-t*2.6) if t<TP else 0;gl.data.keyframe_insert('energy',frame=i);w=t-TP
        if w<0:
            q=.20*math.exp(-t*7)*math.cos(t*24);r_=.05*math.sin(t*44)*sm(TP-.55,TP-.05,t);key(NU,i,T(0,HY,.62,-.06,r_+.05*math.exp(-t*4)*math.sin(t*20),0,(1+.6*q+.10*sm(TP-.2,TP,t),1+.6*q,1-q+.06*sm(TP-.2,TP,t))));key(HA.r,i,T(0,0,-60,s=.001));HA.auf(i,0);HA.dach(i,.01)
        else:
            q=.26*math.exp(-w*6)*math.cos(w*24);key(NU,i,T(0,0,-60,s=.001));hstell(HA.r,i,0,HY,0,q);u=1-math.exp(-max(0,w-.02)*13)*math.cos(max(0,w-.02)*20);HA.dach(i,max(.01,u));HA.auf(i,2.0*sm(TT_+.02,TT_+.16,t)+.22*math.exp(-max(0,t-TT_-.16)*7)*math.sin(max(0,t-TT_-.16)*22))
        a=sm(TT_+.12,TT_+.62,t);l=math.sin(math.pi*a);z0=TT_+.62
        if t<TT_+.08:key(J['root'],i,T(0,0,-60,s=.001))
        elif a<1:steh(J,i,t,(-1.05*a,zw(HY-2.2,HY-4.3,a),1+1.0*l+.1*(1-a)),-.05,(-.1,0,0),-.10*l,1.,0.,(-2.5*a,.3,0,-.4),(-2.5*a,.3,0,.4),(-.6*l,.9*l),(-.2*l,.5*l),boden=False)
        else:
            s_=sm(TD_-.05,TD_+.20,t)
            if s_<=0:tanz(J,i,t,(-1.05,HY-4.3,1),0.,(t-z0)*2.4,1.,.20)
            else:steh(J,i,t,(-1.05,HY-4.3,1),.25*s_,(-.05,.05*math.sin(t*5),.35*s_),0.,1.,0.,(-2.5*(1-s_)-.2,.3,0,-.3*(1-s_)),(zw(-2.5,-1.45,s_),.3-.15*s_,0,.95*s_),(-.05,.06),(.04,.05),.03*math.sin(t*4))
        mimik(J['F'],i,t,dict(lach=1.,auf=.65),1.,1.);x=zw(-3.4,-2.35,sm(.15,.8,t));kra(K,i,t,(x,HY-4.6,1+.16*abs(math.sin(t*9))),.5,1.35,1.,(1.2+.5*math.sin(t*15)) if w>0 else .3)
    runde(f);fahrt(lambda u:(Vector((zw(-.9,.55,sm(0,1,u)),HY-zw(9.2,11.4,sm(.10,.55,u)),zw(1.7,2.4,u)))+beben(u*n/FPS+.05,[0.],.45,6)+beben(u*n/FPS,[TP,TN+.20],.16,7),(.15,HY,zw(3.3,3.45,u))),26)
if SHOT=='h3':   # überall ziehen Neue ein: Kokosnüsse regnen und werden Häuser, Schilder mit echten Namen
    dorfplatz(feld=(-15,15,-15,-1.2),keep=lambda x,y:-74<y<-40 and abs(x)<60,palmen=((-10.8,1.4),(11.,1.8)));abendlicht(y=HY-3,k=1.3);P=[(-3.6,-.6),(3.7,-.3),(0,6.6),(-8.6,6.2),(8.6,6.6),(-4.6,13.),(4.7,13.4),(0,19.5),(-9.8,19.5),(9.8,20.)];Z=[.02,.30,.52,.72,.86,1.00,1.12,1.24,1.34,1.44];HT=[kokoshuette(k,True) for k in(1,2,3)];NU=nuss();A=[];rr=random.Random(4)
    for k,(x,y) in enumerate(P):
        w,d=HT[k%3];r=_e();ob(w,None,r);e=_e(None,r);ob(d,None,e);A.append((ob(NU),r,e));wolke((x,HY+y-1.0,2.2),Z[k]+.02,16,k,'#fff1d6',.55,.50,3.0);staubstoss((x,HY+y-1.4,1.),Z[k],10,4.2,40+k,1.6,.7,.8)
    sx=[(P[k][0]+(1.35 if k%2==0 else -1.35),P[k][1]-3.1,Z[k]+.16,NEU[k+1]) for k in(0,1)]+[(1.75,3.5,Z[2]+.16,NEU[4])]
    for x,y,z,nm in sx:b,tx=schild('@'+nm,FI,w=2.75,sz=.40);SM=T(x,HY+y,1,0,0,0,.94);fall(ob(b),SM,z,5.,.2,.12);fall(ob(tx),SM@T(0,-.06,.72,math.pi/2),z,5.,.2,0.)
    J=[leut(k) for k in(0,1,2)];X=[(-.60,-5.0),(.66,-4.8),(.05,-1.6)];[tafel(j,(ALT[1],ALT[0],ALT[3])[k],FI) for k,j in enumerate(J)];sterne((-3.6,HY-3,3),Z[0]+.05,30,3,3.6);sterne((3.7,HY-3,3),Z[1]+.05,30,4,3.6)
    def f(i,t):
        for k,(o,r,e) in enumerate(A):
            x,y=P[k];w=t-Z[k];u=w/.34+1
            if u<0:key(o,i,T(x-3,HY+y+2,1+(16 if k<3 else 6)+min(80,-u*45),4,3,k));key(r,i,T(x,HY+y,.4,s=.001))
            elif w<0:key(o,i,T(x-3*(1-u),HY+y+2*(1-u),1+(16 if k<3 else 6)*(1-u*u),4*(1-u),3*(1-u),k));key(r,i,T(x,HY+y,.4,s=.001))
            else:key(o,i,T(x,HY+y,1,s=.001));c=.30*math.exp(-w*7)*math.cos(w*24);hstell(r,i,x,HY+y,0,c,1.,-.05*x/4);v=1-math.exp(-w*13)*math.cos(w*20);key(e,i,T(0,0,3.18*(1-v),0,0,1.8*(1-v),max(.001,v)))
        for k,j in enumerate(J):
            z=(Z[0],Z[1],Z[2])[k]+.22
            if t<z:key(j['root'],i,T(0,0,-60,s=.001))
            else:tanz(j,i,t,(X[k][0],HY+X[k][1],1),(-.15,.15,0)[k],(t-z)*2.3+.1*k,1.,.24)
            mimik(j['F'],i,t,dict(lach=1.,auf=.6),1.,1.)
    runde(f);fahrt(lambda u:(Vector((zw(-.8,.5,u),HY-zw(11.6,13.6,sm(0,1,u)),zw(2.3,4.2,sm(.1,1,u))))+beben(u*n/FPS,Z[:6],.16,8),(0,HY+zw(1.,2.5,u),zw(3.5,3.3,u))),24)
if SHOT=='h4':   # riesiger Folgen-Knopf, die Krabbe springt drauf
    dorfplatz();Y0=HY-5.2;abendlicht(y=Y0,k=1.1);TF=WO('C1','folg');RO=_e();PK=.86
    def pille(c,r,l):g=G();g.tube([(-l,0,0),(l,0,0)],r,'shell',c,48);[g.ell((sg*l,0,0),(r,r,r),'shell',c,48) for sg in(-1,1)];return g.mesh('pille')
    AN=ob(pille('#ff2350',.80,1.62),T()@Matrix.Diagonal((1,.55,1,1)),RO);AU=ob(pille('#17b978',.80,1.62),T()@Matrix.Diagonal((1,.55,1,1)),RO);ob(pille('#ffffff',.97,1.62),T(0,.16,0)@Matrix.Diagonal((1,.50,1,1)),RO);A1_=ob(text('+ Folgen',FT,.98,.05,3.7,'#ffffff',None,.012),T(0,-.47,-.03,math.pi/2),RO);A2_=ob(text('Gefolgt!',FT,.98,.05,3.7,'#ffffff',None,.012),T(0,-.47,-.03,math.pi/2),RO)
    g=G();[g.box((s*1.45,.25,-1.35),(.24,.24,1.5),'wood','#8a5a2c',.05) for s in(-1,1)];ob(g.mesh('pf'),T(0,Y0,2.55));K=krabbe();minihaus(K['body']);sterne((0,Y0-.6,3.),TF+.02,80,5,4.6);J=[leut(1),leut(0)];[tafel(j,(NEU[3],NEU[5])[k],FI) for k,j in enumerate(J)]
    HZ=[blase('♥',c,.9,.8,False)[0] for c in()]
    def f(i,t):
        w=t-TF;pr=0 if w<0 else math.exp(-w*9)*math.cos(w*24);pu=.035*math.sin(t*9)*(w<0);key(RO,i,T(0,Y0,2.95-.16*pr,-.04,0,0,(1+pu+.10*pr,1,1+pu-.22*pr)))
        for o,an in((AN,w<0),(A1_,w<0),(AU,w>=0),(A2_,w>=0)):o.hide_render=not an;o.keyframe_insert('hide_render',frame=i)
        # Krabbe rennt an, lugt hoch, springt mit Anlauf auf den Knopf und feiert oben
        a=sm(0,TF-.62,t);u=(t-(TF-.42))/.42;d=min(.12,max(0,t-(TF-.60)))
        if u<0:p=(zw(-3.4,-.5,a),Y0-2.5,1+.12*abs(math.sin(t*20))*(a<1));q=-.35*sm(TF-.62,TF-.45,t)
        elif u<1:p=(zw(-.5,.3,u),zw(Y0-2.5,Y0-.05,u),zw(1.,3.88,u)+1.5*math.sin(math.pi*u));q=.2
        else:p=(.3+.25*math.sin(w*6),Y0-.05,3.84-.16*pr+.30*abs(math.sin(max(0,w-.25)*8)));q=0
        kra(K,i,t,p,.45*(u<0)*(1-a)+.12*math.sin(t*6),1.6,0.,1.0+.6*math.sin(t*15),q)
        for k,j in enumerate(J):
            x=(-1.75,1.75)[k]
            if w<.05:steh(j,i,t,(x,Y0-1.9,1),(.25,-.25)[k],(-.12,.05*math.sin(t*5),(.35,-.35)[k]),0.,1.,.05*abs(math.sin(t*10+k)),*(((-.3,.4,0,.1),(-1.75,.15,0,.45)) if k==0 else ((-1.75,.15,0,-.45),(-.3,.4,0,-.1))))
            else:tanz(j,i,t,(x,Y0-1.9,1),(.15,-.15)[k],w*2.4,1.,.26)
            mimik(j['F'],i,t,dict(lach=1.,auf=.6),1.,1.)
    runde(f);fahrt(lambda u:(Vector((zw(-1.0,.5,u),Y0-zw(8.9,8.1,sm(0,.8,u)),zw(2.0,2.4,u)))+beben(u*n/FPS,[TF],.22,7),(0,Y0,zw(3.35,3.45,u))),24)
if SHOT=='h5':   # nachts: Krabben hämmern an der Hütte
    abend=lambda *a:nacht(.95);dorfplatz(keep=lambda x,y:-90<y<-40 and abs(x)<60 and abs(x)>4);HA=Haus(3)
    licht((-3.4,HY-4.6,3.2),420,(1,.70,.38),.5);licht((3.6,HY-4.2,3.4),300,(1,.62,.32),.5);licht((0,HY-9,7),260,(.55,.68,1.),1.5);D=n/FPS;g=G();g.ell((0,0,0),2.6,'glow','#fff2c4',40);mo=ob(g.mesh('mond'),T(-9.5,HY+46,24.))
    K=[krabbe() for _ in range(3)];[minihaus(k['body']) for k in K[:1]];KP=[(-2.75,-2.9,.55),(2.7,-2.9,-.55),(.0,-4.3,.0)];ZH=[.10,.26,.48,.64,.86,1.02,1.24,1.40];hm=[]
    for k in range(2):g=G();g.tube([(0,0,-.05),(0,0,.42)],.028,'wood','#9a6a38',8);g.box((0,0,.44),(.30,.13,.14),'shell','#aeb6c4',.02);hm.append(ob(g.mesh('ha'),T(.02,-.06,.12,.5,0,0,1.2),K[k]['armR' if k==0 else 'armL']))
    [funken(((-1.75,1.75)[q%2],HY-2.7,1.75),24,50+q,'#ffd27a',1.5,z,.4,4.,.03) for q,z in enumerate(ZH)];sterne((0,HY-1.5,3.6),D*.55,24,3,3.)
    def f(i,t):
        hstell(HA.r,i,0,HY,0,sum(.05*math.exp(-(t-z)*14)*math.cos((t-z)*40) for z in ZH if t>=z));v=t-D*.55;HA.dach(i,max(.01,1-math.exp(-max(0,v)*11)*math.cos(max(0,v)*18)) if v>0 else .01);HA.auf(i,0.)
        for k in range(3):
            z=[q for j,q in enumerate(ZH) if j%2==k] if k<2 else [];s_=max([math.exp(-((t-q)*13)**2) for q in z] or [0]);x,y,a=KP[k];kra(K[k],i,t,(x,HY+y,1+.05*s_) if k<2 else (x+1.6*math.sin(t*2.6),HY+y,1+.08*abs(math.sin(t*17))),a if k<2 else .4*math.cos(t*2.6),1.55,k,1.5-1.9*s_ if k<2 else 1.2+.3*math.sin(t*12),.10*s_)
    runde(f);fahrt(lambda u:(Vector((zw(1.4,-.7,u),HY-zw(9.6,8.9,u),zw(1.75,2.2,u)))+beben(u*n/FPS,ZH,.03,12),(0,HY,zw(3.0,3.3,u))),25)
if SHOT=='h6':   # am nächsten Morgen: Tür auf, Freude
    abend=lambda *a:tag(-2.30,.42,4.6);dorfplatz(keep=lambda x,y:-90<y<-40 and abs(x)<60 and abs(x)>4);HA=Haus(3)
    licht((-2.4,HY-7.,3.4),160,(1,.86,.66),.9);TA=WO('C3','steht')-.12;TH=WO('C3','hütte');b,tx=schild('@dein.name',FI,w=2.7,sz=.43);SM=T(1.62,HY-3.0,1,0,0,-.18,1.);ob(b,SM);ob(tx,SM@T(0,-.06,.72,math.pi/2));J=ich();K=[krabbe() for _ in range(2)];sterne((0,HY-3,3.4),TA+.05,60,5,4.2);sterne((0,HY-3,3.4),TH,60,9,4.6);g=G();g.tube([(-1.3,0,0),(1.3,0,0)],.05,'cloth','#ff2f7d',8);N2=[leut(3),leut(4)];[tafel(j,(ALT[3],ALT[2])[k],FI) for k,j in enumerate(N2)]
    def f(i,t):
        w=t-TH;hstell(HA.r,i,0,HY,huepf(t,TH,.35,.30)[0],huepf(t,TH,.35,.30)[1]);HA.dach(i,1.);HA.auf(i,2.0*sm(TA,TA+.13,t)+.2*math.exp(-max(0,t-TA-.13)*7)*math.sin(max(0,t-TA-.13)*22));a=sm(TA+.10,TA+.55,t);l=math.sin(math.pi*a)
        if t<TA+.06:key(J['root'],i,T(0,0,-60,s=.001))
        elif a<1:steh(J,i,t,(-.75*a,zw(HY-2.2,HY-4.5,a),1+.95*l+.1*(1-a)),-.05,(-.1,0,0),-.10*l,1.,0.,(-2.5*a,.3,0,-.4),(-2.5*a,.3,0,.4),(-.6*l,.9*l),(-.2*l,.5*l),boden=False)
        else:tanz(J,i,t,(-.75,HY-4.5,1),0.,(t-TA-.55)*2.5,1.,.28)
        mimik(J['F'],i,t,dict(lach=1.,auf=.7),1.,1.)
        for k,k_ in enumerate(K):kra(k_,i,t,((-2.6,2.9)[k],HY-(4.4,4.7)[k],1+.18*abs(math.sin(t*9+k))),(.45,-.45)[k],1.45,k,1.4+.5*math.sin(t*15+k))
        for k,j in enumerate(N2):x=(-4.3,4.5)[k];steh(j,i,t,(x,HY-3.4,1),(.35,-.35)[k],(-.05,.05*math.sin(t*5+k),0),0.,1.,.06*abs(math.sin(t*9+k)),*(((-.2,.3,0,.08),wink(t+k)) if k else ((-2.55,.55+.3*math.sin(t*11),0,-.2-.16*math.sin(t*11)),(-.2,.3,0,-.08))));mimik(j['F'],i,t,dict(lach=1.,auf=.4),1.,1.)
    runde(f);fahrt(lambda u:(Vector((zw(-.9,.4,u),HY-zw(10.,11.4,sm(0,.6,u)),zw(1.9,2.4,u)))+beben(u*n/FPS,[TA+.13,TH+.3],.08,8),(.1,HY,zw(3.4,3.5,u))),26)
if SHOT=='h7':   # Aufruf: FOLGEN! kracht in den Sand, Alarm geht wieder los, nächste Kokosnuss kommt
    dorfplatz(keep=lambda x,y:-76<y<-40 and abs(x)<60);Y0=HY-7.2;abendlicht(y=Y0,k=1.25);TF=WO('D1','folg');TE_=WO('D1','ein');P=kplatz();M_=[kokoshuette(1),kokoshuette(2),kokoshuette(3)];H=[ob(M_[k%3]) for k in range(len(P))];W='FOLGEN!';XB=[-2.72,-1.78,-.86,.0,.92,1.86,2.62];BU=[ob(text(c,FT,1.62,.20,9,'#ffffff',farb('#ef1430'),.03)) for c in W];[wolke((XB[k],Y0+.35,1.1),TF+.035*k-.02,6,3+k,'#c9a877',.18,.5,1.2) for k in range(7)];sterne((0,Y0,2.6),TF+.05,60,6,4.6);AL_=[licht((-4.2,Y0-2.4,3.2),0,(1,.03,.03),.7),licht((4.2,Y0-2.,3.2),0,(1,.03,.03),.7)]
    J=[ich(),leut(0),leut(1),leut(2),leut(4),leut(5)];X=[(0,1.5),(-1.7,1.7),(1.7,1.7),(-3.3,2.0),(3.3,2.0),(4.7,2.5)];NM=[None,NEU[0],NEU[1],NEU[2],NEU[3],NEU[4]];[tafel(j,NM[k] or 'dein.name',FI) for k,j in enumerate(J)]
    D=n/FPS;NU=nuss();N3=ob(NU);TZ=D+.02;g3=lambda t:Vector((-6.,HY+16,22+min(80,(TZ-.62-t)*300))) if t<TZ-.62 else Vector((-6.,HY+16,22)).lerp(Vector((-.1,HY-14.6,3.7)),max(0,min(1,(t-(TZ-.62))/.62))**1.5);ta=lambda i:i/FPS;[feuerball(lambda t,q=q:g3(t)+Vector(q),TZ,ta,n,FPS,False) for q in((-.3,1.6,2.8),(-.9,2.4,3.6))];L3=licht((0,0,0),0,(1,.45,.15),1.)
    def f(i,t):
        alarmlicht(i,t,AL_)
        for k,o in enumerate(H):a_,b_=huepf(t,.04+.05*k,.55,.32);c_,d_=huepf(t,TF+.10+.012*P[k][1],.5,.30);e_,g_=huepf(t,TE_+.01*P[k][1],.5,.30);hstell(o,i,P[k][0],HY+P[k][1],max(a_,c_,e_),b_ if t<TF else d_ if t<TE_ else g_)
        for k,o in enumerate(BU):
            w=t-(TF+.035*k-.03);u=w/.15+1;v=max(0,w);e=.20*math.exp(-v*8)*math.cos(v*26) if v>0 else -.10;j_=.16*abs(math.sin(max(0,t-TE_)*9-k*.5))*(t>TE_);key(o,i,T(XB[k],Y0-.2,1.66+j_+7*max(0,1-u*u),math.pi/2,0,(-1)**k*.05,(1+e,1-1.2*e,1+e)) if u>=0 else T(0,0,-60,s=.001))
        for k,j in enumerate(J):tanz(j,i,t,(X[k][0],Y0+X[k][1],1+.0),-.04*X[k][0],t*2.5+.13*k,1.,.26);mimik(j['F'],i,t,dict(lach=1.,auf=.65),1.,1.)
        p=g3(t);an=t>TZ-.62;key(N3,i,T(p.x,p.y,p.z,.35-1.2*(TZ-t),.4*(TZ-t),.2) if an else T(0,0,-60,s=.001));key(L3,i,Matrix.Translation(p+Vector((0,-3.2,1.2))));L3.data.energy=1600 if an else 0;L3.data.keyframe_insert('energy',frame=i)
    runde(f);fahrt(lambda u:(Vector((zw(.7,-.1,u),HY-zw(17.6,18.2,u),zw(3.4,3.0,u)))+beben(u*n/FPS,[TF+.035*k for k in range(0,7,2)],.16,7),(0,HY+1.5,zw(4.0,4.3,u))),26)
