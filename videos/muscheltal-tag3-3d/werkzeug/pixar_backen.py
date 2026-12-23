"""Backt Pixar-Köpfe: anatomische Basis (MakeHuman-Daten: Ubuntu-Paket makehuman-data 1.1.1 + mpfb2-Targets) -> stark stilisiert -> <ziel>/<name>.npz
MHSKEL=default.mhskel pixar_backen.py <data makehuman-data> <data mpfb2> <ziel>   (Quelldaten liegen nicht im Repo)"""
import sys,os,gzip,json,re,numpy as np
D,M,Z=sys.argv[1:4];os.makedirs(Z,exist_ok=True)
B=np.load(D+'/3dobjs/base.npz',allow_pickle=True);V0=B['coord'].astype(np.float64);NV=len(V0);_t={}
def ziel(n):
    if n not in _t:
        d=np.zeros((NV,3))
        for l in gzip.open(f'{M}/targets/{n}.target.gz','rt'):
            if l[0]!='#' and l.strip():a=l.split();d[int(a[0])]=[float(q) for q in a[1:4]]
        _t[n]=d
    return _t[n]
def beide(n,k):return {n.replace('*','l' if '/l-' not in n else 'l'):k}
rig=json.load(open(M+'/rigs/standard/weights.default.json'))['weights'];sk=json.load(open(os.environ['MHSKEL']));JO=sk['joints'];BO=sk['bones']
GR=['becken','rumpf','hals','kopf','armL','elL','haL','armR','elR','haR','beinL','knL','fuL','beinR','knR','fuR','augeL','augeR']
def gruppe(b):
    s={'L':'R','R':'L'}.get(b[-1]) if b[-2:] in('.L','.R') else ''   # eigene Benennung: L = Bildseite -x = rechte Körperseite
    if b.startswith('eye.'):return 'auge'+s
    if b in('root',) or b.startswith(('pelvis','spine05','spine04')):return 'becken'
    if b.startswith(('spine','breast','clavicle')):return 'rumpf'
    if b.startswith('shoulder01'):return 'rumpf'
    if b.startswith('neck'):return 'hals'
    if b.startswith('upperarm'):return 'arm'+s
    if b.startswith('lowerarm'):return 'el'+s
    if b.startswith(('wrist','metacarpal','finger')):return 'ha'+s
    if b.startswith('upperleg'):return 'bein'+s
    if b.startswith('lowerleg'):return 'kn'+s
    if b.startswith(('foot','toe')):return 'fu'+s
    return 'kopf'
W=np.zeros((NV,len(GR)))
for b,l in rig.items():
    k=GR.index(gruppe(b))
    for i,w in l:
        if i<NV:W[i,k]+=w
W/=np.maximum(W.sum(1),1e-9)[:,None]
C2=lambda v:np.stack([v[...,0],-v[...,2],v[...,1]],-1)*.1   # dm, Y oben, Blick +Z  ->  m, Z oben, Blick -Y
def clo(p):
    """mhclo lesen: Bindung an Basis-Punkte, Skalen, verdeckte Punkte"""
    sc={};R_=[];dele=set();md='';mode=0
    for l in open(p):
        l=l.strip()
        if not l or l[0]=='#':continue
        a=l.split()
        if a[0]=='verts':mode=1;continue
        if a[0]=='delete_verts':mode=2;continue
        if a[0] in('x_scale','y_scale','z_scale'):sc[a[0][0]]=(int(a[1]),int(a[2]),float(a[3]));continue
        if a[0]=='material':md=a[1];continue
        if mode==1 and re.match(r'^-?\d',a[0]):
            if len(a)==1:R_.append(((int(a[0]),)*3,(1,0,0),(0,0,0)))
            else:R_.append((tuple(int(q) for q in a[:3]),tuple(float(q) for q in a[3:6]),tuple(float(q) for q in a[6:9]) if len(a)>8 else (0,0,0)))
        elif mode==2:
            i=0
            while i<len(a):
                if i+2<len(a) and a[i+1]=='-':dele|=set(range(int(a[i]),int(a[i+2])+1));i+=3
                else:dele.add(int(a[i]));i+=1
        elif mode==0 and re.match(r'^\d+ \d+ \d+ ',l):R_.append((tuple(int(q) for q in a[:3]),tuple(float(q) for q in a[3:6]),tuple(float(q) for q in a[6:9])))
    ix=np.array([r[0] for r in R_]);w=np.array([r[1] for r in R_]);o=np.array([r[2] for r in R_]);return ix,w,o,sc,dele,md
def teil(p,V,DF):
    f=[q for q in os.listdir(D+'/'+p) if q.endswith('.mhclo')][0];ix,w,o,sc,dele,md=clo(f'{D}/{p}/{f}');z=np.load(f'{D}/{p}/{f[:-6]}.npz',allow_pickle=True)
    s=np.array([abs(V[sc[a][0]][i]-V[sc[a][1]][i])/sc[a][2] if a in sc else 1. for i,a in enumerate('xyz')])
    co=(V[ix]*w[...,None]).sum(1)+o*s;df={k:(d[ix]*w[...,None]).sum(1) for k,d in DF.items()};wg=(W[ix]*np.abs(w)[...,None]).sum(1);wg/=np.maximum(wg.sum(1),1e-9)[:,None]
    tex=''
    mp=os.path.normpath(f'{D}/{p}/{md}') if md else ''
    if mp and os.path.exists(mp):
        for l in open(mp):
            if l.startswith('diffuseTexture'):tex=os.path.normpath(os.path.dirname(mp)+'/'+l.split()[1])
    F=z['fvert'];nf=np.where(F[:,3]==F[:,0],3,4) if F.shape[1]>3 else np.full(len(F),3);return dict(co=C2(co),F=F,nf=nf,U=z['texco'],FU=z['fuvs'],W=wg,df={k:C2(d) for k,d in df.items()}),dele,tex
E_='expression/units/caucasian/';lr=lambda n,k:{E_+n%'left':k,E_+n%'right':k}
AUS=dict(lach={E_+'mouth-corner-puller':.95,E_+'mouth-upward-retraction':.10,E_+'mouth-part-later':.0,**lr('eye-%s-slit',.18)},
 auf={E_+'mouth-open':.55,E_+'mouth-corner-puller':.55,E_+'mouth-upward-retraction':.35},
 ruf={E_+'mouth-open':.85,E_+'mouth-corner-puller':.55,E_+'mouth-upward-retraction':.45,E_+'mouth-elevation':.25},
 oh={E_+'mouth-open':.55,E_+'mouth-protusion':.45,E_+'mouth-pursing':.35},
 blink=lr('eye-%s-closure',1.),weit=lr('eye-%s-opened-up',.8),braue={**lr('eyebrows-%s-up',.9),**lr('eyebrows-%s-extern-up',.3)})
b2=lambda n,k:{n%'l':k,n%'r':k}
SCHOEN_F={'head/head-oval':.55,'chin/chin-width-decr':.30,'chin/chin-prominent-incr':.10,**b2('eyes/%s-eye-scale-incr',.42),**b2('eyes/%s-eye-height2-incr',.25),**b2('eyes/%s-eye-corner2-up',.30),**b2('eyes/%s-eye-bag-decr',.6),**b2('cheek/%s-cheek-bones-incr',.30),**b2('cheek/%s-cheek-volume-incr',.12),'mouth/mouth-upperlip-volume-incr' if 0 else 'mouth/mouth-lowerlip-volume-incr':.30,'mouth/mouth-upperlip-height-incr':.15,'mouth/mouth-angles-up':.25,'nose/nose-scale-horiz-decr':.25}
SCHOEN_M={'head/head-square':.30,'chin/chin-bones-incr':.30,'chin/chin-prominent-incr':.30,'chin/chin-width-incr':.12,**b2('eyes/%s-eye-scale-incr',.12),**b2('eyes/%s-eye-bag-decr',.5),**b2('cheek/%s-cheek-bones-incr',.35),'nose/nose-scale-horiz-decr':.12,'mouth/mouth-angles-up':.2,'mouth/mouth-lowerlip-volume-incr':.12}
sk_=lambda n:D+'/skins/textures/'+n
# name: (Geschlecht, Herkunft-Mischung, Extra-Züge, Haut, Haar, Kleidung, Brauen, Auge)
fg=[s.decode() if isinstance(s,bytes) else str(s) for s in B['fgstr']] if B['fgstr'].dtype.kind!='S' or B['fgstr'].dtype.itemsize>1 else None
if fg is None:
    r=b''.join(B['fgstr'].tolist() if 0 else [bytes(q) if len(bytes(q)) else b'\0' for q in B['fgstr']]).decode();ii=list(B['fgidx'])+[len(r)];fg=[r[a:b].strip('\0') for a,b in zip(ii,ii[1:])]
kb=fg.index('body');maske=B['group']==kb;FB,FUB=B['fvert'][maske],B['fuvs'][maske];print('Koerper-Flaechen',len(FB))

from PIL import Image
S0=2.46;SX=2.86
P={'f1':('female',{},1.60,.90),'f2':('female',{'nose/nose-point-up':.4,'head/head-round':.4},1.66,.88),'f3':('female',{'mouth/mouth-scale-horiz-incr':.3,'head/head-oval':.3},1.58,.92),
'm1':('male',{},1.42,.92),'m2':('male',{'head/head-square':.25,'chin/chin-cleft-incr':.3},1.40,.96),'m3':('male',{'head/head-oval':.4,'nose/nose-point-up':.3},1.46,.90)}
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
tex=lambda n:np.asarray(Image.open(D+'/skins/textures/'+n).convert('RGB')).astype(np.float32)
for n,(g,ex,ke,kn) in P.items():
    V=V0.copy();kid=.20 if g=='female' else .22
    for alt,k in(('young',1-kid),('child',kid)):[V.__iadd__(k*mi*(ziel(f'macrodetails/caucasian-{ge}-{alt}')+ziel(f'macrodetails/universal-{ge}-{alt}-averagemuscle-averageweight'))) for ge,mi in((('female',.35),('male',.65)) if g=='female' else ((g,1.),))]
    for q,k in {**(SCHOEN_F if g=='female' else SCHOEN_M),**ex}.items():V+=k*ziel(q)
    DF={a:sum(k*ziel(q) for q,k in d.items()) for a,d in AUS.items()};jp=lambda j:V[JO[j]].mean(0)
    zug={t:teil(p,V,DF)[0] for t,p in dict(wimpern='eyelashes/eyelashes01' if g=='female' else 'eyelashes/eyelashes04',brauen='eyebrows/eyebrow001' if g=='female' else 'eyebrows/eyebrow008',auge='eyes/high-poly',zaehne='teeth/teeth_base',zunge='tongue/tongue01').items()}
    C_=C2(V);hw=W[:,GR.index('kopf')]>.9;ku=np.unique(FB);hv=ku[hw[ku]];o=C_[hv];top=o[:,2].max();vorn=o[:,1].min();hint=o[:,1].max()
    kinn=C_[hv][np.abs(o[:,0])<.012];kinn=kinn[kinn[:,1]<vorn+.045];kz=kinn[:,2].min();s=.515/(top-kz);sx=s*SX/S0;off=np.array([0,(vorn+hint)/2-.016/s,kz-.020/s])
    e=zug['auge']['co'];L=e[e[:,0]<0];ec=(L.min(0)+L.max(0))/2;er=(L[:,0].max()-L[:,0].min())/2
    A=lambda p:(p-off)*np.array([sx,s,s])
    c1=A(ec);c1[2]-=.004;nas=A(C_[hv][np.argmin(o[:,1]+99*(np.abs(o[:,0])>.004)+99*(o[:,2]>ec[2]-.015)+99*(o[:,2]<ec[2]-.06))])
    mund=A(zug['zaehne']['co'].mean(0)*np.array([0,1,1]));rr=er*s
    def warp(p):
        q=A(p);d=np.zeros_like(q)
        nz=(q-nas)*np.array([1,1,.9]);w=1-st(.014,.062,np.linalg.norm(nz,axis=-1));d+=w[...,None]*((q-(nas+np.array([0,.030,.006])))*(kn-1))
        for sg in(1,-1):
            c=c1*np.array([sg,1,1]);v=q-c;r=np.linalg.norm(v,axis=-1);w=1-st(rr*1.10,rr*(2.9 if g=='female' else 4.1),r);d+=w[...,None]*v*(np.array([ke*s/sx,ke,ke])-1)
            d[...,0]+=w*sg*(-.010)
        q=q+d;x,y,z=q[...,0],q[...,1],q[...,2]
        u=1-st(.02,.25,z)                                   # Kiefer: Frauen schmal, Männer kräftig
        q=np.stack([x*(1-(.20 if g=='female' else .02)*u),y,z],-1)
        ba=np.exp(-((np.abs(q[...,0])-.115)/.06)**2-((z-.150)/.055)**2)*(q[...,1]<-.03);q[...,0]+=np.sign(q[...,0])*ba*(.018 if g=='female' else .006);q[...,1]-=ba*.012   # runde Wangen
        nn=nas+np.array([0,.004,.004]);v=q-nn;w=np.exp(-(np.linalg.norm(v*np.array([1,.8,1]),axis=-1)/.026)**2);q=q+w[...,None]*np.array([0,-.010,.004 if g=='female' else .001])+(w*.18)[...,None]*v*np.array([1,0,1])
        h=(1-st(-.005,.060,q[...,2]))*st(-.13,-.04,q[...,1]);R_=np.hypot(q[...,0],q[...,1]-.02);f=np.where(R_>.055,(.055/np.maximum(R_,1e-6)),1.);f=1+(f-1)*h;return np.stack([q[...,0]*f,(q[...,1]-.02)*f+.02,q[...,2]],-1)
    aus={};f=(W[FB][:,:,GR.index('kopf')]>.55).all(1);F,FU=FB[f],FUB[f];u,inv=np.unique(F,return_inverse=True);F=inv.reshape(F.shape);H0=C_[u];H=warp(H0)
    # weich zeichnen (Pixar-Haut), Lider und Lippen scharf lassen
    ec2=warp(ec[None])[0];ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);ed=np.unique(np.sort(ed,1),axis=0);be=np.minimum(np.linalg.norm(H-ec2,axis=1),np.linalg.norm(H-ec2*[-1,1,1],axis=1));mm=warp((zug['zaehne']['co'].mean(0)*np.array([0,1,1]))[None])[0]
    fest=np.clip(st(.075,.12,be)*st(.05,.10,np.linalg.norm((H-mm)*[.7,.5,1],axis=1))*st(.045,.085,np.linalg.norm(H-H[np.argmin(np.where((np.abs(H[:,0])<.02)&(H[:,2]>.16)&(H[:,2]<.24),H[:,1],9))],axis=1)),0,1)*.6
    for _ in range(7):
        a_=np.zeros_like(H);z_=np.zeros(len(H))
        for i,j in((0,1),(1,0)):np.add.at(a_,ed[:,i],H[ed[:,j]]);np.add.at(z_,ed[:,i],1)
        if g=='female' and _<5:nk=np.clip(1-np.linalg.norm((H-(nas+np.array([0,.012,-.004])))*[.8,.6,1],axis=1)/.050,0,1)*1.3
        else:nk=0*fest
        H=H+(a_/z_[:,None]-H)*np.clip(np.maximum(fest,nk*0),0,.8)[:,None]
    T_=tex('young_lightskinned_female_diffuse.png' if g=='female' else 'young_lightskinned_male_diffuse.png');uv=np.zeros((len(u),2));uv[F.ravel()]=B['texco'][FU.ravel()];hh=T_.shape[0];c=T_[np.clip(((1-uv[:,1])*hh).astype(int),0,hh-1),np.clip((uv[:,0]*hh).astype(int),0,hh-1)];rot=c[:,0]/(c[:,1]+1)
    nahm=np.linalg.norm((H-mm)*[.75,.6,1.],axis=1)<.115;med=np.median(rot[H[:,1]<-.05]);print(n,'rot',np.round(np.quantile(rot[nahm],[.1,.5,.7,.8,.9,.97]),2),round(float(med),2));lip=st(med*1.02,med*1.14,rot)*nahm
    q2=H[:,[0,2]];dd=np.hypot(q2[:,None,0]-q2[None,:,0],q2[:,None,1]-q2[None,:,1]);tief=H[:,1]-np.where(dd<.016,H[None,:,1],9).min(1);vorne=st(.026,.012,tief) if 0 else 1-st(.010,.024,tief)
    ml=np.median(H[(lip>.6)&(H[:,1]<-.185)&(np.abs(H[:,0])<.02)][:,2]);print('Mundlinie',round(float(ml),3));innen=(1-vorne)*(np.abs(H[:,0])<.062)*(H[:,2]-ml<.030)*(H[:,2]-ml>-.075)*(H[:,1]>-.205)
    dz=H[:,2]-ml-.10*np.abs(H[:,0])**1.5;xx=H[:,0]/(.053 if g=='female' else .058);hh_=np.where(dz>0,(.015 if g=='female' else .010)*(1-.22*np.exp(-(H[:,0]/.006)**2)),.021 if g=='female' else .015);lip=np.clip((1.12-xx**2-(dz/hh_)**2)*3.5,0,1)*(1-innen)*(H[:,1]<-.15)
    nw=c1;aus.update(haut_co=H.astype('f4'),haut_F=F.astype('i4'),lip=lip.astype('f4'),innen=innen.astype('f4'))
    def froh(P_,a):
        k={'lach':1.,'auf':.75,'ruf':.7}.get(a,0.);o_=np.zeros_like(P_)
        for sg in(1,-1):w=np.exp(-((P_[:,0]-sg*.056)/.030)**2-((P_[:,2]-mm[2]+.004)/.026)**2)*(P_[:,1]<mm[1]+.045);o_+=(k*w)[:,None]*np.array([sg*.011,.004,.017]);w=np.exp(-((P_[:,0]-sg*.105)/.045)**2-((P_[:,2]-.165)/.035)**2)*(P_[:,1]<-.02);o_+=(k*w)[:,None]*np.array([sg*.003,-.008,.007])
        return o_
    for a,d in DF.items():aus['haut_d_'+a]=(warp(H0+C2(d)[u])-warp(H0)+froh(H,a)).astype('f4')
    for t in('wimpern','zaehne','zunge'):
        q=zug[t];co=q['co'];w0=warp(co);sk1=np.array([.84,1,1]) if t=='zaehne' else 1.;FF=q['F'];nf=q['nf']
        if t=='zaehne':ob_=co[:,2]>np.median(co[:,2]);k_=ob_[FF].all(1);FF,nf=FF[k_],nf[k_];us,iv=np.unique(FF,return_inverse=True);FF=iv.reshape(FF.shape)
        else:us=np.arange(len(co))
        if t=='wimpern':k_=(w0[FF][:,:,2].mean(1)>ec2[2]);FF,nf=FF[k_],nf[k_];q=dict(q,FU=q['FU'][k_])
        if t=='zaehne':w0=w0*np.array([.84,1,1])+np.array([0,-.001,-.017])
        aus.update({t+'_co':w0[us].astype('f4'),t+'_F':FF.astype('i4'),t+'_nf':nf.astype('i1')})
        if t=='wimpern':aus['wimpern_uv']=q['U'][q['FU']].astype('f4')
        for a in DF:aus[f'{t}_d_{a}']=((warp(co+q['df'][a])-warp(co))*sk1)[us].astype('f4')
    b_=zug['brauen']['co'];BL=[];BD={a:[] for a in DF}
    for sg in(-1,1):
        i0=np.nonzero(b_[:,0]*sg>0)[0];x=np.abs(b_[i0,0]);gr=np.quantile(x,np.linspace(.03,.97,10))
        for m_ in range(9):
            i1=i0[(x>=gr[m_])&(x<=gr[m_+1])];BL.append(warp(b_[i1]).mean(0))
            for a in DF:BD[a].append((warp(b_[i1]+zug['brauen']['df'][a][i1])-warp(b_[i1])).mean(0))
    w_=zug['wimpern']['co'];ww=warp(w_);LL=[];LD={a:[] for a in DF}
    for sg in(-1,1):
        c_=ec2*np.array([-sg,1,1]);i0=np.nonzero((w_[:,0]*sg>0)&(ww[:,2]>c_[2]+.004))[0];d_=np.linalg.norm(ww[i0]-c_,axis=1);x=np.abs(ww[i0,0]);gr=np.linspace(x.min()+.002,x.max()-.004,10)
        for m_ in range(9):
            i1=i0[(x>=gr[m_])&(x<=gr[m_+1])];i1=i1 if len(i1) else i0[[np.argmin(np.abs(x-(gr[m_]+gr[m_+1])/2))]];i2=i1[np.argsort(np.linalg.norm(ww[i1]-c_,axis=1))[:3]];LL.append(ww[i2].mean(0))
            for a in DF:LD[a].append((warp(w_[i2]+zug['wimpern']['df'][a][i2])-ww[i2]).mean(0))
    aus['lid']=np.array(LL,'f4')
    for a in DF:aus['lid_d_'+a]=np.array(LD[a],'f4')
    aus['braue']=np.array(BL,'f4')
    for a in DF:aus['braue_d_'+a]=np.array(BD[a],'f4')
    aus['auge']=np.array([[ec2[0],ec2[1],ec2[2]]],'f4');aus['auge_r']=np.array([rr*ke],'f4');oh=H[(np.abs(H[:,0])<.2)&(H[:,2]>.30)];aus['skull']=np.array([np.abs(H[H[:,2]>.33][:,0]).max(),H[:,1].min(),H[:,1].max(),H[:,2].max()],'f4')
    be=np.linalg.norm(H-ec2,axis=1)/(rr*ke);vo=(H[:,1]<ec2[1]-.01);print('Lid r',np.round(np.sort(be[vo])[[0,20,60,100,140,180]],2),'lip',int((lip>.5).sum()));np.savez(f'{Z}/{n}.npz',**aus);print(n,len(H),'auge',np.round(ec2,3),'r',round(rr*ke,3),'mund',np.round(mm,3),'nase',np.round(nas,3),'schaedel',np.round(aus['skull'],3),'min',np.round(H.min(0),3),'lip',int((lip>.5).sum()),int((innen>.5).sum()))
import shutil
for q in('eyelashes01','eyelashes04'):shutil.copy(f'{D}/eyelashes/{q}/{q}.png',Z)
