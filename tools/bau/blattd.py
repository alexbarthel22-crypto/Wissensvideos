import glob,sys
from PIL import Image,ImageDraw
import os
skip=('p0','p1','p2','p3','p4','p5')
F=[f for f in sorted(glob.glob('d/*.png')) if not(os.path.basename(f)[:2] in skip and os.path.basename(f)[1:2].isdigit())]
F=[f for f in F if not f[:-4][-1] in '1234567' or 'blume' in f]
z=130;c=14;o=Image.new('RGB',(c*z,(len(F)+c-1)//c*z),(120,180,205));d=ImageDraw.Draw(o)
for k,f in enumerate(F):
  m=Image.open(f).convert('RGBA');m.thumbnail((z-6,z-16),Image.LANCZOS);o.paste(m,(k%c*z+(z-m.width)//2,k//c*z+z-m.height),m);d.text((k%c*z+3,k//c*z+1),os.path.basename(f)[:-4],fill='black')
o.save('bd.png');print(len(F))
