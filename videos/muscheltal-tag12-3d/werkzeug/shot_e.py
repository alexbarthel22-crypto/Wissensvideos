exec(open(HIER+'/vorspann8.py').read())
# e1: Señor Smash (nur Schatten) zielt auf den Karpfen und trifft Oma. e2: Cappy trocken, hinter ihr fliegt Oma
himmel8(1.1);insel();meer(.7);dorf(keep=lambda x,y:-76<y<-40 and abs(x)<60 and abs(x)>3);PC=tennisplatz(2,schrift_=False);PP=[palm(7,k) for k in(1,2,3)];[ob(PP[k%3],T(x,TYM+y,.97,0,0,k*1.7,1.)) for k,(x,y) in enumerate(((-7.,18.5),(7.4,18.),(-10,17.),(10.4,17.5)))]
OM=oma11(False,False)
def omaflug(i,t,p,dr,s=1.05):z=math.sin(t*13);steh(OM,i,t,(0,0,-.95),0,(-.2,0,.2*z),0,1.,0,(-2.3+.4*z,.3,0,-.75),(-2.3-.4*z,.3,0,.75),(-.8+.6*z,.8),(-.8-.6*z,.8),boden=False);key(OM['root'],i,T(*p,*dr,s)@T(0,0,-.95));mimik(OM['F'],i,t,dict(ruf=1.),1.,1.,(0,.3),.9)
if SHOT=='e1':
    F=karpfen(True);X=smash();SY_=TYM-4.6;TH=n/FPS-.56;licht((-2.6,SY_-4.,4.6),300,(1.,.72,.55),1.2);licht((2.8,SY_+3.5,3.6),380,(1.,.84,.70),1.2)
    def f(i,t):
        y=TYM+5.6-8.6*t;h,nn=huepfweg(t+.02,1.55,1.5);weg=S_(TH-.34,TH-.10,t);x=.25-4.2*weg;karp(F,i,t,T(x,max(y,SY_-1.5),1.05+.95+h+.9*weg,-.34*nn,.2*math.sin(t*12),-.9*weg,1.1),.75,16.,.6,lid=.15,braue=.7)
        u=S_(TH-.16,TH,t)+.8*S_(TH,TH+.12,t);vor=S_(0,.3,t);steh(X,i,t,(-.55,SY_,1.05),PI_-.10,(-.05,0,.05*math.sin(t*2)),-.10+.20*min(1,u),1.45,0,(-1.1-.6*(1-min(1,u)),.5,0,-.5),schlagarm(u),(-.25-.15*min(1,u),.25),(.22,.18));smashlebt(X,i,t,0)
        w=t-TH
        if w<0:
            z=math.sin(t*15);sprint(OM,i,t*3.1,(.45,SY_+.95-6.2*w,1.05),0,1.);mimik(OM['F'],i,t,dict(ruf=.8),1.,1.)
        else:omaflug(i,t,(.45+1.2*w,SY_+.95+17*w,2.15+10.5*w-5*w*w),(-7*w,2*w,0))
    runde(f);HOOK.append(funken((.35,SY_+.85,2.1),60,3,'#fff2b8',1.8,TH,.45,1.,.026))
    fahrt(lambda u:(lambda t:((.95-.15*u+.07*math.sin(t*70)*math.exp(-max(0,t-TH)*8)*(t>TH),SY_-4.9+.3*u,2.55),(.05,TYM+2.,2.45+1.5*S_(TH+.05,TH+.5,t))))(u*(n-1)/FPS),26)
if SHOT=='e2':
    J=cappy(dicht=1.6);YC=TYM-7.2;licht((-2.2,YC-3.4,3.4),300,(1.,.86,.72),1.);licht((2.6,YC+2.,3.2),170,(1.,.6,.5),.9);B_=[]
    def f(i,t):
        cap(J,i,t,(-.15,YC,1.05),.05,1.35,maul=.45*spr('S2',t),kopf=(-.06,0,.06*math.sin(t*1.2)-.10*S_(1.05,1.25,t)),lid=.56-.15*S_(1.05,1.2,t),braue=-.15,ohr=.2,blinz=False,blick=(.0+.7*S_(1.05,1.2,t),.5*S_(1.05,1.2,t)));blatt(J,i,t,.35)
        u=t/(n/FPS);omaflug(i,t,(-4.2+9.0*u,YC+11,5.4+4.6*4*u*(1-u)*.62),(7*t,0,-.6),2.3)
    runde(f);fahrt(lambda u:((.1,YC-5.1+.25*u,2.15),(.05,YC+1.,2.75)),25)
