if SHOT=='f1':exec(open(HIER+'/shot_z.py').read())
else:   # f2: Landung im Konfettiberg
    exec(open(HIER+'/vorspann8.py').read());EXPO=.18;fest(40);Y=FY+1.7;GZ=hoehe(0,Y);TP=WO('F2','pünktlich')-.10;TI_=.10;rr=random.Random(4);FA=['#ff4d6d','#ffd23f','#4dd4ff','#6bff7a','#b98cff','#ff8c42','#ffffff'];hb=lambda x,y:1.55*max(0,1-(x/3.3)**2-(y/2.0)**2)**.62
    g=G()
    for q in range(5200):
        a=rr.random()*math.tau;r=math.sqrt(rr.random())*1.04;x,y=3.3*r*math.cos(a),2.*r*math.sin(a);z=hb(x,y)+rr.uniform(-.05,.05);m=Euler((rr.gauss(0,.7),rr.gauss(0,.7),rr.random()*6)).to_matrix();s=rr.uniform(.055,.095);u,v=m@Vector((s,0,0)),m@Vector((0,s*1.5,0));p=Vector((x,Y+y,GZ+z+.02));g.add([p-u-v,p+u-v,p+u+v,p-u+v],[(0,1,2,3)],'cloth',C(rr.choice(FA)),False)
    na=40
    for q in range(10):pass
    ob(g.mesh('berg'));g=G();vs=[];F=[]
    for q in range(16):
        for j in range(na):a=j/na*math.tau;r=q/15;x,y=3.3*r*math.cos(a),2.*r*math.sin(a);vs.append((x,Y+y,GZ+hb(x,y)-.05))
    for q in range(15):
        for j in range(na):k=(j+1)%na;F.append((q*na+j,(q+1)*na+j,(q+1)*na+k,q*na+k))
    g.add(vs,F,'cloth','#ff9a5c');ob(g.mesh('kern'))
    for q,(x,c) in enumerate(((-1.7,'#ffd23f'),(0,'#ff5fa8'),(1.6,'#4dd4ff'),(-.6,'#b98cff'),(.9,'#ffffff'))):HOOK.append(funken((x,Y+.3,GZ+1.1),110,20+q,c,2.6,TI_+.03*q,1.5,3.,.055))
    HOOK.append(konfetti((0,Y+1.,GZ),(7,5,6.5),160,3,1.3));J=cappy(dicht=1.5);partyhut(J['head']);O=[]
    for q,(nm,x,y) in enumerate((('emma_nagel10',-1.55,.35),('m_hmb1307',1.6,.35),('just.elina57',-.75,-.95),('ju1e_smt',.85,-.95),('ann4.lg',-2.35,-.75),('elikk.xxn',2.4,-.75))):Z=bewohner(nm);O.append((Z,x,y,TP-.16+.09*q))
    licht((-2.2,Y+4.6,GZ+3.4),260,(1.,.88,.74),1.);licht((2.2,Y+4.2,GZ+2.6),180,(.84,.88,1.),1.)
    def f(i,t):
        w=t-TP;u=0 if w<0 else 1-math.exp(-w*9)*math.cos(w*15);cap(J,i,t,(0,0,0),0,1.,maul=max(spr('F2',t),.35),kopf=(.80,.06*math.sin(t*5),.10*math.sin(t*4)),braue=.9,ohr=1.4,beine=(-1.9+.2*math.sin(t*9),-1.9-.2*math.sin(t*9),0,0));key(J['root'],i,T(0,Y+.55,GZ-1.6+2.30*u,0,0,PI_)@T(rx=-.95)@T(0,-.62,0))
        for Z,x,y,ta in O:
            w=t-ta;u=0 if w<0 else 1-math.exp(-w*9)*math.cos(w*14);steh(Z,i,t,(x,Y+y,GZ+hb(x,y)-2.6+1.95*u),PI_+.10*x,(-.05,.10*math.sin(t*6+x),0),0,Z['gr'],0,(-2.5-.2*math.sin(t*9+x),.3,0,-.5),(-2.5+.2*math.sin(t*9+x),.3,0,.5),boden=False);mund(Z,i,t,trocken=False,lach=1.,ruf=.6)
    runde(f);fahrt(lambda u:(lambda t:((.12*math.sin(t*55)*math.exp(-max(0,t-TI_)*5)*(t>TI_),Y+6.6-.5*u,GZ+2.1+.1*math.cos(t*49)*math.exp(-max(0,t-TI_)*5)*(t>TI_)),(0,Y,GZ+1.85)))(u*(n-1)/FPS),24)
