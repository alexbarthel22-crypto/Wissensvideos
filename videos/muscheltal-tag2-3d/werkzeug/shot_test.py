EXPO=.15
himmel(hx('#2473cc'),hx('#7cc0f2'),hx('#ffe2b8'),.6,-2.5,(1.,.84,.62),4.6,stren=.95,glow=(1.,.85,.6),cl=(1.25,1.18,1.1),cl2=(.62,.70,.86))
insel()
X=[('hund',0),('katze',0),('hase',0),('pinguin',0),('hund',1)]
JJ=[(pelztier(a,'sitz' if i<4 else 'steh',.6,None,v,i*20+1),i) for i,(a,v) in enumerate(X)]
for J,i in JJ:
    for f in range(-1,n+1):leben(J,f,f/FPS,((i-2)*.62,-50,1),.1*(2-i)*.6,i,1.,.05 if i==3 else 0)
fahrt(lambda u:((0,-53.6,1.75),(0,-50,1.32)),30,dof=(4,3.5))
