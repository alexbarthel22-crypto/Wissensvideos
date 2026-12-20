#!/usr/bin/env python3
"""Tutorial-Highlight (19.12.): erzeugt folien/NN.html aus bilder/*.png; Render mit render.cjs"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent;R=json.loads((P/'bilder/rects.json').read_text())
CSS='''@font-face{font-family:L;src:url(../LilitaOne-Regular.woff2)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:L,sans-serif;background:#eafaf7}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 520px at 50% 88%,rgba(255,236,150,.95) 0,rgba(255,196,120,.55) 45%,rgba(255,196,120,0) 75%),linear-gradient(180deg,#ffd1e1 0,#ffdcc8 28%,#ffecc9 52%,#fff4d8 72%,#ffd9a8 86%,#9fe3dc 100%)}
.bg::after{content:"";position:absolute;left:50%;top:1640px;width:420px;height:420px;margin-left:-210px;border-radius:50%;background:radial-gradient(circle,#fff6c2 0,#ffd36b 55%,rgba(255,180,80,0) 72%);opacity:.9}
.leaf{position:absolute;font-size:520px;line-height:1;opacity:.14;filter:sepia(.5) hue-rotate(-20deg)}
.bd{position:absolute;left:0;right:0;top:150px;text-align:center}
.bd span{display:inline-block;padding:10px 36px 16px;border-radius:999px;background:#0e7490;color:#fff;font-size:46px;letter-spacing:.06em;font-size:50px}
.t{position:absolute;left:60px;right:60px;top:245px;text-align:center;font-size:96px;line-height:1.05;color:#123a5c}
.t em{font-style:normal;color:#ff4f7b}
.s{position:absolute;left:44px;right:44px;text-align:center;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-weight:800;font-size:50px;line-height:1.22;color:#2b5674}
.s b{color:#ff4f7b}
.ph{position:absolute;left:50%;transform:translateX(-50%);border-radius:44px;overflow:hidden;border:10px solid #123a5c;box-shadow:0 26px 60px rgba(18,58,92,.3);background:#fff}
.ph img{position:absolute;display:block}
.ring{position:absolute;border:9px solid #ff3b5c;border-radius:26px;box-shadow:0 0 0 6px rgba(255,255,255,.85),0 0 40px 10px rgba(255,59,92,.6)}
.fi{position:absolute;font-size:130px;line-height:1;filter:drop-shadow(0 8px 0 rgba(0,0,0,.25))}
.ch{position:absolute;left:60px;right:60px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px}
.ch span{padding:12px 28px 18px;border-radius:999px;background:#fff;color:#123a5c;font-size:50px;white-space:nowrap;box-shadow:0 8px 22px rgba(18,58,92,.14)}
.nx{position:absolute;left:0;right:0;text-align:center}
.nx span{display:inline-block;padding:16px 50px 24px;border-radius:999px;background:linear-gradient(135deg,#ff4f7b,#ff9f1c);color:#fff;font-size:62px;white-space:nowrap;box-shadow:0 14px 34px rgba(255,79,123,.4)}
.pn{position:absolute;left:50px;top:150px;width:140px;height:78px;border-radius:999px;background:#123a5c;color:#fff;font-size:44px;line-height:1;display:flex;align-items:center;justify-content:center;padding-bottom:6px;box-shadow:0 0 0 6px #fff,0 10px 24px rgba(0,0,0,.25)}
.hero .bg{background:radial-gradient(circle at 50% 42%,#ffe27a 0,#ffb13b 22%,#e8467c 55%,#3a1150 100%)}
.hero .leaf{filter:brightness(0);opacity:.18}
.ray{position:absolute;left:-460px;top:-160px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.16) 0 7deg,rgba(255,255,255,0) 7deg 18deg)}
.hero .bd span{background:#ffd43b;color:#3a1150;font-size:50px;box-shadow:0 10px 26px rgba(0,0,0,.3)}
.hero .t{color:#fff;font-size:100px;text-shadow:0 8px 0 rgba(58,17,80,.45)}
.hero .t em{color:#ffe14a}
.hero .s{color:#fff;text-shadow:0 3px 8px rgba(58,17,80,.6)}
.hero .s b{color:#ffe14a}
.hero .ph{border-color:#ffd43b;box-shadow:0 0 0 8px rgba(255,255,255,.5),0 0 90px 20px rgba(255,212,59,.7)}
.hero .pn{background:#ffd43b;color:#3a1150}
.cw{position:absolute;left:0;top:80px;width:1080px;height:1920px}
.ft{position:absolute;left:0;right:0;top:1600px;text-align:center;font-size:44px;color:rgba(18,58,92,.55);letter-spacing:.03em}
.hero .ft{color:rgba(255,255,255,.85)}
.hand{position:absolute;font-size:230px;line-height:1;transform-origin:96px 12px;transform:rotate(-24deg);filter:drop-shadow(0 12px 10px rgba(0,0,0,.3));z-index:5}
.tap{position:absolute;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;border:8px solid #fff;background:rgba(255,79,123,.35);box-shadow:0 0 0 8px rgba(255,79,123,.5),0 0 30px 8px rgba(255,255,255,.7);z-index:4}
.cl{position:absolute;left:70px;right:70px;display:flex;flex-direction:column;gap:22px}
.cc{display:flex;align-items:center;gap:26px;background:rgba(255,255,255,.88);border-radius:34px;padding:22px 30px;box-shadow:0 10px 26px rgba(18,58,92,.14)}
.cc i{font-style:normal;font-size:84px;line-height:1;width:100px;text-align:center}
.cc b{display:block;font-size:52px;color:#123a5c;line-height:1.05}
.cc span{display:block;font-family:system-ui,sans-serif;font-weight:800;font-size:36px;line-height:1.2;color:#2b5674;margin-top:6px}
.wt{position:absolute;right:48px;top:1572px;display:flex;align-items:center;gap:10px;padding:10px 18px 12px 30px;border-radius:999px;background:#123a5c;color:#fff;font-size:42px;box-shadow:0 0 0 5px rgba(255,255,255,.8),0 10px 24px rgba(0,0,0,.25)}
.wt i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:50%;background:#ff4f7b;font-size:40px}
.hero .wt{background:#ffd43b;color:#3a1150}
.big{position:absolute;left:0;right:0;text-align:center;font-size:170px;line-height:1}
'''
LEAF='<div class="bg"></div><div class="leaf" style="left:-230px;top:-120px;transform:rotate(130deg)">🌿</div><div class="leaf" style="right:-240px;top:-60px;transform:scaleX(-1) rotate(130deg)">🌴</div><div class="leaf" style="left:-270px;bottom:-240px;transform:rotate(20deg)">🌴</div><div class="leaf" style="right:-260px;bottom:-260px;transform:scaleX(-1) rotate(20deg)">🌴</div>'
def phone(img,crop,top,maxw,maxh,rings=(),fingers=(),hands=()):
    maxh=min(maxh,1470-top-20)
    x0,y0,x1,y1=crop;cw,ch=x1-x0,y1-y0;k=min(maxw/cw,maxh/ch);W,H=round(cw*k),round(ch*k)
    o=f'<div class="ph" style="top:{top}px;width:{W+20}px;height:{H+20}px"><img src="../bilder/{img}" style="left:{-x0*k:.1f}px;top:{-y0*k:.1f}px;width:{1170*k:.1f}px">'
    for r in rings:
        x,y,w,h=R[r] if isinstance(r,str) else r;pd=14
        o+=f'<div class="ring" style="left:{(x-x0)*k-pd:.0f}px;top:{(y-y0)*k-pd:.0f}px;width:{w*k+2*pd:.0f}px;height:{h*k+2*pd:.0f}px"></div>'
    for fx,fy in fingers:o+=f'<div class="fi" style="left:{(fx-x0)*k:.0f}px;top:{(fy-y0)*k:.0f}px">👆</div>'
    o+='</div>';L=540-(W+20)/2
    for fx,fy in hands:
        X=L+10+(fx-x0)*k;Y=top+10+(fy-y0)*k
        o+=f'<div class="tap" style="left:{X:.0f}px;top:{Y:.0f}px"></div><div class="hand" style="left:{X-96:.0f}px;top:{Y-12:.0f}px">👆</div>'
    return o
def slide(n,badge,title,sub,body,subtop=None,cls=''):
    st=subtop or (430 if '<br>' not in title else 520)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{'<div class=bg></div><div class=ray></div>'+LEAF[len('<div class="bg"></div>'):] if cls else LEAF}<div class="cw"><div class="bd"><span>{badge}</span></div><div class="t">{title}</div><div class="s" style="top:{st}px">{sub}</div>{body}<div class="pn">{n+1}/10</div></div><div class="ft">🌐 muscheltal.de</div>{'<div class="wt">Weiter <i>👉</i></div>' if n<9 else ''}</body></html>'
F=[]
F.append(slide(0,'🏆 TIKTOK-SENSATION','Das gab es auf<br>TikTok noch <em>NIE!</em>','Über <b>1.000 Follower</b> bauen zusammen<br>eine eigene Welt. Und <b>DU</b> bist Teil<br>von etwas <b>ganz Großem!</b> 🌍',
  phone('karte.png',(0,0,1170,1980),740,760,700)+'<div class="nx" style="top:1380px"><span>⚡ Tutorial starten 👉</span></div>',520,'hero'))
SL=[('Folge <em>@muscheltal</em>','Nur so bekommst du eine Hütte<br>mit <b>deinem Namen</b> 🏠<br>Mit Likes & Kommentaren<br>gestaltet ihr die Insel <b>selbst!</b> 💬',phone('folgen.png',(0,0,1170,1250),700,920,1000,['stepf',[784,605,338,442]])),
 ('Gib deinen<br><em>TikTok-Namen</em> ein','Öffne <b>muscheltal.de</b> und tippe<br>deinen Namen an',phone('name.png',(0,520,1170,1990),670,920,1020,['name'])),
 ('Wähle deine <em>PIN</em> 🔑','Damit <b>nur du</b> in dein Konto kommst.<br>Haken setzen, 4 Ziffern ausdenken.<br><b>Niemandem verraten!</b>',phone('pin.png',(0,330,1170,2200),650,920,1060,['chk','pin'])),
 ('Tippe auf<br><em>„Insel erkunden“</em>','Jetzt läufst du selbst herum 🚶',phone('karte.png',(0,0,1170,2000),640,920,1060,['walkbtn'])),
 ('So <em>läufst</em> du','Finger auf die Karte <b>halten</b> –<br>deine Figur läuft dorthin.<br>Zoomen mit 2 Fingern 🤏',phone('laufen.png',(0,450,1170,2450),640,920,1080,['hint'],(),[(1000,1330)]),
  ),
 ('Die wichtigsten <em>Knöpfe</em>','Beim ersten Mal erklärt dir<br>das Spiel alles selbst 👇',phone('knoepfe.png',(0,450,1170,2450),640,920,1080)),
 ('Finde deine <em>Hütte</em> 🏡','Oben deinen Namen suchen.<br>Neu? Hütte wird <b>über Nacht</b> gebaut!',phone('huette.png',(0,0,1170,1950),640,920,1060,['q'])),
 ('Das Ziel: <em>Gemeinsam!</em>','Zusammen entdecken, sammeln<br>und Muschel-Tal <b>gestalten</b> 🤝',
  '<div class="cl" style="top:660px"><div class="cc"><i>🎉</i><div><b>Gemeinsame Events</b><span>Alle schaffen es zusammen –<br>Geschenk für alle!</span></div></div><div class="cc"><i>💬</i><div><b>Ihr bestimmt mit</b><span>Likes, Kommentare & Abstimmungen<br>bauen die Inseln</span></div></div><div class="cc"><i>💼</i><div><b>Jobs im Team</b><span>Kiosk, Strandbar, Hotel & mehr</span></div></div><div class="cc"><i>🏆</i><div><b>Ranglisten & Erfolge</b><span>Sammle Fische, Sticker<br>und über 50 Erfolge</span></div></div></div>')]
for i,(t,s,b) in enumerate(SL,1):
    F.append(slide(i,f'SCHRITT {i}',t,s,b,430 if '<br>' not in t else 520))
F.append(slide(9,'🎉 FERTIG!','Wir sehen uns<br>auf den <em>Inseln</em>!','',
  '<div class="big" style="top:590px;font-size:130px">🏝️🏝️🏝️</div><div class="s" style="top:780px">Ihr entscheidet, wie die Inseln<br>wachsen: <b>Likes, Kommentare<br>& Abstimmungen</b> 💬</div><div class="s" style="top:1010px">Und nach und nach werden<br><b>neue Inseln</b> erschlossen 🔓</div><div class="nx" style="top:1180px"><span>Viel Spaß beim Spielen! 🐚</span></div><div class="ch" style="top:1320px"><span>➕ @muscheltal</span></div>'))
import glob,os
for f in glob.glob(str(P/'folien/*')):os.remove(f)
for i,h in enumerate(F):(P/f'folien/{i+1:02d}.html').write_text(h)
print(len(F))
