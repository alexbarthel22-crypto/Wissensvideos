#!/usr/bin/env python3
"""„Eilmeldung / Breaking News“: scenes/s01.html aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stx { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'

CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stx { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'

D=dict(L={k:[st(k),en(k)] for k in L},un=w('L1','unglaub'),z937=w('L2','menschen'),ha=w('L2','haus'),ei=w('L2','eigenen'),
 au=w('L3','ausgebucht'),ko=w('L3','kokos'),ve=w('L3','verrückt'),se=w('L4','sensation'),t1k=w('L4','1.000'),sp=w('L4','spiel'),
 n63=w('L5','63'),pl=w('L5','plätze'),li=w('L6','live'),fr=w('L6','freien'),ns=w('L6','namensschild'),le=w('L6','leer'),
 fo=w('L7','folg'),dn=w('L7','dein'),na=w('L7','name'),cut=round(st('L6')-.08,3),end=en('L7'))
H=[('L1','SENSATION IN DER SÜDSEE','Was ist auf Muschel-Tal passiert?'),
 ('L2','937 MENSCHEN – 937 HÄUSER','Jedes Haus trägt den Namen seines Bewohners'),
 ('L3','HAUPT-INSEL AUSGEBUCHT','Kokos-Küste: Bauboom!'),
 ('L4','INSEL WIRD ZUM SPIEL','Start bei 1.000 Bewohnern'),
 ('L5','NUR NOCH 63 PLÄTZE FREI','Danach startet das Spiel'),
 ('L6','LIVE: FREIE HÜTTE','Kokos-Küste · Namensschild noch leer'),
 ('L7','FOLG JETZT = DEINE HÜTTE','Dein Name auf dem Schild')]
D['H']=[h[0] for h in H]
html=r"""<template>
__CSS__
  <style>
    @font-face { font-family: "Anton"; src: url("assets/fonts/Anton.woff2") format("woff2"); }
    .vg { position:absolute; inset:0; background:linear-gradient(180deg,rgba(4,10,30,.55) 0%,rgba(4,10,30,0) 22%,rgba(4,10,30,0) 58%,rgba(4,10,30,.6) 100%); }
    .bh { position:absolute; left:-60px; right:-60px; top:690px; transform:rotate(-6deg); text-align:center; }
    .bh .b1 { background:#e10f2b; color:#fff; font:400 150px/1 "Anton",sans-serif; letter-spacing:.04em; padding:26px 0 30px; box-shadow:0 0 0 10px #fff, 0 0 120px rgba(255,20,50,.9); }
    .bh .b2 { display:inline-block; margin-top:26px; background:#fff; color:#e10f2b; font:400 74px "Lilita One",sans-serif; padding:8px 46px 14px; border-radius:14px; box-shadow:0 14px 40px rgba(0,0,0,.5); }
    .st { position:absolute; left:-200px; width:1500px; height:46px; background:repeating-linear-gradient(90deg,#fff 0 80px,#e10f2b 80px 160px); transform:rotate(-6deg); opacity:.95; }
    .tb { position:absolute; left:60px; right:60px; top:250px; display:flex; align-items:center; gap:14px; opacity:0; }
    .tb .lv { background:#e10f2b; color:#fff; font:400 52px "Anton",sans-serif; letter-spacing:.05em; padding:6px 24px 8px; border-radius:10px; }
    .tb .lv i { display:inline-block; width:22px; height:22px; border-radius:50%; background:#fff; margin-right:12px; vertical-align:middle; font-style:normal; }
    .tb .ch { background:rgba(8,20,60,.92); color:#fff; font:400 50px "Lilita One",sans-serif; padding:8px 26px 12px; border-radius:10px; box-shadow:0 0 0 3px rgba(255,255,255,.35); }
    .tb .ch b { color:#ffd23f; font-weight:400; }
    .tb .tm { margin-left:auto; background:rgba(8,20,60,.92); color:#fff; font:400 50px "Anton",sans-serif; padding:6px 22px 8px; border-radius:10px; }
    .l3 { position:absolute; left:50px; right:50px; top:1215px; opacity:0; }
    .l3 .tg { display:inline-block; background:#e10f2b; color:#fff; font:400 46px "Anton",sans-serif; letter-spacing:.06em; padding:4px 22px 6px; border-radius:10px 10px 0 0; }
    .l3 .hl { position:relative; background:#fff; color:#0b1a44; font:400 72px/1.05 "Lilita One",sans-serif; padding:16px 28px 20px; border-radius:0 14px 0 0; white-space:nowrap; overflow:hidden; height:96px; box-shadow:0 18px 40px rgba(0,0,0,.45); }
    .l3 .hl span { position:absolute; left:28px; top:16px; opacity:0; }
    .l3 .sb { position:relative; background:#123a9c; color:#fff; font:400 44px "Lilita One",sans-serif; padding:10px 28px 14px; border-radius:0 0 14px 14px; white-space:nowrap; height:62px; overflow:hidden; }
    .l3 .sb span { position:absolute; left:28px; top:10px; opacity:0; }
    .tk { position:absolute; left:0; right:0; top:1500px; height:86px; background:#0b1a44; overflow:hidden; opacity:0; box-shadow:0 -4px 0 #ffd23f; }
    .tk .lb { position:absolute; left:0; top:0; bottom:0; z-index:2; background:#ffd23f; color:#0b1a44; font:400 50px/86px "Anton",sans-serif; padding:0 26px; letter-spacing:.04em; }
    .tk .tx { position:absolute; left:1080px; top:0; white-space:nowrap; color:#fff; font:400 50px/86px "Lilita One",sans-serif; }
    .tk .tx b { color:#ff4b5e; font-weight:400; }
    .cc { position:absolute; left:50%; top:470px; transform:translateX(-50%); width:620px; padding:10px 0 26px; border-radius:40px; background:rgba(8,20,60,.9); color:#fff; text-align:center; box-shadow:0 0 0 7px #ffd23f, 0 24px 60px rgba(0,0,0,.5); opacity:0; }
    .cc b { display:block; font:400 230px/1 "Anton",sans-serif; color:#ffd23f; }
    .cc i { display:block; font:400 64px "Lilita One",sans-serif; font-style:normal; }
    .stp2 { position:absolute; left:50%; top:620px; transform:translateX(-50%) rotate(-12deg); white-space:nowrap; padding:10px 46px 18px; border-radius:20px; border:12px solid #e10f2b; color:#e10f2b; background:rgba(255,255,255,.92); font:400 128px "Anton",sans-serif; letter-spacing:.04em; opacity:0; }
    .tag { position:absolute; left:50%; top:900px; transform:translateX(-50%) rotate(-4deg); white-space:nowrap; padding:16px 46px 22px; border-radius:30px; background:linear-gradient(135deg,#ffd23f,#ff9f1c); color:#3a1c00; font:400 86px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 18px 44px rgba(0,0,0,.45); opacity:0; }
    .sx { position:absolute; left:50%; top:360px; width:820px; height:820px; margin-left:-410px; opacity:0; }
    .sx .rays { position:absolute; inset:-140px; background:repeating-conic-gradient(rgba(255,240,170,.55) 0 7deg,rgba(255,240,170,0) 7deg 18deg); -webkit-mask:radial-gradient(circle,#000 25%,transparent 68%); mask:radial-gradient(circle,#000 25%,transparent 68%); }
    .sx .glow { position:absolute; inset:60px; border-radius:50%; background:radial-gradient(circle,rgba(255,220,80,.9),rgba(255,140,0,0) 70%); filter:blur(10px); }
    .sx .wob { position:absolute; inset:70px; }
    .sx .rim, .sx .bur { position:absolute; inset:0; clip-path:polygon(50% 0%,59.5% 14.6%,75% 6.7%,76.5% 23.5%,93.3% 25%,85.4% 40.5%,100% 50%,85.4% 59.5%,93.3% 75%,76.5% 76.5%,75% 93.3%,59.5% 85.4%,50% 100%,40.5% 85.4%,25% 93.3%,23.5% 76.5%,6.7% 75%,14.6% 59.5%,0% 50%,14.6% 40.5%,6.7% 25%,23.5% 23.5%,25% 6.7%,40.5% 14.6%); }
    .sx .rim { background:linear-gradient(160deg,#fff 0%,#c8102e 35%,#7a0018 100%); transform:scale(1.06); }
    .sx .bur { background:radial-gradient(circle at 42% 35%,#fffbe0 0%,#ffe45c 30%,#ffb300 62%,#ff7a00 100%); transform:scale(.97); overflow:hidden; }
    .sx .bur::after { content:""; position:absolute; inset:0; background:repeating-conic-gradient(rgba(255,255,255,.18) 0 7.5deg,rgba(255,255,255,0) 7.5deg 15deg); }
    .sx .shn { position:absolute; top:-20%; left:0; width:160px; height:140%; background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85),rgba(255,255,255,0)); transform:rotate(20deg); z-index:2; }
    .sx .rb { position:absolute; left:50%; top:205px; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; background:linear-gradient(180deg,#ff3b4f,#c8102e); color:#fff; font:400 46px "Anton",sans-serif; letter-spacing:.12em; padding:6px 30px 8px; border-radius:8px; box-shadow:0 6px 0 #7a0018, 0 14px 24px rgba(0,0,0,.35); }
    .sx .t { position:absolute; left:0; right:0; top:300px; text-align:center; transform:rotate(-8deg); }
    .sx .t span { display:inline-block; font:400 132px/1 "Anton",sans-serif; letter-spacing:.02em; color:#fff;
      text-shadow:0 0 0 #b0101f, 5px 5px 0 #b0101f, -5px -5px 0 #b0101f, 5px -5px 0 #b0101f, -5px 5px 0 #b0101f, 7px 0 0 #b0101f, -7px 0 0 #b0101f, 0 7px 0 #b0101f, 0 -7px 0 #b0101f, 0 16px 0 #7a0018, 0 22px 30px rgba(0,0,0,.45); }
    .sx .sub { position:absolute; left:0; right:0; top:462px; text-align:center; transform:rotate(-8deg); font:400 44px "Lilita One",sans-serif; color:#7a0018; }
    .sx .tw { position:absolute; color:#fff; font-size:70px; text-shadow:0 0 18px #fff6b0, 0 0 40px #ffd23f; opacity:0; }
    .gm2 { position:absolute; left:50%; top:1000px; transform:translateX(-50%) rotate(-4deg); white-space:nowrap; padding:18px 50px 26px; border-radius:34px; background:linear-gradient(135deg,#7b2ff7,#fe2c55); color:#fff; font:400 92px "Lilita One",sans-serif; box-shadow:0 0 0 7px #fff, 0 0 80px rgba(160,60,255,.7); opacity:0; }
    .bg63 { position:absolute; left:110px; right:110px; top:420px; padding:18px 20px 30px; border-radius:44px; background:linear-gradient(160deg,#ff2d55,#e10f2b); color:#fff; text-align:center; box-shadow:0 0 0 9px #fff, 0 0 100px rgba(255,30,60,.8); opacity:0; }
    .bg63 i { display:block; font:400 70px "Lilita One",sans-serif; font-style:normal; }
    .bg63 b { display:block; font:400 300px/1 "Anton",sans-serif; color:#ffe14a; text-shadow:0 10px 0 rgba(110,0,20,.45); }
    .lvb { position:absolute; left:60px; top:250px; display:flex; gap:12px; opacity:0; }
    .lvb span { background:#e10f2b; color:#fff; font:400 50px "Anton",sans-serif; padding:6px 22px 8px; border-radius:10px; letter-spacing:.05em; }
    .lvb span + span { background:rgba(8,20,60,.92); font-family:"Lilita One",sans-serif; }
    .sg3 { position:absolute; left:50%; top:420px; transform:translateX(-50%); white-space:nowrap; min-width:820px; text-align:center; padding:30px 50px 40px; border-radius:40px; background:#fff; color:#14305a; font:400 100px "Lilita One",sans-serif; box-shadow:0 0 0 6px #ffd23f, 0 0 50px rgba(255,210,63,.8), 0 16px 40px rgba(0,0,0,.45); opacity:0; }
    .sg3.q { color:#e10f2b; box-shadow:0 0 0 6px #e10f2b, 0 0 50px rgba(255,30,60,.7), 0 16px 40px rgba(0,0,0,.45); }
    .ar { position:absolute; left:50%; top:395px; margin-left:-50px; font-size:100px; opacity:0; }
    .cta { position:absolute; left:90px; right:90px; top:960px; height:160px; border-radius:42px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 74px/160px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 8px #fff, 0 0 70px rgba(30,200,120,.7), 0 20px 50px rgba(0,0,0,.45); opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-vg" class="vg"></div>
      <div id="s01-fl" class="fl"></div>
      <div id="s01-st1" class="st" style="top:600px"></div>
      <div id="s01-st2" class="st" style="top:1060px"></div>
      <div id="s01-bh" class="bh"><div class="b1">BREAKING NEWS</div><div class="b2">⚡ +++ EILMELDUNG +++ ⚡</div></div>
      <div id="s01-tb" class="tb"><div class="lv"><i></i>LIVE</div><div class="ch">📰 INSEL-NEWS <b>24</b></div><div class="tm">13:10</div></div>
      <div id="s01-lvb" class="lvb"><span>🔴 LIVE-SCHALTE</span><span>📍 Kokos-Küste</span></div>
      <div id="s01-cc" class="cc"><b id="s01-cn">0</b><i>🏠 BEWOHNER</i></div>
      <div id="s01-cc2" class="tag" style="top:830px">🏠 = 1 Follower + Name</div>
      <div id="s01-ab" class="stp2">AUSGEBUCHT</div>
      <div id="s01-bb" class="tag">🏗️ BAUBOOM!</div>
      <div id="s01-sx" class="sx"><div class="rays" id="s01-sxr"></div><div class="glow" id="s01-sxg"></div><div class="wob" id="s01-sxw"><div class="rim"></div><div class="bur"><div class="shn" id="s01-sxs"></div></div><div class="rb" id="s01-sxb">+++ EXKLUSIV +++</div><div class="t"><span id="s01-sxt">SENSATION!</span></div><div class="sub">🎮 Insel wird zum Spiel</div></div><div class="tw" id="s01-tw0" style="left:60px;top:120px">✦</div><div class="tw" id="s01-tw1" style="left:700px;top:90px">✦</div><div class="tw" id="s01-tw2" style="left:740px;top:640px">✦</div><div class="tw" id="s01-tw3" style="left:40px;top:600px">✦</div></div>
      <div id="s01-gm" class="gm2">🎮 SPIEL AB 1.000</div>
      <div id="s01-b63" class="bg63"><i>⚠️ NUR NOCH</i><b id="s01-n63">100</b><i>PLÄTZE FREI!</i></div>
      <div id="s01-sq" class="sg3 q">@ ? ? ?</div>
      <div id="s01-sn" class="sg3">🏠 @dein.name</div>
      <div id="s01-ar" class="ar">👇</div>
      <div id="s01-cta" class="cta">➕ FOLGEN = DEINE HÜTTE</div>
      <div id="s01-l3" class="l3"><div class="tg">EILMELDUNG</div><div class="hl">__HL__</div><div class="sb">__SB__</div></div>
      <div id="s01-tk" class="tk"><div id="s01-tx" class="tx">+++ <b>937</b> Bewohner auf Muschel-Tal +++ Haupt-Insel <b>ausgebucht</b> +++ Kokos-Küste: Bauboom +++ Spiel ab <b>1.000</b> +++ nur noch <b>63</b> Plätze +++ jeder Follower bekommt ein Haus mit Namen +++ <b>937</b> Bewohner auf Muschel-Tal +++ Haupt-Insel <b>ausgebucht</b> +++ Kokos-Küste: Bauboom +++ Spiel ab <b>1.000</b> +++ nur noch <b>63</b> Plätze +++ jeder Follower bekommt ein Haus mit Namen +++</div><div class="lb">TICKER</div></div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .6, y: 40 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, scale: .8, y: -20, duration: .2, ease: "power2.in" }, t - .2);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .2, immediateRender: false }, t);
      const SHAKE = t => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.08, duration: .25, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      tl.set("#s01-fl", { opacity: 0 }, 0);
      const CNT = (sel, a, b, t, d, e) => { const o = { v: a }; tl.fromTo(o, { v: a }, { v: b, duration: d, ease: e || "power2.out", onUpdate: () => { document.querySelector(sel).textContent = Math.round(o.v).toLocaleString("de-DE"); } }, t); };
      const BLINK = (s, t, n) => tl.fromTo(s, { opacity: 1 }, { opacity: .25, duration: .18, yoyo: true, repeat: n, ease: "none", immediateRender: false }, t);
      // Hook ab Bild 0: BREAKING NEWS
      tl.set(["#s01-bh", "#s01-st1", "#s01-st2"], { opacity: 1 }, 0);
      tl.fromTo("#s01-bh", { scale: 1.6 }, { scale: 1, duration: .28, ease: "back.out(2.5)" }, 0); SHAKE(.05); FLASH(0, .6);
      tl.fromTo("#s01-st1", { x: -900 }, { x: 0, duration: .35, ease: "power3.out" }, 0);
      tl.fromTo("#s01-st2", { x: 900 }, { x: 0, duration: .35, ease: "power3.out" }, 0);
      tl.fromTo("#s01-st1", { x: 0 }, { x: -160, duration: 3.6, ease: "none", immediateRender: false }, .35);
      tl.fromTo("#s01-st2", { x: 0 }, { x: 160, duration: 3.6, ease: "none", immediateRender: false }, .35);
      tl.fromTo("#s01-bh .b2", { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, .4);
      BURST(D.un, "740px"); FLASH(D.un, .3);
      tl.to(["#s01-bh", "#s01-st1", "#s01-st2"], { opacity: 0, y: -60, duration: .25, ease: "power2.in" }, D.L.L1[1] - .1);
      // Senderleiste, Bauchbinde, Ticker
      tl.fromTo("#s01-tb", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .3, ease: "power2.out" }, .6);
      BLINK("#s01-tb .lv i", 1, 60);
      tl.fromTo("#s01-l3", { opacity: 0, x: -700 }, { opacity: 1, x: 0, duration: .35, ease: "power3.out" }, .9);
      tl.fromTo("#s01-tk", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: .3 }, 1.1);
      tl.fromTo("#s01-tx", { x: 0 }, { x: -5600, duration: D.end + 1.6 - 1.1, ease: "none" }, 1.1);
      D.H.forEach((h, k) => { const t = k == 0 ? .95 : D.L["L" + (k + 1)][0] - .05;
        tl.fromTo("#s01-h" + k, { opacity: 0, y: 70 }, { opacity: 1, y: 0, duration: .25, ease: "power3.out" }, t);
        tl.fromTo("#s01-s" + k, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: .25, ease: "power3.out" }, t + .12);
        if (k < D.H.length - 1) { const t2 = D.L["L" + (k + 2)][0] - .25;
          tl.to("#s01-h" + k, { opacity: 0, y: -60, duration: .2 }, t2); tl.to("#s01-s" + k, { opacity: 0, duration: .15 }, t2); } });
      // L2: 937 Menschen
      SLAM("#s01-cc", D.L.L2[0] - .1); CNT("#s01-cn", 0, 937, D.L.L2[0], D.z937 - D.L.L2[0] + .5); FLASH(D.z937 + .4, .3); BURST(D.z937 + .4, "600px");
      IN("#s01-cc2", D.ha - .2); PULSE("#s01-cc2", D.ei, 1);
      OUT("#s01-cc", D.L.L3[0] - .05); OUT("#s01-cc2", D.L.L3[0] - .05);
      // L3: ausgebucht / Bauboom
      tl.fromTo("#s01-ab", { opacity: 0, scale: 2.8 }, { opacity: 1, scale: 1, duration: .2, ease: "power4.in" }, D.au - .1); SHAKE(D.au + .1); FLASH(D.au + .1, .3);
      OUT("#s01-ab", D.ko);
      SLAM("#s01-bb", D.ve - .1); BURST(D.ve, "900px"); PULSE("#s01-bb", D.ve + .3, 1);
      OUT("#s01-bb", D.L.L4[0] - .05);
      // L4: Sensation → Spiel
      tl.fromTo("#s01-sx", { opacity: 0, scale: .1, rotation: -30 }, { opacity: 1, scale: 1, rotation: 0, duration: .45, ease: "back.out(2.6)" }, D.se - .15);
      FLASH(D.se, .55); SHAKE(D.se + .05); BURST(D.se + .05, "700px");
      tl.fromTo("#s01-sxr", { rotation: 0 }, { rotation: 75, duration: D.sp - D.se + .4, ease: "none" }, D.se - .15);
      tl.fromTo("#s01-sxg", { opacity: .6, scale: .9 }, { opacity: 1, scale: 1.12, duration: .35, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.se);
      tl.fromTo("#s01-sxw", { rotation: -3 }, { rotation: 3, duration: .45, yoyo: true, repeat: 4, ease: "sine.inOut", immediateRender: false }, D.se + .3);
      tl.fromTo("#s01-sxt", { scale: 2.2, opacity: 0 }, { scale: 1, opacity: 1, duration: .3, ease: "back.out(3)" }, D.se + .02);
      tl.fromTo("#s01-sxt", { scale: 1 }, { scale: 1.09, duration: .18, yoyo: true, repeat: 5, ease: "power2.out", immediateRender: false }, D.se + .5);
      tl.fromTo("#s01-sxb", { opacity: 0, x: -300 }, { opacity: 1, x: 0, duration: .3, ease: "power3.out" }, D.se + .15);
      tl.fromTo("#s01-sxs", { x: -260 }, { x: 760, duration: .55, ease: "power2.inOut" }, D.se + .35);
      tl.fromTo("#s01-sxs", { x: -260 }, { x: 760, duration: .55, ease: "power2.inOut", immediateRender: false }, D.se + 1.4);
      [0, 1, 2, 3].forEach(k => tl.fromTo("#s01-tw" + k, { opacity: 0, scale: .2, rotation: 0 }, { opacity: 1, scale: 1.2, rotation: 90, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut" }, D.se + .2 + k * .18));
      tl.to("#s01-sx", { opacity: 0, scale: 1.35, duration: .22, ease: "power2.in" }, D.sp - .25);
      SLAM("#s01-gm", D.sp - .05); FLASH(D.sp, .35); BURST(D.sp, "1000px"); PULSE("#s01-gm", D.sp + .3, 1);
      OUT("#s01-gm", D.L.L5[0] - .05);
      // L5: nur noch 63
      SLAM("#s01-b63", D.L.L5[0] - .05); CNT("#s01-n63", 100, 63, D.L.L5[0] + .1, D.n63 - D.L.L5[0] + .1, "power1.out");
      tl.fromTo("#s01-n63", { scale: 1 }, { scale: 1.2, duration: .12, yoyo: true, repeat: 3, ease: "power2.out", immediateRender: false }, D.n63 + .1); SHAKE(D.n63 + .1);
      OUT("#s01-b63", D.cut);
      // L6: Live-Schalte zur freien Hütte (Schnitt auf 3D)
      FLASH(D.cut, .9); tl.fromTo("#s01-stage", { filter: "contrast(1.8) saturate(0)" }, { filter: "contrast(1) saturate(1)", duration: .3, ease: "none", immediateRender: false }, D.cut);
      tl.fromTo("#s01-lvb", { opacity: 0, x: -400 }, { opacity: 1, x: 0, duration: .3, ease: "power3.out" }, D.li - .15); BLINK("#s01-lvb span:first-child", D.li + .3, 8);
      tl.to("#s01-tb", { opacity: 0, duration: .2 }, D.li - .2);
      IN("#s01-ar", D.ns + .1, { y: -60 });
      tl.fromTo("#s01-ar", { y: 0 }, { y: -26, duration: .3, yoyo: true, repeat: 6, ease: "sine.inOut", immediateRender: false }, D.ns + .4);
      // L7: Folg jetzt → dein Name
      SLAM("#s01-cta", D.fo - .1); FLASH(D.fo, .3); tl.fromTo("#s01-cta", { scale: 1 }, { scale: 1.07, duration: .3, yoyo: true, repeat: 6, ease: "sine.inOut", immediateRender: false }, D.fo + .4);
      OUT("#s01-ar", D.dn);
      tl.to("#s01-lvb", { opacity: 0, duration: .15 }, D.dn - .2); SLAM("#s01-sn", D.dn - .05); FLASH(D.na, .4); BURST(D.na, "560px"); PULSE("#s01-sn", D.na + .3, 2);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
html=html.replace('__HL__',''.join(f'<span id="s01-h{k}">{h[1]}</span>' for k,h in enumerate(H)))
html=html.replace('__SB__',''.join(f'<span id="s01-s{k}">{h[2]}</span>' for k,h in enumerate(H)))
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('⚡🏠✨📰⚡🥥✨🔥'))
html=html.replace('__CSS__',CSS).replace('__SP__',SP).replace('__DATA__',json.dumps(D,ensure_ascii=False))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
