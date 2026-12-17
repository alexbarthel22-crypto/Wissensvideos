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
D=dict(L={k:[st(k),en(k)] for k in L},pl=w('L1','pleite'),ins=w('L2','insel'),gek=w('L2','gekauft'),folgt=w('L3','folgt'),haus=w('L3','haus'),namen=w('L3','namen'),
 sonn=w('L4','sonntag'),uhr=w('L4','fünfzehn'),spiel=w('L4','spiel'),samm=w('L5','sammeln'),ang=w('L6','angeln'),vier=w('L6','vierzig'),stief=w('L6','stiefel'),kosm=w('L6','kosmischen'),stern=w('L6','sternenfisch'),
 nacht=w('L7','nachts'),regen=w('L7','regen'),sturm=w('L7','sturm'),erf=w('L8','erfolge'),bron=w('L8','bronze'),diam=w('L8','diamant'),
 g1=st('L11'),g2=st('L13'),g3=st('L15'),naeh=w('L16','näher'),chance=w('L17','chance'),geb=w('L17','gebäude'),idee=w('L17','idee'),komm=w('L17','kommentare'),los=w('L17','losgeht'),
 folg=st('L18'),zieh=w('L18','zieh'),end=en('L18'))
def reel(rid,win):
    names=[n for n in rnd.sample(R,20) if n!=win][:18]+[win]
    return f'<div class="rw"><div class="rc" id="{rid}">'+''.join(f'<div>@{n.lstrip("@")}</div>' for n in names)+'</div></div>'
def draw(k,em,deco,bg,title,win):
    return (f'<div id="s01-d{k}" class="dc"><div class="ic" style="background:{bg}"><i id="s01-ie{k}">{em}</i>'
      +''.join(f'<s style="left:{x}px;top:{y}px">{e}</s>' for e,x,y in deco)+f'</div><u>{title}</u>{reel(f"s01-rl{k}",win)}</div><div id="s01-gw{k}" class="gwk">🎉 GLÜCKWUNSCH!</div>')
DR=(draw(0,'🏨',[('⭐',40,40),('⭐',700,40),('🏊',70,320),('🏖️',690,320),('⭐',370,10)],'linear-gradient(135deg,#ffd43b,#ff9f1c)','👑 Leitung Hotel Sandkorn','benjiweimerskirc')
   +draw(1,'🧴',[('🥥',60,40),('🧼',690,50),('🌸',80,320),('💅',690,320)],'linear-gradient(135deg,#7be0c3,#2fb3a0)','🧴 Team CocoCare','jj8090.30')
   +draw(2,'💇',[('✂️',60,50),('💈',690,40),('🪮',80,320),('🌊',690,320)],'linear-gradient(135deg,#ff9ac1,#b07cff)','💇 Team Föhn & Flut','litreally_nightwing'))
FISH=[('👢','Gewöhnlich','#b8b2a6'),('🦀','Ungewöhnlich','#5fbf6a'),('🐡','Selten','#3f8fe0'),('🦞','Sehr selten','#2fc0c8'),('🦈','Episch','#9b5de5'),('💍','Legendär','#ff9f1c'),('🧞','Mythisch','#e5383b'),('👑','Göttlich','#ffd23f'),('🌟','Kosmisch','#ff4fd8')]
FG='<div id="s01-fg" class="fg"><b>🐟 FISCH-ALBUM</b><div class="grid">'+''.join(f'<div class="fz" id="s01-z{k}" style="--c:{c}"><i>{e}</i><span>{n}</span></div>' for k,(e,n,c) in enumerate(FISH))+'</div></div>'
TIER=[('Bronze','linear-gradient(135deg,#f0b27a,#a8642c)',1),('Silber','linear-gradient(135deg,#f2f5f9,#9aa6b8)',2),('Gold','linear-gradient(135deg,#ffe98a,#f4a81d)',3),('Platin','linear-gradient(135deg,#d8fff7,#5fc9c0)',4),('Diamant','linear-gradient(135deg,#bfe9ff,#7b5cff)',5)]
ACH=[('⛴️','Seebär'),('🎣','Angel-Marathon'),('🧁','Meisterbäcker'),('🐾','Tierfreund')]
EP=('<div id="s01-ep" class="ep"><b>🏅 <span id="s01-ec">0</span>+ ERFOLGE</b><div class="tr">'
 +''.join(f'<div class="ti" id="s01-ti{k}"><i style="background:{g}">🏅</i><span>{n}</span><em>{"★"*s}</em></div>' for k,(n,g,s) in enumerate(TIER))+'</div>'
 +''.join(f'<div class="ac" id="s01-ac{k}"><i>{e}</i><span>{n}</span><div class="pb"><s id="s01-pb{k}"></s></div></div>' for k,(e,n) in enumerate(ACH))+'</div>')
MONEY=''.join(f'<span class="mo" id="s01-mo{k}" style="left:{x}px;top:{y}px">💸</span>' for k,(x,y) in enumerate([(430,1300),(520,1280),(600,1310),(470,1330),(560,1290),(500,1320),(450,1300),(580,1300)]))
CB=''.join(f'<div class="cbb" id="s01-cb{k}" style="top:{y}px;{s}">{t}</div>' for k,(t,y,s) in enumerate([('🏗️ Welches Gebäude?',1090,'left:70px'),('💡 Welche Idee?',1230,'right:70px'),('✨ Dein Wunsch!',1370,'left:150px')]))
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
    .fc { position:absolute; left:290px; top:470px; width:500px; height:640px; border-radius:50px; background:linear-gradient(#2c1a6e 0 50%,#241559 50% 100%); box-shadow:0 0 0 10px #ffd43b,0 0 120px rgba(255,212,59,.55),0 30px 70px rgba(0,0,0,.6); text-align:center; overflow:hidden; opacity:0; }
    .fc:after { content:""; position:absolute; left:0; right:0; top:319px; height:4px; background:rgba(0,0,0,.55); }
    .fc b { position:absolute; left:0; right:0; top:40px; font:400 500px/1 "Anton","Lilita One",sans-serif; color:#fff; text-shadow:0 10px 0 rgba(0,0,0,.35); }
    .ft { position:absolute; left:0; right:0; top:1130px; text-align:center; font:400 120px/1 "Lilita One",sans-serif; color:#ffd43b; text-shadow:0 8px 0 #7a3d00; opacity:0; }
    .fs { position:absolute; left:0; right:0; margin:0 auto; top:1290px; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#fff; color:#2a1366; font:400 54px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .hg { position:absolute; font-size:120px; line-height:1; opacity:0; }
    .dc { position:absolute; left:110px; top:430px; width:860px; padding:20px 20px 26px; border-radius:30px; background:#fff; box-shadow:0 26px 60px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .ic { position:relative; width:820px; height:440px; border-radius:18px; overflow:hidden; }
    .ic i { position:absolute; left:0; right:0; top:50px; font-size:300px; line-height:1; font-style:normal; filter:drop-shadow(0 16px 0 rgba(0,0,0,.18)); }
    .ic s { position:absolute; font-size:90px; text-decoration:none; line-height:1; }
    .dc u { display:block; text-decoration:none; padding:16px 0 12px; font:400 60px "Lilita One",sans-serif; color:#2a1366; white-space:nowrap; }
    .rw { height:120px; overflow:hidden; border-radius:22px; background:#2a1366; box-shadow:inset 0 0 0 6px #ffd43b; }
    .rc div { height:120px; display:flex; align-items:center; justify-content:center; padding:0 24px 6px; line-height:1; font:400 66px "Lilita One",sans-serif; color:#fff; white-space:nowrap; }
    .gwk { position:absolute; left:0; right:0; margin:0 auto; top:1300px; width:fit-content; height:auto; line-height:1; padding:22px 52px 28px; border-radius:28px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 84px "Lilita One",sans-serif; white-space:nowrap; transform:rotate(-4deg); box-shadow:0 0 0 7px #fff,0 18px 44px rgba(0,0,0,.45); opacity:0; }
    .alarm { position:absolute; inset:0; pointer-events:none; box-shadow:inset 0 0 0 18px #ff1e3c, inset 0 0 200px 70px rgba(255,20,50,.9); opacity:0; }
    .plc { position:absolute; left:60px; right:60px; top:250px; padding:24px 20px 34px; border-radius:50px; background:linear-gradient(135deg,#ff2d4f,#c4002b); box-shadow:0 0 0 10px #fff,0 0 120px rgba(255,40,70,.8),0 30px 70px rgba(0,0,0,.5); text-align:center; color:#fff; opacity:0; }
    .plc i { display:block; font:400 80px/1 "Lilita One",sans-serif; font-style:normal; color:#ffe14a; }
    .plc b { display:block; font:400 170px/1 "Lilita One",sans-serif; text-shadow:0 10px 0 rgba(0,0,0,.3); white-space:nowrap; }
    .kt { position:absolute; left:120px; right:120px; top:830px; padding:22px 20px 30px; border-radius:36px; background:#10162e; box-shadow:0 0 0 7px #ff3b5c,0 20px 50px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .kt small { display:block; font:400 48px "Lilita One",sans-serif; color:#9aa6c8; }
    .kt b { display:block; font:400 140px/1.05 "Lilita One",sans-serif; color:#ff3b5c; white-space:nowrap; }
    .pig { position:absolute; left:0; right:0; top:1150px; text-align:center; font-size:300px; line-height:1; opacity:0; }
    .crk { position:absolute; left:0; right:0; top:1170px; text-align:center; font-size:260px; line-height:1; opacity:0; }
    .mo { position:absolute; font-size:110px; line-height:1; opacity:0; }
    .isl { position:absolute; left:110px; right:110px; top:820px; height:620px; border-radius:50px; overflow:hidden; background:linear-gradient(#5fd0ff,#bdeeff 55%,#1aa3c8 56%,#0b6f86); box-shadow:0 0 0 10px #ffd43b,0 0 100px rgba(255,212,59,.5),0 30px 70px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .isl i { position:absolute; left:0; right:0; top:120px; font-size:340px; line-height:1; font-style:normal; }
    .isl s { position:absolute; text-decoration:none; font-size:70px; line-height:1; }
    .stmp { position:absolute; left:50%; top:1360px; padding:12px 40px 20px; border:10px solid #1fc46b; border-radius:26px; background:rgba(255,255,255,.96); color:#17a85a; font:400 100px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 20px 50px rgba(0,0,0,.5); opacity:0; }
    .hs { position:absolute; left:160px; right:160px; top:460px; height:620px; border-radius:50px; background:linear-gradient(#bdeeff,#e7f9ff 60%,#f4d58d 61%,#e2b862); box-shadow:0 0 0 10px #fff,0 30px 70px rgba(0,0,0,.5); text-align:center; overflow:hidden; opacity:0; }
    .hs i { position:absolute; left:0; right:0; top:60px; font-size:330px; line-height:1; font-style:normal; }
    .hs span { position:absolute; left:0; right:0; margin:0 auto; bottom:40px; width:fit-content; padding:10px 34px 16px; border-radius:20px; background:#fff; color:#2a1366; font:400 70px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #8a5a2b; }
    .fbt { position:absolute; left:0; right:0; margin:0 auto; top:1150px; width:520px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 74px/130px "Lilita One",sans-serif; text-align:center; box-shadow:0 12px 30px rgba(0,0,0,.35); opacity:0; }
    .fbt.ok { background:#22b35a; }
    .tap { position:absolute; left:690px; top:1240px; font-size:120px; line-height:1; opacity:0; }
    .ico { position:absolute; top:700px; width:300px; height:300px; border-radius:60px; background:#fff; font-size:190px; line-height:300px; text-align:center; box-shadow:0 0 0 8px #ffd43b,0 24px 50px rgba(0,0,0,.45); opacity:0; }
    .icl { position:absolute; top:1030px; width:300px; text-align:center; font:400 56px "Lilita One",sans-serif; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3); opacity:0; }
    .fg { position:absolute; left:60px; right:60px; top:420px; padding:24px 24px 30px; border-radius:44px; background:#0f2a5c; box-shadow:0 0 0 7px #ffd43b,0 0 70px rgba(79,209,255,.5),0 24px 60px rgba(0,0,0,.55); text-align:center; opacity:0; }
    .fg > b { display:block; font:400 66px/1 "Lilita One",sans-serif; color:#ffe14a; margin-bottom:22px; }
    .fg .grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
    .fz { height:250px; border-radius:30px; background:rgba(255,255,255,.08); box-shadow:inset 0 0 0 6px var(--c); position:relative; opacity:0; }
    .fz i { display:block; padding-top:26px; font-size:130px; line-height:1; font-style:normal; }
    .fz span { position:absolute; left:10px; right:10px; bottom:18px; padding:4px 0 8px; border-radius:16px; background:var(--c); color:#fff; font:400 36px "Lilita One",sans-serif; white-space:nowrap; text-shadow:0 2px 0 rgba(0,0,0,.25); }
    .fct { position:absolute; left:0; right:0; margin:0 auto; top:1430px; width:fit-content; padding:12px 40px 18px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 56px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .wxn { position:absolute; left:0; top:0; width:1080px; height:1920px; background:radial-gradient(circle at 80% 15%,rgba(255,250,200,.35),rgba(5,10,40,.7) 40%,rgba(5,10,40,.82)); opacity:0; }
    .wxr { position:absolute; left:0; top:-200px; width:1080px; height:2120px; background:repeating-linear-gradient(105deg,rgba(200,230,255,0) 0 22px,rgba(200,230,255,.55) 22px 25px,rgba(200,230,255,0) 25px 60px); opacity:0; }
    .wxl { position:absolute; left:0; top:0; width:1080px; height:1920px; background:rgba(230,240,255,.85); opacity:0; }
    .cdc { position:absolute; left:0; right:0; margin:0 auto; top:1430px; width:fit-content; display:flex; gap:14px; }
    .cd { padding:10px 26px 16px; border-radius:999px; background:#fff; color:#2a1366; font:400 50px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #4fd1ff,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .ep { position:absolute; left:60px; right:60px; top:420px; padding:24px 26px 30px; border-radius:44px; background:#1b0f47; box-shadow:0 0 0 7px #ffd43b,0 0 70px rgba(123,92,255,.6),0 24px 60px rgba(0,0,0,.55); text-align:center; opacity:0; }
    .ep > b { display:block; font:400 76px/1 "Lilita One",sans-serif; color:#ffe14a; margin-bottom:24px; white-space:nowrap; }
    .tr { display:flex; justify-content:space-between; margin-bottom:24px; }
    .ti { width:166px; opacity:0; }
    .ti i { display:block; width:150px; height:150px; margin:0 auto; border-radius:50%; font-size:84px; line-height:150px; font-style:normal; box-shadow:0 0 0 5px #fff,0 8px 0 rgba(0,0,0,.3); }
    .ti span { display:block; margin-top:10px; font:400 32px "Lilita One",sans-serif; color:#fff; }
    .ti em { display:block; font-style:normal; font-size:26px; color:#ffd43b; letter-spacing:2px; }
    .ac { display:flex; align-items:center; gap:20px; height:118px; margin-top:14px; padding:0 26px; border-radius:28px; background:rgba(255,255,255,.1); opacity:0; }
    .ac i { font-size:70px; font-style:normal; line-height:1; }
    .ac span { width:390px; text-align:left; font:400 52px "Lilita One",sans-serif; color:#fff; white-space:nowrap; }
    .ac .pb { flex:1; height:30px; border-radius:15px; background:rgba(255,255,255,.18); overflow:hidden; }
    .ac .pb s { display:block; width:100%; height:100%; background:linear-gradient(90deg,#ffd43b,#ff4f8b); transform-origin:0 50%; transform:scaleX(0); }
    .mpl { position:absolute; left:0; right:0; margin:0 auto; top:1440px; width:fit-content; padding:12px 40px 18px; border-radius:999px; background:#fff; color:#2a1366; font:400 54px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .wp { position:absolute; left:110px; right:110px; top:430px; height:600px; border-radius:46px; overflow:hidden; background:linear-gradient(#7fd8ff,#d6f4ff 60%,#f4d58d 61%,#e2b862); box-shadow:0 0 0 8px #ffd43b,0 26px 60px rgba(0,0,0,.5); text-align:center; opacity:0; }
    .wp i { position:absolute; left:0; right:0; top:110px; font-size:260px; line-height:1; font-style:normal; }
    .wp span { position:absolute; left:0; right:0; margin:0 auto; top:420px; width:fit-content; padding:10px 34px 16px; border-radius:20px; background:#fff; color:#e8364f; font:400 62px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #8a5a2b; }
    .cbb { position:absolute; padding:16px 36px 22px; border-radius:40px 40px 40px 8px; background:#fff; color:#2a1366; font:400 60px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 14px 36px rgba(0,0,0,.4); opacity:0; }
    .nb { position:absolute; left:0; right:0; margin:0 auto; top:1520px; width:fit-content; padding:14px 44px 20px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 56px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff,0 14px 36px rgba(0,0,0,.45); opacity:0; }
    .vf { position:absolute; left:0; right:0; top:1640px; text-align:center; font-size:110px; line-height:1; opacity:0; }
    .pe { position:absolute; font-size:120px; line-height:1; opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div class="bgx" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 30%,#1aa3a8 0,#0b6f86 40%,#07405e 75%,#052a44 100%)"></div><div class="tsun"></div><div class="ray" id="s01-ray"></div><div class="twv" style="top:1640px"></div><div class="twv" style="top:1760px;background:rgba(255,255,255,.07)"></div><div class="tpalm" id="s01-pl" style="left:-250px;top:1300px;transform:rotate(12deg)">🌴</div><div class="tpalm" id="s01-pr" style="right:-260px;top:1260px;transform:scaleX(-1) rotate(10deg)">🌴</div><div class="stars" id="s01-st"></div>
      __FW__
      <div id="s01-wxn" class="wxn"></div><div id="s01-wxr" class="wxr"></div><div id="s01-wxl" class="wxl"></div>
      <div id="s01-al" class="alarm"></div>
      <div id="s01-plc" class="plc"><i>🚨 ALARM 🚨</i><b>ICH BIN</b><b id="s01-plw" style="color:#ffe14a">PLEITE!</b></div>
      <div id="s01-kt" class="kt"><small>💳 KONTOSTAND</small><b id="s01-ktn">9.999 €</b></div>
      <div id="s01-pig" class="pig">🐷</div><div id="s01-crk" class="crk">💥</div>
      __MONEY__
      <div id="s01-isl" class="isl"><s style="left:60px;top:40px">☁️</s><s style="left:560px;top:70px">☀️</s><i id="s01-isi">🏝️</i><s style="left:90px;top:470px">🐬</s><s style="left:600px;top:480px">⛵</s></div>
      <div id="s01-stmp" class="stmp">✅ INSEL GEKAUFT!</div>
      <div id="s01-b1" class="bn g">🏠 FOLGEN = DEIN HAUS!</div>
      <div id="s01-hs" class="hs"><i id="s01-hsi">🏡</i><span id="s01-hsn">@dein.name</span></div>
      <div id="s01-fbt" class="fbt">➕ Folgen</div><div id="s01-fbo" class="fbt ok">✓ Gefolgt</div><div id="s01-tap" class="tap">👆</div>
      <div id="s01-b2" class="bn y">⏳ SPIELSTART IN</div>
      <div id="s01-fc" class="fc"><b id="s01-fn">3</b></div>
      <div id="s01-ft" class="ft">TAGEN!</div>
      <div id="s01-fs" class="fs">🎮 Sonntag, 20.12. · 15 Uhr</div>
      <div id="s01-hg0" class="hg" style="left:90px;top:620px">⏳</div><div id="s01-hg1" class="hg" style="left:870px;top:640px">⏰</div>
      <div id="s01-b3" class="bn p">🧺 ES GEHT UMS SAMMELN!</div>
      <div id="s01-ic0" class="ico" style="left:40px">🎣</div><div id="s01-ic1" class="ico" style="left:390px">🏅</div><div id="s01-ic2" class="ico" style="left:740px">🧩</div>
      <div id="s01-il0" class="icl" style="left:40px">Angeln</div><div id="s01-il1" class="icl" style="left:390px">Erfolge</div><div id="s01-il2" class="icl" style="left:740px">Sticker</div>
      __FG__
      <div id="s01-fct" class="fct">🎣 Über 40 Fänge sammeln!</div>
      <div class="cdc"><div id="s01-cd0" class="cd">🌙 Nachts</div><div id="s01-cd1" class="cd">🌧️ Regen</div><div id="s01-cd2" class="cd">⛈️ Sturm</div></div>
      __EP__
      <div id="s01-mpl" class="mpl">🐚 Jede Stufe = +10 Muscheln</div>
      <div id="s01-b4" class="bn g">🎰 VERLOSUNG!</div><div id="s01-b8" class="bn p">🎁 ÜBERRASCHUNG!</div>
      __DRAW__
      <div id="s01-b5" class="bn p">🔥 SPIELSTART RÜCKT NÄHER!</div>
      <div id="s01-b6" class="bn y">⏰ LETZTE CHANCE!</div>
      <div id="s01-wp" class="wp"><i id="s01-wpi">🚧</i><span>❓ DEIN WUNSCH HIER</span></div>
      __CB__
      <div id="s01-nb" class="nb">💬 Schreib's in die Kommentare!</div><div id="s01-vf" class="vf">👇</div>
      <div id="s01-b7" class="bn g">➕ FOLG MIR & ZIEH EIN!</div>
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
      const WIG = (sel, t0, t1, r) => { const n = Math.floor((t1 - t0) / .3); if (n > 0) tl.fromTo(sel, { rotation: -(r || 2) }, { rotation: r || 2, duration: .3, yoyo: true, repeat: n - 1, ease: "sine.inOut", immediateRender: false }, t0); };
      const LL = D.L;
      tl.set("#s01-fl", { opacity: 0 }, 0);
      tl.fromTo("#s01-pl", { rotation: 12 }, { rotation: 16, duration: 2.5, yoyo: true, repeat: Math.ceil(D.end / 2.5), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-pr", { rotation: 10 }, { rotation: 6, duration: 2.8, yoyo: true, repeat: Math.ceil(D.end / 2.8), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 90, duration: D.end + 1.5, ease: "none" }, 0);
      tl.fromTo("#s01-st", { backgroundPosition: "0px 0px,40px 30px" }, { backgroundPosition: "0px -260px,40px -170px", duration: D.end + 1.5, ease: "none" }, 0);
      // HOOK: Ich bin pleite (ab Bild 0)
      tl.set(["#s01-plc","#s01-kt","#s01-pig","#s01-al"], { opacity: 1 }, 0);
      tl.fromTo("#s01-plc", { scale: 1.3, rotation: -4 }, { scale: 1, rotation: -2, duration: .3, ease: "back.out(2.5)" }, 0);
      tl.fromTo("#s01-plw", { scale: 1 }, { scale: 1.1, duration: .14, yoyo: true, repeat: 13, ease: "sine.inOut", immediateRender: false }, .2);
      tl.fromTo("#s01-al", { opacity: 1 }, { opacity: .2, duration: .22, yoyo: true, repeat: Math.floor((LL.L3[0] - .3) / .22), ease: "sine.inOut", immediateRender: false }, 0);
      tl.to("#s01-al", { opacity: 0, duration: .25 }, LL.L3[0] - .2);
      const KT = { v: 9999 }; tl.fromTo(KT, { v: 9999 }, { v: 0, duration: .9, ease: "power2.in", onUpdate: () => { const e = document.getElementById("s01-ktn"); if (e) e.textContent = (KT.v < .5 ? "0,00" : Math.round(KT.v).toLocaleString("de-DE")) + " €"; } }, 0);
      tl.fromTo("#s01-kt", { x: 0 }, { x: 12, duration: .06, yoyo: true, repeat: 9, ease: "none", immediateRender: false }, .8);
      tl.fromTo("#s01-pig", { rotation: -8, scale: 1 }, { rotation: 8, scale: 1.05, duration: .08, yoyo: true, repeat: 7, ease: "none", immediateRender: false }, 0);
      tl.to("#s01-pig", { opacity: 0, scale: 1.4, duration: .12 }, D.pl + .1);
      tl.fromTo("#s01-crk", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1.2, duration: .18, ease: "back.out(3)" }, D.pl + .1); tl.to("#s01-crk", { opacity: 0, scale: 1.6, duration: .3 }, D.pl + .45);
      [0,1,2,3,4,5,6,7].forEach(k => { const a = -Math.PI / 2 + (k - 3.5) * .32;
        tl.fromTo("#s01-mo" + k, { opacity: 1, x: 0, y: 0, rotation: 0, scale: .5 }, { x: Math.cos(a) * 520, y: Math.sin(a) * 700, rotation: (k % 2 ? 1 : -1) * 360, scale: 1.2, duration: .9, ease: "power2.out", immediateRender: false }, D.pl + .1 + k * .03);
        tl.to("#s01-mo" + k, { opacity: 0, duration: .25 }, D.pl + .9 + k * .03); });
      FLASH(0, .5); SHAKE(.02); SHAKE(D.pl + .1); FLASH(D.pl + .1, .4); FIRE(5, D.pl + .1);
      // Insel gekauft
      OUT("#s01-kt", D.ins);
      tl.fromTo("#s01-isl", { opacity: 0, scale: .3, rotation: -10 }, { opacity: 1, scale: 1, rotation: 0, duration: .4, ease: "back.out(1.8)" }, D.ins - .25);
      tl.fromTo("#s01-isi", { y: 0 }, { y: -20, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.ins + .2);
      tl.fromTo("#s01-stmp", { opacity: 0, xPercent: -50, scale: 2.4, rotation: -8 }, { opacity: 1, xPercent: -50, scale: 1, rotation: -8, duration: .25, ease: "back.out(2.5)" }, D.gek);
      SHAKE(D.gek); FLASH(D.gek, .35); FIRE(0, D.gek); FIRE(1, D.gek + .15); BURST(D.gek, "1000px");
      ["#s01-plc","#s01-isl","#s01-stmp"].forEach(s => OUT(s, LL.L3[0]));
      // Folgen = eigenes Haus
      SLAM("#s01-b1", LL.L3[0] + .02); BOB("#s01-b1", LL.L3[0] + .35, LL.L4[0]);
      tl.fromTo("#s01-hs", { opacity: 0, y: 160, scale: .8 }, { opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.8)" }, LL.L3[0] + .05);
      IN("#s01-fbt", LL.L3[0] + .25);
      tl.fromTo("#s01-tap", { opacity: 0, x: 120, y: 120 }, { opacity: 1, x: 0, y: 0, duration: .3, ease: "power2.out" }, D.folgt - .35);
      tl.fromTo("#s01-tap", { scale: 1 }, { scale: .8, duration: .1, yoyo: true, repeat: 1, immediateRender: false }, D.folgt);
      tl.to("#s01-fbt", { opacity: 0, duration: .05 }, D.folgt + .1); tl.fromTo("#s01-fbo", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: .2, ease: "back.out(3)" }, D.folgt + .1);
      tl.to("#s01-tap", { opacity: 0, duration: .2 }, D.folgt + .5);
      tl.fromTo("#s01-hsi", { scale: 0, y: 80 }, { scale: 1, y: 0, duration: .4, ease: "back.out(2.2)" }, D.haus - .15); FIRE(3, D.haus);
      tl.fromTo("#s01-hsn", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.namen - .05); FLASH(D.namen, .25); BURST(D.namen, "980px");
      tl.fromTo("#s01-hsn", { scale: 1 }, { scale: 1.08, duration: .18, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.namen + .3);
      ["#s01-b1","#s01-hs","#s01-fbo"].forEach(s => OUT(s, LL.L4[0]));
      // Countdown (Mitte)
      SLAM("#s01-b2", LL.L4[0] + .02); BOB("#s01-b2", LL.L4[0] + .35, LL.L5[0]); IN("#s01-fc", D.sonn - .2);
      tl.fromTo("#s01-fn", { rotationX: -90 }, { rotationX: 0, duration: .45, ease: "back.out(1.8)" }, D.sonn);
      SLAM("#s01-ft", D.sonn + .25); IN("#s01-fs", D.uhr - .1); FLASH(D.sonn, .3); SHAKE(D.sonn); FIRE(0, D.spiel); FIRE(1, D.spiel + .15); BURST(D.spiel, "900px");
      [0,1].forEach(k => { tl.fromTo("#s01-hg" + k, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(3)" }, D.sonn + .1 + k * .1); WIG("#s01-hg" + k, D.sonn + .4, LL.L5[0] - .2, 18); });
      WIG("#s01-fc", D.uhr, LL.L5[0] - .2, 2.5);
      ["#s01-b2","#s01-fc","#s01-ft","#s01-fs","#s01-hg0","#s01-hg1"].forEach(s => OUT(s, LL.L5[0]));
      // Sammeln
      SLAM("#s01-b3", LL.L5[0] + .02); FLASH(LL.L5[0], .2);
      [0,1,2].forEach(k => { tl.fromTo("#s01-ic" + k, { opacity: 0, scale: 0, rotation: -25 }, { opacity: 1, scale: 1, rotation: 0, duration: .3, ease: "back.out(2.5)" }, LL.L5[0] + .2 + k * .15);
        tl.fromTo("#s01-il" + k, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .25 }, LL.L5[0] + .35 + k * .15);
        tl.fromTo("#s01-ic" + k, { y: 0 }, { y: -30, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.samm + k * .08); });
      FIRE(2, D.samm); BURST(D.samm, "850px");
      [0,1,2].forEach(k => { OUT("#s01-ic" + k, LL.L6[0]); OUT("#s01-il" + k, LL.L6[0]); });
      tl.to("#s01-b3", { opacity: 0, duration: .2 }, LL.L6[0] - .2);
      // Angeln: Fisch-Album mit Seltenheiten
      tl.fromTo("#s01-fg", { opacity: 0, y: 150, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.7)" }, LL.L6[0]);
      IN("#s01-fct", D.vier - .1);
      const span = (D.stern - D.stief) / 8;
      [0,1,2,3,4,5,6,7,8].forEach(k => { const t = D.stief + k * span;
        tl.fromTo("#s01-z" + k, { opacity: 0, scale: 1.6, rotation: k % 2 ? 10 : -10 }, { opacity: 1, scale: 1, rotation: 0, duration: .2, ease: "back.out(2.5)" }, t); });
      tl.fromTo("#s01-z8", { scale: 1 }, { scale: 1.12, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.stern + .2);
      tl.fromTo("#s01-z8", { boxShadow: "inset 0 0 0 6px #ff4fd8" }, { boxShadow: "inset 0 0 0 10px #ff4fd8, 0 0 60px #ff4fd8", duration: .25, yoyo: true, repeat: 5, immediateRender: false }, D.stern);
      FLASH(D.stern, .3); FIRE(4, D.stern); BURST(D.stern + .05, "780px");
      tl.fromTo("#s01-fg", { y: 0 }, { y: -8, duration: .5, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.stief);
      // nachts / Regen / Sturm
      tl.to("#s01-fct", { opacity: 0, duration: .2 }, D.nacht - .25);
      tl.fromTo("#s01-wxn", { opacity: 0 }, { opacity: 1, duration: .3 }, D.nacht - .1); IN("#s01-cd0", D.nacht - .05);
      tl.fromTo("#s01-wxr", { opacity: 0, y: -200 }, { opacity: .9, y: 0, duration: .3 }, D.regen - .05);
      tl.fromTo("#s01-wxr", { backgroundPosition: "0px 0px" }, { backgroundPosition: "-120px 600px", duration: LL.L8[0] - D.regen + .3, ease: "none", immediateRender: false }, D.regen);
      IN("#s01-cd1", D.regen - .05); IN("#s01-cd2", D.sturm - .05);
      [0, .18, .5].forEach(d => tl.fromTo("#s01-wxl", { opacity: .9 }, { opacity: 0, duration: .15, immediateRender: false }, D.sturm + d)); SHAKE(D.sturm); SHAKE(D.sturm + .5);
      tl.fromTo("#s01-z6", { scale: 1 }, { scale: 1.15, duration: .15, yoyo: true, repeat: 3, immediateRender: false }, D.nacht);
      ["#s01-fg","#s01-cd0","#s01-cd1","#s01-cd2","#s01-wxn","#s01-wxr"].forEach(s => OUT(s, LL.L8[0]));
      // Erfolge Bronze bis Diamant
      tl.fromTo("#s01-ep", { opacity: 0, y: 150, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.7)" }, LL.L8[0]);
      const EZ = { v: 0 }; tl.fromTo(EZ, { v: 0 }, { v: 50, duration: D.erf - LL.L8[0] + .3, ease: "power2.out", onUpdate: () => { const e = document.getElementById("s01-ec"); if (e) e.textContent = Math.round(EZ.v); } }, LL.L8[0] + .1);
      const tsp = (D.diam - D.bron) / 4;
      [0,1,2,3,4].forEach(k => { tl.fromTo("#s01-ti" + k, { opacity: 0, y: 60, scale: .5 }, { opacity: 1, y: 0, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.bron + k * tsp - .05);
        tl.fromTo("#s01-ti" + k, { y: 0 }, { y: -14, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.diam + .3 + k * .06); });
      [0,1,2,3].forEach(k => { tl.fromTo("#s01-ac" + k, { opacity: 0, x: k % 2 ? 200 : -200 }, { opacity: 1, x: 0, duration: .25, ease: "back.out(2)" }, LL.L8[0] + .3 + k * .15);
        tl.fromTo("#s01-pb" + k, { scaleX: 0 }, { scaleX: 1, duration: 1.3, ease: "power2.out" }, LL.L8[0] + .5 + k * .2 + k * .25); });
      IN("#s01-mpl", D.diam - .2); FLASH(D.diam, .3); FIRE(5, D.diam); FIRE(2, D.diam + .15); BURST(D.diam, "640px");
      ["#s01-ep","#s01-mpl"].forEach(s => OUT(s, LL.L9[0]));
      // Verlosung
      SLAM("#s01-b4", LL.L9[0] + .02); FLASH(LL.L9[0], .35); SHAKE(LL.L9[0]); FIRE(0, LL.L9[0] + .1); FIRE(1, LL.L9[0] + .25); BOB("#s01-b4", LL.L9[0] + .35, LL.L12[0]);
      const DRAWS = [[0, LL.L10[0], D.g1, LL.L12[0]], [1, LL.L12[0], D.g2, LL.L14[0]], [2, LL.L14[0], D.g3, LL.L16[0]]];
      DRAWS.forEach(([k, t0, tg, nx]) => {
        tl.fromTo("#s01-d" + k, { opacity: 0, y: 200, rotation: 5 }, { opacity: 1, y: 0, rotation: -1, duration: .35, ease: "back.out(1.5)" }, t0);
        tl.fromTo("#s01-ie" + k, { scale: .5, rotation: -20 }, { scale: 1, rotation: 0, duration: .4, ease: "back.out(2.5)" }, t0 + .1);
        tl.fromTo("#s01-ie" + k, { y: 0 }, { y: -24, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor((nx - t0 - .9) / .3)), ease: "sine.inOut", immediateRender: false }, t0 + .5);
        tl.fromTo("#s01-d" + k + " s", { scale: 0 }, { scale: 1, duration: .25, stagger: .06, ease: "back.out(3)" }, t0 + .2);
        REEL2("s01-rl" + k, t0 + .35, tg);
        tl.fromTo("#s01-d" + k, { rotation: -1 }, { rotation: 1.5, duration: .25, yoyo: true, repeat: Math.max(1, Math.floor((tg - t0 - .5) / .25)), ease: "sine.inOut", immediateRender: false }, t0 + .4);
        tl.fromTo("#s01-d" + k, { scale: 1 }, { scale: 1.05, duration: .15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, tg);
        SLAM("#s01-gw" + k, tg + .03); FLASH(tg, .4); SHAKE(tg); FIRE(2, tg); FIRE(3, tg + .12); FIRE(0, tg + .25); BURST(tg + .05, "1100px");
        OUT("#s01-d" + k, nx); OUT("#s01-gw" + k, nx); });
      OUT("#s01-b4", LL.L12[0]); SLAM("#s01-b8", LL.L12[0] + .02); FLASH(LL.L12[0], .3); BOB("#s01-b8", LL.L12[0] + .35, LL.L16[0]); OUT("#s01-b8", LL.L16[0]);
      // Countdown 2: rückt näher
      SLAM("#s01-b5", LL.L16[0] + .02); FLASH(LL.L16[0], .3);
      tl.fromTo("#s01-fc", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }, LL.L16[0] + .1);
      tl.fromTo("#s01-ft", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)", immediateRender: false }, LL.L16[0] + .3);
      tl.fromTo("#s01-fs", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .25, immediateRender: false }, LL.L16[0] + .45);
      [0,1].forEach(k => { tl.fromTo("#s01-hg" + k, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(3)", immediateRender: false }, LL.L16[0] + .2); WIG("#s01-hg" + k, LL.L16[0] + .45, LL.L17[0] - .2, 20); });
      tl.fromTo("#s01-fc", { scale: 1 }, { scale: 1.1, duration: .12, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.naeh);
      SHAKE(D.naeh); FIRE(4, D.naeh); BURST(D.naeh, "800px");
      ["#s01-b5","#s01-fc","#s01-ft","#s01-fs","#s01-hg0","#s01-hg1"].forEach(s => OUT(s, LL.L17[0]));
      // Letzte Chance: Wünsche kommentieren
      SLAM("#s01-b6", LL.L17[0] + .02); FLASH(LL.L17[0], .3); BOB("#s01-b6", LL.L17[0] + .35, LL.L18[0]);
      tl.set("#s01-al", { opacity: 0 }, LL.L17[0]);
      tl.fromTo("#s01-al", { opacity: .8 }, { opacity: .1, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.chance - .1);
      tl.to("#s01-al", { opacity: 0, duration: .2 }, D.chance + 1.1);
      tl.fromTo("#s01-wp", { opacity: 0, y: 150 }, { opacity: 1, y: 0, duration: .35, ease: "back.out(1.7)" }, LL.L17[0] + .1);
      WIG("#s01-wpi", LL.L17[0] + .4, LL.L18[0] - .2, 6);
      [[0, D.geb - .1], [1, D.idee - .1], [2, D.komm - .5]].forEach(([k, t]) => {
        tl.fromTo("#s01-cb" + k, { opacity: 0, scale: 0, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.5)" }, t);
        tl.fromTo("#s01-cb" + k, { y: 0 }, { y: -12, duration: .35, yoyo: true, repeat: Math.max(1, Math.floor((LL.L18[0] - t - .6) / .35)), ease: "sine.inOut", immediateRender: false }, t + .4); });
      IN("#s01-nb", D.komm - .1); tl.fromTo("#s01-vf", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .25, immediateRender: false }, D.komm);
      tl.fromTo("#s01-vf", { y: 0 }, { y: 26, duration: .22, yoyo: true, repeat: Math.max(1, Math.floor((LL.L18[0] - D.komm - .4) / .22)), ease: "sine.inOut", immediateRender: false }, D.komm + .3);
      FIRE(3, D.komm); FIRE(1, D.los);
      ["#s01-b6","#s01-wp","#s01-cb0","#s01-cb1","#s01-cb2","#s01-nb","#s01-vf"].forEach(s => OUT(s, LL.L18[0]));
      // Schluss: Folg mir & zieh ein
      SLAM("#s01-b7", LL.L18[0] + .02); FLASH(LL.L18[0], .35); SHAKE(LL.L18[0]);
      tl.fromTo("#s01-hs", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)", immediateRender: false }, LL.L18[0] + .05);
      tl.fromTo("#s01-hsi", { scale: 1 }, { scale: 1.08, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, LL.L18[0] + .4);
      tl.fromTo("#s01-fbt", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)", immediateRender: false }, LL.L18[0] + .2);
      tl.fromTo("#s01-fbt", { scale: 1 }, { scale: 1.1, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, LL.L18[0] + .5);
      tl.fromTo("#s01-fs", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: .25, immediateRender: false }, D.zieh);
      tl.set("#s01-fs", { top: 1320 }, D.zieh - .01);
      FIRE(0, D.zieh); FIRE(1, D.zieh + .1); FIRE(2, D.zieh + .25); BURST(D.zieh, "900px");
      CNJ.forEach((c, i) => { const [side, dx, dy, rot, dl] = c; const t = D.zieh + dl;
        tl.fromTo("#s01-cn" + i, { opacity: 1, x: 0, y: 0, rotation: 0 }, { x: dx, y: dy, rotation: rot, duration: .8, ease: "power2.out", immediateRender: false }, t);
        tl.to("#s01-cn" + i, { opacity: 0, duration: .3 }, t + .8); });
      CFJ.forEach((c, i) => { const [d, dl, rot, dx] = c; const rep = Math.ceil((D.end + 2) / d);
        tl.fromTo("#s01-cf" + i, { y: -80 - dl * 300, x: 0, rotation: 0 }, { y: 2050, x: dx, rotation: rot, duration: d, repeat: rep, ease: "none" }, 0); });
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🎉✨🥳✨🎊✨⭐'))
html=(html.replace('__CSS__',CSS).replace('__BASE__',BASE).replace('__HELP__',HELP).replace('__DRAW__',DR).replace('__FG__',FG).replace('__EP__',EP).replace('__MONEY__',MONEY).replace('__CB__',CB).replace('__SP__',SP).replace('__CF__',CF).replace('__CN__',CN).replace('__PE__',PE).replace('__FW__',FW)
 .replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__CFJ__',json.dumps(CFJ)).replace('__CNJ__',json.dumps(CNJ)))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
