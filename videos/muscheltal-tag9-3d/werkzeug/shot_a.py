exec(open(HIER+'/vorspann8.py').read())
# Hook: Lichter aus, zack zack zack. h2 = dieselbe Szene davor (nahtlose Schleife)
AUS=[.02,.13,.24,.35,.46]   # hinterste Reihe zuerst
def buehne():
    HH=strasse();T3=n/FPS if SHOT=='h2' else 0.
    for q,H in enumerate(HH):ta=AUS[4-q//2]+(.045 if q%2 else 0)+T3;hlicht(H,[(-1,1),(ta,1),(ta+.03,1.9),(ta+.06,0.)] if ta*FPS<n+2 else [(-1,1)],70)
    J=cappy(dicht=1.35);Y=-104.6;l=licht((-1.5,Y-2.2,3.2),62,(1.,.86,.70),.7);l2=licht((1.8,Y+1.6,2.7),70,(.42,.56,1.),.6)
    return HH,J,Y,T3,l
if SHOT in('a1','h2'):
    HH,J,Y,T3,L0=buehne();TA=(LI['H1']['start'] if SHOT=='a1' else 9.);TN=[namenszug(k,.80) for k in VERMISST] if SHOT=='h2' else []
    KL=_e();g=G();[g.tube([(math.sin(a)*r,0,math.cos(a)*r) for r in(.62,.80)],.024,'glow','#fff',6) for a in(-.9,-.55,-.2,.2,.55,.9)];ob(nurmat(g.mesh('schreck'),neon('#ffe14a',7.)),None,KL)
    P_=[namenszug(k,.62) for k in VERMISST] if 0 else []
    def f(i,t):
        t-=T3;st=S_(.42,.62,t)*0+(1 if t>.06 else 0)
        if t<.0:   # h2: stolz, gähnt, macht die Augen zu
            u=S_(-1.55,-1.0,t);g_=S_(-3.0,-2.7,t)*(1-S_(-2.1,-1.8,t));lid=.10+.80*u*(1-.0)
            m=max(spr('E2',t+T3)*.8,0);cap(J,i,t+T3,(0,Y,1.),0,maul=m,kopf=(-.04*g_+.0*u,.07*math.sin(t*1.6),.10*math.sin(t*1.1)),lid=lid,braue=.35,ohr=.4,blinz=False,blick=(0,.0));blatt(J,i,t+T3,.5)
        else:
            z1=S_(.20,.34,t);schr=S_(TA-.10,TA+.05,t);kl=1-S_(.0,.12,t);dr=.62*math.sin((t-.10)*17)*S_(.10,.16,t)*(1-S_(TA+.10,TA+.32,t));hp=.26*math.sin(math.pi*max(0,min(1,(t-.12)/.26)));u2=S_(TA+.95,TA+1.10,t)
            ho=.10*abs(math.sin(t*15))*schr*u2;cap(J,i,t+T3,(0,Y,1.),0,maul=(1.05+.25*math.sin(t*31)*0)*max(spr('H1',t),.75 if t>TA+1.2 and t<TA+2.2 else 0) if t>TA-.03 else .12*z1,kopf=(.05*z1-.02*schr,.07*math.sin(t*1.6)*kl+.05*math.sin(t*34)*schr,.10*math.sin(t*1.1)*kl+dr+.10*math.sin(t*9)*schr),lid=.90*kl,braue=.35+.65*z1,trau=.8*schr,ohr=.4+1.8*z1,blinz=False,blick=(0,0),hop=hp+ho,sq=.10*S_(.02,.10,t)*(1-S_(.12,.18,t)));blatt(J,i,t+T3,.5+.8*schr)
        w=t-TA;key(KL,i,T(0,Y-.1,2.05,0,0,0,1+.4*w) if 0<w<.30 and SHOT=='a1' else T(0,0,-60,s=.001))
        for q,e in enumerate(TN):plopp(e,i,t+T3,.30+.07*q,T((-1 if q%2==0 else 1)*1.02,SY[q//2]-1.35,3.35))
    runde(f)
    for i in range(-1,n+1):t=i/FPS-T3;L0.data.energy=62*(1-.45*S_(.05,.5,t));L0.data.keyframe_insert('energy',frame=i)
    def k(u):
        t=u*(n-1)/FPS-T3;z=S_(TA-.12,TA+.10,t);z2=S_(TA+.90,TA+1.05,t);b=.05*(math.exp(-max(0,t-TA)*3)*(t>TA)+.6*math.exp(-max(0,t-TA-1.0)*3)*(t>TA+1.0));v=0
        if T3:v=1-S_(-T3+.1,-.9,t)
        e=Vector((-.25*v,Y-3.30+.95*z+.35*z2-1.3*v,1.72-.18*z+.75*v));zi=Vector((0,Y+.2*v,2.12-.22*z+.35*v));return (e.x+b*math.sin(t*61),e.y,e.z+b*math.cos(t*53)),(zi.x+b*math.sin(t*47),zi.y,zi.z)
    fahrt(k,22)
