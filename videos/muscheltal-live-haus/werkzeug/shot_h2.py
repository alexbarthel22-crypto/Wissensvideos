exec(open(HIER+'/shot_h1.py').read())   # ganze Insel von oben: es regnet Häuser
tag(-2.2,.62,4.8);insel_live();rr=random.Random(12);L=[]
for r_ in(5,11.5,18,24.5,31,37):
    m=int(math.tau*r_/6.3)
    for q in range(m):a=q/m*math.tau+r_;L.append((r_*math.cos(a)+rr.uniform(-.5,.5),r_*math.sin(a)+rr.uniform(-.5,.5)))
rr.shuffle(L);L=[p for p in L if min(math.hypot(p[0]-x,p[1]-y) for x,y in((-13,-29),(13.5,-28),(-20,-18),(21,-17),(-31,3),(31,6),(-17,30),(18,29),(2,36)))>2.6];print('HAEUSER',len(L));DA=n/FPS-.75
for k,(x,y) in enumerate(L):
    u=k/len(L);t0=-.35+DA*u**.80;fall(ob(HS[k%5]),T(x,y,1,0,0,math.atan2(-x,y)+math.pi,1.12),t0,26,.46,.10);staub(x,y,t0+.44,4)
def kf(u):
    t=u*(n-1)/FPS;b=beben(t,[.5,1.,1.5,2.,2.5,3.],.30);a=-1.57-.35+.75*u;d=66+44*sm(0,.8,u);return (Vector((d*math.cos(a),d*math.sin(a),25+30*sm(0,.8,u)))+b,Vector((0,0,5-3*u))+b*.4)
fahrt(kf,23)
