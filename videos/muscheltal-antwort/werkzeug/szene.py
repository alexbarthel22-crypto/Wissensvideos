#!/usr/bin/env python3
"""Antwort-Serie „Wo wohne ich?“: scenes/s01.html aus timings.json (Kommentar-Blase, Lupe, ❌, Auflösung Hütte, CTA).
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
A=json.loads((P/'script.json').read_text())['antwort']
D=dict(k1=[st('L1'),w('L1','wo'),w('L1','pass')],k2=[w('L2','echter'),w('L2','850')],k3=[st('L3'),w('L3','dein')],
 k4=[L['L4']['words'][0]['start'],w('L4','nein'),L['L4']['words'][2]['start'],w('L4','nicht')],k5=[w('L5','kokos')],
 k6=[st('L6'),w('L6','hinten')],k7=[w('L7','deine'),w('L7','einwohner')],k8=[st('L8'),w('L8','nicht'),w('L8','kommentier')],
 ends={i:en(i) for i in L},end=max(en(i) for i in L))
html=r"""<template>
__CSS__
  <style>
    .rb { position:absolute; left:110px; width:860px; top:1380px; padding:26px 36px 30px; border-radius:36px; background:#fff; box-shadow:0 0 0 6px rgba(255,255,255,.4), 0 24px 60px rgba(0,0,0,.45); color:#161823; opacity:0; }
    .rb .hd { font:700 34px Inter,Arial,sans-serif; color:#8a8b91; white-space:nowrap; }
    .rb .hd b { color:#fe2c55; }
    .rb .tx { margin-top:8px; font:800 64px/1.15 Inter,Arial,sans-serif; white-space:nowrap; }
    .rb::after { content:""; position:absolute; left:80px; bottom:-26px; border:16px solid transparent; border-top:20px solid #fff; }
    .pl2 { position:absolute; left:50%; transform:translateX(-50%); padding:14px 40px 20px; border-radius:50px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffe14a, 0 14px 34px rgba(0,0,0,.4); opacity:0; }
    .xx { position:absolute; left:50%; top:900px; width:300px; margin-left:-150px; text-align:center; font:400 260px/1 "Lilita One",sans-serif; color:#fe2c55; text-shadow:0 0 0 #fff, 0 8px 0 rgba(0,0,0,.3), 0 0 40px rgba(254,44,85,.7); opacity:0; }
    .vg { position:absolute; inset:0; background:radial-gradient(circle at 50% 52%, rgba(0,0,0,0) 18%, rgba(0,0,0,.72) 55%); opacity:0; }
    .ex2 { position:absolute; left:50%; top:760px; transform:translateX(-50%); font:400 220px/1 "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 8px 0 rgba(0,0,0,.3), 0 0 50px rgba(255,225,74,.8); opacity:0; }
    .hw { position:absolute; left:50%; top:1300px; transform:translateX(-50%); padding:16px 46px 22px; border-radius:60px; background:#fe2c55; color:#fff; font:400 76px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 0 70px rgba(254,44,85,.8), 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .ch { position:absolute; left:0; right:0; top:1440px; text-align:center; opacity:0; }
    .ch span { display:inline-block; margin:0 10px; padding:10px 28px 14px; border-radius:40px; background:#fff; color:#2a1b12; font:400 52px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; }
    .cta2 { position:absolute; left:80px; width:920px; top:1460px; height:150px; border-radius:44px; background:linear-gradient(135deg,#fe2c55,#ff7a45); color:#fff; font:400 54px/150px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 0 70px rgba(254,44,85,.7), 0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .ps { position:absolute; left:50%; top:1250px; transform:translateX(-50%); padding:14px 40px 20px; border-radius:50px; background:#14102a; color:#fff; font:400 62px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffe14a, 0 14px 34px rgba(0,0,0,.4); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-vg" class="vg"></div>
      <div id="s01-fl" class="fl"></div>
      __SP__
      <div id="s01-rb" class="rb"><div class="hd">💬 Antwort auf <b>@__NAME__</b></div><div class="tx">wo wohne ich?? 😭</div></div>
      <div id="s01-n8" class="pl2" style="top:1440px">🪧 850+ ECHTE NAMEN</div>
      <div id="s01-lu" class="lu" style="left:300px;top:1100px"></div>
      <div id="s01-x1" class="xx">❌</div><div id="s01-x2" class="xx">❌</div>
      <div id="s01-kk" class="pl2" style="top:1440px">🥥 KOKOS-KÜSTE</div>
      <div id="s01-e6" class="ex2">❗</div>
      <div id="s01-rg" class="rg" style="top:1060px;width:440px;height:440px;margin:-220px 0 0 -220px"></div>
      <div id="s01-hw" class="hw">📍 HIER WOHNST DU</div>
      <div id="s01-ch" class="ch"><span>🪪 Einwohner Nr. __NR__</span></div>
      <div id="s01-ps" class="ps">⏸️ PAUSIER &amp; SUCH DICH</div>
      <div id="s01-ct" class="cta2">💬 KOMMENTIER DEINEN NAMEN</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__, E = D.ends;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, x: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, duration: .18, ease: "power2.in" }, t - .18);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      // Hook: Kommentar-Blase ab Bild 0
      tl.set("#s01-rb", { opacity: 1 }, 0); tl.fromTo("#s01-rb", { scale: 1.12, rotation: -3 }, { scale: 1, rotation: -2, duration: .3, ease: "back.out(3)" }, 0);
      PULSE("#s01-rb", D.k1[1], 1); tl.fromTo("#s01-rb", { x: 0 }, { x: 10, duration: .05, yoyo: true, repeat: 5, immediateRender: false }, D.k1[2]);
      OUT("#s01-rb", E.L1 + .15);
      IN("#s01-n8", D.k2[0] - .05, { y: 40 }); PULSE("#s01-n8", D.k2[1], 2); OUT("#s01-n8", E.L2 + .15);
      // Lupe gleitet über die Namen
      tl.fromTo("#s01-lu", { opacity: 0, left: "260px", top: "1150px" }, { opacity: 1, duration: .25 }, D.k3[0]);
      tl.to("#s01-lu", { left: "800px", top: "950px", duration: 1.4, ease: "sine.inOut" }, D.k3[0] + .2);
      tl.to("#s01-lu", { left: "420px", top: "1250px", duration: 1.2, ease: "sine.inOut" }, D.k3[0] + 1.6);
      OUT("#s01-lu", E.L3 + .1);
      // Hier? Nein.
      SLAM("#s01-x1", D.k4[1] - .03); SHAKE(D.k4[1]); OUT("#s01-x1", D.k4[2] - .02);
      SLAM("#s01-x2", D.k4[3] - .03); SHAKE(D.k4[3]); OUT("#s01-x2", E.L4 + .15);
      IN("#s01-kk", D.k5[0] - .05, { y: 40 }); OUT("#s01-kk", E.L5 + .1);
      // Moment … da hinten!
      tl.fromTo("#s01-vg", { opacity: 0 }, { opacity: 1, duration: .5 }, D.k6[0]); tl.to("#s01-vg", { opacity: 0, duration: .4 }, E.L6 + .2);
      SLAM("#s01-e6", D.k6[1] - .05); FLASH(D.k6[1], .3); OUT("#s01-e6", E.L6 + .15);
      // Auflösung
      tl.fromTo("#s01-rg", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }, D.k7[0] - .1); PULSE("#s01-rg", D.k7[0] + .3, 3);
      SLAM("#s01-hw", D.k7[0] - .05); FLASH(D.k7[0], .4); BURST(D.k7[0], "1100px");
      IN("#s01-ch", D.k7[1] - .05, { y: 30 }); OUT(["#s01-rg", "#s01-hw", "#s01-ch"], E.L7 + .15);
      // CTA
      IN("#s01-ps", D.k8[0] - .05, { y: 40 }); OUT("#s01-ps", D.k8[2] - .1);
      IN("#s01-ct", D.k8[2] - .1, { y: 40 }); BURST(D.k8[2], "1500px");
      tl.fromTo("#s01-ct", { scale: 1 }, { scale: 1.06, duration: .32, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.k8[2] + .35);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🏠✨📍✨🏠✨📍'))
html=html.replace('__CSS__',CSS).replace('__SP__',SP).replace('__NAME__',A['name']).replace('__NR__',str(A['nr'])).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
