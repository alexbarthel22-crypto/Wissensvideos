#!/usr/bin/env python3
"""Erzeugt scenes/s01.html (Hook, goldene Hütte, Zähler, Kokos-Hütte, Webseite, Auszug, Auflösung Nr. 1.000, Schluss) aus timings.json.
Jede Einblendung startet auf ihrem Wort. Untertitel laufen oben (ab Satz 2); Einblendungen liegen darunter (ab ca. y 600).
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
W1=[x for x in L['L1']['words'] if x['display'] not in('–','-')]
_s=[i for i,x in enumerate(W1) if x['display'].lower().startswith('sonst')][0];grp=[list(range(_s)),list(range(_s,len(W1)))]
D=dict(ws=[round(x['start'],3) for x in W1],grp=grp,hook_end=st('L2'),nicht=w('L1','nicht'),hier=w('L1','hier'),
 gold=[st('L2'),w('L2','goldene'),en('L2')+.25],
 mt=[w('L3','haupt'),w('L3','followern'),en('L3')+.2],
 h1=[w('L4','hütte'),w('L4','namen'),en('L4')+.2],
 z830=[st('L5'),en('L5')+.25],
 pal=[w('L6','palast'),w('L6','bürger'),en('L6')+.2],
 shop=[w('L7','läden'),w('L7','pizza'),w('L7','boba'),w('L7','kiosk'),w('L7','bäckerei'),en('L7')+.2],
 nb=[w('L8','echte'),en('L8')+.2],
 voll=[w('L9','voll'),en('L9')+.25],
 kk=[w('L10','kokos'),w('L10','kokosnüssen'),en('L10')+.2],
 fr=[w('L11','frei'),w('L11','rückt'),en('L11')+.2],
 aus=[st('L12'),w('L12','entfolgt'),w('L12','zieht'),en('L12')+.25],
 web=[w('L13','muscheltal'),w('L13','namen'),w('L13','fliegt'),en('L13')],
 g2=[w('L14','goldene'),w('L14','1.000'),en('L14')+.3],
 z170=[w('L15','170'),w('L15','du'),en('L15')+.15],
 folg=w('L16','folg'),hier2=w('L16','hier'),end=st('L17'),ow=w('L17','open'))
def box(i,x):
    d=x['display'].upper().rstrip('.,')
    c=' r' if d.startswith('NICHT') else (' g' if d.startswith('HIER') else '')
    return f'<span class="w{c}" id="s01-w{i}">{d}</span>'
CW=''.join(f'<div class="ph" id="s01-p{g}" style="top:{g*340}px">'+''.join(box(i,W1[i]) for i in ix)+'</div>' for g,ix in enumerate(grp))
html=r'''<template>
  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
    .fl { position:absolute; inset:0; background:#fff; opacity:0; }
    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }
    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }
    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }
    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }
    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }
    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }
    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }
    .vb { position:absolute; left:780px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }
    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }
    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }
    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }
    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }
    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }
    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }
    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }
    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }
    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }
    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }
    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }
    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }
    .big { text-align:center; opacity:0; }
    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }
    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }
    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }
    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }
    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }
    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }
    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }
    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }
    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }
    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }
    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }
    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }
    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }
    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .en .y { color:#ffe14a; }
    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }
    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }
    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }
    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }
    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-dk" class="dk"></div>
      <div id="s01-fl" class="fl"></div>
      <div id="s01-hv" class="hv"></div>
      <div id="s01-hk" class="cw">__CW__</div>
      <div id="s01-vb" class="vb">⛔</div>
      <div id="s01-pin" class="pin">🏠 DEINE HÜTTE</div>
      <div id="s01-gr" class="gr"></div><div id="s01-gh" class="gh"></div><div id="s01-gw" class="gw"></div><div class="gs gsp" style="left:330px;top:1150px">✨</div><div class="gs gsp" style="left:720px;top:1180px">✨</div><div class="gs gsp" style="left:420px;top:820px">✨</div><div class="gs gsp" style="left:660px;top:860px">✨</div><div class="gs gsp" style="left:250px;top:980px">✨</div><div class="gs gsp" style="left:820px;top:1000px">✨</div><div class="gs gsp" style="left:540px;top:1240px">✨</div><div class="gs gsp" style="left:470px;top:700px">✨</div>
      <div id="s01-rg" class="rg"></div><div id="s01-rq" class="rq">?</div>
      <div class="lp" style="top:1180px"><div id="s01-gq" class="nm y">✨ WEM GEHÖRT SIE?</div></div>
      <div class="lp" style="top:700px"><div id="s01-mt" class="nm">🏝️ HAUPT-INSEL</div></div>
      <div class="lp" style="top:860px"><div id="s01-fo" class="nm p">👥 = MEINE FOLLOWER</div></div>
      <div class="lp" style="top:1200px"><div id="s01-h1" class="nm y">1 FOLLOW = 1 HÜTTE 🏠</div></div>
      <div id="s01-ar" class="tag" style="left:350px;top:1130px">👆 DEIN NAME</div>
      <div class="lp" style="top:760px"><div id="s01-z1" class="big"><b id="s01-z1n">0</b><i>LEUTE WOHNEN HIER 🏠</i></div></div>
      <div id="s01-vl" class="stp">VOLL! ✋</div>
      <div class="lp" style="top:1220px"><div id="s01-kk" class="nm">🥥 KOKOS-KÜSTE</div></div>
      <div class="lp" style="top:1340px"><div id="s01-kn" class="nm y">🥥 = HAUS</div></div>
      <div class="lp" style="top:1240px"><div id="s01-pa1" class="nm">🏰 DER PALAST</div></div>
      <div class="lp" style="top:1240px"><div id="s01-pa2" class="nm p">🎖️ BÜRGERMEISTERIN</div></div>
      <div class="lp" style="top:1240px"><div id="s01-sh0" class="nm">🛍️ ÜBERALL LÄDEN</div></div>
      <div class="lp" style="top:1240px"><div id="s01-sh1" class="nm y">🍕 PIZZA</div></div>
      <div class="lp" style="top:1240px"><div id="s01-sh2" class="nm y">🧋 BOBA</div></div>
      <div class="lp" style="top:1240px"><div id="s01-sh3" class="nm y">🍭 KIOSK</div></div>
      <div class="lp" style="top:1240px"><div id="s01-sh4" class="nm y">🥐 BÄCKEREI</div></div>
      <div id="s01-fr1" class="stp" style="color:#22b35a;border-color:#22b35a">🏠 FREI!</div>
      <div class="lp" style="top:1240px"><div id="s01-fr2" class="nm y" style="font-size:60px">⬆️ NÄCHSTER RÜCKT NACH</div></div>
      <div class="lp" style="top:1220px"><div id="s01-nb" class="nm">👋 ECHTE NACHBARN</div></div>
      <div id="s01-ph" class="ph2"><div class="hd">🐚 muscheltal.de</div><div class="sb">🔍 <span id="s01-ty"></span><span class="cu"></span></div><div class="rs" id="s01-rs">🏠 @dein.name<small>📍 Hütte gefunden</small></div><div class="mpb" id="s01-mb"><span>📍</span></div></div>
      <div class="lp" style="top:1180px"><div id="s01-ef" class="nm p">➖ ENTFOLGT</div></div>
      <div id="s01-za" class="stp">📦 ZIEHT AUS</div>
      <div class="lp" style="top:1220px"><div id="s01-gq2" class="nm y">✨ WEM GEHÖRT SIE?</div></div>
      <div class="lp" style="top:640px"><div id="s01-n1k" class="big"><b>NR. 1.000</b><i>🏆 DIE GOLDENE HÜTTE</i></div></div>
      <div class="lp" style="top:700px"><div id="s01-z3" class="big"><b>NOCH 170</b><i>BIS ZUR NR. 1.000</i></div></div>
      <div class="lp" style="top:1180px"><div id="s01-du" class="nm p">👉 VIELLEICHT DU?</div></div>
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ EINGEZOGEN 🏠</div><div id="s01-tap2" class="tap2"></div>
      <div id="s01-en" class="en" style="font-size:230px">🎮</div>
      <div id="s01-bar" class="bar"><div class="tx">830 VON 1.000 🏠</div><div class="tr"><div class="fl2"></div></div></div>
      <div id="s01-fe" class="fe">+ FOLGEN &amp; EINZIEHEN 🏠</div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, x: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, y: -30, duration: .18, ease: "power2.in" }, t - .18);
      const SLAM = (s, t, r) => tl.fromTo(s, { opacity: 0, scale: 2.6, rotation: (r || -8) + 10 }, { opacity: 1, scale: 1, rotation: r || -8, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
      const COUNT = (s, t, a, b, d) => { const o = { v: a }; tl.to(o, { v: b, duration: d, ease: "power2.out", onUpdate: () => { document.querySelector(s).textContent = Math.round(o.v).toLocaleString("de-DE"); } }, t); };
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      // Hook: „Folg mir bloß nicht –“ ab Bild 0 groß, dann „sonst wohnst du hier.“ Wort für Wort
      D.grp.forEach((ix, g) => {
        const t0 = g === 0 ? 0 : D.ws[ix[0]] - .04;
        tl.set("#s01-p" + g, { opacity: 1 }, t0);
        ix.forEach((i) => {
          if (g === 0) tl.set("#s01-w" + i, { opacity: 1 }, 0);
          else tl.fromTo("#s01-w" + i, { opacity: 0, y: 40, scale: 1.45, rotation: (i % 2 ? 4 : -4) }, { opacity: 1, y: 0, scale: 1, rotation: 0, duration: .2, ease: "back.out(3)" }, D.ws[i] - .05);
        });
      });
      tl.fromTo("#s01-hk", { y: 0 }, { y: 0, duration: .01 }, 0);
      tl.set("#s01-hv", { opacity: 1 }, 0); tl.to(["#s01-hv", "#s01-hk"], { opacity: 0, duration: .2 }, D.hook_end - .2);
      tl.set("#s01-vb", { opacity: 1, scale: 1, rotation: -12 }, 0);
      tl.fromTo("#s01-vb", { rotation: -12 }, { rotation: 12, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .05);
      tl.fromTo("#s01-w" + D.grp[0][D.grp[0].length - 1], { scale: 1 }, { scale: 1.14, rotation: -3, duration: .12, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, Math.max(.05, D.nicht));
      OUT("#s01-vb", D.hook_end);
      // „hier“: Hütte wächst (3D), Ausschlag, Funkeln, Pin
      FLASH(D.hier - .02, .5); SHAKE(D.hier); BURST(D.hier, "1000px");
      tl.fromTo("#s01-w" + D.grp[1][D.grp[1].length - 1], { scale: 1 }, { scale: 1.18, rotation: 3, duration: .12, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, D.hier + .2);
      
      // Gold-Effekt: Strahlen drehen, Glühen pulsiert, Funken steigen, Glanz-Wisch
      const GOLD = (a, b) => {
        tl.fromTo("#s01-gr", { opacity: 0, scale: .4, rotation: 0 }, { opacity: 1, scale: 1, rotation: 25, duration: .45, ease: "power2.out", immediateRender: false }, a);
        tl.to("#s01-gr", { rotation: 25 + (b - a) * 28, duration: b - a - .45, ease: "none" }, a + .45);
        tl.fromTo("#s01-gh", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)", immediateRender: false }, a);
        tl.fromTo("#s01-gh", { scale: 1 }, { scale: 1.15, duration: .35, yoyo: true, repeat: Math.max(1, Math.floor((b - a) / .35) - 2), ease: "sine.inOut", immediateRender: false }, a + .35);
        tl.fromTo("#s01-gw", { opacity: 1, xPercent: -100 }, { xPercent: 100, duration: .7, ease: "power2.inOut", immediateRender: false }, a + .15);
        tl.set("#s01-gw", { opacity: 0 }, a + .86);
        document.querySelectorAll("#s01 .gsp").forEach((el, k) => {
          for (let t0 = a + k * .13; t0 < b - .5; t0 += 1.1) {
            tl.fromTo(el, { opacity: 0, y: 40, scale: .4, rotation: -20 }, { opacity: 1, y: -30, scale: 1.1, rotation: 15, duration: .35, ease: "power2.out", immediateRender: false }, t0);
            tl.to(el, { opacity: 0, y: -90, scale: .6, duration: .4, ease: "power1.in" }, t0 + .35);
          }
        });
        OUT("#s01-gr", b); OUT("#s01-gh", b);
      };
      GOLD(D.gold[0] + .1, D.gold[2]); GOLD(D.g2[0] - .1, D.g2[2]);
      // goldene Hütte: Ring + Fragezeichen (offene Frage)
      FLASH(D.gold[0], .3);
      tl.fromTo("#s01-rg", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, D.gold[1]);
      PULSE("#s01-rg", D.gold[1] + .3, 3); IN("#s01-rq", D.gold[1] + .15, { y: 40 });
      tl.fromTo("#s01-rq", { rotation: -10 }, { rotation: 10, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.gold[1] + .45);
      IN("#s01-gq", D.gold[1] + .5, { y: 30 });
      OUT("#s01-rg", D.gold[2]); OUT("#s01-rq", D.gold[2]); OUT("#s01-gq", D.gold[2]);
      // Muschel-Tal = Follower
      FLASH(D.mt[0] - .35, .25); IN("#s01-mt", D.mt[0]); IN("#s01-fo", D.mt[1] - .05, { y: 30 }); OUT("#s01-mt", D.mt[2]); OUT("#s01-fo", D.mt[2]);
      IN("#s01-h1", D.h1[0] - .05, { y: 30 }); tl.to("#s01-h1", { opacity: 0, duration: .1 }, D.h1[1] - .1);
      FLASH(D.h1[1] - .04, .3); IN("#s01-ar", D.h1[1] + .05, { y: -30 });
      tl.fromTo("#s01-ar", { y: 0 }, { y: -18, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.h1[1] + .35); OUT("#s01-ar", D.h1[2]);
      // 830
      FLASH(D.z830[0] - .02, .3); IN("#s01-z1", D.z830[0] - .05); COUNT("#s01-z1n", D.z830[0], 0, 830, .9); PULSE("#s01-z1 b", D.z830[0] + .95, 1); OUT("#s01-z1", D.z830[1]);
      // Haupt-Insel voll
      SLAM("#s01-vl", D.voll[0] - .03); SHAKE(D.voll[0] + .1); OUT("#s01-vl", D.voll[1]);
      // Palast + Bürgermeisterin
      IN("#s01-pa1", D.pal[0] - .05, { y: 30 }); tl.to("#s01-pa1", { opacity: 0, duration: .1 }, D.pal[1] - .1);
      IN("#s01-pa2", D.pal[1] - .05, { y: 30 }); PULSE("#s01-pa2", D.pal[1] + .35, 1); OUT("#s01-pa2", D.pal[2]);
      // Läden – jeder auf seinem Wort
      IN("#s01-sh0", D.shop[0] - .05, { y: 30 }); tl.to("#s01-sh0", { opacity: 0, duration: .08 }, D.shop[1] - .08);
      for (let k = 1; k <= 4; k++) { IN("#s01-sh" + k, D.shop[k] - .04, { y: 30 }); if (k < 4) tl.to("#s01-sh" + k, { opacity: 0, duration: .08 }, D.shop[k + 1] - .08); }
      OUT("#s01-sh4", D.shop[5]);
      // Kokos-Küste
      IN("#s01-kk", D.kk[0], { y: 30 }); tl.to("#s01-kk", { opacity: 0, duration: .1 }, D.kk[1] - .1);
      IN("#s01-kn", D.kk[1] - .05); BURST(D.kk[1], "900px"); OUT("#s01-kn", D.kk[2]);
      // Hütte frei → Nächster rückt nach
      SLAM("#s01-fr1", D.fr[0] - .03, -6); FLASH(D.fr[0], .25); tl.to("#s01-fr1", { opacity: 0, duration: .1 }, D.fr[1] - .1);
      IN("#s01-fr2", D.fr[1] - .05, { y: 30 }); OUT("#s01-fr2", D.fr[2]);
      // echte Nachbarn
      IN("#s01-nb", D.nb[0] - .05, { y: 30 }); PULSE("#s01-nb", D.nb[0] + .35, 2); OUT("#s01-nb", D.nb[1]);
      // Webseite: Suche tippen, Treffer, Karte fliegt
      IN("#s01-ph", D.web[0] - .1, { y: 120 });
      { const tx = "dein.name", ty = document.querySelector("#s01-ty"); for (let k = 0; k <= tx.length; k++) tl.call(() => { ty.textContent = tx.slice(0, k); }, null, D.web[1] + k * .06); tl.call(() => { ty.textContent = ""; }, null, D.web[0] - .12); }
      IN("#s01-rs", D.web[1] + .65, { y: 30 }); IN("#s01-mb", D.web[1] + .95, { y: 30 });
      tl.to("#s01-ph", { opacity: 0, scale: .2, y: 380, duration: .3, ease: "power2.in" }, D.web[2] - .15);
      // Auszug
      tl.to("#s01-dk", { opacity: 1, duration: .3 }, D.aus[0]);
      IN("#s01-ef", D.aus[1] - .05, { y: 30 }); SLAM("#s01-za", D.aus[2] - .03, 6); SHAKE(D.aus[2] + .1); FLASH(D.aus[2], .3);
      OUT("#s01-ef", D.aus[3]); OUT("#s01-za", D.aus[3]); tl.to("#s01-dk", { opacity: 0, duration: .2 }, D.aus[3] - .1);
      // Auflösung: goldene Hütte gehört Nr. 1.000
      IN("#s01-gq2", D.g2[0], { y: 30 }); tl.to("#s01-gq2", { opacity: 0, duration: .12 }, D.g2[1] - .1);
      FLASH(D.g2[1] - .02, .6); SHAKE(D.g2[1]); BURST(D.g2[1], "800px");
      tl.fromTo("#s01-n1k", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .28, ease: "back.out(2.2)" }, D.g2[1] - .04);
      PULSE("#s01-n1k b", D.g2[1] + .35, 3); OUT("#s01-n1k", D.g2[2]);
      // noch 170
      IN("#s01-z3", D.z170[0] - .08); IN("#s01-du", D.z170[1] - .05, { y: 30 }); PULSE("#s01-du", D.z170[1] + .3, 1); OUT("#s01-z3", D.z170[2]); OUT("#s01-du", D.z170[2]);
      // Folgen → eingezogen
      tl.fromTo("#s01-fb", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg - .2);
      tl.fromTo("#s01-tap2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.folg + .35);
      tl.to("#s01-tap2", { opacity: 0, duration: .2 }, D.folg + .6);
      tl.to("#s01-fb", { scale: .9, duration: .1, yoyo: true, repeat: 1 }, D.folg + .4);
      tl.to("#s01-fb", { opacity: 0, duration: .12 }, D.folg + .65);
      tl.fromTo("#s01-fb2", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg + .65);
      PULSE("#s01-fb2", D.hier2, 1); BURST(D.hier2, "1100px");
      tl.to("#s01-fb2", { opacity: 0, y: -30, duration: .2 }, D.end - .1);
      // Schluss
      tl.fromTo("#s01-en", { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }, D.end);
      FLASH(D.ow - .02, .35); PULSE("#s01-en", D.ow + .1, 1);
      tl.fromTo("#s01-bar", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, ease: "back.out(2)" }, D.end + .5);
      tl.fromTo("#s01-bar .fl2", { width: "0%" }, { width: "83%", duration: 1.4, ease: "power2.out" }, D.end + .6);
      tl.fromTo("#s01-fe", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.end + 1.6);
      tl.fromTo("#s01-fe", { scale: 1 }, { scale: 1.07, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.end + 2.0);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
'''
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🥥✨🌴✨🥥✨🌴'))
html=html.replace('__CW__',CW).replace('__SP__',SP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
