from cappy3d import *
exec(open(HIER+'/gemein4.py').read())
tag();insel(paths=False);meer()
AR=[dict(maul=1.25,braue=.9,trau=.7,kopf=(-.12,0,.0)),dict(maul=.0,braue=-1.,lid=.28,kopf=(.10,0,0)),dict(maul=.45,braue=.5),dict(maul=.8,gang=1.,braue=-.7,kopf=(0,0,.25))]
for q,k in enumerate(AR):
    J=cappy(frucht=q==2,blatt=True,dicht=.5)
    for i in range(-1,n+1):cap(J,i,.3,((q%2)*1.5-.75,-103-(q//2)*0-(0 if q<2 else 0),1.+(0 if q<2 else 0)+(1.55 if q<2 else 0)),.45*(-1 if q%2 else 1)*(1 if q<3 else 3),blinz=False,**k)
fahrt(lambda u:((0,-109.6,2.6),(0,-103,2.05)),40)
