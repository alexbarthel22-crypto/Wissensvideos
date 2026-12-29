exec(open(HIER+'/vorspann8.py').read())
if SHOT=='b1':    # Cappy galoppiert durch die dunkle Straße, bei jedem Namen fliegt die Tür auf
    HH=strasse();NW=['valentina','marina','eva','antonia','aylin','charlie','linus','vika','liona'];TT_=[WO('A1',w) for w in NW]+[n/FPS+.4];J=cappy(dicht=1.);SI=[namenszug(k,.80) for k in VERMISST];CL=licht((0,0,0),75,(1.,.84,.62),.5);CL2=licht((0,0,0),75,(.45,.58,1.),.8)
    for q,H in enumerate(HH):hlicht(H,[(-1,0.),(TT_[q]-.04,0.),(TT_[q]+.05,.85)],80);H['kette'].color=(0,0,0,1);schalte(H['kette'],[(-1,0.)])
    def yk(t):   # Kamera bleibt kurz vor der jeweils gerufenen Reihe
        K=[(-.4,-108.2)]+[(TT_[q],SY[q//2]-6.6+(.9 if q%2 else 0)) for q in range(9)]+[(n/FPS+.3,SY[4]-4.4)]
        for (a,x),(b,y) in zip(K,K[1:]):
            if a<=t<b:u=(t-a)/(b-a);return x+(y-x)*u
        return K[-1][1]
    ys=lambda t:sum(yk(t+d*.09) for d in range(-3,4))/7
    def f(i,t):
        for q,H in enumerate(HH):w=t-TT_[q];a=2.15*(1-math.exp(-max(0,w)*13)*math.cos(max(0,w)*15)) if w>0 else 0;htuer(H,i,a);nx=TT_[(q//2)*2+2] if q<8 else 99;dk=max(3.75,SY[q//2]-1.35-ys(t));sx=min(.92,max(0,dk*.40-1.02));plopp(SI[q],i,t if t<nx-.06 else -9,TT_[q],T((-1 if q%2==0 else 1)*sx,ys(t)+dk,3.12+(.66 if q%2 else 0),.05,0,0))
        Y=ys(t)+3.15;v=(ys(t+.05)-ys(t-.05))/.1;q=max([k for k in range(9) if TT_[k]<=t+.10],default=0);lk=(-1 if q%2==0 else 1);w=S_(TT_[q]-.10,TT_[q]+.05,t);u_=(ys(t)+108)/1.55
        galopp(J,i,t,(.0,Y,1.),math.pi+.10*math.sin(t*5),u_,.50,k=min(1,max(.35,v/3.6)),kopf=(.02,0,-lk*.75*w),maul=max(spr('A1',t),.2),braue=1.,ohr=1.8,trau=.5);blatt(J,i,t,1.2);key(CL,i,T(.9,Y-2.4,3.0));key(CL2,i,T(-1.2,Y+2.2,3.4))
    runde(f);fahrt(lambda u:(lambda t:((.18*math.sin(t*2.2),ys(t),2.62),(0,ys(t)+5.4,2.30)))(u*(n-1)/FPS),21)
if SHOT=='b2':    # Hütte der besten Person: die Tür kippt einfach um. Niemand da.
    HH=strasse();H=HH[9];HH[8]['root'].location.z=1;TW=WO('A2','weg')-.02;TB=WO('A2','beste')-.03;[hlicht(h,[(-1,0.)]) for h in HH[:9]];hlicht(H,[(-1,1.)],120);schalte(H['kette'],[(-1,0.)]);[htuer(h,-1,2.1) for h in HH[:9]]
    M=T(1.2,-86.,1.,0,0,-.10,1.);key(H['root'],0,M);H['licht'].location=M@Vector((0,-1.0,1.3));HH[7]['root'].location.x=5.6;HH[5]['root'].location.x=5.4;J=cappy(dicht=1.2);SI=namenszug('besteperson29.04.2015',1.28);licht((-1.6,-91.2,3.2),150,(1.,.86,.70),.6);licht((3.8,-89.5,3.6),110,(.42,.56,1.),.8);staubstoss((1.0,-89.4,1.02),TB+.16,26,2.6,4,.7,.9,.55)
    def f(i,t):
        w=max(0,min(1,(t-TB)/.17));a=1.52*w*w if t<TB+.17 else 1.52-.10*math.exp(-(t-TB-.17)*9)*abs(math.sin((t-TB-.17)*20));key(H['tuer'],i,T(H['ta'][0],H['ta'][1]-.02,.08+.02*w,a,0,0));plopp(SI,i,t,TB+.10,T(.42,-89.0,4.35))
        h=.20*max(0,math.sin(math.pi*min(1,max(0,(t-TB-.14)/.26))));cap(J,i,t,(-.80,-90.0,1.),2.45-.9*S_(TW-.15,TW+.05,t),maul=.9*S_(TB+.12,TB+.25,t)*(1-.4*S_(TW,TW+.3,t)),kopf=(-.05,0,.25-1.0*S_(TW-.15,TW+.05,t)),braue=1.,trau=.6,ohr=1.7,hop=h,blick=(0,0));blatt(J,i,t,.9)
    runde(f);fahrt(lambda u:((-.10-.12*u,-94.9+.7*u,1.95),(.28,-88.2,2.52)),24)
if SHOT=='b3':    # Ein goldener Tennisball rollt aus der Tür bis vor Cappys Nase
    HH=strasse();TD=WO('A3','das')-.05;TG=WO('A3','ein')-.02;TN=WO('A3','tennis')-.03;[hlicht(h,[(-1,0.)]) for h in HH[:9]];H=HH[9];hlicht(H,[(-1,1.)],150);schalte(H['kette'],[(-1,0.)]);M=T(.0,-85.2,1.,0,0,0,1.);key(H['root'],0,M);H['licht'].location=M@Vector((0,-1.0,1.3));key(H['tuer'],0,T(H['ta'][0],H['ta'][1]-.02,.10,1.52,0,0));H['tuer'].hide_render=True;[c.__setattr__('hide_render',True) for c in H['tuer'].children]
    for q in(5,7,8,6):HH[q]['root'].location.x*=1.5
    J=cappy(dicht=1.5);BA=ob(tennisball(.17,True));BL=licht((0,0,0),0,(1.,.78,.34),.12);licht((-1.6,-93.4,3.0),120,(1.,.86,.70),.6);licht((2.0,-88.6,2.9),90,(.42,.56,1.),.6);ST=[ob(bpy.data.meshes.new('gl')) for _ in range(1)];HOOK.append(funken((.42,-91.55,1.3),70,5,'#ffe28a',.9,TG+.02,1.6,.5,.022))
    BZ=1.175
    def bp(t):u=max(0,min(1,(t+.15)/(TD+.35)));e=1-(1-u)**2.1;return Vector((.05+.37*e,-87.6-3.95*e,BZ+.42*(1-min(1,u*4))**2*0+ (.36*(1-S_(.06,.20,u)))))
    def f(i,t):
        p=bp(t);key(BA,i,T(p.x,p.y,p.z,(-(p.y+87.6))/.17,0,.4));key(BL,i,T(p.x-.1,p.y-.35,p.z+.35));BL.data.energy=5+26*S_(TG-.1,TG+.2,t);BL.data.keyframe_insert('energy',frame=i)
        s=S_(TD-.1,TD+.15,t);g_=S_(TG-.10,TG+.12,t);nn=S_(TN+.35,TN+.65,t);h=.22*max(0,math.sin(math.pi*min(1,max(0,(t-TG)/.30))));zu=.10*math.sin(t*11)*S_(TD+.15,TD+.3,t)*(1-g_)
        cap(J,i,t,(-.42,-90.55+.10*s*(1-g_),1.),.42,maul=max(spr('A3',t)*.95,.75*g_*(1-nn)),kopf=(.42-.02*s+zu*.4-.12*g_-.42*nn,.0,.20*(1-nn)+.10*zu-.25*nn),braue=.2+.8*g_,trau=.0,ohr=.8+1.2*g_,hop=h,blick=(.35*(1-nn),-.8*(1-nn)),blinz=False,lid=.12*(1-g_));blatt(J,i,t,.7)
    runde(f);fahrt(lambda u:(lambda t:((lambda a,b,w:tuple(Vector(a).lerp(Vector(b),w)))((.62,-94.3,1.72),(.50,-93.35,1.42),S_(TD-.2,TG+.15,t)),(lambda a,b,w:tuple(Vector(a).lerp(Vector(b),w)))((.02,-90.2,1.95),(.06,-91.1,1.72),S_(TD-.2,TG+.15,t))))(u*(n-1)/FPS),25)
