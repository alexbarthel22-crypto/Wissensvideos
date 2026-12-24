"""Haltungen für Cappy als Nachrichtensprecherin: regie.py <capdir> -> auftrag.json + bilder.json (Bild -> Haltung, Hüpfer)"""
import json,math,os,sys,hashlib,subprocess,numpy as np
A=sys.argv[1];FPS=24;T=json.load(open('assets/voice/timings_roh.json'));DUR=T['duration'];N=round(DUR*FPS);W=[(w['display'].lower(),w['start']) for l in T['lines'] for w in l['words']]
wo=lambda q:[s for d,s in W if q in d][0]
x=np.frombuffer(subprocess.run('ffmpeg -loglevel error -i assets/voice/roh.wav -f f32le -ac 1 -ar 24000 -',shell=True,capture_output=True).stdout,np.float32);k=1000;n=len(x)//k
e=np.sqrt((x[:n*k].reshape(-1,k)**2).mean(1));m=np.clip(e/np.percentile(e,88),0,1.05)**.8;m[e<.012]=0
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(max(0,min(1,(x-a)/(b-a))))
def kl(P,t):
    v=P[0][1]
    for a,b in P[1:]:v+=(b-v)*sm(a-.17,a+.04,t)
    return v
MK,KO,FT,ME,NEU,BB,GYM,ENT,URL=wo('meerkauf'),wo('köder'),wo('tickets'),wo('mehr'),wo('neu'),wo('bizeps'),wo('gym'),wo('entdeck'),wo('muscheltal.de');BL=[1.7,3.9,6.2,8.1,10.0,DUR-.8]
def h(t):
    i=min(len(m)-1,round(t*FPS));mu=float(m[i]) if i<len(m) else 0
    K=dict(yaw=kl([(0,-.1),(.75,.22),(1.1,-.1),(MK,-.45),(KO,.35),(FT,-.35),(ME,.05),(NEU,.3),(BB,-.45),(GYM,.25),(ENT,-.15),(URL,.1)],t),nick=kl([(0,-.18),(.6,.05),(1.0,-.15),(1.5,0),(MK,-.24),(MK+.5,.02),(KO,-.14),(FT,.04),(ME,-.16),(NEU,.06),(BB,-.24),(BB+.6,0),(GYM,-.12),(ENT,.08),(URL,-.16),(URL+.7,.02)],t),roll=.09*math.sin(t*5.2)+(.10*math.sin(t*16) if t<1.4 else 0),mund=min(1,mu*(1.15 if t<2 else 1)),lid=max([math.sin(math.pi*(t-b)/.2) if b<=t<b+.2 else 0 for b in BL]))
    K['ol']=.5*sum(math.sin((t-a)*30) for a in (.4,3.1,7.4,9.4) if a<=t<a+.25);K['or']=-K['ol'];return K
r=lambda v,q:round(round(v/q)*q,3);J={};B=[]
for i in range(N):
    t=i/FPS;K=h((i-i%2)/FPS);P=dict(g=.75,yaw=r(K['yaw'],.04),roll=r(K['roll'],.03),nick=r(K['nick'],.03),mund=r(K['mund'],.12),lid=r(K['lid'],.34),ol=r(K['ol'],.25),b=[0,0,0,0],h=[0,0,0,0],mand=1);P['or']=r(K['or'],.25)
    f=A+'/c_'+hashlib.md5(json.dumps(P,sort_keys=True).encode()).hexdigest()[:12]+'.png';J[f]=dict(P,aus=f)
    hop=sum(math.sin(math.pi*(t-a)/d)*z for a,d,z in((0,.24,60),(.98,.24,44),(MK,.24,34),(BB,.26,44),(URL,.24,34),(URL+.8,.24,24)) if a<=t<a+d);B.append([os.path.basename(f),round(hop,1)])
json.dump(list(J.values()),open(A+'/auftrag.json','w'));json.dump(dict(b=B,dur=DUR,n=N,z=dict(MK=MK,KO=KO,FT=FT,ME=ME,NEU=NEU,BB=BB,GYM=GYM,ENT=ENT,URL=URL),w=[l['words'] for l in T['lines']]),open('werkzeug/bilder.json','w'));print(N,'Bilder',len(J),'Haltungen')
