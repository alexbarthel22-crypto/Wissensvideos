exec(open(HIER+'/gemein.py').read());EXPO=.25
tag(-2.4,.42,5.);insel();meer();platz();laternen();HX,HY=8,-95.;NAH=lambda x,y:abs(x)<60 and y<-44 and math.hypot(x-HX,y-HY)>8.5 and not(abs(x-HX)<4 and y<HY);dorf(signs=(HX,HY),rs=30,keep=NAH);gras((HX,HY),14,2.2,4)
h=ob(hut(False,1),T(HX,HY,1));s1,s2=sign('DEIN NAME',FT);SI=_e(T(HX+2.0,HY-3.0,1,0,0,-.10,1.05));ob(s1,None,SI);ob(text('@DEIN NAME',FT,.40,.014,2.25,'#d3203a'),T(0,-.065,.62,math.pi/2),SI)
g=G();kette(g,(-2.4,-2.2,2.9),(3.4,-3.2,2.3),.3,13,.06);ob(g.mesh('k'),T(HX,HY,1))
J=human(None,'#f0b98d','#6b3518','#ffd23f','#3a78c2',hat=True,long=True);m=mund(J);g=G();g.box((0,0,-.62),(.42,.18,.34),'cloth','#ff4f86',.05);g.box((0,-.095,-.62),(.36,.01,.05),'gold','#ffc64a',.003);g.tube([(-.09,0,-.45),(-.09,0,-.39),(.09,0,-.39),(.09,0,-.45)],.014,'wood','#5a3418',8);KO=ob(g.mesh('koffer'),T(-.05,-.05,0),J['armL'])
A=[(-1.9,-9.2),(-.9,-6.6),(.0,-4.15)];TA=2.0
def f(i,t):
    u=min(1,t/TA);p=catm([(a,b,0) for a,b in A],u);q=catm([(a,b,0) for a,b in A],min(1,u+.02));a=math.atan2(q.y-p.y,q.x-p.x)+math.pi/2 if u<.97 else None
    if u<.95:walk(J,i,t*1.15,(HX+p.x,HY+p.y,1+.05*abs(math.sin(t*9))),a,2.3,.8);key(J['armL'],i,T(-.185,0,1.05,.25*math.sin(t*8),.12));f.a=a
    else:
        w=sm(TA*.95,TA+.35,t);jubel(J,i,t,(HX+p.x,HY+p.y,1),f.a+(-.1-(f.a-2*math.pi if f.a>math.pi else f.a))*w,0,.17*w,5.6,arme=1);key(J['armL'],i,T(-.185,0,1.05,-.05,.12));key(J['armR'],i,T(.185,0,1.05,(-2.6-.25*math.sin(t*11))*w,.25*w))
runde(f);P=pelztier('hund','steh',.6,None,0,5);K=pelztier('katze','sitz',.6,None,0,45)
def tp(i,t):
    u=min(1,max(0,(t-.35)/TA));p=catm([(a-.75,b-.35,0) for a,b in A],u);z=(HX+p.x,HY+p.y,1)
    if u<.98:lauf(P,i,t,z,math.pi-.33,15,1.15,.85)
    else:w=sm(2.33,2.6,t);leben(P,i,t,z,(math.pi-.33)*(1-w)+.15*w,0,1.15,.14*w)
    leben(K,i,t,(HX+.72,HY-3.6,1.),-.15,0,1.1,0,0,.12*math.sin(t*2))
runde(tp)
for p,x,y,ph in((1,-4.4,-1.2,0),(4,5.6,-2.2,1.4)):N0_=human(None,*PAL[p],hat=p==1);runde(lambda i,t,J=N0_,x=x,y=y,ph=ph:jubel(J,i,t,(HX+x,HY+y,1),.2*(1 if x<0 else -1),ph,.14,5.))
HOOK.append(konfetti((HX,HY-3,1),(11,9,7),330,3,1.1,2.0,1)) if 0 else None
licht((HX-1,HY-6.5,3.4),110,(1.,.84,.62),1.)
fahrt(lambda u:(catm([(HX+2.4,HY-13.2,2.9),(HX+1.4,HY-11.6,2.4),(HX+.9,HY-10.6,2.15),(HX+.8,HY-9.9,2.1)],u),catm([(HX+.4,HY-2,2.7),(HX+.4,HY-2,2.6),(HX+.95,HY-2,2.45),(HX+1.2,HY-2,2.35)],u)),30)
