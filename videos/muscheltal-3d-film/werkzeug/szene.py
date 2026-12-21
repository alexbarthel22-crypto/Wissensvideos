#!/usr/bin/env python3
"""Untertitel + Endkarte über dem 3D-Film: scenes/s01.html aus timings.json."""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration']
H='';J=[]
for l in T['lines']:
    if l['id']=='L8':continue
    W=''
    for i,w in enumerate(l['words']):W+=f'<span id="s01-{l["id"]}w{i}">{w["display"]}</span> ';J.append([f'{l["id"]}w{i}',round(w['start'],3)])
    H+=f'<div class="ut" id="s01-{l["id"]}">{W}</div>\n'
OUT=[[l['id'],round(l['end']+.25,3)] for l in T['lines'] if l['id']!='L8']
u=[w['start'] for w in T['lines'][-1]['words'] if w['display'].lower().startswith('muscheltal.de')][0]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:110px; right:150px; top:1400px; text-align:center; font:400 76px/1.16 "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 0 rgba(0,20,50,.55),0 0 26px rgba(0,15,45,.85),0 0 60px rgba(0,15,45,.6); opacity:0; }}
    .ut span {{ display:inline-block; margin:0 .02em; opacity:0; }}
    .zu {{ position:absolute; left:0; right:0; margin:0 auto; top:1270px; width:fit-content; padding:26px 64px 34px; border-radius:999px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 0 70px rgba(255,190,70,.75),0 20px 40px rgba(0,0,0,.45); font:400 100px/1 "Lilita One",sans-serif; color:#4a2300; white-space:nowrap; opacity:0; }}
    .bi {{ position:absolute; left:0; right:0; margin:0 auto; top:1465px; width:fit-content; font:400 58px/1 "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 0 rgba(0,20,50,.6),0 0 30px rgba(0,15,45,.9); white-space:nowrap; opacity:0; }}
    .hw {{ position:absolute; left:0; right:0; top:1560px; text-align:center; font:600 32px/1 "Inter",sans-serif; color:rgba(255,255,255,.88); text-shadow:0 2px 12px rgba(0,0,0,.9); opacity:0; }}
    .sw {{ position:absolute; inset:0; background:#000; opacity:0; }} .wb {{ position:absolute; inset:0; background:#fff3d8; opacity:0; }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    {H}
    <div class="wb" id="s01-wb"></div>
    <div class="zu" id="s01-zu">muscheltal.de</div>
    <div class="bi" id="s01-bi">Link in Bio – zieh jetzt ein!</div>
    <div class="hw" id="s01-hw">3D-Filmszenen – das Spiel selbst ist in 2D</div>
    <div class="sw" id="s01-sw"></div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), J = {json.dumps(J)}, O = {json.dumps(OUT)}, U = {u:.3f};
      O.forEach(([l, e]) => {{ const f = J.find(j => j[0].startsWith(l + "w"))[1]; tl.set("#s01-" + l, {{ opacity: 1 }}, Math.max(0, f - .05)); tl.to("#s01-" + l, {{ opacity: 0, duration: .2 }}, e); }});
      J.forEach(([w, t]) => tl.fromTo("#s01-" + w, {{ opacity: 0, y: 22 }}, {{ opacity: 1, y: 0, duration: .22, ease: "power2.out", immediateRender: false }}, Math.max(0, t - .05)));
      tl.fromTo("#s01-wb", {{ opacity: .55 }}, {{ opacity: 0, duration: .6, immediateRender: false }}, 25.92);
      tl.fromTo("#s01-zu", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .4, ease: "back.out(2)", immediateRender: false }}, U - .1);
      tl.fromTo("#s01-zu", {{ scale: 1 }}, {{ scale: 1.05, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, U + .4);
      tl.fromTo("#s01-bi", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .3, immediateRender: false }}, U + .35);
      tl.fromTo("#s01-hw", {{ opacity: 0 }}, {{ opacity: 1, duration: .3, immediateRender: false }}, U + .5);
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,u)
