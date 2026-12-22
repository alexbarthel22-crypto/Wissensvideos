# 500 Gebäudestufen: Haustyp × Stil. Schreibt stufen.json (Render-Aufträge) und namen.json
import json,random,math
def rgb(h): return [round((int(h[i:i+2],16)/255)**1.35,3) for i in (1,3,5)]
#        Name        Dach       Akzent    Aufsatz Wand Dachmuster gold
STIL=[('Bambus','#b9c46a','#5fae4a',0,3,0),('Kokos','#a4693c','#f3e3c8',17,1,0),('Muschel','#f28fa8','#ffb8c8',1,4,2),('Korallen','#ff6f59','#ff5f6b',19,0,0),('Palmen','#3fae5a','#ffd23f',15,1,0),
('Wellen','#2f8fe0','#36b7f0',12,7,2),('Hibiskus','#e23d6d','#ff4f86',10,0,0),('Mango','#ffa62b','#ffb02e',17,1,3),('Ananas','#f2c230','#ffd23f',8,5,0),('Flamingo','#ff7eb6','#ff6fae',7,7,1),
('Delfin','#3b7fc4','#4f9fe0',6,1,2),('Sonnen','#ffc400','#ff9d1e',5,0,1),('Mond','#5a5fc0','#c8d0ff',4,2,2),('Sternen','#6a45b8','#ffd23f',3,5,3),('Anker','#c8382f','#d83a34',16,7,0),
('Herz','#ff5277','#ff3f68',11,4,1),('Perlen','#8fdccf','#ffffff',2,6,3),('Regenbogen','#ff7a3c','#6ad0ff',18,0,1),('Kristall','#37c5d8','#7fe8ff',9,6,3),('Diamant','#8a4fe0','#bfe6ff',14,6,2)]
G='#';
# Typ: Name, Anzahl, Bauplan-Funktion
def P(**k):
  o=dict(w=.7,d=.55,hs=.72,n=1,sb=0,y0=.10,ba=1,dk=1,ru=0,pag=0,nf=3,fx=.12,fy=.16,bal=0,vo=0,aw=0,ah=0,ad=8,tn=0,tr=.26,th=1.6,tk=5,th2=1.35,tf=0,ex=0,fl=.5,wm=0,top=0,ts=.3,tx=0,ty=0,tz=0,rm=0,gold=0); o.update(k); return o
H={1:lambda w,d:w*.90,2:lambda w,d:min(w,d)*1.0,3:lambda w,d:min(w,d)*1.33,4:lambda w,d:min(w,d)*1.05,5:lambda w,d:min(w,d)*1.95,6:lambda w,d:min(w,d)*1.9,7:lambda w,d:min(w,d)*1.18,8:lambda w,d:.10,9:lambda w,d:.36,10:lambda w,d:.14,11:lambda w,d:w*.74,12:lambda w,d:.9,13:lambda w,d:.05}
def haus(i,st,**k):
  p=P(wm=st[4],rm=st[5],top=st[3],**k); p['ts']*=1.35; p['hs']+=.16 if p['dk']==3 and p['n']==1 else 0; wt=p['w']-p['sb']*(p['n']-1); dt=p['d']-p['sb']*(p['n']-1); y=p['y0']+p['hs']*p['n']
  h=H[p['dk']](wt,dt)
  if p['ru'] and p['dk'] in(1,2,3,5): h=wt*({5:2.1,3:1.35}.get(p['dk'],1.1))-.08
  p['ty']=y+h-.03
  if not p['ts_']if 'ts_' in p else False: pass
  v=[p[x] for x in 'w d hs n sb y0 ba dk ru pag nf fx fy bal vo aw ah ad tn tr th tk th2 tf ex fl wm top ts tx ty tz rm gold'.split()]
  oben=max(y+h+p['ts']*1.55, p['th']*(p['th2'] if p['tn']>2 else 1)+p['tr']*2.4+.55 if p['tn'] else 0)
  br=max(p['w']+.55+(p['tr']*1.4 if p['tn'] else 0), p['w']+2*p['aw']+.25 if p['aw'] else 0, p['w']+.95 if p['ex']&512 else 0, p['w']*.35+1.25 if p['ex']&2 else 0)
  return dict(obj=30,P=v,oben=oben,br=br,tief=p['d']+ (1.35 if p['ex']&2 else .95))
def spez(obj,ts,tx,ty,tz,oben,br=1.45): return lambda i,st:dict(obj=obj,P=[0]*26+[st[4],st[3],ts*1.35,tx,ty,tz],oben=oben+(ts*2 if st[3] else 0),br=br,tief=1.3)
def f(*varianten):
  def g(i,st):
    v=dict(varianten[i%len(varianten)]); r=random.Random(i*97+len(varianten)); 
    if 'ex' in v and i%3==1: v['ex']^=16
    if 'ex' in v and i%4==2: v['ex']^=64
    return haus(i,st,**v)
  return g
TYP=[
('Zelt',8,spez(1,.24,0,1.18,.70,1.25)),
('Camp',8,spez(13,.24,0,1.60,0,1.7)),
('Hütte',20,f(dict(w=.62,d=.52,ba=2,y0=.28,dk=3,nf=2,ex=16,ts=.22),dict(w=.66,d=.5,dk=1,nf=2,ex=4,vo=1,ts=.22),dict(w=.60,d=.6,ru=1,dk=3,nf=3,ex=4,ts=.22),dict(w=.7,d=.5,ba=2,y0=.42,dk=9,nf=3,ex=8,ts=.22),dict(w=.62,d=.5,dk=11,nf=2,ex=20,ts=.22))),
('Fischerhütte',12,spez(14,.26,-.1,1.52,.5,1.6)),
('Baumhaus',16,spez(15,.26,-.05,2.36,0,2.45)),
('Surfhütte',12,spez(16,.24,.62,1.42,.35,1.75)),
('Pilzhaus',16,spez(17,.26,0,1.93,0,2.0)),
('Kokosnusshaus',12,spez(18,.24,0,1.68,.20,2.0)),
('Bungalow',20,f(dict(w=.88,d=.58,dk=2,nf=3,vo=3,ex=4,ts=.24),dict(w=.9,d=.55,dk=8,nf=5,vo=1,ex=20,ts=.26),dict(w=.86,d=.6,dk=3,nf=3,vo=2,ex=4,ts=.24),dict(w=.9,d=.58,dk=10,nf=3,vo=1,ex=12,ts=.25),dict(w=.7,d=.55,dk=1,aw=.3,ah=.7,ad=8,nf=2,ex=4,ts=.24))),
('Stelzenhaus',20,f(dict(w=.72,d=.55,ba=2,y0=.62,dk=1,nf=3,ex=8,ts=.24),dict(w=.7,d=.6,ba=2,y0=.7,dk=3,nf=3,ex=16,ts=.24),dict(w=.62,d=.55,ba=2,y0=.55,n=2,hs=.62,dk=2,bal=1,ex=0,ts=.24),dict(w=.7,d=.7,ru=1,ba=2,y0=.6,dk=5,nf=4,ex=0,ts=.22),dict(w=.8,d=.55,ba=2,y0=.62,dk=9,nf=4,ex=256,ts=.25))),
('Strandhaus',20,f(dict(w=.76,d=.6,n=2,hs=.66,dk=1,nf=3,vo=1,ex=36,ts=.26),dict(w=.8,d=.56,n=2,hs=.64,dk=2,nf=3,bal=1,ex=4,ts=.26),dict(w=.74,d=.58,n=2,hs=.66,dk=11,nf=3,vo=2,ex=8,ts=.26),dict(w=.78,d=.56,n=2,hs=.64,dk=8,nf=5,bal=1,ex=20,ts=.28),dict(w=.7,d=.6,n=2,hs=.66,dk=3,nf=3,bal=1,ex=260,ts=.26))),
('Rundhaus',16,f(dict(w=.8,d=.8,ru=1,n=1,hs=.8,dk=4,nf=4,vo=1,ex=4,ts=.26),dict(w=.74,d=.74,ru=1,n=2,hs=.62,dk=5,nf=4,ex=4,ts=.24),dict(w=.78,d=.78,ru=1,n=2,hs=.62,sb=.14,dk=4,nf=4,vo=2,ex=16,ts=.26),dict(w=.72,d=.72,ru=1,n=2,hs=.6,dk=7,nf=4,ex=4,ts=.26))),
('Turmhaus',16,f(dict(w=.56,d=.56,ru=1,n=4,hs=.58,dk=5,nf=3,ex=4,ts=.22),dict(w=.58,d=.55,n=3,hs=.64,dk=2,nf=3,bal=2,ex=4,ts=.26),dict(w=.6,d=.6,ru=1,n=3,hs=.62,sb=.07,dk=4,nf=3,bal=1,ex=20,ts=.26),dict(w=.55,d=.55,n=3,hs=.66,dk=6,nf=2,ex=4,ts=.22))),
('Ferienhaus',18,f(dict(w=.8,d=.6,n=2,hs=.66,dk=1,nf=3,aw=.36,ah=.7,ad=2,vo=3,ex=5,ts=.26),dict(w=.86,d=.6,n=2,hs=.64,dk=2,nf=5,vo=2,ex=6,ts=.28),dict(w=.78,d=.6,n=2,hs=.66,dk=10,nf=3,bal=1,ex=260,ts=.28))),
('Mühle',12,f(dict(w=.62,d=.62,ru=1,n=3,hs=.6,sb=.07,dk=5,nf=3,ex=132,fl=.4,ts=.22),dict(w=.62,d=.6,n=2,hs=.72,dk=1,nf=2,ex=133,fl=.2,ts=.24),dict(w=.66,d=.66,ru=1,n=2,hs=.72,sb=.1,dk=4,nf=3,ex=148,fl=.7,ts=.26))),
('Poolhaus',18,f(dict(w=.92,d=.55,n=1,hs=.82,dk=8,nf=5,fx=.14,fy=.24,ex=2,ts=.3),dict(w=.8,d=.55,n=2,hs=.66,sb=.14,dk=8,nf=5,bal=1,ex=6,ts=.3),dict(w=.84,d=.56,n=1,hs=.8,dk=10,nf=5,fy=.22,aw=.3,ah=.62,ex=18,ts=.3))),
('Villa',24,f(dict(w=.98,d=.62,n=2,hs=.72,dk=2,nf=5,vo=2,bal=1,ex=6,ts=.3),dict(w=.9,d=.62,n=2,hs=.72,dk=1,nf=5,aw=.38,ah=.8,ad=1,vo=2,ex=5,ts=.3),dict(w=.95,d=.62,n=2,hs=.72,sb=.12,dk=8,nf=5,bal=1,ex=86,ts=.34),dict(w=.86,d=.62,n=2,hs=.72,dk=4,nf=3,tn=1,tr=.27,th=1.95,tk=4,vo=2,ex=4,ts=.3))),
('Loft',14,f(dict(w=.8,d=.58,n=3,hs=.6,dk=8,nf=5,fx=.13,fy=.20,ex=16,ts=.32),dict(w=.82,d=.58,n=3,hs=.6,sb=.1,dk=9,nf=5,fx=.12,fy=.2,bal=2,ex=4,ts=.32))),
('Pagode',18,f(dict(w=.86,d=.66,n=3,hs=.62,sb=.14,pag=1,dk=2,nf=3,ex=64,ts=.26),dict(w=.9,d=.7,n=4,hs=.56,sb=.13,pag=1,dk=5,nf=3,ex=68,ts=.24),dict(w=.8,d=.8,n=3,hs=.6,sb=.12,pag=1,dk=6,nf=3,ba=3,y0=.3,ex=0,ts=.24))),
('Penthouse',14,f(dict(w=.78,d=.58,n=4,hs=.56,dk=8,nf=5,fx=.11,fy=.17,bal=2,ex=528,ts=.34),dict(w=.86,d=.62,n=4,hs=.55,sb=.10,dk=8,nf=5,fx=.11,fy=.17,bal=2,ex=2,ts=.34))),
('Residenz',22,f(dict(w=1.05,d=.66,n=2,hs=.76,dk=2,nf=5,tn=2,tr=.26,th=1.9,tk=5,vo=2,ex=68,ts=.32),dict(w=1.02,d=.66,n=3,hs=.62,sb=.1,dk=4,nf=5,vo=2,bal=1,ex=516,ts=.34),dict(w=1.05,d=.66,n=2,hs=.76,dk=11,nf=5,vo=2,ba=3,y0=.26,ex=64,ts=.34),dict(w=1.0,d=.66,n=2,hs=.76,dk=1,nf=5,aw=.36,ah=1.0,ad=4,vo=2,ex=6,ts=.32))),
('Luxusvilla',22,f(dict(w=1.1,d=.68,n=3,hs=.62,sb=.14,dk=8,nf=5,fy=.2,bal=2,ex=582,ts=.38,gold=1),dict(w=1.05,d=.66,n=2,hs=.76,dk=4,nf=5,tn=2,tr=.28,th=1.85,tk=4,vo=2,ex=70,ts=.34,gold=1),dict(w=1.05,d=.68,n=3,hs=.62,dk=2,nf=5,vo=2,bal=2,ba=3,y0=.28,ex=64,ts=.34,gold=1))),
('Burg',22,f(dict(w=.9,d=.66,n=2,hs=.72,dk=13,nf=3,tn=2,tr=.32,th=2.0,tk=13,tf=1,ex=64,ts=.36),dict(w=.86,d=.66,n=2,hs=.72,dk=13,nf=3,tn=4,tr=.30,th=1.8,tk=13,th2=1.5,tf=1,ba=4,y0=.3,ex=0,ts=.36),dict(w=.9,d=.66,n=2,hs=.72,dk=5,nf=3,tn=2,tr=.31,th=2.0,tk=5,tf=1,ex=64,ts=.28))),
('Festung',18,f(dict(w=1.02,d=.72,n=2,hs=.76,dk=13,nf=5,tn=4,tr=.34,th=2.0,tk=13,th2=1.45,tf=1,ba=4,y0=.34,ex=0,ts=.42),dict(w=1.0,d=.72,n=3,hs=.62,sb=.12,dk=13,nf=5,tn=4,tr=.32,th=1.7,tk=5,th2=1.7,tf=1,ba=3,y0=.3,ex=64,ts=.4))),
('Palast',26,f(dict(w=1.1,d=.72,n=2,hs=.82,dk=4,nf=5,tn=2,tr=.32,th=2.2,tk=5,vo=2,ba=3,y0=.28,ex=64,ts=.34,gold=1),dict(w=1.1,d=.72,n=2,hs=.82,dk=6,nf=5,tn=4,tr=.29,th=1.95,tk=6,th2=1.4,vo=2,ba=3,y0=.28,ex=64,ts=.26,gold=1),dict(w=1.1,d=.72,n=3,hs=.64,sb=.16,dk=4,nf=5,tn=2,tr=.32,th=2.3,tk=6,vo=2,ba=3,y0=.28,ex=576,ts=.34,gold=1),dict(w=1.08,d=.72,n=3,hs=.64,sb=.14,dk=12,nf=5,tn=2,tr=.30,th=2.1,tk=4,vo=2,ba=3,y0=.28,ex=0,ts=.4,gold=1))),
('Schloss',28,f(dict(w=1.05,d=.74,n=3,hs=.68,dk=5,nf=5,tn=4,tr=.32,th=2.3,tk=5,th2=1.35,tf=1,vo=2,ba=3,y0=.3,ex=64,ts=.26,gold=1),dict(w=1.08,d=.74,n=3,hs=.68,sb=.12,dk=2,nf=5,tn=4,tr=.33,th=2.1,tk=5,th2=1.6,tf=1,vo=2,ba=4,y0=.34,ex=0,ts=.36,gold=1),dict(w=1.08,d=.74,n=3,hs=.68,sb=.14,dk=6,nf=5,tn=4,tr=.31,th=2.2,tk=6,th2=1.35,vo=2,ba=3,y0=.3,ex=512,ts=.28,gold=1),dict(w=1.0,d=.74,n=4,hs=.58,sb=.1,dk=4,nf=5,tn=4,tr=.32,th=2.3,tk=4,th2=1.4,tf=1,vo=2,ba=3,y0=.3,ex=64,ts=.38,gold=1))),
('Traumschloss',30,f(dict(w=1.12,d=.78,n=4,hs=.62,sb=.12,dk=5,nf=5,tn=4,tr=.34,th=2.5,tk=5,th2=1.42,tf=1,vo=2,bal=2,ba=4,y0=.42,ex=0,ts=.34,gold=1),dict(w=1.14,d=.78,n=4,hs=.62,sb=.14,dk=6,nf=5,tn=4,tr=.33,th=2.4,tk=6,th2=1.45,vo=2,ba=3,y0=.36,ex=576,ts=.34,gold=1),dict(w=1.12,d=.78,n=5,hs=.54,sb=.12,dk=4,nf=5,tn=4,tr=.33,th=2.4,tk=5,th2=1.5,tf=1,vo=2,bal=2,ba=3,y0=.36,ex=64,ts=.46,gold=1))),
]
summe=sum(t[1] for t in TYP); REST=500-summe
TYP.append(('Wunderschloss',REST,f(dict(w=1.16,d=.8,n=5,hs=.56,sb=.14,dk=6,nf=5,tn=4,tr=.35,th=2.6,tk=6,th2=1.5,tf=0,vo=2,bal=2,ba=4,y0=.46,ex=512,ts=.42,gold=1),dict(w=1.16,d=.8,n=5,hs=.56,sb=.13,dk=5,nf=5,tn=4,tr=.36,th=2.7,tk=5,th2=1.5,tf=1,vo=2,bal=2,ba=3,y0=.42,ex=576,ts=.44,gold=1))))
SK=118; jobs=[];namen=[];i=0
for t,(name,anz,fu) in enumerate(TYP):
  for k in range(anz):
    st=STIL[(k+t*3)%20 if k<20 else (k*7+t)%20]
    if name=='Zelt' and k==0: st=('','#f08c1e','#ffb02e',0,0,0)
    j=fu(k,st); c1=rgb(st[1]); 
    if k>=20: c1=[c1[1],c1[2],c1[0]]
    b=round(j['br']*2*SK)+30; hoch=j['oben']; fuss=round(j['tief']*.581*SK)+22; h=round(fuss+hoch*.814*SK+.8*.581*SK*.35)+16
    j.update(aus=f'h/{i:03d}.png',w=(b+7)//8*8,h=(h+7)//8*8,fuss=fuss,sk=SK,c1=c1,c2=[.95,.95,.96],c3=rgb(st[2]),maske=1); jobs.append(j)
    pre=st[0]
    if k>=20: pre={'':'Pracht'}.get('', 'Pracht')+'-'+st[0]
    namen.append((pre+'-' if pre else '')+name); i+=1
assert len(jobs)==500 and len(set(namen))==500,(len(jobs),len(set(namen)),summe)
json.dump(jobs,open('stufen.json','w')); json.dump(namen,open('namen.json','w'),ensure_ascii=False)
print(summe,REST,namen[:12],max(j['w'] for j in jobs),max(j['h'] for j in jobs))
