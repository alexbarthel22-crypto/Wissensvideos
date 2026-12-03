#!/usr/bin/env python3
"""Erzeugt scenes/s01.html (Kommentar-Karten, Gebaut-Stempel, Folgen-Knopf, Schluss) aus timings.json + bau.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
BAU=json.loads((P/'werkzeug/bau.json').read_text())
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
# (Zeile, Bau-Schlüssel, Name, Farbe, Kommentar, Likes, Ort)
K=[('L3','Porto Pizza','pizzaliebe.07','#e8433c','Bitte baut eine Pizzeria!! 🍕',812,'Haupt-Insel'),
('L4','Boba Beach','bubbletea.queen','#d4469c','Ich brauch Bubble Tea am Strand 🧋',655,'Haupt-Insel'),
('L5','Kiosk Kunterbunt','lina.sweets','#2fb3a0','Ein Kiosk mit Süßigkeiten wär so süß 🍭',431,'Haupt-Insel'),
('L6','Meerkauf','einkaufs.lotte','#1f6fd6','Wo kauft man hier eigentlich ein? 🛒',509,'Haupt-Insel'),
('L7','Kokos-Bad','poolgirl.ava','#1fb3c8','Freibad mit Rutsche pls 🏊‍♀️',977,'Kokos-Küste'),
('L8','Coco Bay','beachvibes.nora','#ff8a3c','Die Kokos-Küste braucht ne Beach Bar 🍹',588,'Kokos-Küste'),
('L9','KOK(O)S','nachteule.finn','#7b3fe0','Wann kommt endlich ein Club?? 🪩',1204,'Kokos-Küste'),
('L10','Game Lagoon','gamer.jonas','#00b8d0','Ein Gaming-Laden wär mega 🎮',733,'Kokos-Küste'),
('L11','Coast & Cotton','shopping.mia','#7b3fe0','Ich will hier shoppen gehen 👗',466,'Kokos-Küste'),
('L12','JOB:Dönerbude','doenerfan.leni','#e8433c','Kann ich in der Dönerbude arbeiten? 🥙',392,'Haupt-Insel'),
('L13','JOB:Bäckerei','brezel.mara','#c98a4a','Ich will Brötchen backen 🥐',287,'Haupt-Insel'),
('L14','JOB:Tierheim Pfotenkuss','tierlieb.sophie','#2fb3a0','Darf ich im Tierheim helfen? 🐶',641,'Haupt-Insel')]
ev=[]
for i,(lid,key,nm,col,txt,lk,ort) in enumerate(K):
    t0=BAU[key]-(0.75 if not key.startswith('JOB') else 0.55)
    nxt=(BAU[K[i+1][1]]-(0.75 if not K[i+1][1].startswith('JOB') else 0.55)) if i+1<len(K) else en('L14')+.25
    done=BAU[key]+(1.6 if not key.startswith('JOB') else 0.7)
    ev.append(dict(a=round(t0,3),b=round(nxt-.08,3),d=round(min(done,nxt-1.0),3),nm=nm,col=col,txt=txt,lk=lk,ort=ort,job=key.startswith('JOB')))
folg=[w['start'] for w in L['L15']['words'] if w['display'].lower().startswith('folg')][0]
D=dict(ev=ev,hook_end=round(st('L2')+.05,3),reg=[round(st('L2'),3),round(en('L2')+.1,3)],folg=round(folg,3),hutte=round(st('L16'),3),end=round(st('L17')-.1,3))
html=r'''<template>
  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
@font-face { font-family: "Anton"; src: url("assets/fonts/Anton.woff2") format("woff2"); }
    .hk { position:absolute; left:60px; right:60px; top:300px; text-align:center; font:400 118px/1.02 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); }
    .hk .y { color:#ffe14a; }
    .rg { position:absolute; left:60px; right:60px; top:300px; text-align:center; opacity:0; }
    .rg b { display:block; font:400 150px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); }
    .rg .ch { display:inline-block; margin:18px 8px 0; padding:10px 26px; border-radius:40px; background:rgba(255,255,255,.92); font:800 36px Inter,sans-serif; color:#2a1b12; box-shadow:0 6px 18px rgba(0,0,0,.2); }
    .cm { position:absolute; left:70px; width:800px; top:290px; opacity:0; }
    .cm .card { position:relative; background:#fff; border-radius:34px; padding:26px 116px 24px 132px; box-shadow:0 14px 40px rgba(0,0,0,.28); min-height:120px; }
    .cm .av { position:absolute; left:26px; top:26px; width:84px; height:84px; border-radius:50%; color:#fff; font:400 50px/84px "Lilita One",sans-serif; text-align:center; }
    .cm .nm { font:700 30px Inter,sans-serif; color:#8a8a8a; }
    .cm .tx { font:600 42px/1.2 Inter,sans-serif; color:#161616; margin-top:6px; }
    .cm .mt { font:600 26px Inter,sans-serif; color:#a0a0a0; margin-top:10px; }
    .cm .hz { position:absolute; right:30px; top:34px; text-align:center; font:700 24px Inter,sans-serif; color:#a0a0a0; }
    .cm .hz i { display:block; font-style:normal; font-size:42px; color:#ff2d55; line-height:1; }
    .cm .ort { display:inline-block; margin-top:16px; padding:8px 22px; border-radius:30px; background:rgba(20,30,60,.6); color:#fff; font:700 30px Inter,sans-serif; }
    .cm .st { position:absolute; right:-24px; bottom:-34px; padding:12px 28px; border-radius:18px; background:#22b35a; color:#fff; font:400 52px "Lilita One",sans-serif; transform:rotate(-8deg); box-shadow:0 8px 20px rgba(0,0,0,.3); opacity:0; border:5px solid #fff; }
    .fb { position:absolute; left:290px; width:500px; top:360px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .fb2 { position:absolute; left:240px; width:600px; top:360px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .tap { position:absolute; left:620px; top:440px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }
    .en { position:absolute; left:60px; right:60px; top:290px; text-align:center; font:400 104px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .en .y { color:#ffe14a; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-hk" class="hk">AUF DIESEN INSELN<br>WIRD GEBAUT,<br><span class="y">WAS IHR SAGT</span></div>
      <div id="s01-rg" class="rg"><b>MUSCHEL-TAL</b><span class="ch">🏝️ Haupt-Insel</span><span class="ch">🥥 Kokos-Küste</span><br><span class="ch">🏠 über 800 Bewohner</span></div>
__CARDS__
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ EINGEZOGEN 🏠</div><div id="s01-tap" class="tap"></div>
      <div id="s01-en" class="en">KOMMENTIERT:<br><span class="y">WAS BAUEN WIR<br>ALS NÄCHSTES?</span> 💬</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      tl.set("#s01-hk", { opacity: 1, scale: 1 }, 0);
      tl.fromTo("#s01-hk", { scale: 1 }, { scale: 1.05, duration: D.hook_end, ease: "sine.inOut" }, 0);
      tl.to("#s01-hk", { opacity: 0, y: -40, duration: .2, ease: "power2.in" }, D.hook_end - .2);
      tl.fromTo("#s01-rg", { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }, D.reg[0]);
      tl.fromTo("#s01-rg .ch", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, stagger: .25, ease: "back.out(2)" }, D.reg[0] + .5);
      tl.to("#s01-rg", { opacity: 0, y: -30, duration: .2 }, D.reg[1] - .2);
      D.ev.forEach((e, i) => {
        const s = "#s01-c" + i;
        tl.fromTo(s, { opacity: 0, y: 60, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: .32, ease: "back.out(1.8)" }, e.a);
        tl.fromTo(s + " .hz i", { scale: 1 }, { scale: 1.35, duration: .18, yoyo: true, repeat: 1, ease: "power2.out" }, e.a + .5);
        tl.fromTo(s + " .st", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, e.d);
        tl.to(s, { opacity: 0, y: -40, duration: .18, ease: "power2.in" }, e.b - .18);
      });
      tl.fromTo("#s01-fb", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg - .2);
      tl.fromTo("#s01-tap", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.folg + .45);
      tl.to("#s01-tap", { opacity: 0, duration: .2 }, D.folg + .7);
      tl.to("#s01-fb", { scale: .9, duration: .1, yoyo: true, repeat: 1 }, D.folg + .5);
      tl.to("#s01-fb", { opacity: 0, duration: .12 }, D.folg + .75);
      tl.fromTo("#s01-fb2", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg + .75);
      tl.to("#s01-fb2", { opacity: 0, y: -30, duration: .2 }, D.hutte - .1);
      tl.fromTo("#s01-en", { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }, D.end);
      tl.fromTo("#s01-en", { scale: 1 }, { scale: 1.05, duration: .5, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.end + .4);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
'''
cards=[]
for i,e in enumerate(ev):
    cards.append(f'''      <div id="s01-c{i}" class="cm"><div class="card"><div class="av" style="background:{e['col']}">{e['nm'][0].upper()}</div><div class="nm">{e['nm']}</div><div class="tx">{e['txt']}</div><div class="mt">vor 2 Std. · Antworten</div><div class="hz"><i>♥</i>{e['lk']}</div><div class="st">{'✓ JOB FÜR DICH' if e['job'] else '✓ GEBAUT'}</div></div><span class="ort">📍 {e['ort']}</span></div>''')
html=html.replace('__CARDS__','\n'.join(cards)).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene:',len(ev),'Kommentare')
