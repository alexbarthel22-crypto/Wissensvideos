import schnee as S,json,os,sys,numpy as np
from PIL import Image,ImageColor
from concurrent.futures import ProcessPoolExecutor
A='/home/user/tiktok-/live/seite/bilder'; Z=A+('-silvester' if S.SILV else '-winter'); MW='mv.json' if S.SILV else 'mw.json'
bi=lambda im:Image.fromarray(np.clip(im,0,255).astype('uint8'))
def box(m): return m.split()[3].point(lambda v:255 if v>7 else 0).getbbox() or (0,0,2,2)
def masse(j,m,b): return [m.width,m.height,round(j['w']/2-b[0]),round(j['h']-j.get('fuss',j['h']/2)-b[1]),j['sk']]
def haus(a):
  i,j=a; im,k=S.haus(j,i); m=bi(im); b=box(m); m=m.crop(b); k=Image.fromarray(np.clip(k,0,255).astype('uint8')).crop(b); w,h=m.size; n=j['aus'][:-4]
  o=Image.new('RGBA',(w*2,h)); o.paste(m,(0,0)); q=Image.new('RGBA',(w,h),(255,255,255,0)); q.putalpha(k); o.paste(q,(w,0)); o.save(f'{Z}/{n}.webp',quality=84,method=4); return n,masse(j,m,b)
def sichern(n,j,im): m=bi(im); b=box(m); m=m.crop(b); m.save(f'{Z}/{n}.webp',quality=86,method=4); return n,masse(j,m,b)
def ding(j): im=S.ding(j); return None if im is None else sichern(j['aus'][:-4],j,im)
def stadt(a): i,j,f=a; im,_=S.haus(j,i,S.stadt(j,f,i)); return sichern(j['aus'][:-4],j,im)
if __name__=='__main__':
  for d in 'hdsi': os.makedirs(f'{Z}/{d}',exist_ok=True)
  S.deko(); was=sys.argv[1] if len(sys.argv)>1 else 'hds'; M=json.load(open(MW)) if os.path.exists(MW) else {}
  D=json.load(open('dinge.json')); F=json.load(open('stadtfarbe.json')); T=json.load(open('stadt.json')); H=json.load(open('stufen.json'))
  with ProcessPoolExecutor(4) as P:
    if 'h' in was: M.update(P.map(haus,list(enumerate(H)),chunksize=8))
    if 'd' in was: M.update(r for r in P.map(ding,D,chunksize=4) if r)
    if 's' in was: M.update(P.map(stadt,[(i,j,F[j['aus'][2:-4]]) for i,j in enumerate(T)]))
  # Baum → Weihnachtsbaum, Blumen → Pakete und Zuckerstange, dazu Schneemann
  for n,ziel,f in (('tanne','d/baum',1.15),('schneemann','d/schneemann',1),('tanne','d/tanne',1))+((('zahl','d/zahl',1),('raketen','d/raketen',1),('schwein','d/schwein',1)) if S.SILV else ()):
    m=Image.open(f'{S.XS}{n}.png'); b=box(m); q=S.DEKO[n]; j=dict(w=m.width,h=m.height,fuss=q['fuss'],sk=round(q['sk']/f)); m=m.crop(b); m.save(f'{Z}/{ziel}.webp',quality=88,method=4); M[ziel]=masse(j,m,b)
  im=np.zeros((210,230,4)); S.legen(im,'stange',160,150,95); S.legen(im,'pakete',95,165,130); j=dict(w=230,h=210,fuss=45,sk=110); M.update([sichern('d/blumen',j,im)])
  json.dump(M,open(MW,'w')); V=json.loads(open(A+'/masse.js').read().split('=',1)[1].rstrip(';\n')); V.update(M)
  open(Z+'/masse.js','w').write('window.WINTER=true;'+('window.SILVESTER=true;' if S.SILV else '')+'window.MASSE='+json.dumps(V,separators=(',',':'))+';\n'); print(len(M))
