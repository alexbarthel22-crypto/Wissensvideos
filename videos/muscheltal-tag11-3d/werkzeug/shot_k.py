exec(open(HIER+'/vorspann8.py').read())
if SHOT=='k1':   # Die zehn tragen einen riesigen Glückskeks herein
    EXPO=.32;nachtstrand();KE=_e(None,WU);KS=glueckskeks();[k.__setattr__('parent',KE) for k in KS];TAGS.clear();LE=[];
    for q,nm in enumerate(('louisw145','jxn.hg21','johanna.shiva','nurmalgucken24','angelina_03183','sonnenschein_20008','lotta.xo4','hon.qd','flx.0304','jonas130202')):B_=bewohner(nm,False);B_['root'].parent=WU;LE.append(B_)
    J=cappy11(dicht=1.5);licht3((-3.2,-6.4,4.6),560,(1.,.86,.66),1.1);licht3((3.6,-5.,3.6),300,(.78,.84,1.),1.1);TP_=WO('K1','perfekt')-.06;TI2=.70;KG=2.75;KZ=1.46+KG*max((k.matrix_basis@((o.matrix_basis@v.co) if o is not k else v.co)).z for k in KS for o in [k,*k.children_recursive] if o.type=='MESH' for v in o.data.vertices);print('KZ',KZ);HOOK.append(funken(L3(0,-.4,3.3),110,5,'#ffe28a',3.,TP_,1.2,.8,.045))
    def f(i,t):
        u=min(1,t/TI2);e=1-(1-u)**2;x=-5.8*(1-e);g_=1-S_(TI2-.1,TI2+.1,t);b=abs(math.sin(t*13));ju=S_(TP_,TP_+.12,t);hz=.10*g_*b+.14*ju*abs(math.sin((t-TP_)*9));key(KE,i,T(x,.95,KZ+hz,0,PI_+.05*math.sin(t*6)*g_+.03*math.sin(t*2),0,KG))
        for q,B_ in enumerate(LE):
            h_=q>=5;q_=q%5;px=(q_-2)*(.98 if not h_ else 1.0)+x+(.0 if not h_ else .0);py=.42 if not h_ else 1.45;lf=math.sin(t*13+q*1.3);gr=B_['gr'];steh(B_,i,t,(px,py,0),0 if g_<.5 else .5*g_,(-.10+.05*math.sin(t*3+q),0,.10*math.sin(t*2+q)),.05*lf*g_,gr*1.0,hz*.9,(-3.0+.04*lf,.10,0,-.20),(-3.0-.04*lf,.10,0,.20),(-.5*max(0,lf)*g_,.7*max(0,lf)*g_+.05),(-.5*max(0,-lf)*g_,.7*max(0,-lf)*g_+.05));mund(B_,i,t,trocken=False,lach=1.,ruf=.4+.3*ju,off=1.)
        kr_=1-S_(TP_-.1,TP_,t);cap(J,i,t,(-.10,-1.45,0),zw(2.6,.0,S_(.35,.55,t)*0+S_(TP_-.75,TP_-.45,t)),maul=spr('K1',t)*(1+.4*ju),kopf=(-.34*kr_*(1-S_(TP_-.75,TP_-.45,t))-.04,.22*kr_,.0),lid=.30*kr_,braue=.3+.7*ju,ohr=.5+1.2*ju,hop=.12*abs(math.sin((t-TP_)*9))*ju)
    runde(f);kam(lambda t:((.2-.2*S_(0,2,t),-7.0+.5*S_(0,2.8,t),1.75),(0,.4,2.05)),25)
if SHOT=='k2':   # Zeitlupe: Keks fliegt hoch, Señor Smash trifft, Keks rast an den Himmel
    exec(open(HIER+'/shot_h.py').read().split("if SHOT in('h1','h2')")[0].split('\n',1)[1]);leuchtkeks(.5);KE=_e(None,WU);KS=glueckskeks();[k.__setattr__('parent',KE) for k in KS];TH=HITS[0];TL=TH+.52;KP_=KON+Vector((.1,.5,.45));HA=halo(tuple(SPOT+Vector((0,3,0))),13,1.1);HOOK.append(funken(L3(*KON),170,3,'#fff2b8',4.2,TH,1.1,1.6,.060));HOOK.append(funken(L3(*KON),90,4,'#ffa040',3.2,TH,.9,1.2,.055));HOOK.append(funken(L3(SPOT.x,SPOT.y-1.5,SPOT.z),160,8,'#ffe28a',10.,TL,1.3,1.6,.20));BL=licht3(tuple(KON+Vector((0,-1.2,.3))),0,(1.,.85,.55),.6);HL=licht3((SPOT.x,SPOT.y-12,SPOT.z-2),0,(1.,.72,.38),3.)
    def f2(i,t):
        w=t-TH
        if w<0:u=-w/TH;p=KP_+Vector((1.9*u,.3*u,-2.6*u*u+.0));key(KE,i,T(p.x,p.y,p.z,.6*u,1.5*u,0,1.35))
        elif t<TL:u=w/(TL-TH);v=u**.75;p=KP_.lerp(SPOT,v);key(KE,i,T(p.x,p.y,p.z+3.*math.sin(PI_*v),0,-12.2*u,0,zw(1.35,7.2,v)*(1-.22*math.exp(-w*30))))
        else:v=t-TL;b=.26*math.exp(-v*6)*math.cos(v*20);key(KE,i,T(SPOT.x,SPOT.y,SPOT.z,0,.36+.08*math.sin(v*5)*math.exp(-v),0,(7.2*(1+b),7.2*(1+b),7.2*(1-b))))
        key(HA,i,T(SPOT.x,SPOT.y+3,SPOT.z,s=max(.001,S_(TL-.03,TL+.15,t)*(1+.3*math.exp(-max(0,t-TL)*4)))));BL.data.energy=2600*math.exp(-max(0,w)*8)*(w>=0);BL.data.keyframe_insert('energy',frame=i);HL.data.energy=5200*S_(TL-.05,TL+.1,t);HL.data.keyframe_insert('energy',frame=i)
    szeneh([],f2);kam(lambda t:(lambda b,z:((-.45+.3*t,-4.6-1.7*z+b*math.sin(t*61)*.0,1.2+b*math.cos(t*55)),(.15,6,3.75+.75*z+.4*b*math.sin(t*49))))(.16*math.exp(-max(0,t-TH)*7)*(t>TH)+.10*math.exp(-max(0,t-TL)*8)*(t>TL),S_(TH,TL+.1,t)),24)
