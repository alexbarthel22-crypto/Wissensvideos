exec(open(HIER+'/gemein.py').read());EXPO=.2
tag(2.5,.45,5.);insel();meer();strand((-2.35,-1.9),7,4);strand((-1.24,-.8),7,6);dorf(keep=lambda x,y:abs(x)<60 and -112<y<-80);laternen()
Y1=-121.
# echter Boden per Strahl von oben (hoehe() kennt die Dünen-Wellen nicht -> Figuren schwebten 11 cm)
from mathutils.bvhtree import BVHTree
_me=[o for o in bpy.data.objects if o.data and o.data.name=='insel'][0].data;_B=BVHTree.FromPolygons([v.co for v in _me.vertices],[q.vertices for q in _me.polygons])
zz=lambda x,y:_B.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))[0].z-.012
def tief(t,sp,amp,L):return L*(1-math.cos(amp*math.sin(t*sp)))   # so weit heben sich beide Beine beim Schritt -> Körper mit absenken
J=human(None,'#f0b98d','#6b3518','#3fb5f0','#f2e6cf',long=True);m=mund(J);P=pelztier('hund','steh',1.,None,0,3);V_=1.15;TS=3.80;TG=4.10;TC=4.86
def ort(t):return -3.3+V_*min(t,TS)
C_=ob(muenze(.15));g=G();g.ell((0,0,0),(.028,.028,.024),'matte','#e8c896',6);SA=g.mesh('sand');rr=random.Random(3);DXX=ort(9)-.85
def f(i,t):
    x=ort(t)
    if t<TS:ph=t*1.15*math.pi*1.45;walk(J,i,t,(x,Y1,zz(x,Y1)-.03*abs(math.cos(ph))-tief(t,1.15*math.pi*1.45,.6*.85,.58)),math.pi/2,1.15,.6);key(m,i,T(0,0,0))
    else:
        u=sm(TS,TS+.35,t);ju=sm(TC+.1,TC+.3,t);jubel(J,i,t,(x,Y1,zz(x,Y1)),math.pi/2-(math.pi/2+.55)*u,0,.13*ju,5.6)
        if ju<1:key(J['armL'],i,T(-.185,0,1.05,-2.6*ju-.1,-.25*ju));key(J['armR'],i,T(.185,0,1.05,-2.6*ju-.1,.25*ju));key(J['head'],i,T(0,0,1.2,.22*(1-ju),0,.2*(1-ju)))
    px=x-1.0+.10*math.sin(t*2);py=Y1-.42
    if t<TS:
        lauf(P,i,t,(px,py,zz(px,py)-tief(t,11,.6,.27)-.022*1.15*abs(math.sin(t*11))),math.pi/2,11,1.15,.6);hx_=P['hz'];key(P['head'],i,T(*hx_,-.10+.04*math.sin(t*11),.1*math.sin(t*2.2),-.75-.15*math.sin(t*1.7)))
    else:
        u=sm(TS,TS+.25,t);a=math.pi/2-.95*u;hp=.09*abs(math.sin((t-TC)*7))*(t>TC+.12)*(1-sm(TC+.7,TC+1.1,t));leben(P,i,t,(px,py,zz(px,py)+hp),a,0,1.15);k=0;gr=(t>TS+.15)and(t<TC)
        for y in(-.13,.20):
            for q in(-1,1):key(P['l%d'%k],i,T(q*.07,y,.25,(-.55+.75*math.sin(t*34+(q>0)*math.pi))*(gr and k<2)));k+=1
        hx_=P['hz'];key(P['head'],i,T(hx_[0],hx_[1],hx_[2]-.06*gr,.45*gr-.22*(t>TC),.16*math.sin(t*6)*(t>TC),.0));key(P['body'],i,T(0,0,-.02*gr,.18*gr))
    q=t-TC;cx,cy=px+.64,py-.42;h=.95*(1-math.exp(-3.2*max(0,q)))+.05*math.sin(t*4);key(C_,i,T(cx,cy,zz(cx,cy)+(.10+h if q>0 else -.6),0,0,t*5.,1.35))
runde(f);px=ort(9)-1.0
for k in range(110):
    d=ob(SA,T(0,0,-30));ts=TS+.2+rr.random()*(TC-TS-.1);a=int(ts*FPS);v=Vector((rr.gauss(-.5,.5),rr.gauss(.5,.5),rr.uniform(1.2,2.9)));s0=rr.uniform(.5,1.7)
    for i in range(a-1,min(n,a+16)+1):w=i/FPS-ts;key(d,i,T(px+.32+v.x*w,Y1-.7+v.y*w,zz(px,Y1-.7)+v.z*w-4.9*w*w if w>=0 else -30,s=s0))
cx,cy=px+.64,Y1-.84;HOOK.append(funken((cx,cy,zz(cx,cy)+.7),90,3,r0=.95,T0=TC+.05,D0=1.2,s0=.026));l=licht((cx,cy-.2,zz(cx,cy)+.8),0,(1.,.75,.3),.3)
for i,e in((int(TC*FPS)-1,0),(int(TC*FPS)+5,45),(n,30)):l.data.energy=e;l.data.keyframe_insert('energy',frame=i)
g=G();R.seed(8)
for k in range(60):x,y=R.uniform(-5,6),Y1+R.uniform(-3.5,2.5);g.ell((x,y,zz(x,y)+.015),(.06,.045,.025),'shell',R.choice(['#ff9db8','#ffe0c0','#c9b2ff','#ffffff']),10)
ob(g.mesh('ms'));K2=human(None,*PAL[4]);runde(lambda i,t:walk(K2,i,t,(5.5-1.1*t,-115.5,zz(0,-115.5)),-math.pi/2,1.1))
def kam(u):
    t=u*(n-1)/FPS;x=ort(t);w=sm(TS-.2,TS+.7,t);return lerp((x-.25,Y1-5.3,1.35),(px+.55,Y1-3.7,1.18),w),lerp((x-.45,Y1,1.18),(px+.55,Y1-.3,1.12),w)
fahrt(kam,30,dof=(4.,lambda t:4.95-1.55*sm(TS-.2,TS+.7,t)))
