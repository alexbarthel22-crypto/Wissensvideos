"""Setzt Kulisse + Häuser + Cappy + Melone zusammen -> assets/bg.mp4.  film.py <kulissen> <cappy-bilder> [t,t,... vorschau.jpg]"""
import sys,os,math,glob,subprocess,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from regie import *
cv2.setNumThreads(1);K,CB=sys.argv[1:3];W,H=1080,1920
f32=lambda a:a.astype(np.float32)/255
PL={k:f32(cv2.imread(f'{K}/{k}.jpg')) for k in('a2','a3','a4','a5','b')};HU={}
b=PL['b'];y_=np.clip((np.mgrid[0:H,0:W][0]/H-.74)/.08,0,1)[...,None].astype(np.float32);PL['b']=b*(1-y_)+y_*b.max(2,keepdims=True)*np.array([.66,.84,.985],np.float32)   # Grasrand unten wird Sand
for k in(2,3,4):
    a=cv2.resize(cv2.imread(f'{K}/n{k}/cl_0000.png',-1),(W,H),interpolation=cv2.INTER_CUBIC)[...,3].astype(np.float32)/65535;HU[k]=(f32(cv2.imread(f'{K}/n{k}.jpg')),np.clip(a,0,1)[...,None])
    ys,xs=np.where(a>.5);HU[k]+=((xs.min(),xs.max(),ys.max()),)
FALL={2:.46,3:1.66,4:THUD};ez2=lambda u:max(0,min(1,u))**2*(3-2*max(0,min(1,u)))
U=286.7;FY=None;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);ob=np.clip((.40*H-yy)/(.28*H),0,1)
_c={}
def cap(i):
    n=f'{CB}/{name(bild(i))}'
    if not os.path.exists(n):   # nur Vorschau: ähnlichste fertige Haltung
        b=bild(i);n=min(glob.glob(CB+'/c_*.png'),key=lambda p:sum(abs(float(x)-y)*w for x,y,w in zip(os.path.basename(p)[2:-4].split('_'),b,(3,1,1,1))))
    if n not in _c:
        if len(_c)>40:_c.clear()
        a=f32(cv2.imread(n,-1));a[...,:3]=np.clip(a[...,:3]*np.array([.98,1.05,1.10],np.float32),0,1);_c[n]=np.dstack([a[...,:3]*a[...,3:],a[...,3]])
    return _c[n]
FUSS=(430,852)   # Bodenpunkt im Cappy-Bild
def over(f,p,M,a=1.):
    q=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_CUBIC if abs(M[0,0])>1 else cv2.INTER_AREA);q=np.clip(q,0,1)*a;f*=1-q[...,3:];f+=q[...,:3]
def melone(r,ph):
    s=int(r*2+8);y,x=np.mgrid[0:s,0:s].astype(np.float32);X=(x-s/2)/r;Y=-(y-s/2)/r;d=X*X+Y*Y;Z=np.sqrt(np.clip(1-d,0,1));al=np.clip((1-np.sqrt(d))*r+.5,0,1)
    c,q=math.cos(ph),math.sin(ph);x1=X*c-Y*q;y1=X*q+Y*c;t_=.75;y2=y1*math.cos(t_)-Z*math.sin(t_);z2=y1*math.sin(t_)+Z*math.cos(t_)   # Pol schräg zur Kamera, rollt um die Blickachse
    an=np.arctan2(x1,y2);po=np.sqrt(x1*x1+y2*y2);st=np.sin(an*8+1.1*np.sin(z2*9+an*3)+.6*np.sin(z2*21));m=np.clip((st+.05)/.35,0,1)[...,None]
    col=np.array([.34,.86,.58],np.float32)*(1-m)+np.array([.12,.44,.12],np.float32)*m;li=np.clip(-.45*X+.62*Y+.64*Z,0,1)[...,None];sp=np.clip(-.36*X+.52*Y+.775*Z,0,1)[...,None]**40
    col=col*(.36+.85*li)+sp*.55;k=(np.hypot(x1,y2-0)<.10)&(z2>0);col[k]=(.22,.40,.42);return np.dstack([col*al[...,None],al])
def kreis(f,x,y,rx,ry,a,col=(0,0,0),bl=12):
    x0,x1,y0,y1=[int(v) for v in(max(0,x-rx-3*bl),min(W,x+rx+3*bl),max(0,y-ry-3*bl),min(H,y+ry+3*bl))]
    if x1<=x0 or y1<=y0:return
    d=np.sqrt(((xx[y0:y1,x0:x1]-x)/rx)**2+((yy[y0:y1,x0:x1]-y)/ry)**2);m=(a*np.clip((1.25-d)/.6,0,1)**1.5)[...,None];f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+np.array(col,np.float32)*m
rs=np.random.default_rng(4);DU=[(rs.uniform(-1,1),rs.uniform(.4,1.),rs.uniform(.6,1.3)) for _ in range(26)]
def rolle(f,x,y,r,ph,sch=.42):
    kreis(f,x+r*.45,y-2,r*1.15,r*.30,sch,(.05,.10,.16),10);m=melone(r,ph);s=m.shape[0];over(f,m,np.float32([[1,0,x-s/2],[0,1,y-r-s/2]]))
def frame(i):
    t=i/FPS;m=T['mund'][i];pl='a5';z=1.;bx,by=W/2,H*.62;bl=1.4;fx,fy,s=540,1612,1.2;hop=0
    if t<S3:
        pl='a2' if t<FALL[2] else 'a3' if t<FALL[3] else 'a4' if t<FALL[4] else 'a5';z=1.02+.012*t;u=ez2((t-THUD+.05)/.32);s=1.2-.24*u+.03*ez2((t-THUD-.5)/2.8);fx=540+150*u;fy=1612-22*u
        hop=.9*max(0,math.sin(math.pi*(t-THUD-.02)/.26)) if THUD+.02<t<THUD+.28 else 0
    elif t<S4:u=(t-S3)/(S4-S3);z=1.55+.04*u;by=H*.5;bl=7;q=ez((t-WO('L4','rechts')+.03)/.22);s=1.46+.04*u-.10*q;fx,fy=430-175*q,945+1.93*U*s
    elif t<S5:pl='b';u=(t-S4)/(S5-S4);z=1.02+.03*u;by=H*.55;s=1.02;fx,fy=500,1560
    elif t<S6:
        k=sum(t>=WO('L6',w)-.04 for w in('profilbild','rechts','tippen'));s=(1.2,1.42,1.34,1.40)[k];z=(1.05,1.2,1.36,1.55)[k];by=H*.5;bl=(1.4,3,5,7)[k];fy=945+1.93*U*s;fx=(540,540,258,244)[k];w=[S5,WO('L6','profilbild'),WO('L6','rechts'),WO('L6','tippen')][k];p=math.exp(-max(0,t-w)*14);s*=1+.05*p
    else:
        u=(t-S6)/(T['duration']-S6);z=1.04+.03*u;s=1.10+.03*u;fx,fy=460,1590
        for a,d,g in((MJ,.17,.6),(MJ+.18,.24,1.)):hop+=g*math.sin(math.pi*(t-a)/d) if a<t<a+d else 0
    shx=shy=0
    for k,a in((2,5),(3,8),(4,20)):
        q=t-FALL[k]
        if 0<=q<.5:shx+=a*math.exp(-q*8)*math.sin(q*70);shy+=a*1.3*math.exp(-q*8)*math.cos(q*62)
    sway=ob*(3.2*np.sin(t*1.5+yy*.004+xx*.002));gx=(xx-W/2-shx)/z+bx+sway;gy=(yy-H/2-shy)/z+min(max(by,H/2/z),H-H/2/z)
    if pl=='b':gx=gx+1.8*np.sin(gy*.55+t*4.5)*((gy>.545*H)&(gy<.60*H))
    f=cv2.remap(PL[pl],gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    cyb=min(max(by,H/2/z),H-H/2/z);P=lambda x,y:((x-bx)*z+W/2+shx,(y-cyb)*z+H/2+shy)
    if t<S3:
        for k in(2,3,4):
            q=t-FALL[k];im,a,(x0,x1,y1)=HU[k]
            if -.36<q<0:
                o=1-(1+q/.36)**2;M=np.float32([[z,0,W/2+shx-bx*z],[0,z*(1+.10*(1-o)),H/2+shy-cyb*z-o*(y1+60)-y1*z*.10*(1-o)]]);p=cv2.warpAffine(np.dstack([im*a,a]),M,(W,H));v=int(3+44*(1-o));p=cv2.blur(p,(1,v));px,py=P((x0+x1)/2,y1-20);kreis(f,px,py,(x1-x0)*.5,30,.38*(1-o),(.05,.09,.14),20);f=f*(1-p[...,3:])+p[...,:3]
            elif 0<=q<.75:
                br=(x1-x0)/2
                for e,g,r_ in DU:
                    u=1-(1-q/.75)**2;px,py=P((x0+x1)/2+e*br*(1+.55*u),y1-14-g*br*.30*u);kreis(f,px,py,br*.24*r_*(.5+u),br*.20*r_*(.5+u),.62*(1-q/.75)**1.3,(.66,.82,.95),14)
    if bl:f=cv2.GaussianBlur(f,(0,0),bl)
    if S4<=t<S5:                                          # Melone rollt hinter Cappy vorbei – sie merkt nichts
        q=(t-(WO('L5','riecht')-.10))/1.75
        if -.1<q<1.1:x=-110+1320*q;rolle(f,x,1452-9*abs(math.sin(q*13)),88,-(x/88))
    c=cap(i);br=1+.006*math.sin(t*2.3)+.014*m+.05*hop-.05*max(0,math.sin(math.pi*(t-THUD-.28)/.16))*(THUD+.28<t<THUD+.44);sh=.010*math.sin(t*1.7)+.012*math.sin(t*5.1)*m
    jy=-hop*46*s;sx=s/math.sqrt(br);sy=s*br
    al=np.dstack([np.zeros((*c.shape[:2],3),np.float32)+np.array([.03,.07,.12],np.float32)*c[...,3:],c[...,3]]);k=.34    # Sonnenschatten: Umriss flach auf den Sand gelegt
    g=1-.35*min(1,hop);M=np.float32([[sx,-.62*k*s*1.0,fx-FUSS[0]*sx+.62*k*s*FUSS[1]],[0,k*s,fy-6-FUSS[1]*k*s]]);q=cv2.GaussianBlur(cv2.warpAffine(al,M,(W,H)),(0,0),9)*.50*g;f=f*(1-q[...,3:])+q[...,:3]
    kreis(f,fx-15*s,fy-26*s,205*s,38*s,.42*g,(.04,.08,.13),16)
    M=np.float32([[sx,-sh*s,fx-FUSS[0]*sx+sh*s*FUSS[1]],[0,sy,fy+jy-FUSS[1]*sy]]);over(f,c,M)
    if t>=S6:                                             # Melone kommt zurück und bleibt neben ihr liegen
        q=ez(max(0,t-S6-.25)/1.35*.72);x=1230-330*q
        if q>0:rolle(f,x,1622,98,-(x/98))
    return (np.clip(f,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>4:
        c=[cv2.resize(frame(int(float(x)*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(',')];n=(len(c)+1)//2 if len(c)>5 else len(c)
        while len(c)%n:c.append(c[-1]*0)
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(c[j:j+n]) for j in range(0,len(c),n)]));sys.exit()
    from multiprocessing import Pool
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-g','15','-movflags','+faststart','assets/bg.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(frame,range(N),4):q.stdin.write(b.tobytes())
    q.stdin.close();q.wait();print('ok',N)
