"""Süße Haustiere mit echtem Fell: Hund, Katze, Hase, Pinguin (Blick nach -Y). pelztier(art,pose,q) -> Gelenke"""
from lib import *;import lib;from lib import _e;from tiere3d import huelle,fell
A=lambda c:np.array(C(c))
def haut(me,col):
    me.materials.clear();me.materials.append(mat('cloth'));a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile([*C(col),1],len(me.vertices)));return me
def mixn(a,b,t):t=np.clip(t,0,1)[:,None];return a*(1-t)+b*t
def pelztier(art='hund',pose='sitz',q=1.,par=None,var=0,seed=1):
    """q = Felldichte (1 = Nahaufnahme)"""
    J={};root=_e(None,par);J['root']=root;b=_e(None,root);J['body']=b;rr=.0013/math.sqrt(q);sitz=pose=='sitz'
    K=dict(hund=('#e0a761','#f7e3c0','#c07f3c','#d9a05a','#4a2a14',.040),katze=('#ef9a48','#fff1dd','#c9661f','#e08a3c','#4f9a4a',.026),hase=('#f7f1ea','#ffffff','#e6d8cb','#efe4da','#5a2f1c',.034),pinguin=('#8f98a8','#f6f7fa','#23262f','#7d8696','#1c1410',.030))[art]
    if art=='katze' and var==1:K=('#9aa0aa','#ffffff','#5c626d','#8d939d','#4f8fd0',.026)
    if art=='hund' and var==1:K=('#fffaf2','#ffffff','#a8683a','#efe2d2','#4a2a14',.036)
    if art=='hase' and var==1:K=('#b98a62','#f3e3cf','#7d5536','#a87a52','#3a1f12',.034)
    base,hell,dun,un,iris,L0=K;ba,he,du=A(base),A(hell),A(dun)
    # ---- Körper ----
    if art=='pinguin':B=[((0,0,.24),(.165,.15,.225)),((0,-.03,.17),(.165,.15,.15))];hz=.50
    elif sitz:
        B=[((0,.07,.15),(.15,.17,.145)),((0,-.02,.25),(.115,.12,.17)),((0,-.05,.34),(.09,.09,.09))]
        for s in(-1,1):B+=[((s*.065,-.10,.13),(.042,.045,.14)),((s*.067,-.13,.03),(.045,.062,.032)),((s*.125,.05,.09),(.062,.115,.095)),((s*.135,-.06,.03),(.04,.075,.03))]
        hz=.44
    else:B=[((0,.10,.29),(.115,.19,.115)),((0,-.08,.31),(.11,.13,.125)),((0,-.15,.37),(.08,.08,.09))];hz=.46
    me=huelle(B,.011,8);ob(haut(me,un),None,b)
    def cb(p,rg):
        n=len(p);u=rg.random(n);c=mixn(np.tile(ba,(n,1)),np.tile(he,(n,1)),u*.22);fr=np.clip((-p[:,1]-.02)/.08,0,1)*np.clip(1-np.abs(p[:,0])/.10,0,1)
        if art=='pinguin':c=mixn(c,np.tile(he,(n,1)),np.clip((.115-np.abs(p[:,0]))/.03,0,1)*(p[:,1]<-.03)*np.clip((.46-p[:,2])/.05,0,1))
        elif art!='hase' or var:c=mixn(c,np.tile(he,(n,1)),fr*1.5);c=mixn(c,np.tile(he,(n,1)),(p[:,2]<.05)*.8)
        if art=='katze':c=mixn(c,np.tile(du,(n,1)),(np.sin(p[:,1]*48+p[:,2]*20)>.45)*(np.abs(p[:,0])>.05)*.75*(p[:,2]>.1))
        if art=='hund' and var==1:c=mixn(c,np.tile(du,(n,1)),((np.sin(p[:,1]*17+1)+np.sin(p[:,0]*21+p[:,2]*13))>.75)*1.)
        return c*rg.uniform(.85,1.12,n)[:,None],p[:,2]>.004
    fell(me,int(42000*q),lambda p:L0*(1+.3*(p[:,1]<-.05)),lambda p:np.tile([0,.45,-1.],(len(p),1)),cb,b,rr,seed)
    if art=='pinguin':
        for i,s in enumerate((-1,1)):
            f=_e(T(s*.155,0,.36,0,-s*.35,0),b);J['fl%d'%i]=f;m=huelle([((s*.02,0,-.09),(.026,.06,.12))],.008,4);ob(haut(m,un),None,f);fell(m,int(6000*q),lambda p:.02+0*p[:,0],lambda p:np.tile([0,.2,-1.],(len(p),1)),lambda p,rg:((ba*.75)*rg.uniform(.85,1.15,len(p))[:,None],np.ones(len(p),bool)),f,rr,seed+2)
            g=G();[g.ell((s*.075+k*.028,-.12+.012*abs(k),.018),(.021,.06,.017),'skin','#ffa028',12) for k in(-1,0,1)];ob(g.mesh('fuss'),None,b)
    if art in('hund','katze','hase'):
        t=_e(T(0,.22 if sitz else .27,.10 if sitz else .34),b);J['tail']=t
        if art=='hase':E=[((0,.03,.03),(.055,.05,.055))]
        elif art=='hund':E=[((0,.02+.04*k,.02+.035*k+.004*k*k),(.036-.003*k,)*3) for k in range(6)]
        else:E=[((0,.02+.05*math.sin(k*.35),.03*k),(.026,)*3) for k in range(12)]
        m=huelle(E,.008,3);ob(haut(m,un),None,t);fell(m,int(9000*q),lambda p:(.05 if art!='katze' else .022)+0*p[:,0],lambda p:np.tile([0,.7,.8],(len(p),1)),lambda p,rg:((he if art=='hase' else mixn(np.tile(ba,(len(p),1)),np.tile(du if art=='katze' else he,(len(p),1)),(np.sin(p[:,2]*70)>.3)*.8 if art=='katze' else (p[:,2]>.12)*.7))*rg.uniform(.85,1.12,len(p))[:,None],np.ones(len(p),bool)),t,rr,seed+3)
        if not sitz:
            k=0
            for y in(-.13,.20):
                for s in(-1,1):
                    l=_e(T(s*.07,y,.25),root);J['l%d'%k]=l;m=huelle([((0,0,-.02),(.05,.055,.07)),((0,0,-.11),(.036,.038,.10)),((0,-.018,-.215),(.042,.055,.03))],.008,4);ob(haut(m,un),None,l);fell(m,int(6000*q),lambda p:L0*.7+0*p[:,0],lambda p:np.tile([0,.3,-1.],(len(p),1)),lambda p,rg:(mixn(np.tile(ba,(len(p),1)),np.tile(he,(len(p),1)),(-.12-p[:,2])/.06)*rg.uniform(.85,1.12,len(p))[:,None],p[:,2]>-.238),l,rr,seed+5+k);k+=1
    # ---- Kopf ----
    h=_e(T(0,-.05 if sitz else (-.21 if art!='pinguin' else -.02),hz+.06),b);J['head']=h
    if art=='pinguin':H=[((0,0,.02),(.15,.14,.135)),((0,-.05,-.02),(.12,.10,.09))]
    elif art=='hund':H=[((0,.01,.03),(.150,.138,.138)),((0,-.115,-.035),(.076,.085,.058)),((0,-.10,-.075),(.055,.07,.03))]+[((s*.06,-.06,-.035),(.075,.075,.065)) for s in(-1,1)]
    elif art=='katze':H=[((0,.01,.02),(.158,.135,.13)),((0,-.10,-.04),(.055,.052,.042))]+[((s*.075,-.05,-.03),(.075,.07,.065)) for s in(-1,1)]+[((s*.028,-.12,-.045),(.034,.032,.028)) for s in(-1,1)]
    else:H=[((0,.01,.02),(.140,.14,.14)),((0,-.09,-.03),(.06,.06,.055))]+[((s*.068,-.055,-.04),(.075,.072,.068)) for s in(-1,1)]
    mh=huelle(H,.0085,6);ob(haut(mh,un),None,h);ez=.03;ex=.078;ER=.041
    def tief(x,z):
        co=np.zeros(len(mh.vertices)*3);mh.vertices.foreach_get('co',co);co=co.reshape(-1,3);d=np.hypot(co[:,0]-x,co[:,2]-z);return co[(d<.018)][:,1].min()
    ey=tief(ex,ez)+.021;EY=[np.array([s*ex,ey,ez]) for s in(-1,1)];nz=dict(hund=-.012,katze=-.026,hase=-.012,pinguin=-.03)[art];ny=tief(0,nz);NO=np.array([0,ny,nz])
    def ch(p,rg):
        n=len(p);u=rg.random(n);c=mixn(np.tile(ba,(n,1)),np.tile(he,(n,1)),u*.2);H_=np.tile(he,(n,1));D_=np.tile(du,(n,1));k=np.ones(n,bool)
        if art=='pinguin':
            c=np.tile(du,(n,1))*1.;ge=np.minimum(np.hypot((p[:,0]-.062)/.075,(p[:,2]-.015)/.085),np.hypot((p[:,0]+.062)/.075,(p[:,2]-.015)/.085));c=mixn(c,H_,(p[:,1]<-.01)*np.clip((1.05-ge)/.12,0,1))
        elif art=='hund':
            c=mixn(c,H_,np.clip((-.07-p[:,1])/.05,0,1)*np.clip((.035-p[:,2])/.04,0,1));c=mixn(c,H_,(np.abs(p[:,0])<.022)*(p[:,1]<0)*.8)
            if var==1:c=mixn(c,D_,(np.hypot(p[:,0]-.09,p[:,2]-.05)<.075)*(p[:,1]<.05))
        elif art=='katze':
            st=(np.sin(np.arctan2(p[:,0],p[:,2]+.03)*17)>.35)*(p[:,2]>.055)*.8+(np.sin(p[:,2]*105)>.35)*(np.abs(p[:,0])>.10)*.7;c=mixn(c,D_,st);c=mixn(c,H_,np.clip((-.085-p[:,1])/.03,0,1)*np.clip((.0-p[:,2])/.02,0,1))
        elif var:c=mixn(c,H_,np.clip((-.07-p[:,1])/.05,0,1)*np.clip((.02-p[:,2])/.04,0,1))
        for e in EY:
            de=np.linalg.norm(p-e,axis=1);k&=de>ER+.004
            if art!='pinguin':c=mixn(c,H_,np.clip(1-(de-ER)/.022,0,1)*.45)
        k&=np.linalg.norm(p-NO,axis=1)>(.021 if art!='pinguin' else .024);return c*rg.uniform(.87,1.1,n)[:,None],k
    fell(mh,int(46000*q),lambda p:L0*(.28+.72*np.clip((p[:,1]+.13)/.13,0,1)),lambda p:np.stack([p[:,0]*2.2,.55+0*p[:,0],(p[:,2]+.0)*2.2-.25],1),ch,h,rr*.8,seed+1)
    J['lid']=[]
    for i,s in enumerate((-1,1)):
        e=EY[i];g=G();fx=s*.010
        g.ell(e,(ER,ER*.92,ER*1.08),'eye',tuple(x*.55 for x in C(iris)),28);g.ell(e+np.array([fx*.5,-ER*.30,0]),(ER*.86,ER*.66,ER*.93),'eye',iris,28);g.ell(e+np.array([fx*.4,-ER*.50,.001]),(ER*.64,ER*.50,ER*.72),'eye','#050302',24)
        g.ell(e+np.array([-.011,-ER*.93,.016]),(.0115,.005,.0125),'glow','#ffffff',12);g.ell(e+np.array([.012,-ER*.92,-.013]),(.0055,.003,.006),'glow','#ffffff',8);ob(g.mesh('auge'),None,h)
        l=_e(T(*e),h);g=G();g.ell((0,.001,0),(ER*1.07,ER*1.04,ER*1.13),'cloth',un if art!='pinguin' else hell,20);ob(g.mesh('lid'),None,l);J['lid'].append(l)
    g=G()
    if art=='pinguin':
        g.lathe([(.001,.052),(.012,.036),(.022,.012),(.026,0)],'skin','#ffa028',16) if 0 else None
        g.ell(NO+np.array([0,-.018,.004]),(.024,.040,.013),'skin','#ffa828',16);g.ell(NO+np.array([0,-.012,-.010]),(.018,.028,.008),'skin','#e8861a',14)
        for s in(-1,1):g.ell((s*.098,ey-.002,-.035),(.020,.008,.014),'skin','#ffb3c0',10)
    else:
        nc='#24140f' if art=='hund' else '#f08a98';r=dict(hund=(.024,.016,.018),katze=(.015,.010,.011),hase=(.015,.010,.011))[art];g.ell(NO+np.array([0,-.006,0]),r,'eye' if art=='hund' else 'skin',nc,18)
        for s in(-1,1):
            z0=nz-(.024 if art=='hund' else .014);P=[]
            for t in(0,.35,.7,1):x=s*.042*t;z=z0-.020*math.sin(t*math.pi*.75)-.004;P.append((x,min(tief(abs(x),z),ny+.045)-.008,z))
            g.tube(P,[.0034,.0034,.003,.0012],'matte','#3a1f18',6)
            if art!='hund':
                for k in range(4):
                    p0=Vector((s*.045,ny+.012,nz-.018-.007*k));g.tube([p0+Vector((s*.13*t,.03*t-.012,(1.5-k)*.022*t-.018*t*t)) for t in(0,.4,.75,1)],[.0009,.0008,.0005,.0002],'cloth','#ffffff',4)
        if art=='hund':
            z=nz-.055;y=tief(0,z);g.ell((0,y-.004,z-.004),(.022,.012,.020),'matte','#5a1c20',14);g.ell((0,y-.018,z-.020),(.018,.012,.028),'skin','#ff7f95',14)
        if art=='hase':[g.box((s*.0062,ny+.001,nz-.040),(.011,.006,.018),'matte','#ffffff',.003) for s in(-1,1)]
    ob(g.mesh('nase'),None,h)
    if art!='pinguin':
        for i,s in enumerate((-1,1)):
            if art=='hund':ea=_e(T(s*.125,.0,.105,0,-s*.12,0),h);E=[((s*.022,0,-.02),(.034,.05,.04)),((s*.040,-.005,-.085),(.026,.058,.075))];cmb=[0,.1,-1.];ln=.034;ec=du
            elif art=='katze':ea=_e(T(s*.092,.0,.115,-.10,s*.30,0),h);E=[((0,0,.022*k),(.056*(1-k/3.9),.017,.026)) for k in range(4)];cmb=[0,.3,.6];ln=.013;ec=ba
            else:ea=_e(T(s*.055,.03,.125,-.12,s*.16,0),h);E=[((0,0,.045*k),(.026+.016*math.sin(k/5*math.pi),.014,.045)) for k in range(6)];cmb=[0,.3,1.];ln=.017;ec=ba
            J['ohr%d'%i]=ea;m=huelle(E,.006,4);ob(haut(m,un if art!='hund' else dun),None,ea)
            inn=(lambda p:(p[:,1]<-.006)&(np.abs(p[:,0])<.022)&(p[:,2]>.0)) if art!='hund' else (lambda p:np.zeros(len(p),bool))
            fell(m,int(11000*q),lambda p:ln*(1-.6*inn(p)),lambda p:np.tile(cmb,(len(p),1)),lambda p,rg:(np.where(inn(p)[:,None],A('#ffb9bf'),ec)*rg.uniform(.85,1.12,len(p))[:,None],~(inn(p)&(rg.random(len(p))<.6))),ea,rr*.85,seed+8+i)
    if art in('hund','katze') :
        c=_e(T(0,-.05 if sitz else -.155,.375 if sitz else .385,.35 if sitz else .8),b);g=G();col='#e3263a' if art=='hund' else '#2fa7d8';g.lathe([(.100,-.012),(.110,0),(.100,.012)],'cloth',col,28);g.ell((0,-.112,-.018),.017,'gold','#ffc64a',14);ob(g.mesh('band'),None,c)
    J['art']=art;J['hz']=(0,-.05 if sitz else (-.21 if art!='pinguin' else -.02),hz+.06);J['sitz']=sitz;return J
def leben(J,f,t,pos,ang,ph=0.,s=1.,hop=0.,blick=0.,neig=0.):
    """Atmen, Blinzeln, Kopf neigen, Schwanz wedeln, Hüpfen"""
    a=J['art'];z=hop*abs(math.sin(t*5.2+ph));key(J['root'],f,T(pos[0],pos[1],pos[2]+z,0,0,ang,s));sq=(1-min(1,z/.06))*.05*(hop>0);br=.012*math.sin(t*3+ph)
    key(J['body'],f,T(0,0,0,0,.05*math.sin(t*5.2+ph)*(a=='pinguin'),0,(1+sq,1+sq+br*.5,1-sq+br)));hx_=J['hz'];key(J['head'],f,T(hx_[0],hx_[1],hx_[2],.05*math.sin(t*2.1+ph)-.04,neig+.10*math.sin(t*1.5+ph*2),blick+.12*math.sin(t*1.1+ph)))
    tb=(t+ph*1.7)%2.3;b=max(0,1-abs(tb-1.9)/.09)
    for l,s_ in zip(J['lid'],(-1,1)):l_=l;e=l.get('_p') or tuple(l.location);l['_p']=e;key(l_,f,T(*e,s=(1,1,1) if b>.3 else (.3,.3,.3)))
    if 'tail' in J:p=J['tail'].get('_p') or tuple(J['tail'].location);J['tail']['_p']=p;w=dict(hund=(17,.75),katze=(2.6,.3),hase=(9,.12))[a];key(J['tail'],f,T(*p,0,0,w[1]*math.sin(t*w[0]+ph)) if a!='katze' else T(*p,.1,w[1]*math.sin(t*w[0]+ph),0))
    for i,s_ in enumerate((-1,1)):
        if 'fl%d'%i in J:key(J['fl%d'%i],f,T(s_*.155,0,.36,0,-s_*(.55+.5*abs(math.sin(t*9+ph))),0))
        if 'ohr%d'%i in J:
            o=J['ohr%d'%i]
            if '_m' not in o:o['_m']=[x for r in o.matrix_basis for x in r]
            m=list(o['_m']);M=Matrix([m[k*4:k*4+4] for k in range(4)]);w=math.sin(t*5.2*2+ph)*(.18 if hop else .02)+max(0,1-abs((t+ph+i*.6)%1.9-1)/.12)*.22*(a!='hund');key(o,f,M@T(rx=w,ry=-s_*abs(w)*(a=='hund')))
def lauf(J,f,t,pos,ang,sp=9.5,s=1.,amp=.62):
    leben(J,f,t,pos,ang,0,s);ph=t*sp;key(J['body'],f,T(0,0,.022*abs(math.sin(ph)),.035*math.sin(ph)));k=0
    for y in(-.13,.20):
        for q in(-1,1):key(J['l%d'%k],f,T(q*.07,y,.25,amp*math.sin(ph+(0 if k in(0,3) else math.pi))));k+=1
