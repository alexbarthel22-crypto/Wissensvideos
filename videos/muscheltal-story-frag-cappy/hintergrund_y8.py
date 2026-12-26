if SHOT=='y8':    # Story „Frag Cappy“: Dorfplatz mit Lampions, vorne Platz für Cappy
    dorfplatz(keep=lambda x,y:-84<y<-40 and abs(x)<60,palmen=((-4.6,1.5),(4.9,1.2),(-10.5,3.),(10.5,3.)));abendlicht(y=HY-7.,k=1.7)
    for k,(x,y) in enumerate(((-6.3,2.6),(6.4,2.9),(0,9.4),(-7.2,11.5),(7.4,11.9),(-3.4,18.),(3.6,18.4))):
        r=_e(T(x,HY+y,1,0,0,(.45 if x<0 else -.45 if x>0 else 0)));ob(hut(k%3==1,k+1),None,r)
    LC=['#ff9a3c','#ff5d8f','#ffd257','#5fd8c4','#b98cff']
    for sg in(-1,1):
        for j in range(2):
            p0=Vector((-7.+0*j,HY-2.2+2.2*j,6.3+.7*j));p1=Vector((7.,HY-2.2+2.2*j,6.3+.7*j))
            if sg<0:continue
            g=G();g.tube([tuple(p0.lerp(p1,u/24)-Vector((0,0,1.5*4*(u/24)*(1-u/24)))) for u in range(25)],.018,'wood','#5a3a20',6);ob(g.mesh('schnur'))
            for u in range(1,10):
                q=u/10;p=p0.lerp(p1,q)-Vector((0,0,1.5*4*q*(1-q)+.30));c=LC[(u+2*j)%5];g=G();g.ell((0,0,0),(.24,.24,.27),'shell',c,20);ob(nurmat(g.mesh('lamp'),neon(c,1.5)),T(*p))
    fahrt(lambda u:((0,HY-15.,3.0),(0,HY,3.7)),27)
