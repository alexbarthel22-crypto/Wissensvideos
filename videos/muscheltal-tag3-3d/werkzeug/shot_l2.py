exec(open(HIER+'/gemein3.py').read());KOKOS[0]=True
tag(-2.3,.5);insel();meer();kplatz();dorf(keep=lambda x,y:y<30 and abs(x)<100,H=[kokoshuette(k) for k in(1,2,3)]);RR=random.Random(9)
for k in range(58):   # Platz und Steg voller Leute: rennen, tanzen, jubeln
    J=fern(*PAL[k%10],long=k%2==0,hat=k%4==0,scale=RR.uniform(.9,1.06));ph=RR.random()*6
    if k<24:
        s=1 if k%2 else -1;x=s*RR.uniform(.4,1.9);y=-104+k*2.4;v=RR.uniform(2.4,3.6);runde(lambda i,t,J=J,x=x,y=y,v=v,s=s,ph=ph:walk(J,i,t+ph,(x,y+s*v*t,1),math.pi if s>0 else 0,2.5,.85))
    else:x=RR.uniform(-16,16);y=RR.uniform(-41,-16);runde(lambda i,t,J=J,x=x,y=y,ph=ph,h=RR.uniform(.1,.36),s=RR.uniform(3.6,5.2):jubel(J,i,t,(x,y,1),.5*math.sin(ph),ph,h,s))
for k,(x,y,v,c,p) in enumerate(((-.2,-100,8.,'#ff4f86',4),(.5,-88,7.,'#24c08a',5),(-.9,-62,-6.5,'#ffc23a',7))):
    S_=ob(scooter(c));J=fern(*PAL[p],long=k==1);a=math.pi if v>0 else 0
    def f(i,t,S_=S_,J=J,x=x,y=y,v=v,a=a):key(S_,i,T(x,y+v*t,1,0,0,a));key(J['root'],i,T(x,y+v*t+(-.18 if v>0 else .18),1.16,0,0,a));key(J['armL'],i,T(-.185,0,1.05,-1.2));key(J['armR'],i,T(.185,0,1.05,-1.2));key(J['legL'],i,T(-.09,0,.62,.12));key(J['legR'],i,T(.09,0,.62,-.12));key(J['head'],i,T(0,0,1.2,-.05))
    runde(f)
for k in range(5):D=pelztier('hund','steh',.3,None,k%2,3+k) if k<2 else None;D and runde(lambda i,t,D=D,k=k:lauf(D,i,t,(1.4-2.6*k,-101+6*k+3.*t,1),math.pi,9.5))
HOOK.append(konfetti((0,-60,1),(40,90,24),1300,5,1.6))
BU=[(.1,(-15,14,38),'#ff4f9a',11,90),(.7,(15,16,41),'#ffc23a',12,90),(1.3,(-19,16,44),'#4fd8ff',11,90),(1.9,(17,14,38),'#a46bff',11,90)];FW=feuerwerk(BU);fo=ob(FW(-9))
def fwh(f):
    old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
HOOK.append(fwh)
fahrt(lambda u:(catm([(.3,-109,2.6),(.1,-103,3.4),(-.3,-92,6.),(0,-80,12.)],u),catm([(0,-85,3.0),(0,-78,3.2),(0,-55,3.6),(0,-25,5.)],u)),22)
