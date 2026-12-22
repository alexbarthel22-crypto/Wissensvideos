exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(-2.3,.5);insel();meer();platz();dorf(keep=lambda x,y:y>-70 and abs(x)<100);strand((.3,2.8),16,3);RR=random.Random(9);L=[]
for k in range(74):
    x=RR.uniform(-17,17);y=RR.uniform(-41,-22)
    if abs(x)<1.2:x+=2.5
    J=human(None,*PAL[k%7],long=k%2==0,hat=k%4==0,scale=RR.uniform(.9,1.06));L.append((J,x,y,RR.random()*6,RR.uniform(.1,.36),RR.uniform(3.6,5.2),RR.choice([0,0,math.pi,math.pi,2.6,3.6])))
def alle(i,t):
    for J,x,y,ph,h_,s_,a in L:jubel(J,i,t,(x,y,1),a+.4*math.sin(ph),ph,h_,s_,arme=1+(J['root'].name.__hash__()%2))
runde(alle);K=[(quad(None,c,k),x,y) for c,k,x,y in(('#c98548','dog',-1.4,-40),('#9a6a3f','capy',1.6,-38),('#e8d2b0','dog',4,-35),('#9a6a3f','capy',-5,-33))]
def tr(i,t):
    for J,x,y in K:trot(J,i,t,(x+.8*math.sin(t*1.5+x),y+1.5*t,1),math.pi+.4*math.cos(t*1.5+x))
runde(tr);HOOK.append(konfetti((0,-32,1),(44,30,20),1500,5,1.6))
BU=[(.2,(-15,14,34),'#ff4f9a',10,90),(.75,(15,16,37),'#ffc23a',11,90),(1.4,(-19,16,40),'#4fd8ff',11,90),(2.0,(19,14,33),'#a46bff',10,90),(2.7,(-12,20,43),'#ffc23a',12,90),(3.6,(-17,15,36),'#ff4f9a',11,90),(4.1,(16,16,40),'#4fd8ff',11,90),(4.6,(-3,20,46),'#ffc23a',12,90),(3.2,(12,18,42),'#6bff8a',11,90)]
FW=feuerwerk(BU);fo=ob(FW(-9))
def fwh(f):
    old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
HOOK.append(fwh)
fahrt(lambda u:(catm([(4,-49,2.6),(2.5,-46,3.8),(.5,-46,7.5),(-1.5,-49,12.5)],u),catm([(0,-30,3.8),(0,-20,6.5),(0,-8,10),(0,0,13)],u)),23)
