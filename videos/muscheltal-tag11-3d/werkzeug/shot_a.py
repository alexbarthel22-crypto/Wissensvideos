exec(open(HIER+'/vorspann8.py').read())
# a1: Ball trifft den Mond, der wie ein Luftballon davonzischt; a9: dieselbe Szene davor (nahtlose Schleife). t=0 = Bild 0 von a1
T3=n/FPS if SHOT=='a9' else 0.;EXPO=.34;nachtstrand();R0=9.5;MO=mondkugel(R0);P0=Vector((9.5,96,34.));TH=.20;TP_=1.72;J=cappy11(dicht=1.7);TI_,TA=teetisch(WU,T(.50,-.42,hl(.5,-.4),s=.80));LO=loeffel(WU);DA=lambda i,t:0;ML=licht3((2.6,4.2,4.6),330,(.80,.86,1.),1.2);licht3((-2.4,-4.4,3.0),260,(1.,.84,.64),.8);licht3((2.2,-3.6,1.7),60,(1.,.62,.72),.6)
BA=ob(nurmat(tennisball(.75),neon('#cdf02a',.9)),None,WU);TR=ob(bpy.data.meshes.new('tr'));TR.visible_shadow=False
KP=[(TH,P0),(.42,Vector((-6,84,31))),(.62,Vector((-17,70,40))),(.82,Vector((2,62,33.5))),(1.02,Vector((13,58,26))),(1.24,Vector((-3,56,31))),(1.48,Vector((-13,52,20))),(TP_,Vector((-9.2,50,-1.5)))]
def mp(t):
    if t<=TH:return P0+Vector((0,0,.25*math.sin(t*1.1)))
    for q in range(len(KP)-1):
        a,b=KP[q],KP[q+1]
        if t<b[0]:u=(t-a[0])/(b[0]-a[0]);p0=KP[max(0,q-1)][1];p3=KP[min(len(KP)-1,q+2)][1];p1,p2=a[1],b[1];return .5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
    return KP[-1][1]
gr=lambda t:1. if t<=TH else max(.17,1-.83*min(1,(t-TH)/(TP_-TH))**.8)
def spur_(f):
    t=f/FPS-T3;g=G();g.ell((0,0,-90),.01,'glow','#fff',5)
    if TH+.03<t<TP_+.25:
        K_=[t-.018*k for k in range(16) if TH<t-.018*k<TP_]
        if len(K_)>2:g.tube([tuple(W3@mp(s)) for s in K_],[2.1*gr(K_[0])*(1-k/len(K_))+.05 for k in range(len(K_))],'glow','#fff',10)
    old=TR.data;TR.data=nurmat(g.mesh('tr'),neon('#cfe0ff',1.6));bpy.data.meshes.remove(old)
if SHOT=='a1':HOOK.append(spur_);HOOK.append(funken(L3(P0.x,P0.y-10,P0.z),70,3,'#fff6c8',11.,TH,.9,3.,.30));HOOK.append(funken(L3(-9.2,49,.5),150,7,'#dff0ff',7.5,TP_,1.4,7.,.26));HOOK.append(funken(L3(-9.2,48,.5),70,9,'#ffffff',4.5,TP_+.03,1.2,6.,.34))
def f(i,t0):
    t=t0-T3;p=mp(t);r_=gr(t);w=max(0,t-TH);fl=.22*math.sin(t*46)*(TH+.1<t<TP_);im=.45*math.exp(-w*16)*(t>=TH);key(MO,i,W3@T(p.x,p.y,p.z,0,.0 if t<=TH else 7.*w,.0,(r_*(1+fl+.4*im),r_*(1-im),r_*(1-fl+.4*im))) if t<TP_+.05 else T(0,0,-90,s=.001))
    u=(t+.10)/(TH+.10);bp_=Vector((-3.2,-5.,4.4)).lerp(P0-Vector((0,R0,0)),max(0,u));key(BA,i,T(bp_.x,bp_.y,bp_.z,t*30) if 0<=u<1 else T(0,0,-90,s=.001))
    ML.data.energy=330 if t<TH else 120+210*max(0,1-(t-TH)/1.5)*(.6+.4*math.sin(t*50));ML.data.keyframe_insert('energy',frame=i)
    ri=1-S_(-.55,-.15,t);ph=t*5.2;sx,sy=.50+.045*math.cos(ph)*ri,-.42+.045*math.sin(ph)*ri;key(LO,i,T(sx,sy,.66,.18*math.sin(ph)*ri-.10,.18*math.cos(ph)*ri+.14))
    sp=spr('E2',t0) if SHOT=='a9' else spr('H1',t0);auf=S_(.55,.80,t);re=S_(-3.2,-2.7,t)*(1-S_(-.75,-.45,t));blk=max(auf,re);schreck=S_(1.70,1.76,t)*(1-S_(1.95,2.2,t))
    cap(J,i,t0,(-.34,.12,0),.0,maul=sp*.72,kopf=(.30*(1-blk)-.03*blk,.05*math.sin(t*1.3)*re,.10*math.sin(t*1.1)*re),lid=.40 if t>-.1 else .30,braue=.10+.35*re,blick=(0,-.5*(1-blk)),ohr=.2+1.2*S_(TH,TH+.1,t)*(1-S_(.5,.8,t)),blinz=t<-.5,hop=.0)
    I=J['root'].matrix_basis.inverted();bein(J,i,1,I@Vector((sx+.02,sy+.03,.94)),Vector((0,-1,.10)));DA(i,t)
runde(f)
kam(lambda t0:(lambda z,b:((.05-.25*(1-z),-3.55-.5*(1-z)+b*math.sin(t0*61),1.30+b*math.cos(t0*53)),(.07,0,1.78-.10*(1-z))))(S_(-3.,-.9,t0-T3) if SHOT=='a9' else 1.,.05*math.exp(-max(0,t0-T3-TH)*6)*(t0-T3>TH)),25)
