import sys,glob
from PIL import Image,ImageDraw
import json
N=json.load(open('namen.json')); ids=[int(x) for x in sys.argv[2:]]
c=8; z=250; o=Image.new('RGB',(c*z,(len(ids)+c-1)//c*z),(125,180,90)); d=ImageDraw.Draw(o)
from PIL import ImageChops
F=[(255,236,200),(190,226,255),(255,205,220),(205,240,205)]
for k,i in enumerate(ids):
  m=Image.open(f'h/{i:03d}.png').convert('RGBA'); a=Image.open(f'h/{i:03d}.m.png').split()[3]
  t=Image.new('RGB',m.size,'white'); t.paste(F[k%4],mask=a); rgb=ImageChops.multiply(m.convert('RGB'),t); m=Image.merge('RGBA',(*rgb.split(),m.split()[3]))
  s=min(z/560,z/704)*1.1; m=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS); x=k%c*z+z//2-m.width//2; y=(k//c+1)*z-m.height; o.paste(m,(x,y),m); d.text((k%c*z+5,k//c*z+4),f'{i} {N[i]}',fill='black')
o.save(sys.argv[1])
