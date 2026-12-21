EXPO=.2
himmel(hx('#2473cc'),hx('#7cc0f2'),hx('#ffe2b8'),.5,-2.35,(1.,.82,.60),5.,stren=.9,glow=(1.,.85,.6),cl=(1.25,1.18,1.1),cl2=(.62,.70,.86),clouds=.5)
insel();meer();platz();laternen();dorf(signs=(0,-85),rs=46,keep=lambda x,y:abs(x)<50 and y<-30);gras((0,-92),30,2.0,4)
strand((-1.9,-1.25),4,3)
def geht(kw,x,y0,d,ph,sp=1.25,**k):
    J=human(None,*kw,**k)
    for i in range(-1,n+1):t=i/FPS;walk(J,i,t+ph,(x,y0+(-1 if d==0 else 1)*sp*t,1),d+(0),sp)
    return J
geht(('#f0b98d','#5a2f18','#ff4f86','#3a78c2'),-.75,-96.4,0,0,long=True,hat=True)
geht(('#c98a5c','#1c120d','#22b0a4','#f2e6cf'),.45,-96.8,0,.5)
geht(('#f5c9a3','#f2cf72','#ffd23f','#c84f6b'),1.5,-86,0,.2,long=True)
geht(('#e8ab7c','#2b1a10','#6f58d9','#3b4a5a'),-1.55,-104.5,math.pi,.7)
D=quad(None,'#c98548','dog');K=quad(None,'#9a6a3f','capy')
for i in range(-1,n+1):t=i/FPS;trot(D,i,t,(-1.6+.1*math.sin(t*2),-95.9-1.25*t,1),.08*math.sin(t*2));trot(K,i,t*.8,(1.35,-95.5-1.25*t,1),-.06*math.sin(t*2))
fahrt(lambda u:(catm([(1.5,-109.6,1.62),(1.2,-108.4,1.66),(.7,-107.2,1.8),(.2,-106.4,2.15)],u),catm([(-.35,-96,2.75),(-.3,-94,2.85),(-.1,-90,3.4),(0,-75,6.4)],u)),36,dof=(4.5,lambda t:12.4-2.0*t))
