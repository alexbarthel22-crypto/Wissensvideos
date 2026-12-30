exec(open(HIER+'/gemein3.py').read())
def abend(st=.95):   # Heiligabend, goldene Stunde: tiefblauer Himmel, warmes Licht von vorn
    lib.NIGHT[0]=.55;return himmel(hx('#0b1a66'),hx('#3f49b8'),hx('#ff8a63'),.36,-2.55,(1.,.80,.56),4.6,stren=st,glow=(1.,.6,.35),cl=(1.15,.62,.72),cl2=(.30,.26,.62),clouds=.50,stars=1.2,ge=.0)
def zw(a,b,u):return a+(b-a)*u
def girlande(P0,P1,sag=.8,m=12):
    g=G();a,b=Vector(P0),Vector(P1);cs=['#ff4d4d','#ffd23f','#4dd4ff','#6bff7a','#ff7ae0'];P=[a.lerp(b,q/m)-Vector((0,0,4*sag*q/m*(1-q/m))) for q in range(m+1)];g.tube(P,.022,'leaf','#1f4a30',5);[g.ell(P[q]-Vector((0,0,.10)),.085,'glow',cs[q%5],8) for q in range(1,m)];return ob(g.mesh('gir'))
def beben(t,ST,a=.10,d=8):
    v=Vector((0,0,0))
    for q,s in enumerate(ST):
        w=t-s
        if 0<=w<.8:e=a*math.exp(-w*d);v+=Vector((e*math.sin(w*70+q),0,e*math.cos(w*62+q)))
    return v
def panik(J,i,t,p,a,ph=0.,v=13.,kopf=0.,hop=0.,lean=-.22):
    """Rennen mit fuchtelnden Armen; Blick nach -Y bei a=0"""
    s=math.sin(t*v+ph);key(J['root'],i,T(p[0],p[1],p[2]+hop+.10*abs(math.cos(t*v+ph)),0,0,a));key(J['body'],i,T(0,0,0,lean*-1,.05*s,.16*s));key(J['legL'],i,T(-.09,0,.62,1.05*s));key(J['legR'],i,T(.09,0,.62,-1.05*s))
    key(J['armL'],i,T(-.185,0,1.05,-2.55+.45*math.sin(t*19+ph),0,-.5+.35*math.cos(t*17+ph)));key(J['armR'],i,T(.185,0,1.05,-2.55+.45*math.cos(t*21+ph),0,.5-.35*math.sin(t*18+ph)));key(J['head'],i,T(0,0,1.2,-.16+.06*s,.08*math.sin(t*11),kopf))
