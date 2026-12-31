exec(open(HIER+'/vorspann8.py').read())
EXPO=.26
if SHOT=='c1':   # Handy groß im Bild: Muschel-Taler antippen -> ganz nach unten -> Code eingeben -> einlösen
    nachtstrand();GZ=hoehe(0,FY+2);WU=_e(T(0,FY+2.,GZ-1.,0,0,PI_));TM=WO('C1','muschel-')-.0;TA=WO('C1','antippen')+.10;TG=WO('C1','ganz')-.06;TU=WO('C1','unten')+.05;TE=WO('C1','eingeben')-.05;TX=WO('C1','einlösen')+.12;SK=1.62;WO('C1','code');PB,PH_=.93,1.957;r=_e(None,WU);Y=0.
    for p,e_,c in(((-2.,Y-3.8,4.4),190,(1.,.90,.76)),((2.4,Y-2.6,3.0),110,(1.,.62,.78))):q=WU.matrix_basis@Vector(p);licht(tuple(q),e_,c,.9)
    g=G();g.box((0,.02,1.02),(1.0,.09,2.04),'gold','#23262f',.05);ob(g.mesh('handy'),None,r);g=G();g.box((0,-.028,1.02),(.955,.012,1.985),'matte','#0a0b0f',.03);ob(g.mesh('rand'),None,r)
    def schirm(nm,hoehe_):
        me=bpy.data.meshes.new('schirm');me.from_pydata([(-PB/2,0,-PH_/2),(PB/2,0,-PH_/2),(PB/2,0,PH_/2),(-PB/2,0,PH_/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='UVMap');[setattr(uv.data[q],'uv',v) for q,v in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        m,N_,b,o=newmat('schirm_'+nm);mp=N_.n('ShaderNodeMapping',i={'Vector':N_.n('ShaderNodeUVMap').outputs[0]});h=1810/hoehe_;mp.inputs['Scale'].default_value=(1,h,1);im=bpy.data.images.load(PROJ+f'/assets/handy/{nm}.png');t=N_.n('ShaderNodeTexImage',i={'Vector':mp.outputs[0]});t.image=im;t.extension='EXTEND';e=N_.n('ShaderNodeEmission',i={'Color':t.outputs[0],'Strength':1.25}).outputs[0];N_.L.new(e,o.inputs[0]);me.materials.append(m);return ob(me,None,r),mp.inputs['Location'],h
    S1=schirm('s1',1810);S2=schirm('s2',2952);S3=schirm('s3',2952);J=cappy11(dicht=1.2);partyhut(J['head']);px=lambda x,y:((x/430-.5)*PB,-.052,1.02+(.5-y/905)*PH_)
    RI=_e(None,r);g=G();g.tube([(.10*math.cos(a),0,.10*math.sin(a)) for a in(k/40*math.tau for k in range(40))],.012,'glow','#fff',8,closed=True);ob(nurmat(g.mesh('ring'),neon('#ff2f7d',6.)),None,RI);PFO=_e(None,r);g=G();g.ell((0,0,0),(.085,.075,.085),'cloth','#8a5a34',26);[g.ell((dx,-.035,dz),(.028,.028,.034),'matte','#2a1a12',14) for dx,dz in((-.055,.075),(0,.092),(.055,.075))];g.tube([(0,.0,-.03),(-.02,-.10,-.24),(-.08,-.70,-.50),(-.20,-1.9,-.66),(-.40,-4.4,-.72)],[.080,.090,.115,.15,.20],'cloth','#8a5a34',20);ob(g.mesh('pfote'),None,PFO);TT=(TA+.04,TE+.02,TX)
    def f(i,t):
        key(r,i,T(.0,Y-1.1,1.10,-.04,0,-.06+.02*math.sin(t*1.3),SK*(1+.10*math.exp(-t*7)*math.sin(t*22))));a=S_(TA+.10,TA+.26,t);sc_=S_(TG,TU+.12,t);tipp=t>=TE+.10;key(S1[0],i,T(0,-.046,1.02) if a<1 else T(0,0,-60,s=.001))
        for q,S_n in enumerate((S2,S3)):key(S_n[0],i,T(0,-.050,1.02) if a>=.5 and tipp==(q==1) else T(0,0,-60,s=.001));S_n[1].default_value=(0,(1-S_n[2])*(1-sc_),0);S_n[1].keyframe_insert('default_value',frame=i)
        ZZ=[(TM-.25,px(215,603)),(TA+.02,px(215,603)),(TG-.02,px(215,560)),(TU+.10,px(215,560)),(TE-.05,px(120,722)),(TE+.35,px(120,722)),(TX-.10,px(348,722)),(99,px(348,722))]
        for (ta,p0),(tb,p1) in zip(ZZ,ZZ[1:]):
            if t<tb or tb==99:p=Vector(p0).lerp(Vector(p1),S_(ta,tb,t));break
        if TG<=t<=TU+.1:p=Vector(px(215,620-330*(((t-TG)/(TU+.1-TG)*2)%1)))
        dru=max(math.exp(-((t-z)/.07)**2) for z in TT);key(PFO,i,T(p.x+.02,p.y-.12+.075*dru,p.z-.075,.62*max(0,min(1.2,(p.z-px(0,620)[2])/.71)),-.55,.0,.78));tz=[z for z in TT if 0<=t-z<.35];key(RI,i,T(p.x,-.058,p.z,s=.6+3.2*(t-tz[0])) if tz else T(0,0,-60,s=.001))
        cap(J,i,t,(-1.18,Y+.25,1.),.55,maul=.3+.3*abs(math.sin(t*6)),kopf=(-.02,.05*math.sin(t*3),.30),braue=.8,ohr=1.2,blick=(.6,.1))
    runde(f);W3=WU.matrix_basis.copy();fahrt(lambda u:(lambda t,k:(tuple(W3@Vector((.0,Y-5.6+.2*u+1.55*k,2.75-.62*k))),tuple(W3@Vector((0,Y-1.1,2.80-.72*k)))))(u*(n-1)/FPS,S_(TU-.05,TU+.45,u*(n-1)/FPS)),29)
