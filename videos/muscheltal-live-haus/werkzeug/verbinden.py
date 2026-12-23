"""Kulisse (assets/kulisse.mp4) + Cappy + Melone/Mandarine -> assets/bg.mp4.  verbinden.py <cappy-bilder> [t,t,… vorschau.jpg [kulissen-ordner]]"""
import sys,os,math,subprocess,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from regie import *
cv2.setNumThreads(1);CB=sys.argv[1];W,H=1080,1920;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);_c={}
def cap(P):
    n=f'{CB}/{name(P)}'
    if n not in _c:
        if len(_c)>30:_c.clear()
        a=cv2.imread(n,-1)
        if a is None:return None
        a=a.astype(np.float32)/255;a[...,:3]=np.clip(a[...,:3]*np.array([.98,1.05,1.10],np.float32),0,1);a=np.dstack([a[...,:3]*a[...,3:],a[...,3]]);_c[n]=cv2.resize(a,(860,960),interpolation=cv2.INTER_CUBIC) if a.shape[1]!=860 else a
    return _c[n]
FU=(430,852)
def over(f,p,M,a=1.):
    q=np.clip(cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_CUBIC if abs(M[0,0])>1 else cv2.INTER_AREA),0,1)*a;f*=1-q[...,3:];f+=q[...,:3]
def kreis(f,x,y,rx,ry,a,col=(0,0,0),bl=12):
    x0,x1,y0,y1=[int(v) for v in(max(0,x-rx-3*bl),min(W,x+rx+3*bl),max(0,y-ry-3*bl),min(H,y+ry+3*bl))]
    if x1<=x0 or y1<=y0:return
    d=np.sqrt(((xx[y0:y1,x0:x1]-x)/rx)**2+((yy[y0:y1,x0:x1]-y)/ry)**2);m=(a*np.clip((1.25-d)/.6,0,1)**1.5)[...,None];f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+np.array(col,np.float32)*m
def kugel(r,ph,mand=False):
    s=int(r*2+8);y,x=np.mgrid[0:s,0:s].astype(np.float32);X=(x-s/2)/r;Y=-(y-s/2)/r;d=X*X+Y*Y;Z=np.sqrt(np.clip(1-d,0,1));al=np.clip((1-np.sqrt(d))*r+.5,0,1);li=np.clip(-.45*X+.62*Y+.64*Z,0,1)[...,None];sp=np.clip(-.36*X+.52*Y+.775*Z,0,1)[...,None]**40
    c,q=math.cos(ph),math.sin(ph);x1=X*c-Y*q;y1=X*q+Y*c;t_=.75;y2=y1*math.cos(t_)-Z*math.sin(t_);z2=y1*math.sin(t_)+Z*math.cos(t_);an=np.arctan2(x1,y2)
    if mand:col=np.zeros((*X.shape,3),np.float32)+np.array([.04,.50,.99],np.float32)*(1-.10*(np.cos(an*10)>.86)[...,None]);k=(np.hypot(x1,y2)<.13)&(z2>0);col[k]=(.12,.50,.22)
    else:st=np.sin(an*8+1.1*np.sin(z2*9+an*3)+.6*np.sin(z2*21));m=np.clip((st+.05)/.35,0,1)[...,None];col=np.array([.34,.86,.58],np.float32)*(1-m)+np.array([.12,.44,.12],np.float32)*m;k=(np.hypot(x1,y2)<.10)&(z2>0);col[k]=(.22,.40,.42)
    return np.dstack([np.clip(col*(.36+.85*li)+sp*.5,0,1)*al[...,None],al])
def setz(f,x,y,r,ph,mand=False):m=kugel(r,ph,mand);s=m.shape[0];over(f,m,np.float32([[1,0,x-s/2],[0,1,y-s/2]]))
rs=np.random.default_rng(8);ST=[(rs.uniform(-1,1),rs.uniform(.55,1.25),rs.uniform(.6,1.4),rs.integers(3),rs.uniform(0,6)) for _ in range(46)];DU=[(rs.uniform(-1,1),rs.uniform(.3,1.),rs.uniform(.6,1.3)) for _ in range(18)]
def frame(i,f):
    t=i/FPS;s=SHOT(t);f=f.astype(np.float32)/255;shx=shy=0
    if s=='h3':f=cv2.GaussianBlur(cv2.warpAffine(f,np.float32([[1.15,0,-81],[0,1.15,-180]]),(W,H),borderMode=cv2.BORDER_REFLECT),(0,0),13)
    for a,g in((KRACH,20),(FLUT,16)):
        q=t-a
        if 0<=q<.5:shx+=g*math.exp(-q*8)*math.sin(q*70);shy+=1.3*g*math.exp(-q*8)*math.cos(q*62)
    if s=='h4' and KRACH-.55<t<KRACH:u=sm(KRACH-.55,KRACH,t);kreis(f,760,1290,60+190*u,16+44*u,.36*u,(.05,.09,.14),20)
    k=bild(i)
    if k and s=='h2':                                       # rundes LIVE-Fenster unten links
        c=cap(k['P'])
        if c is None:return (np.clip(f,0,1)*255+.5).astype(np.uint8)
        R_=205;cx,cy=275,1430;e=np.float32(cv2.GaussianBlur(f[cy-R_:cy+R_,cx-R_:cx+R_],(0,0),24))*.55+np.array([.62,.40,.12],np.float32)*.45;z=.64;j_=-60*k['hop'];q=cv2.warpAffine(c,np.float32([[z,0,R_-430*z],[0,z,R_-300*z+j_+20]]),(2*R_,2*R_),flags=cv2.INTER_AREA);e=e*(1-q[...,3:])+q[...,:3]
        y_,x_=np.mgrid[-R_:R_,-R_:R_].astype(np.float32);d=np.hypot(x_,y_);kreis(f,cx,cy+14,R_+18,R_+18,.35,(.1,.05,.05),14);pu=9*abs(math.sin(t*6))
        cv2.circle(f,(cx,cy),int(R_+8+pu),(.30,.12,1.),10,cv2.LINE_AA);m_=np.clip(R_-3-d,0,1)[...,None];f[cy-R_:cy+R_,cx-R_:cx+R_]=f[cy-R_:cy+R_,cx-R_:cx+R_]*(1-m_)+e*m_;cv2.circle(f,(cx,cy),R_-3,(1,1,1),9,cv2.LINE_AA);k=None
    if k:
        c=cap(k['P'])
        if c is None:return (np.clip(f,0,1)*255+.5).astype(np.uint8)
        S_,hop,m=k['s'],k['hop'],MU[min(i,len(MU)-1)];v=0
        k0=bild(i-1) if i and SHOT((i-1)/FPS)==s else None
        if k0:v=hop-k0['hop']
        br=1+.007*math.sin(t*2.6)+.018*m+.35*max(-.12,min(.12,v))-(.07 if k0 and k0['hop']>.05 and hop<=.05 else 0)   # atmet, streckt sich im Sprung, staucht bei der Landung
        x,y=k['x']+shx,k['y']+shy;jy=-hop*105*S_;sx=S_/math.sqrt(br);sy=S_*br;sh=k['dreh']+.012*math.sin(t*1.7)+.014*math.sin(t*5.1)*m
        al=np.dstack([np.zeros((*c.shape[:2],3),np.float32)+np.array([.03,.07,.12],np.float32)*c[...,3:],c[...,3]]);q_=.34;g=1-.35*min(1,hop)
        M=np.float32([[sx,-.62*q_*S_,x-FU[0]*sx+.62*q_*S_*FU[1]+60*hop],[0,q_*S_,y-6-FU[1]*q_*S_]]);q=cv2.GaussianBlur(cv2.warpAffine(al,M,(W,H)),(0,0),9)*.50*g;f=f*(1-q[...,3:])+q[...,:3];kreis(f,x-15*S_,y-26*S_,205*S_,38*S_,.42*g,(.04,.08,.13),16)
        if s=='h1' or hop>.05:                                                                   # Staubwölkchen an den Pfoten
            for e,g_,r_ in DU[:10]:u=(t*2.2+r_*3+e)%1;kreis(f,x+e*250*S_+0,y-20-70*u*g_,34*S_*r_*(.5+u),24*S_*r_*(.5+u),.42*(1-u)*.6,(.60,.74,.88),12)
        over(f,c,np.float32([[sx,-sh*S_,x-FU[0]*sx+sh*S_*FU[1]],[0,sy,y+jy-FU[1]*sy]]))
    return (np.clip(f,0,1)*255+.5).astype(np.uint8)
def lauf(j):return frame(*j).tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:
        L=[]
        for x in sys.argv[2].split(','):
            i=round(float(x)*FPS);s=SHOT(i/FPS);d=sys.argv[4] if len(sys.argv)>4 else None
            if d:a=cv2.imread(f'{d}/{s}.jpg');a=cv2.resize(a,(W,H))
            else:v=cv2.VideoCapture('assets/kulisse.mp4');v.set(1,i);a=v.read()[1]
            L.append(cv2.resize(frame(i,a),(360,640),interpolation=cv2.INTER_AREA))
        n=min(6,len(L))
        while len(L)%n:L.append(L[-1]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(L[j:j+n]) for j in range(0,len(L),n)]));sys.exit()
    from multiprocessing import Pool
    def quelle():
        v=cv2.VideoCapture('assets/kulisse.mp4')
        for i in range(N):yield i,v.read()[1]
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-g','24','-movflags','+faststart','assets/bg.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(lauf,quelle(),2):q.stdin.write(b)
    q.stdin.close();q.wait();print('ok',N)
