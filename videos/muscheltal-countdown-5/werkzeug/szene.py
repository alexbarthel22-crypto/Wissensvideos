#!/usr/bin/env python3
"""„Countdown – noch 5 Tage“: scenes/s01.html aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .glk { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'

CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .glk { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'
import csv,random
R=[r['name'] for r in csv.DictReader(open(P.parent.parent/'muscheltal/daten/einwohner.csv'))]
rnd=random.Random(23)
HELP='const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .6, y: 40 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);\n      const OUT = (s, t) => tl.to(s, { opacity: 0, scale: .85, y: -20, duration: .2, ease: "power2.in" }, t - .2);\n      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .24, ease: "back.out(2.5)" }, t);\n      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .25, immediateRender: false }, t);\n      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.06, duration: .25, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);\n      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {\n        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);\n        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });\n      const FIRE = (f, t) => { for (let k = 0; k < 18; k++) { const a = k / 18 * Math.PI * 2, r = 200 + (k % 3) * 45;\n        tl.fromTo("#s01-fw" + f + "_" + k, { opacity: 1, x: 0, y: 0, scale: 1.2 }, { x: Math.cos(a) * r, y: Math.sin(a) * r + 40, scale: .3, opacity: 0, duration: 1.1, ease: "power2.out", immediateRender: false }, t); } };\n      const CNT = (sel, a, b, t, d) => { const o = { v: a }; tl.fromTo(o, { v: a }, { v: b, duration: d, ease: "power2.out", immediateRender: false, onUpdate: () => { document.querySelector(sel).textContent = Math.round(o.v).toLocaleString("de-DE"); } }, t); };\n      const REEL = (id, t0, t1) => { const n = document.querySelectorAll("#" + id + " div").length; tl.fromTo("#" + id, { y: 0 }, { y: -(n - 1) * 74, duration: t1 - t0, ease: "power3.out" }, t0); };\n      '
BASE='    .bgx { position:absolute; inset:0; background:radial-gradient(circle at 50% 30%,#1aa3a8 0,#0b6f86 40%,#07405e 75%,#052a44 100%); }\n    .tpalm { position:absolute; font-size:620px; line-height:1; filter:brightness(0); opacity:.16; }\n    .twv { position:absolute; left:-200px; right:-200px; height:260px; border-radius:50%; background:rgba(255,255,255,.05); }\n    .tsun { position:absolute; left:50%; top:330px; width:900px; height:900px; margin-left:-450px; border-radius:50%; background:radial-gradient(rgba(255,214,120,.22),rgba(255,214,120,0) 65%); }\n    .ray { position:absolute; left:-460px; top:-40px; width:2000px; height:2000px; background:repeating-conic-gradient(from 0deg,rgba(255,240,190,.06) 0 9deg,rgba(255,240,190,0) 9deg 22deg); border-radius:50%; }\n    .stars { position:absolute; inset:0; background-image:radial-gradient(rgba(255,255,255,.28) 3px,transparent 4px),radial-gradient(rgba(190,255,250,.22) 2px,transparent 3px); background-size:120px 150px,170px 90px; background-position:0 0,40px 30px; }\n    .cf { position:absolute; top:-60px; border-radius:3px; opacity:.95; }\n    .fw { position:absolute; width:16px; height:16px; margin:-8px 0 0 -8px; border-radius:50%; opacity:0; }\n    .bn { position:absolute; left:0; right:0; margin:0 auto; top:270px; width:fit-content; max-width:960px; padding:18px 44px 24px; border-radius:30px; background:linear-gradient(135deg,#ff4f8b,#ff9f1c); color:#fff; font:400 64px/1.05 "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 18px 50px rgba(0,0,0,.45); opacity:0; }\n    .bn.g { background:linear-gradient(135deg,#1fc46b,#17b3a3); } .bn.p { background:linear-gradient(135deg,#7b5cff,#e8467c); } .bn.y { background:linear-gradient(135deg,#ffb300,#ff6a00); }\n'
D=dict(L={k:[st(k),en(k)] for k in L},nacht=w('L1','über'),geb=w('L1','gebaut'),ja=w('L1','ja'),hanna=st('L2'),bub=w('L2','bubble'),
 noch=w('L3','noch'),tage=w('L3','tage'),spiel=w('L3','spiel'),dom=w('L3','muscheltal'),vt=w('L4','vorteile'),drei=w('L4','drei'),
 g1=st('L6'),g2=st('L8'),g3=st('L10'),samm=w('L11','gesammelt'),stk=st('L12'),fis=st('L13'),erf=w('L14','fünfzig'),erf2=w('L14','erfolge'),rang=st('L15'),rl=w('L15','ranglisten'),wer=w('L15','wer'),nr=w('L15','nummer'),
 nv=st('L16'),hot=w('L16','hotel'),lei=w('L16','leitung'),ster=w('L17','sterne'),schr=w('L17','schreib'),komm=w('L17','kommentare'),end=en('L17'))
def reel(rid,win):
    names=[n for n in rnd.sample(R,20) if n!=win][:18]+[win]
    return f'<div class="rw"><div class="rc" id="{rid}">'+''.join(f'<div>@{n}</div>' for n in names)+'</div></div>'
def draw(k,em,deco,bg,title,win):
    return (f'<div id="s01-d{k}" class="dc"><div class="ic" style="background:{bg}"><i id="s01-ie{k}">{em}</i>'
      +''.join(f'<s style="left:{x}px;top:{y}px">{e}</s>' for e,x,y in deco)+f'</div><u>{title}</u>{reel(f"s01-rl{k}",win)}</div><div id="s01-gw{k}" class="glk">🎉 GLÜCKWUNSCH!</div>')
DR=(draw(0,'🍭',[('🍦',60,40),('🍬',680,60),('🧃',90,330),('🍫',690,320)],'linear-gradient(135deg,#ff7eb6,#ffd43b)','🍭 Team Kiosk Kunterbunt','n0t.antoniaa')
   +draw(1,'🏊',[('💦',70,50),('🛟',680,40),('🥥',80,320),('🌴',690,310)],'linear-gradient(135deg,#29c5ff,#1a7bd6)','🏊 Team Kokos-Bad','ophel_iaa')
   +draw(2,'🛒',[('🍎',70,50),('🥖',680,50),('🧀',90,320),('🥛',690,320)],'linear-gradient(135deg,#1fc4a0,#1a8fd6)','🛒 Team Meerkauf','t.hnvr00'))
STK=['🥙','🍹','🐾','🧋','🛒','🍕','🏨','💇','🥐']
FSH=['🐟','🐠','🐡','🦀','🦑','🐙']
MED=['🏆','🥇','🎖️','🏅','⭐','👑']
COLL=('<div id="s01-p0" class="pn" style="top:420px"><b>🧩 STICKER-ALBUM</b><div class="row">'+''.join(f'<span class="stk" id="s01-k{k}" style="transform:rotate({(-8,6,-4,9,-6,5,-9,7,-3)[k]}deg)">{e}</span>' for k,e in enumerate(STK[:6]))+'</div></div>'
 +'<div id="s01-p1" class="pn" style="top:780px"><b>🎣 FISCH-ALBUM</b><div class="row">'+''.join(f'<span class="fsh" id="s01-f{k}">{e}</span>' for k,e in enumerate(FSH))+'</div></div>'
 +'<div id="s01-p2" class="pn" style="top:1140px"><b>🏅 <span id="s01-cnt">0</span>+ ERFOLGE</b><div class="row">'+''.join(f'<span class="med" id="s01-m{k}">{e}</span>' for k,e in enumerate(MED))+'</div></div>'
 +'<div id="s01-rk" class="rk"><div class="tabs"><span id="s01-t0">🐚 Muscheln</span><span id="s01-t1">🏅 Erfolge</span><span id="s01-t2">🔴 LIVE</span></div>'
 +''.join(f'<div class="pod" id="s01-po{k}" style="left:{x}px;height:{h}px;background:{c}"><div class="av" id="s01-av{k}">❓<em>{m}</em></div><b>{n}</b></div>' for k,(x,h,c,m,n) in enumerate([(30,250,'linear-gradient(#d7dde8,#9aa6b8)','🥈','2'),(330,380,'linear-gradient(#ffe26b,#f4a81d)','🥇','1'),(630,180,'linear-gradient(#f0b27a,#c47a3a)','🥉','3')]))
 +'<div class="krone" id="s01-kr">👑</div></div>')
COLS=['#ffd43b','#ff4f8b','#4fd1ff','#7bff7a','#b98cff','#ff9f1c','#ffffff']
CF='';CFJ=[]
for i in range(30):
    x=rnd.randint(0,1060);d=rnd.uniform(3.5,6);dl=rnd.uniform(0,5);c=rnd.choice(COLS);wd=rnd.choice([14,18]);ht=rnd.choice([8,10,26])
    CF+=f'<i class="cf" id="s01-cf{i}" style="left:{x}px;width:{wd}px;height:{ht}px;background:{c}"></i>';CFJ.append([round(d,2),round(dl,2),rnd.choice([-1,1])*rnd.randint(180,720),rnd.randint(-120,120)])
CN='';CNJ=[]
for i in range(56):
    side=i%2;c=rnd.choice(COLS);wd=rnd.choice([14,18,22]);ht=rnd.choice([10,14,30])
    CN+=f'<i class="cf" id="s01-cn{i}" style="left:{40 if side==0 else 1020}px;top:1900px;width:{wd}px;height:{ht}px;background:{c};opacity:0"></i>'
    CNJ.append([side,rnd.randint(250,780) if side==0 else -rnd.randint(250,780),-rnd.randint(1250,1800),rnd.randint(-720,720),round(rnd.uniform(0,.25),2)])
PE=''.join(f'<span class="pe" id="s01-pe{k}" style="left:{x}px;top:{y}px">{e}</span>' for k,(e,x,y) in enumerate([('🥳',60,520),('🎉',880,480),('🎊',70,1120),('🎈',900,1060),('🪩',470,1700),('🍾',120,1500),('🎆',840,1480)]))
FW='';FWS=[[300,640,'#ffd43b'],[790,560,'#ff4f8b'],[540,1300,'#4fd1ff'],[230,1150,'#7bff7a'],[860,1250,'#b98cff'],[180,380,'#ff9f1c']]
for f,(x,y,c) in enumerate(FWS):
    FW+=''.join(f'<i class="fw" id="s01-fw{f}_{k}" style="left:{x}px;top:{y}px;background:{c};box-shadow:0 0 14px {c}"></i>' for k in range(18))
html=r"""<template>
__CSS__
  <style>
__BASE__
    .fc { position:absolute; left:240px; top:470px; width:600px; height:760px; border-radius:50px; background:linear-gradient(#2c1a6e 0 50%,#241559 50% 100%); box-shadow:0 0 0 10px #ffd43b,0 0 120px rgba(255,212,59,.55),0 30px 70px rgba(0,0,0,.6); text-align:center; overflow:hidden; perspective:1600px; opacity:0; }
    .fc:after { content:""; position:absolute; left:0; right:0; top:379px; height:4px; background:rgba(0,0,0,.55); }
    .fc b { position:absolute; left:0; right:0; top:60px; font:400 560px/1 "Anton",sans-serif; color:#fff; text-shadow:0 10px 0 rgba(0,0,0,.35); }
    .ft { position:absolute; left:0; right:0; top:1250px; text-align:center; font:400 120px/1 "Lilita One",sans-serif; color:#ffd43b; text-shadow:0 8px 0 #7a3d00; opacity:0; }
    .fs { position:absolute; left:0; right:0; margin:0 auto; top:1410px; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#fff; color:#2a1366; font:400 50px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .dc { position:absolute; left:110px; top:430px; width:860px; padding:20px 20px 26px; border-radius:30px; background:#fff; box-shadow:0 26px 60px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .ic { position:relative; width:820px; height:440px; border-radius:18px; overflow:hidden; }
    .ic i { position:absolute; left:0; right:0; top:50px; font-size:300px; line-height:1; font-style:normal; filter:drop-shadow(0 16px 0 rgba(0,0,0,.18)); }
    .ic s { position:absolute; font-size:90px; text-decoration:none; line-height:1; }
    .dc u { display:block; text-decoration:none; padding:16px 0 12px; font:400 64px "Lilita One",sans-serif; color:#2a1366; white-space:nowrap; }
    .rw { height:120px; overflow:hidden; border-radius:22px; background:#2a1366; box-shadow:inset 0 0 0 6px #ffd43b; }
    .rc div { height:120px; line-height:116px; padding:0 24px; font:400 74px "Lilita One",sans-serif; color:#fff; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
    .glk { position:absolute; left:0; right:0; margin:0 auto; top:1300px; bottom:auto; height:auto; line-height:1.15; width:fit-content; padding:16px 48px 24px; border-radius:28px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 84px "Lilita One",sans-serif; white-space:nowrap; transform:rotate(-4deg); box-shadow:0 0 0 7px #fff,0 18px 44px rgba(0,0,0,.45); opacity:0; }
    .jv { position:absolute; left:70px; right:70px; top:620px; height:520px; border-radius:44px; background:linear-gradient(135deg,#7b5cff,#e8467c); box-shadow:0 0 0 8px #ffd43b,0 0 90px rgba(255,212,59,.5),0 26px 60px rgba(0,0,0,.5); display:flex; align-items:center; justify-content:center; gap:18px; flex-wrap:wrap; padding:40px; text-align:center; opacity:0; }
    .jv i { font-size:150px; font-style:normal; line-height:1; }
    .jv b { font:400 84px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.3); }
    .jv u { text-decoration:none; font:400 110px/1 "Lilita One",sans-serif; color:#ffe14a; }
    .alarm { position:absolute; inset:0; pointer-events:none; box-shadow:inset 0 0 0 16px #ff1e3c, inset 0 0 180px 60px rgba(255,20,50,.85); opacity:0; }
    .pc { position:absolute; left:50px; right:50px; top:450px; border-radius:28px; overflow:hidden; box-shadow:0 0 0 7px #ffd43b,0 0 70px rgba(255,212,59,.5),0 26px 60px rgba(0,0,0,.55); opacity:0; }
    .pc img { display:block; width:100%; }
    .stm { position:absolute; left:50%; top:960px; padding:10px 44px 22px; border:12px solid #1fc46b; border-radius:30px; background:rgba(255,255,255,.96); color:#17a85a; font:400 170px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 20px 50px rgba(0,0,0,.5); opacity:0; }
    .ng { position:absolute; left:70px; right:70px; top:430px; height:860px; border-radius:46px; overflow:hidden; background:linear-gradient(#081341,#23306e 70%,#2c3b7d); box-shadow:0 0 0 8px #ffd43b,0 26px 60px rgba(0,0,0,.55); opacity:0; }
    .ng .day { position:absolute; inset:0; background:linear-gradient(#4fc3ff,#bdeeff 72%,#e7f9ff); opacity:0; }
    .ng .st { position:absolute; color:#fff; font-size:34px; }
    .ng .mo { position:absolute; right:60px; top:50px; font-size:150px; line-height:1; }
    .ng .su { position:absolute; left:60px; top:60px; font-size:170px; line-height:1; opacity:0; }
    .ng .gr { position:absolute; left:0; right:0; bottom:0; height:170px; background:linear-gradient(#f4d58d,#e2b862); }
    .ng .cr { position:absolute; left:20px; bottom:150px; font-size:230px; line-height:1; }
    .sh { position:absolute; left:290px; bottom:150px; width:420px; height:330px; transform-origin:50% 100%; }
    .sh .wl { position:absolute; left:20px; right:20px; bottom:0; height:220px; border-radius:10px 10px 0 0; background:#ffb3d1; box-shadow:inset 0 -18px 0 rgba(0,0,0,.08); }
    .sh .dr { position:absolute; left:160px; bottom:0; width:80px; height:120px; border-radius:40px 40px 0 0; background:#8a4fd6; }
    .sh .wi { position:absolute; bottom:70px; width:90px; height:80px; border-radius:12px; background:#fff5b8; box-shadow:0 0 30px #fff3a0; }
    .sh .aw { position:absolute; left:0; right:0; bottom:205px; height:70px; border-radius:16px; background:repeating-linear-gradient(90deg,#b07cff 0 52px,#fff 52px 104px); box-shadow:0 8px 0 rgba(0,0,0,.15); }
    .sh .sg { position:absolute; left:40px; right:40px; bottom:275px; height:70px; border-radius:20px; background:#fff; color:#8a4fd6; font:400 48px/70px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 5px #8a4fd6; }
    .bt { position:absolute; font-size:80px; line-height:1; opacity:0; }
    .hp { position:absolute; left:0; right:0; margin:0 auto; top:1320px; width:fit-content; padding:14px 44px 20px; border-radius:999px; background:#fff; color:#8a4fd6; font:400 56px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #b07cff,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .pn { position:absolute; left:70px; right:70px; height:320px; border-radius:40px; background:#1b0f47; box-shadow:0 0 0 6px #ffd43b,0 0 60px rgba(123,92,255,.6),0 18px 40px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .pn > b { display:block; padding-top:26px; font:400 66px/1 "Lilita One",sans-serif; color:#ffe14a; white-space:nowrap; }
    .pn .row { display:flex; justify-content:center; gap:18px; margin-top:30px; }
    .stk { display:inline-block; width:128px; height:128px; border-radius:24px; background:#fff; font-size:84px; line-height:128px; box-shadow:0 0 0 5px #ff4f8b,0 8px 0 rgba(0,0,0,.3); opacity:0; }
    .fsh { display:inline-block; width:128px; height:128px; border-radius:50%; background:radial-gradient(#5fd8ff,#1a7bd6); font-size:84px; line-height:128px; box-shadow:0 0 0 5px #fff; opacity:0; }
    .med { display:inline-block; width:128px; height:128px; border-radius:50%; background:radial-gradient(#ffe98a,#f4a81d); font-size:80px; line-height:128px; box-shadow:0 0 0 5px #fff,0 0 30px rgba(255,212,59,.8); opacity:0; }
    .rk { position:absolute; left:70px; right:70px; top:420px; height:1030px; border-radius:40px; background:#1b0f47; box-shadow:0 0 0 6px #ffd43b,0 0 60px rgba(123,92,255,.6),0 18px 40px rgba(0,0,0,.5); opacity:0; overflow:hidden; }
    .rk .tabs { position:absolute; left:0; right:0; top:34px; display:flex; justify-content:center; gap:16px; }
    .rk .tabs span { padding:10px 26px 16px; border-radius:999px; background:rgba(255,255,255,.12); color:#fff; font:400 44px "Lilita One",sans-serif; white-space:nowrap; }
    .pod { position:absolute; bottom:0; width:280px; border-radius:24px 24px 0 0; text-align:center; transform-origin:50% 100%; }
    .pod b { display:block; margin-top:60px; font:400 130px/1 "Lilita One",sans-serif; color:rgba(255,255,255,.9); text-shadow:0 6px 0 rgba(0,0,0,.2); }
    .av { position:absolute; left:50%; top:-220px; width:180px; height:180px; margin-left:-90px; border-radius:50%; background:#fff; font-size:100px; line-height:180px; box-shadow:0 0 0 7px #ffd43b; }
    .av em { position:absolute; right:-20px; bottom:-14px; font-size:70px; line-height:1; font-style:normal; }
    .krone { position:absolute; left:50%; top:225px; margin-left:-60px; font-size:120px; line-height:1; opacity:0; }
    .rod { position:absolute; right:110px; top:740px; font-size:120px; line-height:1; opacity:0; }
    .wsa { position:absolute; left:50%; top:1530px; padding:14px 46px 22px; border-radius:30px; background:linear-gradient(135deg,#ff4f8b,#ff9f1c); color:#fff; font:400 80px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 18px 44px rgba(0,0,0,.45); opacity:0; }
    .htc { position:absolute; left:90px; right:90px; top:440px; height:640px; border-radius:44px; overflow:hidden; background:linear-gradient(135deg,#1f8f9a,#38c6c0); box-shadow:0 0 0 8px #ffd43b,0 0 90px rgba(255,212,59,.45),0 26px 60px rgba(0,0,0,.55); text-align:center; opacity:0; }
    .htc i { display:block; margin-top:50px; font-size:250px; line-height:1; font-style:normal; }
    .htc b { display:block; margin-top:20px; font:400 84px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.25); white-space:nowrap; }
    .htc span { display:inline-block; margin-top:28px; padding:10px 34px 16px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 60px "Lilita One",sans-serif; white-space:nowrap; }
    .sx { position:absolute; left:0; right:0; top:1130px; text-align:center; }
    .sx s { display:inline-block; margin:0 8px; font-size:130px; text-decoration:none; line-height:1; opacity:0; }
    .nb { position:absolute; left:0; right:0; margin:0 auto; top:1330px; width:fit-content; padding:14px 44px 20px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 46px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .vf { position:absolute; left:0; right:0; top:1450px; text-align:center; font-size:120px; opacity:0; }
    .pe { position:absolute; font-size:120px; line-height:1; opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div class="bgx" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 30%,#1aa3a8 0,#0b6f86 40%,#07405e 75%,#052a44 100%)"></div><div class="tsun"></div><div class="ray" id="s01-ray"></div><div class="twv" style="top:1640px"></div><div class="twv" style="top:1760px;background:rgba(255,255,255,.07)"></div><div class="tpalm" id="s01-pl" style="left:-250px;top:1300px;transform:rotate(12deg)">🌴</div><div class="tpalm" id="s01-pr" style="right:-260px;top:1260px;transform:scaleX(-1) rotate(10deg)">🌴</div><div class="stars" id="s01-st"></div>
      __FW__
      <div id="s01-al" class="alarm"></div>
      <div id="s01-b0" class="bn g">🗳️ IHR HABT ENTSCHIEDEN!</div>
      <div id="s01-pc" class="pc"><img src="assets/img/umfrage.jpg"></div>
      <div id="s01-stm" class="stm">100% JA!</div>
      <div id="s01-b6" class="bn p">🌙 ÜBER NACHT GEBAUT!</div>
      <div id="s01-ng" class="ng"><div class="day" id="s01-day"></div>
        <span class="st" style="left:120px;top:90px">✦</span><span class="st" style="left:380px;top:40px">✦</span><span class="st" style="left:520px;top:170px">✦</span><span class="st" style="left:250px;top:250px">✦</span><span class="st" style="left:640px;top:300px">✦</span>
        <div class="mo" id="s01-mo">🌙</div><div class="su" id="s01-su">☀️</div><div class="gr"></div><div class="cr" id="s01-cr">🏗️</div>
        <div class="sh" id="s01-sh"><div class="wl" id="s01-wl"></div><div class="wi" style="left:50px"></div><div class="wi" style="left:280px"></div><div class="dr"></div><div class="aw" id="s01-aw"></div><div class="sg" id="s01-sg">🧋 BUBBLE TEA</div></div>
        <span class="bt" id="s01-bt0" style="left:300px;top:330px">🔨</span><span class="bt" id="s01-bt1" style="left:600px;top:380px">🧱</span><span class="bt" id="s01-bt2" style="left:450px;top:260px">✨</span>
      </div>
      <div id="s01-hp" class="hp">🧋 für @hanna_1233143</div>
      <div id="s01-b1" class="bn y">⏳ SPIELSTART IN</div>
      <div id="s01-fc" class="fc"><b id="s01-fn">5</b></div>
      <div id="s01-ft" class="ft">TAGE</div>
      <div id="s01-fs" class="fs">🎮 Sonntag, 20.12. · 15 Uhr</div>
      <div id="s01-fw" class="fs" style="top:1530px;background:#ffd43b;box-shadow:0 0 0 6px #fff,0 14px 36px rgba(0,0,0,.45)">🌐 muscheltal.de</div>
      <div id="s01-jv" class="jv"><i>💼</i><b>JOB</b><u>=</u><i>🚀</i><b>VORTEIL<br>IM SPIEL</b></div>
      <div id="s01-b2" class="bn g">🎰 3 TEAM-JOBS VERLOST!</div>
      __DRAW__
      <div id="s01-b3" class="bn p">🏅 AB SONNTAG: SAMMELN!</div>
      __COL__
      <div id="s01-b7" class="bn y">🏆 RANGLISTEN!</div>
      <div id="s01-rod" class="rod">🎣</div>
      <div id="s01-wsa" class="wsa">🥇 WER WIRD NR. 1?</div>
      <div id="s01-b4" class="bn y">📺 NÄCHSTES VIDEO</div>
      <div id="s01-htc" class="htc"><i>🏨</i><b>HOTEL SANDKORN</b><span>🎰 Verlosung: 👑 LEITUNG</span></div>
      <div class="sx" id="s01-sx"><s>⭐</s><s>⭐</s><s>⭐</s><s>⭐</s><s>⭐</s></div>
      <div id="s01-nb" class="nb">💬 Deine Bewertung in die Kommentare!</div><div id="s01-vf" class="vf">👇</div>
      __CF__
      __CN__
      __PE__
      <div id="s01-fl" class="fl"></div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__; const CFJ = __CFJ__; const CNJ = __CNJ__;
      const tl = gsap.timeline({ paused: true });
      __HELP__
      const REEL2 = (id, t0, t1) => { const n = document.querySelectorAll("#" + id + " div").length; tl.fromTo("#" + id, { y: 0 }, { y: -(n - 1) * 120, duration: t1 - t0, ease: "power3.out" }, t0); };
      const BOB = (sel, t0, t1) => { const n = Math.floor((t1 - t0 - .3) / .45); if (n > 0) tl.fromTo(sel, { scale: 1 }, { scale: 1.05, duration: .45, yoyo: true, repeat: n - (n % 2 ? 0 : 1), ease: "sine.inOut", immediateRender: false }, t0); };
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 14, y: -8, duration: .05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      tl.set("#s01-fl", { opacity: 0 }, 0);
      tl.fromTo("#s01-pl", { rotation: 12 }, { rotation: 16, duration: 2.5, yoyo: true, repeat: Math.ceil(D.end / 2.5), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-pr", { rotation: 10 }, { rotation: 6, duration: 2.8, yoyo: true, repeat: Math.ceil(D.end / 2.8), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 90, duration: D.end + 1.5, ease: "none" }, 0);
      tl.fromTo("#s01-st", { backgroundPosition: "0px 0px,40px 30px" }, { backgroundPosition: "0px -260px,40px -170px", duration: D.end + 1.5, ease: "none" }, 0);
      CFJ.forEach((c, i) => { const [d, dl, rot, dx] = c; const rep = Math.ceil((D.end + 2) / d);
        tl.fromTo("#s01-cf" + i, { y: -80 - dl * 300, x: 0, rotation: 0 }, { y: 2050, x: dx, rotation: rot, duration: d, repeat: rep, ease: "none" }, 0); });
      // HOOK: ab Bild 0 Umfrage + 100% JA
      tl.set(["#s01-b0","#s01-pc","#s01-stm"], { opacity: 1 }, 0);
      tl.fromTo("#s01-b0", { scale: 1.25 }, { scale: 1, duration: .35, ease: "back.out(2.5)" }, 0);
      tl.fromTo("#s01-pc", { y: 0, rotation: -2, scale: 1.04 }, { rotation: 0, scale: 1, duration: .4, ease: "back.out(2)" }, 0);
      tl.fromTo("#s01-stm", { xPercent: -50, scale: 1.6, rotation: -9 }, { xPercent: -50, scale: 1, rotation: -9, duration: .3, ease: "back.out(2.5)" }, 0);
      tl.fromTo("#s01-stm", { scale: 1 }, { scale: 1.08, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .4);
      tl.set("#s01-al", { opacity: 1 }, 0);
      tl.fromTo("#s01-al", { opacity: 1 }, { opacity: .25, duration: .28, yoyo: true, repeat: Math.floor((D.L.L3[0] - .3) / .28), ease: "sine.inOut", immediateRender: false }, 0);
      tl.to("#s01-al", { opacity: 0, duration: .3 }, D.L.L3[0] - .2);
      FLASH(0, .3); FIRE(0, 0); FIRE(1, .15); FIRE(5, .3); FIRE(4, .5); FIRE(2, D.ja); FIRE(3, D.ja + .2);
      BURST(.05, "1050px"); BURST(D.ja, "1050px"); SHAKE(.05); SHAKE(D.ja);
      CNJ.forEach((c, i) => { const [side, dx, dy, rot, dl] = c; const t = dl + (i % 4 < 2 ? 0 : 3.4);
        tl.fromTo("#s01-cn" + i, { opacity: 1, x: 0, y: 0, rotation: 0 }, { x: dx, y: dy, rotation: rot, duration: .8, ease: "power2.out", immediateRender: false }, t);
        tl.to("#s01-cn" + i, { y: dy + 900, x: dx * 1.2, rotation: rot * 2, duration: 1.6, ease: "power1.in" }, t + .8);
        tl.to("#s01-cn" + i, { opacity: 0, duration: .2 }, t + 2.2); });
      // über Nacht gebaut
      OUT("#s01-b0", D.nacht); OUT("#s01-pc", D.nacht); OUT("#s01-stm", D.nacht);
      SLAM("#s01-b6", D.nacht); BOB("#s01-b6", D.nacht + .35, D.L.L3[0]);
      tl.fromTo("#s01-ng", { opacity: 0, scale: .7, y: 120 }, { opacity: 1, scale: 1, y: 0, duration: .35, ease: "back.out(1.7)" }, D.nacht);
      tl.fromTo("#s01-cr", { rotation: 0 }, { rotation: -6, duration: .2, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, D.nacht + .2);
      tl.fromTo("#s01-wl", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: .55, ease: "back.out(1.6)" }, D.nacht + .2);
      tl.fromTo("#s01-aw", { opacity: 0, y: -120 }, { opacity: 1, y: 0, duration: .3, ease: "bounce.out" }, D.geb);
      tl.fromTo("#s01-sg", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(3)" }, D.geb + .25);
      [0,1,2].forEach(k => tl.fromTo("#s01-bt" + k, { opacity: 0, y: 30, rotation: -30 }, { opacity: 1, y: -20, rotation: 20, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.nacht + .3 + k * .15));
      [0,1,2].forEach(k => tl.to("#s01-bt" + k, { opacity: 0, duration: .15 }, D.hanna - .1));
      SHAKE(D.geb); FLASH(D.geb, .2);
      tl.to("#s01-day", { opacity: 1, duration: .6 }, D.hanna - .1); tl.to("#s01-mo", { opacity: 0, y: -60, duration: .4 }, D.hanna - .1);
      tl.fromTo("#s01-su", { opacity: 0, y: 220 }, { opacity: 1, y: 0, duration: .6, ease: "power2.out" }, D.hanna - .1);
      tl.to("#s01-cr", { opacity: 0, x: -200, duration: .4 }, D.hanna);
      tl.fromTo("#s01-sh", { scale: 1 }, { scale: 1.12, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.bub);
      tl.fromTo("#s01-hp", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .3, ease: "back.out(2)" }, D.hanna); FIRE(2, D.bub); FIRE(3, D.bub + .2); BURST(D.bub, "900px"); FLASH(D.bub, .2);
      ["#s01-b6","#s01-ng","#s01-hp"].forEach(s => OUT(s, D.L.L3[0] + .05));
      // Countdown 5
      SLAM("#s01-b1", D.L.L3[0] + .1); IN("#s01-fc", D.noch - .25);
      tl.fromTo("#s01-fn", { rotationX: -90 }, { rotationX: 0, duration: .45, ease: "back.out(1.8)" }, D.noch);
      SLAM("#s01-ft", D.tage - .05); FLASH(D.noch + .2, .3); SHAKE(D.noch + .2); FIRE(0, D.noch + .2); FIRE(1, D.tage); BURST(D.tage, "860px");
      [0,1,2,3,4,5,6].forEach(k => { tl.fromTo("#s01-pe" + k, { opacity: 0, scale: 0, rotation: -30 }, { opacity: 1, scale: 1, rotation: 0, duration: .35, ease: "back.out(3)" }, D.noch + .1 + k * .08);
        tl.fromTo("#s01-pe" + k, { y: 0 }, { y: -30, rotation: k % 2 ? 12 : -12, duration: .28, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.noch + .6 + k * .05);
        tl.to("#s01-pe" + k, { opacity: 0, scale: .5, duration: .2 }, D.L.L4[0] - .2); });
      tl.fromTo("#s01-fc", { rotation: 0 }, { rotation: 3, duration: .14, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.tage + .3);
      IN("#s01-fs", D.spiel - .2); IN("#s01-fw", D.dom - .1); tl.fromTo("#s01-fw", { scale: 1 }, { scale: 1.1, duration: .2, yoyo: true, repeat: 3, immediateRender: false }, D.dom + .25); PULSE("#s01-fc", D.spiel, 2);
      BOB("#s01-b1", D.L.L3[0] + .4, D.L.L4[0]);
      ["#s01-b1","#s01-fc","#s01-ft","#s01-fs","#s01-fw"].forEach(s => OUT(s, D.L.L4[0]));
      // Job = Vorteil
      tl.fromTo("#s01-jv", { opacity: 0, scale: .4, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: .4, ease: "back.out(2)" }, D.L.L4[0] + .05);
      tl.fromTo("#s01-jv i", { y: 0 }, { y: -26, duration: .25, yoyo: true, repeat: 7, stagger: .12, ease: "sine.inOut", immediateRender: false }, D.L.L4[0] + .4);
      tl.fromTo("#s01-jv", { scale: 1 }, { scale: 1.08, duration: .18, yoyo: true, repeat: 1, immediateRender: false }, D.vt); FLASH(D.vt, .2); FIRE(4, D.vt); BURST(D.vt, "880px");
      SLAM("#s01-b2", D.drei - .1); FLASH(D.drei, .25); SHAKE(D.drei);
      OUT("#s01-jv", D.L.L5[0]);
      // Verlosungen
      const DRAWS = [[0, D.L.L5[0], D.g1, D.L.L7[0]], [1, D.L.L7[0], D.g2, D.L.L9[0]], [2, D.L.L9[0], D.g3, D.L.L11[0]]];
      DRAWS.forEach(([k, t0, tg, nx]) => {
        tl.fromTo("#s01-d" + k, { opacity: 0, y: 200, rotation: 5 }, { opacity: 1, y: 0, rotation: -1, duration: .4, ease: "back.out(1.5)" }, t0);
        tl.fromTo("#s01-ie" + k, { scale: .5, rotation: -20 }, { scale: 1, rotation: 0, duration: .45, ease: "back.out(2.5)" }, t0 + .1);
        tl.fromTo("#s01-ie" + k, { y: 0 }, { y: -24, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor((nx - t0 - .9) / .3)), ease: "sine.inOut", immediateRender: false }, t0 + .6);
        tl.fromTo("#s01-d" + k + " s", { scale: 0 }, { scale: 1, duration: .3, stagger: .08, ease: "back.out(3)" }, t0 + .25);
        REEL2("s01-rl" + k, t0 + .5, tg);
        tl.fromTo("#s01-d" + k, { rotation: -1 }, { rotation: 1.5, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor((tg - t0 - .6) / .3)), ease: "sine.inOut", immediateRender: false }, t0 + .45);
        tl.fromTo("#s01-d" + k, { scale: 1 }, { scale: 1.05, duration: .15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, tg);
        SLAM("#s01-gw" + k, tg + .05); FLASH(tg, .4); SHAKE(tg); FIRE(2, tg); FIRE(3, tg + .15); FIRE(0, tg + .3); BURST(tg + .1, "1100px");
        OUT("#s01-d" + k, nx); OUT("#s01-gw" + k, nx); });
      BOB("#s01-b2", D.drei + .3, D.L.L11[0]); OUT("#s01-b2", D.L.L11[0]);
      // Sammeln
      SLAM("#s01-b3", D.L.L11[0] + .03); FLASH(D.L.L11[0], .25); BOB("#s01-b3", D.L.L11[0] + .4, D.rang); OUT("#s01-b3", D.rang); SLAM("#s01-b7", D.rang + .03); BOB("#s01-b7", D.rang + .4, D.nv); FLASH(D.rang, .2);
      [0,1,2].forEach(k => tl.fromTo("#s01-p" + k, { opacity: 0, x: k % 2 ? 300 : -300 }, { opacity: 1, x: 0, duration: .3, ease: "back.out(1.8)" }, [D.samm - .1, D.fis - .15, D.L.L14[0] - .05][k]));
      [0,1,2,3,4,5].forEach(k => { tl.fromTo("#s01-k" + k, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .18, ease: "back.out(2.5)" }, D.stk + k * .2);
        tl.fromTo("#s01-k" + k, { y: 0 }, { y: -12, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.fis + k * .06); });
      tl.fromTo("#s01-rod", { opacity: 0, rotation: 30 }, { opacity: 1, rotation: 0, duration: .3, ease: "back.out(2)" }, D.fis - .1);
      tl.fromTo("#s01-rod", { rotation: 0 }, { rotation: -25, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.fis + .2);
      [0,1,2,3,4,5].forEach(k => { tl.fromTo("#s01-f" + k, { opacity: 0, y: 140, rotation: -40 }, { opacity: 1, y: 0, rotation: 0, duration: .3, ease: "back.out(2.2)" }, D.fis + .1 + k * .17);
        tl.fromTo("#s01-f" + k, { rotation: 0 }, { rotation: 12, duration: .25, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.fis + 1.2 + k * .04); });
      tl.to("#s01-rod", { opacity: 0, duration: .2 }, D.L.L14[0]);
      [0,1,2,3,4,5].forEach(k => { tl.fromTo("#s01-m" + k, { opacity: 0, scale: 0, rotation: 180 }, { opacity: 1, scale: 1, rotation: 0, duration: .3, ease: "back.out(2.5)" }, D.L.L14[0] + .1 + k * .16);
        tl.fromTo("#s01-m" + k, { scale: 1 }, { scale: 1.12, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.erf2 + k * .05); });
      const ERFZ = { v: 0 }; tl.fromTo(ERFZ, { v: 0 }, { v: 50, duration: D.erf2 - D.L.L14[0] + .2, ease: "power2.out", onUpdate: () => { const e = document.getElementById("s01-cnt"); if (e) e.textContent = Math.round(ERFZ.v); } }, D.L.L14[0] + .1);
      FLASH(D.erf2, .25); FIRE(5, D.erf2); BURST(D.erf2, "1300px");
      ["#s01-p0","#s01-p1","#s01-p2"].forEach(s => OUT(s, D.rang));
      tl.fromTo("#s01-rk", { opacity: 0, scale: .85, y: 120 }, { opacity: 1, scale: 1, y: 0, duration: .35, ease: "back.out(1.7)" }, D.rang);
      [0,1,2].forEach(k => { tl.fromTo("#s01-t" + k, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .25, ease: "back.out(2)" }, D.rang + .15 + k * .1);
        tl.fromTo("#s01-t" + k, { background: "rgba(255,255,255,.12)" }, { background: "rgba(255,79,139,.9)", duration: .15, yoyo: true, repeat: 1, immediateRender: false }, D.rl + k * .3); });
      [[2,.0],[0,.15],[1,.3]].forEach(([k, d]) => { tl.fromTo("#s01-po" + k, { scaleY: 0 }, { scaleY: 1, duration: .45, ease: "back.out(1.6)" }, D.rl + d);
        tl.fromTo("#s01-av" + k, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(3)" }, D.rl + d + .3);
        tl.fromTo("#s01-av" + k, { rotation: 0 }, { rotation: 10, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.wer + k * .05); });
      tl.fromTo("#s01-kr", { opacity: 0, y: -120, rotation: -30 }, { opacity: 1, y: 0, rotation: 0, duration: .35, ease: "bounce.out" }, D.nr - .1); FIRE(1, D.nr); BURST(D.nr, "700px");
      tl.fromTo("#s01-wsa", { opacity: 0, xPercent: -50, scale: 2.2, rotation: -5 }, { opacity: 1, xPercent: -50, scale: 1, rotation: -5, duration: .25, ease: "back.out(2.5)" }, D.wer);
      SHAKE(D.wer); FLASH(D.wer, .3); tl.fromTo("#s01-wsa", { scale: 1 }, { scale: 1.07, duration: .2, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.wer + .3);
      ["#s01-b7","#s01-rk","#s01-wsa"].forEach(s => OUT(s, D.nv));
      // Nächstes Video: Hotel-Leitung + Bewertung
      SLAM("#s01-b4", D.nv + .03); FLASH(D.nv, .25); BOB("#s01-b4", D.nv + .4, D.end + .5);
      tl.fromTo("#s01-htc", { opacity: 0, y: 200, rotation: 4 }, { opacity: 1, y: 0, rotation: 0, duration: .4, ease: "back.out(1.6)" }, D.hot - .3);
      tl.fromTo("#s01-htc i", { y: 0 }, { y: -26, duration: .3, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, D.hot + .2);
      tl.fromTo("#s01-htc span", { scale: 1 }, { scale: 1.08, duration: .22, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.lei); FIRE(1, D.lei); BURST(D.lei, "800px");
      tl.fromTo("#s01-sx s", { opacity: 0, scale: 0, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: .25, stagger: .14, ease: "back.out(3)" }, D.ster);
      tl.fromTo("#s01-sx s", { y: 0 }, { y: -18, duration: .25, yoyo: true, repeat: 7, stagger: .06, ease: "sine.inOut", immediateRender: false }, D.ster + .9);
      IN("#s01-nb", D.schr - .1); tl.fromTo("#s01-vf", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .25, immediateRender: false }, D.komm - .2);
      tl.fromTo("#s01-vf", { y: 0 }, { y: 26, duration: .22, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.komm + .1);
      FIRE(4, D.komm); FIRE(3, D.komm + .2);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🎉✨🥳✨🎊✨⭐'))
html=(html.replace('__CSS__',CSS).replace('__BASE__',BASE).replace('__HELP__',HELP).replace('__DRAW__',DR).replace('__COL__',COLL).replace('__SP__',SP).replace('__CF__',CF).replace('__CN__',CN).replace('__PE__',PE).replace('__FW__',FW)
 .replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__CFJ__',json.dumps(CFJ)).replace('__CNJ__',json.dumps(CNJ)))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
