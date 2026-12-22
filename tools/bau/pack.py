# Packt alle Renderbilder als WebP in live/seite/bilder und schreibt die Maße nach bilder/masse.js
import json,os,glob,sys
from PIL import Image,ImageChops
from concurrent.futures import ProcessPoolExecutor
Z='/home/user/tiktok-/live/seite/bilder'
def box(m): 
  b=m.split()[3].point(lambda v:255 if v>7 else 0).getbbox(); return b or (0,0,2,2)
def haus(j):
  n=j['aus'][:-4]; q=j['aus']; 
  if not(os.path.exists(q) and os.path.exists(n+'.m.png')): return None
  try: m=Image.open(q).convert('RGBA'); a=Image.open(n+'.m.png').convert('RGBA').split()[3]
  except Exception: return None
  b=box(m); m=m.crop(b); a=a.crop(b); w,h=m.size; o=Image.new('RGBA',(w*2,h)); o.paste(m,(0,0)); k=Image.new('RGBA',(w,h),(255,255,255,0)); k.putalpha(a); o.paste(k,(w,0)); o.save(f'{Z}/{n}.webp',quality=84,method=4)
  return n,[w,h,round(j['w']/2-b[0]),round(j['h']-j['fuss']-b[1]),j['sk']]
def ding(j,farbe=None):
  q=j['aus']
  if not os.path.exists(q): return None
  try: m=Image.open(q).convert('RGBA')
  except Exception: return None
  n=q[:-4]
  if farbe:
    a=Image.open(n+'.m.png').split()[3]; t=Image.new('RGB',m.size,'white'); t.paste(farbe,mask=a); m=Image.merge('RGBA',(*ImageChops.multiply(m.convert('RGB'),t).split(),m.split()[3]))
  b=box(m); m=m.crop(b); m.save(f'{Z}/{n}.webp',quality=86,method=4); f=j.get('fuss',j['h']/2) 
  return n,[m.width,m.height,round(j['w']/2-b[0]),round(j['h']-f-b[1]),j['sk']]
def stadt(a): return ding(*a)
if __name__=='__main__':
  for d in 'hdsic': os.makedirs(f'{Z}/{d}',exist_ok=True)
  M={}
  with ProcessPoolExecutor(3) as P:
    F=json.load(open('stadtfarbe.json'))
    for r in P.map(haus,json.load(open('stufen.json')),chunksize=8):
      if r: M[r[0]]=r[1]
    for r in P.map(ding,json.load(open('dinge.json'))+json.load(open('insel.json')),chunksize=8):
      if r: M[r[0]]=r[1]
    for r in P.map(stadt,[(j,F[j['aus'][2:-4]]) for j in json.load(open('stadt.json'))]):
      if r: M[r[0]]=r[1]
  for n in ('gras','sand','weg','wasser','marmor'): Image.open(f't/{n}.png').convert('RGB').save(f'{Z}/{n}.webp',quality=88)
  for n in ('netz1','netz2'): Image.open(f't/{n}.png').save(f'{Z}/{n}.webp',quality=80)
  C='../c3d/'
  if os.path.exists(C+'raumb.png'): Image.open(C+'raumb.png').convert('RGB').resize((1080,600)).save(f'{Z}/c/raum.webp',quality=86)
  L=[n for n in ['q0','q1','q2','q3','q4','q5','g0','g1','g2','g3','g4','g5','z0','z1','h0'] if os.path.exists(C+n+'.png')]; bb=None
  for n in L:
    b=box(Image.open(C+n+'.png').convert('RGBA')); bb=b if not bb else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
  for n in L: Image.open(C+n+'.png').convert('RGBA').crop(bb).save(f'{Z}/c/{n}.webp',quality=90)
  M['cappy']=list(bb)
  open(f'{Z}/masse.js','w').write('window.MASSE='+json.dumps(M,separators=(',',':'))+';\n'); print(len(M),bb)
