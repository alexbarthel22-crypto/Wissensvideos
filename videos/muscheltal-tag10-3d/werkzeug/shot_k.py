exec(open(HIER+'/vorspann8.py').read())
# Glückskeks: plumpst riesig ins Bild, bricht auf, Spruch und Glücks-Taler fliegen heraus, Cappy knuspert
EXPO=.18;fest(26,bogen_=False);GZ=hoehe(0,FY+2);WU=_e(T(0,FY+2.,GZ,0,0,PI_));W3=WU.matrix_basis.copy();TK=WO('K1','glücks')-.06;TB=WO('K1','drin')-.02;TM=WO('K1','mmmh')-.02;J=cappy(par=WU,dicht=1.6);partyhut(J['head']);KS=glueckskeks();[k.__setattr__('parent',WU) for k in KS];SP=spruch(w=1.9);SP.parent=WU;SA=1.05
for p,e_,c in(((-2.,-4.2,3.8),230,(1.,.88,.72)),((2.4,-3.6,2.4),150,(1.,.70,.80)),((0,2.2,3.2),160,(1.,.75,.40))):licht(tuple(W3@Vector(p)),e_,c,.9)
GL=licht((0,0,0),0,(1.,.80,.36),.25);GL.parent=WU;TL=[ob(taler(.17),None,WU) for _ in range(1)];HOOK.append(funken(tuple(W3@Vector((0,-1.25,2.05))),120,6,'#ffe28a',2.0,TB,1.6,1.3,.036));HOOK.append(funken(tuple(W3@Vector((0,-1.25,2.05))),70,9,'#d99a4a',1.6,TB,1.1,4.,.045));HOOK.append(konfetti((0,FY,GZ),(7,6.,6.4),110,3,.9))
def f(i,t):
    w=t-TK;fa=max(0,-w);z=2.02+(9*fa*fa*4 if fa>0 else 0);sq=.20*math.exp(-max(0,w)*7)*math.cos(max(0,w)*21) if w>=0 else -.12;b=t-TB;kn=max(0,b);au=1-math.exp(-kn*8)*math.cos(kn*9) if b>0 else 0;wa=.035*math.sin(t*42)*S_(TB-.35,TB-.05,t)*(b<0);ess=S_(TM-.45,TM-.05,t);z+=.05*math.sin(t*2.4)*(w>.4)
    for s,k in zip((-1,1),KS):
        if w<-.6:key(k,i,T(0,0,-60,s=.001));continue
        B_=T(0,-1.25,z,0,wa+.04*math.sin(t*1.7),.10*math.sin(t*1.5),(SA*(1+.4*sq),SA*(1+.4*sq),SA*(1-sq)));M=B_@T(s*.40*au,-.10*au,-.16*au,.42,s*.42*au,s*-.35*au)@T(0,0,-.42)
        if s>0 and ess>0:   # die rechte Hälfte wandert in Cappys Maul
            q=1-.70*ess;Z=T(.10,-.95,1.12,0,1.2,0,.42);p=M.translation.lerp(Z.translation,ess);bi=S_(TM+.05,TM+.60,t);M=Matrix.LocRotScale(p+Vector((0,-.25*math.sin(math.pi*ess),0)),M.to_quaternion().slerp(Z.to_quaternion(),ess),None)@T(s=SA*q*(1-.75*bi)) if bi<.98 else T(0,0,-60,s=.001)
        if s<0 and ess>0:M=T(.12*ess,.15*ess,-.05*ess)@M
        key(k,i,M)
    r_=S_(TB+.02,TB+.40,t);key(SP,i,T(0,-1.42-.10*r_,z-.02+.12*r_+.52*ess,-.08,.04*math.sin(t*2),0,(max(.02,r_)*1.0,1,1)) if b>.0 else T(0,0,-60,s=.001));key(GL,i,T(0,-1.2,2.0));GL.data.energy=170*S_(TB,TB+.08,t)*(1-.6*S_(TB+.5,TB+1.2,t));GL.data.keyframe_insert('energy',frame=i)
    u=t-TB-.05;key(TL[0],i,T(.74,-1.30,1.62+.06*math.sin(t*3),PI_/2,0,.5*math.sin(t*3),1.5*min(1,u/.2)) if u>0 else T(0,0,-60,s=.001));knu=abs(math.sin((t-TM)*13))*S_(TM,TM+.05,t)
    cap(J,i,t,(0,.10,0),.0,maul=max(spr('K1',t)*(t<TM),.85*S_(TM-.40,TM-.15,t)*(1-S_(TM,TM+.06,t)),.38*knu,.12),kopf=(-.02-.16*S_(TK-.3,TK,t)*(1-ess)+.05*knu,.07*math.sin(t*2.4),.10*math.sin(t*2)),lid=.55*S_(TM+.1,TM+.25,t),braue=.9,ohr=1.4,blinz=t<TM,blick=(0,.8*S_(TK-.3,TK,t)*(1-ess)),hop=.14*math.sin(math.pi*min(1,max(0,w/.28)))*(w>0));key(J['mand'],i,T(0,0,-90,s=.001))
runde(f);fahrt(lambda u:(lambda t,b:(tuple(W3@Vector((b*math.sin(t*57),-5.7+.55*S_(TB-.3,TB+.2,t)+.45*S_(TM-.3,TM,t),1.95+b*math.cos(t*49)))),tuple(W3@Vector((0,-.6,1.85-.22*S_(TM-.4,TM,t))))))(u*(n-1)/FPS,.06*(math.exp(-max(0,u*(n-1)/FPS-TK)*7)*(u*(n-1)/FPS>TK)+.7*math.exp(-max(0,u*(n-1)/FPS-TB)*7)*(u*(n-1)/FPS>TB))),25)
