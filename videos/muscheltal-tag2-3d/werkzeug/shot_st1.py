exec(open(HIER+'/gemein.py').read());EXPO=.45   # Standbild für die Story „Wer schlägt Platz 1?“
import lib;lib.NIGHT[0]=1.
himmel(hx('#120a3c'),hx('#5a1f9a'),hx('#ff5fa8'),.30,-2.7,(1.,.62,.45),1.6,stren=.75,glow=(1.,.4,.6),cl=(.9,.5,.9),cl2=(.35,.22,.6),clouds=.5,stars=1)
insel();platz();PY_=-31.;po=podest(FT);po.matrix_basis=T(0,PY_,1)
J=human(None,'#e8ab7c','#2b1a10','#ff3d8b','#241b4a');ob(krone(),T(0,.03,.49,-.05,0,0,1.3),J['head']);g=G()
for s in(-1,1):g.box((s*.100,-.300,.272),(.172,.026,.120),'eye','#0b0b12',.02);g.box((s*.262,-.16,.29),(.014,.30,.022),'gold','#ffc64a',.004);g.tube([(s*.02,-.317,.335),(s*.184,-.315,.338)],.007,'gold','#ffc64a',6)
g.tube([(-.03,-.312,.300),(0,-.318,.306),(.03,-.312,.300)],.009,'gold','#ffc64a',6);ob(g.mesh('brille'),None,J['head'])
g=G();g.lathe([(.02,0),(.13,.0),(.12,.04),(.03,.07),(.025,.17),(.10,.24),(.15,.40),(.16,.46),(.14,.46),(.09,.28),(.001,.24)],'gold','#ffc64a',26);[g.tube([(s*.14,0,.42),(s*.24,0,.38),(s*.20,0,.27),(s*.10,0,.25)],.014,'gold','#ffc64a',8) for s in(-1,1)];ob(g.mesh('pokal'),T(.055,-.04,-.42,math.pi-.1,0,0,1.35),J['armR'])
key(J['root'],0,T(0,PY_-.1,2.5,0,0,.12,1.12));key(J['armR'],0,T(.185,0,1.05,-2.75,.42));key(J['armL'],0,T(-.185,0,1.05,-.35,.75,0));key(J['head'],0,T(0,0,1.2,-.10,.07,.10));key(J['legL'],0,T(-.09,0,.62,0,.10));key(J['legR'],0,T(.09,0,.62,0,-.10));key(J['body'],0,T(0,0,0,0,-.05))
# Herausforderer: schauen nach oben, Plätze 2 und 3
for k,(x,z,p,l) in enumerate(((-2.1,2.0,1,False),(2.1,1.7,5,True))):
    H=human(None,*PAL[p],long=l);key(H['root'],0,T(x,PY_,z,0,0,-.75 if x>0 else .75));key(H['head'],0,T(0,0,1.2,-.38,0,0));key(H['armL'],0,T(-.185,0,1.05,-1.9 if k else -.1,.1));key(H['armR'],0,T(.185,0,1.05,-.1 if k else -1.9,-.1))
HOOK.append(konfetti((0,PY_+3.2,1),(12,4,10),420,3,1.4));HOOK.append(funken((0,PY_+1.6,4.3),150,5,r0=2.4,T0=-.35,D0=1.6,s0=.045))
def spot(p,z,e,c,w):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.color=c;l.spot_size=w;l.spot_blend=.6;l.shadow_soft_size=.25;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.matrix_world=look(Vector(p),Vector(z))
spot((-4,PY_-8,8),(0,PY_,3.4),2600,(1.,.86,.62),.42);spot((5,PY_-6,7),(0,PY_,3.2),1300,(1.,.75,.9),.5);spot((0,PY_+6,8),(0,PY_,3.6),2600,(.75,.6,1.),.5)
licht((-3.4,PY_-4,3.4),110,(.7,.6,1.),.8);licht((3.4,PY_-4,3.4),110,(1.,.6,.8),.8)
fahrt(lambda u:((.3,PY_-9.2,2.35),(0,PY_,2.95)),36)
