import json
exec(open('liste.py').read().split("TYP=[")[0])
def rg(h): return rgb(h)
# id: Wand, Dach, Aufsatz, Aufsatzfarbe, Plan
S={
'rathaus':('#fff3e0','#e8743c',21,'#e8433c',dict(w=1.0,d=.62,n=2,hs=.72,dk=2,nf=5,tn=0,vo=2,ba=3,y0=.26,ex=64,ts=.42)),
'schule':('#ffe08a','#d8382f',23,'#3fa0e8',dict(w=1.05,d=.6,n=2,hs=.68,dk=1,nf=5,vo=3,ex=36,ts=.36)),
'krankenhaus':('#ffffff','#7fe0c8',20,'#e8433c',dict(w=1.0,d=.62,n=3,hs=.58,dk=8,nf=5,vo=2,ex=4,ts=.55)),
'feuerwache':('#e8604c','#c8382f',25,'#ffd23f',dict(w=.95,d=.62,n=2,hs=.68,dk=13,nf=3,tn=1,tr=.27,th=2.1,tk=5,tf=1,vo=1,ex=16,ts=.0)),
'polizei':('#bcd8f5','#2f6fb3',3,'#ffd23f',dict(w=.98,d=.6,n=2,hs=.68,dk=2,nf=5,vo=2,ex=80,ts=.44)),
'supermarkt':('#d8f5cc','#57b85a',17,'#ff5a4a',dict(w=1.12,d=.66,n=1,hs=.95,dk=8,nf=5,fx=.16,fy=.26,vo=1,ex=20,ts=.52,wm=7)),
'kino':('#7a56b8','#e8467c',3,'#ffd23f',dict(w=1.0,d=.66,n=2,hs=.72,dk=11,nf=3,vo=1,ex=256,ts=.44,gold=1)),
'bibliothek':('#ead2a8','#8a5a2b',23,'#c8382f',dict(w=1.0,d=.62,n=2,hs=.7,dk=2,nf=5,vo=2,ba=3,y0=.26,ex=4,ts=.5,wm=2)),
'post':('#ffe37a','#f2b820',29,'#e8433c',dict(w=.92,d=.6,n=1,hs=.95,dk=1,nf=3,vo=1,ex=20,ts=.46)),
'cafe':('#ffc8dc','#d9a63a',24,'#e8467c',dict(w=.9,d=.6,n=1,hs=1.0,dk=3,nf=3,vo=1,ex=276,ts=.4)),
'eisdiele':('#c8efff','#ff8fb8',25,'#ff8fb8',dict(w=.82,d=.6,n=1,hs=.9,dk=9,nf=3,fy=.2,vo=1,ex=24,ts=.5)),
'museum':('#f3ead8','#d8c7a0',28,'#ffd23f',dict(w=1.1,d=.7,n=2,hs=.72,dk=4,nf=5,vo=2,ba=3,y0=.36,ex=64,ts=.32,wm=6,gold=1)),
'sporthalle':('#c8f0dc','#3fa0e8',22,'#ff8a2a',dict(w=1.1,d=.68,n=1,hs=1.0,dk=11,nf=5,fy=.22,vo=1,ex=4,ts=.38)),
'markthalle':('#ffe6a0','#ff8a2a',8,'#ffd23f',dict(w=1.1,d=.66,n=1,hs=1.0,dk=1,nf=5,fy=.2,vo=1,ex=276,ts=.36,rm=1)),
'hotel':('#fff4dc','#2fb3a0',3,'#ffd23f',dict(w=.92,d=.6,n=4,hs=.56,dk=8,nf=5,vo=2,bal=2,ex=514,ts=.46,gold=1)),
'apotheke':('#dcf7e4','#2fb3a0',20,'#3f9b45',dict(w=.86,d=.58,n=2,hs=.66,dk=2,nf=3,vo=1,ex=20,ts=.46)),
'aquarium':('#a8e2f5','#2f8fe0',27,'#ff8a2a',dict(w=.88,d=.88,ru=1,n=1,hs=1.05,dk=4,nf=5,fy=.26,vo=2,ex=4,ts=.46,rm=2)),
'theater':('#ffd6d6','#e8467c',13,'#e8433c',dict(w=1.05,d=.68,n=2,hs=.74,dk=4,nf=3,vo=2,ba=3,y0=.3,tn=2,tr=.26,th=1.9,tk=4,ex=64,ts=.32,gold=1)),
'schwimmbad':('#d4f4fb','#3fa0e8',12,'#36a7f0',dict(w=.98,d=.55,n=1,hs=.92,dk=10,nf=5,fy=.24,ex=2,ts=.46)),
'kindergarten':('#fff0a8','#57b85a',18,'#ff8a2a',dict(w=.95,d=.6,n=1,hs=.92,dk=1,nf=3,aw=.34,ah=.72,ad=5,ex=36,ts=.42)),
'restaurant':('#ffe2c4','#d9a63a',10,'#e8433c',dict(w=.95,d=.62,n=1,hs=1.02,dk=3,nf=3,vo=3,ba=2,y0=.3,ex=272,ts=.36)),
'friseur':('#e8d0f5','#b58ad0',11,'#ff5f8f',dict(w=.8,d=.58,n=2,hs=.66,dk=11,nf=3,vo=1,ex=20,ts=.34)),
'bank':('#f0e4c8','#c99a2e',28,'#ffd23f',dict(w=1.02,d=.68,n=2,hs=.7,dk=8,nf=5,vo=2,ba=3,y0=.36,ex=64,ts=.6,wm=2,gold=1)),
'bahnhof':('#ffe6c4','#a5552b',21,'#e8433c',dict(w=1.15,d=.62,n=1,hs=.95,dk=1,nf=5,fy=.2,vo=2,tn=1,tr=.27,th=1.9,tk=5,ex=64,ts=.4)),
}
J=[];F={}
for k,(wa,da,top,c3,plan) in S.items():
  wm=plan.pop('wm',0); rm=plan.pop('rm',0); plan['ts']/=1.35
  j=haus(0,(k,da,c3,top if plan['ts'] else 0,wm,rm),**plan); SK=125
  b=round(j['br']*2*SK)+40; fuss=round(j['tief']*.581*SK)+22; h=round(fuss+j['oben']*.814*SK+30)+40
  j.update(aus=f's/{k}.png',w=(b+7)//8*8,h=(h+7)//8*8,fuss=fuss,sk=SK,c1=rgb(da),c2=[.95,.95,.96],c3=rgb(c3),maske=1); J.append(j); F[k]=wa
json.dump(J,open('stadt.json','w')); json.dump(F,open('stadtfarbe.json','w')); print(len(J))
