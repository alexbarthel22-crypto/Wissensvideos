"""Farbkorrektur, Lichtschein, Vignette, Korn, Hochskalieren; PNG-Folgen -> assets/bg.mp4.  nach.py <bilderordner> [testbild ausgabe]"""
import cv2,sys,os,subprocess,numpy as np
cv2.setNumThreads(3);W,H=1080,1920;LEN=dict(s1=96,s2=100,s3=96,s4=90,s5=88,s6=92,s7=156)
BL=dict(s1=.22,s2=.10,s3=.10,s4=.14,s5=.20,s6=.42,s7=.50);SAT=dict(s1=1.22,s2=1.2,s3=1.2,s4=1.1,s5=1.12,s6=1.18,s7=1.2);rg=np.random.default_rng(1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=1-.30*np.clip(((xx/W-.5)**2*1.3+(yy/H-.5)**2)*2.2-.12,0,1)[...,None]
KO=[cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),.8)[...,None]*.011 for _ in range(6)]
def mach(p,s,f):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/65535;a=a[...,:3]
    l=a.max(2,keepdims=True);h=a*np.clip((l-.72)/.28,0,1);b=sum(cv2.GaussianBlur(h,(0,0),k)*g for k,g in((4,.5),(14,.6),(40,.7)));a=1-(1-a)*(1-np.clip(b*BL[s],0,1))
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=a+(a-cv2.GaussianBlur(a,(0,0),1.6))*.55;a=np.clip(a,0,1)
    a=a+(a*a*(3-2*a)-a)*.38;g=a@np.array([.07,.72,.21],np.float32);a=g[...,None]+(a-g[...,None])*SAT[s];a=a*VIG+KO[f%6]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8)
if len(sys.argv)>3:
    p=sys.argv[2];cv2.imwrite(sys.argv[3],mach(p,os.path.basename(p)[:2],0));sys.exit()
q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-vf','fps=30','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-g','30','-movflags','+faststart','assets/bg.mp4'],stdin=subprocess.PIPE)
for s,n in LEN.items():
    for f in range(n):q.stdin.write(mach(f'{sys.argv[1]}/{s}_{f:04d}.png',s,f).tobytes())
q.stdin.close();q.wait();print('ok')
