exec(open(HIER+'/vorspann8.py').read())
def feiern(O,i,t,e=1.,rede=None):
    for J,(x,y,z),q in O:
        v=q%4;tk=t*2.1+q*.31
        if v in(0,2):tanz9(J,i,t,(x,y,z),-.10*x,tk,.7+.3*e,.03+.16*e,0)
        else:w=math.sin(t*9+q);h=.10*e*abs(math.sin(t*6.6+q));steh(J,i,t,(x,y,z),-.10*x+.10*math.sin(t*4+q),(-.05,.08*math.sin(t*4+q),0),0,J['gr'],h,(-2.6-.15*w,.25,0,-.45),(-2.35,.35+.25*w,0,.30+.18*w),(-.1,.2),(-.05,.15),boden=h<.02)
        mund(J,i,t,trocken=False,lach=1.,ruf=.8*e*(.6+.4*math.sin(t*8+q)))
if SHOT=='e1':    # dunkler Saal, die Tür knarzt auf, Cappy als Umriss im Mondlicht
    L_=saal(True,[(0,.0)]);[l.data.__setattr__('energy',0) for l in L_]
    for l in L_:l.data.animation_data_clear();l.data.energy=0
    for nm,m in lib._m.items():
        if nm.startswith('neon'):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value*=.02;m.node_tree.animation_data_clear()
        if nm=='glow':m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.03
    g=G();Y0=-17.6;[g.box((s*3.95,Y0,4.6),(4.7,.4,7.6),'matte','#c99a86',.02) for s in(-1,1)];g.box((0,Y0,7.2),(3.4,.4,2.6),'matte','#c99a86',.02);g.tube([(-1.65,Y0+.2,1.),(-1.65,Y0+.2,5.9),(1.65,Y0+.2,5.9),(1.65,Y0+.2,1.)],.14,'gold','#ffc64a',12);ob(g.mesh('front'));D=[]
    for s in(-1,1):
        e=_e(T(s*1.6,Y0,1.));g=G();g.box((-s*.80,0,2.42),(1.58,.16,4.8),'wood','#7a2f1e',.03);[g.box((-s*.80,sy*.09,z),(1.2,.05,1.7),'wood','#96432a',.05) for z in(1.3,3.5) for sy in(-1,1)];g.ell((-s*1.42,.14,2.2),.09,'gold','#ffc64a',16);ob(g.mesh('tor'),None,e);D.append((e,s))
    m=bpy.data.lights.new('mondl','SPOT');m.energy=42000;m.color=(.62,.76,1.);m.spot_size=.55;m.shadow_soft_size=.35;o=ob(None) if 0 else bpy.data.objects.new('mondl',m);sc.collection.objects.link(o);o.location=(.8,-30,6.5);o.rotation_mode='QUATERNION';o.rotation_quaternion=(Vector((0,-14,1.4))-Vector(o.location)).to_track_quat('-Z','Y');J=cappy(dicht=1.2);nb=G();ob(neon('#1c3a8a',.5) and nurmat((lambda g:(g.box((0,-60,10),(60,.1,40),'matte','#fff',0),g)[1])(nb).mesh('hg'),neon('#24469a',.55)))
    def f(i,t):
        a=1.5*(.12+.88*S_(-.10,.62,t));[key(e,i,T(s*1.6,Y0,1.,0,0,s*a)) for e,s in D];cap(J,i,t,(0,-17.1+.9*t,1.),math.pi+.0,gang=t*9,amp=.35,kopf=(.05,0,.45*math.sin(t*6)),braue=.6,trau=.6,ohr=1.4);blatt(J,i,t,.8)
    runde(f);fahrt(lambda u:((.0,-10.2-.25*u,1.75),(0,-17.,2.35)),24)
if SHOT in('e2','e3'):
    AN=.06 if SHOT=='e2' else -9;L_=saal(True);O=gruppe();licht((-2.2,-13.,4.6),330,(1.,.86,.68),1.);licht((2.4,-12.4,3.6),170,(1.,.62,.78),1.);HOOK.append(konfetti((0,-9.3,1.),(6.4,6.,6.2),190,5,1.3))
    if SHOT=='e3':J=cappy(dicht=1.6);YC=-11.5
    if SHOT=='e2':
        for q in range(2):   # Konfettikanonen
            h_=funken(((-1)**q*2.5,-10.6,1.6),110,7+q,('#ffd23f','#ff6ab0')[q],2.6,.05,1.6,1.8,.05);HOOK.append(h_)
    def f(i,t):
        feiern(O,i,t+(0 if SHOT=='e2' else 2.2),1. if SHOT=='e2' else .75)
        if SHOT=='e3':
            um=S_(1.0,1.35,t)*0+S_(WO('P2','bereitet')-.1,WO('P2','heimlich')-.1,t);kk=.30*math.sin(t*2.8);h=.13*abs(math.sin(t*7.2));cap(J,i,t,(0,YC,1.),.22*math.sin(t*2.2),maul=max(spr('P2',t),.25),kopf=(-.06,.08*math.sin(t*3),kk),braue=1.,ohr=1.7,hop=h,sq=.06*max(0,math.cos(t*14.4)));blatt(J,i,t,1.)
    runde(f)
    if SHOT=='e2':fahrt(lambda u:(lambda t,b:((.0+b*math.sin(t*47),-14.9+1.15*S_(0,.5,t)+.25*u,2.35+b*math.cos(t*41)),(0,-7.4,3.35)))(u*(n-1)/FPS,.05*math.exp(-u*(n-1)/FPS*4)),23)
    else:fahrt(lambda u:((-.9+1.8*u,-14.75,1.95+.1*u),(0,-10.6,2.75)),23)
if SHOT=='h1':
    L_=saal(True);O=gruppe();J=cappy(dicht=1.6);YC=-11.2;licht((-2.2,-13.4,4.6),330,(1.,.86,.68),1.);licht((2.4,-12.4,3.6),170,(1.,.62,.78),1.);HOOK.append(konfetti((0,-9.3,1.),(6.4,6.,6.2),120,8,.9));TM=WO('E1','markiert')-.05;TF_=WO('E1','fest')
    def f(i,t):
        s=S_(TM-.05,TM+.12,t)
        for Z,(x,y,z),q in O:
            w=math.sin(t*8.5+q*.8);h=.16*abs(math.sin(t*6.8+q*.5))*s;steh(Z,i,t,(x,y,z),-.10*x,(-.04,.10*math.sin(t*2.4+q),0),0,Z['gr'],h,(-.25-2.3*s,.35,0,-.12-.3*s),(-2.5,.40+.28*w,0,.22+.20*w),(-.08,.15),(-.04,.12),boden=h<.02);mund(Z,i,t,trocken=False,lach=1.,ruf=.25+.6*s)
        cap(J,i,t,(0,YC,1.),0.,maul=spr('E1',t),kopf=(-.03-.08*s,.10*math.sin(t*2.6),.16*math.sin(t*2.)),braue=.8,trau=.35*(1-s),ohr=1.,hop=.16*abs(math.sin(t*6.8))*s,blick=(0,0));blatt(J,i,t,.8)
    runde(f);fahrt(lambda u:(lambda t:((.5-1.*u,-15.4+.9*u,2.05),(0,-8.5,3.15)))(u*(n-1)/FPS),23)
