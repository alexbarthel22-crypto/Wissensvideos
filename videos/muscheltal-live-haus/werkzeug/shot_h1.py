exec(open(HIER+'/gemein4.py').read());KOKOS[0]=False;B0=46   # Live-Insel vom Strand aus: hinter Cappy krachen Häuser runter
ZH=dict(einer=3.79,alle=5.87)
HS=[hut(False,1),hut(True,2),hut(False,3),hut(True,4),hut(False,5)];PP=[palm(8,k) for k in(1,2,3)];BB=bush(1)
def haus(x,y,t0,k,s=1.,h=15,d=.40,st=9,rz=0.):fall(ob(HS[k%5]),T(x,y,1,0,0,rz,s),t0,h,d,.10);staub(x,y,t0+d-.02,st)
def insel_live(tuf=26):
    insel(0,B0,paths=False);meer(base=B0)
    for x,y,q,s in((-13,-29,0,1.),(13.5,-28,1,1.05),(-20,-18,2,1.1),(21,-17,0,1.1),(-31,3,1,1.2),(31,6,2,1.2),(-17,30,0,1.2),(18,29,1,1.2),(2,36,2,1.1)):ob(PP[q],T(x,y,.85,.05,-.06,x,s));ob(BB,T(x+1,y+.6,.95,0,0,x,.8))
def steine(m=50,y0=-42,y1=-37):
    rr=random.Random(5)
    for _ in range(m):x=rr.uniform(-7,7);y=rr.uniform(y0,y1);ob(rr.choice(strandkram()),T(x,y,hoehe(x,y,0,B0)-.01,0,0,rr.random()*6,rr.uniform(.6,1.2)))
if SHOT=='h1':
    tag(-2.45,.62,4.8);insel_live();steine()
    for x,y,k in((-9,-20,0),(9.5,-19,1),(-16,-8,2),(16,-7,3)):ob(HS[k],T(x,y,1,0,0,-x*.03))
    ZE=[(-4.7,-27.5,-.30,0),(4.8,-26.5,-.05,1),(0,-20,.20,2),(-9.5,-13,.42,3),(8.8,-12,.62,4),(-3.6,-12,.82,1),(4,-6,1.02,0),(-13,-2,1.2,2),(13,-1,1.36,3),(-1,1,1.52,4),(-7,6,1.7,1),(7,7,1.86,0),(-15,-21,2.0,3),(15,-20,2.15,2),(0,12,2.3,1),(-12,14,2.45,4),(12,15,2.6,0),(-5.5,20,2.78,2),(5.5,21,2.95,3),(-19,4,3.1,0),(19,5,3.25,1)]
    for x,y,t0,k in ZE:haus(x,y,t0,k,rz=-x*.035)
    TR=[a+.4 for _,_,a,_ in ZE];HOOK.append(konfetti((0,-26,3),(13,12,9),170,8,1.4))
    def kf(u):
        t=u*(n-1)/FPS;b=beben(t,TR,.07);return (Vector((.15*math.sin(t),-41.5-1.2*u,2.2+.3*u))+b,Vector((0,-26,4.0-.3*u))+b*.6)
    fahrt(kf,21)
