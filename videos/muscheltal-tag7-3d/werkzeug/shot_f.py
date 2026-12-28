exec(open(HIER+'/vorspann7.py').read())
ZP=1.36;X0=rad(0)*.94;L=30;XE=X0+L
if SHOT=='f1':    # Angel Fieber: alle ziehen gleichzeitig, die Fische fliegen im Bogen in einen riesigen Korb
    himmel(hx('#2b6fc4'),hx('#8cc4ea'),hx('#ffb877'),.34,-2.55,(1.,.74,.46),4.6,stren=.95,glow=(1.,.7,.42),cl=(1.25,1.02,.92),cl2=(.62,.55,.72),clouds=.5);insel(paths=False);meer();dorf(keep=lambda x,y:x>40 and abs(y)<46);strand((-.5,.5),14,4,lambda x,y:abs(y)<4);ob(pier(L,3.4),T(X0,0,0));CX=XE-6.2;TA=WO('A1','alle');TJ=WO('A1','jeder');TZ=WO('A1','zählt')
    NM=['wilma.bchmn','_bxsti7','minuscha99','miolone','e.l0780','luana.mus1c'];XX=[CX-4.7,CX-3.3,CX-1.9,CX+1.9,CX+3.2,CX+4.5];L_=[figur(q+1,NM[q],q in(1,4)) for q in range(6)];RU=[_e() for _ in L_];[angel(e,2.3) for e in RU];SP=[_e(T(0,-2.3,.92),e) for e in RU];X=schatten()
    g=G();n_=26   # Weidenkorb
    for z in range(9):r0=.98+.028*z;g.tube([((r0+.022*(-1)**(k+z))*math.cos(k/n_*math.tau),(r0+.022*(-1)**(k+z))*math.sin(k/n_*math.tau),.06+.115*z) for k in range(n_)],.062,'straw',V('#c98f4a',.12),8,closed=True)
    g.tube([(1.22*math.cos(a),1.22*math.sin(a),1.08) for a in(k/40*math.tau for k in range(40))],.085,'wood','#8a5a2c',10,closed=True);g.lathe([(.001,.03),(.98,.03)],'wood','#7a4c26',30);ob(g.mesh('korb'),T(CX,.15,ZP));g=G();rr=random.Random(3);FA=[('#ff7a2f','#ffe08a'),('#33b8ff','#e2f7ff'),('#ff5d9a','#ffd9e8'),('#7ad04f','#f0ffd0'),('#b06bff','#efe0ff'),('#ffc22e','#fff3c0')];ME=[fisch(*c) for c in FA]
    HF=_e(T(CX,.15,ZP));HA=[]
    for q in range(46):a=rr.random()*6.28;r=.42*math.sqrt(rr.random());HA.append(ob(ME[q%6],T(r*math.cos(a),r*math.sin(a),.50*(1-2*r*r)+rr.uniform(-.10,.14),rr.uniform(-.7,.7),rr.uniform(-.6,.6),rr.random()*6.28,rr.uniform(.75,.95)),HF))
    Z0=[];FI2=[]
    for q in range(6):
        for k in range(4):FI2.append((ob(ME[(q+k)%6]),q,TA-.30+.78*k+.10*((q*5)%6),rr.uniform(-.4,.4),1.5 if k<3 else 1.7))
    def f(i,t):
        key(HF,i,T(CX,.15,ZP+.10+.72*S_(TA,TZ,t)))
        for q,J in enumerate(L_):
            z=0
            for _,q2,t0,_,_ in FI2:
                if q2==q:z=max(z,S_(t0-.22,t0+.05,t)*(1-S_(t0+.12,t0+.5,t)))
            s=-1 if q<3 else 1;steh(J,i,t,(XX[q],-1.05,ZP),.0,(.10-.35*z,0,-s*.45*z+.12*math.sin(t*1.7+q)),-.18*z,L=(-1.0-.75*z,.75,0,.30),R_=(-1.0-.75*z,.75,0,-.30));mund(J,i,t,trocken=False,lach=1.,ruf=.7*z,off=1.05);key(RU[q],i,T(XX[q],-1.42,ZP+.94+.22*z,-.05-.75*z+.05*math.sin(t*3+q),0,0))
        for o,q,t0,dy,s in FI2:
            u=(t-t0)/.78
            if u<0 or u>1.02:key(o,i,T(0,0,-60,s=.001));continue
            A=Vector((XX[q],-4.4,.0));B=Vector((CX+dy,.15+dy*.5,ZP+1.15));p=A.lerp(B,u)+Vector((0,0,4*2.35*u*(1-u)));key(o,i,T(p.x,p.y,p.z,0,2.*u+q,math.pi/2+9*u,s))
        a=t;steh(X,i,t,(CX+.5,1.25,ZP-.0),0,(.35,0,.3*math.sin(t*4)),.35*S_(TJ-.4,TJ,t),L=(-1.7,.5,0,.15),R_=(-1.7,.5,0,-.15));mund(X,i,t)
    runde(f)
    for q in range(6):schnur(lambda q=q:SP[q].matrix_world.translation.copy(),lambda q=q:Vector((XX[q],-4.5,.02)))
    [tropfen((XX[q],-4.4,.05),t0,9,2.3,int(t0*50),.022,(0,-.1,1.4)) for o,q,t0,_,_ in FI2[::2]]
    def k(u):t=u*(n-1)/FPS;a=S_(0,TA,t);z=S_(TJ-.3,TZ+.2,t);return (CX+9.4-1.6*a-1.6*z,-5.6+.3*a+1.9*z,2.0+.6*a+1.5*z),(CX+1.9-1.2*a-.5*z,-.9+.7*z,2.15+.1*z)
    fahrt(k,29)
if SHOT=='f2':    # Der kosmische Fang: leuchtender Galaxie-Fisch springt in Zeitlupe über Cappys Boot
    lib.NIGHT[0]=1.;himmel(hx('#020518'),hx('#0b1a52'),hx('#3a2a86'),.5,-2.5,(.55,.70,1.),1.5,stren=.85,glow=(.3,.4,.9),cl=(.40,.35,.80),cl2=(.05,.07,.22),clouds=.60,stars=6.5,ge=.0);insel(paths=False);meer(.55);dorf(keep=lambda x,y:x>40 and abs(y)<46);BX_=X0+34;BY=0.
    B=_e();bm_=__import__('bmesh').new();me_=boat();bm_.from_mesh(me_);__import__('bmesh').ops.delete(bm_,geom=[v for v in bm_.verts if v.co.z>1.52],context='VERTS');bm_.to_mesh(me_);ob(me_,None,B);J=cappy(dicht=1.);J['root'].parent=B;H_=figur(5,'l4n4.2202');H_['root'].parent=B;H2=figur(0,'nele.west0');H2['root'].parent=B;E=edelfisch('kosmos');TK=WO('A2','kosm');TX=WO('A2','extrem');GL=[licht((0,0,-50),0,(.55,.45,1.),.5) for _ in range(2)];g=G();g.ell((0,0,0),(.05,.05,.05),'glow','#fff',8);PM=[nurmat(g.mesh('p%d'%q),neon(c,7.)) for q,c in enumerate(('#a88bff','#6fe0ff','#ff8af0','#ffffff'))];PA=[ob(PM[q%4]) for q in range(90)];rr=random.Random(5);PR=[(rr.random(),rr.gauss(0,.35),rr.gauss(0,.35),rr.uniform(.4,1.3),rr.random()*6) for _ in PA];TE=n/FPS;T0=TK-.55;D=TE-T0+.10
    def bahn(t):   # Zeitlupen-Bogen von links nach rechts vor dem Boot
        u=(t-T0)/D;x=-3.3+6.3*u;z=-1.6+4*5.0*u*(1-u);return Vector((BX_-3.4+.4*u,BY+x,z))
    def f(i,t):
        key(B,i,T(BX_,BY,-.02+.05*math.sin(t*1.7),.03*math.sin(t*1.4),.025*math.sin(t*1.9),-math.pi/2));p=bahn(t);v=bahn(t+.04)-bahn(t-.04);an_=math.atan2(v.z,v.y);lo=T0<t
        M=Matrix.Translation(p)@Matrix.Rotation(an_,4,'X')@T(rz=math.pi)@T(ry=.25*math.sin(t*2),s=.95);edel(E,i,t,M if t>T0-.3 else T(0,0,-60),5.5,.45)
        for q,l in enumerate(GL):key(l,i,T(p.x+(-1.1 if q else 1.0),p.y,p.z+.2));l.data.energy=120*max(0,min(1,(p.z+.6)*1.5));l.data.keyframe_insert('energy',frame=i)
        b=S_(T0,T0+.8,t);w=max(-.9,min(.9,-(p.y-BY)*.28))
        cap(J,i,t,(-1.7,0,.88),-math.pi*.0-w*.5,maul=.75*b,kopf=(-.30*b+.05,0,w*.9),braue=1.*b,lid=0,blick=(w,.6*b),ohr=.6);blatt(J,i,t,.2)
        for q,Z in enumerate((H_,H2)):steh(Z,i,t,(.9+1.15*q,.0,.88),-w*.6+.1,(-.30*b,0,w*.6),L=(-.5-1.5*b,1.2,0,-.2),R_=(-.5-1.5*b,1.2,0,.2));mund(Z,i,t,lach=0,oh=.95*b+.1,off=1.15,br=.02)
        for q,(o,(u,dy,dz,s,ph)) in enumerate(zip(PA,PR)):
            tb=T0+.15+u*D;w_=t-tb
            if w_<0 or w_>1.5:key(o,i,T(0,0,-60,s=.001));continue
            c=bahn(tb);key(o,i,T(c.x+dy*(1+w_),c.y+dz*(1+w_)-.25*w_,c.z+dy-.35*w_+.1*math.sin(t*5+ph),s=max(.001,s*(1-w_/1.5)*(.7+.3*math.sin(t*14+ph)))))
    runde(f);tropfen((bahn(T0+.35).x,bahn(T0+.35).y,.1),T0+.30,60,3.,3,.028,(0,.2,1.5))
    fahrt(lambda u:((BX_-9.3+.5*u,BY-.5+1.2*u,1.35+.35*u),(BX_-1.2,BY+.05,2.25+.45*math.sin(math.pi*u))),29)
