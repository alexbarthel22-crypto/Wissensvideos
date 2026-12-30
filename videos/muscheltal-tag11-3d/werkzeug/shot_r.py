exec(open(HIER+'/vorspann8.py').read())
# r1: dein eigener Glückskeks bricht auf, Spruch „Kauf Oma einen Helm.“; Oma landet mit dem Fallschirm im Sand
EXPO=.28;nachtstrand();TK=WO('K2','glücks')-.06;TB=WO('K2','in')-.10;TO=WO('K2','kauf')-.06;TH=WO('K2','helm')-.05;J=cappy11(dicht=1.6,hut_=True);KS=glueckskeks();[k.__setattr__('parent',WU) for k in KS];SP=spruch('Kauf Oma einen Helm.',w=2.15,h=.29);SP.parent=WU;SA=1.05
for p,e_,c in(((-2.,-4.2,3.8),230,(1.,.88,.72)),((2.4,-3.6,2.4),150,(1.,.70,.80)),((0,2.2,3.2),160,(1.,.75,.40))):licht3(p,e_,c,.9)
GL=licht((0,0,0),0,(1.,.80,.36),.25);GL.parent=WU;TL=ob(taler(.17),None,WU);HOOK.append(funken(L3(0,-1.25,2.05),120,6,'#ffe28a',2.0,TB,1.6,1.3,.036));HOOK.append(funken(L3(0,-1.25,2.05),70,9,'#d99a4a',1.6,TB,1.1,4.,.045));OM=oma11();oe=_e(None,WU);OM['root'].parent=oe;FS=ob(fallschirm('#ff4fa0'),T(0,0,.35),oe);LA=TH+.06;OX,OY=1.50,1.9;HOOK.append(funken(L3(OX,OY,.15),110,11,'#f0d8a8',1.7,LA,.9,5.,.05))
def f(i,t):
    w=t-TK;fa=max(0,-w);z=2.02+(36*fa*fa if fa>0 else 0);sq=.20*math.exp(-max(0,w)*7)*math.cos(max(0,w)*21) if w>=0 else -.12;b=t-TB;kn=max(0,b);au=1-math.exp(-kn*8)*math.cos(kn*9) if b>0 else 0;wa=.035*math.sin(t*42)*S_(TB-.35,TB-.05,t)*(b<0);z+=.05*math.sin(t*2.4)*(w>.4)+.72*S_(LA-.75,LA-.1,t);we=S_(TB+.5,TB+1.,t)
    for s,k in zip((-1,1),KS):
        if w<-.6:key(k,i,T(0,0,-60,s=.001));continue
        key(k,i,T(0,-1.25,z,0,wa+.04*math.sin(t*1.7),.10*math.sin(t*1.5),(SA*(1+.4*sq),SA*(1+.4*sq),SA*(1-sq)))@T(s*(.40*au+.16*we),-.10*au,-.16*au,.42,s*.42*au,s*-.35*au)@T(0,0,-.42))
    r_=S_(TB+.02,TB+.40,t);key(SP,i,T(0,-1.50-.10*r_,z-.02+.14*r_,-.08,.03*math.sin(t*2),0,(max(.02,r_),1,1)) if b>0 else T(0,0,-60,s=.001));key(GL,i,T(0,-1.2,2.0));GL.data.energy=170*S_(TB,TB+.08,t)*(1-.6*S_(TB+.5,TB+1.2,t));GL.data.keyframe_insert('energy',frame=i)
    u=t-TB-.05;key(TL,i,T(-.92,-1.0,1.42+.06*math.sin(t*3),PI_/2,0,.5*math.sin(t*3),1.5*min(1,u/.2)) if u>0 else T(0,0,-60,s=.001))
    h=2.6*max(0,LA-t);v=t-LA;gl=v>0;kp=S_(0,.35,v);oz=h+hl(OX,OY)-.52*(gl*S_(0,.12,v));key(oe,i,T(OX+.3*math.sin(t*1.5)*(1-S_(LA-.8,LA,t)),OY,oz,0,.10*math.sin(t*2)*(not gl),-.25,.95) if t>TO-.4 else T(0,0,-90,s=.001));key(FS,i,T(0,.5*kp,.35-1.4*kp,-1.0*kp,0,0,(1+.25*kp,1+.25*kp,max(.25,1-.75*kp))))
    steh(OM,i,t,(0,0,0),0,(.1*(not gl),.1*math.sin(t*3),.15*math.sin(t*4)*gl),0,1.,0,(-2.5+.3*math.sin(t*10),.3,0,-.4),(-2.5-.3*math.sin(t*10),.3,0,.4),(zw(-.4,-1.45,gl)+.2*math.sin(t*8)*(not gl),zw(.6,.35,gl)),(zw(-.4,-1.45,gl)-.2*math.sin(t*8)*(not gl),zw(.6,.35,gl)),boden=False);mund(OM,i,t,trocken=False,lach=1.,ruf=.6,off=1.)
    zu=S_(LA+.02,LA+.15,t);cap(J,i,t,(-.10*zu,.10,0),.0,maul=max(spr('K2',t),.10),kopf=(-.02-.16*S_(TK-.3,TK,t)*(1-S_(TB,TB+.5,t)),.07*math.sin(t*2.4),.10*math.sin(t*2)*(1-zu)+.75*zu),lid=.30*S_(TO-.1,TO+.1,t)*(1-zu),braue=.9,ohr=1.4,blinz=True,blick=(.6*zu,.8*S_(TK-.3,TK,t)*(1-S_(TB+.5,TB+.8,t))),hop=.14*math.sin(PI_*min(1,max(0,w/.28)))*(w>0))
runde(f);kam(lambda t:(lambda b:((b*math.sin(t*57),-5.7+.45*S_(TB-.3,TB+.2,t)-.25*S_(TO,TO+.6,t),1.95+b*math.cos(t*49)),(.18*S_(TO,TO+.6,t),-.6,1.85-.10*S_(TO,TO+.6,t))))(.06*(math.exp(-max(0,t-TK)*7)*(t>TK)+.7*math.exp(-max(0,t-TB)*7)*(t>TB))),25)
