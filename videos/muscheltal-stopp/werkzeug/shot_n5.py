exec(open(HIER+'/gemein4.py').read())
tag(-2.4,.62,4.8);insel();meer();Y=-101.7;dorf(keep=lambda x,y:-97<y<-50 and abs(x)<62,H=[kokoshuette(k) for k in(4,5)]);HG=[kokoshuette(k) for k in(1,2,3)]
XS=[-15.6,-9.4,-3.2,3.0,9.2,15.4];ORD=[9,5,0,2,1,6]
for k,x in enumerate(XS):
    if k<4:ob(HG[k%3],T(x,Y,1,0,0,.0));b,t=schild('@'+NEU[ORD[k]],FI,w=2.9);M=T(x+.35,Y-3.7,1,0,0,0,1.12);ob(b,M);ob(t,M@T(0,-.06,.72,math.pi/2))
    else:lande(x,Y,(.75,9.)[k-4],k);schildf('@'+NEU[ORD[k]],x+.35,Y-3.7,(1.12,9.3)[k-4],1.12,w=2.9)
wer=0
for k,x in enumerate(XS[:5]):
    for s in((0,) if k%2 else (0,1)):
        J=human(None,*PAL[(k*3+s*4+1)%10],long=(k+s)%2==0,hat=(k==1));ph=k*1.3+s;xx=x-1.85-.75*s;yy=Y-3.9+.35*s;runde(lambda i,t,J=J,xx=xx,yy=yy,ph=ph,k=k:jubel(J,i,t,(xx,yy,1),.12-.05*k,ph,.12,4.6+.2*k,m=J))
D=pelztier('hund','steh',.5,None,0,3);runde(lambda i,t:leben(D,i,t,(-4.2,Y-5.1,1),.3,0,1.05,.15))
K=pelztier('katze','sitz',.45,None,0,63);runde(lambda i,t:leben(K,i,t,(4.9,Y-4.9,1),-.1,1,1.05,.05))
wiese(-9,Y-2.8,4,22);wiese(0,Y-2.8,5,22);wiese(9,Y-2.8,6,22);HOOK.append(konfetti((0,Y-2,2),(16,7,9),320,8,1.4))
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,(1.15,),.06);x=zw(-3.3,2.7,sm(0,1,u)*.35+u*.65);return (Vector((x,Y-11.9,2.35))+b,Vector((x+.35,Y,2.35))+b*.5)
fahrt(kf,24)
