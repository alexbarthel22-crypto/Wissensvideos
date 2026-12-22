exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.5,.55);insel();platz();laternen();dorf(keep=lambda x,y:lichtung(x,y) and y>-80);TX_,TY=BX,-62.;o=tierheim(FT,FI);o.matrix_basis=T(TX_,TY,1);y0=TY-2.5
g=G();R.seed(5)
for a,b in(((-7,2,0),(-7,-10.5,0)),((7,2,0),(7,-10.5,0)),((-7,-10.5,0),(-1.5,-10.5,0)),((1.5,-10.5,0),(7,-10.5,0))):zaun(g,(TX_+a[0],TY+a[1],1),(TX_+b[0],TY+b[1],1))
for s in(-1,1):g.box((TX_+s*1.4,TY-10.5,1.7),(.34,.34,1.5),'wood','#7a4c26',.05);g.ell((TX_+s*1.4,TY-10.5,2.62),.27,'matte','#fff',18);pfote(g,(TX_+s*1.4,TY-10.76,2.62),.2)
for a,b in(((3.2,-8.4,0),(6.4,-8.4,0)),((3.2,-5.6,0),(6.4,-5.6,0)),((3.2,-8.4,0),(3.2,-5.6,0))):zaun(g,(TX_+a[0],TY+a[1],1),(TX_+b[0],TY+b[1],1),.55)
for k in range(11):s=(-1)**k;g.box((TX_,TY-3.6-k*.7,1.01),(2.2,.72,.03),'stone','#ecd3a0',.01);pfote_=0
ob(g.mesh('hof'));BB=bush(1);[ob(BB,T(TX_+x,TY+y,1,0,0,x,s)) for x,y,s in((-5.6,-1.6,1.2),(5.7,-1.4,1.2),(-6.2,-3.,.9),(6.2,-3.1,.9))]
TT=[tuft(k,260,1.5,.2) for k in range(3)];RR=random.Random(3)
for k in range(230):
    x,y=RR.uniform(-6.6,6.6),RR.uniform(-10.2,-3)
    if abs(x)>2.6:ob(RR.choice(TT),T(TX_+x,TY+y,1,0,0,RR.random()*6))
for nm,x,y,a in(('BELLO',-4.9,-4.4,.45),('LUNA',-5.0,-7.2,.6)):hundehaus(FT,nm).matrix_basis=T(TX_+x,TY+y,1,0,0,a)
ob(kratzbaum(),T(TX_+4.3,TY-3.9,1,0,0,-.2))
def tier(a,v,x,y,ang,s=1.1,hop=0,ph=0,q=.3,z=1,pose='sitz'):J=pelztier(a,pose,q,None,v,int(ph*10)+3);runde(lambda i,t:leben(J,i,t,(TX_+x,TY+y,z),ang,ph,s,hop,0,.1*math.sin(t*3+ph)))
tier('hund',0,-1.75,-11.4,.25,1.2,.12,0,.4,1,'steh');tier('hund',1,-.55,-8.4,.1,1.15,.10,1);tier('hund',0,-3.4,-11.2,.3,1.1,0,2.4);tier('katze',0,4.3,-3.9,-.2,1.,0,2,.3,3.87);tier('katze',1,-.45,-11.7,.05,1.15,0,.6);tier('hase',0,1.05,-12.1,-.1,1.2,.16,1.1);tier('hase',1,.7,-9.2,-.1,1.1,.14,2.2);tier('pinguin',0,1.35,-7.3,-.2,1.2,.10,1.7,.4);tier('pinguin',0,.95,-5.7,-.2,1.0,.10,.7);C_=quad(None,'#9a6a3f','capy');runde(lambda i,t:trot(C_,i,t*.7,(TX_-3.9+.55*t,TY-12.4,1),math.pi/2-.3))
J=human(None,*PAL[2],long=True);schuerze(J,'#c4623a');m=mund(J);runde(lambda i,t:(jubel(J,i,t,(TX_-.1,TY-4.3,1),0,0,.06,5,arme=1,m=m)))
for k in range(150):
    x,y=RR.uniform(-6,6),RR.uniform(-15.5,-10.8)
    if not(abs(x)<1.3 and y>-11.4):ob(RR.choice(TT),T(TX_+x,TY+y,.99,0,0,RR.random()*6,.6))
fahrt(lambda u:(catm([(TX_-1.4,TY-20.5,2.9),(TX_-.7,TY-18.4,2.7),(TX_+.1,TY-16.6,2.5),(TX_+.3,TY-15.4,2.3)],u),catm([(TX_,TY,5.),(TX_,TY,4.8),(TX_,TY,4.5),(TX_,TY,4.1)],u)),29)
