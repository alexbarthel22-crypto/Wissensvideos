exec(open(HIER+'/vorspann8.py').read())
# n1: Countdown vor dem Keks-Mond, n2: Mitternacht mit Feuerwerk, n3: der Keks bricht auf, der Zettel mit dem Code rollt herunter
EXPO=.30;nachtstrand(1.1);leuchtkeks(.45);KE=_e(None,WU);KS=glueckskeks();[k.__setattr__('parent',KE) for k in KS]
if SHOT in('n1','n2'):
    SO_,LE=sofaleute(True);J=cappy11(dicht=1.3,hut_=True);GU=guenther();GU['root'].parent=WU;licht3((-3.4,-6.4,5.2),560,(1.,.84,.64),1.2);licht3((3.8,-5.2,4.6),340,(.80,.82,1.),1.2);KM=Vector((0,30,22.3));HA=halo((KM.x,KM.y+3,KM.z),12,1.0);licht3((0,20,21),6000,(1.,.74,.40),3.);ZA=[]
    if SHOT=='n1':
        for q,(z,c) in enumerate((('3','#ff3f8f'),('2','#ffc21f'),('1','#2fd0ff'))):
            t0=WO('N3',('drei','zwei','eins')[q])-.05;me=text(z,FT,2.6,.32,99,'#fff',None,.05);x=[v.co.x for v in me.vertices];ZA.append((ob(nurmat(me,neon(c,.85)),None,WU),t0,(max(x)+min(x))/2));HOOK.append(funken(L3(0,1.0,6.0),90,q+3,c,3.4,t0,.9,1.,.07))
    else:
        for x,z,t0,r_,c1,c2 in((-5.5,22,.02,4.2,'#ff4fa0','#fff2b8'),(6.0,24,.12,4.2,'#3fc0ff','#e8fbff'),(0,30,.34,4.6,'#ffc21f','#fff2b8'),(-6.4,29,.75,4.,'#b06aff','#ffe8ff'),(6.3,17,.90,4.,'#4fe08a','#f4ffe0'),(-5.8,16,1.25,3.6,'#ff7a3f','#fff2b8')):muschelrakete(L3(x,34,z),t0,r_,c1,c2,1.9)
        me=text('2027',FT,2.5,.26,99,'#fff',None,.05);x=[v.co.x for v in me.vertices];ZA.append((ob(nurmat(me,neon('#ffb21f',.95)),None,WU),.04,(max(x)+min(x))/2));HOOK.append(konfetti(L3(0,1.,0),(8,6.,8.),200,3,.9));HOOK.append(funken(L3(0,1.0,6.0),170,9,'#ffe28a',5.,.04,1.6,1.,.075))
    def f(i,t):
        for q,(o,t0,mx) in enumerate(ZA):
            w=t-t0;en=(ZA[q+1][1] if q+1<len(ZA) else 99);v=0 if w<0 or t>=en else (1-math.exp(-w*16)*math.cos(w*17));key(o,i,T(-mx*v,1.0,(4.75 if SHOT=='n1' else 4.6),PI_/2,0,0,v) if v>.01 else T(0,0,-90,s=.001))
        key(SO_,i,T(0,1.6,hl(0,1.6)+.16,0,.02*math.sin(t*9),0));key(KE,i,T(KM.x,KM.y,KM.z,0,.36+.05*math.sin(t*3),0,7.2))
        for q,Z in enumerate(LE):sitzt(Z,i,t,q,1. if SHOT=='n2' else .75+.25*math.sin(t*9),q*.7);mund(Z,i,t,trocken=False,lach=1.,ruf=.75,off=1.)
        cap(J,i,t,(-1.38,-1.5,0),.05,maul=max(spr('N3',t),spr('N2',t),.3),kopf=(-.10,.08*math.sin(t*5),.10*math.sin(t*3)),braue=1.,ohr=1.6,hop=.16*abs(math.sin(t*8.5)));gan(GU,i,t,(1.42,-1.4,0),-.1,1.05,.5+.4*math.sin(t*17),.15,0.,((1.5+.6*math.sin(t*12),.2),(1.5-.6*math.sin(t*12),.2)),(-.1,.2*math.sin(t*6),0),0,0,.12*abs(math.sin(t*8.5+.6)))
    runde(f);kam((lambda t:((0,-7.4+.3*t,2.5),(0,1.2,3.50))) if SHOT=='n1' else (lambda t:((0,-7.2-.3*t+.06*math.exp(-t*6)*math.sin(t*60),2.5+.06*math.exp(-t*6)*math.cos(t*55)),(0,1.2,3.50))),24)
if SHOT=='n3':
    KM=Vector((0,14,11.2));SK=4.1;TB=.42;TC=WO('N2','code')-.10;HA=halo((0,KM.y+3,KM.z),9.5,1.2);licht3((0,KM.y-7,KM.z+1),1500,(1.,.80,.50),1.5);J=cappy11(dicht=1.4,hut_=True);licht3((-2.2,-4.4,3.),170,(1.,.84,.66),.8);GL=licht3((0,KM.y-1,KM.z-.6),0,(1.,.84,.45),.6);HOOK.append(funken(L3(0,KM.y-1.4,KM.z-1.),150,5,'#ffe28a',5.,TB,1.6,1.4,.10));HOOK.append(funken(L3(0,KM.y-1.4,KM.z-1.),90,6,'#d99a4a',3.6,TB,1.3,5.,.12));HOOK.append(funken(L3(0,KM.y-2,KM.z-4.6),170,8,'#ff8ad0',5.5,TC,1.6,1.,.10))
    for x,z,t0,c1,c2 in((-7,22,.2,'#ff4fa0','#fff2b8'),(7.2,24,.7,'#3fc0ff','#e8fbff'),(-7.4,17,1.5,'#ffc21f','#fff2b8'),(7.4,18,2.1,'#b06aff','#ffe8ff'),(-6.8,25,2.7,'#4fe08a','#f4ffe0')):muschelrakete(L3(x,34,z),t0,3.8,c1,c2,1.9)
    W_,H_=7.0,3.9;ZT=_e(None,WU);g=G();N_=26;vs=[]
    for q in range(N_+1):u=q/N_;y=-.10*math.sin(u*PI_)-.55*max(0,(u-.93)/.07)**2;vs+=[(-W_/2,y,-H_*u),(W_/2,y,-H_*u)]
    g.add(vs,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(N_)],'cloth','#fff8e4');ob(nurmat(g.mesh('zettel'),neon('#fff3d6',.55)),None,ZT);g=G();g.tube([(-W_/2-.15,-.25,-H_-.10),(W_/2+.15,-.25,-H_-.10)],.24,'cloth','#f0dcae',18);g.tube([(-W_/2-.15,0,.05),(W_/2+.15,0,.05)],.13,'gold','#ffc23a',14);ob(g.mesh('rolle'),None,ZT)
    ob(nurmat(text('MUSCHELTAL',FT,1.35,.05,W_-.7,'#fff',None,.01),neon('#c3135f',.75)),T(0,-.16,-1.05,PI_/2),ZT);ob(nurmat(text('2027',FT,1.95,.05,W_-1.6,'#fff',None,.01),neon('#c3135f',.75)),T(0,-.17,-2.62,PI_/2),ZT)
    O=oma11(ring_=True);oe=_e(None,WU);O['root'].parent=oe;ob(fallschirm('#ff4fa0'),T(0,0,.35),oe)
    def f(i,t):
        b=t-TB;kn=max(0,b);au=(1-math.exp(-kn*8)*math.cos(kn*9)) if b>0 else 0;wa=.05*math.sin(t*42)*(b<0);key(KE,i,T(KM.x,KM.y,KM.z,0,.0+wa,0,SK));[key(k,i,T(s*.42*au,-.10*au,-.05*au,.42*au,s*.42*au,s*-.35*au)@T(0,0,-.42)) for s,k in zip((-1,1),KS)]
        r_=S_(TB+.05,TB+.75,t);r2=r_+.05*math.exp(-max(0,t-TB-.75)*6)*math.sin(max(0,t-TB-.75)*18);co=1+.09*math.exp(-max(0,t-TC)*6)*math.cos(max(0,t-TC)*18)*(t>TC);key(ZT,i,T(0,KM.y-1.6,KM.z-1.9,0,.02*math.sin(t*2.2),0,(co*max(.02,S_(TB,TB+.2,t)),1,co*max(.01,r2))) if b>0 else T(0,0,-90,s=.001));GL.data.energy=1300*math.exp(-kn*3)*(b>0);GL.data.keyframe_insert('energy',frame=i)
        key(oe,i,T(5.0+.3*math.sin(t*1.7),14.5,14.2-1.9*t,0,.14*math.sin(t*2.1),-.2,1.0));steh(O,i,t,(0,0,0),0,(.05,.1*math.sin(t*3),0),0,1.,0,(-2.5+.3*math.sin(t*10),.3,0,-.4),(-2.5-.3*math.sin(t*10),.3,0,.4),(-.5+.5*math.sin(t*7),.6),(-.5-.5*math.sin(t*7),.6),boden=False);mund(O,i,t,trocken=False,lach=1.,ruf=.6,off=1.)
        cap(J,i,t,(-.95,-1.0,0),2.75,maul=.6,kopf=(-.45,0,-.10),braue=1.,ohr=1.6,hop=.10*abs(math.sin(t*8)))
    runde(f);kam(lambda t:((0,-5.8+.5*S_(0,3,t),1.5),(0,3.,5.05)),23)
