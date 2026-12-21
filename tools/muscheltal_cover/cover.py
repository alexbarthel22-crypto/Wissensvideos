#!/usr/bin/env python3
"""Einheitliches Muschel-Tal-Thumbnail (seit 21.12., Nutzerwunsch: immer dieses Layout).
Aufbau (auf 80 % verkleinert → Inhalt y ≈ 330–1580, sicher im 3:4-Profilausschnitt mit Rand):
  Hintergrund = Videobild (abgedunkelt, Markenverlauf) · oben Folgen-Pill („🏝️ TAG 1 · MUSCHEL-TAL“)
  · riesige Schlagzeile (1–2 Zeilen, Zeile 2 gelb) · 2×2 Teaser-Kacheln mit Bild + Label (Kachel kann „verschwommen“ = Geheimnis sein)
  · unten Pill „🌐 muscheltal.de“.
Aufruf:  python3 tools/muscheltal_cover/cover.py videos/<slug>/cover/cover.json
cover.json: {"video":"renders/x.mp4","bg":12.0,"pill":"🏝️ TAG 1 · MUSCHEL-TAL","titel":["MUSCHEL-TAL","ÜBERRANNT!"],
  "kacheln":[{"t":17.8,"crop":[x,y,w,h],"label":"🏆 Ranglisten","blur":false}, … 4×],"fuss":"🌐 muscheltal.de"}
Zeiten/Crops beziehen sich auf das 1080×1920-Video. Ergebnis: cover/cover.jpg + cover.png"""
import json, sys, subprocess, tempfile, base64, os
from pathlib import Path
cfg_p = Path(sys.argv[1]).resolve(); C = json.loads(cfg_p.read_text()); proj = cfg_p.parent.parent
vid = str(proj / C['video']); tmp = Path(tempfile.mkdtemp())
def frame(t, crop=None, name='f'):
    out = tmp / f'{name}.jpg'; vf = f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}' if crop else 'null'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t), '-i', vid, '-frames:v', '1', '-vf', vf, '-q:v', '2', str(out)], check=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(out.read_bytes()).decode()
bg = frame(C['bg'], None, 'bg')
tiles = ''
for i, k in enumerate(C['kacheln'][:4]):
    img = frame(k['t'], k.get('crop'), f'k{i}')
    tiles += f'<div class="k k{i}{" bl" if k.get("blur") else ""}"><div class="im" style="background-image:url({img})"></div>{"<div class=q>?</div>" if k.get("blur") else ""}<span>{k["label"]}</span></div>'
t1, t2 = (C['titel'] + [''])[:2]
font = (Path(__file__).resolve().parent.parent.parent / 'videos/muscheltal-online/assets/fonts/LilitaOne-Regular.woff2')
fb = base64.b64encode(font.read_bytes()).decode()
html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family:L; src:url(data:font/woff2;base64,{fb}) format("woff2"); }}
html,body {{ margin:0; width:1080px; height:1920px; overflow:hidden; }}
.bg {{ position:absolute; inset:-30px; background:url({bg}) center/cover; filter:blur(22px) saturate(1.3); }}
.ov {{ position:absolute; inset:0; background:linear-gradient(180deg,rgba(59,13,110,.82) 0%,rgba(122,31,143,.55) 30%,rgba(224,54,122,.45) 62%,rgba(255,138,61,.85) 100%); }}
.pill {{ position:absolute; left:0; right:0; margin:0 auto; top:270px; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#fff; color:#3b0d6e; font:400 60px/1 L; white-space:nowrap; box-shadow:0 0 0 7px #ffd43b,0 14px 34px rgba(0,0,0,.4); }}
.t {{ position:absolute; left:0; right:0; top:390px; text-align:center; font:400 118px/1 L; color:#fff; white-space:nowrap; text-shadow:0 8px 0 rgba(0,0,0,.3),0 0 40px rgba(0,0,0,.35); }}
.t2 {{ display:inline-block; margin-top:14px; padding:10px 46px 24px; border:10px solid #fff; border-radius:34px; background:linear-gradient(135deg,#ff3d8b,#ff9f1c); font-size:150px; transform:rotate(-4deg); box-shadow:0 0 0 8px #3b0d6e,0 20px 50px rgba(0,0,0,.5),0 0 100px rgba(255,61,139,.7); }}
.g {{ position:absolute; left:60px; right:60px; top:790px; display:grid; grid-template-columns:1fr 1fr; gap:34px 30px; }}
.k {{ position:relative; height:370px; border-radius:40px; overflow:hidden; background:#3b0d6e; box-shadow:0 0 0 8px #fff,0 18px 40px rgba(0,0,0,.45); }}
.k:nth-child(1) {{ transform:rotate(-2deg); }} .k:nth-child(2) {{ transform:rotate(2deg); }} .k:nth-child(3) {{ transform:rotate(1.5deg); }} .k:nth-child(4) {{ transform:rotate(-1.5deg); }}
.k .im {{ position:absolute; inset:0 0 86px 0; background-size:cover; background-position:center; }}
.k.bl .im {{ filter:blur(16px) brightness(.8); }}
.k .q {{ position:absolute; left:0; right:0; top:60px; text-align:center; font:400 170px/1 L; color:#ffd43b; text-shadow:0 0 30px rgba(255,212,59,.9),0 8px 0 rgba(0,0,0,.3); }}
.k span {{ position:absolute; left:0; right:0; bottom:0; height:86px; background:#fff; color:#3b0d6e; font:400 46px/80px L; text-align:center; white-space:nowrap; }}
.f {{ position:absolute; left:0; right:0; margin:0 auto; top:1590px; width:fit-content; padding:14px 46px 22px; border-radius:999px; background:#fff; color:#d61f6e; font:400 70px/1 L; white-space:nowrap; box-shadow:0 0 0 8px #ff3d8b,0 16px 40px rgba(0,0,0,.4); }}
.wrap {{ position:absolute; left:0; top:0; width:1080px; height:1920px; transform:scale(.8); transform-origin:540px 975px; }}
</style><div class="bg"></div><div class="ov"></div><div class="wrap"><div class="pill">{C["pill"]}</div>
<div class="t">{t1}<br>{f'<span class="t2">{t2}</span>' if t2 else ''}</div><div class="g">{tiles}</div><div class="f">{C.get("fuss","🌐 muscheltal.de")}</div></div>'''
(tmp / 'c.html').write_text(html)
out = cfg_p.parent / 'cover.png'
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});await p.goto('file://{tmp}/c.html');await p.waitForTimeout(500);await p.screenshot({{path:'{out}'}});await b.close();}})();"
subprocess.run(['node', '-e', js], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(out), '-q:v', '2', str(cfg_p.parent / 'cover.jpg')], check=True)
print('ok', out)
