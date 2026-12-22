python3 -c "
from PIL import Image,ImageFilter
Image.open('raum.png').convert('RGB').filter(ImageFilter.GaussianBlur(2.5)).save('raumb.png')"
timeout 30 node strom.cjs /home/user/tiktok-/live/seite/fonts/lilita-one-latin-400-normal.woff2
python3 -c "
from PIL import Image
o=Image.new('RGB',(2200,1920),'white')
for i in (1,2): o.paste(Image.open(f's{i}.png').convert('RGB'),((i-1)*1120,0))
o.save('cappy-studio.png'); o.crop((0,0,2200,1000)).resize((1760,800),Image.LANCZOS).save('v.png')"
