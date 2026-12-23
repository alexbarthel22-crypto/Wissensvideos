exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.35,.55,4.8);insel();meer();kplatz();dorf(keep=lambda x,y:y<-40 and abs(x)<62 and y>-84,H=[kokoshuette(k) for k in(1,2)]);Y=-93.;PMs=[palm(8,k) for k in(1,2)]
LA=[('Golden Pearl','#a8174f','#ffe2b0','perle',5.41),('Meerkauf','#1f8fd6','#e9f6ff','markt',6.41),('CocoCare','#16a58f','#eafff8','pflege',7.27),('Föhn & Flut','#ff4f86','#fff0f5','haare',8.57),('Matcha Café','#5f9a3a','#f4ffe6','matcha',10.36)]
S0=36.50+4.79-0   # Sprechzeit am Anfang dieser Einstellung
B0=41.29;ZT=[41.91,42.91,43.77,45.07,46.86];DX=7.6
for k,(nm,c1,c2,art,_) in enumerate(LA):
    x=k*DX-15.2;o=laden(FT,FI,nm,c1,c2,art);o.matrix_basis=T(x,Y,1);t0=ZT[k]-B0-.05
    J=human(None,*PAL[(k*3+2)%10],long=k%2==0);runde(lambda i,t,J=J,x=x,t0=t0,k=k:(an(J,i,t,(x-1.35,Y-2.45,1),.28,L=(-.2,0,0),R_=(-.2-2.3*sm(t0,t0+.2,t),0,.2),hop=.12*abs(math.sin((t-t0)*7))*(t>t0)),mimik(J['F'],i,t,'lach' if t<t0 else dict(auf=.8),1.,.95,(.1,0),.01)))
    g=G();g.box((0,0,0),(1.75,.10,.72),'matte','#ff2f7d',.06);g.box((0,.04,0),(1.87,.09,.84),'gold','#ffc64a',.06);FO=ob(g.mesh('frei'));txt('FREI!' if k<4 else 'LEITUNG',.44 if k<4 else .32,1.5,'#ffffff',T(0,-.065,0 if k<4 else .14),FO,FT);k==4 and txt('GESUCHT!',.28,1.5,'#ffe45c',T(0,-.065,-.18),FO,FT)
    runde(lambda i,t,FO=FO,x=x,t0=t0:key(FO,i,T(x+.95,Y-2.6,2.05,0,.05*math.sin(t*4)*(t>t0),-.12+(1-sm(t0-.05,t0+.35,t))*6.28,max(.001,sm(t0-.05,t0+.12,t)*(1+.25*math.sin(min(1,max(0,(t-t0)/.35))*math.pi))))))
    ob(PMs[k%2],T(x+DX/2,Y+.2,1,0,0,k,.75))
def kam(u):
    t=u*(n-1)/FPS;p=0.
    for k in range(1,5):a=(ZT[k]-B0)-.42;p+=sm(a,a+.50,t)
    x=p*DX-15.2;return (x+.35,Y-10.2,2.7),(x,Y-1.4,2.75)
TT=[tuft(k,300,1.1,.26) for k in(1,2)];rr=random.Random(3);[ob(TT[q%2],T(rr.uniform(-20,20),Y-rr.uniform(2.9,6.5),.99,0,0,q)) for q in range(150)]
fahrt(kam,28)
