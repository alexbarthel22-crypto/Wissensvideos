#!/usr/bin/env python3
"""Erzeugt scenes/s01.html (Hook, Insel-Titel, Mini-Karte, Rundflug-Namen, Winter-Herz, Geheim, Schluss) aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
W1=L['L1']['words'];_a=[i for i,x in enumerate(W1) if x['display'].lower().startswith('aber')][0];grp=[list(range(_a)),list(range(_a,len(W1)))]
GI=[i for i,x in enumerate(W1) if x['display'].lower().startswith('geheimnis')][0];LI=[i for i,x in enumerate(W1) if x['display'].lower().startswith('leere')][0]
D=dict(gi=GI,li=LI,ws=[round(x['start'],3) for x in W1],grp=grp,hook_end=st('L2'),gh1=w('L1','geheimnis'),leere=w('L1','leere'),
 tz=[st('L2'),en('L2')+.2],ins=[st('L3'),en('L3')+.15],neu=w('L3','neueste'),map=[st('L4'),en('L4')+.2],
 weg=[st('L5'),en('L5')+.15],baum=[st('L6'),en('L6')+.15],winzig=w('L6','winzig'),ang=[st('L7'),en('L7')+.15],
 tour=[st('L8'),w('L8','haupt'),w('L8','kokos'),w('L8','golden'),w('L8','sunken'),w('L8','drei'),en('L8')+.15],blum=w('L5','blumen'),
 wh=[st('L9'),en('L9')+.15],dez=w('L9','nur'),gr=[st('L10'),en('L10')+.15],wachsen=w('L10','wachsen'),
 geh=[st('L11'),en('L11')+.25],geheim=w('L11','geheim'),folg=w('L12','folg'),ueber=st('L12'),end=st('L13')-.1)
# Mini-Karte: Inseln nach Homepage-Koordinaten (x, y, Radius, Name)
I=[(0,0,415,'Haupt-Insel'),(1153,930,735*.6,'Kokos-Küste'),(2034,996,140,'Golden Pearl'),(1300,-480,120,'Sunken Pearl'),(-1047,1324,770*.6,''),(-1424,-818,466*.6,''),(976,-1693,595*.6,''),(-757,-2594,255,'Winter-Herz')]
x0,x1,y0,y1=-1900,2600,-2900,1700;sc=760/(x1-x0)
def mp(x,y):return (x-x0)*sc+20,(y-y0)*sc+20
svg=[]
for x,y,r,n in I:
    cx,cy=mp(x,y);fog=n==''
    svg.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{max(10,r*sc):.0f}" fill="{"#d8dde6" if fog else "#f3dca0"}" stroke="#fff" stroke-width="3" opacity="{.75 if fog else 1}"/>')
    if not fog:svg.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{max(6,r*sc*.75):.0f}" fill="{"#f7fbff" if n=="Winter-Herz" else "#8fd06a"}"/><text x="{cx:.0f}" y="{cy+max(10,r*sc)+28:.0f}" text-anchor="middle" font-family="Lilita One" font-size="24" fill="#fff" stroke="#14305a" stroke-width="5" paint-order="stroke">{n}</text>')
wx,wy=mp(2250,-300)
svg.append(f'<g id="s01-mw"><circle cx="{wx:.0f}" cy="{wy:.0f}" r="40" fill="none" stroke="#ffe14a" stroke-width="7"/><circle cx="{wx:.0f}" cy="{wy:.0f}" r="20" fill="#f3dca0" stroke="#fff" stroke-width="3"/><circle cx="{wx:.0f}" cy="{wy:.0f}" r="14" fill="#8fd06a"/><text x="{wx-30:.0f}" y="{wy-58:.0f}" text-anchor="middle" font-family="Lilita One" font-size="34" fill="#ffe14a" stroke="#14305a" stroke-width="6" paint-order="stroke">🌳 NEU</text></g>')
MAP='<svg width="800" height="800" viewBox="0 0 800 800">'+''.join(svg)+'</svg>'
html=r'''<template>
  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
    .fl { position:absolute; inset:0; background:#fff; opacity:0; }
    .hv { position:absolute; left:0; right:0; top:0; height:1100px; background:linear-gradient(rgba(5,8,30,.55),rgba(5,8,30,.25) 55%,rgba(5,8,30,0)); opacity:0; }
    .cw { position:absolute; left:50px; right:50px; top:420px; text-align:center; }
    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }
    .cw .w { position:relative; display:inline-block; margin:8px 6px; padding:4px 24px 14px; border-radius:24px; background:rgba(12,10,28,.82); font:900 108px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35), inset 0 -6px 0 rgba(255,255,255,.08); opacity:0; }
    .cw .w.y { background:#ffe14a; color:#111; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(255,225,74,.9), 0 12px 34px rgba(0,0,0,.35); transform-origin:50% 60%; }
    .cw .w.g { background:#3fc35a; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); transform-origin:50% 60%; }
    .cw .bu { position:absolute; left:50%; top:50%; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(200,255,150,.95) 0%, rgba(120,230,90,.55) 30%, rgba(120,230,90,0) 62%); opacity:0; }
    .cw .sp { position:absolute; font-size:70px; opacity:0; }
    .nw { position:absolute; left:50%; top:262px; transform:translateX(-50%); white-space:nowrap; padding:14px 38px 16px; border-radius:60px; background:#fe2c55; color:#fff; font:400 62px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.8), 0 12px 30px rgba(0,0,0,.35); }
    .rg { position:absolute; left:540px; top:1010px; width:280px; height:280px; margin:-140px 0 0 -140px; border-radius:50%; border:10px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }
    .rq { position:absolute; left:660px; top:720px; font:400 150px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }
    .tz { position:absolute; left:60px; right:60px; top:300px; text-align:center; font:400 104px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .tz .y { color:#ffe14a; } .tz i { display:block; font-style:normal; font-size:150px; margin-top:10px; }
    .tt { position:absolute; left:60px; right:60px; top:300px; text-align:center; opacity:0; }
    .tt b { display:block; font:400 118px/1.0 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); }
    .tt b .y { color:#ffe14a; }
    .ch { display:inline-block; margin:18px 8px 0; padding:10px 28px; border-radius:40px; background:rgba(255,255,255,.94); font:800 40px Inter,sans-serif; color:#2a1b12; box-shadow:0 6px 18px rgba(0,0,0,.2); }
    .ch.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 5px #fff, 0 0 40px rgba(254,44,85,.7); }
    .mp { position:absolute; left:140px; top:330px; width:800px; height:800px; border-radius:60px; background:radial-gradient(circle at 60% 40%, rgba(70,170,230,.92), rgba(20,80,150,.92)); box-shadow:0 0 0 7px #fff, 0 24px 60px rgba(0,0,0,.45); opacity:0; overflow:hidden; }
    .mp h3 { position:absolute; left:0; right:0; bottom:22px; margin:0; text-align:center; font:400 50px "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 0 rgba(0,0,0,.25); }
    .nm { position:absolute; left:50%; top:300px; transform:translateX(-50%); white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 88px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }
    .wh { position:absolute; left:60px; right:60px; top:300px; text-align:center; opacity:0; }
    .wh b { display:inline-block; padding:14px 40px 18px; border-radius:30px; background:#c0262d; color:#fff; font:400 92px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,80,80,.7), 0 12px 30px rgba(0,0,0,.35); }
    .st { position:absolute; left:50%; top:1180px; padding:16px 40px; border-radius:24px; background:#22b35a; color:#fff; font:400 80px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-6deg); border:6px solid #fff; box-shadow:0 10px 30px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }
    .gh { position:absolute; left:50%; top:820px; transform:translateX(-50%); white-space:nowrap; padding:20px 60px 26px; border-radius:40px; background:#14102a; color:#fff; font:400 150px "Lilita One",sans-serif; box-shadow:0 0 0 8px #ffe14a, 0 0 80px rgba(255,225,74,.8); opacity:0; }
    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 45%, rgba(0,0,0,0), rgba(0,0,0,.8)); opacity:0; }
    .fb { position:absolute; left:290px; width:500px; top:360px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .fb2 { position:absolute; left:240px; width:600px; top:360px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .tap2 { position:absolute; left:620px; top:440px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }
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
      <div id="s01-dk" class="dk"></div>
      <div id="s01-fl" class="fl"></div>
      <div id="s01-hv" class="hv"></div>
      <div id="s01-rg" class="rg"></div><div id="s01-rq" class="rq">?</div>
      <div id="s01-nw" class="nw">🆕 NEUE INSEL 🌊</div>
      <div id="s01-hk" class="cw">__CW__</div>
      <div id="s01-tz" class="tz">AM ENDE:<br>WAS <span class="y">DARAUS</span><br>WIRD<i>🌱❓</i></div>
      <div id="s01-ins" class="tt"><b>WELTENBAUM-<br><span class="y">INSEL</span></b><span class="ch p" id="s01-c1">🆕 die neueste Insel</span></div>
      <div id="s01-mp" class="mp">__MAP__<h3>📍 ganz im Osten</h3></div>
      <div id="s01-n0" class="nm">⛴️ Anleger → 🌳</div>
      <div id="s01-bm" class="tt"><b>DER<br><span class="y">WELTENBAUM</span></b></div>
      <div id="s01-wz" class="st">🌱 NOCH WINZIG</div>
      <div id="s01-n1" class="nm">🎣 ANGELSTEG</div>
      <div id="s01-n2" class="nm">🌊 RIESIG!</div>
      <div id="s01-n3" class="nm">🏝️ HAUPT-INSEL</div>
      <div id="s01-n4" class="nm">🥥 KOKOS-KÜSTE</div>
      <div id="s01-n5" class="nm">✨ GOLDEN PEARL</div>
      <div id="s01-n6" class="nm">🫧 SUNKEN PEARL</div>
      <div id="s01-n7" class="nm">🌫️ IM NEBEL …</div>
      <div id="s01-n8" class="nm">🌸 BLUMEN</div>
      <div id="s01-wh" class="wh"><b>🎄 WINTER-HERZ</b><br><span class="ch" id="s01-c2">❄️ nur im Dezember</span></div>
      <div id="s01-gr" class="tt"><b>MIT EUCH<br><span class="y">WÄCHST</span> ER 🌳</b></div>
      <div id="s01-gh" class="gh">🤫 GEHEIM</div>
      <div style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center"><div id="s01-ue" class="nm" style="position:relative;left:auto;top:auto;transform:none;font-size:66px">🏠 ÜBER 800 WOHNEN HIER</div></div>
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ EINGEZOGEN 🏠</div><div id="s01-tap2" class="tap2"></div>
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
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, x: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, y: -30, duration: .18, ease: "power2.in" }, t - .18);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      tl.set("#s01-fl", { opacity: 0 }, 0);
      // Hook: erste Phrase ab Bild 0 groß im Bild, dann Wort für Wort
      D.grp.forEach((ix, g) => {
        const t0 = g === 0 ? 0 : D.ws[ix[0]] - .04, t1 = g < D.grp.length - 1 ? D.ws[D.grp[g + 1][0]] - .04 : D.hook_end - .15;
        tl.set("#s01-p" + g, { opacity: 1 }, t0);
        ix.forEach((i) => {
          const at = g === 0 ? 0 : D.ws[i] - .05;
          if (at <= 0) tl.set("#s01-w" + i, { opacity: 1, y: 0, scale: 1 }, 0);
          else tl.fromTo("#s01-w" + i, { opacity: 0, y: 40, scale: 1.45, rotation: (i % 2 ? 4 : -4) }, { opacity: 1, y: 0, scale: 1, rotation: 0, duration: .2, ease: "back.out(3)" }, at);
        });
        tl.set("#s01-p" + g, { opacity: 0 }, t1);
      });
      tl.set("#s01-hv", { opacity: 1 }, 0); tl.to("#s01-hv", { opacity: 0, duration: .25 }, D.hook_end - .2);
      tl.set("#s01-nw", { opacity: 1, scale: 1 }, 0);
      tl.fromTo("#s01-nw", { scale: 1 }, { scale: 1.1, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, 0);
      tl.fromTo("#s01-w" + D.li, { scale: 1 }, { scale: 1.12, rotation: -3, duration: .14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.leere);
      OUT("#s01-nw", D.ws[D.grp[1][0]]);
      tl.fromTo("#s01-w" + D.gi, { scale: 1 }, { scale: 1.16, rotation: -3, duration: .12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.gh1 + .18);
      tl.fromTo("#s01-bu", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1.2, duration: .25, ease: "power2.out" }, D.gh1 - .02);
      tl.to("#s01-bu", { opacity: 0, scale: 1.6, duration: .35, ease: "power2.in" }, D.gh1 + .25);
      [[-330,-120],[300,-150],[-260,90],[340,70],[-40,-200],[60,150]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, left: "50%", top: "40%", scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 60, duration: .35, ease: "power3.out" }, D.gh1);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, D.gh1 + .45);
      });
      tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, D.gh1);
      FLASH(D.gh1, .45);
      tl.fromTo("#s01-rg", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, D.gh1 + .1);
      tl.fromTo("#s01-rg", { scale: 1 }, { scale: 1.1, duration: .35, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.gh1 + .4);
      IN("#s01-rq", D.gh1 + .3, { y: 40 });
      tl.fromTo("#s01-rq", { rotation: -10 }, { rotation: 10, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.gh1 + .6);
      OUT("#s01-rg", D.tz[1]); OUT("#s01-rq", D.tz[1]);
      IN("#s01-tz", D.tz[0]); tl.fromTo("#s01-tz i", { rotation: -8 }, { rotation: 8, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.tz[0] + .3); OUT("#s01-tz", D.tz[1]);
      FLASH(D.ins[0], .3); IN("#s01-ins", D.ins[0]); IN("#s01-c1", D.neu - .1, { y: 30 }); OUT("#s01-ins", D.ins[1]);
      FLASH(D.map[0], .25); IN("#s01-mp", D.map[0], { y: 80 });
      tl.fromTo("#s01-mw", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.25, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.map[0] + .4);
      OUT("#s01-mp", D.map[1]);
      IN("#s01-n0", D.weg[0] + .1, { y: 30 }); tl.to("#s01-n0", { opacity: 0, duration: .1 }, D.blum - .2); IN("#s01-n8", D.blum - .1, { y: 30 }); OUT("#s01-n8", D.weg[1]);
      FLASH(D.baum[0], .25); IN("#s01-bm", D.baum[0] + .1); OUT("#s01-bm", D.baum[1]);
      tl.fromTo("#s01-wz", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.winzig - .05); OUT("#s01-wz", D.baum[1]);
      IN("#s01-n1", D.ang[0] + .1, { y: 30 }); OUT("#s01-n1", D.ang[1]);
      for (let k = 0; k < 6; k++) { const t0 = D.tour[k], t1 = D.tour[k + 1]; if (k) FLASH(t0, .3); IN("#s01-n" + (k + 2), t0 + .02, { y: 30 }); tl.to("#s01-n" + (k + 2), { opacity: 0, duration: .1 }, t1 - .1); }
      FLASH(D.wh[0], .5); IN("#s01-wh", D.wh[0]); IN("#s01-c2", D.dez - .1, { y: 30 }); OUT("#s01-wh", D.wh[1]);
      FLASH(D.gr[0], .3); IN("#s01-gr", D.wachsen - .2); OUT("#s01-gr", D.gr[1]);
      tl.to("#s01-dk", { opacity: 1, duration: .4 }, D.geh[0] + .3);
      tl.fromTo("#s01-gh", { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.geheim - .05);
      tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 10, y: -6, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, D.geheim + .15);
      OUT("#s01-gh", D.geh[1]); tl.to("#s01-dk", { opacity: 0, duration: .2 }, D.geh[1] - .1);
      IN("#s01-ue", D.ueber + .05, { y: 30 }); tl.to("#s01-ue", { opacity: 0, duration: .12 }, D.folg - .3);
      tl.fromTo("#s01-fb", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg - .2);
      tl.fromTo("#s01-tap2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.folg + .45);
      tl.to("#s01-tap2", { opacity: 0, duration: .2 }, D.folg + .7);
      tl.to("#s01-fb", { scale: .9, duration: .1, yoyo: true, repeat: 1 }, D.folg + .5);
      tl.to("#s01-fb", { opacity: 0, duration: .12 }, D.folg + .75);
      tl.fromTo("#s01-fb2", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg + .75);
      tl.to("#s01-fb2", { opacity: 0, y: -30, duration: .2 }, D.end - .1);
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
cw=''.join('<div class="ph" id="s01-p%d">'%g+''.join('<span class="w%s" id="s01-w%d">%s</span>'%(' y' if W1[i]['display'].lower().startswith('leere') else (' g' if W1[i]['display'].lower().startswith('geheimnis') else ''),i,W1[i]['display']) for i in ix)+('<div class="bu" id="s01-bu"></div>'+''.join('<span class="sp" id="s01-sp%d">%s</span>'%(k,e) for k,e in enumerate('✨🍃✨🍃✨🍃')) if g==1 else '')+'</div>' for g,ix in enumerate(grp))
html=html.replace('__CW__',cw).replace('__MAP__',MAP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
