"""Zwischenbilder für ruhige Szenen aus dem Bildfluss (jedes 2. Bild ist gerendert). zwischen.py <bilder>; zwischen.py <bilder> warte = Zahl fehlender Pflichtbilder"""
import sys,os,json,numpy as np
D=sys.argv[1];RE=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/schnitt.json'))['reihe'];p=lambda s,f:f'{D}/{s}_{f:04d}.png'
V=[(0,999)];SCHNELL=dict(a1=V,b1=V,k1=[(0,30),(60,999)],q1=[(16,34),(60,999)],c2=V,c3=V,e1=V,e2=V,e3=V,h1=[(0,12),(58,115)],b2=[(10,30),(38,48)],b3=[(0,18),(32,34),(46,92),(94,96)],c1=[(0,30),(48,62),(66,70)],d1=[(9,30),(36,40),(44,50)],d3=[(4,8)],f1=[(12,42),(62,64),(88,90)],f2=[(10,98)],g1=[(0,62)],g2=[(0,96)],h2=[(6,18),(86,999)])
mu=lambda s,f:f%2==0 or any(a<=f<b for a,b in SCHNELL.get(s,[]))
if len(sys.argv)>2 and sys.argv[2]=='plan':   # Aufträge: erst gerade Bilder, dann schnelle Stellen
    for s in sys.argv[3].split():
        print(f'{s}:0:999:2')
        for a,b in SCHNELL.get(s,[]):print(f'{s}:{a|1}:{b-1}:2')
    sys.exit()
if len(sys.argv)>2:print(sum(not os.path.exists(p(s,f)) for s,_,n in RE for f in range(n) if mu(s,f)));sys.exit()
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
