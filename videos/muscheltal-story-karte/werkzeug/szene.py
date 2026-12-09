#!/usr/bin/env python3
"""Story „Die Karte erklärt“: scenes/s01.html aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'

D=dict(L={k:[st(k),en(k)] for k in L},hp=w('L2','haupt'),mp=w('L3','muschel'),ko=w('L4','kokos-'),kn=w('L4','kokosn'),wh=w('L5','winter'),dz=w('L5','dezember'),ne=w('L6','nebel'),gi=w('L6','geheime'),z850=w('L7','928'),t1k=w('L7','1.000'),sp=w('L7','spiel'),bald=w('L7','bald'),web=[st('L8'),w('L8','namen'),w('L8','hütte'),w('L8','bevor'),en('L8')],fo=w('L9','folg'),ein=w('L9','ein!'),end=en('L9'))
html=r"""<template>
__CSS__
  <style>
    .tg { position:absolute; left:50%; top:1500px; transform:translateX(-50%); white-space:nowrap; padding:16px 46px 22px; border-radius:999px; background:rgba(10,20,45,.82); color:#fff; font:400 70px "Lilita One",sans-serif; box-shadow:0 0 0 5px rgba(255,255,255,.85), 0 16px 40px rgba(0,0,0,.45); opacity:0; }
    .tg small { display:block; text-align:center; font-size:44px; color:#ffe14a; margin-top:2px; }
    .pg { position:absolute; left:90px; right:90px; top:1180px; padding:30px 40px 36px; border-radius:40px; background:rgba(10,20,45,.86); box-shadow:0 0 0 5px #ffe14a, 0 20px 50px rgba(0,0,0,.5); color:#fff; font:400 64px "Lilita One",sans-serif; text-align:center; opacity:0; }
    .pg .bb { position:relative; height:54px; margin-top:18px; border-radius:30px; background:rgba(255,255,255,.18); overflow:hidden; }
    .pg .bf { position:absolute; left:0; top:0; bottom:0; width:0; border-radius:30px; background:linear-gradient(90deg,#2fd27a,#ffe14a); }
    .pg .n { color:#ffe14a; }
    .gm { position:absolute; left:50%; top:930px; transform:translateX(-50%) rotate(-5deg); white-space:nowrap; padding:20px 52px 28px; border-radius:36px; background:linear-gradient(135deg,#ff2d6f,#ff8a3c); color:#fff; font:400 92px "Lilita One",sans-serif; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(255,60,100,.7), 0 18px 44px rgba(0,0,0,.45); opacity:0; }
    .ft { position:absolute; left:0; right:0; top:1560px; text-align:center; font:400 54px "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 0 rgba(0,0,0,.3),0 8px 24px rgba(0,0,0,.5); opacity:0; }
    .ctab { position:absolute; left:110px; right:110px; top:1460px; height:150px; border-radius:40px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 70px/150px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(31,196,107,.7), 0 18px 44px rgba(0,0,0,.45); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-fl" class="fl"></div>
      <div id="s01-hv" class="hv" style="opacity:1;height:700px"></div>
      <div id="s01-t0" class="tg">🗺️ DIE KARTE<small>muscheltal.de</small></div>
      <div id="s01-t1" class="tg">🐚 HAUPT-INSEL<small>506 Hütten · 506 Namen</small></div>
      <div id="s01-t2" class="tg">👑 MUSCHELPALAST</div>
      <div id="s01-t3" class="tg">🥥 KOKOS-KÜSTE<small>Häuser = Kokosnüsse</small></div>
      <div id="s01-t4" class="tg">🎄 WINTER-HERZ<small>nur im Dezember</small></div>
      <div id="s01-t5" class="tg">☁️ ??? · GEHEIM<small>ab 2.001 · 5.001 · 10.001 Followern</small></div>
      <div id="s01-pg" class="pg"><span class="n" id="s01-pn">0</span> / 1.000 Bewohner<div class="bb"><div class="bf" id="s01-bf"></div></div></div>
      <div id="s01-gm" class="gm">🎮 SPIEL AB 1.000</div>
      <div id="s01-bd" class="stp" style="top:600px">BALD! 🚀</div>
      <div id="s01-fb" class="ctab">➕ FOLGEN = EINZIEHEN 🏠</div>
      <div id="s01-ph" class="ph2" style="top:560px;height:780px"><div class="hd">🐚 muscheltal.de</div><div class="sb">🔍 <span id="s01-ty"></span><span class="cu"></span></div><div class="rs" id="s01-rs">🏠 @dein.name<small>📍 Deine Hütte</small></div><div class="mpb" id="s01-mb"><span>📍</span></div></div>
      <div id="s01-vs" class="gm" style="top:1380px;font-size:66px">⏳ VOR DEM SPIEL-START!</div>
      <div id="s01-ft" class="ft" style="top:1580px">🔍 muscheltal.de · Namen eingeben</div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t) => tl.fromTo(s, { opacity: 0, scale: .6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, scale: .8, y: -20, duration: .2, ease: "power2.in" }, t - .2);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .2, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      tl.set("#s01-t0", { opacity: 1 }, 0); tl.fromTo("#s01-t0", { scale: 1.4 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, 0); OUT("#s01-t0", D.L.L2[0]);
      const T = [["#s01-t1", D.hp, D.L.L3[0]], ["#s01-t2", D.mp, D.L.L4[0]], ["#s01-t3", D.ko, D.L.L5[0]], ["#s01-t4", D.wh, D.L.L6[0]], ["#s01-t5", D.ne, D.L.L7[0]]];
      T.forEach(([s, a, b]) => { IN(s, a - .05); OUT(s, b); });
      FLASH(D.mp, .25); FLASH(D.kn, .2); FLASH(D.wh, .25);
      // Fortschritt 853 / 1.000
      IN("#s01-pg", D.L.L7[0] + .3);
      const cnt = { v: 0 }; tl.fromTo(cnt, { v: 0 }, { v: 928, duration: 1.1, ease: "power2.out", onUpdate: () => { document.querySelector("#s01-pn").textContent = Math.round(cnt.v); } }, D.L.L7[0] + .4);
      tl.fromTo("#s01-bf", { width: "0%" }, { width: "92.8%", duration: 1.1, ease: "power2.out" }, D.L.L7[0] + .4);
      SLAM("#s01-gm", D.t1k - .05); FLASH(D.t1k, .35); SHAKE(D.t1k); BURST(D.t1k, "950px");
      tl.fromTo("#s01-gm", { scale: 1 }, { scale: 1.07, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.t1k + .3);
      tl.fromTo("#s01-bd", { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, D.bald - .05); SHAKE(D.bald);
      OUT("#s01-gm", D.L.L8[0]); OUT("#s01-bd", D.L.L8[0]); OUT("#s01-pg", D.L.L8[0]);
      IN("#s01-ph", D.web[0] - .05); IN("#s01-ft", D.web[0] + .1);
      tl.set("#s01-ty", { textContent: "" }, 0);
      const nm = "dein.name"; for (let k = 1; k <= nm.length; k++) tl.call(() => { document.querySelector("#s01-ty").textContent = nm.slice(0, k); }, null, D.web[1] - .55 + k * .06);
      IN("#s01-rs", D.web[1] + .1); IN("#s01-mb", D.web[2] - .1); FLASH(D.web[2], .3); BURST(D.web[2], "1150px");
      tl.fromTo("#s01-mb span", { y: -60 }, { y: 0, duration: .3, ease: "bounce.out", immediateRender: false }, D.web[2]);
      IN("#s01-vs", D.web[3] - .05);
      OUT("#s01-ph", D.L.L9[0]); OUT("#s01-ft", D.L.L9[0]); OUT("#s01-vs", D.L.L9[0]);
      SLAM("#s01-fb", D.fo - .05); BURST(D.ein, "1500px"); FLASH(D.ein, .25);
      tl.fromTo("#s01-fb", { scale: 1 }, { scale: 1.07, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.ein);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🏠✨🎮✨🚀✨🐚'))
html=html.replace('__CSS__',CSS).replace('__SP__',SP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
