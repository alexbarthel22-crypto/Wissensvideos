#!/usr/bin/env python3
"""„Persönlichkeitstest: Welcher Job passt zu dir?“: scenes/s01.html aus timings.json.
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

CSS='  <style>\n    /*__COMMON_CSS__*/\n@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }\n    .fl { position:absolute; inset:0; background:#fff; opacity:0; }\n    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%, rgba(0,0,0,0), rgba(0,0,0,.75)); opacity:0; }\n    .hv { position:absolute; left:0; right:0; top:0; height:1000px; background:linear-gradient(rgba(5,8,30,.6),rgba(5,8,30,.3) 55%,rgba(5,8,30,0)); opacity:0; }\n    .cw { position:absolute; left:40px; right:40px; top:300px; text-align:center; }\n    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }\n    .cw .w { position:relative; display:inline-block; margin:10px 7px; padding:6px 26px 16px; border-radius:26px; background:rgba(12,10,28,.85); font:900 122px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35); opacity:0; }\n    .cw .w.r { background:#fe2c55; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(254,44,85,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .cw .w.g { background:#3fc35a; box-shadow:0 0 0 7px #fff, 0 0 70px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); }\n    .vb { position:absolute; left:830px; top:150px; font-size:120px; opacity:0; filter:drop-shadow(0 8px 16px rgba(0,0,0,.4)); }\n    .pin { position:absolute; left:50%; top:1180px; transform:translateX(-50%); white-space:nowrap; padding:12px 34px 16px; border-radius:40px; background:#fff; color:#2a1b12; font:400 64px "Lilita One",sans-serif; box-shadow:0 0 0 6px #3fc35a, 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .sp { position:absolute; left:540px; top:1000px; font-size:80px; opacity:0; }\n    .gr { position:absolute; left:540px; top:1000px; width:1500px; height:1500px; margin:-750px 0 0 -750px; border-radius:50%; background:repeating-conic-gradient(rgba(255,214,70,.55) 0deg 7deg, rgba(255,214,70,0) 7deg 20deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 12%, #000 24%, rgba(0,0,0,.5) 45%, rgba(0,0,0,0) 68%); mix-blend-mode:screen; opacity:0; }\n    .gh { position:absolute; left:540px; top:1000px; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(255,236,140,.55), rgba(255,200,40,.25) 40%, rgba(255,200,40,0) 70%); mix-blend-mode:screen; opacity:0; }\n    .gs { position:absolute; font-size:64px; opacity:0; filter:drop-shadow(0 0 14px #ffe14a); }\n    .gw { position:absolute; inset:0; background:linear-gradient(105deg, rgba(255,240,170,0) 35%, rgba(255,240,170,.5) 50%, rgba(255,240,170,0) 65%); mix-blend-mode:screen; opacity:0; }\n    .lu { position:absolute; width:300px; height:300px; margin:-150px 0 0 -150px; border-radius:50%; border:16px solid #fff; box-shadow:0 0 0 6px #2a1b12, inset 0 0 0 6px #2a1b12, 0 16px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(255,255,255,.35); opacity:0; }\n    .lu::after { content:""; position:absolute; left:250px; top:250px; width:150px; height:44px; border-radius:22px; background:#2a1b12; transform:rotate(45deg); transform-origin:0 50%; }\n    .sl { position:absolute; left:540px; top:960px; width:2600px; height:2600px; margin:-1300px 0 0 -1300px; background:repeating-conic-gradient(rgba(255,255,255,.75) 0deg .8deg, rgba(255,255,255,0) .8deg 9deg); -webkit-mask:radial-gradient(circle, rgba(0,0,0,0) 22%, rgba(0,0,0,.9) 48%); opacity:0; }\n    .rg { position:absolute; left:540px; top:1000px; width:360px; height:360px; margin:-180px 0 0 -180px; border-radius:50%; border:12px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }\n    .rq { position:absolute; left:700px; top:640px; font:400 190px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }\n    .lp { position:absolute; left:0; right:0; display:flex; justify-content:center; pointer-events:none; }\n    .nm { white-space:nowrap; padding:14px 44px 18px; border-radius:34px; background:#fff; color:#14305a; font:400 76px "Lilita One",sans-serif; box-shadow:0 0 0 6px rgba(255,255,255,.5), 0 14px 36px rgba(0,0,0,.4); opacity:0; }\n    .nm.p { background:#fe2c55; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.7), 0 14px 36px rgba(0,0,0,.4); }\n    .nm.y { background:#ffe14a; color:#2a1b12; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,225,74,.8), 0 14px 36px rgba(0,0,0,.4); }\n    .big { text-align:center; opacity:0; }\n    .big b { display:block; font:400 210px/0.95 "Lilita One",sans-serif; white-space:nowrap; color:#ffe14a; text-shadow:0 10px 0 rgba(0,0,0,.25), 0 0 60px rgba(255,225,74,.6); }\n    .big i { display:block; font:400 74px "Lilita One",sans-serif; font-style:normal; color:#fff; text-shadow:0 5px 0 rgba(0,0,0,.3), 0 8px 30px rgba(0,0,0,.5); }\n    .stp { position:absolute; left:50%; top:900px; padding:18px 50px 24px; border-radius:28px; border:10px solid #fe2c55; color:#fe2c55; background:rgba(255,255,255,.92); font:400 118px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-8deg); white-space:nowrap; box-shadow:0 14px 40px rgba(0,0,0,.4); opacity:0; }\n    .tag { position:absolute; padding:10px 26px 14px; border-radius:26px; background:#fff; color:#2a1b12; font:400 58px "Lilita One",sans-serif; box-shadow:0 0 0 5px #ffe14a, 0 10px 26px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }\n    .ph2 { position:absolute; left:150px; width:780px; top:640px; height:820px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #14102a, 0 30px 70px rgba(0,0,0,.5); opacity:0; overflow:hidden; }\n    .ph2 .hd { height:150px; background:linear-gradient(135deg,#2fb3a0,#1b7fc4); color:#fff; font:400 66px/150px "Lilita One",sans-serif; text-align:center; }\n    .ph2 .sb { margin:40px 40px 0; height:110px; border-radius:55px; background:#eef2f6; border:5px solid #cfd8e3; font:700 52px/100px Inter,Arial,sans-serif; color:#14305a; padding-left:40px; white-space:nowrap; overflow:hidden; }\n    .ph2 .cu { display:inline-block; width:5px; height:58px; background:#1b7fc4; vertical-align:middle; margin-left:4px; }\n    .ph2 .rs { margin:36px 40px 0; padding:26px 30px; border-radius:30px; background:#fff7dc; border:5px solid #ffe14a; font:400 54px "Lilita One",sans-serif; color:#2a1b12; opacity:0; }\n    .ph2 .rs small { display:block; font:700 36px Inter,Arial,sans-serif; color:#7a6a50; margin-top:6px; }\n    .ph2 .mpb { margin:36px 40px 0; height:250px; border-radius:30px; background:radial-gradient(circle at 60% 50%, #8fd06a 0 22%, #f3dca0 23% 30%, #46aae6 31%); position:relative; opacity:0; }\n    .ph2 .mpb span { position:absolute; left:52%; top:30%; font-size:80px; }\n    .fb { position:absolute; left:290px; width:500px; top:1150px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .fb2 { position:absolute; left:240px; width:600px; top:1150px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n    .tap2 { position:absolute; left:620px; top:1230px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }\n    .en { position:absolute; left:60px; right:60px; top:620px; text-align:center; font:400 100px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }\n    .en .y { color:#ffe14a; }\n    .bar { position:absolute; left:140px; right:140px; top:1110px; height:120px; opacity:0; }\n    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }\n    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }\n    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }\n    .fe { position:absolute; left:150px; width:780px; top:1290px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }\n  </style>'
import csv,random
R=[r['name'] for r in csv.DictReader(open(P.parent.parent/'muscheltal/daten/einwohner.csv'))]
WIN=[('gaming','🕹️ GAME LAGOON',['yehor.brm']),('gpearl','💎 GOLDEN PEARL',['a.nonym014']),('strandbar','🍹 STRANDBAR',['jan.kieler47']),('hotel','🏨 HOTEL SANDKORN',['lorena_veith','her.name.is.laura','just.elina57'])]
rnd=random.Random(11)
D=dict(L={k:[st(k),en(k)] for k in L},gesch=w('L1','geschafft'),bew=w('L1','bewohner'),schon=w('L2','schon'),danke=w('L2','danke'),
 spiel=w('L3','spiel'),sonn=w('L3','sonntag'),uhr=w('L3','15'),zwei=w('L4','zwei'),hotel=w('L4','hotel'),pool=w('L4','pool'),burg=w('L4','sandburg'),
 fris=w('L5','friseur'),frisu=w('L5','frisuren'),losen=w('L6','losen'),
 r0=w('L7','game'),r1=w('L7','golden'),r2=w('L7','strandbar'),r3=w('L7','drei'),r4=w('L7','hotel'),r5=w('L7','sandkorn'),
 gl=w('L8','glückwunsch'),nae=w('L8','nächsten'),leit=w('L8','leitung'),folg=w('L9','folg'),sonn9=w('L9','sonntag'),end=en('L9'))
NR=14  # Namen pro Walze
def reel(rid,win):
    names=[n for n in rnd.sample(R,NR-1) if n!=win][:NR-1]+[win]
    return f'<div class="rw"><div class="rc" id="{rid}">'+''.join(f'<div>@{n}</div>' for n in names)+'</div></div>'
rows=[];ri=0
for k,(img,ti,ws) in enumerate(WIN):
    reels=''
    for x in ws: reels+=reel(f's01-rl{ri}',x); ri+=1
    rows.append(f'<div class="row{" big" if len(ws)>1 else ""}" id="s01-row{k}"><div class="th" style="background-image:url(assets/img/{img}.jpg)"></div><div class="rt"><b>{ti}</b>{reels}</div></div>')
BOARD='<div id="s01-bd" class="bd">'+''.join(rows)+'</div>'
# Konfetti
COLS=['#ffd43b','#ff4f8b','#4fd1ff','#7bff7a','#b98cff','#ff9f1c','#ffffff']
CF='';CFJ=[]
for i in range(54):
    x=rnd.randint(0,1060);d=rnd.uniform(3.2,5.5);dl=rnd.uniform(0,4);c=rnd.choice(COLS);wd=rnd.choice([14,18,22]);ht=rnd.choice([8,10,28])
    CF+=f'<i class="cf" id="s01-cf{i}" style="left:{x}px;width:{wd}px;height:{ht}px;background:{c}"></i>';CFJ.append([round(d,2),round(dl,2),rnd.choice([-1,1])*rnd.randint(180,720),rnd.randint(-120,120)])
# Feuerwerk: 4 Explosionen x 18 Funken
FW='';FWS=[[300,560,'#ffd43b'],[800,470,'#ff4f8b'],[540,700,'#4fd1ff'],[220,1180,'#7bff7a']]
for f,(x,y,c) in enumerate(FWS):
    FW+=''.join(f'<i class="fw" id="s01-fw{f}_{k}" style="left:{x}px;top:{y}px;background:{c};box-shadow:0 0 14px {c}"></i>' for k in range(18))
html=r"""<template>
__CSS__
  <style>
    .bgx { position:absolute; inset:0; background:radial-gradient(circle at 50% 38%,#5b2bb5 0,#2a1366 45%,#120a33 100%); }
    .ray { position:absolute; left:-460px; top:-40px; width:2000px; height:2000px; background:repeating-conic-gradient(from 0deg,rgba(255,215,90,.13) 0 9deg,rgba(255,215,90,0) 9deg 22deg); border-radius:50%; }
    .stars { position:absolute; inset:0; background-image:radial-gradient(rgba(255,255,255,.55) 2px,transparent 3px),radial-gradient(rgba(255,230,150,.4) 1.5px,transparent 3px); background-size:90px 110px,140px 70px; background-position:0 0,40px 30px; }
    .cf { position:absolute; top:-60px; border-radius:3px; opacity:.95; }
    .fw { position:absolute; width:16px; height:16px; margin:-8px 0 0 -8px; border-radius:50%; opacity:0; }
    .bn { position:absolute; left:0; right:0; margin:0 auto; top:270px; width:fit-content; max-width:960px; padding:18px 44px 24px; border-radius:30px; background:linear-gradient(135deg,#ff4f8b,#ff9f1c); color:#fff; font:400 64px/1.05 "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 18px 50px rgba(0,0,0,.45); opacity:0; }
    .bn.g { background:linear-gradient(135deg,#1fc46b,#17b3a3); } .bn.p { background:linear-gradient(135deg,#7b5cff,#e8467c); } .bn.y { background:linear-gradient(135deg,#ffb300,#ff6a00); }
    .md { position:absolute; left:140px; top:520px; width:800px; height:800px; border-radius:50%; background:radial-gradient(circle at 40% 32%,#fff3b0,#ffd43b 38%,#e0a100 70%,#b77900); box-shadow:0 0 0 14px #fff6d0,0 0 0 26px #e0a100,0 0 120px rgba(255,210,60,.8); text-align:center; opacity:0; }
    .md b { display:block; margin-top:205px; font:400 300px/1 "Anton",sans-serif; color:#7a3d00; text-shadow:0 8px 0 rgba(255,255,255,.55); letter-spacing:-.01em; }
    .md i { display:block; margin-top:14px; font:400 76px "Lilita One",sans-serif; font-style:normal; color:#7a3d00; }
    .dk2 { position:absolute; left:0; right:0; margin:0 auto; top:1360px; width:fit-content; padding:14px 50px 22px; border-radius:26px; background:#fff; color:#e8467c; font:400 96px/1 "Lilita One",sans-serif; transform:rotate(-6deg); box-shadow:0 18px 40px rgba(0,0,0,.4); opacity:0; }
    .cal { position:absolute; left:110px; top:560px; width:400px; height:460px; border-radius:36px; background:#fff; box-shadow:0 22px 50px rgba(0,0,0,.45); overflow:hidden; text-align:center; opacity:0; transform-origin:50% 0; }
    .cal em { display:block; height:110px; background:#e5383b; color:#fff; font:400 62px/110px "Lilita One",sans-serif; font-style:normal; }
    .cal b { display:block; font:400 230px/1 "Anton",sans-serif; color:#2a1366; margin-top:18px; }
    .cal i { display:block; font:400 56px "Lilita One",sans-serif; font-style:normal; color:#e5383b; margin-top:6px; }
    .clk { position:absolute; left:570px; top:560px; width:400px; height:400px; border-radius:50%; background:#fff; box-shadow:0 0 0 14px #ffd43b,0 22px 50px rgba(0,0,0,.45); opacity:0; }
    .clk .tk { position:absolute; left:194px; top:14px; width:12px; height:36px; border-radius:6px; background:#2a1366; transform-origin:6px 186px; }
    .clk .hh { position:absolute; left:191px; top:90px; width:18px; height:112px; border-radius:9px; background:#2a1366; transform-origin:9px 110px; }
    .clk .mh { position:absolute; left:194px; top:40px; width:12px; height:162px; border-radius:6px; background:#e8467c; transform-origin:6px 160px; }
    .clk .cc { position:absolute; left:180px; top:180px; width:40px; height:40px; border-radius:50%; background:#ffd43b; border:6px solid #2a1366; box-sizing:border-box; }
    .ut { position:absolute; left:570px; top:1000px; width:400px; text-align:center; font:400 80px "Lilita One",sans-serif; color:#ffd43b; text-shadow:0 6px 0 #7a3d00; opacity:0; }
    .dp { position:absolute; left:0; right:0; margin:0 auto; top:1180px; width:fit-content; padding:16px 46px 22px; border-radius:999px; background:#fff; color:#2a1366; font:400 66px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .pc { position:absolute; left:100px; top:440px; width:880px; padding:22px 22px 0; border-radius:28px; background:#fff; box-shadow:0 26px 60px rgba(0,0,0,.5); opacity:0; }
    .pc img { display:block; width:836px; height:650px; border-radius:16px; object-fit:cover; }
    .pc u { display:block; text-decoration:none; padding:16px 0 24px; text-align:center; font:400 72px "Lilita One",sans-serif; color:#2a1366; }
    .pc s { position:absolute; right:-26px; top:-30px; width:170px; height:170px; border-radius:50%; background:#e5383b; color:#fff; text-decoration:none; font:400 58px/170px "Lilita One",sans-serif; text-align:center; transform:rotate(14deg); box-shadow:0 0 0 7px #fff,0 10px 30px rgba(0,0,0,.4); }
    .tg { position:absolute; top:1330px; padding:14px 36px 20px; border-radius:999px; background:#ffd43b; color:#2a1366; font:400 56px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 12px 30px rgba(0,0,0,.4); opacity:0; }
    .bd { position:absolute; left:60px; right:60px; top:420px; opacity:0; }
    .row { display:flex; align-items:center; gap:26px; height:168px; margin-bottom:20px; padding:0 22px; border-radius:30px; background:rgba(255,255,255,.12); border:4px solid rgba(255,255,255,.35); }
    .row.big { height:340px; }
    .row.on { background:rgba(255,212,59,.22); border-color:#ffd43b; }
    .th { flex:none; width:180px; height:136px; border-radius:20px; background-size:cover; background-position:center; box-shadow:0 0 0 5px #fff; }
    .row.big .th { height:200px; }
    .rt { flex:1; min-width:0; }
    .rt b { display:block; font:400 46px/1.1 "Lilita One",sans-serif; color:#ffd43b; font-weight:400; margin-bottom:6px; }
    .rw { height:74px; overflow:hidden; border-radius:16px; background:rgba(0,0,0,.35); margin-top:8px; }
    .rc div { height:74px; line-height:72px; padding:0 20px; font:400 52px "Lilita One",sans-serif; color:#fff; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
    .tz { position:absolute; left:100px; right:100px; top:470px; border-radius:36px; background:#fff; box-shadow:0 26px 60px rgba(0,0,0,.5); overflow:hidden; text-align:center; opacity:0; }
    .tz img { display:block; width:100%; height:520px; object-fit:cover; }
    .tz em { display:block; padding:22px 0 6px; font:400 56px "Lilita One",sans-serif; font-style:normal; color:#e8467c; }
    .tz b { display:block; padding:0 0 30px; font:400 84px/1 "Lilita One",sans-serif; color:#2a1366; }
    .qq { position:absolute; left:790px; top:400px; width:200px; height:200px; border-radius:50%; background:#2a1366; color:#ffd43b; font:400 150px/200px "Lilita One",sans-serif; text-align:center; box-shadow:0 0 0 8px #fff; }
    .ctab { position:absolute; left:130px; right:130px; top:760px; height:170px; border-radius:44px; background:linear-gradient(135deg,#1fc46b,#17b3a3); color:#fff; font:400 92px/170px "Lilita One",sans-serif; text-align:center; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 0 70px rgba(31,196,107,.75),0 18px 44px rgba(0,0,0,.4); opacity:0; }
    .bg2 { position:absolute; left:0; right:0; margin:0 auto; top:990px; width:fit-content; padding:16px 44px 22px; border-radius:999px; background:#fff; color:#2a1366; font:400 60px "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 16px 40px rgba(0,0,0,.4); opacity:0; }
    .sc { position:absolute; left:0; top:0; font-size:110px; opacity:0; }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div class="bgx"></div><div class="ray" id="s01-ray"></div><div class="stars" id="s01-st"></div>
      __FW__
      <div id="s01-b1" class="bn">🎉 WIR HABEN ES GESCHAFFT!</div>
      <div id="s01-md" class="md"><b id="s01-n">997</b><i id="s01-ni">BEWOHNER</i></div>
      <div id="s01-dk" class="dk2">❤️ DANKE!</div>
      <div id="s01-b2" class="bn p">🎮 DAS SPIEL BEGINNT!</div>
      <div id="s01-cal" class="cal"><em>SONNTAG</em><b>20</b><i>DEZEMBER</i></div>
      <div id="s01-clk" class="clk">__TK__<div class="hh" id="s01-hh"></div><div class="mh" id="s01-mh"></div><div class="cc"></div></div>
      <div id="s01-ut" class="ut">15:00 UHR</div>
      <div id="s01-dp" class="dp">⏰ So · 20.12. · 15 Uhr</div>
      <div id="s01-b3" class="bn y">✨ 2 NEUE GEBÄUDE</div>
      <div id="s01-p0" class="pc"><img src="assets/img/hotel.jpg"><u>🏨 Hotel Sandkorn</u><s>NEU!</s></div>
      <div id="s01-p1" class="pc"><img src="assets/img/friseur.jpg"><u>💇 Friseur Föhn &amp; Flut</u><s>NEU!</s></div>
      <div id="s01-t0" class="tg" style="left:110px">🏊 Pool</div>
      <div id="s01-t1" class="tg" style="left:400px">🏰 Sandburg-Brunnen</div>
      <div id="s01-t2" class="tg" style="left:0;right:0;margin:0 auto;width:fit-content">✂️ Neue Frisuren für deine Figur</div>
      <div id="s01-sc" class="sc">✂️</div>
      <div id="s01-b4" class="bn g">🎰 JOB-VERLOSUNG</div>
      __BOARD__
      <div id="s01-b5" class="bn">🎉 GLÜCKWUNSCH!</div>
      <div id="s01-b6" class="bn p">📺 NÄCHSTES VIDEO</div>
      <div id="s01-tz" class="tz"><img src="assets/img/tierheim.jpg"><em>🐾 VERLOSUNG</em><b>TIERHEIM-LEITUNG</b></div>
      <div id="s01-qq" class="qq">?</div>
      <div id="s01-b7" class="bn y">🎮 SPIELSTART!</div>
      <div id="s01-ct" class="ctab">➕ FOLG MIR!</div>
      <div id="s01-b8" class="bg2">⏰ Sonntag, 20.12. · 15 Uhr</div>
      __CF__
      <div id="s01-fl" class="fl"></div>
      __SP__
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__; const CFJ = __CFJ__; const FWS = __FWS__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .6, y: 40 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, scale: .85, y: -20, duration: .2, ease: "power2.in" }, t - .2);
      const SLAM = (s, t) => tl.fromTo(s, { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .24, ease: "back.out(2.5)" }, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .25, immediateRender: false }, t);
      const PULSE = (s, t, n) => tl.fromTo(s, { scale: 1 }, { scale: 1.06, duration: .25, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }, t);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
      const FIRE = (f, t) => { for (let k = 0; k < 18; k++) { const a = k / 18 * Math.PI * 2, r = 200 + (k % 3) * 45;
        tl.fromTo("#s01-fw" + f + "_" + k, { opacity: 1, x: 0, y: 0, scale: 1.2 }, { x: Math.cos(a) * r, y: Math.sin(a) * r + 40, scale: .3, opacity: 0, duration: 1.1, ease: "power2.out", immediateRender: false }, t); } };
      const CNT = (sel, a, b, t, d) => { const o = { v: a }; tl.fromTo(o, { v: a }, { v: b, duration: d, ease: "power2.out", immediateRender: false, onUpdate: () => { document.querySelector(sel).textContent = Math.round(o.v).toLocaleString("de-DE"); } }, t); };
      const REEL = (id, t0, t1) => { const n = document.querySelectorAll("#" + id + " div").length; tl.fromTo("#" + id, { y: 0 }, { y: -(n - 1) * 74, duration: t1 - t0, ease: "power3.out" }, t0); };
      tl.set("#s01-fl", { opacity: 0 }, 0);
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 90, duration: D.end + 1.5, ease: "none" }, 0);
      tl.fromTo("#s01-st", { backgroundPosition: "0px 0px,40px 30px" }, { backgroundPosition: "0px 220px,40px 140px", duration: D.end + 1.5, ease: "none" }, 0);
      CFJ.forEach((c, i) => { const [d, dl, rot, dx] = c; const rep = Math.ceil((D.end + 2) / d);
        tl.fromTo("#s01-cf" + i, { y: -80 - dl * 300, x: 0, rotation: 0 }, { y: 2050, x: dx, rotation: rot, duration: d, repeat: rep, ease: "none" }, 0); });
      // Hook: ab Bild 0 Banner + Medaille 997 -> 1.000
      tl.set("#s01-b1", { opacity: 1 }, 0); tl.fromTo("#s01-b1", { scale: 1.25 }, { scale: 1, duration: .35, ease: "back.out(2.5)" }, 0);
      tl.set("#s01-md", { opacity: 1 }, 0); tl.fromTo("#s01-md", { scale: .9 }, { scale: 1, duration: .4, ease: "back.out(2)" }, 0);
      CNT("#s01-n", 997, 1000, .2, D.bew - .3);
      tl.fromTo("#s01-md", { scale: 1 }, { scale: 1.12, duration: .15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.bew - .1);
      FLASH(D.gesch, .4); FIRE(0, D.gesch); FIRE(1, D.gesch + .25); FIRE(2, D.bew); BURST(D.bew, "900px");
      CNT("#s01-n", 1000, 1084, D.schon + .1, 1.1);
      tl.call(() => {}, null, D.schon);
      SLAM("#s01-dk", D.danke - .1); FLASH(D.danke, .25); FIRE(3, D.danke);
      OUT("#s01-b1", D.L.L3[0]); OUT("#s01-md", D.L.L3[0]); OUT("#s01-dk", D.L.L3[0]);
      // Spielstart-Termin
      SLAM("#s01-b2", D.spiel - .1); FLASH(D.spiel, .35); FIRE(1, D.spiel); FIRE(0, D.spiel + .2);
      tl.fromTo("#s01-cal", { opacity: 0, rotationX: -90 }, { opacity: 1, rotationX: 0, duration: .45, ease: "back.out(1.6)" }, D.sonn - .15);
      tl.fromTo("#s01-clk", { opacity: 0, scale: .4, rotation: -30 }, { opacity: 1, scale: 1, rotation: 0, duration: .35, ease: "back.out(2)" }, D.sonn + .6);
      tl.fromTo("#s01-mh", { rotation: 0 }, { rotation: 1440, duration: D.uhr - D.sonn - .5, ease: "power2.inOut" }, D.sonn + .7);
      tl.fromTo("#s01-hh", { rotation: -270 }, { rotation: 90, duration: D.uhr - D.sonn - .5, ease: "power2.inOut" }, D.sonn + .7);
      IN("#s01-ut", D.uhr - .1); IN("#s01-dp", D.uhr + .2); PULSE("#s01-dp", D.uhr + .5, 1);
      ["#s01-b2","#s01-cal","#s01-clk","#s01-ut","#s01-dp"].forEach(s => OUT(s, D.L.L4[0]));
      // Neue Gebäude
      SLAM("#s01-b3", D.zwei - .1); FLASH(D.zwei, .25);
      tl.fromTo("#s01-p0", { opacity: 0, x: 700, rotation: 12 }, { opacity: 1, x: 0, rotation: -2, duration: .45, ease: "back.out(1.4)" }, D.hotel - .25);
      tl.fromTo("#s01-p0 img", { scale: 1 }, { scale: 1.12, duration: D.fris - D.hotel, ease: "none" }, D.hotel - .25);
      IN("#s01-t0", D.pool - .1); IN("#s01-t1", D.burg - .1);
      tl.to("#s01-p0", { opacity: 0, x: -800, rotation: -14, duration: .35, ease: "power2.in" }, D.fris - .35);
      OUT("#s01-t0", D.fris - .1); OUT("#s01-t1", D.fris - .1);
      tl.fromTo("#s01-p1", { opacity: 0, x: 700, rotation: 12 }, { opacity: 1, x: 0, rotation: 2, duration: .45, ease: "back.out(1.4)" }, D.fris - .05);
      tl.fromTo("#s01-p1 img", { scale: 1 }, { scale: 1.12, duration: D.L.L6[0] - D.fris, ease: "none" }, D.fris);
      IN("#s01-t2", D.frisu - .15);
      tl.fromTo("#s01-sc", { opacity: 0, x: 980, y: 1180, rotation: 0 }, { opacity: 1, x: 40, y: 1160, duration: 1.2, ease: "power1.inOut" }, D.frisu);
      tl.fromTo("#s01-sc", { rotation: -18 }, { rotation: 18, duration: .12, yoyo: true, repeat: 9, ease: "none", immediateRender: false }, D.frisu);
      tl.to("#s01-sc", { opacity: 0, duration: .2 }, D.frisu + 1.2);
      ["#s01-b3","#s01-p1","#s01-t2"].forEach(s => OUT(s, D.L.L6[0]));
      // Job-Verlosung
      SLAM("#s01-b4", D.losen - .1); FLASH(D.losen, .3); BURST(D.losen + .1, "380px");
      tl.fromTo("#s01-bd", { opacity: 0, y: 80 }, { opacity: 1, y: 0, duration: .35, ease: "power3.out" }, D.losen + .3);
      [0,1,2,3].forEach(k => tl.fromTo("#s01-row" + k, { opacity: 0, x: 200 }, { opacity: 1, x: 0, duration: .25, ease: "back.out(1.8)" }, D.losen + .35 + k * .1));
      const STOP = [D.r0, D.r1, D.r2, D.r3 + .05, D.r4 + .05, D.r5 + .1];
      STOP.forEach((t, i) => REEL("s01-rl" + i, D.losen + .6, t));
      [[0, D.r0], [1, D.r1], [2, D.r2], [3, D.r5 + .1]].forEach(([k, t]) => { tl.set("#s01-row" + k, { className: "row" + (k == 3 ? " big" : "") + " on" }, t);
        tl.fromTo("#s01-row" + k, { scale: 1 }, { scale: 1.04, duration: .15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t); });
      FLASH(D.r3, .3); BURST(D.r5 + .15, "1250px");
      OUT("#s01-b4", D.gl);
      SLAM("#s01-b5", D.gl - .05); FIRE(0, D.gl); FIRE(1, D.gl + .2); FIRE(3, D.gl + .35);
      OUT("#s01-b5", D.nae); OUT("#s01-bd", D.nae);
      SLAM("#s01-b6", D.nae - .05);
      tl.fromTo("#s01-tz", { opacity: 0, y: 200, rotation: 6 }, { opacity: 1, y: 0, rotation: -2, duration: .4, ease: "back.out(1.6)" }, D.nae + .1);
      tl.fromTo("#s01-qq", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.leit);
      PULSE("#s01-qq", D.leit + .3, 2);
      ["#s01-b6","#s01-tz","#s01-qq"].forEach(s => OUT(s, D.L.L9[0]));
      // Schluss
      SLAM("#s01-b7", D.L.L9[0] - .05); SLAM("#s01-ct", D.folg); FLASH(D.folg, .3); IN("#s01-b8", D.sonn9 - .2); FIRE(2, D.folg + .1); FIRE(3, D.sonn9);
      tl.fromTo("#s01-ct", { scale: 1 }, { scale: 1.07, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.folg + .3);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
"""
TK=''.join(f'<div class="tk" style="transform:rotate({a*30}deg)"></div>' for a in range(12))
SP=''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k,e in enumerate('✨🎉✨🥳✨🎊✨⭐'))
html=(html.replace('__CSS__',CSS).replace('__BOARD__',BOARD).replace('__SP__',SP).replace('__CF__',CF).replace('__FW__',FW).replace('__TK__',TK)
 .replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__CFJ__',json.dumps(CFJ)).replace('__FWS__',json.dumps(FWS)))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
