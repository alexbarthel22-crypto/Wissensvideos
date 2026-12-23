exec(open(HIER+'/gemein4.py').read())
tag(-2.45,.62,4.8);insel();meer();Y=-103.5;strand((-2.3,-.9),10,4,lambda x,y:abs(x)<16);dorf(keep=lambda x,y:y<-50 and abs(x)<60 and not(abs(x)<9 and y<-90),H=[kokoshuette(k) for k in(4,5)])
TL=3.50;lande(0,Y,TL-.42,0,1.,17,.42,18);schildf('@dein.name',.0,Y-3.5,TL+.10,1.18,w=2.9);wiese(0,Y-2.6,9,20)
ZE=[(-7.6,Y+4.6,3.30,1),(7.6,Y+4.8,3.48,2),(-7,Y+12,3.68,0),(7,Y+12,3.85,1),(-13.5,Y+8,4.0,2),(13.5,Y+8,4.2,0)]
for x,y,t0,k in ZE:lande(x,y,t0,k)
_k=konfetti((0,Y-1,2),(12,8,9),260,8,1.4)
HOOK.append(lambda f:_k(f) if f/FPS>TL else _k(72))
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,(TL,),.24)+beben(t,[a+.4 for _,_,a,_ in ZE],.04);return (Vector((.0,Y-10.6,2.1))+b,Vector((0,Y,3.0))+b*.5)
fahrt(kf,24)
