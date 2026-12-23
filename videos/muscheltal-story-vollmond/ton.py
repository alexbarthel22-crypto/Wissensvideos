# python3 ton.py <musik.wav> <ausgabe.wav>: Musik, Wellen, Plopp, Platschen, Glitzern
import sys,subprocess,numpy as np,soundfile as sf
SR=44100;N=10*SR;V='../';rg=np.random.default_rng(3)
def lad(p):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
m=np.zeros((N,2))
def put(x,at,g=1.):
    a=int(at*SR);k=min(len(x),N-a);x=x if x.ndim==2 else np.stack([x,x],1);m[a:a+k]+=x[:k]*g
def norm(x):return x/np.abs(x).max()
import glob
find=lambda n:sorted(glob.glob(V+'*/assets/sfx/'+n))[0]
mu=norm(lad(sys.argv[1]));put(mu,0,.62)
w=norm(lad(find('amb_wellen.mp3')));w=np.tile(w,(int(np.ceil(N/len(w))),1));put(w[:N],0,.20)
def plopp(at,f0,g):k=int(.16*SR);t=np.arange(k)/SR;put(np.sin(2*np.pi*(f0*t+f0*3*t*t))*np.exp(-t*22),at,g)
plopp(.2,420,.18);plopp(2.7,440,.24);plopp(3.05,470,.22);plopp(3.55,300,.6)
p=norm(lad(find('platsch.wav')));put(p,3.96,.75);put(p,6.14,.6)
def glocke(n,at,g):f=440*2**((n-69)/12);t=np.arange(int(1.6*SR))/SR;put(sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*d) for q,a,d in((1,1,3),(2.76,.35,6),(5.4,.12,10))),at,g)
for i,n in enumerate((79,83,86,91,95,98,103)):glocke(n,4.05+i*.09,.13)
for i,n in enumerate((91,95,98)):glocke(n,6.68+i*.08,.14)
k=int(.55*SR);u=np.linspace(0,1,k);z=rg.normal(0,1,k);z=np.convolve(z,np.ones(9)/9,'same');put(z*u**3,3.45,.25)
e=np.ones(N);a=int(.05*SR);e[:a]=np.linspace(0,1,a);b=int(.5*SR);e[-b:]=np.linspace(1,0,b)**.7;m*=e[:,None];sf.write(sys.argv[2],np.tanh(m*.9),SR)
