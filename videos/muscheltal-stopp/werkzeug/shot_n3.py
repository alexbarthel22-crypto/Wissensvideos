exec(open(HIER+'/gemein4.py').read())
tag(-2.45,.62,4.8);insel();meer();strand((-2.3,-.9),10,4,lambda x,y:abs(x)<9)
dorf(keep=lambda x,y:y<-50 and abs(x)<50 and abs(x)>8,H=[kokoshuette(k) for k in(4,5)]);V_=3.3;Y0=-93.;yt=lambda t:Y0-V_*t
ZE=[(-1.7,.10,0),(1.9,.55,1),(-1.5,.95,2),(1.6,1.32,0),(-1.8,1.72,1),(1.5,2.10,2),(-1.5,2.48,0),(1.7,2.82,1),(-1.6,3.2,2),(1.6,3.6,0)];TR=[a for _,a,_ in ZE]
for q,(x,a,k) in enumerate(ZE):
    lande(x*1.05,yt(a)+3.7,a-.36,k,.80,13,.36,14,rz=.1*x);q%2==0 and schildf('@'+NEU[(q+5)%10],-x*1.5,yt(a)+2.6,a+.05,1.0)
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,TR,.07);y=yt(t);return (Vector((.35*math.sin(t*1.3),y-3.25-.35*u,1.85+.25*u))+b,Vector((.1*math.sin(t*4.2),y,2.35))+b*.5)
fahrt(kf,22)
