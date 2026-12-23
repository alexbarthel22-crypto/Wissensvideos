exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.35,.55,4.8);insel();meer();kplatz();dorf(keep=lambda x,y:y<-50 and abs(x)<62 and y>-95,H=[kokoshuette(k) for k in(1,2)]);RR=random.Random(4);Hy=-100.
H=human(None,'#f0b98d','#6b3518','#ff4f86','#3a78c2',long=True)
def h0(i,t):
    jubel(H,i,t,(0,Hy,1),0,0,.10,6.,m=H);key(H['armL'],i,T(-.185,0,1.05,-2.55-.12*math.sin(t*13),-.45));key(H['armR'],i,T(.185,0,1.05,-2.55-.12*math.cos(t*13),.45));key(H['head'],i,T(0,0,1.2,-.05+.05*math.sin(t*8),.10*math.sin(t*5),.10*math.sin(t*4)))
    mimik(H['F'],i,t,redet(t),1.,1.08,(.05*math.sin(t*3),.02),.020+.006*math.sin(t*9))
runde(h0);NM=['maria_140886','leon67u','mia.christ27','just.sophie26','lotte974','naya_15228'];NAH=[(-1.0,-99.5,8),(1.05,-99.4,2),(-1.9,-98.3,4),(1.95,-98.2,5),(-.62,-97.7,6),(.75,-97.6,3)]
for k in range(34):
    if k<6:x,y,p=NAH[k]
    else:x=RR.uniform(-1,1);y=-96.8+RR.random()*13;x*=1.8+(y+100)*.55;p=RR.randrange(10)
    J=(human if k<6 else lambda _,*a,**q:fern(*a,**q))(None,*PAL[p],long=k in(1,2,4) or k%3==0,hat=k%5==4,scale=RR.uniform(.9,1.05));ph=RR.random()*6
    if k<6:tafel(J,NM[k],FI)
    runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.12,.30),s=RR.uniform(3.8,5.2),k=k:jubel(J,i,t,(x,y,1),-.12*x+.3*math.sin(ph),ph,h,s,m=J if k<14 else None))
P=[pelztier('hund','steh',.45,None,0,3),pelztier('katze','sitz',.4,None,0,63)]
runde(lambda i,t:[leben(J,i,t,(x,Hy-1.0,1),.1,q,1.05,.2*(q==0)) for q,(J,x) in enumerate(zip(P,(-.62,.72)))])
HOOK.append(konfetti((0,-96,1),(15,10,8),560,3,1.3))
fahrt(lambda u:((.05-.25*u,Hy-1.75-2.1*sm(.35,1,u),2.40+.35*sm(.35,1,u)),(0,Hy,2.40+.12*u)),30,dof=(5.6,lambda t:1.6+2.1*sm(.7,1.9,t)))
