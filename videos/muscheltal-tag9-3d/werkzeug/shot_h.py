if SHOT!='h1':exec(open(HIER+'/shot_a.py').read())
else:   # DEINE Hütte: leerer Platz, die Hütte plumpst herunter, Tür geht auf, Cappy lädt ein
    exec(open(HIER+'/vorspann8.py').read())
    HH=strasse();H=HH[9];[hlicht(h,[(-1,.9)],70) for h in HH[:9]];HH[8]['root'].location.z=1;HH[7]['root'].location.x=5.9;HH[5]['root'].location.x=5.6
    TF=WO('E1','folg')-.04;TS=WO('E1','steht')-.04;TD=WO('E1','da')-.02;TP=WO('E1','spiel')-.04;P0=Vector((.75,-86.,1.));H['licht'].location=P0+Vector((0,-.45,1.62));hlicht(H,[(-1,0.),(TS+.10,0.),(TS+.14,1.25)],95);SI=namenszug('dein.name',1.05);J=cappy(dicht=1.5)
    licht((-1.8,-91.6,3.3),190,(1.,.86,.70),.6);licht((3.6,-90.,3.8),130,(.42,.56,1.),.8);PF=_e();g=G();g.tube([(0,0,1.75),(0,0,.42)],.10,'shell','#ff2f7d',14);g.lathe([(.001,0.),(.30,.46),(.001,.46)],'shell','#ff2f7d',24);ob(nurmat(g.mesh('pfeil'),neon('#ff3f8d',2.2)),None,PF)
    RI=_e();g=G();g.tube([(1.75*math.cos(a),1.75*math.sin(a),0) for a in(k/60*math.tau for k in range(60))],.05,'glow','#fff',8,closed=True);ob(nurmat(g.mesh('platz9'),neon('#ffd23f',4.)),None,RI);HOOK.append(funken((.75,-88.4,1.2),130,5,'#ffe7b0',2.0,TS,1.3,1.1,.045));HOOK.append(konfetti((.4,-88.,1.),(5.,3.5,5.),110,4,1.2,t0=TS+.05,up=1.) if 0 else funken((.75,-87.,4.2),120,9,'#ff8ad0',2.2,TD,1.8,1.2,.05))
    def f(i,t):
        w=t-TS;fa=max(0,-w);sq=.17*math.exp(-max(0,w)*7)*math.cos(max(0,w)*19) if w>0 else 0;key(H['root'],i,T(P0.x,P0.y,P0.z+(15.*fa*fa+9*fa if fa>0 else 0),.10*math.sin(fa*9)*min(1,fa*4),0,.0,(.98*(1+.5*sq),.98*(1+.5*sq),.98*(1-sq))) if fa<.6 else T(0,0,-60,s=.001));o_=t-TD;htuer(H,i,2.45*(1-math.exp(-o_*8)*math.cos(o_*11)) if o_>0 else 0);plopp(SI,i,t,TD+.08,T(.42,-89.2,4.22))
        v=1-S_(TS-.12,TS-.02,t);pu=1+.06*math.sin(t*9);key(PF,i,T(P0.x,P0.y-1.2,1.55+.22*abs(math.sin(t*6)),0,0,t*2,S_(.05,.2,t)*v) if v>.02 and t>.05 else T(0,0,-60,s=.001));key(RI,i,T(P0.x,P0.y-.6,1.05,s=pu*S_(.0,.18,t)*v) if v>.02 and t>0 else T(0,0,-60,s=.001))
        h=.24*max(0,math.sin(math.pi*min(1,max(0,w/.30)))) if w>0 else .10*abs(math.sin((t-TF)*8.5))*S_(TF-.05,TF+.05,t);j=S_(TD,TD+.1,t);zu=S_(TS-.4,TS-.2,t)*(1-S_(TD+.1,TD+.35,t));h+=.18*abs(math.sin((t-TD)*8.2))*j
        cap(J,i,t,(-.98,-90.35,1.),.28+1.9*zu,maul=max(spr('E1',t),.2+.3*j),kopf=(-.05-.22*zu*(w<.02),.07*math.sin(t*3),.12*math.sin(t*2.4)+.35*(1-S_(TF-.2,TF,t))),braue=.9,ohr=1.4,hop=h,blick=(0,0));blatt(J,i,t,.9)
    runde(f)
    def k(u):
        t=u*(n-1)/FPS;w=t-TS;z=S_(TP-.1,t and (n/FPS)+.2,t);b=.09*math.exp(-max(0,w)*7)*(w>0);p=Vector((-.10,-95.2+.35*t*.5,1.95)).lerp(Vector((-.02,-94.1,1.85)),z);q=Vector((.18,-88.2,2.45)).lerp(Vector((.14,-88.,2.42)),z);return (p.x+b*math.sin(t*57),p.y,p.z+b*math.cos(t*49)),tuple(q)
    fahrt(k,24)
