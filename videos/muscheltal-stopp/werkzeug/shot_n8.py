exec(open(HIER+'/gemein4.py').read())   # „Da fällt was Rundes – eine MELONE?“ – nein, wieder eine Kokos-Hütte
tag(-2.45,.62,4.8);insel();meer();Y=-103.5;strand((-2.3,-.9),10,4,lambda x,y:abs(x)<16);dorf(keep=lambda x,y:y<-50 and abs(x)<60 and not(abs(x-1.3)<8 and y<-90),H=[kokoshuette(k) for k in(4,5)])
T0,TL=.95,4.20;EX,EY=1.35,Y;W_,D_=HT[0]
for o,dz in((ob(W_),0),(ob(D_),0)):
    for i in range(-1,n+1):
        t=i/FPS;u=max(0,min(1,(t-T0)/(TL-T0)));w=t-TL;q=1-(1-u)**1.0;v=u**1.35
        x,y,z=zw(8.5,EX,v),zw(Y+38,EY,v),1+33*(1-u**1.55)
        if w>0:z=1+.55*abs(math.sin(w*9))*math.exp(-w*5);x,y=EX,EY
        sq=1-.16*math.sin(min(1,max(0,w)/.16)*math.pi) if 0<w<.16 else 1
        key(o,i,T(x,y,z,2.6*math.sin(u*math.pi)*(1-u)*2.2,1.8*math.sin(u*math.pi)*(1-u)*2,0,1.)@Matrix.Diagonal((2-sq,2-sq,sq,1)) if t>=T0 else T(0,0,-90))
staub(EX,EY,TL-.02,20);schildf('@'+NEU[7],EX-.1,EY-3.3,TL+.22,1.05,w=2.7);wiese(EX,EY-2.4,6,18)
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,(TL,),.20);return (Vector((.0,Y-11.2,1.9))+b,Vector((.0,Y,4.1))+b*.5)
fahrt(kf,23)
