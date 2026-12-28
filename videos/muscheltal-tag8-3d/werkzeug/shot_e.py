exec(open(HIER+'/vorspann8.py').read())
NM8=['nele.west0','l4n4.2202','luana.mus1c','_bxsti7','minuscha99','wilma.bchmn','nxemi.blk','buddiesmum91','e.l0780','melinaa.hrm']
def person(*a,name,wer,tag8=False):
    A=human(None,*a,wer=wer)
    if tag8:TAGS.append((A,tf(A,name,1.99),1.99))
    return A
if SHOT=='e1':    # Celine auf ihrer Bühne auf dem Steg der Strandbar
    abend(1.0);insel(paths=False);meer();X0=rad(0)*.94;L=30;XE=X0+L;ZP=1.36;dorf(keep=lambda x,y:x>40 and abs(y)<46);strand((-.5,.5),12,4,lambda x,y:abs(y)<4);ob(pier(L,4.6),T(X0,0,0));CX=XE-8.
    B=_e(T(CX,0,ZP,0,0,math.pi/2));g=G();g.lathe([(.001,0),(2.15,0),(2.15,.34),(.001,.34)],'shell','#7a3ff0',64);g.lathe([(2.18,.28),(2.22,.32),(2.18,.36),(2.05,.36)],'gold','#ffc64a',64);ob(g.mesh('buehne'),None,B);h=G();[h.ell((2.17*math.cos(a),2.17*math.sin(a),.16),(.055,.055,.055),'glow','#fff',10) for a in(k/36*math.tau for k in range(36))];ob(nurmat(h.mesh('bl'),neon('#ffd84a',7.)),None,B)
    g=G();[g.tube([(1.95*math.cos(a),1.0+.0+1.95*math.sin(a)*0,.34+0),(1.95*math.cos(a),1.0,3.3)],.05,'gold','#ffc64a',10) for a in(0,math.pi)];P=[(1.95*math.cos(a),1.0,3.3+1.0*math.sin(a)) for a in(k/30*math.pi for k in range(31))];g.tube(P,.06,'gold','#ffc64a',10);ob(g.mesh('bogen'),None,B);h=G();[h.ell(p,(.07,.07,.07),'glow',KF[q%7],10) for q,p in enumerate(P[1:-1])];ob(h.mesh('bb'),None,B);GS=goldschild('@ce_bear_',B,2.7,.66,T(0,.82,3.42))
    for s in(-1,1):   # Boxen
        g=G();g.box((s*1.62,.75,.95),(.62,.5,1.2),'matte','#1b1d29',.05);[(g.lathe([(.22 if z<.9 else .13,0),(.18 if z<.9 else .10,.03),(.001,-.03)],'gold','#dfe3ea',24)) if 0 else g.ell((s*1.62,.50,.34+z),(.22 if z<.6 else .13,.05,.22 if z<.6 else .13),'gold','#ff5fa8',22) for z in(.42,.90)];ob(g.mesh('box'),None,B)
    A=person('#f3cba6','#c98a3e','#ff3f8f','#1f2340',True,name='ce_bear_',wer='f1');mi=_e();g=G();g.tube([(0,0,-.10),(0,0,.06)],[.014,.020],'matte','#20232e',12);g.ell((0,0,.095),(.036,.036,.042),'gold','#c9ced8',18);ob(g.mesh('mikro'),None,mi);LP=licht((CX+3.6,-1.4,ZP+3.6),330,(1.,.72,.90),.6);licht((CX+3.,2.2,ZP+2.6),210,(.60,.66,1.),.6);licht((CX-1.5,0,ZP+3.6),240,(1.,.55,.8),.5)
    L_=[figur(q,NM8[q]) for q in range(5)];PO=[(2.75,-1.75),(2.7,1.85),(1.4,-2.05),(1.3,2.1),(4.0,2.0)]
    def f(i,t):
        s=math.sin(t*7.4);steh(A,i,t,(CX+.55,0,ZP+.34),math.pi/2+.18*s,(-.12,.12*s,.08*s),0,1.12,.05*abs(math.sin(t*7.4)),(-1.7,1.95,0,.32),(-1.9-.6*s,.35,0,.45),(-.12,.25),(.05,.15),boden=False);mund(A,i,t,trocken=False,lach=.8,**redet(t*1.1),off=.95);sc.frame_set(i);bpy.context.view_layer.update();e=A['k_armL'][0];key(mi,i,e.matrix_world@T(.0,-.055,-.285,1.2,0,0))
        for q,Z in enumerate(L_):p=PO[q];tanz(Z,i,t,(CX+p[0],p[1],ZP),-math.pi/2,t*2.35+q*.1,1.,.14,0);mund(Z,i,t)
    runde(f);HOOK.append(konfetti((CX+1.,0,ZP),(8,5,6),130,7,1.2));fahrt(lambda u:((CX+6.4-.5*u,-.7+.9*u,ZP+1.75),(CX,0,ZP+2.05)),26)
if SHOT=='e2':    # Talia hinter der Theke im Golden Pearl
    lib.NIGHT[0]=.8;w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.03,.08,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7;g=G();g.box((0,-1.6,.92),(14,12,.16),'stone','#1c4a4c',.01);g.box((0,2.75,5.2),(15,.3,9.4),'stone','#0c3b40',.02)
    for q in range(-5,6):   # Muschelfächer an der Wand
        a=q/5*1.25;g.tube([(0,2.56,2.1),(1.5*math.sin(a),2.50,2.1+1.5*math.cos(a)),(2.9*math.sin(a),2.56,2.1+2.75*math.cos(a))],[.03,.05,.05],'gold','#ffc64a',10);g.ell((3.0*math.sin(a),2.54,2.1+2.86*math.cos(a)),(.10,.08,.10),'shell','#fff4ea',18)
    for x in(-5.2,-4.0,4.0,5.2):g.tube([(x,2.4,1.),(x,2.4,5.8)],.16,'gold','#e9b24a',20)
    g.box((0,0,1.52),(5.2,.62,1.04),'shell','#0f5a5e',.08);g.box((0,-.05,2.07),(5.5,.86,.09),'stone','#fff6ec',.035);g.tube([(-2.6,-.44,1.28),(2.6,-.44,1.28)],.035,'gold','#ffc64a',12);[g.tube([(x+.20*math.cos(a),-.335,1.62+.20*math.sin(a)) for a in(k/20*math.pi for k in range(21))],.018,'gold','#ffc64a',8) for x in(-2.2+q*.44 for q in range(11))]
    for q in range(12):   # Flaschen
        x=-2.75+q*.5 if q<4 else 1.25+(q-4)*.22
        c=('#ff5f8f','#ffb21f','#35c6c9','#b98cff')[q%4]
        if abs(x)>1.2:g.lathe([(.001,0),(.075,0),(.075,.26),(.03,.36),(.03,.46),(.001,.47)],'shell',c,18,(x,2.35,2.1));
    [g.box((s*2.1,2.36,2.07),(1.8,.34,.05),'gold','#ffc64a',.01) for s in(-1,1)];ob(g.mesh('pearl'))
    PE=ob((lambda h:(h.ell((0,0,0),(.52,.52,.52),'shell','#fff3ea',56),h.mesh('perle'))[1])(G()),T(0,2.05,4.0));ob(text('GOLDEN PEARL',FT,.62,.05,4.6,'#ffcf4a',neon('#ffc95a',1.6),.010),T(0,2.36,5.55,math.pi/2));licht((0,-3.2,4.8),620,(1.,.80,.56),.9);licht((-2.8,-1.,3.8),260,(1.,.62,.78),.6);licht((0,1.4,5.0),330,(1.,.80,.45),.5);licht((2.6,.8,3.6),200,(.5,.9,1.),.5)
    A=person('#c98a5c','#1c120d','#fff8ee','#1b1d29',True,name='talia.ksr',wer='f2');TB=_e();g=G();g.lathe([(.001,0),(.27,0),(.30,.03),(.27,.022),(.001,.016)],'gold','#ffc64a',44);ob(g.mesh('tablett'),None,TB)
    for q,(x,y,c) in enumerate(((-.11,.05,'#ff5f8f'),(.12,.06,'#ffb21f'),(0,-.12,'#35c6c9'))):g=G();g.lathe([(.001,.02),(.05,.02),(.012,.03),(.012,.11),(.02,.12),(.06,.18),(.07,.27),(.066,.27),(.001,.255)],'shell',c,24,(x,y,0));g.ell((x+.05,y-.01,.28),(.035,.012,.035),'shell','#ffe14a',14);g.tube([(x-.02,y,.22),(x+.03,y,.40)],.007,'matte','#ffffff',6);ob(g.mesh('drink'),None,TB)
    L_=[figur(q,NM8[q]) for q in(7,9)]
    def f(i,t):
        d=S_(0,.5,t);steh(A,i,t,(-.10+.12*math.sin(t*3),.62,1.10),.12*math.sin(t*2.6),(-.08,.08*math.sin(t*4),0),0,1.15,0,(-.75,.9,0,.1),(-2.05,.75,0,.95));mund(A,i,t,trocken=False,lach=1.,ruf=.3,off=1.05,blick=(0,0));sc.frame_set(i);bpy.context.view_layer.update();h_=A['k_armR'][0].matrix_world@Vector((0,-.05,-.30));key(TB,i,T(h_.x,h_.y,h_.z+.05,.05*math.sin(t*5),.04*math.cos(t*4),.6*t));key(PE,i,T(0,2.05,4.0+.03*math.sin(t*4),0,0,t))
        for q,Z in enumerate(L_):steh(Z,i,t,((-1.55,1.6)[q],-1.0,1.),math.pi+(-.45,.45)[q],(-.05,0,(-.25,.25)[q]),0,1.,0,(-.4,.6,0,.1),(-2.2-.25*math.sin(t*10),.4,0,.2));mund(Z,i,t,trocken=False,lach=1.)
    runde(f);fahrt(lambda u:((.9-.8*u,-4.6+.35*u,2.55),(0,.7,2.95)),28)
if SHOT=='e3':    # Johanna? Nur eine winkende Hand ragt aus dem Welpenberg
    from pelztiere import pelztier,leben
    tag(-2.4,.62,4.8);insel();dorf(keep=lambda x,y:-84<y<-36 and abs(x)<40 and not(abs(x)<7 and y<-52));meer();YT=-63.5;tierheim(FT,FI).matrix_basis=T(0,YT,1.)
    YW=YT-5.6;A=person('#f0c39c','#b5502a','#7ad04f','#2f4f8a',True,name='johanna_8.12',wer='f1',tag8=True);rr=random.Random(5);W=[];PZ=[];TAGS[-1]=(A,TAGS[-1][1],1.80)
    def weg8(o):
        for ch in o.children:
            if ch is J8:continue
            if ch is not TAGS[-1][1]:ch.hide_render=True;weg8(ch)
    J8=A['armR'];weg8(A['root'])
    for q in range(17):
        if q<8:a=q/8*math.tau;r_,z=.78,0.
        elif q<14:a=(q-8)/6*math.tau+.3;r_,z=.48,.38
        else:a=(q-14)/3*math.tau+.9;r_,z=.40,.72
        W.append(pelztier('hund' if q%5 else 'hase','sitz' if q%3 else 'steh',.40,None,q%2,q+3));PZ.append((r_*math.cos(a),r_*math.sin(a)*.85,z,a))
    LJ=[pelztier('hund','steh',.45,None,q%2,40+q) for q in range(3)];licht((-2.2,YW-4.,3.6),260,(1.,.84,.64),.8);TJ=WO('W1','johanna?') if any('johanna?' in w['display'].lower() for w in LI['W1']['words']) else .8
    def f(i,t):
        steh(A,i,t,(.03,YW-.10,.98),.2,(-.1,0,0),0,1.5,0,(-.3,.8,0,.1),(-3.0,.12,0,.12+.42*math.sin(t*11)),boden=False);mund(A,i,t,trocken=False,lach=1.)
        for q,J in enumerate(W):x,y,z,a=PZ[q];leben(J,i,t,(x,YW+y,1.02+z+.03*math.sin(t*9+q)),a+math.pi/2+.15*math.sin(t*3+q),q*.9,1.18,.05*(q%3==0),.2*math.sin(t*2+q),.15*math.sin(t*3+q))
        for q,J in enumerate(LJ):
            t0=.25+.45*q;u=max(0,min(1,(t-t0)/.55));s=(-1,1,-1)[q];p=Vector((s*2.9,YW-1.3,1.02)).lerp(Vector((s*.40,YW-.5+.15*q,1.95)),u);p.z+=.9*math.sin(math.pi*u);leben(J,i,t,tuple(p),-s*(math.pi/2)*(1-.5*u),q,1.18)
    runde(f);fahrt(lambda u:((.7-.6*u,YW-4.9+.5*u,2.35),(0,YW,2.55)),28)
