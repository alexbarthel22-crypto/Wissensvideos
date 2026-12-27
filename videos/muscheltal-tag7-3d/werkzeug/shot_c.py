exec(open(HIER+'/vorspann7.py').read())
# KOK(O)S-Bar: miriamm.296 träumt vor der Theke – ZACK – steht mit zwei Shakern dahinter
nachthimmel();clubbar();BA=.55
def wirt():J=figur(2,'miriamm.296');schuerze(J,'#ff3f8f');return J
def shak(i,t,J,k=1.):
    a=-2.05-.28*math.sin(t*30)*k;return (a,.75,0,-.55),(a+.30*math.sin(t*30+1.4)*k,.75,0,.55)
if SHOT=='c1':
    TZ=WO('W1','zack');A=figur(2,'miriamm.296');B=wirt();SH=[shaker(B['k_arm'+s][0],T(.0,-.06,-.27,0,(1 if s=='L' else -1)*.3,0,1.25)) for s in'LR'];G2=[figur(k,NN,k==1) for k,NN in((1,'_bxsti7'),(9,'buddiesmum91'))];TT_=WO('W1','wollte')
    wolke((0,-1.6,1.9),TZ-.10,26,3,'#ffd1ec',.42,.55,1.5);wolke((0,BA,2.5),TZ,30,5,'#ffd1ec',.42,.6,1.5);sterne((0,BA-.6,2.8),TZ+.02,44,4,3.4)
    def f(i,t):
        w=t-TZ
        if w<0:steh(A,i,t,(-.05,-1.75,1.01),1.75+.20*math.sin(t*1.5),(-.12,.12*math.sin(t*2),.30),0,1.,.06*abs(math.sin(t*4)),(-1.75,1.55,0,-.35),(-1.75,1.55,0,.35));mund(A,i,t,trocken=False,lach=1.,off=1.1,br=.02);weg_(B,i)
        else:
            weg_(A,i);p=1+.22*math.exp(-w*8)*math.cos(w*26);l,r=shak(i,t,B);steh(B,i,t,(0,BA+.05,1.01+BA),.10*math.sin(t*4),(-.05,.10*math.sin(t*8),0),0,p,.08*abs(math.sin(t*9)),l,r);mund(B,i,t,trocken=False,lach=1.,ruf=.55*(w<.5),off=1.1,br=.02)
        for q,Z in enumerate(G2):s=(-1,1)[q];up=S_(TZ,TZ+.2,t);steh(Z,i,t,(s*1.55,-1.15,1.01),(s*-.55)*(1-up)*0+(math.pi*(1 if s>0 else -1)*.62*1.),(-.05,0,.1*math.sin(t*3+q)),0,1.,.12*abs(math.sin(t*8+q))*up,L=(-.3-2.2*up,.5,0,-.2),R_=(-.3-2.2*up,.5,0,.2));mund(Z,i,t,trocken=False,lach=.9,ruf=.6*up,off=1.)
    runde(f)
    def k(u):t=u*(n-1)/FPS;z=S_(TZ-.08,TZ+.14,t);b=.05*math.exp(-abs(t-TZ-.05)*7);return (1.5-1.5*u+b*math.sin(t*60),-6.0+1.5*z+.3*u,2.35+.35*z+b*math.cos(t*55)),(0,-.6+.6*z,2.15+.55*z)
    fahrt(k,29)
if SHOT=='c2':    # Cappy lässig auf dem Hocker, das Glas rutscht genau vor ihre Schnauze
    J=cappy(dicht=1.25,frucht=False);B=wirt();SH=shaker(B['k_armR'][0],T(.0,-.06,-.27,0,-.3,0,1.25));GL=saftglas();TG=WO('C2','gesch');HX=.62;licht((-1.6,-3.4,2.9),85,(1.,.82,.66),.5);X=schatten()
    g=G();g.lathe([(.36,0),(.30,.04),(.06,.08),(.055,.62),(.001,.63)],'gold','#ffd77a',24);g.lathe([(.001,.62),(.42,.62),(.45,.70),(.42,.78),(.001,.79)],'cloth','#ff3f8f',32);ob(g.mesh('hocker2'),T(HX,-1.10,1.01))
    def f(i,t):
        s=1-(1-min(1,max(0,(t-.35)/.55)))**3;x=-2.3+2.42*s;key(GL,i,T(x,-.34,2.135,0,.10*(1-s)*(t>.35)-.12*math.exp(-abs(t-.92)*14),0,1.35))
        lo=S_(TG-.1,TG+.12,t);cap(J,i,t,(HX,-1.10,1.80),-.50-.10*lo,maul=spr('C2',t)*.55,kopf=(.02-.06*lo,.10+.10*lo,-.18+.22*lo),lid=.42,braue=.55*lo,blick=(-.45*(1-lo),-.10*(1-lo)),neig=.03*math.sin(t*2),ohr=.4,blinz=False);blatt(J,i,t,.15)
        l,r=shak(i,t,B,1.*(t>TG-.1));steh(B,i,t,(-1.10,BA+.05,1.01+BA),.35,(-.05,0,-.2),L=(-.5-.9*S_(.0,.3,t)*(1-S_(.5,.8,t)),.7,0,.2),R_=r);mund(B,i,t,trocken=False,lach=1.,off=1.)
        steh(X,i,t,(-3.6+1.9*t,-3.9+.0*t+7.6 if 0 else -2.4,1.01-60),0);mund(X,i,t)
    runde(f);fahrt(lambda u:((.02+.22*u,-4.75+.65*u,2.72),(.18+.10*u,-.75,2.42)),30)
