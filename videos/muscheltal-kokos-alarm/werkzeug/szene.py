#!/usr/bin/env python3
"""Ein-Wort-Untertitel, Original-Kommentare mit Namen, echte Menü-Bilder und Hinweise über dem Film -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if x['display'].lower().strip('„“!?:.').startswith(w)][0]
HI='alarm dein haus himmel kokosnuss tür deinem namen jeden neue ein folg nacht morgen früh hütte'.split()
W=[]
for l in T['lines']:
    q=[dict(w) for w in l['words']];i=0
    while i<len(q):   # „Föhn & Flut“ und „Coast & Cotton“ zusammen zeigen
        if i+2<len(q) and q[i+1]['display']=='&':W.append(dict(display=q[i]['display']+' & '+q[i+2]['display'],start=q[i]['start'],end=q[i+2]['end']));i+=3
        else:W.append(q[i]);i+=1
W.sort(key=lambda w:w['start'])
for a,b in zip(W,W[1:]):b['start']=max(b['start'],a['start']+.1)
H='';J=[]
for i,w in enumerate(W):
    s='muscheltal.de' if 'muscheltal' in w['display'] else w['display'].strip('„“.,:');e=min(max(w['end'],w['start']+.1)+.30,W[i+1]['start'] if i+1<len(W) else DUR);kl=s.lower().strip('!?:').replace(' ','')
    H+=f'<div class="w{" hi" if kl in HI else ""}" id="s01-w{i}" style="font-size:{(215 if i==0 else min(150,int(1480/max(1,len(s)))))}px">{s}</div>';J.append([i,round(w['start'],3),round(e,3)])
BI=[];KH=[]
TF=WO('C1','folg');TG=WO('D1','folg');TN=WO('A2','deinem')
PI=[('a1','ms','muscheltal.de',TN+.26,C['h3']-.05,240),('b1','ti','👀 1.200+ wohnen schon hier',C['h3']+1.14,TF-.46,240),('c1','sc','👉 Einfach folgen!',TF+.12,C['h5']-.05,250),
('n1','ti','🔨 Über Nacht gebaut',C['h5']+.10,C['h6']-.05,240),('m1','ms','muscheltal.de',C['h6']+.10,C['h7']-.05,240),
('e1','ti','👉 Folgen & einziehen!',TG+.34,DUR-.66,232),('e2','ms','muscheltal.de',TG+.55,DUR-.66,388)]
AL=[(q[0],q[3],q[4]) for q in PI]
html=f"""<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .w {{ position:absolute; left:60px; right:60px; top:1470px; height:180px; display:flex; align-items:center; justify-content:center; font-family:"Lilita One",sans-serif; line-height:1; color:#fff; -webkit-text-stroke:22px #0b0f1c; paint-order:stroke fill; white-space:nowrap; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.35)); }}
    .w.hi {{ color:#ffe14a; }} #s01-w0 {{ color:#ff1a1a; -webkit-text-stroke:32px #fff; top:1230px; left:0; right:0; }}
    .al {{ position:absolute; inset:0; box-sizing:border-box; opacity:0; border:34px solid #ff0a0a; box-shadow:inset 0 0 70px 26px rgba(255,20,20,.95), inset 0 0 260px 90px rgba(255,0,0,.62); }}
    .ms,.sc,.ti,.stp {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; box-sizing:border-box; display:flex; align-items:center; justify-content:center; white-space:nowrap; font-family:"Lilita One",sans-serif; line-height:1; opacity:0; border-radius:99px; }}
    .ms {{ height:138px; padding:0 58px 6px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font-size:86px; }}
    .sc {{ height:112px; padding:0 46px 5px; background:#fff; color:#d6146c; font-size:60px; box-shadow:0 12px 30px rgba(0,20,50,.35); }}
    .ti {{ height:128px; padding:0 44px 6px; border-radius:38px; background:#d6146c; border:7px solid #fff; color:#fff; font-size:62px; box-shadow:0 14px 34px rgba(60,0,40,.45); }}
    .stp {{ height:168px; padding:0 48px 8px; background:#fff; border:12px solid #e0156e; border-radius:28px; color:#e0156e; font-size:104px; box-shadow:0 20px 50px rgba(40,0,30,.45); }}
    .kk {{ position:absolute; box-sizing:border-box; border-radius:32px; border:5px solid #fff; overflow:hidden; background:#000; box-shadow:0 18px 44px rgba(0,0,0,.5); opacity:0; }} .kk img {{ display:block; width:100%; }}
    .kn {{ position:absolute; height:84px; display:flex; align-items:center; padding:0 36px 4px; border-radius:99px; background:#7a3ff0; border:5px solid #fff; color:#fff; font:400 48px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 12px 28px rgba(20,0,60,.4); opacity:0; }}
    .bi {{ position:absolute; box-sizing:border-box; border-radius:34px; border:7px solid #fff; overflow:hidden; background:#fff6e4; box-shadow:0 20px 50px rgba(0,10,40,.45); opacity:0; }} .bi img {{ display:block; width:100%; }}
    .fi {{ position:absolute; font-size:150px; line-height:1; opacity:0; filter:drop-shadow(0 8px 12px rgba(0,0,0,.45)); }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="al" id="s01-al"></div>{''.join(a+b for a,b in KH)}{''.join(f'<div class="bi" id="s01-{i}" style="left:{x}px;top:{y}px;width:{b}px;height:{h}px"><img src="assets/{i}.png"></div>' for i,b,h,x,y,_,_ in BI)}
    {''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}{H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), $ = s => "#s01-" + s;
      {json.dumps(J)}.forEach(([i, a, e]) => {{ if (i) tl.fromTo($("w" + i), {{ opacity: 0, scale: .72 }}, {{ opacity: 1, scale: 1, duration: Math.max(.02, Math.min(.1, (e - a) * .5)), ease: "back.out(2)", immediateRender: false }}, a); else tl.set($("w0"), {{ opacity: 1 }}, 0); tl.set($("w" + i), {{ opacity: 0 }}, e); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,a,b in AL])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .26, ease: "back.out(1.8)", immediateRender: false }}, a); if (b < {DUR:.3f}) tl.to($(i), {{ opacity: 0, duration: .07 }}, b); }});
      tl.fromTo($("w0"), {{ scale: 1.22, rotation: -5 }}, {{ scale: 1.08, rotation: -3, duration: .16, ease: "power3.out" }}, 0); for (let k = 0; k < 14; k++) tl.set($("w0"), {{ x: (k % 2 ? -1 : 1) * (22 - k), y: (k % 3 - 1) * 12 }}, .28 + k * .042);
      // roter Alarm-Rahmen: pulst mit der Sirene (unter 2 Pulse je Sekunde), kommt zum Schluss wieder
      tl.set($("al"), {{ opacity: 1 }}, 0);
      {json.dumps([[0,3.36],[TG,DUR]])}.forEach(([a, e]) => {{ for (let q = a; q < e - .02; q += .56) {{ tl.fromTo($("al"), {{ opacity: 1 }}, {{ opacity: .38, duration: .30, ease: "power1.in", immediateRender: false }}, q + .02); tl.to($("al"), {{ opacity: 1, duration: .20, ease: "power2.out" }}, q + .34); }} }});
      tl.to($("al"), {{ opacity: 0, duration: .14 }}, 3.40); tl.set($("al"), {{ opacity: 1 }}, {TG:.3f}); 
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
"""
(P/'scenes/s01.html').write_text(html);print('ok',DUR,{k:round(v,2) for k,v in C.items()})
