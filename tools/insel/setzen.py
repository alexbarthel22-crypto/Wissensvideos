import json
from PIL import Image
J=json.load(open('teile.json'))
FEST=[('villa',175,1052,.92),('palast',880,1062,.92),('laterne',330,925,1),('laterne',735,925,1),('busch',300,1400,1),('busch',775,1395,1.1),('huette',190,1460,1),('haus',895,1470,.95),('laterne',455,1505,1),('laterne',632,1505,1),('zelt',165,1712,.95),('schirm',650,1762,1),('turm',960,1752,.8),('m30',415,1390,1)]
BEW=[('palme',45,1175,.9),('palme',1035,1190,.9),('palme',395,1722,.95),('brunnen',540,1215,1)]
C={}
def lade(n,s):
  if (n,s) not in C:
    m=Image.open(n+'.png').convert('RGBA'); C[n,s]=(m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS) if s!=1 else m, J[n]['fuss']*s)
  return C[n,s]
def drauf(o,n,x,y,s):
  m,f=lade(n,s); X=round(x-m.width/2); Y=round(y-(m.height-f)); o.alpha_composite(m,(max(0,X),max(0,Y)),(max(0,-X),max(0,-Y)))
def szene(t,k=0):
  o=GR.copy(); import math
  p=.5-.5*math.cos(t*2*math.pi/6.); o.alpha_composite(Image.open(f'meer{round(p*11)}.png').convert('RGBA'),(0,1730)) if False else o.paste(ME[round(p*11)],(0,1730))
  L=[(n,x,y,s) for n,x,y,s in FEST]; L+=[(f'{n}{int(t*(4 if n=="brunnen" else 2.2)+i*3)%8 if n=="palme" else [0,1,2,3,4,5,6,7,6,5,4,3,2,1][int(t*8)%14]}',x,y,s) for i,(n,x,y,s) in enumerate(BEW)]
  x1=60+(t*52)%1000; x2=1010-(t*44+260)%960; L+=[(f'm1{int(t*9)%8}',x1,1572,1),(f'm2{int(t*8)%8}',x2,884,1)]
  for a in sorted(L,key=lambda a:a[2]): drauf(o,*a)
  return o
GR=Image.new('RGBA',(1080,1920)); GR.paste(Image.open('boden.png').convert('RGBA'),(0,630)); ME=[Image.open(f'meer{i}.png').convert('RGBA') for i in range(12)]
if __name__=='__main__': szene(1.).convert('RGB').save('insel.png')
