#!/usr/bin/env python3
"""Erzeugt scenes/s01.html („Such deinen Namen“: Hook, Lupe, Zähler, Palast/Strand, Kokos, Tempo, Webseite, goldene Hütte, Schluss) aus timings.json.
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
_s=[i for i,x in enumerate(W1) if x['display'].lower().startswith('einer')][0];grp=[list(range(_s)),list(range(_s,len(W1)))]
D=dict(ws=[round(x['start'],3) for x in W1],grp=grp,hook_end=st('L2'),deiner=w('L1','deiner'),
 fehlt=[w('L2','fehlt'),en('L2')+.2],
 mt=[w('L3','muschel'),w('L3','followern'),en('L3')+.2],
 h1=[w('L4','hütte'),w('L4','name'),en('L4')+.2],
 z=[st('L5'),w('L5','allein'),w('L5','489'),en('L5')+.25],
 lu=[st('L6'),en('L6')+.15],
 pa=[w('L7','palast'),w('L7','strand'),en('L7')+.2],
 kk=[w('L8','kokos'),w('L8','341'),en('L8')+.2],
 fast=[w('L9','schneller'),st('L10')+1.6],
 mo=[st('L10'),w('L10','name'),w('L10','830'),en('L10')+.2],
 g1=[st('L11'),w('L11','fehlt'),w('L11','goldene'),en('L11')],
 g2=[w('L12','1.000'),w('L12','170'),en('L12')+.15],
 nf=st('L13'),folg=w('L13','folg'),dein=w('L13','dein'),end=en('L13'),gt=[st('L14'),w('L14','muscheltal'),w('L14','jetzt'),w('L14','wo'),en('L14')])
def box(i,x):
    d=x['display'].upper().rstrip('.,–')
    c=' g' if d.startswith('DEINER') else (' r' if d.startswith('STOPP') else '')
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
    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }
    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }
    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }
    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }
    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }
    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }
    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }
    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }
    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }
    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }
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
      <div id="s01-vb" class="vb">✋</div>
      <div id="s01-lu" class="lu"></div>
      <div id="s01-gr" class="gr"></div><div id="s01-gh" class="gh"></div><div id="s01-gw" class="gw"></div><div class="gs gsp" style="left:330px;top:1150px">✨</div><div class="gs gsp" style="left:720px;top:1180px">✨</div><div class="gs gsp" style="left:420px;top:820px">✨</div><div class="gs gsp" style="left:660px;top:860px">✨</div><div class="gs gsp" style="left:250px;top:980px">✨</div><div class="gs gsp" style="left:820px;top:1000px">✨</div>
      <div id="s01-sl" class="sl"></div>
      <div class="lp" style="top:1220px"><div id="s01-fq" class="nm y">❓ WELCHER NAME FEHLT?</div></div>
      <div class="lp" style="top:700px"><div id="s01-mt" class="nm">🏝️ MUSCHEL-TAL</div></div>
      <div class="lp" style="top:860px"><div id="s01-fo" class="nm p">👥 = MEINE FOLLOWER</div></div>
      <div class="lp" style="top:1240px"><div id="s01-h1" class="nm y">1 FOLLOWER = 1 HÜTTE 🏠</div></div>
      <div class="lp" style="top:1240px"><div id="s01-h2" class="nm p">👆 ECHTE NAMEN</div></div>
      <div class="lp" style="top:760px"><div id="s01-z1" class="big"><b id="s01-z1n">0</b><i>NAMEN 🏠</i></div></div>
      <div class="lp" style="top:760px"><div id="s01-z2" class="big"><b>489</b><i>AUF DER HAUPT-INSEL 🏝️</i></div></div>
      <div class="lp" style="top:1240px"><div id="s01-sg" class="nm">👀 SCHAU GENAU HIN</div></div>
      <div class="lp" style="top:1240px"><div id="s01-pa1" class="nm">🏰 AM PALAST</div></div>
      <div class="lp" style="top:1240px"><div id="s01-pa2" class="nm">🏖️ AM STRAND</div></div>
      <div class="lp" style="top:1240px"><div id="s01-kk" class="nm">🥥 KOKOS-KÜSTE</div></div>
      <div class="lp" style="top:760px"><div id="s01-k2" class="big"><b>+341</b><i>DIE NEUEN 🥥</i></div></div>
      <div id="s01-fs" class="stp" style="top:820px;color:#1b7fc4;border-color:#1b7fc4">⏩ SCHNELLER</div>
      <div class="lp" style="top:1000px"><div id="s01-m1" class="nm">🏠 HÜTTE AN HÜTTE</div></div>
      <div class="lp" style="top:1160px"><div id="s01-m2" class="nm y">🏷️ NAME AN NAME</div></div>
      <div class="lp" style="top:760px"><div id="s01-m3" class="big"><b>830</b><i>ECHTE MENSCHEN 👥</i></div></div>
      <div class="lp" style="top:700px"><div id="s01-q1" class="nm" style="font-size:92px;color:#7a5a00;box-shadow:0 0 0 8px #ffe14a,0 0 60px rgba(255,225,74,.9),0 14px 36px rgba(0,0,0,.4)">@ ? ? ?</div></div>
      <div class="lp" style="top:1240px"><div id="s01-q2" class="nm y">✨ DER FEHLENDE NAME</div></div>
      <div class="lp" style="top:640px"><div id="s01-n1k" class="big"><b>NR. 1.000</b><i>🏆 DIE GOLDENE HÜTTE</i></div></div>
      <div class="lp" style="top:700px"><div id="s01-z3" class="big"><b>NOCH 170</b><i>BIS ZUR NR. 1.000</i></div></div>
      <div class="lp" style="top:760px"><div id="s01-nf" class="nm p">🔍 NICHT GEFUNDEN?</div></div>
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ DEIN NAME 🏠</div><div id="s01-tap2" class="tap2"></div>
      <div class="lp" style="top:640px"><div id="s01-gt" class="nm p">🤫 GEHEIMTIPP</div></div>
      <div id="s01-ph" class="ph2" style="top:800px;height:780px"><div class="hd">🐚 muscheltal.de</div><div class="sb">🔍 <span id="s01-ty"></span><span class="cu"></span></div><div class="rs" id="s01-rs">🏠 @dein.name<small>📍 Hier wohnst du</small></div><div class="mpb" id="s01-mb"><span>📍</span></div></div>
      <div id="s01-bar" class="bar" style="top:1330px"><div class="tx">830 VON 1.000 🏠</div><div class="tr"><div class="fl2"></div></div></div>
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
      // Hook: „STOPP DAS VIDEO“ ab Bild 0 groß, dann „einer dieser Namen ist deiner.“ Wort für Wort
      D.grp.forEach((ix, g) => {
        const t0 = g === 0 ? 0 : D.ws[ix[0]] - .04;
        tl.set("#s01-p" + g, { opacity: 1 }, t0);
        ix.forEach((i) => {
          if (g === 0) tl.set("#s01-w" + i, { opacity: 1 }, 0);
          else tl.fromTo("#s01-w" + i, { opacity: 0, y: 40, scale: 1.45, rotation: (i % 2 ? 4 : -4) }, { opacity: 1, y: 0, scale: 1, rotation: 0, duration: .2, ease: "back.out(3)" }, D.ws[i] - .05);
        });
      });
      tl.set("#s01-hv", { opacity: 1 }, 0); tl.to(["#s01-hv", "#s01-hk"], { opacity: 0, duration: .2 }, D.hook_end - .2);
      tl.set("#s01-vb", { opacity: 1, scale: 1, rotation: -12 }, 0);
      tl.fromTo("#s01-vb", { scale: 1 }, { scale: 1.2, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .05);
      tl.fromTo("#s01-w" + D.grp[0][0], { scale: 1 }, { scale: 1.14, rotation: -3, duration: .12, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, .05);
      OUT("#s01-vb", D.hook_end);
      // Lupe sucht über die Namen (Hook + „Schau genau hin“)
      const LUPE = (a, b) => { tl.fromTo("#s01-lu", { opacity: 0, scale: .5, left: 300, top: 1150 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2)", immediateRender: false }, a);
        const P = [[700, 1300], [380, 1450], [760, 1050], [520, 1250]]; const d = (b - a - .5) / P.length;
        P.forEach(([x, y], k) => tl.to("#s01-lu", { left: x, top: y, duration: d, ease: "sine.inOut" }, a + .25 + k * d)); OUT("#s01-lu", b); };
      LUPE(.1, D.hook_end); 
      FLASH(D.deiner - .02, .45); SHAKE(D.deiner); BURST(D.deiner, "1000px");
      tl.fromTo("#s01-w" + D.grp[1][D.grp[1].length - 1], { scale: 1 }, { scale: 1.18, rotation: 3, duration: .12, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, D.deiner + .2);
      // offene Frage
      IN("#s01-fq", D.fehlt[0] - .05, { y: 30 }); PULSE("#s01-fq", D.fehlt[0] + .3, 1); OUT("#s01-fq", D.fehlt[1]);
      // Muschel-Tal = Follower
      IN("#s01-mt", D.mt[0] - .05); IN("#s01-fo", D.mt[1] - .05, { y: 30 }); OUT("#s01-mt", D.mt[2]); OUT("#s01-fo", D.mt[2]);
      IN("#s01-h1", D.h1[0] - .05, { y: 30 }); tl.to("#s01-h1", { opacity: 0, duration: .1 }, D.h1[1] - .1);
      FLASH(D.h1[1] - .04, .3); IN("#s01-h2", D.h1[1], { y: 30 }); PULSE("#s01-h2", D.h1[1] + .3, 2); OUT("#s01-h2", D.h1[2]);
      // 830 Namen → 489
      IN("#s01-z1", D.z[0] - .05); COUNT("#s01-z1n", D.z[0], 0, 830, .9); tl.to("#s01-z1", { opacity: 0, duration: .15 }, D.z[2] - .2);
      SLAM("#s01-z2", D.z[2] - .05, 0); FLASH(D.z[2], .3); OUT("#s01-z2", D.z[3]);
      // Schau genau hin
      IN("#s01-sg", D.lu[0], { y: 30 }); OUT("#s01-sg", D.lu[1]); LUPE(D.lu[0] + .1, D.lu[1]);
      IN("#s01-pa1", D.pa[0] - .05, { y: 30 }); tl.to("#s01-pa1", { opacity: 0, duration: .1 }, D.pa[1] - .1); IN("#s01-pa2", D.pa[1] - .02, { y: 30 }); OUT("#s01-pa2", D.pa[2]);
      IN("#s01-kk", D.kk[0] - .05, { y: 30 }); OUT("#s01-kk", D.kk[1]); SLAM("#s01-k2", D.kk[1] - .05, 0); FLASH(D.kk[1], .3); OUT("#s01-k2", D.kk[2]);
      // schneller: Stempel + Tempo-Linien
      SLAM("#s01-fs", D.fast[0] - .03, -6); SHAKE(D.fast[0]); OUT("#s01-fs", D.fast[0] + .9);
      tl.fromTo("#s01-sl", { opacity: 0 }, { opacity: 1, duration: .15, immediateRender: false }, D.fast[0]);
      tl.fromTo("#s01-sl", { rotation: 0, scale: 1 }, { rotation: 8, scale: 1.25, duration: D.fast[1] - D.fast[0], ease: "none", immediateRender: false }, D.fast[0]);
      OUT("#s01-sl", D.fast[1]);
      // Montage: Hütte an Hütte, Name an Name – 830 echte Menschen
      IN("#s01-m1", D.mo[0] - .05, { x: -60 }); IN("#s01-m2", D.mo[1] - .05, { x: 60 });
      tl.to(["#s01-m1", "#s01-m2"], { opacity: 0, duration: .12 }, D.mo[2] - .12);
      SLAM("#s01-m3", D.mo[2] - .05, 0); FLASH(D.mo[2], .35); BURST(D.mo[2], "900px"); PULSE("#s01-m3", D.mo[2] + .3, 1); OUT("#s01-m3", D.mo[3]);
      // goldene Hütte: fehlender Name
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
      GOLD(D.g1[0] + .1, D.g2[2]);
      IN("#s01-q1", D.g1[1] - .05, { y: -30 }); tl.fromTo("#s01-q1", { rotation: -4 }, { rotation: 4, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.g1[1] + .3);
      IN("#s01-q2", D.g1[2] - .05, { y: 30 }); OUT("#s01-q2", D.g1[3] + .1); tl.to("#s01-q1", { opacity: 0, duration: .12 }, D.g2[0] - .1);
      FLASH(D.g2[0] - .02, .6); SHAKE(D.g2[0]); BURST(D.g2[0], "800px");
      tl.fromTo("#s01-n1k", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .28, ease: "back.out(2.2)" }, D.g2[0] - .04);
      tl.to("#s01-n1k", { opacity: 0, duration: .12 }, D.g2[1] - .12); SLAM("#s01-z3", D.g2[1] - .05, 0); OUT("#s01-z3", D.g2[2]);
      // Schluss: nicht gefunden → folgen → dein Name
      IN("#s01-nf", D.nf - .05, { y: 30 });
      tl.fromTo("#s01-fb", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg - .2);
      tl.fromTo("#s01-tap2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.folg + .3);
      tl.to("#s01-tap2", { opacity: 0, duration: .2 }, D.folg + .55);
      tl.to("#s01-fb", { scale: .9, duration: .1, yoyo: true, repeat: 1 }, D.folg + .35);
      tl.to("#s01-fb", { opacity: 0, duration: .12 }, D.folg + .6);
      tl.fromTo("#s01-fb2", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg + .6);
      PULSE("#s01-fb2", D.dein, 1); BURST(D.dein, "1100px"); FLASH(D.dein - .02, .3);
      tl.fromTo("#s01-bar", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, ease: "back.out(2)" }, D.dein + .1);
      tl.fromTo("#s01-bar .fl2", { width: "0%" }, { width: "83%", duration: 1.2, ease: "power2.out" }, D.dein + .2);
      // Geheimtipp: muscheltal.de zeigt, wo du wohnst
      tl.to(["#s01-nf", "#s01-fb2", "#s01-bar"], { opacity: 0, y: -30, duration: .2 }, D.gt[0] - .1);
      SLAM("#s01-gt", D.gt[0] - .03, -4); IN("#s01-ph", D.gt[1] - .15, { y: 60 });
      tl.set("#s01-ty", { textContent: "" }, 0);
      const nm = "dein.name"; for (let k = 1; k <= nm.length; k++) tl.call(() => { document.querySelector("#s01-ty").textContent = nm.slice(0, k); }, null, D.gt[1] + .2 + k * .07);
      IN("#s01-rs", D.gt[2] - .05, { y: 20 }); IN("#s01-mb", D.gt[3] - .1, { y: 20 }); FLASH(D.gt[3], .3);
      tl.fromTo("#s01-mb span", { y: -60 }, { y: 0, duration: .3, ease: "bounce.out", immediateRender: false }, D.gt[3]);
      PULSE("#s01-gt", D.gt[2], 2);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
'''
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🏠✨🔍✨🏠✨🔍'))
html=html.replace('__CW__',CW).replace('__SP__',SP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
