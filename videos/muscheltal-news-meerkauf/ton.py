# python3 ton.py <musik.wav> <ausgabe.wav>: Stimme, News-Musik, Alarm, Akzente
import sys,json,glob,subprocess,numpy as np,soundfile as sf
SR=44100;B=json.load(open('werkzeug/bilder.json'));z=B['z'];N=int(B['n']/24*SR);m=np.zeros((N,2));rg=np.random.default_rng(2)
def lad(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float);return x/np.abs(x).max()
sfx=lambda n:lad(sorted(glob.glob('../*/assets/sfx/'+n))[0])
def put(x,at,g=1.):
    x=x if x.ndim==2 else np.stack([x,x],1);a=max(0,int(at*SR));k=min(len(x),N-a);m[a:a+k]+=x[:k]*g
v=lad('assets/voice/roh.wav');e=np.zeros(N);q=np.abs(v[:,0]);h=np.convolve(q,np.ones(4000)/4000,'same');e[:min(N,len(h))]=h[:N];duck=1-.5*np.clip(e/.06,0,1);mu=lad(sys.argv[1])[:N];mu=np.pad(mu,((0,N-len(mu)),(0,0)));r=np.ones(N);r[:int(1.9*SR)]=.45
m+=mu*(duck*r)[:,None]*.40;put(v,0,1.0)
al=sfx('alarm.wav');k=min(len(al),int(1.9*SR));al=al[:k]*np.linspace(1,0,k)[:,None]**.6;put(al,0,.26)
def glocke(n,at,g):f=440*2**((n-69)/12);t=np.arange(int(.9*SR))/SR;put(sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*d) for q,a,d in((1,1,5),(2.76,.35,9))),at,g)
def wisch(at):k=int(.35*SR);u=np.linspace(0,1,k);x=np.convolve(rg.normal(0,1,k),np.ones(6)/6,'same');put(x*np.sin(np.pi*u)**2,at-.2,.22)
def bumm(at,g):t=np.arange(int(.5*SR))/SR;put(np.sin(2*np.pi*(52*t+5*(1-np.exp(-t*22))))*np.exp(-t*8),at,g)
bumm(0,.6)
for a in(z['MK']-.1,z['NEU']-.12,z['ENT']-.1):wisch(a);bumm(a,.5)
for i,k in enumerate(('KO','FT','ME')):glocke(79+4*i,z[k]-.05,.16)
for i,n in enumerate((79,83,86,91)):glocke(n,z['URL']+i*.07,.13)
bumm(z['BB'],.45);k=int(.4*SR);m[-k:]*=np.linspace(1,0,k)[:,None]**.7;sf.write(sys.argv[2],np.tanh(m*.95),SR)
