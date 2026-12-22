exec(open(HIER+'/gemein.py').read());EXPO=.2
himmel(hx('#3d62b8'),hx('#ff9d86'),hx('#ffc873'),.14,-.42,(1.,.64,.34),4.4,size=.02,stren=.98,glow=(1.,.62,.3),cl=(1.3,.85,.62),cl2=(.55,.42,.6),clouds=.46,ge=1.3)
insel();meer(.85);strand((1.05,1.38),4,3,smin=1,smax=1.4);strand((1.85,2.2),4,8,smin=1,smax=1.4)
SX,SY=.75,121.;z0=hoehe(SX,SY);J=human(None,*SAM,hat=True)
g=G()
for i in range(14):g.box((0,125+i*.42,1.16),(2.4,.39,.12),'wood',V('#b07a45',.16),.025)
for s in(-1,1):
    for y in(125,127.4,130):g.tube([(s*1.15,y,-3),(s*1.15,y,1.9)],.14,'wood','#6b4322',12)
ob(g.mesh('steganfang'))
def f(i,t):
    t=t*1.75
    a=sm(.6,1.2,t);z=sm(2.05,2.35,t);hp=.13*abs(math.sin((t-2.2)*6.5))*(t>2.25)
    key(J['root'],i,T(SX,SY,z0+hp,0,0,.55-.45*sm(.3,1.,t)));key(J['body'],i,T(0,0,0,.02*math.sin(t*2)));key(J['head'],i,T(0,0,1.2,-.10*z,-.16*a*(1-z)+.10*math.sin(t*3)*z,-.25*(1-z)+.05*math.sin(t*2)))
    key(J['armR'],i,T(.185,0,1.05,-2.72*z-1.0*a*(1-z)-.15*math.sin(t*10)*z,.32*z,-.55*a*(1-z)));key(J['armL'],i,T(-.185,0,1.05,-2.72*z+.15*math.sin(t*10)*z-.1,-.32*z,0));key(J['legL'],i,T(-.09,0,.62,.3*(hp>.03)));key(J['legR'],i,T(.09,0,.62,-.2*(hp>.03)))
runde(f);D=pelztier('hund','sitz',.6,None,0,3)
runde(lambda i,t:leben(D,i,t,(SX-.85,SY-.35,hoehe(0,SY-.35)),.35,0,1.15,0,-.35,.18*math.sin(t*1.8)))
licht((-1.5,116.5,3.4),170,(1.,.78,.58),1.)
fahrt(lambda u:((-.25+.45*u,114.9+.9*u,2.0),(.10,121,1.78)),30,dof=(3.6,lambda t:5.9-.2*t))
