exec(open(HIER+'/gemein.py').read());EXPO=.28
himmel(hx('#3f6fc4'),hx('#ffb08a'),hx('#ffd08a'),.20,.95,(1.,.72,.42),4.8,size=.02,stren=1.0,glow=(1.,.68,.35),cl=(1.3,.9,.7),cl2=(.62,.48,.62),clouds=.47,ge=1.2)
insel();meer(.95,wave=.7);strand((-.75,-.12),9,3,smin=1,smax=1.5);strand((.12,.7),9,5,smin=1,smax=1.5)
X0=rad(0)*.94;L=26;ob(pier(L,3.4),T(X0,0,0));XE=X0+L
J=human(None,*PAL[2],hat=True);m=mund(J);SX,SY=XE-.12,-.9;key(J['root'],0,T(SX,SY,.80,0,0,math.pi/2-.35));
g=G();g.lathe([(.13,0),(.16,.30)],'gold','#9fb4c2',18);g.tube([(-.15,0,.30),(-.1,0,.44),(.1,0,.44),(.15,0,.30)],.010,'gold','#9fb4c2',6);g.lathe([(.145,.22),(.02,.22)],'eye','#2f8fb0',18);ob(g.mesh('eimer'),T(XE-.75,-1.25,1.36))
g=G();g.box((0,0,.13),(.42,.26,.24),'cloth','#d9503f',.03);g.box((0,0,.27),(.43,.27,.06),'cloth','#f4efe6',.02);ob(g.mesh('box'),T(XE-.95,-.35,1.36,0,0,.3))
D=pelztier('hund','sitz',.8,None,0,3);runde(lambda i,t:leben(D,i,t,(XE-1.05,.55,1.37),math.pi/2-.7,0,1.05,.10*(t>.62),-.05,.15*math.sin(t*4)))
B0,B1=.18,.42   # Pose zieht unter, Fisch bricht durch die Oberfläche
def zug(t):return .25*sm(.0,.2,t)+.75*sm(.12,.38,t)-.55*sm(.75,1.25,t)+.05*math.sin(t*21)*(t>.3)*math.exp(-max(0,t-.4)*1.4)
for i in range(-1,n+1):
    t=i/FPS;z=zug(t);fr=sm(.6,.85,t)
    key(J['legL'],i,T(-.10,0,.62,-1.15+.10*math.sin(t*5)+.25*z));key(J['legR'],i,T(.10,0,.62,-1.15-.10*math.sin(t*5)+.2*z));key(J['body'],i,T(0,0,0,-.16*z,0,.05*z));key(J['armL'],i,T(-.185,0,1.05,-1.18-.42*z,0,.34));key(J['armR'],i,T(.185,0,1.05,-1.05-.55*z,0,-.36));key(J['head'],i,T(0,0,1.2,.10-.16*z+.02*math.sin(t*16)*fr,0,-.18+.12*fr))
    key(m,i,Matrix.Translation((0,-.213,.118))@T(s=(.7+.35*fr,1,.35+.75*fr+.12*math.sin(t*14)*fr))@Matrix.Translation((0,.213,-.118)))
fi=ob(fisch('#3f8fb8','#f3f0e2'));KS=.43   # ca. 30 cm lang
ro=ob(bpy.data.meshes.new('rute'));so=ob(bpy.data.meshes.new('schnur'));po=G();po.lathe([(0,-.05),(.022,-.02),(.026,.0)],'matte','#f4f4f4',10);po.lathe([(.026,0),(.020,.03),(.004,.06),(.004,.10)],'matte','#e8362e',10);PO=ob(po.mesh('pose'))
WX,WY=XE+1.95,-1.55
def spitze(t):
    z=zug(t);h=J['armR'].matrix_world@Vector((.05,-.08,-.47));ri=(Vector((math.cos(-.35),math.sin(-.35),0))*math.cos(.72+.30*z)+Vector((0,0,1))*math.sin(.72+.30*z));P=[]
    for k in range(15):
        u=k/14;P.append(h-ri*.32+ri*2.15*u+Vector((.10,-.05,-.62))*(.25+z)*u**2.6)
    return h,ri,P
def ph(f):
    t=f/FPS;bpy.context.view_layer.update();h,ri,P=spitze(t);tip=P[-1];g=G()
    g.tube(P,[.017*(1-.8*k/14)+.0025 for k in range(15)],'wood','#3b2a22',8);g.tube([h-ri*.34,h-ri*.05],.024,'cloth','#c99a62',10);g.tube([h+ri*.05,h+ri*.16],.022,'cloth','#c99a62',10)
    c=h+ri*.0+Vector((0,0,-.07));g.lathe([(.034,-.022),(.042,-.018),(.030,0),(.042,.018),(.034,.022)],'gold','#c9d2d8',14,tuple(c));[g.tube([P[k]+Vector((0,0,-.022+.006*math.cos(q))) for q in(0,1)],.010,'gold','#c9d2d8',6) for k in(5,8,11,14)]
    old=ro.data;ro.data=g.mesh('rute');bpy.data.meshes.remove(old)
    w=t-B1;la=1.55*(1-.62*sm(0,.62,w)) if w>0 else 0
    if w<0:   # Fisch noch unter Wasser
        e=Vector((WX+.10*math.sin(t*17),WY+.06*math.cos(t*13),-.02));key(PO,f,T(e.x,e.y,.02-.16*sm(.02,B0,t),.2*math.sin(t*9),.2));key(fi,f,T(WX,WY,-3))
    else:
        zi=tip+Vector((.05+.16*math.sin(w*5.2)*math.exp(-w*.9),-.05+.10*math.sin(w*4.1+1),-1.08));st=Vector((WX,WY,-.05));e=st.lerp(zi,sm(0,.52,w)) ;e.z=max(e.z,-.05)
        zap=.55*math.sin(w*31)*math.exp(-w*.55);nei=math.pi/2-.10+.18*math.sin(w*5.2)
        M=Matrix.Translation(e)@T(rz=-.9+.7*math.sin(w*6.5))@T(ry=nei)@T(rz=zap*.35,s=KS)@Matrix.Translation((.40,0,0));key(fi,f,M);key(PO,f,T(*(tip.lerp(e,.62)),.3,.1))
    z=.10*(1-sm(.1,.3,t)) if w<0 else 0;g=G();g.tube([tip.lerp(e,i/12)-Vector((0,0,z*4*i/12*(1-i/12))) for i in range(13)],.0032,'glow','#dfe9ee',4);old=so.data;so.data=g.mesh('schnur');bpy.data.meshes.remove(old)
HOOK.append(ph);rr=random.Random(5);TR=[]
for r_ in(.007,.012,.018):g=G();g.ell((0,0,0),(r_,r_,r_*1.3),'spray','#fff',7);TR.append(g.mesh('tr'))
def tr(p,v,ts,du=.9,s0=1.):
    o=ob(rr.choice(TR),T(0,0,-30));a=int(ts*FPS)
    for i in range(max(-1,a-1),min(n,a+int(du*FPS))+1):w=i/FPS-ts;q=Vector(p)+Vector(v)*w-Vector((0,0,4.9*w*w));key(o,i,T(*q,s=s0) if w>=0 and q.z>-.1 else T(0,0,-30))
for k in range(130):a=rr.random()*6.28;sp=rr.uniform(.15,.75);tr((WX+.06*math.cos(a),WY+.06*math.sin(a),0),(sp*math.cos(a),sp*math.sin(a),rr.uniform(.8,2.9)),B1-.03+rr.uniform(0,.12),.8,rr.uniform(.6,1.5))
for k in range(26):a=rr.random()*6.28;tr((WX+.05*math.cos(a),WY,0),(.3*math.cos(a),.3*math.sin(a),rr.uniform(.4,1.1)),B0+rr.uniform(-.05,.08),.5)
for k in range(60):ts=B1+.10+rr.random()**1.5*1.1;u=sm(0,.52,ts-B1);tr((WX-.35*u+rr.gauss(0,.03),WY+.25*u+rr.gauss(0,.03),1.35*u-.25+rr.uniform(0,.2)),(rr.gauss(0,.12),rr.gauss(0,.12),.35*(1-u)),ts,.8,rr.uniform(.5,1.1))
for t0,r1 in((B0,.5),(B1,1.0),(B1+.16,.7),(B1+.7,.4)):
    g=G();g.tube([(math.cos(q/40*math.tau),math.sin(q/40*math.tau),0) for q in range(40)],.007,'spray','#cfeff2',5,closed=True);o=ob(g.mesh('ring'))
    for i in range(-1,n+1):w=i/FPS-t0;key(o,i,T(WX,WY,.012,s=(r1*(.1+w*1.1),r1*(.1+w*1.1),max(.02,.9-w))) if w>=0 else T(0,0,-9))
B=boat();o=ob(B);runde(lambda i,t:key(o,i,T(XE+34-t*.5,48,-.3+.1*math.sin(t),0,.03*math.sin(t),2.9,1.3)))
licht((XE+2.6,-4.2,2.9),130,(1.,.84,.66),1.)
fahrt(lambda u:(lerp((XE+1.75,-6.15,1.75),(XE+1.45,-5.45,1.95),sm(0,1,u)),lerp((XE+.80,-.95,1.62),(XE+.72,-.95,1.80),u)),27,dof=(4.5,5.0))
