exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.35,.5);insel();meer();platz();laternen();dorf(signs=(0,-88),rs=34,keep=lambda x,y:abs(x)<50 and y<-40);gras((0,-86),26,1.6,4);V0=4.6
def lf(p,x,y,ph,hat=0,long=0,sp=V0,amp=.95):
    J=human(None,*PAL[p],long=bool(long),hat=bool(hat));m=mund(J)
    def f(i,t):
        walk(J,i,t*.62+ph,(x,y-sp*t,1+.10*abs(math.sin(t*9+ph))),0,3.1,amp);key(J['body'],i,T(0,0,0,.16,0,.09*math.sin(t*14+ph)))
    runde(f)
lf(0,-.55,-84,0,1,1);lf(1,.6,-83.4,.5);lf(5,-1.9,-80.6,.3,0,1);lf(4,1.75,-80.6,.8,1);lf(6,0,-79.4,.2)
for p,x,y,c,ph in((2,-1.25,-83.2,'#24c08a',0),(3,1.45,-84.2,'#ff8c42',1)):
    s=ob(scooter(c));J=human(None,*PAL[p],hat=p==3,long=p==2);m=mund(J)
    def f(i,t,s=s,J=J,x=x,y=y,ph=ph):
        X=x+.18*math.sin(t*2.6+ph);yy=y-(V0+.5)*t;key(s,i,T(X,yy,1,0,.06*math.sin(t*2.6+ph),0));key(J['root'],i,T(X,yy+.10,1.17,0,.06*math.sin(t*2.6+ph),0));key(J['armL'],i,T(-.185,0,1.05,-.72,-.06));key(J['armR'],i,T(.185,0,1.05,-.72 if p==2 else -2.6-.2*math.sin(t*12),.06));key(J['legL'],i,T(-.05,0,.62,.12));key(J['legR'],i,T(.05,0,.62,-.16))
    runde(f)
D=pelztier('hund','steh',.45,None,1,5);C2=quad(None,'#9a6a3f','capy')
def tt(i,t):lauf(D,i,t,(.05+.1*math.sin(t*3),-85.3-V0*t,1),0,19,1.05,.95);trot(C2,i,t*1.5,(1.0,-81.3-V0*t,1),0)
runde(tt)
fahrt(lambda u:((.5-1.0*u,-89.6-V0*(n-1)/FPS*u,1.25+.3*u),(0,-84-V0*(n-1)/FPS*u,1.95)),27)
