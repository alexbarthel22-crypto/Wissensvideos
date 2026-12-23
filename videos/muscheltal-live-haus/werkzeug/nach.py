"""Farbkorrektur, Lichtschein, Vignette, Korn, Hochskalieren; PNG-Folgen -> assets/bg.mp4.  nach.py <alte Bilder> <neue Bilder>  |  nach.py x <bild.png> <ausgabe.jpg>"""
import cv2,sys,os,json,subprocess,numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1);W,H=1080,1920;REIHE=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"schnitt.json")))["reihe"]
BL=dict(p2=.30,c1=.18,c2=.18,c3=.18);SAT=dict(c1=1.12,c2=1.12,c3=1.12,h1=1.24);rg=np.random.default_rng(1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=1-.15*np.clip(((xx/W-.5)**2*1.3+(yy/H-.5)**2)*2.2-.12,0,1)[...,None]
KO=[cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*.011 for _ in range(6)]
def mach(p,s,f):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535;a=a[...,:3]
    l=a.max(2,keepdims=True);h=a*np.clip((l-.72)/.28,0,1);b=sum(cv2.GaussianBlur(h,(0,0),k)*g for k,g in((4,.5),(14,.6),(40,.7)));a=1-(1-a)*(1-np.clip(b*BL.get(s,.14),0,1))
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=a+(a-cv2.GaussianBlur(a,(0,0),1.6))*.55;a=np.clip(a,0,1)
    a=a+(a*a*(3-2*a)-a)*.38;g=a@np.array([.07,.72,.21],np.float32);a=g[...,None]+(a-g[...,None])*SAT.get(s,1.2);a=a*VIG+KO[f%6]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8)
if len(sys.argv)>3:
    p=sys.argv[2];cv2.imwrite(sys.argv[3],mach(p,os.path.basename(p)[:2],0));sys.exit()
def ar(j):
    d,s,f=j;return mach(f'{d}/{s}_{f:04d}.png',s,f).tobytes()
if __name__=='__main__':
    ALT,NEU=sys.argv[1],sys.argv[2] if len(sys.argv)==3 else sys.argv[1]
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-g','24','-movflags','+faststart','assets/kulisse.mp4'],stdin=subprocess.PIPE)
    SJ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'schnitt.json')));kl=lambda s,f:max(SJ['halt'][s][0],min(SJ['halt'][s][1],f)) if s in SJ['halt'] else f
    J=[(ALT if s[0]=='s' else NEU,'h1' if s=='h3' else s,106 if s=='h3' else kl(s,(o+f)*SJ['schritt'].get(s,1))) for s,o,n in REIHE for f in range(n)]
    with Pool(3) as P:
        for b in P.imap(ar,J,4):q.stdin.write(b)
    q.stdin.close();q.wait();print('ok',len(J))
