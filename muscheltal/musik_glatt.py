"""Spielmusik ohne hörbare Lautstärke-Schwankungen (24.12., Fassung 2).
Aufruf: musik_glatt.py <aus.mp3> <ziel LUFS> <wiederholungen> <tempo> <ein1> [<ein2> …]
Mehrere Eingänge laufen NACHEINANDER (nie überblendet, sonst klingen zwei Stücke gleichzeitig).
Stufe 1: vier Frequenzbänder einzeln glätten (Handy-Lautsprecher geben den Bass nicht wieder – nur die Summe zu glätten reicht nicht),
Stufe 2: Summe so glätten, wie sie auf dem Handy klingt (ab 300 Hz)."""
import numpy as np,subprocess,sys
r=44100;h=441
def lies(f,t):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f]+(['-af',f'atempo={t}'] if t!='1' else [])+['-f','f32le','-ac','2','-ar',str(r),'-']),np.float32).reshape(-1,2).copy()
def filt(x,fn):
    n=len(x);m=1<<int(np.ceil(np.log2(n+r)));F=np.fft.rfftfreq(m,1/r).astype(np.float32)+1e-6;H=fn(F).astype(np.float32);return np.stack([np.fft.irfft(np.fft.rfft(x[:,k],m)*H,m)[:n].astype(np.float32) for k in(0,1)],1)
def huelle(x,sek):
    n=len(x)//h;e=(x[:n*h]**2).sum(1).reshape(n,h).mean(1);w=np.hanning(int(sek*r/h)|1);w/=w.sum();m=len(w)//2;return 10*np.log10(np.convolve(np.pad(e,m,'wrap'),w,'valid')+1e-10)
def gain(x,g):return x*(10**(np.interp(np.arange(len(x)),np.arange(len(g))*h+h/2,g)/20)).astype(np.float32)[:,None]
def glatt(x,sek,staerke,hoch,runter,mess=None):
    L=huelle(x if mess is None else mess,sek);laut=L[L>np.percentile(L,95)-30];z=np.median(laut) if len(laut) else 0;g=np.clip((z-L)*staerke,-runter,hoch);g=np.where(L<z-26,0,g);w=np.hanning(int(.12*r/h)|1);w/=w.sum();m=len(w)//2;return np.convolve(np.pad(g,m,'wrap'),w,'valid')
phone=lambda F:(1/np.sqrt(1+(300/F)**4))
def zeig(t,x):
    k=filt(x,phone)
    print(t,'(wie am Handy)',*['%.1fs: %.1f dB'%(s,np.percentile(huelle(k,s*2),95)-np.percentile(huelle(k,s*2),5)) for s in(.4,1,3)],flush=True)
def mach(x):
    zeig('vorher ',x);T=[250,1000,3500];lp=lambda f:(lambda F:1/(1+(F/f)**6));B=[];rest=x
    for f in T:
        b=filt(rest,lp(f));B.append(b);rest=rest-b
    B.append(rest);y=sum(gain(b,glatt(b,.8,.5,8,9)) for b in B)
    for s,st in((.6,.55),(2.5,1),(2.5,1)):
        y=gain(y,glatt(y,s,st,9,12,filt(y,phone)))
    zeig('nachher',y);return y
if __name__=='__main__':
    aus,ziel,n,t=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4];Y=[]
    for f in sys.argv[5:]:
        y=mach(lies(f,t))
        if len(sys.argv)>6:k=int(.18*r);y[-k:]*=np.linspace(1,0,k,dtype=np.float32)[:,None];k=int(.01*r);y[:k]*=np.linspace(0,1,k,dtype=np.float32)[:,None];y/=np.sqrt((filt(y,phone)**2).mean())*30
        Y.append(y)
    y=np.concatenate(Y*n)
    p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ac','2','-ar',str(r),'-i','-','-af','ebur128','-f','null','-'],input=y[:r*150].tobytes(),capture_output=True).stderr.decode();I=float(p.split('Integrated loudness:')[1].split('I:')[1].split()[0])
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(r),'-i','-','-af',f'volume={ziel-I}dB,alimiter=limit=0.8:level=0','-b:a','112k',aus],input=y.tobytes(),check=True)
