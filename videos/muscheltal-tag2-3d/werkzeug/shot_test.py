exec(open(HIER+'/gemein.py').read());EXPO=.2
ANZ[0]=9000;tag();insel();X=48;Y=-81
X_=[(0,True,True,.0,.0),(1,False,False,.62,.2),(5,True,False,-.62,-.35),(2,True,False,-1.2,2.4),(2,False,True,1.2,-.3)]
for p,l,h,x,a in X_:
    J=human(None,*PAL[p],long=l,hat=h);runde(lambda i,t,J=J,x=x,a=a:walk(J,i,0,(X+x,Y-5,1),a))
fahrt(lambda u:((X,Y-8.6,2.55),(X,Y,2.30)),36)
