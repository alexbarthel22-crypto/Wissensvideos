exec(open(HIER+'/vorspann8.py').read())
if SHOT=='m1':   # hoch über der leuchtenden Insel
    luft(36);L_,LAT,ZR=grosslaterne('#ff9a1f',1.0,.9);J=cappy(dicht=1.6);P=LUFT;PL=licht((P.x,P.y-.4,P.z+GRZ+1.),110,(1.,.72,.36),.4);PV=licht((P.x-1.2,P.y-3.4,P.z+2.2),130,(1.,.86,.74),.8);TD=WO('M1','das')
    def f(i,t):
        a=1-S_(.0,.45,t);W=T(P.x,P.y,P.z+.18*math.sin(t*1.7))@T(0,0,GRZ+2)@T(0,0,0,.05*math.sin(t*1.5),.10*math.sin(t*1.25),.10*math.sin(t*.8))@T(0,0,-GRZ-2);key(L_,i,W);s=S_(TD-.1,TD+.2,t);ru=S_(.15,.5,t)*(1-s)
        haengcap(J,i,t,W,strampel=.35+.7*a,maul=max(spr('M1',t),.25),kopf=(-.10+.16*ru,.12*math.sin(t*2.2),.75*ru*math.sin((t-.3)*2.6)+.14*math.sin(t*2)*s),braue=.9,ohr=1.2,blick=(.7*ru*math.sin((t-.3)*2.6),-.4*ru));blatt(J,i,t,.7)
    runde(f)
    def k(u):t=u*(n-1)/FPS;z=S_(.25,2.2,t);e=Vector((-1.2+1.5*z,P.y-5.1-2.2*z,P.z+2.0+1.6*z));return tuple(e),(0,P.y,P.z+2.0-.75*z)
    fahrt(k,24)
if SHOT=='m2':   # Dorf bei Nacht: DEINE Hütte
    HH=strasse();H=HH[9];[hlicht(h,[(-1,.95)],70) for h in HH];HH[8]['root'].location.z=1;TE=WO('M1','eigene')-.05;P0=Vector((.0,-86.,1.));HH[7]['root'].location.x=5.6;HH[6]['root'].location.x=-5.6;H['root'].location=P0;H['root'].rotation_euler=(0,0,0);H['root'].scale=(1.05,)*3;H['licht'].location=P0+Vector((0,-.45,1.7));SI=namenszug('dein.name',1.05);licht((-1.8,-91.6,3.3),170,(1.,.86,.70),.6);licht((3.2,-90.,3.8),130,(.42,.56,1.),.8)
    rr=random.Random(4);schwarm([(rr.uniform(-9,9),rr.uniform(-80,-55),rr.uniform(8,24),rr.uniform(.6,1.),q) for q in range(22)],.5);HOOK.append(funken((0,-88.4,3.6),110,5,'#ffe7b0',2.0,TE,1.4,1.1,.045))
    def f(i,t):
        w=t-TE;htuer(H,i,2.4*(1-math.exp(-w*7)*math.cos(w*10)) if w>0 else 0);plopp(SI,i,t,TE,T(.0,-89.3,4.62));sq=.10*math.exp(-w*6)*math.cos(w*18) if w>0 else 0;key(H['root'],i,T(P0.x,P0.y,P0.z,0,0,0,(1.05*(1+.5*sq),1.05*(1+.5*sq),1.05*(1-sq))))
    runde(f);fahrt(lambda u:(lambda z:((.9-.9*z,-107.+11.6*z,4.4-2.4*z),(0,-86.,2.4+.25*z)))(S_(-.15,1.0,u)),25)
