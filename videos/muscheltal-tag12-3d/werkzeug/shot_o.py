exec(open(HIER+'/vorspann8.py').read())
# a1/a2: riesiger Fischpopo steckt im Palasttor. o2 = dieselbe Szene davor (nahtlose Schleife): Omas Fang fliegt ins Tor. t=0 ist Bild 0 von a1
if SHOT=='o1':   # Oma angelt im Palastbrunnen, und wie
    tag();insel();meer();r_,TO=torpalast();platz12();F=karpfen();OM=oma11(False,False);AR=angel(L=2.5);inhand(OM,'R',AR,T(0,0,0,-.35));BX,BY_=19.,-17.;OP=Vector((14.45,-20.2,1.07));TE=WO('O1','einen')-.06;licht((14.,-24.,5.),460,(1.,.92,.82),1.3)
    def f(i,t):
        z=S_(TE,TE+.16,t);w=math.sin(t*26)*z;steh(OM,i,t,OP,1.45,(-.05,.05*w,-.25*(1-z)+.04*w),-.05-.24*z+.03*w,1.12,.03*abs(w),(-1.25-.35*z+.05*w,.45,0,.34),(-1.35-.40*z+.05*w,.40,0,-.12),(-.18-.25*z,.25),(.10,.25));mimik(OM['F'],i,t,dict(lach=.8*(1-z)+.2,ruf=.8*z),1.,1.,(0,0),.7)
        karp(F,i,t,T(17.0+.10*w,-19.35,zw(.3,2.0,z)+.16*abs(math.sin(t*13))*z,-.95+.15*w,.18*w,-.75+.14*math.sin(t*9),.78),.7,17.,.9*z,lid=.0,braue=1.)
    runde(f);schnur(lambda:AR.matrix_world@Vector((0,-2.5,1.0)),lambda:F['maul'].matrix_world@Vector((0,-.12,-.05)));tropfen((17.0,-19.5,1.9),TE,90,5.2,3,.045,(0,-.15,1.));tropfen((17.0,-19.5,1.9),TE+.45,50,4.4,6,.04,(-.1,-.15,1.));fahrt(lambda u:(lambda t:((15.8-.2*u,-25.9+.9*S_(TE-.1,TE+.15,t),2.7),(15.65,-19.,2.45)))(u*(n-1)/FPS),25)
else:
    T3=n/FPS if SHOT=='o2' else 0.;TO_=LEN['a1']/FPS if SHOT=='a2' else 0.
    tag();insel();meer();r_,TO=torpalast();platz12();F=karpfen();J=cappy(dicht=1.35);CX,CY=.35,-8.35;CZ=TR_Z(CY)
    licht((-5.,-16,7.5),900,(1.,.92,.82),1.6)
    EIN=-.52   # Einschlag vor Bild 0
    if SHOT=='o2':OM=oma11(False,False);AR=angel(L=2.4);inhand(OM,'R',AR,T(0,0,0,-.9));OP=Vector((3.7,-12.6,1.07))
    def f(i,t0):
        t=t0-T3+TO_;k=1.
        if SHOT=='o2' and t<EIN:
            w=t-EIN;u=max(0,1+w/1.0);a=Vector((16.,-17.,2.));b=Vector((0,TY+.55,TZ));p=a.lerp(b,u);p.z+=9.*u*(1-u);ya=math.atan2(b.x-a.x,-(b.y-a.y));dz=(b.z-a.z+9*(1-2*u));pi_=math.atan2(dz,(b-a).length);s=1.5+1.7*u
            karp(F,i,t,T(p.x,p.y,p.z,-pi_*(1-S_(.75,1.,u)),0,zw(ya,PI_,S_(.6,1.,u)),s) if w>-1.0 else T(0,0,-90,s=.001),.5,14.,1.,lid=0,braue=1)
        else:
            st=math.exp(-max(0,t-EIN)*6);popo(F,i,t,1.+1.1*st,tief=-.0+.9*st*math.cos((t-EIN)*26))
        if SHOT=='a2':
            kl=max(0,math.sin(t*7.5+.9))**6
        an=S_(EIN-1.35,EIN-1.05,t)*(1-S_(EIN+.10,EIN+.38,t)) if SHOT=='o2' else 0.   # Blick zu Oma, dann in die Kamera
        sp=spr('H1' if SHOT!='o2' else 'O1',t0);hp=.30*math.sin(PI_*max(0,min(1,(t-EIN)/.30))) if SHOT=='o2' else 0
        nick=-.18*S_(1.45,1.9,t)*(1-S_(2.0,2.4,t))
        cap(J,i,t,(CX,CY,CZ),.50,1.5,maul=.62*sp if SHOT!='o2' else max(.9*sp,.7*an*(t>EIN-.5)),kopf=(-.10-.26*an+nick*0,.05*math.sin(t*1.3),.16+.95*an),lid=.52*(1-an)*(1-math.exp(-max(0,t-EIN)*2)) if SHOT=='o2' else .52,braue=.15+.9*an,ohr=.3+1.4*an,blick=(.1+.5*an,.25*an),hop=hp,blinz=SHOT=='a2');blatt(J,i,t,.4+an)
        if SHOT=='o2':z=math.sin(t*9);ab=1-S_(EIN-1.15,EIN-.95,t);steh(OM,i,t,(OP.x,OP.y,OP.z),1.35,(0,0,.1*z),-.10*ab,1.05,.25*(1-ab)*abs(z),(-1.5-.9*(1-ab),.5,0,.3),(-1.6-.9*(1-ab),.5,0,-.3),(-.2,.3),(.1,.2))
    runde(f)
    if SHOT=='o2':
        for q in(0,1):staubstoss((0,TY-1.0,TZ-1.6),T3+EIN,16,2.6,4+q,1.6,.8,.75)
        HOOK.append(funken((0,TY-1.,TZ),60,3,'#ffe28a',3.4,T3+EIN,.7,1.4,.06))
    def k1(t):   # Kamera des Hooks, t ab Bild 0
        u=S_(0,2.3,t);b=.0
        return Vector((4.5-.3*u,-15.3+.9*u,5.0-.1*u)),Vector((-.10,-4.6,5.35))
    if SHOT=='a2':
        def k(u):t=u*(n-1)/FPS;v=t/(n/FPS);return (3.3-.3*v,-13.6+.45*v,4.15),(-.35,-7.2,4.65)
        fahrt(k,24)
    elif SHOT=='a1':fahrt(lambda u:k1(u*(n-1)/FPS),24)
    else:
        def k(u):
            t=u*(n-1)/FPS-T3;a,z=k1(0);v=1-S_(EIN-.75,EIN-.10,t);b=.16*math.exp(-max(0,t-EIN)*7)*(t>EIN);e=a+v*Vector((-3.2,-4.5,.9));zz=z+v*Vector((3.1,-3.,-1.1));return (e.x+b*math.sin(t*60),e.y,e.z+b*math.cos(t*53)),tuple(zz)
        fahrt(k,24)
        _sh=shake;shake=lambda t,a=.02,s=0:_sh(t-T3,a,s);fahrt(k,24)
