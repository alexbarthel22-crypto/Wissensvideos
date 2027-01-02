exec(open(HIER+'/vorspann8.py').read())
# c1: der Karpfen von vorn, im Flug: Krone auf dem Kopf, „Tschüssi!“ und ein Zwinkern
tag();insel();meer();r_,TO=torpalast();platz12(False);F=karpfen();P=Vector((0,-24,13.));licht((-3.,-31,16.),700,(1.,.93,.84),1.6);licht((4.,-26,12.),260,(1.,.7,.8),1.2)
wo=[ob(tropfenball(r)) for r in(.05,.08,.11)] if 0 else []
def f(i,t):
    m=spr('K2',t);z=S_(.72,.80,t)*(1-S_(1.0,1.1,t));karp(F,i,t,T(P.x+.12*math.sin(t*3),P.y,P.z+.25*math.sin(t*5),-.16+.05*math.sin(t*6),.16*math.sin(t*4.2),.20+.10*math.sin(t*3),1.5),.55,12.,.75*m,lid=.18,braue=.9,blick=(-.2,.1),fin=.6)
    l,c,s=F['lid'][1];key(l,i,T(*c,zw(zw(-.55,1.35,.18),1.35,z),0,0));f_,s=F['finR'];key(f_,i,T(s*.55,-.46,-.24,0,s*(-1.05+.45*math.sin(t*15)),0))
runde(f);fahrt(lambda u:((.15-.3*u,P.y-7.2+.5*u,P.z-.1),(.0,P.y-1.2,P.z+.18)),27)
