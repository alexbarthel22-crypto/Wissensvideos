exec(open(HIER+'/gemein4.py').read())
tag(-2.45,.62,4.8);insel();meer();CX,CY=0,-103.5;strand((-2.3,-.9),10,4,lambda x,y:abs(x)<16)
dorf(keep=lambda x,y:-84<y<-50 and abs(x)<60 and abs(x)>9,H=[kokoshuette(k) for k in(4,5)])
ZE=[(-7.4,CY+5.2,.02,1),(7.4,CY+5.4,.42,2),(-6.9,CY+13,.75,2),(6.9,CY+13,1.08,1),(CX,CY,1.53,0),(-14,CY+9,1.7,0),(14,CY+9,1.95,1)]
for x,y,t0,k in ZE:lande(x,y,t0,k,st=16)
schildf('@'+NEU[2],.35,CY-3.6,1.88,.98,w=2.7);schildf('@'+NEU[3],-7.0,CY+1.6,.45,1.2);schildf('@'+NEU[4],7.0,CY+1.6,.85,1.2)
wiese(0,CY-2.6)
TR=[t0+.4 for _,_,t0,_ in ZE]
HOOK.append(konfetti((0,CY-1,2),(12,7,9),300,8,1.4))
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,TR[4:5],.22)+beben(t,TR,.04);return (weich([(.7,CY-10.9,2.0),(.4,CY-10.2,2.1),(-.15,CY-9.8,2.4)],u)+b,weich([(-.5,CY,3.3),(-.2,CY,3.5),(-.2,CY,2.75)],u)+b*.5)
fahrt(kf,24)
