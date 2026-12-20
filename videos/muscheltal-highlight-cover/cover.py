#!/usr/bin/env python3
"""Einheitliche TikTok-Highlight-Cover für Muschel-Tal.
Neues Cover: Eintrag in COVERS ergänzen → python3 cover.py → node render.cjs
Ergebnis: png/<id>.png (1080x1080, Kreis-sicher) und png/<id>_story.png (1080x1920)."""
from pathlib import Path
P=Path(__file__).resolve().parent
COVERS=[  # id, Emoji, Wort (kurz!), Akzentfarbe
 ('tutorial','📖','TUTORIAL','#ff4f7b'),
]
CSS='''@font-face{font-family:L;src:url(../LilitaOne-Regular.woff2)}*{margin:0;box-sizing:border-box}
body{width:1080px;height:%dpx;overflow:hidden;position:relative;font-family:L,sans-serif;background:#ffd9b8}
.sq{position:absolute;left:0;top:%dpx;width:1080px;height:1080px}
.sky{position:absolute;inset:-900px 0 auto 0;height:1460px;background:linear-gradient(180deg,#ff9ec0 0,#ffb9a6 55%%,#ffd7a0 82%%,#ffeab5 100%%)}
.sun{position:absolute;left:50%%;top:180px;width:760px;height:760px;margin-left:-380px;border-radius:50%%;background:radial-gradient(circle,#fffbe0 0,#ffe58a 38%%,rgba(255,200,110,.55) 58%%,rgba(255,190,110,0) 72%%)}
.sea{position:absolute;left:0;right:0;top:560px;height:220px;background:linear-gradient(180deg,#5fd6d0 0,#2fb8c4 100%%)}
.sea::before{content:"";position:absolute;left:0;right:0;top:-2px;height:10px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.8),transparent);opacity:.8}
.wv{position:absolute;left:-40px;right:-40px;height:60px;border-radius:50%%;background:#fff;opacity:.45}
.sand{position:absolute;left:-100px;right:-100px;top:740px;height:1300px;border-radius:50%% 50%% 0 0/120px 120px 0 0;background:linear-gradient(180deg,#ffe7b8 0,#f6d396 40%%,#efc580 100%%)}
.leaf{position:absolute;font-size:420px;line-height:1;filter:drop-shadow(0 10px 10px rgba(0,0,0,.18))}
.sh{position:absolute;font-size:80px;line-height:1}
.e{position:absolute;left:0;right:0;top:250px;text-align:center;font-size:300px;line-height:1;filter:drop-shadow(0 18px 12px rgba(120,60,20,.3))}
.w{position:absolute;left:0;right:0;top:620px;text-align:center}
.w span{display:inline-block;padding:12px 50px 22px;border-radius:999px;background:var(--a);color:#fff;font-size:100px;letter-spacing:.03em;box-shadow:0 0 0 10px #fff,0 16px 30px rgba(120,60,20,.35)}'''
(P/'html').mkdir(exist_ok=True)
for cid,em,w,a in COVERS:
  for suf,h in (('',1080),('_story',1920)):
    top=(h-1080)//2
    scene=('<div class="sky"></div><div class="sun"></div><div class="sea"><div class="wv" style="top:70px;transform:scaleY(.18)"></div><div class="wv" style="top:140px;transform:scaleY(.14)"></div></div><div class="sand"></div>'
      '<div class="leaf" style="left:-140px;top:-80px;transform:rotate(140deg)">🌿</div><div class="leaf" style="right:-140px;top:-100px;transform:scaleX(-1) rotate(140deg)">🌴</div>'
      '<div class="sh" style="left:190px;top:820px;transform:rotate(-20deg)">🐚</div><div class="sh" style="right:200px;top:830px;transform:rotate(15deg)">🐚</div><div class="sh" style="left:505px;top:900px;font-size:66px">🌺</div>')
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS%(h,top)}</style></head><body style="--a:{a}"><div class="sq">{scene}<div class="e">{em}</div><div class="w"><span>{w}</span></div></div></body></html>'
    (P/f'html/{cid}{suf}.html').write_text(html)
print(len(COVERS),'Cover')
