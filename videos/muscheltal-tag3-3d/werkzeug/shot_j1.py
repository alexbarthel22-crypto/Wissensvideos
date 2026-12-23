exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.35,.55,4.8);insel();meer();kplatz();dorf(keep=lambda x,y:y<-50 and abs(x)<62 and y>-95,H=[kokoshuette(k) for k in(1,2)]);RR=random.Random(6);Y=-101.
H=human(None,'#f0b98d','#6b3518','#ff4f86','#3a78c2',long=True,wer='f1');g=G();g.lathe([(.04,-.02),(.055,.10),(.10,.26),(.19,.42),(.20,.44),(.17,.42)],'matte','#ffd23f',24);g.tube([(0,.06,.10),(0,.12,.04),(0,.08,-.02)],.02,'matte','#2b2f3a',8);MG=ob(g.mesh('mega'),T(.0,-.12,-.55,math.pi/2+1.2,0,0,.95),H['armR'])
g=G();g.box((0,0,.55),(1.5,1.2,.50),'wood','#a5723f',.05);ob(g.mesh('kiste'),T(0,Y,.72));P0=1.52
def h0(i,t):an(H,i,t,(0,Y,P0),.0,L=(-2.2-.3*math.sin(t*9),0,-.35),R_=(-1.95,0,.10),kopf=(-.04,.05*math.sin(t*5),.06),hop=.08*abs(math.sin(t*6)));mimik(H['F'],i,t,redet(t),1.,1.05,(.1*math.sin(t*2),0),.016)
runde(h0);txt('7 STELLEN FREI!',.46,3.3,'#ffffff',T(0,Y+1.31,4.25),None,FT);g=G();g.box((0,.10,4.25),(3.9,.14,.95),'matte','#ff2f7d',.08);g.box((0,.14,4.25),(4.05,.12,1.10),'gold','#ffc64a',.08);[g.tube([(s*1.75,.18,1),(s*1.75,.18,4)],.07,'wood','#8a5a2c',10) for s in(-1,1)];ob(g.mesh('ban'),T(0,Y+1.30,0))
for k in range(20):
    s=1 if k%2 else -1;x=s*RR.uniform(.95,1.4)*(1+k*.10);y=Y+RR.uniform(-1.0,.6)+k*.13;J=(human if k<4 else (lambda _,*a,**q:fern(*a,**q)))(None,*PAL[(k*3+1)%10],long=k%4 in(0,1),hat=k%5==4);ph=RR.random()*6;runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.1,.26),k=k:jubel(J,i,t,(x,y,1),-.2*x,ph,h,4.6,m=J if k<4 else None))
HOOK.append(konfetti((0,Y,2),(12,8,8),380,3,1.3))
fahrt(lambda u:(lerp((.5,Y-6.8,2.3),(-.2,Y-5.0,2.75),sm(0,1,u)),lerp((0,Y,3.1),(0,Y,3.15),u)),28)
