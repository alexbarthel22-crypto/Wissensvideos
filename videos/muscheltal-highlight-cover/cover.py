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
body{width:1080px;height:%dpx;overflow:hidden;position:relative;font-family:L,sans-serif;
background:radial-gradient(ellipse 900px 600px at 50%% 100%%,rgba(255,236,150,.95) 0,rgba(255,196,120,0) 70%%),linear-gradient(180deg,#ffd1e1 0,#ffdcc8 35%%,#ffecc9 65%%,#ffd9a8 100%%)}
.c{position:absolute;left:50%%;top:50%%;width:860px;height:860px;margin:-430px 0 0 -430px;border-radius:50%%;
background:radial-gradient(circle at 50%% 35%%,#fff 0,#fff7ec 60%%,#ffe6c8 100%%);box-shadow:0 0 0 22px var(--a),0 0 0 40px rgba(255,255,255,.75),0 30px 80px rgba(18,58,92,.25)}
.e{position:absolute;left:0;right:0;top:150px;text-align:center;font-size:350px;line-height:1;filter:drop-shadow(0 16px 10px rgba(0,0,0,.18))}
.w{position:absolute;left:0;right:0;top:560px;text-align:center}
.w span{display:inline-block;padding:14px 46px 24px;border-radius:999px;background:var(--a);color:#fff;font-size:104px;letter-spacing:.03em;box-shadow:0 10px 0 rgba(18,58,92,.18)}
.s{position:absolute;left:0;right:0;top:700px;text-align:center;font-size:64px;line-height:1;opacity:.9}
.p{position:absolute;font-size:340px;opacity:.16;line-height:1}'''
(P/'html').mkdir(exist_ok=True)
for cid,em,w,a in COVERS:
  for suf,h in (('',1080),('_story',1920)):
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS%h}</style></head><body style="--a:{a}"><div class="p" style="left:-120px;top:-60px;transform:rotate(130deg)">🌴</div><div class="p" style="right:-120px;bottom:-80px;transform:scaleX(-1) rotate(20deg)">🌴</div><div class="c"><div class="e">{em}</div><div class="w"><span>{w}</span></div></div></body></html>'
    (P/f'html/{cid}{suf}.html').write_text(html)
print(len(COVERS),'Cover')
