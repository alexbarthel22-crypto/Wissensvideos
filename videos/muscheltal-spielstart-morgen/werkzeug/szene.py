#!/usr/bin/env python3
"""„Spielstart morgen“ (19.12.): scenes/s01.html aus timings.json.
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
D=dict(L={k:[st(k),en(k)] for k in L},
 tau=w('L1','tausend'),knopf=w('L1','knopf'),morg=w('L2','morgen'),fz=w('L2','fünfzehn'),gedr=w('L2','gedrückt'),
 karte=w('L3','karte'),spiel=w('L3','spiel'),laeuft=w('L3','läufst'),
 fuenf=w('L4','fünf'),kok=w('L4','kokos'),sun=w('L4','sunken'),welt=w('L4','weltenbaum'),wint=w('L4','winter'),
 ang=w('L5','flaschenpost'),sam=w('L5','wale'),jobs=w('L5','geheimer'),erf=w('L5','insel'),nach=w('L5','niemand'),
 huet=w('L6','hütte'),foll=w('L6','follower'),nam=w('L6','namen'),
 gibt=w('L7','gibt'),tt=w('L7','tiktok'),zw=w('L7','zweites'),
 folg=st('L8'),zieh=w('L8','ziehst'),morg2=w('L8','morgen'),eig=w('L8','eigenen'),
 m3=st('L9'),uhr3=w('L9','uhr'),dabei=w('L9','dabei'),end=en('L9'))
NM=[n for n in rnd.sample(R,60) if 5<=len(n.lstrip('@'))<=13][:14]
PILLS=''.join(f'<div class="np" id="s01-np{k}" style="left:{x}px;top:{y}px">@{n.lstrip("@")}</div>' for k,(n,(x,y)) in enumerate(zip(NM,[(70,1450),(410,1450),(720,1450),(130,1535),(470,1535),(60,560),(700,560),(380,575)])))
AV=''.join(f'<div class="av" id="s01-av{k}"><i>{e}</i><span>@{n.lstrip("@")[:9]}</span></div>' for k,(e,n) in enumerate(zip('🧑👩🧔👧🧑‍🦱',NM[8:13])))
CARDS=[('🍾','Flaschenpost','linear-gradient(135deg,#1f6fd8,#0b2a6e)'),('🐋','Wal-Sichtung','linear-gradient(135deg,#17b3a3,#0b4a5e)'),('🔐','Geheimer Tresor','linear-gradient(135deg,#b07cff,#3a1478)'),('🏰','Versteckte Insel','linear-gradient(135deg,#ff6fa8,#6e1a5c)')]
CD=''.join(f'<div class="gc" id="s01-gc{k}" style="left:{90+(k%2)*470}px;top:{470+(k//2)*420}px;background:{g}"><i>{e}</i><span>{n}</span></div>' for k,(e,n,g) in enumerate(CARDS))
CH=''.join(f'<div class="ch" id="s01-ch{k}"><em>{k+1}/5</em>{t}</div>' for k,t in enumerate(['🏝️ Haupt-Insel','🥥 Kokos-Küste','🫧 Sunken Pearl','🌳 Weltenbaum','🎄 Winter-Herz']))
COLS=['#ffd43b','#ff4f8b','#4fd1ff','#7bff7a','#b98cff','#ff9f1c','#ffffff']
CF='';CFJ=[]
for i in range(34):
    x=rnd.randint(0,1060);d=rnd.uniform(3.5,6);dl=rnd.uniform(0,5);c=rnd.choice(COLS);wd=rnd.choice([14,18]);ht=rnd.choice([8,10,26])
    CF+=f'<i class="cf" id="s01-cf{i}" style="left:{x}px;width:{wd}px;height:{ht}px;background:{c};opacity:0"></i>';CFJ.append([round(d,2),round(dl,2),rnd.choice([-1,1])*rnd.randint(180,720),rnd.randint(-120,120)])
FW='';FWS=[[300,640,'#ffd43b'],[790,560,'#ff4f8b'],[540,1300,'#4fd1ff'],[230,1150,'#7bff7a']]
for f,(x,y,c) in enumerate(FWS):
    FW+=''.join(f'<i class="fw" id="s01-fw{f}_{k}" style="left:{x}px;top:{y}px;background:{c};box-shadow:0 0 14px {c}"></i>' for k in range(18))
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🎉✨🥳✨🎊✨⭐'))
html=r"""<template>
__CSS__
  <style>
__BASE__
    .sp { position:absolute; left:500px; font-size:90px; line-height:1; opacity:0; }
    .gb { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; }
    .vg { position:absolute; left:0; top:0; width:1080px; height:1920px; background:radial-gradient(circle at 50% 45%,rgba(0,0,0,0) 30%,rgba(0,10,30,.55) 100%); }
    .kb { position:absolute; left:240px; top:640px; width:600px; height:600px; }
    .kb .gl { position:absolute; left:-60px; top:-60px; width:720px; height:720px; border-radius:50%; background:radial-gradient(circle,rgba(255,80,120,.75) 0,rgba(255,80,120,0) 68%); }
    .kb .c { position:absolute; left:0; top:0; width:600px; height:600px; border-radius:50%; background:radial-gradient(circle at 38% 30%,#ff8fa3 0,#ff2d55 42%,#b0002a 100%); box-shadow:0 34px 0 #6e0019,0 0 0 16px rgba(255,255,255,.95),0 50px 90px rgba(0,0,0,.55); }
    .kb .c b { position:absolute; left:0; top:0; width:600px; height:600px; display:flex; align-items:center; justify-content:center; padding-left:40px; box-sizing:border-box; font:400 300px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 12px 0 rgba(0,0,0,.25); }
    .chn { position:absolute; left:-210px; top:255px; width:1020px; height:90px; border-radius:45px; background:repeating-linear-gradient(90deg,#eef1f5 0 46px,#8d96a3 46px 54px,#c3cad4 54px 100px,#5e6773 100px 108px); box-shadow:0 10px 0 rgba(0,0,0,.35),inset 0 -14px 0 rgba(0,0,0,.18); }
    .lk { position:absolute; left:0; top:300px; width:600px; text-align:center; font-size:250px; line-height:1; filter:drop-shadow(0 14px 0 rgba(0,0,0,.35)); }
    .kl { position:absolute; left:0; right:0; margin:0 auto; top:1330px; width:fit-content; padding:16px 50px 24px; border-radius:999px; background:#fff; color:#b0002a; font:400 84px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 12px 0 rgba(0,0,0,.25); }
    .cnt { position:absolute; left:0; right:0; margin:0 auto; top:250px; width:fit-content; padding:20px 46px 26px; border-radius:36px; background:#10162e; box-shadow:0 0 0 7px #ffd43b,0 20px 50px rgba(0,0,0,.5); text-align:center; }
    .cnt b { display:block; font:400 150px/1 "Lilita One",sans-serif; color:#ffd43b; white-space:nowrap; }
    .cnt small { display:block; margin-top:6px; font:400 52px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; }
    .np { position:absolute; padding:10px 26px 14px; border-radius:999px; background:rgba(255,255,255,.95); color:#2a1366; font:400 40px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.3); opacity:0; }
    .stm { position:absolute; left:0; right:0; margin:0 auto; top:270px; width:fit-content; padding:16px 50px 24px; border:12px solid #ffd43b; border-radius:30px; background:#ff2d55; color:#fff; font:400 120px/1 "Lilita One",sans-serif; white-space:nowrap; transform:rotate(-4deg); box-shadow:0 18px 40px rgba(0,0,0,.45); opacity:0; }
    .stm2 { top:1430px; font-size:96px; background:#2a1366; transform:rotate(3deg); }
    .tp { position:absolute; left:560px; top:1000px; font-size:170px; line-height:1; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.3)); }
    .ch { position:absolute; left:0; right:0; margin:0 auto; top:1360px; width:fit-content; display:flex; align-items:center; gap:22px; padding:16px 44px 22px 18px; border-radius:999px; background:#fff; color:#2a1366; font:400 74px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #ffd43b,0 18px 40px rgba(0,0,0,.45); opacity:0; }
    .ch em { font-style:normal; padding:12px 20px 16px; border-radius:999px; background:#2a1366; color:#ffd43b; font-size:46px; line-height:1; }
    .wk { position:absolute; left:470px; top:1170px; font-size:130px; line-height:1; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.35)); }
    .gc { position:absolute; width:430px; height:380px; border-radius:46px; box-shadow:0 0 0 8px #fff,0 24px 50px rgba(0,0,0,.4); text-align:center; opacity:0; }
    .gc i { display:block; padding-top:40px; font-size:190px; line-height:1; font-style:normal; filter:drop-shadow(0 12px 0 rgba(0,0,0,.2)); }
    .gc:after { content:"?"; position:absolute; right:22px; top:14px; width:70px; height:70px; border-radius:50%; background:#ffd43b; color:#2a1366; font:400 54px/70px "Lilita One",sans-serif; }
    .gc span { display:block; margin-top:24px; font:400 56px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.25); }
    .nbr { position:absolute; left:60px; right:60px; top:1330px; padding:22px 20px 26px; border-radius:40px; background:#fff; box-shadow:0 0 0 7px #ffd43b,0 20px 50px rgba(0,0,0,.45); text-align:center; opacity:0; }
    .nbr b { display:block; font:400 66px/1 "Lilita One",sans-serif; color:#2a1366; margin-bottom:16px; white-space:nowrap; }
    .nbr .row { display:flex; justify-content:center; gap:14px; }
    .av { width:170px; opacity:0; }
    .av i { display:block; width:120px; height:120px; margin:0 auto; border-radius:50%; background:#e0f7ff; box-shadow:0 0 0 5px #2fb3a0; font-size:84px; line-height:120px; font-style:normal; }
    .av span { display:block; margin-top:8px; font:400 26px/1 "Lilita One",sans-serif; color:#2a1366; white-space:nowrap; overflow:hidden; }
    .rg { position:absolute; left:390px; top:810px; width:300px; height:300px; border-radius:50%; box-shadow:0 0 0 12px #ffd43b,0 0 60px 10px rgba(255,212,59,.8); opacity:0; }
    .sr { position:absolute; left:80px; right:80px; top:560px; height:150px; border-radius:75px; background:#fff; box-shadow:0 20px 50px rgba(0,0,0,.45); opacity:0; overflow:hidden; }
    .sr span { position:absolute; left:40px; top:0; height:150px; display:flex; align-items:center; font:400 60px/1 "Lilita One",sans-serif; color:#2a1366; white-space:nowrap; }
    .rs { position:absolute; left:80px; right:80px; top:760px; padding:26px 30px 32px; border-radius:40px; background:rgba(255,255,255,.12); box-shadow:inset 0 0 0 5px rgba(255,255,255,.4); text-align:center; font:400 66px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; opacity:0; }
    .uq { position:absolute; left:90px; right:90px; top:1000px; padding:34px 20px 44px; border-radius:50px; background:linear-gradient(135deg,#25f4ee 0,#000 38%,#000 62%,#fe2c55 100%); box-shadow:0 0 0 10px #fff,0 30px 70px rgba(0,0,0,.6); text-align:center; opacity:0; }
    .uq i { display:block; font:400 64px/1 "Lilita One",sans-serif; font-style:normal; color:#ffd43b; }
    .uq b { display:block; margin-top:12px; font:400 130px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; text-shadow:4px 4px 0 #fe2c55,-4px -4px 0 #25f4ee; }
    .uq small { display:block; margin-top:14px; font:400 58px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; }
    .fbt { position:absolute; left:0; right:0; margin:0 auto; top:1200px; width:520px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 74px/130px "Lilita One",sans-serif; text-align:center; box-shadow:0 0 0 7px #fff,0 18px 40px rgba(0,0,0,.45); opacity:0; }
    .fbt.ok { background:#22b35a; }
    .hu { position:absolute; left:0; right:0; margin:0 auto; top:620px; width:fit-content; text-align:center; opacity:0; }
    .hu i { display:block; font-size:260px; line-height:1; font-style:normal; filter:drop-shadow(0 18px 0 rgba(0,0,0,.35)); }
    .hu span { display:inline-block; margin-top:6px; padding:10px 34px 16px; border-radius:20px; background:#fff; color:#2a1366; font:400 64px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b; }
    .ds { position:absolute; left:0; right:0; margin:0 auto; top:1440px; width:fit-content; padding:14px 44px 20px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 62px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 14px 30px rgba(0,0,0,.4); opacity:0; }
    .bd { position:absolute; left:0; right:0; margin:0 auto; top:1440px; width:fit-content; padding:18px 54px 26px; border-radius:36px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 92px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 8px #fff,0 18px 50px rgba(0,0,0,.45); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-gb" class="gb"><div class="bgx" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 38%,#1aa3a8 0,#0b6f86 40%,#07405e 75%,#052a44 100%)"></div><div class="tsun"></div><div class="ray" id="s01-ray"></div><div class="twv" style="top:1640px"></div><div class="twv" style="top:1760px;background:rgba(255,255,255,.07)"></div><div class="tpalm" id="s01-pl" style="left:-250px;top:1300px;transform:rotate(12deg)">🌴</div><div class="tpalm" id="s01-pr" style="right:-260px;top:1260px;transform:scaleX(-1) rotate(10deg)">🌴</div><div class="stars" id="s01-st"></div><div class="vg"></div></div>
      __FW__
      __PILLS__
      <div id="s01-kb" class="kb"><div class="gl" id="s01-gl"></div><div class="c" id="s01-kc"><b>▶</b></div><div class="chn" id="s01-c1" style="transform:rotate(32deg)"></div><div class="chn" id="s01-c2" style="transform:rotate(-32deg)"></div><div class="lk" id="s01-lk">🔒</div></div>
      <div id="s01-kl" class="kl">SPIEL STARTEN</div>
      <div id="s01-cnt" class="cnt"><b><span id="s01-cn">1.000</span></b><small>👀 warten auf diesen Knopf</small></div>
      <div id="s01-m1" class="stm">MORGEN</div><div id="s01-m2" class="stm stm2">⏰ 15:00 UHR</div>
      <div id="s01-tp" class="tp">👆</div>
      <div id="s01-b1" class="bn g">🗺️ DIE KARTE WIRD ZUM SPIEL!</div>
      <div id="s01-wk" class="wk">🚶</div><div id="s01-ch9" class="ch">🚶 Du läufst mittendrin!</div>
      <div id="s01-b2" class="bn y">🏝️ 5 INSELN ZU ENTDECKEN</div>
      __CH__
      <div id="s01-b3" class="bn p">🤫 PSST… GEHEIM!</div>
      __CD__
      <div id="s01-nbr" class="ds" style="top:1350px">🔍 Findest du sie?</div>
      <div id="s01-b4" class="bn g">🏠 JEDE HÜTTE = 1 FOLLOWER</div>
      <div id="s01-rg" class="rg"></div><div id="s01-ch8" class="ch">🏷️ Mit Namen drauf!</div>
      <div id="s01-sr" class="sr"><span id="s01-srt">🔍 Spiel mit echten Followern…</span></div>
      <div id="s01-rs" class="rs">❌ Sonst nirgends!</div>
      <div id="s01-uq" class="uq"><i>🏆 NUR HIER</i><b>EINZIGARTIG</b><small>auf ganz TikTok</small></div>
      <div id="s01-b5" class="bn p">➕ FOLG MIR & ZIEH EIN!</div>
      <div id="s01-hu" class="hu"><i id="s01-hui">🏡</i><br><span>@dein.name</span></div>
      <div id="s01-fbt" class="fbt">➕ Folgen</div><div id="s01-fbo" class="fbt ok">✓ Gefolgt</div>
      <div id="s01-ds" class="ds">🎮 Morgen mit eigener Hütte starten!</div>
      <div id="s01-bd" class="bd">🙋 BIST DU DABEI?</div>
      __CF__
      <div id="s01-fl" class="fl"></div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__; const CFJ = __CFJ__;
      const tl = gsap.timeline({ paused: true });
      __HELP__
      const SHAKE = (t, s) => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: s || 14, y: -(s || 14) * .6, duration: .05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const LL = D.L;
      const GB = (t, v) => tl.fromTo("#s01-gb", { opacity: 1 - v }, { opacity: v, duration: .18, immediateRender: false }, t);
      const CHIP = (s, t0, t1) => { tl.fromTo(s, { opacity: 0, scale: .5, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: .26, ease: "back.out(2.4)", immediateRender: false }, t0); if (t1) tl.to(s, { opacity: 0, scale: .8, duration: .14 }, t1 - .14); };
      // Hintergrund-Bewegung
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 60, duration: D.end, ease: "none" }, 0);
      tl.fromTo("#s01-pl", { rotation: 12 }, { rotation: 4, duration: 1.6, yoyo: true, repeat: Math.ceil(D.end / 1.6), ease: "sine.inOut" }, 0);
      // HOOK: verschlossener Knopf (ab Frame 0 sichtbar)
      tl.fromTo("#s01-kb", { scale: 1.18 }, { scale: 1, duration: .5, ease: "back.out(2)" }, 0);
      tl.fromTo("#s01-gl", { scale: .85, opacity: .6 }, { scale: 1.12, opacity: 1, duration: .4, yoyo: true, repeat: 13, ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-kl", { scale: 1.3 }, { scale: 1, duration: .4, ease: "back.out(2)" }, 0);
      tl.fromTo("#s01-cnt", { scale: 1.2 }, { scale: 1, duration: .4, ease: "back.out(2)" }, 0);
      CNT("#s01-cn", 1000, 1124, 0, 2.2);
      tl.fromTo("#s01-lk", { rotation: 0 }, { rotation: 10, duration: .08, yoyo: true, repeat: 7, ease: "none" }, D.knopf);
      [0,1,2,3,4,5,6,7].forEach(k => tl.fromTo("#s01-np" + k, { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, .25 + k * .3));
      // L2: MORGEN 15:00
      ["#s01-cnt"].forEach(s => OUT(s, D.morg));
      [0,1,2,3,4,5,6,7].forEach(k => tl.to("#s01-np" + k, { opacity: 0, y: 60, duration: .2 }, D.morg - .2 + k * .02));
      SLAM("#s01-m1", D.morg); FLASH(D.morg, .3); SHAKE(D.morg, 10);
      SLAM("#s01-m2", D.fz); tl.to("#s01-kl", { opacity: 0, duration: .15 }, D.fz - .15);
      tl.fromTo("#s01-tp", { opacity: 0, x: 160, y: 200 }, { opacity: 1, x: 0, y: 0, duration: .3, ease: "power2.out", immediateRender: false }, D.gedr - .35);
      tl.to("#s01-kc", { scale: .9, duration: .08, yoyo: true, repeat: 1 }, D.gedr);
      tl.to("#s01-c1", { x: -500, y: 900, rotation: 70, opacity: 0, duration: .55, ease: "power2.in" }, D.gedr + .05);
      tl.to("#s01-c2", { x: 500, y: 900, rotation: -70, opacity: 0, duration: .55, ease: "power2.in" }, D.gedr + .05);
      tl.to("#s01-lk", { y: 900, rotation: 40, opacity: 0, duration: .5, ease: "power2.in" }, D.gedr + .05);
      FLASH(D.gedr + .05, .5); BURST(D.gedr + .05, "880px"); FIRE(0, D.gedr + .05); FIRE(1, D.gedr + .15);
      ["#s01-m1","#s01-m2","#s01-tp"].forEach(s => tl.to(s, { opacity: 0, duration: .15 }, LL.L3[0] - .3));
      tl.to("#s01-kb", { scale: 7, opacity: 0, duration: .35, ease: "power2.in" }, LL.L3[0] - .3);
      GB(LL.L3[0] - .1, 0); FLASH(LL.L3[0] - .05, .6);
      // L3: Karte -> Spiel (Karte)
      SLAM("#s01-b1", LL.L3[0] + .05);
      tl.fromTo("#s01-wk", { opacity: 0, x: -300 }, { opacity: 1, x: 0, duration: .35, immediateRender: false }, D.laeuft - .1);
      tl.fromTo("#s01-wk", { y: 0 }, { y: -18, duration: .16, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.laeuft);
      CHIP("#s01-ch9", D.laeuft, LL.L4[0]);
      OUT("#s01-b1", LL.L4[0]); tl.to("#s01-wk", { opacity: 0, duration: .15 }, LL.L4[0] - .15);
      // L4: 5 Inseln
      SLAM("#s01-b2", LL.L4[0] + .02);
      const IS = [D.fuenf, D.kok, D.sun, D.welt, D.wint, LL.L4[1] + .2];
      for (let k = 0; k < 5; k++) CHIP("#s01-ch" + k, IS[k], IS[k + 1]);
      OUT("#s01-b2", LL.L5[0]);
      // L5: Grafik – das erwartet dich
      GB(LL.L5[0] - .12, 1); FLASH(LL.L5[0] - .1, .4);
      SLAM("#s01-b3", LL.L5[0]);
      [D.ang, D.sam, D.jobs, D.erf].forEach((t, k) => { tl.fromTo("#s01-gc" + k, { opacity: 0, scale: .3, rotation: k % 2 ? 12 : -12 }, { opacity: 1, scale: 1, rotation: 0, duration: .3, ease: "back.out(2.6)", immediateRender: false }, t);
        tl.fromTo("#s01-gc" + k, { y: 0 }, { y: -14, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, t + .35); });
      CHIP("#s01-nbr", D.nach);
      tl.fromTo("#s01-gc3", { boxShadow: "0 0 0 8px #fff,0 0 0 0 rgba(255,212,59,0)" }, { boxShadow: "0 0 0 8px #ffd43b,0 0 90px 30px rgba(255,212,59,.85)", duration: .3, yoyo: true, repeat: 3, immediateRender: false }, D.nach);
      tl.to(["#s01-gc0","#s01-gc1","#s01-gc2"], { opacity: .35, scale: .92, duration: .25 }, D.nach);
      tl.fromTo("#s01-gc3", { scale: 1 }, { scale: 1.12, duration: .25, immediateRender: false }, D.nach);
      ["#s01-b3","#s01-gc0","#s01-gc1","#s01-gc2","#s01-gc3","#s01-nbr"].forEach(s => OUT(s, LL.L6[0]));
      // L6: Hütten mit Namen (Karte)
      GB(LL.L6[0] - .1, 0); FLASH(LL.L6[0] - .05, .4);
      SLAM("#s01-b4", LL.L6[0] + .02);
      tl.fromTo("#s01-rg", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }, D.nam - .3);
      tl.fromTo("#s01-rg", { scale: 1 }, { scale: 1.1, duration: .2, yoyo: true, repeat: 3, immediateRender: false }, D.nam);
      CHIP("#s01-ch8", D.nam - .2);
      ["#s01-b4","#s01-rg","#s01-ch8"].forEach(s => OUT(s, LL.L7[0]));
      // L7: Einzigartig auf TikTok
      GB(LL.L7[0] - .12, 1); FLASH(LL.L7[0] - .1, .4);
      tl.fromTo("#s01-sr", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .22, immediateRender: false }, LL.L7[0]);
      tl.fromTo("#s01-srt", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: .55, ease: "steps(14)", immediateRender: false }, LL.L7[0] + .1);
      CHIP("#s01-rs", D.gibt);
      SLAM("#s01-uq", D.tt); FLASH(D.tt, .35); SHAKE(D.tt, 10); BURST(D.tt, "1150px"); FIRE(2, D.zw);
      ["#s01-sr","#s01-rs","#s01-uq"].forEach(s => OUT(s, LL.L8[0]));
      // L8: Folg mir & zieh ein (Karte, freie Plätze)
      GB(LL.L8[0] - .1, 0); FLASH(LL.L8[0] - .05, .35);
      SLAM("#s01-b5", LL.L8[0] + .02);
      tl.fromTo("#s01-fbt", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)", immediateRender: false }, LL.L8[0] + .1);
      tl.fromTo("#s01-tp", { opacity: 0, left: 760, top: 1420 }, { opacity: 1, left: 640, top: 1290, duration: .3, immediateRender: false }, D.zieh - .45);
      tl.to("#s01-fbt", { scale: .9, duration: .07, yoyo: true, repeat: 1 }, D.zieh - .12);
      tl.set("#s01-fbt", { opacity: 0 }, D.zieh); tl.fromTo("#s01-fbo", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: .2, immediateRender: false }, D.zieh);
      tl.to("#s01-tp", { opacity: 0, duration: .2 }, D.zieh + .3);
      tl.fromTo("#s01-hu", { opacity: 0, y: -700, scale: .7 }, { opacity: 1, y: 0, scale: 1, duration: .45, ease: "bounce.out", immediateRender: false }, D.zieh + .05);
      BURST(D.zieh + .45, "800px"); FIRE(3, D.zieh + .45);
      tl.fromTo("#s01-hui", { scale: 1 }, { scale: 1.07, duration: .25, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, D.zieh + .6);
      CHIP("#s01-ds", D.morg2);
      ["#s01-b5","#s01-hu","#s01-fbo","#s01-ds"].forEach(s => OUT(s, LL.L9[0]));
      // L9: Morgen 15 Uhr – bist du dabei?
      GB(LL.L9[0] - .1, 1); FLASH(LL.L9[0] - .05, .5);
      tl.set("#s01-c1,#s01-c2,#s01-lk", { opacity: 0 }, LL.L9[0] - .2);
      tl.fromTo("#s01-kb", { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2.2)", immediateRender: false }, LL.L9[0]);
      SLAM("#s01-m1", D.m3); SLAM("#s01-m2", D.uhr3 - .1); SHAKE(D.uhr3, 10);
      tl.fromTo("#s01-gl", { scale: .85, opacity: .6 }, { scale: 1.15, opacity: 1, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, LL.L9[0]);
      tl.set("#s01-m2", { top: 1240 }, D.uhr3 - .11);
      SLAM("#s01-bd", D.dabei - .1); FLASH(D.dabei, .4);
      FIRE(0, D.dabei); FIRE(1, D.dabei + .15); FIRE(2, D.dabei + .3); BURST(D.dabei, "900px");
      CFJ.forEach((c, i) => { const [d, dl, rot, dx] = c; const t0 = D.dabei - .2;
        tl.fromTo("#s01-cf" + i, { opacity: 1, y: -80 - dl * 200, x: 0, rotation: 0 }, { y: 2050, x: dx, rotation: rot, duration: d, ease: "none", immediateRender: false }, t0); });
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
DUR=round(D['end']+0.6,3)
html=(html.replace('__CSS__',CSS).replace('__BASE__',BASE).replace('__HELP__',HELP).replace('__PILLS__',PILLS).replace('__AV__',AV).replace('__CD__',CD).replace('__CH__',CH)
 .replace('__CF__',CF).replace('__FW__',FW).replace('__SP__',SP)
 .replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__CFJ__',json.dumps(CFJ)))
(P/'scenes/s01.html').write_text(html)
print('ok',DUR)
