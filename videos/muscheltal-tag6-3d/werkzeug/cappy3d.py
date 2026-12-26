"""Cappy als Trickfilm-Figur: pummeliges Capybara, großer Kopf, Kulleraugen mit Lidern und Brauen, bewegliches Maul mit zwei Zähnen, Muschelkette. Blick -Y, Schulter ~1 m"""
from lib import *;import lib;from lib import _e;from tiere3d import huelle,fell
from figuren3d import V
_A=lambda c:np.array(C(c))
def _faerb(me,c):me.materials.clear();me.materials.append(mat('cloth'));a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.tile([*C(c),1],len(me.vertices)));return me
def mandarine(par=None,M=None,blatt=True,frucht=True,s=1.55):
    e=_e(M,par)
    if frucht:
        if 'mand' not in lib._m:
            m,N0,b_,_=newmat('mand');P=N0.n('ShaderNodeTexCoord').outputs['Object'];vo=N0.n('ShaderNodeTexVoronoi',i={'Vector':P,'Scale':70.}).outputs[0];N0.set(b_,'Base Color',N0.mix(N0.noise(P,10,3),hx('#ff7a00'),hx('#ffa01c')));b_.inputs['Roughness'].default_value=.33;b_.inputs['Subsurface Weight'].default_value=.2;b_.inputs['Subsurface Radius'].default_value=(.05,.02,.005);b_.inputs['Coat Weight'].default_value=.3;N0.set(b_,'Normal',N0.bump(N0.ss(vo,.0,.5),.35,.0035));lib._m['mand']=m
        g=G();g.lathe([(.001,-.066*s),(.05*s,-.056*s),(.082*s,-.02*s),(.086*s,.012*s),(.07*s,.045*s),(.035*s,.062*s),(.012*s,.057*s),(.001,.055*s)],'skin','#fff',48);me=g.mesh('orange');me.materials.clear();me.materials.append(lib._m['mand']);me.polygons.foreach_set('material_index',[0]*len(me.polygons));ob(me,None,e)
    if blatt:
        z0=0 if frucht else -.052*s;g=G();g.tube([(0,0,.052*s+z0),(.003*s,0,.072*s+z0),(.01*s,.002,.085*s+z0)],.0055*s,'wood','#5b6b2a',8)
        for sg,a0 in((1,.3),(-1,.1)):
            vs=[];F=[];n=9
            for i in range(n+1):
                u=i/n;w=s*.026*math.sin(u*math.pi)**.8;x=sg*u*.095*s;z=(.072+.035*math.sin(u*2.6))*s+z0;vs+=[(x,-w+a0*x,z+.006),(x,a0*x,z),(x,w+a0*x,z+.006)]
            for i in range(n):F+=[(i*3,i*3+3,i*3+4,i*3+1),(i*3+1,i*3+4,i*3+5,i*3+2)]
            g.add(vs,F,'leaf','#3f9c3a')
        ob(g.mesh('blatt'),None,e)
    return e
def cappy(par=None,frucht=False,blatt=True,dicht=1.,kette=True):
    J={};root=_e(None,par);J['root']=root;b=_e(None,root);J['body']=b;rr=.0021/math.sqrt(max(.35,dicht));br,dk,lt=_A('#b9834c'),_A('#55351c'),_A('#e8bd84')
    B=[((0,.42,.55),(.40,.44,.42)),((0,.10,.60),(.36,.38,.42)),((0,-.06,.78),(.28,.26,.30)),((0,.66,.46),(.33,.26,.33))]
    for s in(-1,1):B+=[((s*.21,.60,.30),(.16,.22,.24))]
    me=huelle(B,.024,16);ob(_faerb(me,'#7a4d2a'),None,b)
    def cb(p,rg):
        n=len(p);u=rg.random(n)[:,None];c=br*(1-u*.45)+lt*u*.45;q=np.clip((-.12-p[:,1])/.18,0,1)[:,None]*np.clip((.95-p[:,2])/.3,0,1)[:,None];c=c*(1-q*.45)+lt*q*.45;return c*rg.uniform(.80,1.18,n)[:,None],p[:,2]>.10
    fell(me,int(90000*dicht),lambda p:.060+.014*(p[:,2]>.3),lambda p:np.tile([0,.75,-.9],(len(p),1)),cb,b,rr,1)
    for k,(x,y) in enumerate(((-.17,-.10),(.17,-.10),(-.21,.62),(.21,.62))):
        l=_e(T(x,y,.40),root);J['l%d'%k]=(l,x,y);m=huelle([((0,0,-.05),(.115,.12,.16)),((0,0,-.22),(.088,.092,.15)),((0,-.03,-.345),(.098,.125,.055))],.014,6);ob(_faerb(m,'#6d4526'),None,l)
        fell(m,int(13000*dicht),lambda p:.042*np.clip((p[:,2]+.36)/.2,.15,1),lambda p:np.tile([0,.3,-1.],(len(p),1)),lambda p,rg:((br*(1-np.clip((-.16-p[:,2])/.16,0,1)[:,None]*.85)+dk*np.clip((-.16-p[:,2])/.16,0,1)[:,None]*.85)*rg.uniform(.8,1.18,len(p))[:,None],p[:,2]>-.375),l,rr,5+k)
        g=G();[g.ell((q*.052,-.135+.012*abs(q),-.365),(.030,.046,.026),'skin','#3a2414',12) for q in(-1,0,1)];ob(g.mesh('zeh'),None,l)
    # ---- Kopf: breite Schnauze, Wangen ----
    h=_e(T(0,-.20,1.02),b);J['head']=h;J['hz']=(0,-.20,1.02)
    H=[((0,.04,.10),(.275,.27,.25)),((0,-.15,.06),(.225,.23,.20)),((0,-.33,-.005),(.185,.185,.165)),((0,-.44,.030),(.140,.095,.115)),((0,.12,-.08),(.24,.22,.22))]
    for s in(-1,1):H+=[((s*.10,-.37,-.045),(.112,.155,.110)),((s*.155,-.10,-.02),(.12,.16,.13))]
    mh=huelle(H,.0125,10);ob(_faerb(mh,'#7a4d2a'),None,h);co=np.zeros(len(mh.vertices)*3);mh.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    def tief(x,z,d=.022):q=co[np.hypot(co[:,0]-x,co[:,2]-z)<d];return q[:,1].min()
    ER=.072;ex,ez=.150,.175;ey=tief(ex,ez)+.034;EY=[np.array([s*ex,ey,ez]) for s in(-1,1)];ny=tief(0,.055);nz=.062;mz=-.085;my=tief(0,mz)
    def ch(p,rg):
        n=len(p);u=rg.random(n)[:,None];c=br*(1-u*.42)+lt*u*.42;q=np.clip((-.24-p[:,1])/.14,0,1)[:,None];c=c*(1-q*.40)+lt*q*.40;k=np.ones(n,bool)
        for e in EY:
            de=np.linalg.norm(p-e,axis=1);k&=de>ER+.004;r=np.clip(1-(de-ER)/.035,0,1)[:,None];c=c*(1-r*.5)+lt*r*.5
        q=np.clip(1-np.hypot(p[:,0]/.11,(p[:,2]-nz)/.075),0,1)[:,None]*(p[:,1]<-.2)[:,None];c=c*(1-q*.8)+dk*q*.8
        k&=~((np.hypot(p[:,0]/.105,(p[:,2]-nz)/.058)<1)&(p[:,1]<-.25));k&=~((np.abs(p[:,0])<.050)&(np.abs(p[:,2]-mz-.012)<.020)&(p[:,1]<-.30));return c*rg.uniform(.82,1.16,n)[:,None],k
    fell(mh,int(95000*dicht),lambda p:.013+.034*np.clip((p[:,1]+.40)/.34,0,1),lambda p:np.stack([p[:,0]*1.3,np.ones(len(p)),-.15+(p[:,2]-.05)*1.4],1),ch,h,rr*.72,2)
    J['lid']=[];J['auge']=[];J['braue']=[]
    for i,s in enumerate((-1,1)):
        e=EY[i];g=G();g.ell(e,(ER,ER*.95,ER*1.08),'eye','#fffaf2',30);ob(g.mesh('ball'),None,h)
        a=_e(T(*e),h);J['auge'].append(a);g=G();q=np.array([-s*.008,-ER*.40,.0]);g.ell(q,(ER*.80,ER*.60,ER*.88),'eye','#5a2f12',30);g.ell(q+np.array([0,-ER*.17,0]),(ER*.56,ER*.46,ER*.62),'eye','#060201',26);g.ell(q+np.array([-.019,-ER*.585,.027]),(.017,.006,.019),'glow','#ffffff',12);g.ell(q+np.array([.020,-ER*.57,-.020]),(.008,.004,.009),'glow','#ffffff',8);ob(g.mesh('iris'),None,a)
        # Lid: Halbschale, dreht von oben zu
        l=_e(T(*e),h);J['lid'].append((l,e));g=G();n1,n2=18,8;vs=[];F=[];R0=ER*1.10
        for u in range(n2+1):
            for v in range(n1+1):th=-math.pi/2+math.pi*v/n1;ph=math.pi*.5*u/n2;vs.append((R0*math.sin(th),-R0*1.04*math.cos(th)*math.sin(ph) if 1 else 0,R0*1.08*math.cos(th)*math.cos(ph)))
        for u in range(n2):
            for v in range(n1):k=u*(n1+1)+v;F.append((k,k+1,k+n1+2,k+n1+1))
        g.add(vs,F,'cloth','#a06c3c');ob(g.mesh('lid'),None,l)
        w=_e(T(e[0],tief(ex,ez+.095)-.012,ez+.112),h);J['braue'].append((w,s,tuple(w.location)));g=G();rq=random.Random(i)
        for q in range(70):x=rq.uniform(-.062,.062);g.tube([(x,0,-.010+rq.uniform(-.006,.006)-4*x*x),(x+s*.020,-.013,.004-4*x*x),(x+s*.036,-.008,.016-4*x*x)],[.0045,.0038,.0008],'cloth',V('#4a2c16',.12),5)
        ob(g.mesh('braue'),None,w)
        ea=_e(T(s*.200,.12,.300,-.2,s*.42,0),h);J['ohr%d'%i]=(ea,s);m=huelle([((0,0,.03),(.056,.026,.060))],.008,4);ob(_faerb(m,'#8a5a34'),None,ea);fell(m,int(6000*dicht),lambda p:.022+0*p[:,0],lambda p:np.tile([0,.6,.8],(len(p),1)),lambda p,rg:(np.where((p[:,1]<-.012)[:,None],_A('#e0a98a'),br*.85)*rg.uniform(.8,1.2,len(p))[:,None],np.ones(len(p),bool)),ea,rr*.8,3+i)
    g=G();g.ell((0,ny+.010,nz),(.082,.030,.043),'eye','#1a0f0b',26)
    for s in(-1,1):g.ell((s*.036,ny-.019,nz-.006),(.013,.006,.010),'matte','#050202',12)
    g.tube([(0,ny-.010,nz-.040),(0,min(tief(0,.0),ny+.03)-.012,.0),(0,my-.012,mz+.052)],[.0045,.0045,.003],'matte','#2a160d',6);ob(g.mesh('nase'),None,h)
    m=_e(T(0,my+.012,mz+.030),h);J['maul']=(m,(0,my+.012,mz+.030));g=G();g.ell((0,0,-.050),(.098,.052,.066),'matte','#3d0a14',26);g.ell((0,-.030,-.082),(.060,.030,.028),'skin','#ff6f86',16);ob(g.mesh('maul'),None,m)
    g=G();[g.box((s*.0235,my-.022,mz+.014),(.042,.024,.056),'shell','#fffdf4',.009) for s in(-1,1)];zz=_e(None,h);J['zahn']=zz;ob(g.mesh('zahn'),None,zz)
    if kette:
        g=G();P=[]
        for q in range(30):a=q/30*math.tau;P.append((.335*math.sin(a),-.02-.325*math.cos(a),.865-.135*math.cos(a)))
        g.tube(P,.011,'straw','#e8d6a4',7,closed=True)
        for q in range(-7,8):
            a=q/30*math.tau*1.05;x,y,z=.352*math.sin(a),-.02-.352*math.cos(a),.855-.135*math.cos(a)
            if q%2:g.ell((x,y,z),(.022,.022,.026),'shell','#fffdf6',12)
            else:
                r=.085 if q==0 else .052;c='#ff8fb8' if q==0 else ['#8fdcec','#ffe3c0','#ffb3d0','#8fdcec'][abs(q)//2-1]
                for w in range(7):t=(w-3)*.36;d=(math.sin(t),-math.cos(t));g.tube([(x,y-.012,z),(x+r*.55*d[0]*math.cos(a),y-.030+r*.4*d[0]*math.sin(a),z+r*.6*d[1]),(x+r*d[0]*math.cos(a),y-.018+r*.8*d[0]*math.sin(a),z+r*1.05*d[1])],[.007,r*.22,r*.13],'shell',V(c,.06),8)
        ob(g.mesh('kette'),None,b)
    J['mand']=mandarine(h,T(0,.03,.405 if frucht else .345,.05),blatt,frucht) if (frucht or blatt) else None;return J
def cap(J,i,t,p,a,s=1.,maul=0.,kopf=(0,0,0),lid=.0,braue=0.,trau=0.,blick=(0,0),neig=0.,hop=0.,sq=0.,beine=None,gang=None,amp=.55,roll=0.,ohr=0.,blinz=True):
    """maul 0..1, lid 0 offen..1 zu, braue >0 hoch / <0 wütend, trau = traurig, gang = Schrittphase (Trab)"""
    b=beine or (0,0,0,0);z=0.
    if gang is not None:b=[amp*math.sin(gang+(0 if k in(0,3) else math.pi)) for k in range(4)];z=.045*abs(math.cos(gang));roll+=.035*math.sin(gang)
    key(J['root'],i,T(p[0],p[1],p[2]+hop,0,0,a,(s*(1+.35*sq),s*(1+.35*sq),s*(1-sq))));br=.010*math.sin(t*3.);key(J['body'],i,T(0,0,z*s,neig,roll,0,(1+br*.4,1+br*.4,1+br)))
    for k in range(4):l,x,y=J['l%d'%k];key(l,i,T(x,y,.40,b[k]))
    hz=J['hz'];key(J['head'],i,T(hz[0],hz[1],hz[2]+.4*z,kopf[0]+.02*math.sin(t*2.3),kopf[1],kopf[2]))
    bz=max(0,1-abs((t+.7)%2.9-2.6)/.07) if blinz else 0;L=max(lid,bz)
    for k in(0,1):
        l,e=J['lid'][k];s_=-1 if k==0 else 1;key(l,i,T(*e,.30-1.55*(1-L)*.98,0,0) if 0 else T(e[0],e[1],e[2],1.45*L-.62*(1-L)*1.0,s_*(-.30*max(0,-braue)+.32*trau)*1.,0))
        key(J['auge'][k],i,T(*J['lid'][k][1],-blick[1]*.45,0,blick[0]*.45));w,sw,q=J['braue'][k];key(w,i,T(q[0]-sw*.012*max(0,-braue),q[1],q[2]+.045*max(0,braue)-.038*max(0,-braue)+.012*trau,0,sw*(-.42*max(0,-braue)+.45*trau),0))
        o,so=J['ohr%d'%k];key(o,i,T(so*.200,.12,.300,-.2+.10*math.sin(t*7+k)*(.3+ohr),so*(.42+.6*max(0,trau)),0))
    m,q=J['maul'];u=max(0,min(1.35,maul));w=max(0,u-.6);key(J['zahn'],i,T(0,-.115*w,-.02*w,s=(1+.25*w,1,1+.25*w)));key(m,i,T(q[0],q[1]-.02*w,q[2],s=(.55+.45*min(1,u*1.3)+.75*w,.62+.38*u+.35*w,max(.03,1.45*u+.75*w))))
def redemaul(t,ph=0.):return max(0.,min(1.,.42+.38*math.sin(t*23+ph)+.28*math.sin(t*13.7+ph*2)))
