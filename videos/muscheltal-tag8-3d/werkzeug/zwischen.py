"""Zwischenbilder für ruhige Szenen aus dem Bildfluss (jedes 2. Bild ist gerendert). zwischen.py <bilder>; zwischen.py <bilder> warte = Zahl fehlender Pflichtbilder"""
import sys,os,json,numpy as np
D=sys.argv[1];VOLL='a1 a2 b1 b2 b4 b5 c1 c3 c4 e1 f1 d3'.split();SCHNELL=dict(a1=(30,68),a2=(0,36),b1=(74,97),b4=(0,50),c2=(10,37),c3=(0,30),d1=(0,61),d2=(16,41),d5=(84,139),d7=(0,34),b3=(12,30),f3=(20,99),i2=(0,37),f1=(45,80),f2=(0,64));SCHNELL.update({s:(0,999) for s in VOLL});RE=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/schnitt.json'))['reihe'];p=lambda s,f:f'{D}/{s}_{f:04d}.png'
if len(sys.argv)>2:print(sum(not os.path.exists(p(s,f)) for s,_,n in RE for f in range(n) if f%2==0 or SCHNELL.get(s,(0,0))[0]<=f<SCHNELL.get(s,(0,0))[1]));sys.exit()
import cv2;from multiprocessing import Pool
cv2.setNumThreads(1)
def warp(a,fl,k):h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(a,x+fl[...,0]*k,y+fl[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def mach(j):
    s,f=j;a=cv2.imread(p(s,f-1),-1)[...,:3]
    if not os.path.exists(p(s,f+1)):cv2.imwrite(p(s,f),a);return
    b=cv2.imread(p(s,f+1),-1)[...,:3];g=[cv2.cvtColor((q/257).astype(np.uint8),cv2.COLOR_BGR2GRAY) for q in(a,b)];d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);ab,ba=d.calc(g[0],g[1],None),d.calc(g[1],g[0],None);A,B=a.astype(np.float32),b.astype(np.float32)
    x,y=warp(A,warp(ba,ba,.5)*.5+0,1.),warp(B,warp(ab,ab,.5)*.5,1.);cv2.imwrite(p(s,f),np.clip((x+y)/2,0,65535).astype(np.uint16))
if __name__=='__main__':
    J=[(s,f) for s,_,n in RE for f in range(1,n,2) if not os.path.exists(p(s,f))]
    with Pool(4) as P:P.map(mach,J,2)
    print('Zwischenbilder',len(J))
