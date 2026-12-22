import json,subprocess
from PIL import Image,ImageDraw,ImageFont
F={k:v['fuss'] for k,v in json.load(open('teile.json')).items()}; F.update(camp=130,fischer=130,baumhaus=130,surfer=130,pilz=130,kokos=130,steg=210,bruecke=100,bruecke2=100)
o=Image.open('meerinseln.png').convert('RGBA')
S=[('surfer',255,365,.62),('palme2',330,385,.5),('steg',330,425,.62),
('villa',790,365,.62),('palme1',655,365,.6),('palme5',935,370,.6),('steg',865,455,.62),('schirm',705,430,.55),('busch',900,410,.7),
('palast',260,955,.70),('palme3',95,975,.62),('palme0',420,985,.62),('steg',330,1075,.62),('schirm',165,1045,.55),('laterne',345,1025,.6),('busch',215,1050,.7),
('palast',790,890,.62),('palme4',640,900,.6),('palme2',930,885,.55),('turm',985,1125,.55),('pilz',640,1150,.52),('palme6',585,1170,.45),('bruecke',672,1050,.55),('bruecke2',925,1035,.55),('m12',735,985,.55)]
for n,x,y,s in sorted(S,key=lambda a:a[2]):
  m=Image.open(n+'.png').convert('RGBA'); f=F[n]*s; m=m.resize((round(m.width*s),round(m.height*s)),Image.LANCZOS); X,Y=round(x-m.width/2),round(y-(m.height-f)); o.alpha_composite(m,(max(0,X),max(0,Y)),(max(0,-X),max(0,-Y)))
o=o.convert('RGB'); d=ImageDraw.Draw(o); ft=ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}','DejaVu Sans:bold'],capture_output=True,text=True).stdout,27)
for x,y,t in ((265,45,'1  Eigene kleine Insel'),(800,45,'2  Villa-Insel mit Hafen'),(265,625,'3  Palast-Insel'),(800,625,'4  Eigenes Inselreich')):
  w=d.textlength(t,font=ft); d.rounded_rectangle((x-w/2-18,y-8,x+w/2+18,y+42),16,fill=(255,250,240),outline=(58,36,19),width=4); d.text((x-w/2,y),t,fill=(58,36,19),font=ft)
o.save('eigene-insel.png')
