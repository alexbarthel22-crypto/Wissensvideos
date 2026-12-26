"""Pixar-Köpfe (gebacken mit pixar_backen.py): echte Lider/Lippen/Ohren, große glänzende Augen, Mimik als Formen. human() in figuren3d.py ruft kopf() auf."""
from lib import *;import lib,os;from lib import _e
PIX=os.environ.get('PIXKOPF','/tmp/claude-0/-home-user-TikTok-/f94d1d0f-e3b5-575a-8bf4-326d28829f20/scratchpad/mh/pix');FERN=[False];_z={};_n=[0,0];_km={}
FORMEN=('lach','auf','ruf','oh','blink','weit','braue','angst')
def _d(z,t,a):   # 'angst' = Mundwinkel nach unten (umgekehrtes Lächeln)
    return -.70*z[t+'_d_lach'] if a=='angst' else z[f'{t}_d_{a}']
IRIS={'#f2cf72':(.10,.33,.66),'#e9b45c':(.10,.33,.66),'#d9a34f':(.12,.40,.42),'#b5502a':(.12,.38,.16),'#6b3518':(.30,.17,.05),'#f4f4f6':(.16,.30,.45)}
def _augmat(ir):
    if ('auge',ir) in _km:return _km['auge',ir]
    m,n,b,o=newmat('pixauge');P=n.n('ShaderNodeTexCoord').outputs['Object'];X=n.n('ShaderNodeSeparateXYZ',i={0:P}).outputs;M=n.math
    q=M('SQRT',M('ADD',M('MULTIPLY',X[0],X[0]),M('MULTIPLY',X[2],X[2])));vorn=n.ss(M('MULTIPLY',X[1],-1.),.05,.12);w=M('ARCTAN2',X[0],X[2])
    st=n.n('ShaderNodeTexNoise',i={'Vector':n.n('ShaderNodeCombineXYZ',i={0:M('MULTIPLY',w,7.),1:M('MULTIPLY',q,2.2)}).outputs[0],'Scale':2.2,'Detail':3.}).outputs[0]
    hell=tuple(min(1,c*1.7+.05) for c in ir);dk=tuple(c*.30 for c in ir);c=n.mix(n.ss(st,.35,.68),ir,hell);c=n.mix(n.ss(X[2],-.42,.30),n.mix(.45,c,hell),n.mix(.55,c,dk));c=n.mix(n.ss(q,.50,.61),c,tuple(k*.10 for k in ir));c=n.mix(n.ss(q,.285,.315),(.004,.003,.004),c)
    we=n.mix(n.ss(X[2],.30,.95),(.90,.90,.92),(.60,.58,.66));n.set(b,'Base Color',n.mix(M('MULTIPLY',M('SUBTRACT',1.,n.ss(q,.61,.64)),vorn),we,c));n.set(b,'Roughness',.16);n.set(b,'Coat Weight',1.);n.set(b,'Coat Roughness',.02);n.set(b,'Subsurface Weight',.06);n.set(b,'Subsurface Scale',.01);_km['auge',ir]=m;return m
def _angstbraue():   # innen hoch und zusammen, außen tief
    u=np.array([i/8 for i in range(9)]*2);return np.stack([np.repeat([.010,-.010],9)*(1-u),0*u-.002,.034*(1-u)**1.3-.016*u],1)
def _wimper(tx):
    if tx in _km:return _km[tx]
    m,n,b,o=newmat('wimper');t=n.n('ShaderNodeTexImage',i={'Vector':n.n('ShaderNodeUVMap').outputs[0]});t.image=bpy.data.images.load(f'{PIX}/{tx}.png');n.set(b,'Base Color',(.010,.006,.005));n.set(b,'Roughness',.55);n.set(b,'Alpha',n.ss(t.outputs[1],.10,.55));_km[tx]=m;return m
def _netz(nm,co,F,nf=None,cols=None,uv=None,mt=None):
    me=bpy.data.meshes.new(nm);fs=[tuple(f[:q]) for f,q in zip(F.tolist(),(nf.tolist() if nf is not None else [4]*len(F)))];me.from_pydata(co.tolist(),[],fs)
    if cols is not None:me.color_attributes.new('Col','FLOAT_COLOR','POINT').data.foreach_set('color',np.concatenate([cols,np.ones((len(cols),1))],1).astype(np.float32).ravel())
    if uv is not None:me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.concatenate([u[:q] for u,q in zip(uv,nf)]).astype(np.float32).ravel())
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(mt);me.update();return me
def _formen(o,co,d):
    o.shape_key_add(name='Basis')
    for k in FORMEN:o.shape_key_add(name=k).data.foreach_set('co',(co+d(k)).astype(np.float32).ravel())
def _brauen(z,frau,B):
    """Brauen als weiche, spitz zulaufende Bögen; gleiche Punktzahl für jede Form"""
    V=[];F=[];br=(.0070 if frau else .0125);k=10
    for s in(0,1):
        L=B[s*9:s*9+9];o=len(V)
        for i,p in enumerate(L):
            t=i/8;p=p+np.array([0,-.004,.008+(.026 if frau else .024)*(1-t)**1.5*(.95 if frau else 1)]);r=br*(max(.02,math.sin(math.pi*min(1,(t*.90+.12))))**.55)*(1.10-.5*t);a_=L[min(8,i+1)]-L[max(0,i-1)];a_=a_/(np.linalg.norm(a_)+1e-9);aus_=np.array([p[0]*.7,-.24,.05]);aus_/=np.linalg.norm(aus_);u=np.cross(a_,aus_);u/=np.linalg.norm(u)
            for q in range(k):w=q/k*math.tau;V.append(p+aus_*(.004+.0048*math.cos(w))+u*r*math.sin(w))
        for i in range(8):F+=[(o+i*k+q,o+i*k+(q+1)%k,o+(i+1)*k+(q+1)%k,o+(i+1)*k+q) for q in range(k)]
        F+=[tuple(o+q for q in range(k))[::-1][:4]]
    return np.array(V),np.array([f for f in F if len(f)==4])
def kopf(J,h,sk,hair,frau,wer=None):
    i=int(frau)
    if wer is None:wer=('f' if frau else 'm')+str(_n[i]%3+1);_n[i]+=1
    z=_z.setdefault(wer,None) or dict(np.load(f'{PIX}/{wer}.npz'));_z[wer]=z;nah=not FERN[0];co=z['haut_co'];c0=np.array(C(sk));k=('haut',wer,sk,hair)
    if k not in _km:
        x,y,q=co.T;c=np.tile(c0,(len(co),1));g=lambda a,b,s_:np.exp(-((np.abs(x)-a)/s_[0])**2-((q-b)/s_[1])**2)
        ro=(g(.135,.165,(.050,.036))*(y<-.05)*(.80 if frau else .36)+np.exp(-(x/.030)**2-((q-.196)/.028)**2)*(y<-.17)*.34+(np.abs(x)>.205)*(q<.33)*.40)[:,None];c=c*(1-ro)+ro*c0*np.array([1.10,.60,.56])
        lp=(np.array(c0)*.45+np.array((.50,.045,.075))*.55 if frau else np.array(c0)*np.array((.90,.52,.48)));l=(z['lip']*(1. if frau else .5))[:,None];c=c*(1-l)+l*lp;n_=z['innen'][:,None];c=c*(1-n_)+n_*np.array([.16,.018,.022])
        e=z['auge'][0];r=np.minimum(np.linalg.norm(co-e,axis=1),np.linalg.norm(co-e*[-1,1,1],axis=1))/z['auge_r'][0];li=np.clip((1.30-r)/.22,0,1)[:,None]*.30;c=c*(1-li)+li*c0*np.array([.80,.52,.46])
        D=(co-np.array([0,.010,.272]))/np.array([.222,.246,.250]);D/=np.linalg.norm(D,axis=1)[:,None];X,Y,Z_=D.T;an=np.where(Y<-.10,.66-.12*np.abs(X)-1.5*np.clip(np.abs(X)-.55,0,1),-.38+.25*np.clip(-Y,0,1));an=np.where((Y>=-.10)&(Y<.12),.10,an);m=(np.clip((Z_-an+.02)/.10,0,1)*(np.abs(x)<.222))[:,None];c=c*(1-m)+m*np.array(C(hair))*.55
        _km[k]=_netz('kopf',co,z['haut_F'],cols=np.clip(c,0,1),mt=mat('skin'))
    J['F']=F=dict(J=J,ms=[],ph=R.random()*3)
    o=ob(_km[k].copy() if nah else _km[k],None,h)
    if nah:_formen(o,co,lambda a:_d(z,'haut',a));F['ms'].append(o)
    md=o.modifiers.new('s','SUBSURF');md.levels=md.render_levels=1 if nah else 0
    bc=tuple(q*.62+.003 for q in C(hair));V,FB=_brauen(z,frau,z['braue']);o=ob(_netz('braue',V,FB,cols=np.tile(bc,(len(V),1)),mt=mat('cloth')),None,h)
    if nah:_formen(o,V,lambda a:np.repeat(_angstbraue() if a=='angst' else z['braue_d_'+a],10,0));F['ms'].append(o)
    if frau:
        V,FB,I=_lidstrich(z['lid']);o=ob(_netz('lidstrich',V,FB,cols=np.tile((.014,.008,.006),(len(V),1)),mt=mat('matte')),None,h)
        if nah:_formen(o,V,lambda a:_d(z,'lid',a)[I]);F['ms'].append(o)
    if nah:
        for t,cc in(('zaehne',(.93,.92,.89)),('zunge',(.72,.20,.20))):o=ob(_netz(t,z[t+'_co'],z[t+'_F'],z[t+'_nf'],cols=np.tile(cc,(len(z[t+'_co']),1)),mt=mat('eye' if t=='zaehne' else 'skin')),None,h);_formen(o,z[t+'_co'],lambda a,t=t:_d(z,t,a));F['ms'].append(o)
    if 'ball' not in _km:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=1.);q_=bpy.context.object;_km['ball']=q_.data;q_.data.polygons.foreach_set('use_smooth',[True]*len(q_.data.polygons));q_.data.materials.append(mat('eye'));bpy.data.objects.remove(q_);g=G();g.ell((0,0,0),(1,1,1),'glow','#ffffff',10);_km['licht']=g.mesh('glanz')
    r=float(z['auge_r'][0]);ir=IRIS.get(hair,(.20,.085,.030))
    for s,nm in((-1,'L'),(1,'R')):
        p=z['auge'][0]*np.array([-s,1,1]);a=_e(T(*p),h);a['_l']=[float(v) for v in p];J['auge'+nm]=a;o=ob(_km['ball'],T(s=r*.985),a);o.material_slots[0].link='OBJECT';o.material_slots[0].material=_augmat(ir)
        for dx,dz,rr in((-.26,.30,.115),(.20,-.26,.055)):d=np.array([dx,-math.sqrt(1-dx*dx-dz*dz),dz])*r*.995;ob(_km['licht'],T(p[0]+d[0],p[1]+d[1],p[2]+d[2],0,0,0,(r*rr,r*.03,r*rr)),h)
    mimik(F,-1,0.)
def _lidstrich(B):
    """Lidstrich + fünf geschwungene Wimpern außen; Punkte -> (Netz, Zuordnung zu den 18 Kurvenpunkten)"""
    V=[];F=[];I=[]
    def rohr(L,rr,ix,k=6):
        o=len(V)
        for i,p in enumerate(L):
            a_=L[min(len(L)-1,i+1)]-L[max(0,i-1)];a_=a_/(np.linalg.norm(a_)+1e-9);n1=np.cross(a_,[0,-1,.2]);n1/=np.linalg.norm(n1);n2=np.cross(a_,n1)
            for q in range(k):w=q/k*math.tau;V.append(p+(n1*math.cos(w)+n2*math.sin(w))*rr[i]);I.append(ix[i])
        for i in range(len(L)-1):F.extend((o+i*k+q,o+i*k+(q+1)%k,o+(i+1)*k+(q+1)%k,o+(i+1)*k+q) for q in range(k))
    for s in(0,1):
        sg=-1 if s==0 else 1;L=[B[s*9+i]+np.array([0,-.003,.001]) for i in range(9)];e=L[8]+np.array([sg*.010,.004,.007]);rohr(L+[e],[.0016]+[.0030]*3+[.0036]*5+[.0008],[s*9+i for i in range(9)]+[s*9+8])
        for i in(3,4,5,6,7,8):p=L[i];l_=.016+.0022*i;d=np.array([sg*(.10+.115*(i-2)),-.75,.95-.05*i]);d/=np.linalg.norm(d);rohr([p,p+d*l_*.55,p+d*l_*.85+np.array([0,.001,l_*.34])],[.0022,.0016,.0003],[s*9+i]*3,5)
    return np.array(V),np.array(F),np.array(I)
def mimik(F,f,t,mund='lach',wert=1.,offen=.85,blick=(0,0),braue=0.):
    d=dict(mund) if isinstance(mund,dict) else {mund:wert};d={k:max(0,min(1,v)) for k,v in d.items()};off=d.get('auf',0)+d.get('ruf',0)+d.get('oh',0)
    if 'lach' not in d:d['lach']=max(0,.75*(1-off))
    zt=(t+F['ph'])%3.1;d['blink']=max(max(0,1-abs(zt-.10)/.10),max(0,(.6-offen)*1.4),.24-.3*max(0,offen-.95));d['weit']=max(0,min(1,(offen-.88)*3.));d['braue']=max(0,min(1,braue*34))
    for o in F['ms']:
        for k in o.data.shape_keys.key_blocks[1:]:k.value=d.get(k.name,0);k.keyframe_insert('value',frame=f)
    for s in 'LR':e=F['J']['auge'+s];key(e,f,T(*e['_l'],-blick[1],0,blick[0]))
def redet(t,ph=0.):
    a=.5+.5*math.sin(t*12+ph);b=.5+.5*math.sin(t*7.7+ph*2+1);return dict(auf=.80*a*(1-.45*b),ruf=.30*b*a,oh=.55*max(0,b-.6)*2*(1-a))
