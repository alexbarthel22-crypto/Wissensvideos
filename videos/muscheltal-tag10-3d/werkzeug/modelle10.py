"""Neue Modelle für Tag 10: Wunsch-Laternen, Laternen-Bogen, Hängen am Seil, Muschel-Feuerwerk, Glückskeks"""
ART.update({'emma_nagel10':'spitz','priv.greto.2':'koko','just.elina57':'rund','ju1e_smt':'spitz','mimposible':'spitz','seyit.koyuncu7':'koko','ann4.lg':'spitz','elikk.xxn':'spitz','emma_lou117':'spitz','m_hmb1307':'koko'})
LF=['#ff9a1f','#ff4f3a','#ff4f9a','#ffc21f','#8a5cff','#2fb4ff'];PI_=math.pi
def papier():
    def f(m,n,b,o,P):
        c=n.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];w=n.n('ShaderNodeSeparateColor',i={0:n.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0];n.set(b,'Base Color',c);n.set(b,'Roughness',.8);n.set(b,'Emission Color',c);n.set(b,'Emission Strength',n.math('MULTIPLY',w,.78))
    return eigen('papier10',f)
_lt={}
def _latm(c,fein=True):
    k=(c,fein)
    if k in _lt:return _lt[k]
    PR=[(.60,-1.18),(.70,-.95),(.84,-.60),(.96,-.20),(1.04,.20),(1.05,.55),(.98,.88),(.78,1.14),(.45,1.32),(.02,1.40)];m=64 if fein else 28;g=G();vs=[];co=[];F=[];K=[C('#ffe9a0'),C('#ffc860'),C(c),C(c)]
    if fein:PR=[tuple(.5*(2*b[k]+(c_[k]-a[k])*t+(2*a[k]-5*b[k]+4*c_[k]-d[k])*t*t+(3*b[k]-a[k]-3*c_[k]+d[k])*t**3) for k in(0,1)) for a,b,c_,d in((PR[max(0,i-1)],PR[i],PR[i+1],PR[min(len(PR)-1,i+2)]) for i in range(len(PR)-1)) for t in(0,.25,.5,.75)]+[PR[-1]]
    n_=len(PR)
    for q,(r,z) in enumerate(PR):
        u=q/(n_-1)*3;a=min(2,int(u));w=u-a
        for j in range(m):t=j/m*math.tau;k_=1-.045*(math.cos(t*8)>.86);R_=r*(1-.025*math.cos(t*8));vs.append((R_*math.cos(t),R_*math.sin(t),z));x=lerp(K[a],K[a+1],w);co.append(tuple(min(1,e*k_*(1 if u<2.7 else .90)) for e in x))
    for q in range(n_-1):
        for j in range(m):i=(j+1)%m;F.append((q*m+j,q*m+i,(q+1)*m+i,(q+1)*m+j))
    g.add(vs,F,'cloth',co);A=nurmat(g.mesh('papier'),papier());s=40 if fein else 18;g=G();g.tube([(.61*math.cos(a),.61*math.sin(a),-1.19) for a in(k/s*math.tau for k in range(s))],.045,'wood','#8a4a1c',10 if fein else 6,closed=True);[g.tube([(.6*math.cos(a),.6*math.sin(a),-1.19),(0,0,-1.19)],.02,'wood','#8a4a1c',6) for a in(0,math.pi/2,math.pi,-math.pi/2)];B=g.mesh('ring')
    g=G();g.ell((0,0,-1.0),(.17,.17,.26),'glow','#fff',16);_lt[k]=(A,B,nurmat(g.mesh('flamme'),neon('#ffe08a',9.)));return _lt[k]
def laterne(c,M=None,par=None,fein=True):
    e=_e(M,par);A,B,F=_latm(c,fein);p=ob(A,None,e);p.color=(1,1,1,1);ob(B,None,e);f=ob(F,None,e);e['p']=1;LATP[e.name]=(p,f);return e
LATP={}
def schwarm(P,v=.35,seed=3):   # P=[(x,y,z,s,farbe)]: schweben langsam hoch und schaukeln
    rr=random.Random(seed)
    for x,y,z,s,k in P:
        e=laterne(LF[k%6],None,None,s>.9 and y>-190 or abs(y)<150 and s>.5);p=rr.random()*6;w=rr.uniform(.7,1.3)*v
        for i in range(-1,n+1,1 if n<30 else 2):t=i/FPS;key(e,i,T(x+.25*math.sin(t*.8+p),y,z+w*t,.07*math.sin(t*1.1+p),.09*math.sin(t*.9+p*2),0,s))
FY=-125.4   # Strandmitte Laternenfest, Blick der Kamera nach -Y
def bogen(party=False):
    YB=FY-2.0;B=_e(T(0,YB,hoehe(0,YB)-.05,0,0,PI_));g=G();holz=lambda P,r0,c:g.tube(P,r0,'wood',c,18);qb=lambda a,b,c,n=14:[tuple((1-u)**2*a[k]+2*u*(1-u)*b[k]+u*u*c[k] for k in range(3)) for u in(i/n for i in range(n+1))]
    for s in(-1,1):
        holz(qb((s*2.35,0,-.3),(s*2.62,.05,2.),(s*2.28,0,4.15)),[.20-.05*k/14 for k in range(15)],'#a9794a')
        for z in(3.72,3.82,3.92):g.tube([(s*2.31+.21*math.cos(a),.21*math.sin(a),z+.03*math.cos(a)) for a in(k/20*math.tau for k in range(20))],.035,'cloth','#e9d3a0',8,closed=True)
        for k in range(9):a=k/9*math.tau;g.ell((s*2.4+.38*math.cos(a),.34*math.sin(a),.06),(.14,.12,.10),'shell' if k%3==0 else 'stone',['#ff9fb0','#cfc6b6','#e5ddcd','#ffd0a0'][k%4],14)
    top=lambda x:3.86+.62*(1-(x/2.95)**2);holz([(x/10,.0,top(x/10)) for x in range(-29,30,2)],[.17]*30,'#b58650');ob(g.mesh('bogen'),None,B);g=G()
    for k in range(27):x=-2.6+k*.2;g.ell((x,-.2,top(x)-.20-.10*abs(math.sin(k*.78))),(.045,.045,.055),'glow','#fff',12)
    ob(nurmat(g.mesh('kette'),neon('#ffd98a',5.)),None,B);g=G()
    for x,l,k,i in((-1.82,.62,.36,0),(1.82,.62,.36,2)):g.tube([(x,0,top(x)),(x,0,top(x)-l)],.014,'wood','#5a3a1c',6);laterne(LF[i],T(x,0,top(x)-l-1.40*k,0,0,0,k),B)
    for x in(-1.0,1.0):g.tube([(x,0,top(x)),(x,0,4.05)],.018,'wood','#5a3a1c',6)
    g.box((0,0,3.47),(2.62,.14,1.20),'gold','#ffc64a',.10);g.box((0,-.03,3.47),(2.48,.14,1.06),'shell','#1b2466',.09);ob(g.mesh('schild'),None,B)
    for s_,z in(('WUNSCH-',3.71),('LATERNEN',3.25)):ob(nurmat(text(s_,FT,.46,.018,2.25,'#ffe9a8',None,.003),neon('#ffe9a8',1.2)),T(0,-.125,z,PI_/2),B)
    return B
def laternenhimmel(seed=11,m=34,nah=True):
    rr=random.Random(seed);P=[(-3.9,-131,5.6,.62,2),(3.9,-131.5,6.3,.62,4),(-4.6,-134,3.5,.55,0),(4.9,-134.5,3.9,.55,5),(-3.4,-136,8.1,.66,5),(2.9,-137,8.6,.66,1),(-6.3,-139,6.0,.75,4),(6.6,-140,7.2,.75,2),(-.6,-141,9.6,.75,3)] if nah else []
    for q in range(m):d=rr.uniform(18,75);x=rr.uniform(-1,1)*(d+13)*.36;P.append((x,-131-d,2.6+(d+13)*rr.uniform(.0,.55),rr.uniform(.65,.95),q%6))
    return P
def fest(m=34,licht_=True,bogen_=True,nah=True):
    lib.NIGHT[0]=1.;himmel(hx('#060a38'),hx('#1b2f94'),hx('#c25aa8'),.5,-2.5,(.70,.78,1.),.6,stren=.60,glow=(.5,.35,.7),cl=(.55,.38,.70),cl2=(.10,.12,.34),clouds=.60,stars=3.4,ge=.0);insel(paths=False);meer(.7,wave=.6);bogen_ and bogen();schwarm(laternenhimmel(m=m,nah=nah))
    for x,y in((-4.6,-134),(4.9,-134.5),(0,-137),(-8,-142),(8,-142)):licht((x,y,1.5),240,(1.,.62,.26),.5)
    PA=[palm(8,k) for k in(1,2)]
    for k,(x,y,r,s) in enumerate(((-5.3,-128.2,.16,.60),(5.4,-128.6,-.16,.58))):ob(PA[k],T(x,y,hoehe(x,y)-.1,0,r,k*2.3,s))
    for q,(x,yy) in enumerate(((-2.6,FY+1.2),(2.5,FY+1.4),(-1.9,FY+2.6),(1.9,FY+2.9))):ob(strandkram()[q%5],T(x,yy,hoehe(x,yy),0,0,q*1.7,1.3))
    if licht_:licht((-2.6,FY+6.6,4.),330,(.80,.82,1.),1.2);licht((2.8,FY+6.,3.4),340,(1.,.80,.56),1.);licht((0,FY-1.1,4.9),170,(1.,.74,.42),.6);licht((0,FY-4.5,4.),160,(.9,.6,.9),.8)
# ---------- hoch über der Insel ----------
LUFT=Vector((0,-178.,40.))
def luft(m=40,dorf_=True):
    """Nachthimmel, unten die leuchtende Insel; Figuren bei LUFT, Kamera schaut nach +Y"""
    nacht(.70);insel();meer(.40);platz();laternen()
    if dorf_:
        dorf();g=G();rr=random.Random(3)
        for q in range(520):
            x,y=rr.uniform(-115,115),rr.uniform(-118,118);r=math.hypot(x,y)
            if 46<r<112:g.ell((x,y,3.2),(.34,.34,.34),'glow','#fff',6)
        ob(nurmat(g.mesh('fenster'),neon('#ffb84a',7.)))
    rr=random.Random(5);P=[]
    for q in range(m):
        d=rr.uniform(9,70);x=rr.choice((-1,1))*(1.8+rr.random()*.55*d);P.append((x,LUFT.y+d,LUFT.z+rr.uniform(-.34,.42)*d-1,rr.uniform(.6,1.1),q%6))
    schwarm(P,.5)
def zugseil(g,P,r=.026):   # gedrehtes Seil
    P=[Vector(p) for p in P];L=0;Q=[]
    for a,b in zip(P,P[1:]):
        m=max(2,int((b-a).length/.05))
        for k in range(m):Q.append(a.lerp(b,k/m))
    Q.append(P[-1])
    for s in range(3):g.tube([p+Vector((r*.62*math.cos(q*.55+s*2.09),r*.62*math.sin(q*.55+s*2.09),0)) for q,p in enumerate(Q)],r*.62,'cloth',('#e2bd7c','#d2a866','#c99b58')[s],6)
GRZ=1.80;GRX=.34   # Griffhöhe über den Hinterpfoten, seitlicher Abstand
def haengcap(J,i,t,M,k=1.08,kopf=(0,0,0),strampel=1.,arme=(GRZ,GRZ),s=1.,vorn=-.34,**w):
    """Cappy hängt aufrecht mit den Vorderpfoten an zwei Seilen; M = Standfläche der Hinterpfoten in der Welt"""
    a=strampel;ph=t*11;cap(J,i,t,(0,0,0),0,1.,kopf=(k*.92+kopf[0],kopf[1],kopf[2]),**w);W=T(rx=-k)@T(0,-.62,0);key(J['root'],i,M@T(s=s)@W);I=W.inverted();I3=I.to_3x3()
    for q,sx in((0,-1),(1,1)):bein(J,i,q,I@Vector((sx*GRX,vorn,arme[q])),I3@Vector((0,-1,.25)))
    for q,sx in((2,-1),(3,1)):
        f=ph+(0 if q==2 else PI_);bein(J,i,q,I@Vector((sx*.20,-.10-.26*a*math.sin(f),.015+.10*a*(1+math.cos(f)))),I3@Vector((0,-1,-.35*a*math.sin(f))))
def grosslaterne(col='#ff9a1f',s=1.12,seil=1.2,kette_=0.,zettel=False):
    """große Laterne; Ursprung = Standfläche von Cappy darunter; zwei Seile zu den Pfoten, optional langes Seil nach unten"""
    e=_e();z0=GRZ+seil+1.19*s;l=laterne(col,T(0,-.05,z0,0,0,0,s),e);g=G();zr=z0-1.19*s
    for sx in(-1,1):zugseil(g,[(sx*.58*s,-.05,zr),(sx*GRX,-.34,GRZ+.10),(sx*GRX,-.35,GRZ-.10),(sx*(GRX+.03),-.34,GRZ-.42)],.030);g.ell((sx*GRX,-.35,GRZ-.10),(.052,.052,.045),'cloth','#d2a866',12);g.tube([(sx*.58*s,-.05,zr-.05),(sx*.58*s,-.05,zr+.05)],.05,'cloth','#d2a866',8)
    if kette_:zugseil(g,[(0,.56*s,zr),(0,.98,GRZ+.1),(0,1.0,.5),(0,.45,-.35),(0,.05,-.95),(0,0,-1.3),(0,0,-kette_)],.036);g.ell((0,0,-kette_),(.07,.07,.09),'cloth','#d2a866',12)
    ob(g.mesh('seile'),None,e);return e,l,zr
def haeng(J,i,t,G_,s,ph=0.,zappel=1.,an=1.,aus=.0,hoch=0.):
    """Person hängt mit der inneren Hand am Seil (Griffpunkt G_ im Raum des Elternteils); s=-1 links, +1 rechts"""
    nm='R' if s<0 else 'L';o='L' if s<0 else 'R';sg=1 if nm=='R' else -1;gr=J['gr'];key(J['body'],i,T());glied(J,i,'arm'+nm,-2.75,.12,0.,sg*-.52*-1);w=t*7+ph
    glied(J,i,'arm'+o,-2.2-.5*math.sin(w*.8),.4+.3*math.sin(w),0,-sg*-.5);[glied(J,i,'leg'+q,-.35+.55*zappel*math.sin(w+z),.55+.45*zappel*math.cos(w+z)) for q,z in(('L',0),('R',PI_))];key(J['head'],i,T(0,0,1.2,-.10+.07*math.sin(w*.4),.10*math.sin(w*.35+ph)-sg*.10,sg*.12+.12*math.sin(w*.3)))
    if 'hoff' not in J:
        pa=J['root'].parent;J['root'].parent=None;key(J['root'],i,T(s=gr));sc.frame_set(i);J['hoff']=hand(J,nm).copy();J['root'].parent=pa;print('HAND',J['name'],[round(x,2) for x in J['hoff']])
    key(J['root'],i,Matrix.Translation(Vector(G_)+Vector((0,-.05,hoch)))@T(0,0,0,.10*zappel*math.sin(w*.5),s*-(.13+.10*zappel*math.sin(w*.45+1)+aus),0)@Matrix.Translation(-J['hoff'])@T(s=gr*an))
# ---------- Muschel-Feuerwerk ----------
def muschelrakete(P,t0,R,c1='#ff4fa0',c2='#fff2b8',d=2.0,ry=0.):
    """Rakete steigt auf und zerplatzt zu einer leuchtenden Muschel; ein Netz je Bild"""
    o=ob(bpy.data.meshes.new('mr'));P=Vector(P);S=[]
    for k in range(11):
        a=math.radians(-80+16*k);L=1.-.22*abs(math.sin(a))**2
        for q in range(9):u=.14+.86*q/8;S.append((L*u*math.sin(a),L*u*math.cos(a),u,0 if q<8 else 1))
    for k in range(41):a=math.radians(-80+4*k);L=1.09-.22*abs(math.sin(a))**2+.05*abs(math.cos(math.radians(-80+4*k+80)*11.25/2));S.append((L*math.sin(a),L*math.cos(a),1.,2))
    for sx in(-1,1):S+=[(sx*(.08+.05*q),-.03-.022*q,.2,2) for q in range(4)]
    rr=random.Random(int(R*100+P.x*7));Z=[rr.random() for _ in S]
    def h(f):
        t=f/FPS-t0;g=G();g2=G()
        if -.55<t<0:
            for q in range(9):u=t/.55-.035*q;g.ell((P.x+.05*math.sin(q*3+f),P.y,P.z+R*1.6*(u if u<0 else 0)*2.2),(.05*R*(1-q/10),)*3,'glow','#fff',6)
        if 0<=t<d:
            k=1-math.exp(-7*t);v=max(0,1-(t/d)**2.2);
            for (x,z,u,w),y in zip(S,Z):
                fl=1. if t<.7*d*(.6+.6*y) else (.35+.65*(int(f*.9+y*9)%2));r_=(.021+.016*(w==1)+.006*(w==2))*R*v*fl;x2,z2=x*k*R*(1+.05*t),(z-.42)*k*R*(1+.05*t)-.10*R*t*t
                if r_>.002:(g if w!=2 else g2).ell((P.x+x2*math.cos(ry),P.y+x2*math.sin(ry),P.z+z2),(r_,)*3,'glow','#fff',7)
        for G_ in(g,g2):G_.ell((0,0,-90),.01,'glow','#fff',4)
        old=o.data;a=nurmat(g.mesh('mr'),neon(c2,9.));o.data=a;bpy.data.meshes.remove(old);old=o2.data;o2.data=nurmat(g2.mesh('mr2'),neon(c1,11.));bpy.data.meshes.remove(old)
    o2=ob(bpy.data.meshes.new('mr2'));HOOK.append(h)
    l=licht((P.x,P.y-R*.6 if P.y>0 else P.y,P.z),0,C(c1),R*.5)
    for i in range(-1,n+1):t=i/FPS-t0;l.data.energy=0 if t<0 else 900*R*R*max(0,1-t/d)**1.5*(1+1.5*math.exp(-t*9));l.data.keyframe_insert('energy',frame=i)
    return o
# ---------- Glückskeks ----------
def keksmat():
    def f(m,n,b,o,P):
        q=n.noise(P,2.2,5);z=n.noise(P,26.,4);c=n.mix(n.ss(q,.30,.70),hx('#e2a23f'),hx('#b8661c'));c=n.mix(n.math('MULTIPLY',n.ss(z,.58,.72),.5),c,hx('#8a4a18'));n.set(b,'Base Color',c);n.set(b,'Roughness',.36);n.set(b,'Normal',n.bump(z,.35,.02));b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.10,.05,.02)
    return eigen('keks10',f)
def glueckskeks(R0=.40):
    """gefalteter Glückskeks aus zwei hohlen Hälften (Bruch in der Mitte), Knick unten; liefert (links, rechts)"""
    H=[]
    for s in(-1,1):
        m=40;nu=26;vs=[];F=[];rg=random.Random(8);Zk=[.035*math.sin(j*1.9)+.02*math.sin(j*4.3) for j in range(m)]
        for i in range(nu+1):
            u=i/nu;th=.02+1.62*u;e=max(0,1-u**2.2)**.62;kn=math.exp(-(u/.24)**2);tie=.47*e*(1-.52*kn)+.006;ho=.44*e*(1-.16*kn)+.006
            for j in range(m):
                a=j/m*math.tau;th2=th+(Zk[j]*max(0,1-u*6));ca=math.cos(a);r=R0+.22*u+ho*ca*(1.25 if ca>0 else .62);y=tie*math.sin(a)*(1-.80*max(0,ca)**1.3)+(.035*e if math.sin(a)<0 else -.035*e)*max(0,ca)**6;vs.append((s*r*math.sin(th2),y,r*math.cos(th2)))
        for i in range(nu):
            for j in range(m):k=(j+1)%m;q=(i*m+j,i*m+k,(i+1)*m+k,(i+1)*m+j);F.append(q if s<0 else q[::-1])
        F.append(tuple(nu*m+j for j in range(m)))
        me=bpy.data.meshes.new('keks');me.from_pydata(vs,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));me.materials.append(keksmat());e=_e();o=ob(me,None,e);d=o.modifiers.new('d','SOLIDIFY');d.thickness=.045;d.offset=-1;o.modifiers.new('g','SUBSURF').render_levels=1;H.append(e)
    return H
def spruch(tx='Dein Glück für 2027!',w=1.75,h=.24):
    e=_e();g=G();N_=24;vs=[];F=[]
    for q in range(N_+1):x=-w/2+w*q/N_;y=.035*math.sin(q*.5);vs+=[(x,y,-h/2),(x,y,h/2)]
    g.add(vs,[(2*q,2*q+2,2*q+3,2*q+1) for q in range(N_)],'cloth','#fffdf4');ob(g.mesh('papierstreifen'),None,e);ob(text(tx,FT,.135,.002,w-.16,'#c3135f'),T(0,-.055,0,PI_/2),e);return e
def zettel(Z_,w=1.5,h=1.0,titel=None):
    """Wunschzettel, leicht gewölbt, mit Schrift; Mitte oben im Ursprung"""
    e=_e();g=G();N_=14;vs=[];F=[]
    for i in range(N_+1):
        for j in range(2):x=(-.5+j)*w;z=-h*i/N_;vs.append((x,.05*math.sin(i/N_*PI_),z))
    g.add(vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N_)],'cloth','#fff6dc');ob(g.mesh('zettel'),None,e);g=G()
    P=[(-w/2,0,0),(w/2,0,0),(w/2,.0,-h),(-w/2,0,-h)];[g.tube([P[q],P[(q+1)%4]],.014,'gold','#ffc64a',6) for q in(0,2)];ob(g.mesh('zr'),None,e);y=-.055
    if titel:ob(text(titel,FT,h*.13,.002,w*.8,'#8a5cff'),T(0,y+.03,-h*.16,PI_/2),e)
    O=[]
    for q,s in enumerate(Z_):O.append(ob(text(s,FT,h*(.21 if len(Z_)>2 else .25),.003,w*.88,'#c3135f'),T(0,y,-h*(.38+q*(.26 if len(Z_)<3 else .25) if len(Z_)>1 else .55),PI_/2),e))
    return e,O
def partyhut(par,M=None,seed=0):
    H=_e(M or T(.02,.03,.27,-.12,.10),par);g=G();m=40;vs=[];co=[];F=[];FA=[C('#ff3f8f'),C('#ffd23f'),C('#3fc8ff'),C('#8a5cff')]
    for q in range(25):
        u=q/24
        for j in range(m):a=j/m*math.tau;r_=.185*(1-u)+.004;vs.append((r_*math.cos(a),r_*math.sin(a),.46*u));co.append(FA[(int((u*5+j/m*2)%2*2)+seed)%4])
    for q in range(24):
        for j in range(m):i=(j+1)%m;F.append((q*m+j,q*m+i,(q+1)*m+i,(q+1)*m+j))
    g.add(vs,F,'shell',co);g.tube([(.187*math.cos(a),.187*math.sin(a),.005) for a in(k/40*math.tau for k in range(40))],.018,'gold','#ffd77a',8,closed=True);r2=random.Random(3)
    for q in range(60):u=r2.uniform(-1,1);a=r2.random()*math.tau;c=math.sqrt(1-u*u);g.tube([(0,0,.47),(.085*c*math.cos(a),.085*c*math.sin(a),.47+.085*u)],[.012,.006],'cloth','#fff2a8',5)
    ob(g.mesh('hut'),None,H);return H
