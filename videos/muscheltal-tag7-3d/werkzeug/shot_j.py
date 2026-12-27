exec(open(HIER+'/shot_a.py').read()) if 0 else exec(open(HIER+'/vorspann7.py').read())
CY=HY-4.6;KZ=1.0;markt(.0,baum=False,feld=(-13,13,-16,-1.2),frei_=4.2);platzlicht(.62);K=alarmknopf();J=cappy(blatt=False,dicht=1.2);schlafmuetze(J);X=schatten();TW=WO('G1','was');TK=WO('G1','knopf');TE=n/FPS;licht((1.6,CY-3.4,3.),150,(1.,.80,.58),.5);RL=licht((0,CY-1.9,1.5),26,(1.,.12,.16),.4);SM=[drehleuchte((-2.75,CY+1.5,1.),.4),drehleuchte((2.75,CY+1.5,1.),2.2)]
key(K[0],0,T(0,CY,KZ))
def f(i,t):    # Schleife: Cappy schleicht heran, liest das Schild nicht, springt … und mit dem Aufprall beginnt das Video von vorn
    knopfdruck(K,i,0);a=S_(0,.75,t);x=-1.85+.72*a;sp=S_(TE-.34,TE-.02,t);A=Vector((x,CY-1.75,1.));B=Vector((0,CY,KZ+.92));p=A.lerp(B,sp);p.z+=1.15*math.sin(math.pi*sp)*.9;hk=S_(TE-.62,TE-.36,t)*(1-S_(TE-.36,TE-.28,t));w=.75*(1-sp)
    galopp(J,i,t,(p.x,p.y,p.z),w+.5*(1-a),t*1.7,k=.35*(1-a),maul=spr('G1',t)*.45*(1-sp)+1.25*sp,kopf=(.10*a-.25*sp,.22*math.sin(t*2.2)*a*(1-sp),.10),braue=.75,lid=.10*(1-sp),blick=(.45*(1-sp),-.15),ohr=1.2,sq=.20*hk-.10*sp,blinz=t<TE-.7)
    [d(i,t,.001) for d in SM];s=S_(TW,TE-.2,t);steh(X,i,t,(-1.2+3.*s,CY+4.6,1.),math.pi/2,(0,0,.5*math.sin(t*4)),.12,L=(-1.,.9,0,.1),R_=(-1.,.9,0,-.1),bL=(-.35-.45*math.sin(t*10),.5),bR=(-.35+.45*math.sin(t*10),.5));mund(X,i,t)
runde(f);fahrt(lambda u:((.55-.5*S_(.6,1,u),CY-6.1+.5*u,2.15+.15*u),(-.35+.35*S_(.6,1,u),CY-.4,1.98+.25*S_(.7,1,u))),29)
