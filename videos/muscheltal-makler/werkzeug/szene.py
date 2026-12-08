#!/usr/bin/env python3
"""Makler-Parodie: scenes/s01.html aus timings.json (Exposé-Karten, Stempel, Vertrag, Haken, Handy-CTA).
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
CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'
D=dict(k1=[w('L1','kostet'),w('L1','keinen'),w('L1','klick')],k2=[st('L2'),w('L2','ende')],
 k3=[w('L3','muschel'),w('L3','follower')],k4=[st('L4'),w('L4','pfahl'),w('L4','stroh'),w('L4','namens')],
 k5=[w('L5','traumhaft'),w('L5','palast')],k6=[w('L6','pizza'),w('L6','boba'),w('L6','kiosk'),w('L6','steinofen'),w('L6','bäckerei')],
 k7=[w('L7','strandbar')],k8=[w('L8','850'),w('L8','persönlich')],k9=[w('L9','haupt'),w('L9','ausgebucht')],
 k10=[w('L10','neubau'),w('L10','objekte'),w('L10','kokosnüssen')],k11=[w('L11','ein'),w('L11','keine')],
 k12=[st('L12'),w('L12','entfolgt'),w('L12','ausziehen')],k13=[w('L13','beste'),w('L13','1.000'),w('L13','spiel'),w('L13','freigeschaltet'),w('L13','zugreifen')],
 k14=[st('L14'),w('L14','vorschau'),w('L14','namen'),w('L14','hütte')],ends={i:en(i) for i in L},end=max(en(i) for i in L))
html=r"""<template>
__CSS__
  <style>
    .lo { position:absolute; left:0; right:0; bottom:0; height:1250px; background:linear-gradient(rgba(5,8,30,0),rgba(5,8,30,.35) 45%,rgba(5,8,30,.6)); opacity:0; }
    .ex { position:absolute; left:240px; width:600px; top:830px; padding:18px 24px 22px; border-radius:34px; background:linear-gradient(160deg,#fffaf0,#f3e6c8); border:6px solid #c9a24a; box-shadow:0 0 0 4px #fffaf0, 0 30px 70px rgba(0,0,0,.5); text-align:center; color:#2a1b12; opacity:0; }
    .ex .kl { font:800 34px Inter,Arial,sans-serif; letter-spacing:.35em; color:#a07d2c; }
    .ex .tt { font:italic 700 78px/1.05 Georgia,"Times New Roman",serif; margin:14px 0 6px; }
    .ex .st { font:700 40px Inter,Arial,sans-serif; color:#6b5a3e; }
    .ex .ln { height:4px; margin:22px 80px; background:linear-gradient(90deg,rgba(201,162,74,0),#c9a24a,rgba(201,162,74,0)); }
    .ex .rw { display:flex; justify-content:space-between; font:700 44px Inter,Arial,sans-serif; padding:6px 30px; }
    .pt { position:absolute; left:50%; top:1040px; width:700px; margin-left:-350px; text-align:center; padding:10px 0 32px; border-radius:60px; background:linear-gradient(135deg,#fe2c55,#ff7a45); color:#fff; font:400 290px/1 "Lilita One",sans-serif; box-shadow:0 0 0 12px #ffe14a, 0 0 120px rgba(255,225,74,.9), 0 24px 60px rgba(0,0,0,.5); text-shadow:0 10px 0 rgba(0,0,0,.25); white-space:nowrap; opacity:0; }
    .ex .old { position:relative; display:inline-block; font:400 84px/1.1 "Lilita One",sans-serif; color:#6b5a3e; }
    .ex .old::after { content:""; position:absolute; left:-14px; right:-14px; top:52%; height:14px; border-radius:7px; background:#fe2c55; transform:rotate(-8deg) scaleX(var(--x,0)); transform-origin:0 50%; }
    .ck { position:absolute; left:50%; top:1480px; transform:translateX(-50%); padding:16px 44px 22px; border-radius:60px; background:#ffe14a; color:#2a1b12; font:400 76px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #fff, 0 0 60px rgba(255,225,74,.8), 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .hk { position:absolute; left:50%; top:1180px; transform:translateX(-50%) rotate(-4deg); padding:18px 44px 24px; border-radius:26px; background:#14102a; color:#fff; font:400 70px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffe14a, 0 16px 40px rgba(0,0,0,.45); opacity:0; }
    .bd { position:absolute; left:50%; top:1250px; transform:translateX(-50%); padding:16px 44px 22px; border-radius:60px; background:linear-gradient(135deg,#c9a24a,#ffe08a,#c9a24a); color:#2a1b12; font:400 62px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff, 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .fs { position:absolute; left:110px; width:860px; top:1400px; text-align:center; padding:20px 24px 24px; border-radius:34px; background:rgba(255,250,240,.96); border:6px solid #c9a24a; box-shadow:0 26px 60px rgba(0,0,0,.45); color:#2a1b12; opacity:0; }
    .fs .kl { font:800 32px Inter,Arial,sans-serif; letter-spacing:.3em; color:#a07d2c; text-align:center; margin-bottom:10px; }
    .fs .it { display:inline-block; margin:4px 14px; font:400 52px/1.3 "Lilita One",sans-serif; opacity:0; white-space:nowrap; }
    .fs .it b { color:#3fc35a; font-weight:400; }
    .pl { display:inline-block; margin:12px 10px; padding:12px 34px 18px; border-radius:50px; background:#fff; color:#2a1b12; font:400 62px "Lilita One",sans-serif; box-shadow:0 0 0 6px #ffe14a, 0 12px 30px rgba(0,0,0,.4); white-space:nowrap; opacity:0; }
    .pw { position:absolute; left:40px; right:40px; text-align:center; }
    .stars { font-size:74px; letter-spacing:.1em; filter:drop-shadow(0 4px 10px rgba(0,0,0,.5)); opacity:0; }
    .sm { position:absolute; left:50%; padding:14px 50px 22px; border-radius:24px; border:12px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.93); font:400 112px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-9deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.45); opacity:0; }
    .sm.g { border-color:#2fa84a; color:#2fa84a; font-size:84px; transform:translateX(-50%) rotate(6deg); }
    .vt { position:absolute; left:150px; width:780px; top:880px; padding:28px 56px 36px; border-radius:30px; background:#fffaf0; border:6px solid #2a1b12; box-shadow:0 30px 70px rgba(0,0,0,.5); color:#2a1b12; opacity:0; }
    .vt .kl { font:italic 700 60px Georgia,serif; text-align:center; border-bottom:4px solid #2a1b12; padding-bottom:14px; margin-bottom:18px; }
    .vt .rw { display:flex; justify-content:space-between; gap:30px; font:400 64px/1.5 "Lilita One",sans-serif; opacity:0; }
    .vt .rw b { color:#fe2c55; font-weight:400; }
    .vt .sig { margin-top:18px; font:italic 700 46px Georgia,serif; color:#6b5a3e; text-align:right; }
    .wn { position:absolute; left:60px; right:60px; top:860px; text-align:center; opacity:0; }
    .wn b { display:inline-block; white-space:nowrap; padding:14px 44px 26px; border-radius:36px; background:rgba(12,10,28,.85); font:400 112px/1 "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 8px 0 rgba(0,0,0,.3), 0 0 50px rgba(255,225,74,.6); }
    .wn i { display:inline-block; margin-top:26px; padding:18px 40px 24px; border-radius:30px; background:#fe2c55; color:#fff; font:400 66px "Lilita One",sans-serif; font-style:normal; box-shadow:0 0 0 7px #fff, 0 0 60px rgba(254,44,85,.8); white-space:nowrap; }
    .bx { position:absolute; left:820px; top:1380px; font-size:150px; opacity:0; filter:drop-shadow(0 10px 20px rgba(0,0,0,.5)); }
    .cta { position:absolute; left:90px; width:900px; white-space:nowrap; top:1580px; height:100px; border-radius:40px; background:linear-gradient(135deg,#c9a24a,#ffe08a,#c9a24a); color:#2a1b12; font:400 50px/100px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 0 0 7px #fff, 0 0 60px rgba(255,225,74,.7), 0 16px 40px rgba(0,0,0,.4); }
    .spp { position:absolute; left:160px; width:760px; top:640px; height:920px; border-radius:56px; overflow:hidden; background:#fff8e7; box-shadow:0 0 0 12px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; }
    .spp img { position:absolute; left:0; top:0; width:760px; }
    .spp .zr { position:absolute; left:30px; right:30px; top:438px; height:390px; border-radius:40px; border:10px solid #ffe14a; box-shadow:0 0 40px #ffe14a; opacity:0; }
    .vs { position:absolute; left:50%; top:590px; transform:translateX(-50%) rotate(-3deg); padding:12px 36px 18px; border-radius:40px; background:#fe2c55; color:#fff; font:400 52px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff, 0 12px 30px rgba(0,0,0,.4); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-lo" class="lo"></div>
      <div id="s01-fl" class="fl"></div>
      __SP__
      <div id="s01-ry" class="gr" style="top:1200px"></div>
      <div id="s01-ex" class="ex"><div class="kl" style="letter-spacing:.12em;white-space:nowrap;font-size:34px">🏝️ HÜTTE MIT MEERBLICK</div><div class="old">999.999 €</div></div>
      <div id="s01-pt" class="pt">0 €</div>
      <div id="s01-ck" class="ck">👆 NUR 1 KLICK</div>
      <div id="s01-hk" class="hk">🎁 DAS BESTE KOMMT AM ENDE…</div>
      <div id="s01-bd" class="bd">★ EXKLUSIV FÜR FOLLOWER ★</div>
      <div id="s01-fs" class="fs"><div class="kl">AUSSTATTUNG</div><div class="it" id="s01-f0">🏠 Pfahlhütte <b>✓</b></div><div class="it" id="s01-f1">🌾 Strohdach <b>✓</b></div><div class="it" id="s01-f2">🪧 Namensschild <b>✓</b></div></div>
      <div class="pw" style="top:1080px"><div id="s01-la" class="pl" style="box-shadow:0 0 0 6px #3fc35a,0 12px 30px rgba(0,0,0,.4)">📍 LAGE: TRAUMHAFT</div><div id="s01-ss" class="stars">⭐⭐⭐⭐⭐</div><div id="s01-pa" class="pl">🏰 fußläufig zum Palast</div></div>
      <div class="pw" style="top:1080px"><div id="s01-k0" class="pl">🍕 Pizza</div><div id="s01-k1" class="pl">🧋 Boba</div><div id="s01-k2" class="pl">🛒 Kiosk</div><div id="s01-k3" class="pl">🥖 Steinofen-Bäckerei</div></div>
      <div class="pw" style="top:1250px"><div id="s01-sb" class="pl" style="font-size:84px">🍹 Strandbar</div></div>
      <div class="lp" style="top:900px"><div id="s01-n8" class="big"><b>850+</b><i style="font-size:58px">HANDVERLESENE NACHBARN</i></div></div>
      <div id="s01-ab" class="sm" style="top:1000px">AUSGEBUCHT</div>
      <div id="s01-hi" class="pl" style="position:absolute;left:50%;top:780px;transform:translateX(-50%)">🏝️ Haupt-Insel = OG-Gebiet</div>
      <div id="s01-nb" class="sm g" style="top:880px">🥥 NEUBAU · FREI!</div>
      <div class="pw" style="top:1300px"><div id="s01-kk" class="pl">🥥 Häuser aus Kokosnüssen</div></div>
      <div id="s01-vt" class="vt"><div class="kl">Mietvertrag</div><div class="rw" id="s01-v0"><span>Miete:</span><b>1 Follow</b></div><div class="rw" id="s01-v1"><span>Kaution:</span><b>0 €</b></div><div class="sig">✍️ Dein Makler</div></div>
      <div id="s01-wn" class="wn"><b>⚠️ DER HAKEN</b><i>ENTFOLGT = AUSZIEHEN</i></div>
      <div id="s01-bx" class="bx">📦</div>
      <div class="lp" style="top:860px"><div id="s01-n1" class="big"><b>1.000</b><i style="font-size:56px">BEWOHNER = 🎮 SPIEL STARTET</i></div></div>
      <div id="s01-zg" class="ck" style="top:1330px">🔨 SCHNELL ZUGREIFEN!</div>
      <div id="s01-ph" class="spp"><img id="s01-ia" src="assets/sperre_a.jpg"><img id="s01-ib" src="assets/sperre_b.jpg"><div id="s01-zr" class="zr"></div></div>
      <div id="s01-vs" class="vs">👀 VORSCHAU · SPERRSEITE</div>
      <div id="s01-tp" class="tap2" style="left:680px;top:1306px"></div>
      <div id="s01-sg" class="sm" style="top:760px;font-size:96px">🎮 SPIEL AB 1.000!</div>
      <div id="s01-ct" class="cta">🔍 muscheltal.de · Namen eingeben</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, duration: .18, ease: "power2.in" }, t - .18);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      const E = D.ends;
      tl.set("#s01-fl", { opacity: 0 }, 0); tl.set("#s01-lo", { opacity: 1 }, 0);
      // Hook ab Bild 0: Riesen-0 € über dem Sonnenuntergang, alter Preis wird durchgestrichen
      tl.set(["#s01-ex", "#s01-pt", "#s01-ry"], { opacity: 1 }, 0);
      tl.fromTo("#s01-ry", { rotation: 0 }, { rotation: 60, duration: 5, ease: "none" }, 0);
      tl.fromTo("#s01-ex .old", { "--x": 0 }, { "--x": 1, duration: .25, ease: "power2.out" }, .35);
      tl.fromTo("#s01-pt", { scale: 1.6, rotation: -14 }, { scale: 1, rotation: -4, duration: .3, ease: "back.out(3)" }, 0);
      tl.fromTo("#s01-pt", { scale: 1 }, { scale: 1.07, duration: .28, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .4);
      BURST(.05, "1200px"); FLASH(D.k1[1], .45); SHAKE(D.k1[1]); BURST(D.k1[1], "1200px");
      tl.fromTo("#s01-pt", { scale: 1.35, rotation: 6 }, { scale: 1, rotation: -4, duration: .25, ease: "back.out(3)", immediateRender: false }, D.k1[1]);
      SLAM("#s01-ck", D.k1[2] - .05); BURST(D.k1[2], "1500px");
      OUT(["#s01-ex", "#s01-pt", "#s01-ck", "#s01-ry"], E.L1 + .2);
      IN("#s01-hk", D.k2[0], { y: 40 }); PULSE("#s01-hk", D.k2[1], 3); BURST(D.k2[1], "1220px"); OUT("#s01-hk", E.L2 + .2);
      IN("#s01-bd", D.k3[0]); PULSE("#s01-bd", D.k3[1], 2); OUT("#s01-bd", E.L3 + .2);
      IN("#s01-fs", D.k4[1] - .1, { y: 60 }); [1, 2, 3].forEach(i => IN("#s01-f" + (i - 1), D.k4[i], { y: 30 })); OUT("#s01-fs", E.L4 + .2);
      IN("#s01-la", D.k5[0] - .05); tl.fromTo("#s01-ss", { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(3)" }, D.k5[0] + .25); IN("#s01-pa", D.k5[1] - .05);
      OUT(["#s01-la", "#s01-ss", "#s01-pa"], E.L5 + .2);
      [0, 1, 2].forEach(i => IN("#s01-k" + i, D.k6[i] - .05, { y: 40 })); OUT(["#s01-k0", "#s01-k1", "#s01-k2"], D.k6[4] - .05); IN("#s01-k3", D.k6[4], { y: 40 }); OUT("#s01-k3", E.L6 + .2);
      IN("#s01-sb", D.k7[0] - .05); tl.fromTo("#s01-sb", { rotation: -3 }, { rotation: 3, duration: .4, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.k7[0] + .3); OUT("#s01-sb", E.L7 + .2);
      SLAM("#s01-n8", D.k8[0] - .05); FLASH(D.k8[0], .3); PULSE("#s01-n8", D.k8[1], 1); OUT("#s01-n8", E.L8 + .2);
      IN("#s01-hi", D.k9[0] - .05); tl.fromTo("#s01-ab", { opacity: 0, scale: 3 }, { opacity: 1, scale: 1, duration: .2, ease: "back.out(2)" }, D.k9[1]); SHAKE(D.k9[1]); OUT(["#s01-hi", "#s01-ab"], E.L9 + .2);
      tl.fromTo("#s01-nb", { opacity: 0, scale: 3 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2)" }, D.k10[0]); FLASH(D.k10[0], .25); PULSE("#s01-nb", D.k10[1], 2);
      IN("#s01-kk", D.k10[2] - .1, { y: 40 }); BURST(D.k10[2], "1350px"); OUT(["#s01-nb", "#s01-kk"], E.L10 + .2);
      IN("#s01-vt", D.k11[0] - .5, { y: 80 }); IN("#s01-v0", D.k11[0] - .05, { y: 30 }); IN("#s01-v1", D.k11[1] - .05, { y: 30 }); OUT("#s01-vt", E.L11 + .2);
      SLAM("#s01-wn", D.k12[0]); tl.set("#s01-wn i", { opacity: 0 }, 0); tl.fromTo("#s01-wn i", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)", immediateRender: false }, D.k12[1] - .05);
      FLASH(D.k12[2], .4); SHAKE(D.k12[2]); tl.fromTo("#s01-bx", { opacity: 0, x: 300, rotation: 30 }, { opacity: 1, x: 0, rotation: -8, duration: .35, ease: "back.out(2)" }, D.k12[2]);
      OUT(["#s01-wn", "#s01-bx"], E.L12 + .2);
      // Vorschau Sperrseite
      IN("#s01-ph", D.k14[0] - .05, { y: 100 }); tl.set("#s01-ib", { opacity: 0 }, 0);
      SLAM("#s01-vs", D.k14[1] - .05); FLASH(D.k14[1], .25);
      tl.fromTo("#s01-tp", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: .15 }, D.k14[2] + .1); tl.to("#s01-tp", { opacity: 0, duration: .15 }, D.k14[2] + .45);
      tl.to("#s01-ib", { opacity: 1, duration: .2 }, D.k14[2] + .5);
      tl.fromTo("#s01-ib", { y: 0 }, { y: -560, duration: .9, ease: "power2.inOut" }, D.k14[2] + .7);
      BURST(D.k14[3], "1150px");
      // Das Beste: Spiel ab 1.000
      tl.to("#s01-ib", { y: -1230, duration: .7, ease: "power2.inOut" }, D.k13[0] - .2);
      tl.fromTo("#s01-zr", { opacity: 0 }, { opacity: 1, duration: .2 }, D.k13[1] - .1); PULSE("#s01-zr", D.k13[1], 3);
      SLAM("#s01-sg", D.k13[2] - .05); FLASH(D.k13[3], .4); SHAKE(D.k13[3]); BURST(D.k13[3], "860px");
      tl.to("#s01-vs", { opacity: 0, duration: .2 }, D.k13[0]);
      IN("#s01-ct", D.k13[4] - .15, { y: 30 });
      tl.fromTo("#s01-ct", { scale: 1 }, { scale: 1.06, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.k13[4] + .3);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('💰✨💸🏠💰✨💸🏠'))
html=html.replace('__CSS__',CSS).replace('__SP__',SP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
