"""Echte Haare für die Figuren: tausende feine Kurven, vom Scheitel aus gekämmt, in Strähnen gebündelt, mit Pony, Fall und Wellen."""
from lib import *;import lib
ANZ=[26000]   # Haare je Figur (Menge: weniger und etwas dicker)
CZ=.272;RX,RY,RZ=.222,.246,.250   # Kopf-Ellipsoid in Kopf-Koordinaten (Gesicht nach -Y)
def _huelle(P,h):
    """Punkte auf Abstand h über die Kopfhaut schieben (nur nach außen)"""
    q=(P-np.array([0,.012,CZ]))/np.array([RX,RY,RZ]);l=np.linalg.norm(q,axis=1);f=np.where(l<1+h,(1+h)/np.maximum(l,1e-6),1.);return q*f[:,None]*np.array([RX,RY,RZ])+np.array([0,.012,CZ])
def _wurzeln(rg,n,hat):
    D=rg.normal(0,1,(n*6,3));D/=np.linalg.norm(D,axis=1)[:,None];x,y,z=D.T
    ansatz=np.where(y<-.10,.66-.10*np.abs(x)*1.2-.75*np.clip(np.abs(x)-.55,0,1)*2,-.38+.25*np.clip(-y,0,1));ansatz=np.where((y>=-.10)&(y<.12),.02,ansatz)   # Haaransatz: Stirn, Schläfe, Nacken
    k=z>ansatz+rg.normal(0,.025,len(z))
    if hat:k&=z<.72
    return D[k][:n]
def _wege(D,rg,lang,ln,hat,K,schwung):
    n=len(D);S=.055;P=np.array([0,.012,CZ])+D*np.array([RX,RY,RZ])*.985;W=[P.copy()];x,y,z=D.T;pony=(y<-.28)&(z>.30);seite=np.where(x>S,1.,-1.);L=np.where(pony,np.where(hat,.085,(.165 if lang else .125)+.05*np.abs(x-S)),ln);L=np.where(~pony&(y<-.05)&(z<.45),np.where(lang,ln*.88,.075),L)
    ds=(L/(K-1))[:,None];hoch=(.055 if lang else .034)+.035*np.clip(z,0,1)
    v=np.stack([seite*(.95-.25*z),np.where(pony,-.75,.30+.35*np.clip(y+.3,0,1)),np.where(z>.55,-.25,-1.)],1)
    for i in range(1,K):
        s=i/(K-1);q=(P-np.array([0,.012,CZ]))/np.array([RX,RY,RZ])**2;N_=q/np.maximum(np.linalg.norm(q,axis=1),1e-6)[:,None]
        g=np.stack([seite*np.where(pony,.62+schwung,.10),np.where(pony,-.12,.10+.06*(~pony)),np.full(n,-1.)],1);v=v*.62+g*(.25+.45*s);vv=v-N_*np.minimum(0,(v*N_).sum(1))[:,None];vv/=np.linalg.norm(vv,axis=1)[:,None]+1e-6
        P=P+vv*ds;P=_huelle(P,hoch*(.45+1.1*min(1,s*2.4))*(1. if not lang else 1.-.25*s)+.012)
        if lang:   # über Schultern und Rücken
            u=P[:,2]<.06;P[u,1]=np.maximum(P[u,1],.02+.16*np.clip((.06-P[u,2])/.12,0,1)*(np.abs(P[u,0])<.17));P[:,0]=np.where(u,P[:,0]*.985,P[:,0])
        W.append(P.copy())
    return np.stack(W,1)
def haar(par,farbe,lang,hat,seed=1,n=None):
    n=n or ANZ[0];rg=np.random.default_rng(seed);K=10;dunkel=sum(C(farbe))<.08;ln=.50 if lang else .082;schw=rg.uniform(-.1,.25)
    D=_wurzeln(rg,n,hat);n=len(D);kk=min(900,max(120,n//26));G_=D[rg.choice(n,kk,replace=False)];nah=(D@G_.T).argmax(1)
    l=ln*rg.uniform(.80,1.10,n);lg=ln*rg.uniform(.86,1.08,kk);A=_wege(D,rg,lang,l,hat,K,schw);B=_wege(G_,rg,lang,lg,hat,K,schw)[nah]
    s=np.linspace(0,1,K)[None,:,None];off=(A[:,:1]-B[:,:1]);bu=B+off*(1-.62*s);m=.34*np.clip(s*1.3,0,1)*rg.uniform(.55,1.25,n)[:,None,None];P=A*(1-m)+bu*m
    ph=rg.random(kk)[nah]*6.28;t=np.linspace(0,1,K)[None,:]
    if lang:a,fq=.016,rg.uniform(7,10)
    elif dunkel:a,fq=.006,11.
    else:a,fq=.005,7.
    P[:,:,0]+=a*np.sin(fq*t+ph[:,None])*t;P[:,:,1]+=a*np.cos(fq*t+ph[:,None]*1.3)*t*.8;P+=rg.normal(0,.0028,(n,1,3))*s
    fl=rg.random(n)<.05;P[fl]+=rg.normal(0,.014,(int(fl.sum()),1,3))*s**2   # einzelne fliegende Haare
    c=(np.array((.70,.425,.175)) if C(farbe)[0]>.7 and C(farbe)[1]>.4 and C(farbe)[2]<.35 else np.array(C(farbe)))*(1. if dunkel and max(C(farbe))<.02 else 1.45);st=rg.uniform(.90,1.13,kk)[nah][:,None];col=np.clip(c*st*rg.uniform(.85,1.18,(n,1))+rg.uniform(0,.018,(n,1))*np.array([1.,.75,.5]),0,1);he=rg.random(n)<.12;col[he]=np.clip(col[he]*1.45+.01,0,1)
    r=.00098*(9000/n)**.42;hc=bpy.data.hair_curves.new('haar');hc.add_curves([K]*n);hc.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel());ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.interp(np.linspace(0,1,K),[0,.5,.85,1],[1,1,.7,.12])*r,n).astype(np.float32))
    ca=hc.attributes.new('Col','FLOAT_COLOR','CURVE');ca.data.foreach_set('color',np.concatenate([col,np.ones((n,1))],1).astype(np.float32).ravel())
    if 'haar' not in lib._m:
        m_,N0,b_,o=newmat('haar');c0=N0.n('ShaderNodeAttribute',attribute_name='Col').outputs[0];ic=N0.n('ShaderNodeHairInfo').outputs['Intercept'];N0.set(b_,'Base Color',N0.mix(N0.ss(ic,0.,.75),N0.mix(1.,c0,(.50,.46,.44),'MULTIPLY'),N0.mix(1.,c0,(1.22,1.18,1.10),'MULTIPLY')));b_.inputs['Roughness'].default_value=.34;b_.inputs['Specular IOR Level'].default_value=.55
        tr=N0.n('ShaderNodeBsdfTranslucent',i={'Color':c0});mx=N0.n('ShaderNodeMixShader',i={0:.16,1:b_.outputs[0],2:tr.outputs[0]});N0.L.new(mx.outputs[0],o.inputs[0]);lib._m['haar']=m_
    hc.materials.append(lib._m['haar']);return ob(hc,None,par,'haar')
