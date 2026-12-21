EXPO=.3;NIGHT[0]=1.
himmel(hx('#050a26'),hx('#14235c'),hx('#4a3a86'),.6,2.6,(.55,.68,1.),.55,size=.03,stren=.55,glow=(.2,.25,.5),cl=(.32,.3,.55),cl2=(.07,.08,.2),clouds=.5,stars=2.4,ge=.0)
insel();meer(.35);platz();laternen();dorf(keep=lambda x,y:y>-75);strand((.3,2.8),20,3)
for k in range(24):
    a=k/24*math.tau+.13
    if math.sin(a)<.5:licht((40.5*math.cos(a),40.5*math.sin(a),4.9),170,(1.,.62,.28),.25)
for x,y,z,e,c in((0,-9,6,900,(1.,.62,.32)),(-9,-9,6.5,900,(1.,.5,.55)),(9,-9,6.5,900,(1.,.5,.55)),(-22,-13,3,900,(1.,.66,.36)),(22,-13,3,900,(1.,.66,.36)),(0,-6,24,300,(1.,.8,1.)),(-19,-17,2.2,220,(.4,.85,1.)),(19,-17,2.2,220,(.4,.85,1.))):licht((x,y,z),e,c,.8)
RR=random.Random(3);PAL=[('#f0b98d','#5a2f18','#ff4f86','#3a78c2'),('#c98a5c','#1c120d','#22b0a4','#f2e6cf'),('#f5c9a3','#f2cf72','#ffd23f','#c84f6b'),('#e8ab7c','#2b1a10','#6f58d9','#3b4a5a'),('#8a5a3a','#140d0a','#ff8c42','#2f4f8a')]
for k in range(26):
    J=human(None,*PAL[k%5],long=k%2==0,hat=k%3==0);x=RR.uniform(-15,15);y=RR.uniform(-37,-24);ph=RR.random()*6
    if abs(x)<1.5:x+=3
    for i in range(-1,n+1):
        t=i/FPS;j=abs(math.sin(t*4.2+ph))*(.22 if k%3 else .06);key(J['root'],i,T(x,y,1+j,0,0,math.pi+RR.uniform(0,0)+.5*math.sin(ph)))
        a=2.7+.25*math.sin(t*8+ph);key(J['armL'],i,T(-.185,0,1.05,-a,.25));key(J['armR'],i,T(.185,0,1.05,-a if k%2 else -.4,-.25))
BU=[(.25,(-15,22,42),'#ff4f9a',12,110),(.7,(14,26,47),'#ffc23a',13,120),(1.25,(-3,30,55),'#4fd8ff',14,120),(1.8,(19,20,38),'#a46bff',11,100),(2.3,(-21,24,38),'#6bff8a',12,110),(2.8,(20,30,40),'#ffc23a',15,130),(3.35,(-23,24,42),'#ff5a4a',12,110),(3.8,(23,28,37),'#ff4f9a',13,120),(4.4,(-17,28,36),'#4fd8ff',14,120),(4.9,(-19,24,44),'#ffc23a',12,110),(5.4,(19,24,44),'#a46bff',13,120),(5.9,(0,30,56),'#ff7ac0',15,130)]
FW=feuerwerk(BU);fo=ob(FW(-9))
def fwh(f):
    old=fo.data;fo.data=FW(f/FPS);bpy.data.meshes.remove(old)
HOOK.append(fwh)
for t0,p,c,r,k in BU:
    l=licht((p[0],p[1]-4,p[2]-4),0,C(c),2.)
    for dt,e in((-.05,0),(.05,60000),(.5,30000),(1.5,0)):l.data.energy=e;l.data.keyframe_insert('energy',frame=int((t0+dt)*FPS))
fahrt(lambda u:(catm([(-9,-61,7),(-6,-58,8),(-2.5,-55,9.5),(0,-53,11)],u),catm([(0,0,15),(0,0,17),(0,0,20),(0,0,21.5)],u)),21)
TX=_e(None,co);m,N0,b_,_=newmat('titel');b_.inputs['Base Color'].default_value=(1.,.60,.14,1);b_.inputs['Metallic'].default_value=1;b_.inputs['Roughness'].default_value=.2;b_.inputs['Emission Color'].default_value=(1.,.42,.06,1);b_.inputs['Emission Strength'].default_value=.5
ob(text('MUSCHEL-TAL',FT,1.7,.22,6.75,'#fff',m,.045),None,TX)
for i in range(-1,n+1):
    t=i/FPS;u=min(1,max(0,(t-2.5)/.55));s=0.001 if u<=0 else max(.001,1+2.7*(u-1)**3+1.7*(u-1)**2);key(TX,i,T(0,3.35,-10,(1-u)*-1.2,.10*math.sin((t-2.5)*1.3)*(u>=1),0,s))
for x,y,z,e in((-4,6,-6,700),(4.5,1,-5.5,450)):
    l=licht((0,0,0),e,(1.,.9,.78),.8);l.parent=co;l.location=(x,y,z)
