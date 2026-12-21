EXPO=.25
himmel(hx('#4a4fa8'),hx('#ff7f6e'),hx('#ffb14d'),.10,.42,(1.,.52,.22),4.5,size=.014,stren=1.0,glow=(1.,.55,.2),cl=(1.35,.72,.5),cl2=(.5,.32,.55),clouds=.44,ge=1.5)
insel();meer(.75,wave=.6);strand((-.55,.5),12,3,smin=1,smax=1.5);dorf(keep=lambda x,y:x>70)
X0=rad(0)*.94;L=26;ob(pier(L,3.4),T(X0,0,0));XE=X0+L
J=human(None,'#f0b98d','#5a2f18','#ffd23f','#2f6fb5',hat=True);key(J['root'],0,T(XE-.1,-.7,.82,0,0,math.pi/2))
for s,k in((-1,'legL'),(1,'legR')):
    for i in range(-1,n+1):t=i/FPS;key(J[k],i,T(s*.10,0,.62,-1.15+.16*math.sin(t*2.6+s*1.2)))
def ruck(t):return max(0,1-abs(t-1.35)/.35)
ro=_e(None);g=G();g.tube([(0,0,0),(.9,0,.62),(1.9,0,1.25),(3.0,0,1.68)],[.03,.022,.014,.006],'wood','#7a4c26',8);g.lathe([(.06,-.03),(.06,.03)],'gold','#ffc64a',14,(.42,-.05,.24));ob(g.mesh('rute'),None,ro)
for i in range(-1,n+1):
    t=i/FPS;k=ruck(t)+.03*math.sin(t*2);key(ro,i,T(XE+.36,-.7,1.86,0,-.32*k));key(J['armL'],i,T(-.185,0,1.05,-1.12-.35*k,0,.32));key(J['armR'],i,T(.185,0,1.05,-1.12-.35*k,0,-.32));key(J['body'],i,T(0,0,0,.06*0-.10*k));key(J['head'],i,T(0,0,1.2,.08-.1*k,0,.25+.1*math.sin(t)))
D=quad(None,'#c98548','dog');key(D['root'],0,T(XE-.7,.55,1.37,0,0,math.pi/2+.25))
for i in range(-1,n+1):t=i/FPS;key(D['body'],i,T(0,0,.012*math.sin(t*9),0,0,.05*math.sin(t*11)))
FX,FY=XE+4.0,-1.2;t0,TD=1.25,1.35;fo=ob(fisch(),None);g=G();g.ell((0,0,0),(.03,.03,.034),'spray','#fff',8);TR=g.mesh('tr');rr=random.Random(5)
for i in range(-1,n+1):
    u=(i/FPS-t0)/TD
    if -.25<u<1.25:z=-.2+3.0*(1-(2*u-1)**2);key(fo,i,T(FX+2.4*(.5-u),FY,z,.6*math.sin(u*14),0,0,1.75)@T(0,0,0,0,math.atan2(-4*3.0*(2*u-1),2.4)*-1*-1 if 0 else math.atan2(4*3.0*(1-2*u),2.4),0))
    else:key(fo,i,T(FX,FY,-9))
for q,xx in((.03,FX+1.2),(.97,FX-1.2)):
    for k in range(80):
        d=ob(TR,T(0,0,-30));v=Vector((rr.gauss(0,.9),rr.gauss(0,.9),rr.uniform(1.6,4.6)));s0=rr.uniform(.5,2.2);ts=t0+q*TD+rr.uniform(-.03,.08);a=int(ts*FPS)
        for i in range(a-1,a+25):w=i/FPS-ts;key(d,i,T(xx+v.x*w,FY+v.y*w,v.z*w-4.9*w*w if w>=0 else -30,s=s0))
for k in range(90):
    ts=t0+.15+rr.random()*.8;u=(ts-t0)/TD;p=Vector((FX+2.4*(.5-u),FY,-.2+3*(1-(2*u-1)**2)));v=Vector((rr.gauss(-.6,.5),rr.gauss(0,.4),rr.gauss(.4,.7)));d=ob(TR,T(0,0,-30));s0=rr.uniform(.3,1.1);a=int(ts*FPS)
    for i in range(a-1,a+20):w=i/FPS-ts;key(d,i,T(*(p+v*w-Vector((0,0,4.9*w*w))),s=s0) if w>=0 else T(0,0,-30))
gm=_e(None);so=ob(G().mesh('schnur') if 0 else bpy.data.meshes.new('schnur'))
def schnur(f):
    t=f/FPS;u=(t-t0)/TD;tip=ro.matrix_world@Vector((3.0,0,1.68));z=-.2+3.0*(1-(2*u-1)**2)
    e=Vector((FX+2.4*(.5-u)-.35,FY,z)) if 0<u<1 else Vector((FX+(1.0 if u<=0 else -1.3),FY,-.05));q=.05 if 0<u<1 else .35
    g=G();g.tube([tip.lerp(e,i/10)-Vector((0,0,q*4*i/10*(1-i/10))) for i in range(11)],.0075,'matte','#fff',5);old=so.data;so.data=g.mesh('schnur');bpy.data.meshes.remove(old)
HOOK.append(schnur);B=boat();o=ob(B)
for i in range(-1,n+1):t=i/FPS;key(o,i,T(XE+22-t*.5,62,-.3+.1*math.sin(t),0,.03*math.sin(t),2.9,1.3))
licht((XE+1,-6,3.),160,(1.,.7,.5),1.)
fahrt(lambda u:(lerp((XE+3.6,-9.0,1.0),(XE+2.9,-8.2,1.35),sm(0,1,u)),lerp((XE+2.3,0,2.0),(XE+2.4,0,2.1),u)),24,dof=(4.5,8.2))
