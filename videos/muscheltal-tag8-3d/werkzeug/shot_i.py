exec(open(HIER+'/vorspann8.py').read())
NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
if SHOT=='i1':    # Anflug: die ganze Insel im Meer, Palast in der Mitte, Hütte an Hütte
    tag(-2.35,.62,5.2);insel();meer();platz();dorf();laternen();strand((-2.7,-.45),40,8)
    fahrt(lambda u:((26-22*u,-205+62*u,92-58*u),(0,-40+2*u,2+4*u)),30)
if SHOT=='i2':    # Straße am Strand: vor jeder Hütte ein echter Name, die nächste landet gerade
    tag(-2.35,.62,5.0);IN=insel();meer();dorf(keep=lambda x,y:-92<y<-40 and abs(x)<60);YH=HY-1.2;TB=WO('I1','eigene')-.02;FA=[hut(False,1),hut(True,2),hut(False,3)]
    HU=[(-3.9,0,NM8[1]),(0.,1,'dein.name'),(3.9,2,NM8[4])];H0=None
    for x,m_,nm in HU:
        o=ob(FA[m_],T(x,YH,1.,0,0,-.03*x,.80));s1,s2=sign(nm,FI);r=_e(T(x+1.05,YH-2.55,1.,0,0,-.03*x,.86));a=ob(s1,None,r);b=ob(s2,T(0,-.06,.62,math.pi/2),r)
        if nm=='dein.name':H0=o;SR=r
    for q,(x,y) in enumerate(((-7.2,.8),(7.2,.6),(-10.8,1.8),(10.8,1.5))):ob(FA[(q+1)%3],T(x,YH+y,1.,0,0,-.05*x/3,.80))
    TT=[tuft(k,300,1.1,.24) for k in(1,2,3)];rr=random.Random(4);[ob(TT[q%3],T(rr.uniform(-13,13),YH+rr.uniform(-1.5,8),.985,0,0,q,rr.uniform(.7,1.05))) for q in range(210)]
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,YH+y,1,0,0,k,.85)) for k,(x,y) in enumerate(((-5.4,2.6),(5.5,2.9)))]
    A=human(None,'#f0c39c','#7a3d1c','#25b7ff','#2b3a67',False,wer='m1');TAGS.append((A,tf(A,'dein.name',1.99),1.99));L_=[figur(1,NM8[1]),figur(4,NM8[4]),figur(0,NM8[0]),figur(3,NM8[3])];PO=[(-2.0,-2.7),(1.35,-2.3),(-2.35,-4.3),(2.7,-2.9)];J=cappy(dicht=1.);licht((-2.6,YH-7.5,4.),420,(1.,.84,.66),1.)
    def f(i,t):
        w=t-TB;z=1.+max(0,-w)*24;sq=.16*math.exp(-w*5)*math.cos(w*18) if w>=0 else 0;key(H0,i,T(0,YH,z,0,.05*math.sin(t*9)*(w<0),0,(.80*(1+.4*sq),.80*(1+.4*sq),.80*(1-sq))) if w>-.6 else T(0,0,90,s=.001));v=S_(TB+.12,TB+.32,t);key(SR,i,T(.42,YH-3.75,1.-1.9*(1-v),0,0,0,.86*max(.001,v)*(1+.12*math.exp(-max(0,t-TB-.32)*7)*math.sin(max(0,t-TB-.32)*22))))
        e=S_(TB,TB+.15,t);hp=.15*abs(math.sin(t*7.5))*e;steh(A,i,t,(-1.0,YH-3.6,1.),.30-.5*(1-e)+0,(-.25*(1-e),0,.5*(1-e)),0,1.05,hp,(-.5-2.0*e,.4,0,-.2),(-.5-2.0*e,.4,0,.25),boden=hp<.02);mund(A,i,t,trocken=False,lach=1.,ruf=.6*e,off=1.08)
        cap(J,i,t,(1.78,YH-4.0,1.),-.40,maul=.4+.2*math.sin(t*7),kopf=(-.15,.1*math.sin(t*3),-.3),braue=.8,hop=.14*abs(math.sin(t*7.5+.6))*e,ohr=1.5);blatt(J,i,t,.6)
        for q,Z in enumerate(L_):x,y=PO[q];tanz(Z,i,t,(x,YH+y,1.),-.10*x,t*2.2+q*.27,.5+.5*e,.06+.12*e,0 if e>.5 else 1);mund(Z,i,t,trocken=False,lach=1.,ruf=.5*e)
    runde(f);staubstoss((0,YH-.4,1.05),TB,34,4.,5,1.1,1.,.8);HOOK.append(konfetti((0,YH-1,1.),(8,6,8),150,7,1.4,TB) if 0 else (lambda h:(lambda f_:h(f_ if f_/24>TB+.05 else -9999)))(konfetti((0,YH-1,1.),(8,6,8),150,7,1.4,TB)));fahrt(lambda u:((-.45+.9*u,YH-9.5+.6*u,1.55),(.32,YH-1.2,2.35)),25)
