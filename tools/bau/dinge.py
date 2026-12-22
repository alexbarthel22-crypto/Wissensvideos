import json,math
P=lambda k:[0]*27+[k,1,0,0,0]
J=[]
def d(n,obj,w=150,h=170,sk=88,fuss=22,nk=.22,yaw=-.35,boden=0,**k): J.append(dict(aus=f'd/{n}.png',obj=obj,w=w,h=h,sk=sk,fuss=fuss,nk=nk,yaw=yaw,boden=boden,**k))
def t(n,k,**o): d(n,99,P=P(k),**o)
R,Y,B,G,PI,W,O,T,V=[.88,.13,.11],[1,.74,.12],[.14,.48,.9],[.28,.66,.24],[1,.42,.62],[.97,.96,.93],[1,.5,.1],[.14,.72,.7],[.55,.3,.85]
t('muschel',1,w=176,h=150,sk=88,fuss=30); t('perle',2,sk=120); t('stern',3,sk=100,fuss=14); t('mond',4,sk=100,fuss=14); t('sonne',5,sk=96,fuss=22,c3=O)
for n,c in(('blume1',PI),('blume2',[1,.75,.85]),('blume3',Y),('blume4',R),('blume5',V)): t(n,10,sk=110,fuss=22,c3=c)
t('herz',11,sk=100,fuss=16,c3=[.95,.06,.16]); t('welle',12,sk=95,fuss=20,c3=B); t('krone',13,sk=100,fuss=34,nk=.32,c3=R); t('diamant',14,sk=125,c3=[.5,.85,1]); t('anker',16,sk=95,fuss=16); t('mango',17,sk=120,c3=O); t('ananas',8,sk=100,fuss=8); t('regenbogen',18,w=200,h=130,sk=100,fuss=14); t('koralle',19,sk=120,c3=PI)
t('uhr',21,sk=100,c3=R); t('ball',22,sk=118,c3=B); t('buch',23,w=190,sk=100,c3=R,nk=.5); t('becher',24,sk=105); t('eis',25,sk=80,c3=PI); t('muenze',28,sk=110); t('brief',29,w=170,sk=105,c3=R); t('fahne',15,sk=90,w=170,c3=R,fuss=10); t('kreuz',20,sk=110,c3=R); t('flamingo',7,sk=90,h=180,c3=PI)
d('blitz',40,sk=100); d('pokal',41,sk=90,w=170); d('truhe',42,w=190,sk=105,nk=.5,fuss=40); d('geschenk',43,sk=95,nk=.4,fuss=34,c1=PI,c2=Y)
for n,c in(('rot',R),('gelb',Y),('blau',B),('gruen',G),('lila',V),('rosa',PI)): d('ballon_'+n,44,w=130,h=230,sk=112,fuss=56,c3=c)
d('hammer',45,w=170,sk=100); d('kokos',46,sk=125,fuss=12); 
for i in range(4): d(f'krabbe{i}',47,w=200,h=130,sk=100,fuss=24,nk=.4,t=i*math.pi/2,yaw=0,boden=1)
for i in range(4): d(f'schildkroete{i}',48,w=220,h=170,sk=95,fuss=66,nk=.62,t=i*math.pi/2,yaw=-1.1,boden=1)
for i in range(2): d(f'fisch{i}',49,w=190,h=130,sk=110,t=i*3.14,c1=[1,.45,.08],c3=[1,.62,.15],yaw=-.15); d(f'fischb{i}',49,w=190,h=130,sk=110,t=i*3.14,c1=[.12,.42,.92],c3=[1,.8,.2],yaw=-.15)
d('delfin',50,w=330,h=170,sk=140,fuss=30,yaw=-.2,nk=.15); d('wal',51,w=520,h=370,sk=170,fuss=60,yaw=-.35,nk=.3)
for i in range(6): d(f'moewe{i}',52,w=230,h=140,sk=110,fuss=26,t=i*math.pi/3,yaw=-.9,nk=.35)
d('hai',53,w=190,h=140,sk=110,fuss=30,nk=.4)
d('piraten',54,w=420,h=400,sk=150,fuss=60,nk=.35); d('yacht',55,w=560,h=280,sk=190,fuss=50,nk=.3,yaw=-.35,c1=R)
for i in range(3): d(f'flugzeug{i}',56,w=330,h=220,sk=140,fuss=30,nk=.35,yaw=2.6,t=i*1.05,c1=R)
d('heissluft',57,w=330,h=460,sk=165,fuss=30,nk=.12)
for n,a,b in(('rot',R,W),('blau',B,Y),('gelb',Y,R),('tuerkis',T,PI)): d('segel_'+n,58,w=270,h=290,sk=130,fuss=54,nk=.45,c1=a,c3=b)
d('melone',59,w=190,h=110,sk=95,fuss=4,yaw=-.25); d('cocktail',60,sk=92,fuss=18,c1=PI); d('wuerfel',61,sk=120,nk=.5,fuss=20); d('surfbrett',62,w=120,h=210,sk=98,fuss=10,c1=T,c3=O); d('flaschenpost',63,sk=120); d('sandburg',65,w=250,h=200,sk=105,fuss=62,nk=.62,boden=1,yaw=-.38)
for i in range(4): d(f'kran{i}',64,w=440,h=520,sk=120,fuss=100,nk=.62,t=i*math.pi/2,yaw=-.38,boden=1)
d('seestern',66,w=150,h=110,sk=105,fuss=48,nk=.75,boden=1)
for n,c in(('rosa',PI),('blau',B),('gelb',Y),('tuerkis',T)): d('handtuch_'+n,67,w=150,h=170,sk=105,fuss=82,nk=.62,boden=1,yaw=-.6,c1=c)
d('blumen',68,w=210,h=130,sk=105,fuss=55,nk=.62,boden=1); d('helm',69,sk=95,nk=.4,fuss=34,yaw=-.8); d('funke',70,sk=100,fuss=14); d('farbrolle',71,w=190,sk=100,c3=PI); d('wahlurne',72,sk=100,nk=.4,fuss=34,h=180)
d('baum',73,w=250,h=270,sk=105,fuss=70,nk=.62,boden=1); d('bank',74,w=210,h=140,sk=110,fuss=54,nk=.62,boden=1); d('rettung',75,w=300,h=310,sk=110,fuss=86,nk=.62,boden=1,yaw=-.38,c1=R); d('inselchen',76,w=250,h=190,sk=95,fuss=46,nk=.4); d('kreuzx',77,w=190,h=130,sk=110,fuss=56,nk=.62,boden=1); d('drachen',78,w=170,h=280,sk=115,fuss=115); d('blase',79,sk=125); d('krake',80,w=220,h=170,sk=105,fuss=50,nk=.45,yaw=0)
for i in range(2): d(f'mischer{i}',81,sk=105,nk=.5,fuss=40,t=i*1.5,boden=1,w=170)
# Natur aus welt.frag-Objekten
for i in range(8): J.append(dict(aus=f'd/palme{i}.png',obj=6,w=400,h=330,fuss=100,sk=100,t=i*math.pi/4,boden=1))
for i in range(8): J.append(dict(aus=f'd/brunnen{i}.png',obj=7,w=600,h=480,fuss=140,sk=140,t=i*.32,boden=1))
J.append(dict(aus='d/busch.png',obj=8,w=150,h=120,fuss=48,sk=110,boden=1)); J.append(dict(aus='d/laterne.png',obj=9,w=150,h=210,fuss=40,sk=100,boden=1)); J.append(dict(aus='d/turm.png',obj=11,w=460,h=500,fuss=110,sk=115,boden=1,c1=R,P=[0]*27))
for n,c in(('rot',R),('blau',B),('gelb',Y),('rosa',PI)): J.append(dict(aus=f'd/schirm_{n}.png',obj=12,w=360,h=260,fuss=95,sk=100,boden=1,c1=c))
J.append(dict(aus='d/steg.png',obj=19,w=420,h=420,fuss=210,sk=115,yaw=-.75,c1=[.9,.32,.35],boden=1))
for a,y in(('b1',-.75),('b2',.8)): J.append(dict(aus=f'd/bruecke_{a}.png',obj=20,w=460,h=260,fuss=100,sk=90,yaw=y,boden=1))
# Leute: 6 Hemden × 2 Richtungen × 4 Schritte
HE=[(Y,[.18,.28,.55]),(PI,W),(T,[.35,.25,.18]),(R,[.2,.3,.6]),(B,[.85,.8,.7]),(V,[.2,.2,.25])]
for k,(a,b) in enumerate(HE):
  for r,y in enumerate((-1.15,1.15)):
    for i in range(4): J.append(dict(aus=f'd/p{k}{r}{i}.png',obj=10,w=110,h=130,fuss=32,sk=78,yaw=y,t=i*math.pi/2,c1=a,c2=b,boden=1))
json.dump(J,open('dinge.json','w')); print(len(J))
