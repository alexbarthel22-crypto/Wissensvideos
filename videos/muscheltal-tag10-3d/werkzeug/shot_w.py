exec(open(HIER+'/vorspann8.py').read())
luft(34);L_,LAT,ZR=grosslaterne('#ff9a1f',1.0,.9 if SHOT=='w2' else 1.45);J=cappy(dicht=1.8);P=LUFT;PL=licht((P.x,P.y-.4,P.z+GRZ+1.),110,(1.,.72,.36),.4);PV=licht((P.x-1.2,P.y-3.0,P.z+2.2),120,(1.,.86,.74),.8)
if SHOT=='w1':   # der Wunschzettel klappt auf
    TZ=WO('W1','dass')-.22;Z,ZO=zettel(['ALLE sollen','an Silvester','da sein!'],1.62,1.12,'Cappys Wunsch')
    def f(i,t):
        W=T(P.x,P.y,P.z+.12*math.sin(t*1.7))@T(0,0,GRZ+2)@T(0,0,0,.04*math.sin(t*1.5),.05*math.sin(t*1.3),.06*math.sin(t))@T(0,0,-GRZ-2);key(L_,i,W);w=t-TZ;a=0 if w<0 else 1-math.exp(-w*7)*math.cos(w*13);key(Z,i,W@T(0,-.80,ZR+.02,.10*math.sin(t*3)-1.5*(1-min(1.15,a)),0,0,(1,1,max(.05,min(1.08,a)))))
        lo=S_(TZ-.1,TZ+.15,t)*(1-S_(WO('W1','da')+.2,WO('W1','da')+.4,t));haengcap(J,i,t,W,strampel=.35,maul=spr('W1',t),kopf=(-.05-.42*lo,.08*math.sin(t*2),.14*math.sin(t*1.8)),braue=.7,trau=.35,ohr=1.,blick=(0,.8*lo));blatt(J,i,t,.7)
    runde(f);fahrt(lambda u:(lambda z:((.25,P.y-5.6+.35*z,P.z+2.2),(0,P.y,P.z+2.28)))(u),25)
if SHOT=='w2':   # Moment …
    TM=WO('W1','fliegt')
    def f(i,t):
        z=S_(TM-.1,TM+.35,t);W=T(P.x+.25*math.sin(t*2.3),P.y,P.z+.12*math.sin(t*3))@T(0,0,GRZ+2)@T(0,0,0,-.10*z,(.13+.05*math.sin(t*8))*z,.10*math.sin(t*2))@T(0,0,-GRZ-2);key(L_,i,W);v=S_(.05,.25,t)*(1-z)
        haengcap(J,i,t,W,strampel=.15+1.1*z,maul=max(spr('W1',t),.2*z),kopf=(-.05,.32*v,.55*v*math.sin(t*5)*0+.35*math.sin(t*3.4)*z),braue=.2+.8*z,trau=.8*z,ohr=.5+1.4*z,lid=.30*v,blinz=False,blick=(.8*math.sin(t*4)*(v+.4*z),0));blatt(J,i,t,.7+.6*z)
    runde(f);fahrt(lambda u:(lambda t:((.3*math.sin(t),P.y-4.3+1.0*S_(.0,.5,t)-1.3*S_(TM,TM+.6,t),P.z+1.75),(0,P.y,P.z+1.55+.12*S_(TM,TM+.6,t))))(u*(n-1)/FPS),25)
