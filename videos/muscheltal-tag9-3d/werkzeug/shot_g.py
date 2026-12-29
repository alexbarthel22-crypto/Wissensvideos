exec(open(HIER+'/vorspann8.py').read())
if SHOT=='g1':    # Ein Geschenk plumpst Cappy auf den Kopf, springt auf, der Code fliegt heraus
    L_=saal(True,band=False);J=cappy(dicht=1.5);Y=-10.4;TB=.42;TD=WO('G1','dich')-.05;TC=WO('G1','weihnacht')-.10;licht((-1.8,Y-3.4,4.2),260,(1.,.88,.72),.8);licht((2.2,Y-2.6,3.2),140,(1.,.62,.78),.8);GR_=.62;P_=_e();g=G();w=GR_
    g.box((0,0,.24),(w,w,.48),'shell','#c8102e',.02);[g.box((0,0,.245),(a,b,.484),'shell','#ffd257',.008) for a,b in((.13,w*1.012),(w*1.012,.13))];ob(g.mesh('unten'),None,P_);DK=_e(None,P_);g=G();g.box((0,0,.05),(w*1.09,w*1.09,.11),'shell','#e3263a',.015);[g.box((0,0,.052),(a,b,.116),'shell','#ffd257',.008) for a,b in((.13,w*1.105),(w*1.105,.13))]
    for s in(-1,1):
        vs=[];m=18
        for q in range(m+1):a=q/m*math.tau;rx=(1-math.cos(a))/2;vs+=[(s*.27*rx,-.05,.11+.15*(math.sin(a)*.5+.55*rx)),(s*.27*rx,.05,.11+.15*(math.sin(a)*.5+.55*rx))]
        g.add(vs,[(q*2,q*2+2,q*2+3,q*2+1) for q in range(m)],'shell','#ffd257')
    g.ell((0,0,.14),(.055,.055,.05),'shell','#ffd257',14);ob(g.mesh('deckel'),None,DK);GL=licht((0,0,0),0,(1.,.85,.45),.3);CO=[ob(text(ch,FT,.78,.09,9,('#ffd23f' if q%2 else '#ffffff') if 0 else '#ffb300',mat('gold') if 0 else None,.012)) for q,ch in enumerate('WEIHNACHT26')];X0=[-1.42,-.86,-.42,-.06,.38,.90,1.42,0,0,0,0]
    # zwei Zeilen: WEIH NACHT 26 passend zur Breite
    ZL=[('WEIH',0,3.02),('NACHT',4,0),('26',9,0)];PO=[];W1=[max(v.co.x for v in o.data.vertices)-min(v.co.x for v in o.data.vertices)+.055 for o in CO];tot=sum(W1);x=-tot/2;FA=2.02/tot
    for w_ in W1:PO.append((x+w_/2)*FA);x+=w_
    KZ=[max(3.0,0)]
    kop=lambda t:Vector((0,Y-.20,1.+1.02+.335))
    def f(i,t):
        q=t-TB;sq=.20*math.exp(-max(0,q)*8)*math.cos(max(0,q)*20) if q>=0 else 0;h=0;ww=.05*math.sin(t*7)*S_(TB+.1,TB+.4,t);cap(J,i,t,(0,Y,1.),0,maul=.75*S_(TB,TB+.06,t)*(1-S_(TB+.25,TB+.4,t))+.85*S_(TD-.05,TD+.05,t),kopf=(.0,ww*.5,0),lid=.9*S_(TB-.02,TB+.03,t)*(1-S_(TB+.18,TB+.3,t)),braue=.3+.7*S_(TB+.2,TB+.4,t),ohr=1.2,sq=sq,blick=(0,1.*S_(TB+.2,TB+.4,t)*(1-S_(TD,TD+.2,t))),blinz=False);blatt(J,i,t,.5,.30)
        z0=kop(t);z0.z-=1.05*sq*1.;z=z0+Vector((0,0,max(0,-q)*13.+(.16*max(0,math.sin(math.pi*min(1,q/.24))) if 0<q<.24 else 0)));key(P_,i,T(z.x,z.y,z.z,0,.35*max(0,-q)*3+ww,.35+max(0,-q)*2.5));o_=t-TD;d=0 if o_<0 else o_
        key(DK,i,T(.95*d*1.2,.35*d,.48+4.2*d-3.8*d*d,-3*d,5.*d,2*d) if d>0 else T(0,0,.48));key(GL,i,T(0,Y-.5,3.0));GL.data.energy=150*S_(TD,TD+.1,t);GL.data.keyframe_insert('energy',frame=i)
        for q_,o in enumerate(CO):
            u=(t-TC-.028*q_)/.34
            if u<=0:key(o,i,T(0,0,-60,s=.001));continue
            v=1-(1-min(1,u))**3;s=FA*v*(1+.14*math.exp(-max(0,u-1)*3)*math.sin(max(0,u-1)*9));xx=PO[q_]*v;key(o,i,T(xx,Y-.55-.75*v,2.75+.98*v+.55*math.sin(math.pi*min(1,u))*.6-.16*(PO[q_]/1.4)**2+.02*math.sin(t*6+q_),math.pi/2-.06,.0,-.10*PO[q_]*0,s))
    runde(f);h_=funken((0,Y-.35,3.0),110,5,'#ffe28a',1.7,TD,1.6,1.4,.032);HOOK.append(h_);HOOK.append(konfetti((0,Y+1.5,1.),(6.,5.,6.),90,3,1.));fahrt(lambda u:(lambda t:((.0,Y-4.9+.25*u+.05*math.sin(t*55)*math.exp(-max(0,t-TB)*8)*(t>TB),2.15),(0,Y,2.72+.20*S_(TD-.1,TD+.3,t))))(u*(n-1)/FPS),25)
if SHOT=='g2':    # Handy groß im Bild: Homepage -> Muschel-Taler antippen -> ganz nach unten -> Code eingeben
    L_=saal(True);Y=-10.2;TM=WO('G1','muschel')-.0;TA=WO('G1','antippen')+.10;TG=WO('G1','ganz')-.06;TU=WO('G1','unten')+.05;TE=WO('G1','eingeben')-.05;licht((-2.,Y-3.8,4.4),230,(1.,.90,.76),.9);licht((2.4,Y-2.6,3.0),110,(1.,.62,.78),.8);SK=1.62;PB,PH_=.93,1.957;r=_e(T(.32,Y-1.1,1.12,-.05,0,-.10,SK))
    g=G();pille(g,(0,.03,1.02),1.,2.05,'gold','#23262f',.10) if 0 else g.box((0,.02,1.02),(1.0,.09,2.04),'gold','#23262f',.05);ob(g.mesh('handy'),None,r);g=G();g.box((0,-.028,1.02),(.955,.012,1.985),'matte','#0a0b0f',.03);ob(g.mesh('rand'),None,r)
    def schirm(nm,hoehe):   # Bildschirm: Ausschnitt der langen Seite, Verschiebung animierbar
        me=bpy.data.meshes.new('schirm');me.from_pydata([(-PB/2,0,-PH_/2),(PB/2,0,-PH_/2),(PB/2,0,PH_/2),(-PB/2,0,PH_/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='UVMap');[uv.data[q].uv.__init__(v) if 0 else setattr(uv.data[q],'uv',v) for q,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        m,N_,b,o=newmat('schirm_'+nm);mp=N_.n('ShaderNodeMapping',i={'Vector':N_.n('ShaderNodeUVMap').outputs[0]});h=1810/hoehe;mp.inputs['Scale'].default_value=(1,h,1);im=bpy.data.images.load(PROJ+f'/assets/handy/{nm}.png');t=N_.n('ShaderNodeTexImage',i={'Vector':mp.outputs[0]});t.image=im;t.extension='EXTEND';e=N_.n('ShaderNodeEmission',i={'Color':t.outputs[0],'Strength':1.5}).outputs[0];N_.L.new(e,o.inputs[0]);me.materials.append(m);ob_=ob(me,None,r);return ob_,mp.inputs['Location'],h
    S1=schirm('s1',1810);S2=schirm('s2',2952);S3=schirm('s3',2952);ZI=ob(bpy.data.meshes.new('ring'));J=cappy(dicht=1.2);px=lambda x,y:((x/430-.5)*PB,-.052,1.02+(.5-y/905)*PH_)
    RI=_e(None,r);g=G();g.tube([(.10*math.cos(a),0,.10*math.sin(a)) for a in(k/40*math.tau for k in range(40))],.012,'glow','#fff',8,closed=True);ob(nurmat(g.mesh('ring'),neon('#ff2f7d',6.)),None,RI);PFO=_e(None,r);g=G();g.ell((0,0,0),(.085,.075,.085),'cloth','#8a5a34',26);[g.ell((dx,-.035,dz),(.028,.028,.034),'matte','#2a1a12',14) for dx,dz in((-.055,.075),(0,.092),(.055,.075))];g.tube([(0,.0,-.03),(-.02,-.06,-.30),(-.06,-.10,-.75),(-.30,-2.0,-2.6)],[.080,.090,.11,.20],'cloth','#8a5a34',20)
    KA=ob(g.mesh('pfote'),None,PFO);UP=_e(None,r)
    def f(i,t):
        key(r,i,T(.0,Y-1.1,1.10,-.04,0,-.06+.02*math.sin(t*1.3),SK*(1+.10*math.exp(-t*7)*math.sin(t*22))));a=S_(TA+.10,TA+.26,t);sc_=S_(TG,TU+.12,t);tipp=t>=TE+.10
        key(S1[0],i,T(-PB*.0,-.046,1.02,s=1) if a<1 else T(0,0,-60,s=.001));dx=PB*(1-a)
        for q,S_n in enumerate((S2,S3)):
            an_=(a>0) and (tipp==(q==1));key(S_n[0],i,T(0,-.050,1.02+0*dx,0,0,0,1) if an_ and a>=.5 else T(0,0,-60,s=.001));S_n[1].default_value=(0,(1-S_n[2])*(1-sc_),0);S_n[1].keyframe_insert('default_value',frame=i)
        ZZ=[(TM-.25,px(215,603)),(TA+.02,px(215,603)),(TG-.02,px(215,560)),(TU+.10,px(215,560)),(TE-.05,px(120,722)),(TE+.35,px(120,722)),(TE+.55,px(348,722)),(99,px(348,722))]
        for (ta,p0),(tb,p1) in zip(ZZ,ZZ[1:]):
            if t<tb or tb==99:p=Vector(p0).lerp(Vector(p1),S_(ta,tb,t));break
        if TG<=t<=TU+.1:p=Vector(px(215,620-330*(((t-TG)/(TU+.1-TG)*2)%1)))
        dru=max(math.exp(-((t-z)/.07)**2) for z in(TA+.04,TE+.02,TE+.62));key(PFO,i,T(p.x+.02,p.y-.12+.075*dru,p.z-.075,.0,-.55,.0,.78));tz=[z for z in(TA+.04,TE+.02,TE+.62) if 0<=t-z<.35];key(RI,i,T(p.x,-.058,p.z,s=.6+3.2*(t-tz[0])) if tz else T(0,0,-60,s=.001))
        cap(J,i,t,(-1.18,Y+.25,1.),.55,maul=.3+.3*abs(math.sin(t*6)),kopf=(-.02,.05*math.sin(t*3),.30),braue=.8,ohr=1.2,blick=(.6,.1));blatt(J,i,t,.7)
    runde(f);HOOK.append(konfetti((0,Y+1.5,1.),(6.,4.,6.),60,3,.9));fahrt(lambda u:(lambda t,k:((.0,Y-5.6+.2*u+1.55*k,2.75-.62*k),(0,Y-1.1,2.80-.72*k)))(u*(n-1)/FPS,S_(TU-.05,TU+.45,u*(n-1)/FPS)),29)
