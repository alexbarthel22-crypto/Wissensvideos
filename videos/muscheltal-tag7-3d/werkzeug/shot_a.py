exec(open(HIER+'/vorspann7.py').read())
CY=HY-4.6;KZ=1.0
def platz_alarm(alarm=1.,feld=(-13,13,-16,-1.2)):
    H=markt(None,baum=False,feld=feld,frei_=4.2);platzlicht(.42 if alarm else .8);K=alarmknopf();key(K[0],0,T(0,CY,KZ));D=[drehleuchte((-2.75,CY+1.5,1.),.4),drehleuchte((2.75,CY+1.5,1.),2.2)];return H,K,D
if SHOT=='a1':    # HOOK: Pfote knallt auf den Knopf, roter Alarm, die Hütten springen aus dem Boden
    H,K,D=platz_alarm();J=cappy(blatt=False,dicht=1.15);schlafmuetze(J);T2=WO('H1','alaaarm') if 0 else [x['start'] for z in TI['lines'] if z['id']=='H1' for x in z['words']][1];licht((-1.4,CY-3.6,2.9),135,(1.,.70,.56),.5);RG=[]
    for q in range(3):g=G();g.tube([(math.cos(a),math.sin(a),0) for a in(k/64*math.tau for k in range(64))],.035,'glow','#fff',8,closed=True);RG.append(ob(nurmat(g.mesh('welle'),neon('#ff2040',5.))))
    ob(text('ALARM!',FT,.01,.001,.01,'#fff'),T(0,0,-60));PR=[]
    def f(i,t):
        z=.5*math.sin(t*7);m1=1.25*(1-S_(.86,1.05,t));m2=1.3*S_(T2-.05,T2+.03,t)*(1-S_(n/FPS-.18,n/FPS,t));m=max(m1,m2)*(.93+.07*math.sin(t*46));dr=max(math.exp(-t*5),math.exp(-abs(t-T2)*7)*(t>T2-.12));hp=.34*max(0,math.sin((t-T2+.26)/.26*math.pi))*(T2-.26<t<T2)
        knopfdruck(K,i,min(1,.25+dr*.9));top=KZ+.30-.24*min(1,.25+dr*.9)+.60;zi=.022*math.sin(t*60)*(m>.5)
        cap(J,i,t,(zi,CY,top),.10*math.sin(t*5)*(t>.4),maul=m,kopf=(-.30*min(1,m)-.02,zi+.05*math.sin(t*9),.30*math.sin((t-T2)*9)*S_(T2,T2+.1,t)),braue=1.,trau=.8,lid=0,hop=hp,sq=.16*dr-.05*min(1,m),ohr=3,blinz=False)
        for q,o in enumerate(RG):w=t-(0 if q==0 else T2 if q==1 else T2+.16);key(o,i,T(0,CY,KZ+.12,s=(1.3+9*w,1.3+9*w,max(.05,1-w))) if 0<=w<1.1 else T(0,0,-60,s=.001))
        hut_huepf(H,i,t,.10,.9)
        if t>1.05:hut_huepf(H,i,t,T2+.04,1.1)
        for d in D:d(i,t,1.)
    runde(f);tropfen((0,CY-.75,2.75),.06,40,4.8);tropfen((0,CY-.75,2.75),T2,40,4.8,4)
    def k(u):
        t=u*(n-1)/FPS;w=1-math.exp(-max(0,t-.16)*4.2);w2=S_(T2-.04,T2+.16,t);b=.07*math.exp(-t*4)+.08*math.exp(-abs(t-T2)*6)+.016;d=1.25+4.0*w-1.7*w2;z=2.35-.75*w+.55*w2
        return (.9*w-1.6*w2*.8+b*math.sin(t*64),CY-.75-d,z+b*math.cos(t*57)),(b*math.cos(t*49),CY-.3,2.62-.32*w+.25*w2)
    fahrt(k,23)
if SHOT=='a2':    # Welle aus Bewohnern bricht um den Knopf herum auf die Kamera zu, dazu regnet es Fische und Kokosnüsse
    H,K,D=platz_alarm(1.,(-13,13,-25,-1.2));J=cappy(blatt=False,dicht=.9);schlafmuetze(J);TA=WO('H2','ausser');TK=WO('H2','kontroll');licht((0,CY-7.5,3.2),420,(1.,.62,.48),.9)
    NM=CAST+['johanna_8.12','e.l0780','miolone'];P=[(-1.9,5.2,.0),(1.8,5.6,.1),(-3.2,6.4,.15),(3.1,6.9,.05),(-1.2,8.4,.2),(1.3,8.9,.3),(-2.6,9.8,.25),(2.7,10.2,.35),(-.4,11.4,.4),(-3.6,12.2,.4),(3.7,12.6,.5),(.7,13.6,.6),(-1.8,14.4,.7)];L_=[figur(q,NM[q],q%4==1) for q in range(len(P))];SC=[ob(scooter(c)) for c in('#33c6ff','#ffb21f')]
    def weg(q,t):
        x0,y0,d=P[q];v=5.0+.35*(q%3);y=CY+y0-v*max(0,t-d*.3);s=-1 if x0<0 else 1;a=S_(3.4,.6,abs(y-CY));x=s*max(abs(x0)*(.75+.25*a),1.75*a+.12*abs(x0));return x,y
    def f(i,t):
        knopfdruck(K,i,.35);dr=t*7.5*S_(TA-.25,TA+.2,t);cap(J,i,t,(0,CY,KZ+.30-.084+.60),(t-TA)*6.5*S_(TA-.1,TA+.3,t),maul=.55+.5*abs(math.sin(t*9)),kopf=(-.10,.05*math.sin(t*8),.35*math.sin(t*6)*(t<TA)),braue=1.,trau=.8,hop=.16*abs(math.sin(t*8)),ohr=3,blinz=False)
        for q,L in enumerate(L_):
            x,y=weg(q,t);x2,y2=weg(q,t+.06);a=math.atan2(x2-x,-(y2-y))
            if q in(4,7):
                s=SC[q==7];key(s,i,T(x,y,1.,0,.14*math.sin(t*6+q),a,1.35));steh(L,i,t,(x,y,1.24),a,(-.12,0,0),.18,L=(-1.15,.3,0,.08),R_=(-1.15,.3,0,-.08),bL=(-.2,.35),bR=(.15,.25))
            else:sprint(L,i,t*13+q*1.7,(x,y,1.),a,blick=(-.05,0,.15*math.sin(t*3+q)))
            mund(L,i,t,trocken=False,lach=.75 if q%3 else 0,ruf=.75,angst=0 if q%3 else .7,off=1.1,br=.02)
        hut_huepf(H,i,t,.05,.6)
        if t>.7:hut_huepf(H,i,t,.95,.6)
        if t>1.7:hut_huepf(H,i,t,TA+.05,.9)
        for d in D:d(i,t,1.)
    runde(f);rr=random.Random(6);TE=[]
    for q in range(34):
        if q%3==0:o=ob(fisch(('#ff7a2f','#33c6ff','#ffd23f')[q//3%3],'#fff2cc'))
        elif q%3==1:g=G();g.ell((0,0,0),(.17,.17,.18),'straw',V('#7a4a24',.1),20);o=ob(g.mesh('nuss'))
        else:o=ob(paket(.36,.30,*(('#e3263a','#ffd257') if q%2 else ('#3f8fe0','#ffffff'))))
        t0=TA-.9+rr.random()*1.6;TE.append((o,t0,(rr.uniform(-4.2,4.2),CY+rr.uniform(-6.5,4.),8.6),(rr.uniform(-.6,.6),rr.uniform(-1.6,.2),-3.),(rr.uniform(-6,6),rr.uniform(-4,4),rr.uniform(-4,4))))
    wurfteile(TE,0,n,FPS)
    def k(u):t=u*(n-1)/FPS;b=.035+.05*math.exp(-abs(t-TA)*4);return (.35*math.sin(t*1.3)+b*math.sin(t*41),CY-5.2-.35*t,1.9+.60*t+b*math.cos(t*37)),(0,CY+1.4-.3*t,1.92-.02*t)
    fahrt(k,24)
if SHOT=='a3':    # Cappy kleinlaut auf dem Knopf, hinter ihr geht die Panik weiter
    H,K,D=platz_alarm();J=cappy(blatt=False,dicht=1.25);schlafmuetze(J);TN=WO('C1','nick');licht((-1.3,CY-2.9,3.1),95,(1.,.80,.62),.5);L_=[figur(q,CAST[q],q==3) for q in(1,3,6,9)]
    def f(i,t):
        knopfdruck(K,i,.35);zi=.012*math.sin(t*52);h=S_(TN-.1,TN+.15,t);cap(J,i,t,(zi,CY,KZ+.216+.60),0,maul=spr('C1',t)*.85,kopf=(-.02+.12*h,.16*h+zi,.30*math.sin(t*2.2)*(1-h)),braue=.9,trau=1.,lid=.12,blick=(.7*math.sin(t*3.2)*(1-h),.45),ohr=1.5)
        for q,L in enumerate(L_):
            s=(-1)**q;x=s*(-4.6+4.3*max(0,t-.15*q));y=CY+2.4+.85*q;sprint(L,i,t*13+q*2,(x,y,1.),s*math.pi/2);mund(L,i,t,lach=0,ruf=.9,angst=.8,off=1.1,br=.02)
        for d in D:d(i,t,.8)
    runde(f);fahrt(lambda u:((.28-.35*u,CY-2.95+.55*u,2.95),(0,CY-.35,2.58)),29)
