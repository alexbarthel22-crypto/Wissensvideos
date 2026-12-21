EXPO=.15
himmel(hx('#1d6fc9'),hx('#6fb7ee'),hx('#ffe0b8'),.42,2.45,(1.,.80,.56),5.2,stren=.85,glow=(1.,.8,.55),cl=(1.25,1.15,1.05),cl2=(.62,.70,.86))
insel();meer();platz();laternen()
dorf(signs=(0,-90),rs=42);gras((0,-95),34,1.3)
strand((-2.35,-.8),20,4,lambda x,y:abs(x)<11);strand((-.8,3.9),46,8)
for x,y,s,r_ in((-8.5,-119,1.25,.4),(8.6,-121,1.1,2.8),(-12.5,-114,1.35,1.2),(13,-113,1.3,2.)):ob(palm(8,int(x+20)),T(x,y,hoehe(x,y)-.1,0,0,r_,s))
b=boat()
for i in range(n+1):t=i/FPS;key_=0
for x,y,a in((60,-190,.4),(-85,-180,2.6)):ob(b,T(x,y,-.25,0,0,a,1.3))
PE=[('#f0b98d','#4a2a17','#ff5d8f','#2f6fb5',True,-1.2,-92,0),('#c98a5c','#1c120d','#2fb5a8','#f2e6cf',False,.9,-78,math.pi),('#f5c9a3','#f2cf72','#ffd23f','#c84f6b',True,-.6,-64,math.pi)]
for k,(a,h,s,p,l,x,y,d) in enumerate(PE):
    J=human(None,a,h,s,p,l,hat=k!=1)
    for i in range(-1,n+1):t=i/FPS;walk(J,i,t+k,(x,y+(-1 if d==0 else 1)*1.3*t,1),d)
fahrt(lambda u:(catm([(0,-158,2.2),(0,-146,3.4),(-1.5,-131,10),(-3,-116,21),(-4,-100,31)],u),catm([(0,-60,7),(0,-60,8),(0,-50,8),(0,-35,7),(0,-15,7)],u)),25)
