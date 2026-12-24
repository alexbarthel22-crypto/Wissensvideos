# „Die Taube will Pommes“: alle Einstellungen. Zeiten sind Sekunden ab Szenenbeginn; C0 = Beginn im Film
exec(open(HIER+'/gemein4.py').read());exec(open(HIER+'/gelenk4.py').read())
RE=json.load(open(HIER+'/schnitt.json'))['reihe'];C0={};_q=0
for a_,_,m_ in RE:C0[a_]=_q/24;_q+=m_
C_=C0[SHOT];TI=json.load(open(PROJ+'/assets/voice/timings_roh.json'))
def WO(l,w):return [x['start'] for z in TI['lines'] if z['id']==l for x in z['words'] if x['display'].lower().strip('„“').startswith(w)][0]-C_
def redezeit(l,t):   # spricht Zeile l gerade?
    for z in TI['lines']:
        if z['id']==l:return any(x['start']-.02<=t+C_<=min(x['end'],x['start']+.75) for x in z['words'])
WARM=(1.,.78,.52);HY=-103.5;SEIN=SHOT
def arme(J,i,L,R_):glied(J,i,'armL',*L);glied(J,i,'armR',*R_)
def steh(J,i,t,p,a,kopf=(0,0,0),neig=0.,s=1.,dz=0.,L=None,R_=None,bL=(0,0),bR=(0,0),roll=0.,sq=0.):
    key(J['root'],i,T(p[0],p[1],p[2]+dz,0,0,a,(s*(1+.4*sq),s*(1+.4*sq),s*(1-sq))));key(J['body'],i,T(0,0,0,neig,.012*math.sin(t*2.6)+roll,.02*math.sin(t*1.7)));key(J['head'],i,T(0,0,1.2,kopf[0]+.015*math.sin(t*3),kopf[1],kopf[2]));arme(J,i,L or(-.10,.12,0,.06),R_ or(-.10,.12,0,-.06));glied(J,i,'legL',*bL);glied(J,i,'legR',*bR)
def ich():J=human(None,'#f3c4a0','#74451f','#ffb21f','#2f4f8a',wer='m2');beuge(J);return J
def mund(J,i,t,l=None,trocken=True,off=.86,blick=(0,0),**k):
    d=dict(lach=.04 if trocken else .55);d.update(k)
    if l and redezeit(l,t):q=redet(t*1.15);d.update({a:v*(.80 if trocken else 1.) for a,v in q.items()})
    mimik(J['F'],i,t,d,1.,off,blick,k.get('br',0.))
def hand(J,s,i=None):   # Handpunkt in Welt
    bpy.context.view_layer.update();e=J['k_arm'+s][0];return e.matrix_world@Vector((.008*(-1 if s=='L' else 1),-.05,-.27))
def anhand(i,J,s,o,M):
    sc.frame_set(i);bpy.context.view_layer.update();e=J['k_arm'+s][0];key(o,i,Matrix.LocRotScale(e.matrix_world@Vector((.008*(-1 if s=='L' else 1),-.06,-.29)),None,None)@M)
PF_=['#12a594','#ff7a59','#3f8fe0','#e0508a','#f2b52e']
def aussen(nah=True,haupt=True,offen=False,abend_=False,xs=(-7.6,7.6),strand_=False):
    tag();insel();meer();H=[huettenmesh(k+3,PF_[k%5]) for k in range(4)];dorf(keep=lambda x,y:-100<y<-40 and abs(x)<60 and abs(x)>6,H=H);strand((-2.4,-.75),16,6,lambda x,y:abs(x)<12)
    HB=[Huette(T(x,HY+1.7,1,0,0,-.10*np.sign(x)),5+k,PF_[1+k],font=FT) for k,x in enumerate(xs)] if nah else [];h0=Huette(T(0,HY,1),1,font=FT) if haupt else None
    if h0:h0.auf(0,0.)
    PP=[palm(7,k) for k in(1,2)];[ob(PP[k%2],T(x,y,1,0,0,k,.9)) for k,(x,y) in enumerate(((-4.6,HY+3.6),(4.7,HY+3.8),(-12.5,HY-.6),(12.4,HY-.4)))]
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T((-1)**q*rr.uniform(2.9,8.5),HY-rr.uniform(-1.4,3.2),.99,0,0,q)) for q in range(46)]
    return h0
def strandbuehne(cx=0.):   # freie Bühne am Südstrand, Blick aufs Meer (+Y ist Insel, Kamera schaut nach -Y)
    tag(az=.55,el=.62);insel();meer();a=-math.pi/2;y0=-rad(a)*.93+2.4;return y0
def salz(c,sz,n_=500,v=3.,s=.02,t0=0.):
    r=random.Random(4);D=[(r.random(),r.random(),r.random(),r.uniform(.7,1.4)*v,r.uniform(.6,1.4)*s) for _ in range(n_)];o=ob(bpy.data.meshes.new('salz'))
    def h(f):
        t=f/24-t0;g=G()
        if t>0:
            for a,b,z,vv,w in D:
                q=c[2]+sz[2]*(1.1+z)-vv*t-1.5*t*t
                while q<c[2] and t>.4:q+=sz[2]*1.1
                if q<c[2]+sz[2]:x,y=c[0]+(a-.5)*sz[0],c[1]+(b-.5)*sz[1];g.add([(x-w,y,q),(x+w,y,q),(x,y-w,q+w),(x,y+w,q+w)],[(0,1,2),(0,1,3),(0,2,3),(1,2,3)],'snowm','#ffffff',False)
        else:g.ell((0,0,-60),.01,'matte','#fff',5)
        old=o.data;o.data=g.mesh('salz');bpy.data.meshes.remove(old)
    return h
NAMEN=['haithem.amo', 'anna_bttr_', 'flo123355', 'lilou.mgd', 'max054285', 'celi_grs', 'its_bac0n0', 'luisa_guenni', 'tahaxtr', 'marie.pr024', 'floridx_3', 'emmaabbylaw', 'vico_drks', 'enna_louise', 'wolfpfote15', 'somiiiprime', 'windyoat', 'hxt.pxline', 'insa.t_sp']
if SHOT in('s1','s2','s10'):
    tag(az=2.6,el=.50,e=4.6);g=G();g.add([(-40,-40,-.06),(40,-40,-.06),(40,-3.3,-.06),(-40,-3.3,-.06)],[(0,1,2,3)],'matte','#f0d3a0');ob(g.mesh('sandv'));innenraum(FT);g=G();g.box((0,-4.0,-.02),(2.4,1.3,.12),'wood','#c08a50',.03);ob(g.mesh('stufe'));PP=[palm(7,k) for k in(1,2)];ob(PP[0],T(-2.6,-11.,0));ob(PP[1],T(2.9,-13.,0,0,0,2.));H=huettenmesh(4,PF_[1]);ob(H,T(-5.5,-17,0,0,0,math.pi-.3));ob(H,T(4.4,-20,0,0,0,math.pi+.2))
    licht((0,.6,3.3),130,(1.,.86,.66),.7);licht((-1.8,-.9,2.4),60,(1.,.9,.8),.6);licht((1.9,-.7,2.),50,(1.,.85,.7),.6);TU=_e();ob(tuer(),None,TU);SCH=T(-TB+.025,-3.12,-.02)
if SHOT=='s1':    # HOOK: Tür fliegt in die Kamera, Günther brüllt
    J=guenther();FE=[ob(feder_einzeln(c)) for c in('#8f9ab5','#59617c','#d9dfea')*7];rr=random.Random(3);FD=[(rr.choice((-1,1))*rr.uniform(.92,1.6),rr.uniform(-2.9,-2.4),rr.uniform(1.4,3.1),rr.random()*6,rr.uniform(.5,1.)) for _ in FE];TB0=.10
    ST=G();[ST.box((0,0,0),(1,.12,.35),'wood','#12a594',.02)];SP=[ob(ST.mesh('span')) for _ in range(14)];SV=[(rr.uniform(-2.4,2.4),rr.uniform(3.,8.),rr.uniform(.5,4.5),rr.uniform(-9,9),rr.uniform(.08,.26)) for _ in SP]
    def f(i,t):
        u=t-TB0
        if u<0:key(TU,i,SCH@T(.02*math.sin(t*150),.05*max(0,t/TB0),0))
        else:P=Vector((-TB+.025,-3.12,0)).lerp(Vector((-1.55,2.6,1.35)),min(1.6,u/.40));key(TU,i,T(P.x+.3*u,P.y,P.z+1.5*u*(1-u/.5),-3.6*u,2.2*u,1.1*u))
        for o,(a,b,c,w,s) in zip(SP,SV):key(o,i,T(a*max(0,u),-3.1+b*max(0,u),1.1+c*u-4.5*u*u if u>0 else 1.1,w*u,w*u*.7,w,s if u>0 else .001))
        k=1-math.exp(-max(0,u)*14);sch=1. if .02<u<.98 else max(0,1-(u-.98)*9) if u>=.98 else 0;zit=.03*math.sin(t*95)*sch
        gan(J,i,t,(0,zw(-5.1,-3.0,k),.0),math.pi,1.24,sch*(.92+.08*math.sin(t*60)),.10 if sch>.3 else .46,1.,((zw(.2,1.05,k)*(.35+.65*sch)+.10*math.sin(t*38)*sch,.5*sch),(zw(.2,1.05,k)*(.35+.65*sch)+.10*math.cos(t*35)*sch,.5*sch)),(-.10*sch+.05,zit,zit),.16*sch)
        for o,(a,b,c,w,s) in zip(FE,FD):v=max(0,u-.05);key(o,i,T(a*(1-math.exp(-v*5))+.12*math.sin(t*2.5+w),-3.1+(b+3.1)*(1-math.exp(-v*4)),1.4+(c-1.4)*(1-math.exp(-v*5))-.32*v,.5*math.sin(t*3+w),.6*math.cos(t*2.6+w),w+t,s*1.2 if v>0 else .001))
    runde(f);fahrt(lambda u:(Vector((.10,zw(.35,-1.25,sm(.05,.8,u)),zw(1.40,1.75,sm(.05,.8,u))))+beben(u*n/FPS,[TB0,TB0+.12,TB0+.3,TB0+.5,TB0+.7],.085,6),(0,-3.2,zw(1.52,1.86,sm(.05,.8,u)))),27)
if SHOT=='s2':    # ich, völlig ungerührt; Günther schiebt sich ins Bild; Tür steckt in der Wand
    I=ich();J=guenther();key(TU,0,T(-1.5,2.55,1.05,.25,.42,.35));FEX=ob(feder_einzeln());licht((.5,-1.9,2.3),70,(1,.93,.85),.6)
    def f(i,t):
        steh(I,i,t,(-.25,0,0),.0,(.0,0,.10-.22*sm(.45,.8,t)),0.);mund(I,i,t,'L2',off=.70 if t<.35 else .78,blick=(.25*sm(.4,.7,t),0));k=sm(.10,.42,t);gan(J,i,t,(zw(2.3,.72,k),.35,.0),-.25,1.22,0.,.42,1.,((.1,.1),(.1,.1)),(.12,.10*k,.25));u=min(1,t/.62);key(FEX,i,T(-.25+.35*(1-u)*math.cos(t*7),-.05,2.35-.55*u,.25,.5*(1-u)*math.sin(t*7),1.2))
    runde(f);fahrt(lambda u:((.16,-2.95+.12*u,1.60),(.20,0,1.42)),31)
if SHOT=='s3':    # Taler weggeschlagen
    H0=aussen();key(H0.t,0,T(0,0,-9));I=ich();J=guenther();M_=ob(taler(.15));Y0=HY-5.0;TS=WO('L3','geld')+.06;licht((-1.6,Y0-3.,3.),90,(1,.93,.85),.7);licht((0,HY-.3,2.5),70,WARM,.5)
    def f(i,t):
        steh(I,i,t,(-.62,Y0,1),.42,(0,0,.28),.0,1.,0.,None,(-1.42,.35,0,.18) if t<TS+.1 else (zw(-1.42,-.5,sm(TS+.1,TS+.35,t)),.35,0,.10));mund(I,i,t,'L3',off=.8,blick=(.25,0));w=sm(TS-.20,TS-.08,t);h=sm(TS-.05,TS+.05,t);gan(J,i,t,(.68,Y0+.1,1),-.42,1.18,0.,.44,1.,((.95*w-.75*h+.15,.2+1.15*w),(.12,.05)),(.05,0,-.15-.3*h),0.)
    runde(f)
    for i in range(-1,n+1):
        t=i/FPS
        if t<TS:anhand(max(0,i),I,'R',M_,T(.02,-.05,-.12,math.pi/2,0,.35))
        else:u=t-TS;key(M_,i,T(-.25+.9*u,Y0-.55-5.5*u,1.92+2.2*u-3.5*u*u,1.6+14*u,9*u,0))
    fahrt(lambda u:((.05,Y0-3.95+.15*u,2.28),(.03,Y0,1.98)),32)
if SHOT=='s4':    # Günther inhaliert Pommes
    H0=aussen(nah=True);J=guenther();TT_=tuete(FT,24);Y0=HY-5.2;PO=[ob(pomm(.42,.055,k)) for k in range(16)];licht((-1.6,Y0-2.6,3.1),95,(1,.93,.85),.7);TP=WO('L3','günther')
    TA=[.16+.085*k for k in range(16)]
    def f(i,t):
        a=sm(.05,.2,t);sch=a*(.55+.45*math.sin(t*36)) if t<1.45 else 0;gan(J,i,t,(.05,Y0,1),.0,1.3,sch,.0 if a>.5 else .4,.1,((.35,1.25),(.35,1.25)),(-.22*a+.05*math.sin(t*36)*a,.0,.0),0.);key(TT_,i,T(.05,Y0-.62,1.74+.02*math.sin(t*30)*a,-.1,0,0,.92))
        for k,(o,t0) in enumerate(zip(PO,TA)):
            u=(t-t0)/.17
            if u<0 or u>1:key(o,i,T(0,0,-30,s=.001))
            else:p=Vector((.05+.10*math.sin(k*2.4),Y0-.62,2.35)).lerp(Vector((.05,Y0-.40,2.63)),u);key(o,i,T(p.x,p.y-.10*math.sin(u*math.pi),p.z+.22*math.sin(u*math.pi),-1.1*u,.6*math.sin(k)*(1-u),0,1-.5*max(0,u-.7)/.3))
    runde(f);fahrt(lambda u:((.05,Y0-2.75+.35*u,2.42),(.05,Y0,2.34)),33)
if SHOT=='s5':    # endlose Rechnung
    H0=aussen();J=guenther();I=ich();Y0=HY-4.7;W=1.5;L_=6.6;o=ob(bpy.data.meshes.new('rolle'));TR=.10;licht((-2,Y0-3.,3.4),110,(1,.93,.85),.7)
    TX=[('RECHNUNG',.30,'#1d2433',1.0),('KARTOFFEL-LUFT   40',.15,'#4a5266',1.75),('MOND-BLICK   60',.15,'#4a5266',2.20),('ATMEN   300',.15,'#4a5266',2.65),('400',1.05,'#d3203a',3.55),('POMMES',.44,'#d3203a',4.35)];TO=[(_e(),y) for _,_,_,y in TX]
    for (s,gr,c,y),(e,_) in zip(TX,TO):ob(text(s,FT,gr,.004,1.32,c),T(),e)
    P0=Vector((.45,Y0-.55,1.95))
    def weg(s):   # vom Flügel zum Boden, dann auf die Kamera zu
        if s<.95:u=s/.95;return Vector((.45-.40*u,Y0-.55-.35*u,1.95-.895*u**1.3))
        return Vector((.05,Y0-.90-(s-.95),1.055+.004*math.sin(s*9)))
    def h(fr):
        t=fr/24;l=.55+L_*sm(TR,TR+.80,t);g=G();m=46;vs=[]
        for q in range(m+1):p=weg(l*q/m);vs+=[(p.x-W/2,p.y,p.z),(p.x+W/2,p.y,p.z)]
        g.add(vs,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(m)],'cloth','#fffdf4');e=weg(l);r=.05+.15*(1-sm(TR,TR+.80,t));g.tube([(e.x-W/2,e.y-r*.5,e.z+r),(e.x+W/2,e.y-r*.5,e.z+r)],r,'cloth','#f3ecd8',20);old=o.data;o.data=g.mesh('rolle');bpy.data.meshes.remove(old)
    HOOK.append(h)
    def f(i,t):
        l=.55+L_*sm(TR,TR+.80,t);gan(J,i,t,(.45,Y0,1),-.05,1.22,0.,.42,.9,((.35,1.05),(.35,1.05)),(.12,0,.12),.02);steh(I,i,t,(-1.02,Y0-.1,1),.25,(.30,0,.35),.10);mund(I,i,t,'L3',off=1.,blick=(.1,-.25),oh=.45 if not redezeit('L3',t) else 0)
        for (s,gr,c,y),(e,_) in zip(TX,TO):q=weg(y+.55);key(e,i,T(q.x,q.y,q.z+.012,0,0,0) if l>y+.75 else T(0,0,-30,s=.001))
    runde(f);fahrt(lambda u:((.05,Y0-zw(6.3,7.0,sm(0,.7,u)),zw(2.7,3.9,sm(0,.7,u))),(.05,Y0-zw(1.4,3.3,sm(0,.7,u)),zw(1.35,1.0,sm(0,.7,u)))),29)
if SHOT=='s6':    # alle schwimmen in Muschel-Talern
    H0=aussen(nah=True);me=taler(.17);Y0=HY-5.4;rr=random.Random(8);berg=lambda r:1.25*math.exp(-(r/1.25)**2)
    for q in range(620):a=rr.random()*6.28;r=2.9*math.sqrt(rr.random());ob(me,T(r*math.cos(a),Y0+r*math.sin(a)*.8,1.02+berg(r)*rr.uniform(.86,1.02),rr.uniform(-.7,.7),rr.uniform(-.7,.7),rr.random()*6))
    g=G();vs=[(2.7*q/12*math.cos(a),2.15*q/12*math.sin(a),berg(2.7*q/12)*.93) for q in range(13) for a in[k/40*math.tau for k in range(40)]];g.add(vs,[(q*40+k,q*40+(k+1)%40,(q+1)*40+(k+1)%40,(q+1)*40+k) for q in range(12) for k in range(40)],'gold','#ffb32e');ob(g.mesh('berg'),T(0,Y0,1.0))
    NA=NAMEN[:6];PS=[(-1.72,-.75,.25),(1.72,-.70,-.25),(-2.0,1.0,.3),(2.0,1.05,-.3),(-.95,1.9,.1),(0,.18,0)];JJ=[]
    for k,(x,y,a) in enumerate(PS):p=PAL[(k*3+1)%len(PAL)];J=human(None,*p,k%2==1);JJ.append(J);tafel(J,NA[k],FI,1.).location.z=2.45 if k in(2,3) else 1.99;J['tw']=1
    FL=[(ob(me),rr.uniform(-3,3),rr.uniform(-2.2,1.9),rr.random()*3.6,rr.uniform(2.6,4.2),rr.uniform(3,9),rr.random()*6) for _ in range(80)];licht((0,Y0-4.,3.6),170,(1,.9,.7),.9)
    def f(i,t):
        for k,(J,(x,y,a)) in enumerate(zip(JJ,PS)):jubel(J,i,t,(x,Y0+y,1.0+(berg(math.hypot(x,y))*.93-.55 if k==5 else .0)),a,k*1.3,.02 if k==5 else .16,5.6,2,1.,None);mimik(J['F'],i,t,dict(lach=.9,auf=.45+.3*math.sin(t*9+k)),1.,.95)
        for o,x,y,z,v,w,q in FL:h=(z*1.6+4.-v*t)%4.6;key(o,i,T(x,Y0+y,1.15+h,t*w+q,t*w*.6,q))
    runde(f);fahrt(lambda u:((zw(-1.0,.8,sm(0,1,u)),Y0-zw(8.3,7.5,u),zw(2.8,2.6,u)),(0,Y0,2.15)),28)
if SHOT=='s7':    # ich hab eine Kartoffel
    H0=aussen();I=ich();K=kartoffel();Y0=HY-5.6;TK=WO('L4','ich');licht((-1.3,Y0-2.6,2.9),75,(1,.93,.85),.6);g=G();[g.tube([(.24*math.sin(a+q)*math.cos(b),.24*math.cos(a+q),.24*math.sin(a+q)*math.sin(b)) for q in[k/14*5 for k in range(15)]],.008,'straw','#b88a4a',5) for a,b in[(R.random()*6,R.random()*6) for _ in range(26)]];BU=ob(g.mesh('busch'))
    def f(i,t):
        k=sm(TK-.05,TK+.28,t);steh(I,i,t,(0,Y0,1),.0,(zw(.16,-.02,k),0,zw(-.25,.0,sm(.2,.5,t))),0.,1.,0.,(-.12,.15,0,.05),(zw(-.80,-1.36,k),zw(.40,.42,k),0,zw(.12,.16,k)));mund(I,i,t,'L4',trocken=t<TK,off=.72 if t<TK else .95,blick=(0,0),**(dict(lach=.85) if t>TK else {}));key(BU,i,T(-3.2+4.2*t,Y0+1.7,1.25+.16*abs(math.sin(t*7)),0,t*8,0))
        key(K['maul'],i,T(0,-.134,-.045,s=(1.,1,.5+.7*sm(TK+.35,TK+.5,t))))
    runde(f)
    for i in range(0,n+1):anhand(i,I,'R',K['root'],T(-.03,-.06,.16,0,.10*math.sin(i/24*9),.05,.92))
    fahrt(lambda u:((.18,Y0-zw(3.5,2.7,sm(.35,.62,u)),2.28),(.13,Y0,zw(2.12,2.17,u))),33)
HITS=[.025+x+.97*b for b in range(4) for x in(.07,.28,.48)]
if SHOT in('sh1','sh2'):    # HUSS HUSS HUSS: Kartoffel dribbeln, bei jedem Schlag spritzen Pommes
    H0=aussen(nah=SHOT=='sh2');I=ich();K=kartoffel();OFF=0. if SHOT=='sh1' else 1.94;Y0=HY-5.9;rr=random.Random(5);AN=[h-OFF for h in HITS];PX_=.46;PY_=Y0-.42;licht((-1.8,Y0-2.8,2.7),110,WARM,.6)
    def ball(t):   # Höhe: am Boden genau auf dem Schlag, dazwischen Wurfbogen zur Hand
        v=[a for a in AN if a<=t];w=[a for a in AN if a>t];a=v[-1] if v else AN[0]-.35;b=w[0] if w else a+.5;u=(t-a)/(b-a);return (4*u*(1-u))**.75*min(.66,.40+.7*(b-a)),min(t-a,b-t)
    TE=[];PO=[pomm(.46,.060,k) for k in range(8)]
    for h in AN:
        if h>-.2:
            for q in range(9 if SHOT=='sh1' else 14):a=rr.random()*6.28;v=rr.uniform(.8,2.6);TE.append((ob(rr.choice(PO)),h,(PX_,PY_,1.12),(v*math.cos(a),v*math.sin(a)*.8,rr.uniform(3.2,6.4)),(rr.uniform(-12,12),rr.uniform(-9,9),rr.uniform(-5,5))))
    wurfteile(TE,0,n,FPS)
    if SHOT=='sh2':
        LG=[ob(rr.choice(PO)) for _ in range(420)];LP=[]
        for q,o in enumerate(LG):a=rr.random()*6.28;r=1.5*math.sqrt(rr.random());hz=1.9*max(0,1-(r/1.55)**1.4);LP.append((q/420,T(-1.35+r*math.cos(a),Y0+1.35+r*math.sin(a)*.8,1.03+hz*rr.uniform(.55,1.),rr.uniform(-1.8,1.8),rr.uniform(-1.8,1.8),rr.random()*6)))
        G_=guenther();ZU=[(1.72,1.0,-.35),(2.05,2.3,-.4)];ZJ=[]
        for k,p in enumerate(ZU):J=human(None,*PAL[(k*2+3)%len(PAL)],k%2==0);tafel(J,NAMEN[6+k],FI).location.z=2.5 if k else 1.99;ZJ.append(J)
        for o,(q,M) in zip(LG,LP):
            t0=AN[6]+(AN[11]-AN[6])*max(0,(q-.35)/.65) if q>.35 else -1
            for i in(-1,*[k for k in range(0,n+1) if abs(k/24-t0)<.3]):
                t=i/24;u=min(1,max(0,(t-t0)/.16)) if t0>=0 else 1;key(o,i,Matrix.Translation((0,0,1.4*(1-u)))@M@T(s=max(.001,u)))
    def f(i,t):
        z,d=ball(t);s_=max(0,1-d/.05);key(K['root'],i,T(PX_,PY_,1.20+z-.05*s_,3*math.sin(t*3),0,.3*math.sin(t*9),(1.05*(1+.30*s_),1.05*(1+.30*s_),1.05*(1-.38*s_))));key(K['maul'],i,T(0,-.134,-.045,s=(1.2,1,1.5)))
        w=min(1,z/.66);steh(I,i,t,(0,Y0,1),.18,(.24-.14*w,.0,-.20),.42-.10*w,1.,-.105+.03*w,(-.75+.25*math.sin(t*6),1.15,0,.22),(-.40-.42*w,.30+.55*w,0,-.14),(-.62,.95),(-.30,.85));mund(I,i,t,None,off=.84,blick=(-.05,.0),angst=.35,oh=.85*max(0,1-d/.09))
        if SHOT=='sh2':
            gan(G_,i,t,(.75,Y0+1.75,1),-.12,1.2,0.,.40,.7,((.15,.9),(.15,.9)),(.16*max(0,1-d/.09),0,.1));
            for k,(J,(x,y,a)) in enumerate(zip(ZJ,ZU)):an(J,i,t,(x,Y0+y,1),a,kopf=(.20*max(0,1-d/.09),0,.2));mimik(J['F'],i,t,dict(lach=0,oh=.8),1.,1.)
    runde(f)
    if SHOT=='sh1':fahrt(lambda u:(Vector((zw(-.55,.85,sm(0,1,u)),Y0-2.65,1.42))+beben(u*n/FPS,AN,.03,12),(.12,Y0-.1,1.62)),29)
    else:fahrt(lambda u:(Vector((zw(.4,-.2,u),Y0-zw(4.6,6.0,sm(0,1,u)),zw(2.3,2.75,u)))+beben(u*n/FPS,AN,.04,12),(.32,Y0+.5,1.95)),28)
def haufen(cx,cy,R0,Hh,nn,seed=3,z0=1.03):
    rr=random.Random(seed);PO=[pomm(.46,.060,k) for k in range(8)]
    for _ in range(nn):a=rr.random()*6.28;r=R0*math.sqrt(rr.random());hz=Hh*max(0,1-(r/R0)**1.4);ob(rr.choice(PO),T(cx+r*math.cos(a),cy+r*math.sin(a)*.8,z0+hz*rr.uniform(.55,1.),rr.uniform(-1.8,1.8),rr.uniform(-1.8,1.8),rr.random()*6))
if SHOT=='s8':    # Pommes 399
    H0=aussen(nah=False);I=ich();K=kartoffel();P1=ob(pomm(.50,.066,3));Y0=HY-5.8;haufen(-.2,Y0+1.65,2.2,2.3,760);TS=WO('L5','stromausfall');licht((-1.5,Y0-2.6,3.),90,(1,.93,.85),.6);SW=G();SW.ell((0,0,0),(.012,.008,.018),'spray','#dff6ff',10);SW=SW.mesh('tr')
    def f(i,t):
        k=sm(.05,.35,t);steh(I,i,t,(0,Y0,1),0,(-.10*k+.06*math.sin(t*9)*(1-k),0,.12),.05,1.,0.,(-.15,.35,0,.10),(-2.55*k-.2,.25,0,-.12));mund(I,i,t,'L5',off=.96,blick=(.1,.12),lach=.35,angst=.2);key(K['root'],i,T(-.72,Y0-.25,1.20+.10*abs(math.sin(t*9)),0,.08*math.sin(t*9),.25))
    runde(f);[ob(SW,T(x,-.247-.012*q,z),I['head']) for q,(x,z) in enumerate(((-.13,.42),(.10,.45),(.165,.30)))]
    for i in range(0,n+1):anhand(i,I,'R',P1,T(0,-.02,.16,.15,.10,.2))
    fahrt(lambda u:((.0,Y0-zw(4.4,2.9,sm(0,.8,u)),2.05),(-.02,Y0,zw(2.25,2.32,u))),31)
if SHOT=='s9':    # Stromausfall: nur Augen
    himmel((0,0,0),(0,0,0),(0,0,0),.5,0,(0,0,0),0.,stren=0.,ge=0.)
    def aug(cols,r,x0,z0,ab,ir,y=0):
        A=[]
        for s in(-1,1):e=_e();ob_=G();ob_.ell((0,0,0),(r,.02,r*1.08),'glow',cols,28);ob(ob_.mesh('w'),None,e);g=G();g.ell((0,-.03,0),(r*.46,.012,r*.50),'eye','#000000',22);p=ob(g.mesh('p'),None,e);g=G();g.ell((-r*.18,-.05,r*.2),(r*.11,.006,r*.11),'glow','#fff',8);ob(g.mesh('q'),None,e);A.append((e,p,x0+s*ab,z0,r))
        return A
    IA=aug('#fffaf0',.105,-.28,2.0,.14,0);KA=aug('#fff3d0',.066,.36,1.42,.085,0,-.1);GA=aug('#ff7a14',.19,.10,2.72,.27,0,.3);TG=C0['s10']-C0['s9']-.62;TA_=WO('L5b','ich')
    def f(i,t):
        def z_(A,off,bx,bz,y,dr=0.):
            for e,p,x,z,r in A:key(e,i,T(x,y,z if off>.06 else -60,0,dr,0,(1,1,max(.02,off))));key(p,i,T(bx*r,0,bz*r))
        bl=lambda t0:min(1,abs(t-t0)/.07)
        z_(IA,(sm(.32,.42,t))*bl(.95)*bl(1.12)*(1. if t<TG+.12 else 1.25),(-.35 if t<.75 else .45*sm(TA_,TA_+.15,t)),(-.45*sm(TA_,TA_+.15,t)+.8*sm(TG+.12,TG+.22,t)),0)
        z_(KA,sm(.62,.72,t)*bl(1.35)*(1.+.12*math.sin(t*50)*(t>TA_)),-.35+.03*math.sin(t*50),.35+.35*sm(TG+.15,TG+.25,t),-.1);z_(GA,.62*sm(TG,TG+.07,t),-.1,-.35,.3)
    runde(f);fahrt(lambda u:((0,-4.6+.25*u,2.05),(0,0,2.02)),36)
if SHOT=='s10':    # es klingelt: Tür auf, Fisch
    F_=fischglas(FT);I=ich();TO_=WO('L6','ein');TF=WO('L6','vom');licht((.4,-4.6,2.6),90,(1,.93,.85),.6)
    def f(i,t):
        k=sm(TO_-.22,TO_+.12,t);key(TU,i,SCH@T(.012*math.sin(t*90)*(t<.35),0,0,0,0,-1.95*k*-1.));fan(F_,i,t,(.0,zw(-5.2,-4.05,sm(TO_,TO_+.45,t)),-.0),math.pi,.92,0.,.0);steh(I,i,t,(1.02,-1.35,0),math.pi+.45,(0,0,0),0.,1.);mimik(I['F'],i,t,dict(lach=0),1.,.8)
    runde(f);fahrt(lambda u:((-.35,zw(.45,-1.75,sm(.28,.92,u)),1.62),(.05,-3.8,zw(1.40,1.52,sm(.3,.9,u)))),30)
if SHOT=='s11':    # Finanzfisch groß
    H0=aussen(nah=False);F_=fischglas(FT);Y0=HY-5.;licht((-.9,Y0-2.0,3.5),85,(1,.95,.9),.35);TV=WO('L7','versteuert')
    def f(i,t):a=.5+.5*math.sin(t*27);fan(F_,i,t,(0,Y0,1),.0,1.,a if redezeit('L7',t) else .05,.10*math.sin(t*3),.02*math.sin(t*8))
    runde(f);fahrt(lambda u:((.12,Y0-zw(2.45,1.75,sm(.25,.75,u)),2.98),(.0,Y0-.56,zw(2.80,2.90,sm(.25,.75,u)))),37)
if SHOT=='s12':    # Moment …
    H0=aussen(nah=False);I=ich();K=kartoffel();F_=fischglas(FT);G_=guenther();Y0=HY-5.8;haufen(-1.9,Y0+2.2,1.7,1.7,420);licht((-1.2,Y0-2.4,2.9),80,(1,.93,.85),.6);TH_=WO('L8','heute')
    def f(i,t):
        k=sm(.15,.45,t);steh(I,i,t,(0,Y0,1),0,(.02,0,zw(-.55,0.,k)),0.,1.);mund(I,i,t,'L8',off=.86+.14*sm(TH_-.1,TH_+.2,t),blick=(zw(-.3,0,k),0));fan(F_,i,t,(-1.18,Y0+.75,1),.30,1.,.0);gan(G_,i,t,(1.15,Y0+.85,1),-.28,1.2,0.,.40,.5,((.1,.1),(.1,.1)),(0,0,zw(-.1,.35,sm(.5,.8,t))));key(K['root'],i,T(.40,Y0-.35,1.20,0,0,-.15,1.05));key(K['maul'],i,T(0,-.134,-.045,s=(.7,1,.4)))
    runde(f);fahrt(lambda u:((.0,Y0-zw(4.2,2.15,sm(.30,1.,u)),zw(2.2,2.42,u)),(0,Y0,zw(2.05,2.40,sm(.3,1.,u)))),30)
if SHOT=='s13':    # Kalender: FREITAG
    tag();g=G();g.box((0,.35,2.2),(9,.2,9),'matte','#fff0d6',.02);[g.box((q*.9,.24,2.2),(.86,.03,9),'wood',V('#c9925a',.08),.01) for q in range(-5,6)];g.box((0,.14,2.2),(2.0,.08,2.6),'matte','#ffffff',.03);g.box((0,.08,3.22),(2.0,.10,.56),'matte','#e3202f',.03);[g.tube([(x,.08,3.42),(x,-.02,3.55),(x,.12,3.62)],.030,'gold','#ffc64a',8) for x in(-.7,-.35,0,.35,.7)];ob(g.mesh('kal'));M=T(rx=math.pi/2);ob(text('DEZEMBER',FT,.30,.004,1.7,'#ffffff'),T(0,.025,3.20)@M);TF=WO('L8','freitag')
    A=_e();ob(text('25',FT,1.05,.01,1.5,'#e3202f'),T(0,.085,2.42)@M,A);W_=_e();ob(text('FREITAG',FT,.46,.05,1.75,'#1d2433',None,.008),M,W_);B=_e();g=G();g.box((0,0,-1.02),(1.9,.012,1.98),'cloth','#fffdf6',.004);ob(g.mesh('blatt'),None,B);ob(text('24',FT,1.05,.004,1.5,'#1d2433'),T(0,-.012,-.62)@M,B);ob(text('DONNERSTAG',FT,.30,.004,1.7,'#5a6478'),T(0,-.012,-1.5)@M,B);licht((-1.5,-3,4),160,(1,.95,.88),.6)
    def f(i,t):
        u=max(0,t-(TF-.22));key(B,i,T(-.9*u-2.2*u*u,.07-2.8*u,2.93+.9*u-2.*u*u,-2.6*u,1.3*u,.5*u));k=min(1,max(0,(t-TF+.04)/.10));key(W_,i,T(0,.07-1.6*(1-k),1.32,0,-.035,0,max(.001,(1+1.9*(1-k))*(k>0))))
    runde(f);fahrt(lambda u:(Vector((.0,zw(-3.9,-3.3,sm(0,1,u)),2.3))+beben(u*n/FPS,[TF+.05,TF+.55,TF+.80,TF+1.05,TF+1.25],.07,6),(0,0,2.08)),34)
BEAT=60/128
def takt(t):return (t+C_-C0['s14'])/BEAT
def wipp(t):return abs(math.sin(math.pi*takt(t)))
def spritzer(P,t0,nn=170,v0=(4,11),seed=2,r=.09):
    rr=random.Random(seed);g=G();g.ell((0,0,0),r,'spray','#e8fbff',8);me=g.mesh('tropf')
    for _ in range(nn):
        o=ob(me);a=rr.random()*6.28;v=rr.uniform(*v0);w=rr.uniform(.8,4.2);s=rr.uniform(.4,1.9)
        for i in range(-1,n+1):
            t=i/FPS-t0
            if t<0:
                if i<0 or t>-.1:key(o,i,T(0,0,-50,s=.001))
                continue
            z=.2+v*t-4.9*t*t
            if z<-.5:key(o,i,T(0,0,-50,s=.001));break
            key(o,i,T(P[0]+(1.1+w*t)*math.cos(a),P[1]+(1.1+w*t)*math.sin(a),z,s=(s,s,s*1.3)))
def oma():
    O=human(None,'#f3c9a8','#dcdce4','#b58be0','#6f4f8f',wer='f2');beuge(O);g=G()
    for s in(-1,1):x,z,r=.098,.262,.066;g.tube([(s*x+r*math.cos(a),-.266+.05*abs(s*x+r*math.cos(a)),z+r*math.sin(a)) for a in[q/24*math.tau for q in range(24)]],.0075,'shell','#3a2a5a',8,closed=True);g.tube([(s*(x+r),-.252,z),(s*.215,-.05,z+.02)],.006,'shell','#3a2a5a',6)
    g.tube([(-.034,-.268,z+.01),(0,-.278,z+.018),(.034,-.268,z+.01)],.007,'shell','#3a2a5a',6);ob(g.mesh('brille'),None,O['head']);du=huelle([((0,.10,.55),(.115,.11,.10))],.012,4);du.materials.clear();du.materials.append(mat('cloth'));faerb(du,C('#c8c8d2'));fell(du,9000,lambda p:.018+0*p[:,0],lambda p:np.stack([-(p[:,1]-.10),p[:,0],.3+0*p[:,0]],1),lambda p,rg:(np.array(C('#d6d6e0'))*rg.uniform(.75,1.2,len(p))[:,None],np.ones(len(p),bool)),O['head'],.0016,3);ob(du,None,O['head'])
    return O
def tanzarm(b,ph=0.):s=math.sin(math.pi*b+ph);return (1.75+.5*s,.6+.5*s),(1.75-.5*s,.6-.5*s)
if SHOT in('s14','s15','s16'):
    y0=strandbuehne();HOOK.append(salz((0,y0-3 if SHOT!='s14' else y0-9,.8),(16,14,9),700,3.2,.032,.25 if SHOT=='s14' else -2.));licht((0,y0+5,4.4),240,(1,.92,.82),.9);PP=[palm(7.5,k) for k in(1,2)];[ob(PP[k%2],T(x,y,.9,0,.12*np.sign(x),k)) for k,(x,y) in enumerate(((-5.2,y0-1.2),(5.4,y0-1.),(-7.4,y0+1.2),(7.6,y0+1.4)))]
    P_=papafrita()
if SHOT=='s14':    # Papa Frita bricht aus dem Meer
    PYY=y0-15.;spritzer((0,PYY+1.5,0),.10,260,(7,21),2,.17);spritzer((0,PYY+2.5,0),.32,150,(4,13),5,.15);I=ich();K=kartoffel();G_=guenther()
    def f(i,t):
        u=max(0,t-.08);k=1-math.exp(-u*6.5)*math.cos(u*7);b=takt(t);A,B=tanzarm(b);pan(P_,i,(0,PYY,zw(-21,-3.4,k)),math.pi,7.4,.45+.55*wipp(t),.10*math.sin(math.pi*b)*sm(.5,.8,t),0.,(A[0]*min(1,k),A[1]),(B[0]*min(1,k),B[1]),(0,0),(0,0),0.,.10*(1-wipp(t))*sm(.5,.8,t))
        steh(I,i,t,(-.75,y0+1.6,1),math.pi+.1,(-.25,0,0),-.08,1.,0.,(-.3,.4),(-.3,.4));gan(G_,i,t,(.85,y0+1.7,1),math.pi-.1,1.2,.0,.1,0.,((.6*sm(.2,.4,t),.1),(.6*sm(.2,.4,t),.1)),(-.25,0,0));key(K['root'],i,T(.05,y0+2.0,1.2+.25*abs(math.sin(t*10)),0,0,math.pi,1.1))
    runde(f);fahrt(lambda u:(Vector((zw(.4,-.2,u),y0+zw(7.6,6.9,u),1.75))+beben(u*n/FPS,[.10,.3,.5],.12,6),(0,y0-8,zw(3.4,6.0,sm(0,.4,u)))),23)
if SHOT=='s15':    # alle tanzen
    I=ich();G_=guenther();F_=fischglas(FT);KK=[kartoffel()];JJ=[];XX=[(-2.0,-.9),(2.1,-.8),(-2.75,-2.6),(2.85,-2.5),(-1.35,-3.0),(1.45,-3.0)]
    for k,(x,y) in enumerate(XX):J=human(None,*PAL[(k*3+2)%len(PAL)],k%2==0);tafel(J,NAMEN[9+k],FI).location.z=(1.99,2.55,3.05)[k//2];JJ.append(J)
    def f(i,t):
        b=takt(t);w=wipp(t);s=math.sin(math.pi*b);A,B=tanzarm(b);pan(P_,i,(0,y0-6.6,.3),math.pi,2.75,.35+.65*w,.13*s,0.,A,B,(.25*max(0,s),.5*max(0,s)),(.25*max(0,-s),.5*max(0,-s)),.35*w,.12*(1-w))
        steh(I,i,t,(-.95,y0+.6,1),math.pi+.25*s,(-.05,.12*s,0),0.,1.,.13*w,(-2.5-.3*s,.5,0,.2),(-2.5+.3*s,.5,0,-.2),(-.35*max(0,s),.5*max(0,s)),(-.35*max(0,-s),.5*max(0,-s)),.10*s);mimik(I['F'],i,t,dict(lach=1.,auf=.35+.5*w),1.,.95)
        gan(G_,i,t,(.10,y0+.75,1),math.pi-.3*s,1.22,.25+.75*w,.15,0.,((1.5+.6*s,.2),(1.5-.6*s,.2)),(-.10,.25*s,0),0.,0.,.17*w,.07*(1-w));fan(F_,i,t,(1.28,y0+.55,1+.10*w),math.pi+.35*s,.92,w,0.,.10*s);key(KK[0]['root'],i,T(-.42,y0+1.75,1.2+.45*w,0,.35*s,math.pi+s,1.15*(1-.0)));key(KK[0]['maul'],i,T(0,-.134,-.045,s=(1.2,1,.6+.9*w)))
        for k,(J,(x,y)) in enumerate(zip(JJ,XX)):jubel(J,i,t,(x,y0+y,1),math.pi,0. if k%2 else math.pi/2,.0,math.pi/BEAT,2);key(J['root'],i,T(x,y0+y,1+.16*w,0,0,math.pi+.22*s*(1 if k%2 else -1)));mimik(J['F'],i,t,dict(lach=1.,auf=.3+.5*w),1.,.95)
    runde(f);fahrt(lambda u:((zw(-1.0,.9,sm(0,1,u)),y0+zw(7.0,7.8,u),zw(2.1,2.7,u)),(0,y0-1.4,zw(2.6,3.0,u))),27)
if SHOT=='s16':    # Oma übertreibt
    O=oma()
    JJ=[];XX=[(-1.45,-1.2),(1.5,-1.1),(-2.35,-3.0),(2.4,-3.0)]
    for k,(x,y) in enumerate(XX):J=human(None,*PAL[(k*3+5)%len(PAL)],k%2==1);tafel(J,NAMEN[(15+k)%len(NAMEN)],FI).location.z=2.95 if k>1 else 1.99;JJ.append(J)
    TS_=1.62;g=G();rr=random.Random(3);KR=[]
    for q in range(11):
        a=q/11*6.28;P=[Vector((.35*math.cos(a),.35*math.sin(a),0))]
        for k in range(7):a+=rr.uniform(-.45,.45);P.append(P[-1]+Vector((math.cos(a),math.sin(a),0))*.42)
        g.tube(P,[.020*(1-k/9) for k in range(8)],'matte','#5a3a20',6)
    RI=ob(g.mesh('riss'))
    def f(i,t):
        b=takt(t);w=wipp(t);s=math.sin(math.pi*b);A,B=tanzarm(b);pan(P_,i,(0,y0-6.6,.3),math.pi,2.75,.35+.65*w,.13*s,0.,A,B,(0,0),(0,0),.3*w,.12*(1-w))
        sp=sm(.95,1.12,t);u=(t-1.05)/(TS_-1.05);h=1.9*4*u*(1-u) if 0<u<1 else 0;ld=max(0,1-abs(t-TS_-.05)/.12);v=1-sp
        steh(O,i,t,(0,y0+.9,1),math.pi+.35*s*v+(6.283*sm(1.05,TS_,t)),(-.05,.15*s*v,0),.0,1.05,.15*w*v+h-.16*ld,(-2.6-.35*s*v,.5,0,.2),(-2.6+.35*s*v,.5,0,-.2),(-.5*max(0,s)*v-1.1*(h>.3)-.7*ld,.7*max(0,s)*v+1.7*(h>.3)+1.2*ld),(-.5*max(0,-s)*v-1.1*(h>.3)-.7*ld,.7*max(0,-s)*v+1.7*(h>.3)+1.2*ld),.12*s*v,.10*ld);mimik(O['F'],i,t,dict(lach=1.,auf=.5+.4*w),1.,.98)
        for k,(J,(x,y)) in enumerate(zip(JJ,XX)):jubel(J,i,t,(x,y0+y,1),math.pi,0,.0,math.pi/BEAT,2);key(J['root'],i,T(x,y0+y,1+.16*w*(t<TS_)+(.9*4*max(0,(t-TS_)/.6)*(1-max(0,(t-TS_)/.6)) if TS_<t<TS_+.6 else 0),0,0,math.pi));mimik(J['F'],i,t,dict(lach=1.,auf=.3+.5*w) if t<TS_ else dict(lach=0,oh=1.),1.,1.)
        key(RI,i,T(0,y0+.9,1.0+.012,0,0,0,(max(.001,1.6*sm(TS_,TS_+.12,t)),)*2+(1,)))
    runde(f);TE_=[];SK=G();SK.ell((0,0,0),.028,'matte','#e9c98f',7);SK=SK.mesh('korn');[TE_.append((ob(SK),TS_,(.3*math.cos(a),y0+.9+.3*math.sin(a),1.05),(v*math.cos(a),v*math.sin(a),rr.uniform(2,6)),(1,1,1))) for a,v in[(rr.random()*6.28,rr.uniform(.8,3.6)) for _ in range(190)]];wurfteile(TE_,0,n,FPS,1.0);fahrt(lambda u:(Vector((.1,y0+zw(6.8,6.0,u),zw(1.85,1.6,u)))+beben(u*n/FPS,[TS_,TS_+.1,TS_+.2],.20,6),(0,y0+.2,zw(2.15,2.45,u))),29)
def mond(z0=0.,r0=60.):
    m,N_,b,o=newmat('mond');P=N_.n('ShaderNodeTexCoord').outputs['Object'];q=N_.noise(P,.35,8);v=N_.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':.42});kr=N_.ss(v.outputs[0],.10,.34);kr2=N_.ss(N_.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':1.5}).outputs[0],.08,.30);N_.set(b,'Base Color',N_.mix(N_.math('MULTIPLY',kr,N_.ss(q,.2,.8)),hx('#8a8c9c'),hx('#d6d8e4')));N_.set(b,'Roughness',.95);h=N_.math('ADD',N_.math('MULTIPLY',kr,1.),N_.math('ADD',N_.math('MULTIPLY',kr2,.25),N_.math('MULTIPLY',N_.noise(P,5.,6),.12)));N_.set(b,'Normal',N_.bump(h,.9,.35));g=G();g.ell((0,0,-r0),r0,'stone','#fff',220);me=nurmat(g.mesh('mond'),m);ob(me,T(0,0,z0))
def all_():
    himmel((.002,.003,.012),(.004,.006,.024),(.008,.010,.04),.55,-2.4,(1.,.95,.88),4.2,stren=1.,ge=0.,clouds=1.4,stars=5.)
def erde(p,r):
    m,N_,b,o=newmat('erde');P=N_.n('ShaderNodeTexCoord').outputs['Object'];q=N_.noise(P,1.4/r*3,7);w=N_.noise(P,2.4/r*3,8);c=N_.mix(N_.ss(q,.50,.54),hx('#1467b8'),hx('#4c9a48'));c=N_.mix(N_.ss(w,.52,.66),c,(.95,.97,1.));N_.set(b,'Base Color',c);N_.set(b,'Roughness',.6);N_.set(b,'Emission Color',c);N_.set(b,'Emission Strength',.18);g=G();g.ell((0,0,0),r,'stone','#fff',90);ob(nurmat(g.mesh('erde'),m),T(*p,.4,.3,0))
if SHOT=='s17':    # Oma hat übertrieben – jetzt sind wir im Weltall
    all_();erde((9,46,-15),17);g=G();n_a,n_r=72,14;vs=[];cs=[]
    for i in range(n_r+1):
        u=i/n_r
        for j in range(n_a):a=j/n_a*math.tau;r=5.6*(1+.07*math.sin(3*a+1)+.04*math.sin(7*a));q=noise.noise(Vector((math.cos(a)*2.2,math.sin(a)*2.2,u*4)));vs.append(((r*(1-u)**.62*(1+.18*q))*math.cos(a),(r*(1-u)**.62*(1+.18*q))*math.sin(a),-.15-5.2*u+.5*q*(u>0)));cs.append(V('#b98a55' if u<.12 else '#7d5b42',.10))
    g.add(vs,[(i*n_a+j,(i+1)*n_a+j,(i+1)*n_a+(j+1)%n_a,i*n_a+(j+1)%n_a) for i in range(n_r) for j in range(n_a)],'stone',cs);top=[(0,0,.12)]+[(vs[j][0]*.97,vs[j][1]*.97,.05) for j in range(n_a)]+[(vs[j][0],vs[j][1],-.15) for j in range(n_a)];g.add(top,[(0,j+1,(j+1)%n_a+1) for j in range(n_a)],'matte','#e9c98f');g.add(top[1:],[(j,(j+1)%n_a,n_a+(j+1)%n_a,n_a+j)[::-1] for j in range(n_a)],'matte','#dcb67c');ob(g.mesh('scholle'));HU=Huette(T(-1.7,1.6,.08,0,0,.25),1,font=FT);HU.auf(0,0);PP=[palm(6,k) for k in(1,2)];ob(PP[0],T(2.9,1.8,0,0,.12,0));ob(PP[1],T(-4.2,-.4,0,0,-.15,2))
    TT=[tuft(k,300,1.1,.24) for k in(1,2)];rr=random.Random(4);[ob(TT[q%2],T(4.6*math.sqrt(rr.random())*math.cos(a:=rr.random()*6.28),2.+2.6*math.sin(a)*rr.random(),.05,0,0,q)) for q in range(22)]
    I=ich();O=oma();G_=guenther();K=kartoffel();F_=fischglas(FT);PO=[ob(pomm(.6,.08,k)) for k in range(34)];PD=[(rr.uniform(-7,7),rr.uniform(-6,5),rr.uniform(.8,7),rr.random()*6,rr.uniform(-1,1)) for _ in PO];TJ=WO('L9','jetzt');licht((-2,-5.2,3),160,(1,.94,.88),.8)
    def f(i,t):
        k=sm(TJ-.15,TJ+.5,t);steh(I,i,t,(-.32,-2.7,.08),0,(0,0,.18-.18*k),0.,1.,.10*k*(1+math.sin(t*2)));mund(I,i,t,'L9',off=.72,blick=(.2*(1-k),0));steh(O,i,t,(.42,-2.65,.08),-.12,(0,0,-.1),0.,1.,.14*k*(1+math.sin(t*2+1)));mimik(O['F'],i,t,dict(lach=.85,angst=0),1.,.95,(-.1,0));gan(G_,i,t,(1.65,-1.6,.08+.5*k),-.2,1.15,.0,.1,0.,((.5+.3*math.sin(t*6),0),(.5+.3*math.cos(t*6),0)),(0,.2*k,0));fan(F_,i,t,(-1.75,-1.9,.08+.45*k),.2,.95,.3);key(K['root'],i,T(.95,-2.9,.30+.7*k+.05*math.sin(t*3),.4*k,.6*k*t,-.2,1.05))
        for o,(x,y,z,a,b) in zip(PO,PD):key(o,i,T(x+.2*math.sin(t+a),y,z+.15*math.sin(t*1.2+a),a+b*t,a*2+b*t*.7,a))
    runde(f);fahrt(lambda u:((zw(.05,1.6,(k:=sm(.40,.95,u))),zw(-5.3,-17.5,k),zw(1.42,3.6,k)),(zw(.05,.3,k),zw(-2.7,0,k),zw(1.30,.2,k))),30)
if SHOT=='s18':    # Mond: Miete.
    all_();mond();erde((-13,60,24),8.5);HU=Huette(T(0,0,-.05),1,font=FT);G_=guenther(True);licht((0,-1.2,1.9),55,(1.,.75,.45),.4);licht((-1.8,-6.,2.6),120,(.80,.88,1.),.7);TM=WO('L10','miete')
    for i in range(-1,n+1):HU.auf(i,-1.75*sm(.0,TM+.12,i/FPS))
    def f(i,t):s=max(0,min(1,(t-TM)/.12))*max(0,1-(t-TM-.75)/.2) if t>TM else 0;gan(G_,i,t,(.0,zw(-1.55,-2.78,sm(.02,TM+.15,t)),.06),0,1.02,s*(.35+.25*math.sin(t*22)),.22,.85,((.12,.12),(.12,.12)),(.06,.0,0))
    runde(f);fahrt(lambda u:((.05,zw(-8.6,-5.0,sm(0,1.,u)),zw(1.7,1.5,u)),(0,-2.4,zw(1.75,1.52,sm(0,1,u)))),31)
if SHOT=='s19':    # rausgeworfen, Hütte ist frei
    H0=aussen();I=ich();G_=guenther();K=kartoffel();Y0=HY-3.0;licht((-1.7,HY-9.6,3.2),120,(1,.93,.85),.7);B,TX=schild('dein.name',FI,w=2.3,sz=.36) if 0 else (None,None);S1=_e();b,t1=schild('Kartoffel-WG',FI,w=2.35,sz=.32);ob(b,None,S1);ob(t1,T(0,-.06,.72,math.pi/2),S1);t2=text('@dein.name',FI,.36,.012,2.1,'#d3203a');ob(t2,T(0,.13,.72,math.pi/2,0,math.pi),S1);g=G();g.box((0,.10,.72),(2.35,.03,.56),'matte','#fff3b8',.01);ob(g.mesh('rs'),None,S1);MT=G();MT.box((0,0,.02),(1.02,.72,.05),'straw','#8a5a30',.015);MT=ob(MT.mesh('matte'));TF_=WO('L11','frei');TH2=WO('L11','folg')
    for i in range(-1,n+1):t=i/FPS;H0.auf(i,-1.9*(1-math.exp(-max(0,t-.02)*22))+1.9*sm(.72,.88,t))
    def f(i,t):
        k=1-math.exp(-max(0,t-.06)*4.6);y=zw(HY-1.85,HY-6.35,k);auf_=0.;zi=.06*max(0,1-t/.7)*math.sin(t*40);key(MT,i,T(-.35*k,y,1.05,0,0,.18*k));w=sm(TH2-.1,TH2+.15,t);wk=math.sin(t*11)*w
        steh(I,i,t,(-.35*k,y+.10,1.05-.50),.18*k,(-.05,.03*math.sin(t*3),0),-.10-.12*(1-k),1.,zi,(-.35-.9*(1-k),.35+.5*(1-k),0,.35),(-.35-.9*(1-k)-1.85*w,.35+.6*w+.35*wk,0,-.35*(1-.5*w)),(-1.52,.10+.10*(1-k)),(-1.46,.16));mund(I,i,t,'L11',trocken=False,off=.96,blick=(0,.04),lach=.55)
        gan(G_,i,t,(0,HY-1.2-1.15*sm(.03,.15,t)+1.3*sm(.36,.68,t),1.10),0,1.02,0.,.4,.9,((.2,1.4*max(0,1-t/.3)),(.2,1.4*max(0,1-t/.3))),(0,0,0));d=sm(TF_-.12,TF_+.22,t);key(S1,i,T(1.50,HY-4.1,1.,0,0,-.18+math.pi*d,.80));key(K['root'],i,T(-1.17,HY-5.35,1.2+.22*abs(math.sin(t*7))*sm(TH2,TH2+.1,t),0,.1*math.sin(t*7),.25,1.12));key(K['maul'],i,T(0,-.134,-.045,s=(1,1,.5+.6*w)))
    runde(f);fahrt(lambda u:((zw(.5,.42,u),HY-zw(11.4,10.6,sm(0,1,u)),zw(2.35,2.15,u)),(.42,HY-4.6,zw(2.05,1.95,u))),30)
if SHOT=='s20':    # Und bring Pommes mit.
    H0=aussen();G_=guenther();K=kartoffel();TU_=n/FPS-.30;licht((-1.2,HY-6.6,3.),90,(1,.93,.85),.6);TT_=tuete(FT,0);TB_=WO('L11','und')
    for i in range(-1,n+1):t=i/FPS;H0.auf(i,-1.9*sm(.02,.28,t)+1.9*sm(TU_,TU_+.10,t))
    def f(i,t):
        gan(G_,i,t,(0,zw(HY-1.1,HY-2.95,sm(.20,.48,t))+1.75*sm(TU_-.30,TU_-.07,t),1.10),0,1.02,0.,.42,.8,((.25,1.15),(.25,1.15)),(.04,.22*sm(.75,.95,t),0));key(TT_,i,T(.0,zw(HY-1.1,HY-2.95,sm(.20,.48,t))-.52+1.75*sm(TU_-.30,TU_-.07,t),1.62,.0,0,0,.8));u=sm(.45,.70,t);key(K['root'],i,T(0,zw(HY-1.5,HY-3.36,sm(.20,.48,t))+1.75*sm(TU_-.30,TU_-.07,t),1.31+.0*u,0,0,0,1.0));key(K['maul'],i,T(0,-.134,-.045,s=(.8,1,.45)))
    runde(f);fahrt(lambda u:(Vector((.12,HY-zw(7.0,6.0,sm(0,1,u)),2.15))+beben(u*n/FPS,[TU_+.08],.09,9),(.08,HY-2.8,1.98)),32)
