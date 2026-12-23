exec(open(HIER+'/gemein4.py').read());EXPO=.3
tag(-2.45,.62,4.8);insel();meer();Y=-103.5;strand((-2.3,-.9),6,4,lambda x,y:abs(x)<16)
dorf(keep=lambda x,y:-84<y<-50 and abs(x)<50,H=[kokoshuette(k) for k in(4,5)])
ZE=[(-4.6,Y+5.6,-.30,0),(4.7,Y+6.8,-.02,1),(-.2,Y+12.5,.22,2),(-8.8,Y+13,.42,1),(8.6,Y+13.6,.62,0),(-4.4,Y+18.5,.80,2),(4.6,Y+19,.98,0),(-12.5,Y+20,1.14,1),(12.2,Y+20.4,1.30,2),(0,Y+25,1.45,1),(-8,Y+27,1.6,0),(8,Y+27,1.72,2)]
for x,y,t0,k in ZE:lande(x,y,t0,k,rz=-.12*x/5)
for q,(x,y,t0) in enumerate(((-2.25,Y+4.3,.20),(2.35,Y+5.0,.50))):schildf('@'+NEU[q],x,y,t0,1.05)
TR=[t0+.4 for _,_,t0,_ in ZE]
HOOK.append(konfetti((0,Y+9,3),(12,10,9),160,8,1.4))
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,TR,.07);return (Vector((.10-.14*u,Y-3.2-1.1*sm(.1,1,u),2.0+.15*u))+b,Vector((0,Y+6,3.9-.3*u))+b*.6)
fahrt(kf,21)
