EXPO=.1
himmel(hx('#3a5fb0'),hx('#ff9e86'),hx('#ffc26b'),.085,.10,(1.,.62,.30),4.2,size=.012,stren=.95,glow=(1.,.62,.25),cl=(1.3,.78,.55),cl2=(.55,.38,.58),clouds=.47,ge=1.6)
insel();meer(.8,near=(4,6,(-90,-460,-.1),1.0));platz();dorf(keep=lambda x,y:y<-40)
strand((-2.6,-.6),34,4,smin=1.1,smax=1.7);strand((-.6,.3),8,5);strand((2.8,3.68),8,6)
b=boat();B=ob(b)
for i in range(-1,n+1):t=i/FPS;key(B,i,T(14+t*1.2,-272,-.25+.18*math.sin(t*1.6),.03*math.sin(t*1.3),.05*math.sin(t*1.1),.25,1.35))
HD=1.0;CX,CY=math.cos(HD),math.sin(HD);DM=delfin();W=-.25;rr=random.Random(3);g=G();g.ell((0,0,0),(.05,.05,.06),'spray','#fff',8);TR=g.mesh('tropfen')
for t0,x,y,L,H,D_,s in((-.1,-2.2,-331,10,2.9,1.35,1.3),(.3,1.9,-326,9.5,2.5,1.3,1.2),(1.05,1.0,-314,9.5,2.8,1.3,1.25),(1.95,-2.6,-303,10,3.1,1.35,1.3),(2.3,1.6,-298,9.5,2.6,1.3,1.2)):
    o=ob(DM)
    for i in range(-1,n+1):
        u=(i/FPS-t0)/D_
        if -.4<u<1.4:z=W+H*(1-(2*u-1)**2);an=math.atan2(-4*H*(2*u-1),L);key(o,i,T(x+L*(u-.5)*CX,y+L*(u-.5)*CY,z,rz=HD)@T(ry=an,s=s)@T(rz=math.pi))
        elif i<0 or abs(u-1.4)<.1:key(o,i,T(x,y,-20))
    for q,xx in((0.06,-.5),(.97,.5)):
        for k in range(46):
            d=ob(TR,T(0,0,-30));v=Vector((rr.gauss(.6 if q<.5 else .3,1.1),rr.gauss(0,1.1),rr.uniform(1.8,5.2)));s0=rr.uniform(.5,2.1);ts=t0+q*D_+rr.uniform(-.05,.1);a=int(ts*FPS)
            for i in range(a-1,a+27):
                w=i/FPS-ts;key(d,i,T(x+L*xx*CX+v.x*w,y+L*xx*CY+v.y*w,W+v.z*w-4.9*w*w if w>=0 else -30,s=s0))
fahrt(lambda u:(catm([(-1.5,-350,1.5),(-1,-337,1.6),(-.5,-324,1.8),(0,-311,2.4),(0,-298,4.2)],u),catm([(-.5,-250,6),(0,-230,7),(0,-160,10),(0,-60,16)],u)),32)
