exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.45,.62,4.8);insel();meer();kplatz();HT=[kokoshuette(k,True) for k in(1,2,3)];HG=[kokoshuette(k) for k in(4,5)];dorf(keep=lambda x,y:-100<y<-50 and abs(x)<60 and abs(x)>9,H=HG);strand((-2.3,-.9),10,4,lambda x,y:abs(x)<16)
CX,CY=0,-103.5
def lande(x,y,t0,k,s=1.):fall(ob(HT[k][0]),T(x,y,1,0,0,0,s),t0,15,.42,.07);fall(ob(HT[k][1]),T(x,y,1,0,0,0,s),t0+.42,11,.34,.10,2.4);staub(x,y,t0+.40,14)
lande(CX,CY,.62,0);lande(-7.4,CY+5.2,1.15,1);lande(7.4,CY+5.4,1.35,2);lande(-6.9,CY+13,.35,2);lande(6.9,CY+13,.15,1)
schildf('@'+NEU[0],.22,CY-3.6,1.35,.95,w=2.9);schildf('@'+NEU[1],-7.0,CY+1.6,1.75,1.2);schildf('@'+NEU[2],7.0,CY+1.6,1.95,1.2)
A=human(None,*PAL[1],long=True);B_=human(None,*PAL[2],long=False)
runde(lambda i,t:(jubel(A,i,t,(CX-1.75,CY-3.9,1),.25,0,.05+.24*sm(1.05,1.3,t),5.2,m=A)))
runde(lambda i,t:(jubel(B_,i,t,(CX-2.75,CY-3.2,1),.45,1.5,.05+.2*sm(1.1,1.35,t),4.7,arme=2,m=B_)))
D=pelztier('hund','steh',.5,None,0,3);runde(lambda i,t:leben(D,i,t,(CX-1.45,CY-5.0,1),.35,0,1.05,.2*sm(1.,1.3,t)))
TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T(rr.uniform(-6,6),CY-rr.uniform(2.6,6.4),.99,0,0,q)) for q in range(26)]
HOOK.append(konfetti((0,CY-1,2),(12,7,9),420,8,1.4))
fahrt(lambda u:(catm([(.9,CY-10.6,2.0),(.45,CY-9.6,2.15),(-.25,CY-8.8,2.45)],u),catm([(0,CY,4.6),(-.1,CY,3.0),(-.25,CY,2.75)],sm(0,.55,u))),24)
