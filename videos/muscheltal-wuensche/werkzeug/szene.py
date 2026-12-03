#!/usr/bin/env python3
"""Erzeugt scenes/s01.html (Kommentar-Karten, Gebaut-Stempel, Folgen-Knopf, Schluss) aus timings.json + bau.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
BAU={k:(v[-1] if isinstance(v,list) else v) for k,v in json.loads((P/'werkzeug/bau.json').read_text()).items()}
st=lambda i:L[i]['start'];en=lambda i:L[i]['end']
# (Zeile, Bau-Schlüssel, Name, Farbe, Kommentar, Likes, Ort)
K=[('L4','Porto Pizza','lena.mxr','#e8433c','Bitte baut eine Pizzeria!! 🍕',812,'Haupt-Insel'),
('L5','Boba Beach','mia.s0phie','#d4469c','Ich brauch Bubble Tea am Strand 🧋',655,'Haupt-Insel'),
('L6','Kiosk Kunterbunt','luisa.hlr','#2fb3a0','Ein Kiosk mit Süßigkeiten wär so süß 🍭',431,'Haupt-Insel'),
('L7','Meerkauf','carla.mnz06','#1f6fd6','Wo kauft man hier eigentlich ein? 🛒',509,'Haupt-Insel'),
('L8','Kokos-Bad','ava.mzr','#1fb3c8','Freibad mit Rutsche pls 🏊‍♀️',977,'Kokos-Küste'),
('L9','Coco Bay','emily.tsx','#ff8a3c','Die Kokos-Küste braucht ne Beach Bar 🍹',588,'Kokos-Küste'),
('L10','KOK(O)S','finn.2k10','#7b3fe0','Wann kommt endlich ein Club?? 🪩',1204,'Kokos-Küste'),
('L11','Game Lagoon','jonas_k08','#00b8d0','Ein Gaming-Laden wär mega 🎮',733,'Kokos-Küste'),
('L12','JOB:Dönerbude','leni_rmr','#e8433c','Kann ich in der Dönerbude arbeiten? 🥙',392,'Haupt-Insel'),
('L13','JOB:Bäckerei','mara.k_05','#c98a4a','Ich will Brötchen backen 🥐',287,'Haupt-Insel'),
('L14','JOB:Tierheim Pfotenkuss','soph1e.lng','#2fb3a0','Darf ich im Tierheim helfen? 🐶',641,'Haupt-Insel')]
# Hook-Montage: schnelle Schnitte, je ein Gebäude baut sich auf + Mini-Kommentar
HK=json.loads((P/'werkzeug/hook.json').read_text())
ev=[]
for i,(lid,key,nm,col,txt,lk,ort) in enumerate(K):
    t0=BAU[key]-(0.75 if not key.startswith('JOB') else 0.55)
    nxt=(BAU[K[i+1][1]]-(0.75 if not K[i+1][1].startswith('JOB') else 0.55)) if i+1<len(K) else en('L14')+.25
    done=BAU[key]+(1.05 if not key.startswith('JOB') else 0.5)
    ev.append(dict(a=round(t0,3),b=round(nxt-.08,3),d=round(min(done,nxt-1.0),3),nm=nm,col=col,txt=txt,lk=lk,ort=ort,job=key.startswith('JOB')))
folg=[w['start'] for w in L['L15']['words'] if w['display'].lower().startswith('folg')][0]
w2=[w['start'] for w in L['L1']['words'] if w['display'].lower().startswith('gebaut')][0]
D=dict(ev=ev,hk=HK,gebaut=round(w2,3),ws=[round(w['start'],3) for w in L['L1']['words']],grp=[[0,1,2],[3,4,5],[6,7]],l1end=round(en('L1'),3),teaser=[round(st('L3'),3),round(en('L3')+.3,3)],hook_end=round(st('L2')+.05,3),reg=[round(st('L2'),3),round(en('L2')+.1,3)],folg=round(folg,3),hutte=round(st('L16'),3),end=round(st('L17')-.1,3))
html=r'''<template>
  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
@font-face { font-family: "Anton"; src: url("assets/fonts/Anton.woff2") format("woff2"); }
    .hk { position:absolute; left:60px; right:60px; top:300px; text-align:center; font:400 118px/1.02 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); }
    .hk .y { color:#ffe14a; }
    .hk .r { color:#ff4d5e; }
    .hk2 { position:absolute; left:50px; right:50px; top:300px; text-align:center; font:400 138px/1.0 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .hk2 .y { color:#ffe14a; }
    .mc { position:absolute; left:70px; top:1330px; max-width:760px; padding:18px 30px 18px 96px; border-radius:30px; background:#fff; box-shadow:0 12px 34px rgba(0,0,0,.3); opacity:0; }
    .mc .av { position:absolute; left:18px; top:18px; width:62px; height:62px; border-radius:50%; color:#fff; font:400 38px/62px "Lilita One",sans-serif; text-align:center; }
    .mc .n { font:700 24px Inter,sans-serif; color:#8a8a8a; } .mc .t { font:600 36px/1.15 Inter,sans-serif; color:#161616; }
    .mc .ok { position:absolute; right:-20px; top:-26px; padding:6px 18px; border-radius:14px; background:#22b35a; color:#fff; font:400 36px "Lilita One",sans-serif; transform:rotate(8deg); border:4px solid #fff; opacity:0; }
    .fl { position:absolute; inset:0; background:#fff; opacity:0; }
    .tz { position:absolute; left:60px; right:60px; top:300px; text-align:center; font:400 104px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .tz .y { color:#ffe14a; } .tz i { display:block; font-style:normal; font-size:150px; margin-top:10px; }
    .cw { position:absolute; left:60px; right:60px; top:640px; text-align:center; }
    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }
    .cw .w { position:relative; display:inline-block; margin:8px 6px; padding:4px 24px 14px; border-radius:24px; background:rgba(12,10,28,.82); font:900 104px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35), inset 0 -6px 0 rgba(255,255,255,.08); opacity:0; }
    .cw .w.y { background:#ffe14a; color:#111; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(255,225,74,.9), 0 12px 34px rgba(0,0,0,.35); transform-origin:50% 60%; }
    .cw .w.pk { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.8), 0 12px 34px rgba(0,0,0,.35); }
    .cw .bu { position:absolute; left:50%; top:50%; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,240,150,.95) 0%, rgba(255,210,63,.55) 30%, rgba(255,210,63,0) 62%); opacity:0; pointer-events:none; }
    .cw .sp { position:absolute; font-size:70px; opacity:0; }
    .hv { position:absolute; left:0; right:0; top:0; height:1100px; background:linear-gradient(rgba(5,8,30,.55),rgba(5,8,30,.25) 55%,rgba(5,8,30,0)); opacity:0; }
    .rp { position:absolute; left:110px; width:860px; top:330px; opacity:0; }
    .rp .bx { position:relative; background:#fff; border-radius:30px; padding:22px 30px 26px 118px; box-shadow:0 0 0 5px rgba(255,255,255,.55), 0 18px 50px rgba(0,0,0,.45); }
    .rp .bx:after { content:""; position:absolute; left:56px; bottom:-22px; border:14px solid transparent; border-top:16px solid #fff; border-left:16px solid #fff; }
    .rp .av { position:absolute; left:24px; top:24px; width:74px; height:74px; border-radius:50%; color:#fff; font:400 42px/74px "Lilita One",sans-serif; text-align:center; }
    .rp .hd { font:600 28px Inter,Arial,sans-serif; color:#8a8a8a; }
    .rp .tx { font:800 54px/1.15 Inter,Arial,sans-serif; color:#111; margin-top:4px; }
    .rp .ok { display:inline-block; margin-left:14px; padding:6px 20px 8px; border-radius:16px; background:#22b35a; color:#fff; box-shadow:0 0 24px rgba(34,179,90,.8); font:800 36px Inter,Arial,sans-serif; vertical-align:middle; opacity:0; }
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
    .bar { position:absolute; left:140px; right:220px; top:1010px; height:120px; opacity:0; }
    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }
    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }
    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }
    .fe { position:absolute; left:150px; width:720px; top:1180px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-fl" class="fl"></div>
      <div id="s01-hv" class="hv"></div>
      <div id="s01-hk" class="cw">__CW__</div>
__MINI__
      <div id="s01-tz" class="tz">AM ENDE: EIN HAUS,<br>DAS NOCH <span class="y">NIEMANDEM</span><br>GEHÖRT<i>🏠❓</i></div>
      <div id="s01-rg" class="rg"><b>MUSCHEL-TAL</b><span class="ch">🏝️ Haupt-Insel</span><span class="ch">🥥 Kokos-Küste</span><br><span class="ch">🏠 über 800 Bewohner</span></div>
__CARDS__
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ EINGEZOGEN 🏠</div><div id="s01-tap" class="tap"></div>
      <div id="s01-en" class="en">BEI <span class="y">1.000</span> BEWOHNERN<br>STARTET DAS<br><span class="y">OPEN-WORLD-<br>SPIEL</span> 🎮</div>
      <div id="s01-bar" class="bar"><div class="tx">ÜBER 800 VON 1.000 🐚</div><div class="tr"><div class="fl2"></div></div></div>
      <div id="s01-fe" class="fe">+ FOLGEN &amp; EINZIEHEN 🏠</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      // Untertitel: Wort für Wort, je Phrase eine Seite (moderner Caption-Stil)
      D.grp.forEach((ix, g) => {
        const t0 = g === 0 ? 0 : D.ws[ix[0]] - .04, t1 = g < D.grp.length - 1 ? D.ws[D.grp[g + 1][0]] - .04 : D.hook_end - .15;
        tl.set("#s01-p" + g, { opacity: 1 }, t0);
        ix.forEach((i, k) => {
          const at = g === 0 ? 0 : D.ws[i] - .05;
          if (at <= 0) tl.set("#s01-w" + i, { opacity: 1, y: 0, scale: 1 }, 0);
          else tl.fromTo("#s01-w" + i, { opacity: 0, y: 40, scale: 1.45, rotation: (i % 2 ? 4 : -4) }, { opacity: 1, y: 0, scale: 1, rotation: 0, duration: .2, ease: "back.out(3)" }, at);
        });
        tl.set("#s01-p" + g, { opacity: 0 }, t1);
      });
      tl.set("#s01-hv", { opacity: 1 }, 0); tl.to("#s01-hv", { opacity: 0, duration: .25 }, D.hook_end - .2);
      const gi = D.grp[1][2];
      tl.fromTo("#s01-w" + gi, { scale: 1 }, { scale: 1.16, rotation: -3, duration: .12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.gebaut + .18);
      tl.fromTo("#s01-bu", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1.2, duration: .25, ease: "power2.out" }, D.gebaut - .02);
      tl.to("#s01-bu", { opacity: 0, scale: 1.6, duration: .35, ease: "power2.in" }, D.gebaut + .25);
      [[-330,-120],[300,-150],[-260,90],[340,70],[-40,-200],[60,150]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, left: "50%", top: "40%", scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 60, duration: .35, ease: "power3.out" }, D.gebaut);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, D.gebaut + .45);
      });
      tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, D.gebaut);
      tl.fromTo("#s01-fl", { opacity: .45 }, { opacity: 0, duration: .2, immediateRender: false }, D.gebaut);
      // Kommentar-Sticker wechseln bei jedem Schnitt
      D.hk.forEach((h, i) => {
        const m = "#s01-m" + i;
        if (i > 0) tl.fromTo("#s01-fl", { opacity: .3 }, { opacity: 0, duration: .14, ease: "power2.out", immediateRender: false }, h.cut);
        if (i === 0) tl.set(m, { opacity: 1, scale: 1 }, 0); else tl.fromTo(m, { opacity: 0, scale: .82, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: .18, ease: "back.out(2.2)" }, h.cut);
        tl.fromTo(m + " .ok", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: .16, ease: "back.out(2.5)" }, h.cut + .5);
        tl.to(m, { opacity: 0, duration: .08 }, h.end - .08);
      });
      tl.fromTo("#s01-tz", { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.2)" }, D.teaser[0]);
      tl.fromTo("#s01-tz i", { rotation: -8 }, { rotation: 8, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.teaser[0] + .3);
      tl.to("#s01-tz", { opacity: 0, y: -30, duration: .2 }, D.teaser[1] - .2);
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
      tl.fromTo("#s01-bar", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, ease: "back.out(2)" }, D.end + .5);
      tl.fromTo("#s01-bar .fl2", { width: "0%" }, { width: "83%", duration: 1.4, ease: "power2.out" }, D.end + .6);
      tl.fromTo("#s01-fe", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.end + 1.6);
      tl.fromTo("#s01-fe", { scale: 1 }, { scale: 1.07, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.end + 2.0);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
'''
cards=[]
for i,e in enumerate(ev):
    cards.append(f'''      <div id="s01-c{i}" class="cm"><div class="card"><div class="av" style="background:{e['col']}">{e['nm'][0].upper()}</div><div class="nm">{e['nm']}</div><div class="tx">{e['txt']}</div><div class="mt">vor 2 Std. · Antworten</div><div class="hz"><i>♥</i>{e['lk']}</div><div class="st">{'✓ JOB FÜR DICH' if e['job'] else '✓ GEBAUT'}</div></div><span class="ort">📍 {e['ort']}</span></div>''')
mini=[f'''      <div id="s01-m{i}" class="rp"><div class="bx"><div class="av" style="background:{h['col']}">{h['nm'][0].upper()}</div><div class="hd">Antwort auf den Kommentar von {h['nm']}</div><div class="tx">{h['txt']}<span class="ok">✓ gebaut</span></div></div></div>''' for i,h in enumerate(HK)]
W=L['L1']['words'];grp=[[0,1,2],[3,4,5],[6,7]]
cw=''.join('<div class="ph" id="s01-p%d">'%g+''.join('<span class="w%s" id="s01-w%d">%s</span>'%(' y' if W[i]['display'].lower().startswith('gebaut') else (' pk' if g==2 else ''),i,W[i]['display']) for i in ix)+('<div class="bu" id="s01-bu"></div>'+''.join('<span class="sp" id="s01-sp%d">%s</span>'%(k,e) for k,e in enumerate('✨⭐✨⭐✨⭐')) if g==1 else '')+'</div>' for g,ix in enumerate(grp))
html=html.replace('__CW__',cw)
html=html.replace('__MINI__','\n'.join(mini)).replace('__CARDS__','\n'.join(cards)).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene:',len(ev),'Kommentare')
