exec(open(HIER+'/vorspann8.py').read())
# Tauziehen: b1 von der Treppe auf alle zehn, b2 von der Seite: HAU, RUCK, PLOPP
tag();insel();meer();r_,TO=torpalast();platz12(links=SHOT!='b2');F=karpfen();L_=[bewohner(x) for x in CREW];ohne=b=='x' if 0 else None
for J_,e,z in TAGS:e.scale=(1.05,)*3
def ende():return F['schwanz'].matrix_world@Vector((0,.16,0))
if SHOT=='b1':
    dorf(keep=lambda x,y:-98<y<-46 and abs(x)<60);strand((-2.4,-.75),12,6,lambda x,y:abs(x)<9);J=cappy(dicht=1.2);TA_=WO('V1','alle');licht((2.5,-8.5,6.),420,(1.,.92,.8),1.2)
    for q,(J_,e,z) in enumerate(TAGS):J_['taghoch']=.0+.10*q
    def f(i,t):
        r=.85*max(0,math.sin(t*5.2));popo(F,i,t,.8,tief=.25*r);zug(L_,F,i,t,ruck=r);cap(J,i,t,(-1.75,-13.3,1.07),PI_-.55,1.15,maul=1.1*spr('V1',t),kopf=(-.15,.06*math.sin(t*9),-.35),braue=-.8,ohr=1.5,hop=.10*abs(math.sin(t*9)),blick=(0,.2));blatt(J,i,t,1.)
    runde(f);zugleine(ende);fahrt(lambda u:((1.75-.5*u,-10.0-.2*u,3.75),(-.25,-15.6,1.62)),24)
if SHOT=='b2':
    TH=WO('V1','hau')+.05;TR=WO('V1','ruck')+.05;TP=n/FPS-1.02;licht((-9,-18,6.),900,(1.,.9,.8),2.);[x.__setitem__('taghoch',.0) for x in L_];PL=Vector((0,-.5,0))
    def f(i,t):
        r=max(math.exp(-abs(t-TH-.12)*7),math.exp(-abs(t-TR-.12)*6),S_(TP-.45,TP,t));w=t-TP
        if w<0:popo(F,i,t,1.1,tief=.55*r+.35*S_(TR,TP,t))
        else:
            u=w/1.0;y=TY-3.+ -30.*u;z=TZ+6.5*u-5.5*u*u;karp(F,i,t,T(-.2-3.*u,y,z,.35-.9*u+.0,.5*math.sin(w*5),PI_*(1-S_(.02,.34,w)),3.2),.9,16,1.,lid=0,braue=1.)
        fa=S_(0,.34,w-.04)
        if w<.04:zug(L_,F,i,t,ruck=r)
        else:
            for q,J_ in enumerate(L_):
                s=-1 if q%2==0 else 1;y=-13.2-.95*q-.28-.25*fa;v=min(1,max(0,w-.04-.02*q)/.28);h=.55*4*v*(1-v)*.5
                steh(J_,i,t,(s*(.46+.45*v),y,1.07-.50*J_['gr']*v+h),PI_+s*(.30+.25*v),(-.35*(1-v),.1*math.sin(t*9+q),0),-.46-.0*v+.28*v,J_['gr'],0,(-1.3-1.4*(1-v)*v*2+1.7*v*v,.3,0,-.3*v),(-1.3-1.4*(1-v)*v*2+1.7*v*v,.3,0,.3*v),(-.67-.8*v,.45-.3*v),(.10-1.55*v,.30),boden=False);mimik(J_['F'],i,t,dict(oh=.9),1.,1.,(0,.5),.9)
    staubstoss=lambda *a:None;runde(f);o=zugleine(ende);HOOK.append(lambda i:setattr(o,'hide_render',i/FPS>TP+.03));HOOK.append(funken((0,TY-1.,TZ),90,3,'#fff2b8',4.2,TP,.8,1.2,.07));tropfen((0,TY-1.2,TZ),TP,60,7.,3,.09,(0,-1.,.5));staubstoss((.6,-17.,1.0),TP+.25,16,1.8,6,.4,.8,.38)
    fahrt(lambda u:(lambda t:(lambda w,b:((-3.3+.4*u,-28.2-.6*w,4.9+b*math.sin(t*60)),(.25,-10.,4.1+1.5*w*(1-S_(TP+.45,TP+.8,t)))))(S_(TP,TP+.5,t),.10*math.exp(-max(0,t-TP)*6)*(t>TP)))(u*(n-1)/FPS),25)
