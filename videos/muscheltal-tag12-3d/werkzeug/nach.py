"""Farbkorrektur, Lichtschein, Vignette, Korn, Hochskalieren; PNG-Folgen -> assets/bg.mp4.  nach.py <Bilder>  |  nach.py x <bild.png> <ausgabe.jpg>"""
import cv2,sys,os,json,subprocess,numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1);W,H=1080,1920;REIHE=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"schnitt.json")))["reihe"]
BL=dict(a1=.12,a9=.12,o1=.12,n1=.10,n2=.10,n3=.10,c1=.08,f1=.10,f2=.10);SAT=dict(c1=1.12);rg=np.random.default_rng(1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=1-.15*np.clip(((xx/W-.5)**2*1.3+(yy/H-.5)**2)*2.2-.12,0,1)[...,None]
KO=[cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*.011 for _ in range(6)]
def mach(p,s,f):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535;a=a[...,:3]
    l=a.max(2,keepdims=True);h=a*np.clip((l-.72)/.28,0,1);b=sum(cv2.GaussianBlur(h,(0,0),k)*g for k,g in((4,.5),(14,.6),(40,.7)));a=1-(1-a)*(1-np.clip(b*BL.get(s,.14),0,1))
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=a+(a-cv2.GaussianBlur(a,(0,0),1.6))*.55;a=np.clip(a,0,1)
    a=np.power(a,.80);a=a+(a*a*(3-2*a)-a)*.30;g=a@np.array([.07,.72,.21],np.float32);a=g[...,None]+(a-g[...,None])*SAT.get(s,1.14);a=a*VIG+KO[f%6]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8)
if len(sys.argv)>3:
    p=sys.argv[2];cv2.imwrite(sys.argv[3],mach(p,os.path.basename(p)[:2],0));sys.exit()
LISTE={}
def ar(j):
    d,s,f=j
    if 0:   # ruhiger, weich gezeichneter Hintergrund für echte Homepage-Bilder
        q,g=('b3',30+(f//2)%30) if s=='j1' else ('w0',abs((f//2)%116-58));a=mach(datei(d,q,g),q,f);z=1.05+.0005*f;M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]);return cv2.warpAffine(cv2.GaussianBlur(a,(0,0),13),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).tobytes()
    if 0:      # Code-Schritte: letztes Bild der Geschenk-Szene, weich gezeichnet, langsam näher
        a=mach(datei(d,'g1',131),'g1',0);z=1.04+.06*f/157;M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]);return cv2.warpAffine(cv2.GaussianBlur(a,(0,0),13),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).tobytes()
    return mach(datei(d,s,f),s,f).tobytes()
def datei(d,s,f):
    p=f'{d}/{s}_{f:04d}.png'
    if os.path.exists(p) or not os.environ.get('VORSCHAU'):return p
    import glob    # nur Vorschau: nächstes vorhandenes Bild
    L=[x for x in glob.glob(f'{d}/{s}_*.png')+glob.glob(os.environ['VORSCHAU']+f'/{s}_*.png') if 'tmp' not in x] or glob.glob(f'{d}/h1_0000.png');return min(L,key=lambda x:abs(int(x[-8:-4])-f))
if __name__=='__main__':
    D=sys.argv[1];OUT=sys.argv[2] if len(sys.argv)>2 else 'assets/bg.mp4'
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-g','24','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    J=[(D,s,f) for s,o,n in REIHE for f in range(o,o+n)]
    with Pool(int(os.environ.get('KERNE','3'))) as P:
        for b in P.imap(ar,J,4):q.stdin.write(b)
    q.stdin.close();q.wait();print('ok',len(J))
