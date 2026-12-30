exec(open(HIER+'/vorspann8.py').read())
# a1: Laterne reißt Cappy mit; e1: dieselbe Szene davor (nahtlose Schleife). Zeit t=0 = Abheben
if 1:
    T3=n/FPS if SHOT=='e1' else 0.;EXPO=.18;fest(40);B0=Vector((-.0,FY+2.2,hoehe(0,FY+2.2)));KET=_e();L_,LAT,ZR=grosslaterne('#ff9a1f',1.12,1.05);J=cappy(dicht=1.6);PL=licht((0,0,0),90,(1.,.72,.36),.4);PV=licht((0,0,0),60,(1.,.86,.72),.5)
    steig=lambda t:(0 if t<=0 else 7.6*(1-math.exp(-1.05*t))*(t/(t+.10))+.45*t)
    for q in range(3):HOOK.append(funken((B0.x+(q-1)*1.0,B0.y+.3,B0.z+.3),70,5+q,('#ffd98a','#ff9ad0','#ffe7b0')[q],1.7,.03+T3,1.0,2.,.030)) if SHOT=='a1' else None
    def f(i,t0):
        t=t0-T3;h=steig(t);sw=.12*math.sin(t*4.2)*S_(.05,.5,t);M=T(B0.x+.35*math.sin(t*1.9)*S_(0,.8,t),B0.y,B0.z+h);kr=T(0,0,GRZ+2.2)@T(0,0,0,.10*math.sin(t*3.1)*S_(.05,.6,t),sw,PI_)@T(0,0,-GRZ-2.2);W=M@kr
        if t<0:   # e1: hält die Laterne, plaudert, dann ruckt sie
            zi=.05*math.sin(t*5)+.16*max(0,math.sin((t+.62)*24))*S_(-.62,-.5,t)*S_(.0,-.1,t);W=T(B0.x,B0.y,B0.z)@T(0,0,0,0,0,PI_);LW=T(B0.x,B0.y,B0.z+zi,0,.03*math.sin(t*2),PI_);st=0.;a=S_(-1.1,-.5,t);schl=S_(-.30,-.12,t)
            haengcap(J,i,t0,W,strampel=0.,kopf=(-.16+.10*math.sin(t*3)*.3,.06*math.sin(t*2.4)*(1-schl),.16*math.sin(t*1.7)*(1-schl)),maul=max(spr('E1',t0),.9*schl),braue=.45+.55*schl,trau=.7*schl,ohr=.8+1.2*schl,lid=.42*S_(-2.6,-2.3,t)*(1-S_(-.9,-.7,t)),blinz=t<-.5,blick=(0,.5*schl),arme=(GRZ+zi,GRZ+zi))
        else:
            LW=W;sc_=S_(.02,.10,t);z=.5+.5*math.sin(t*30);haengcap(J,i,t0,W,strampel=S_(.0,.12,t)*1.25,kopf=(-.16-.05*sc_+.06*math.sin(t*9)*sc_,.10*math.sin(t*13)*sc_,.22*math.sin(t*7)*sc_),maul=max(spr('H1',t0)*1.25,.9 if t<.95 else .35),braue=1.,trau=.7,ohr=2.,lid=0,blinz=False,blick=(.25*math.sin(t*6),.5*(1-S_(.0,.10,t))-.5*S_(.9,1.1,t)))
        blatt(J,i,t0,.6+.8*(t>0));key(L_,i,LW);key(PL,i,T(B0.x,B0.y+.3,LW.translation.z+GRZ+1.2));key(PV,i,T(B0.x-.6,B0.y+3.4,B0.z+h+1.9))
    runde(f)
    def k(u):
        t0=u*(n-1)/FPS;t=t0-T3;h=steig(t);nah=S_(-3.2,-.6,t)*(1 if T3 else 1);z=S_(.95,1.25,t);b=.07*math.exp(-max(0,t)*3.2)*(t>0);v=1-S_(0,.7,t)
        d=5.3-.7*S_(.85,1.2,t)+1.9*S_(1.9,3.1,t);tx=.25*math.sin(t*1.9)*S_(0,.8,t);e=Vector((tx,B0.y+d,B0.z+1.55+h*.93-.5*z*0+.6*S_(1.9,3.1,t)));zi=Vector((tx,B0.y,B0.z+1.98+h-.12*S_(.85,1.2,t)-.9*S_(1.9,3.1,t)))
        if T3:w=1-S_(-3.9,-1.6,t);e+=Vector((-1.1*w,1.6*w,.25*w));zi+=Vector((0,0,-.10*w))
        return (e.x+b*math.sin(t*61),e.y,e.z+b*math.cos(t*53)),(zi.x+b*math.sin(t*47),zi.y,zi.z)
    fahrt(k,25)
