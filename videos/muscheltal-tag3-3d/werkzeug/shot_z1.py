exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.4,.42,4.8);insel();meer();kplatz();dorf(H=[kokoshuette(k) for k in(1,2,3)]);RR=random.Random(21);Y=-103.;strand((-2.3,-.9),8,4,lambda x,y:abs(x)<14)
H=human(None,'#f0b98d','#6b3518','#ff4f86','#3a78c2',long=True,wer='f1');M1=human(None,'#f0b98d','#3a2214','#3fb5f0','#f2e6cf',wer='m1')
for q,(J,x) in enumerate(((H,-.55),(M1,.55))):runde(lambda i,t,J=J,x=x,q=q:(jubel(J,i,t,(x,Y,1),-.12*x,q*1.4,.17,5.2,m=J)))
for k in range(34):
    x=RR.uniform(-1,1)*(1.6+k*.13);y=Y+1.2+k*.42;J=(human if k<5 else (lambda _,*a,**q:fern(*a,**q)))(None,*PAL[k%10],long=k%2==0,hat=k%4==0);ph=RR.random()*6;runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.1,.3),k=k:jubel(J,i,t,(x,y,1),-.1*x,ph,h,4.8,m=J if k<5 else None))
P=[pelztier('hund','steh',.45,None,0,3),pelztier('katze','sitz',.4,None,0,63),pelztier('pinguin','steh',.4,None,0,5)] if 0 else [pelztier('hund','steh',.45,None,0,3),pelztier('katze','sitz',.4,None,0,63)]
runde(lambda i,t:[leben(J,i,t,(x,Y-.7,1),0,q,1.05,.2*(q==0)) for q,(J,x) in enumerate(zip(P,(-1.4,1.4)))])
HOOK.append(konfetti((0,-80,3),(40,50,24),1200,8,1.4))
BU=[(.8+.45*q,(((q*37)%70)-35,-40+((q*23)%50),44+((q*11)%16)),['#ff4f9a','#ffc23a','#4fd8ff','#a46bff','#7ad04f'][q%5],15,110) for q in range(12)];FW=feuerwerk(BU);fo=ob(FW(-9))
def fwh(f):
    old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
HOOK.append(fwh)
fahrt(lambda u:(catm([(.25,Y-4.6,2.5),(.0,Y-5.6,2.7),(0,Y-11,6.),(0,Y-26,20.),(0,Y-52,42.),(0,Y-72,58.)],u),catm([(0,Y,2.35),(0,Y,2.6),(0,Y+8,3.),(0,Y+22,4.),(0,-62,6.),(0,-50,10.)],u)),24)
