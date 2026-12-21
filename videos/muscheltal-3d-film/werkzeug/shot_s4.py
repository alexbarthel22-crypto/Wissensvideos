EXPO=.2
himmel(hx('#3f78c8'),hx('#ffc79a'),hx('#ffd79a'),.24,-.62,(1.,.70,.40),6.5,size=.03,stren=.8,glow=(1.,.75,.4),cl=(1.3,1.,.8),cl2=(.75,.62,.72))
insel();platz();gras((0,-52),4,1.) if 0 else None
J=capybara();r=random.Random(2)
def bl(t):return max(max(0,1-abs(t-b)/.09) for b in(1.05,2.9))
for i in range(-1,n+1):
    t=i/FPS;key(J['root'],i,T(0,-36.5,1.0,0,0,.28));key(J['body'],i,T(0,0,0,s=(1+.008*math.sin(t*2.6),1,1+.010*math.sin(t*2.6))))
    a=sm(.5,1.5,t)-sm(2.4,3.3,t);key(J['head'],i,T(0,-.24,.92+.006*math.sin(t*2.6),.04+.05*a+.012*math.sin(t*8)*(t>1.9),.09*a,-.40*a+.52))
    for k in(0,1):
        s=(-1,1)[k];tw=max(0,1-abs(t-(.45 if k else 2.1))/.12);key(J['ohr%d'%k],i,T(s*.135,.07,.175,-.25-.4*tw,s*(.35+.35*tw),0));e=(s*.138,-.175,.095);b=bl(t);key(J['lid'][k],i,T(e[0]-(0 if b>.05 else s*.03),e[1],e[2],s=1 if b>.05 else .5) if 0 else T(*e,s=(1,1,1) if b>.3 else (.4,.4,.4)))
licht((-1.6,-39.2,2.6),45,(1.,.82,.62),.6)
PM=palm(8,2)
ob(PM,T(-9,-20,1,0,0,1,1.1));ob(PM,T(10,-15,1,0,0,2.4,1.2))
fahrt(lambda u:(lerp((-.75,-39.0,1.95),(.15,-38.6,2.03),sm(0,1,u)*.8+u*.2),lerp((.17,-36.95,1.97),(.13,-36.95,2.04),u)),52,dof=(2.6,lambda t:1.95-.09*t))
