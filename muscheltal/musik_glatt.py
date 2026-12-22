import numpy as np,subprocess,sys
f,out,ziel=sys.argv[1],sys.argv[2],float(sys.argv[3]);r=44100
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(r),'-']),np.float32).reshape(-1,2).astype(np.float64)
kw=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(r),'-i','-','-af','highpass=f=60:p=2,highshelf=f=1500:g=4','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout
k=np.frombuffer(kw,np.float32).reshape(-1,2).astype(np.float64);h=r//20;n=len(x)//h
def kurve(k,sek):
    e=(k[:n*h]**2).sum(1).reshape(n,h).mean(1);w=np.hanning(int(sek*20)|1);w/=w.sum();m=len(w)//2
    return 10*np.log10(np.convolve(np.pad(e,m,'wrap'),w,'valid')+1e-9)
def zeig(t,k):
    L=kurve(k,3);print(t,'3s-Kurve p5 %.1f median %.1f p95 %.1f Spanne %.1f'%(np.percentile(L,5),np.median(L),np.percentile(L,95),np.percentile(L,95)-np.percentile(L,5)))
zeig('vorher',k);g=np.zeros(n)
for _ in range(4):
    L=kurve(k*10**(np.interp(np.arange(len(k)),np.arange(n)*h+h/2,g)/20)[:,None],3);g=np.clip(g+np.median(L)-L,-5,5)
G=10**(np.interp(np.arange(len(x)),np.arange(n)*h+h/2,g)/20)[:,None];zeig('nachher',k*G)
y=(x*G).astype(np.float32)
a='alimiter=limit=0.8:level=0'
p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ac','2','-ar',str(r),'-i','-','-af','ebur128','-f','null','-'],input=y.tobytes(),capture_output=True,text=False).stderr.decode()
I=float(p.split('Integrated loudness:')[1].split('I:')[1].split()[0])
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(r),'-i','-','-af',f'volume={ziel-I}dB,{a}','-b:a','112k',out],input=y.tobytes(),check=True)
