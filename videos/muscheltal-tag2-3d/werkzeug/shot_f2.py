exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.35,.5);insel();meer();platz();laternen();dorf(signs=(0,-85),rs=40,keep=lambda x,y:abs(x)<50 and y<-40);gras((0,-80),24,1.2,4);V0=6.2;SC=[]
for k,(p,x,y,c) in enumerate(((0,-.55,-76.5,'#ff4f86'),(4,.95,-75.2,'#24c08a'),(2,-1.6,-73.6,'#ffc21f'),(3,.2,-72.4,'#4d8bff'),(6,1.6,-71.6,'#a46bff'))):
    s=ob(scooter(c));J=human(None,*PAL[p],hat=k%2==0,long=p in(0,2));m=mund(J)
    def f(i,t,s=s,J=J,x=x,y=y,k=k):
        X=x+.22*math.sin(t*2.2+k*1.4);yy=y-V0*t-[.9,.2,1.4,.5,0][k]*sm(.5,3.4,t)*1.2;a=.10*math.cos(t*2.2+k*1.4);w=.06*math.sin(t*2.2+k);key(s,i,T(X,yy,1,0,w,a));key(J['root'],i,T(X,yy+.10,1.17,0,w,a));key(J['body'],i,T(0,0,0,.10));key(J['armL'],i,T(-.185,0,1.05,-.82,-.06));u=k in(0,2);key(J['armR'],i,T(.185,0,1.05,-2.7-.2*math.sin(t*12) if u else -.82,.06));key(J['legL'],i,T(-.05,0,.62,.12));key(J['legR'],i,T(.05,0,.62,-.16));key(J['head'],i,T(0,0,1.2,-.08,.08*math.sin(t*3+k),0))
    runde(f)
D=pelztier('hund','steh',.5,None,0,5);H_=pelztier('hase','sitz',.4,None,0,45)
runde(lambda i,t:(lauf(D,i,t,(.25+.12*math.sin(t*3),-78.2-V0*t-.6*t,1),0,21,1.1,1.),leben(H_,i,t*1.4,(-1.15,-77.6-V0*t-.5*t,1),0,0,1.05,.30)))
HOOK.append(konfetti((0,-90,1),(9,40,6),420,3,.9))
fahrt(lambda u:((1.1-1.9*u,-81.4-(V0+.22)*(n-1)/FPS*u,1.15+.5*sm(.4,1,u)),(-.1,-76-(V0+.25)*(n-1)/FPS*u,1.75)),22)
