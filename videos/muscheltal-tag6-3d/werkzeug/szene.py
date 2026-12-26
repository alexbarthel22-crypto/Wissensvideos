#!/usr/bin/env python3
"""Ein-Wort-Untertitel, Original-Kommentare mit Namen, echte Menü-Bilder und Hinweise über dem Film -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
HI='mandarine weg eingebrochen geklaut keiner verlässt insel sechs muscheltal.de cappy frage wer war das pfotenabdrücke tierheim riesenschnauzer socke schatten getunten roller 50%schneller hinterher flohmarkt muffins huss steg angelfieber haken schatz fisch bauen kommentare mitspielen finde'.split()
W=[]
for l in T['lines']:
    q=[dict(w) for w in l['words']];i=0
    while i<len(q):   # Zusammengehöriges gemeinsam zeigen
        d=q[i]['display']
        if d=='Angel':W.append(dict(display='Angel Fieber,',start=q[i]['start'],end=q[i+1]['end']));i+=2
        elif d=='50':W.append(dict(display='50 % schneller!',start=q[i]['start'],end=q[i+2]['end']));i+=3
        elif d=='…':i+=1
        else:W.append(q[i]);i+=1
W.sort(key=lambda w:w['start'])
for a,b in zip(W,W[1:]):b['start']=max(b['start'],a['start']+.1)
H='';J=[]
for i,w in enumerate(W):
    s='muscheltal.de' if 'muscheltal' in w['display'] else w['display'].strip('„“.,:');e=min(max(w['end'],w['start']+.1)+.30,W[i+1]['start'] if i+1<len(W) else DUR);kl=s.lower().strip('!?:').replace(' ','')
    H+=f'<div class="w{" hi" if kl in HI else ""}" id="s01-w{i}" style="font-size:{min(150,int(1480/max(1,len(s))))}px">{s}</div>';J.append([i,round(w['start'],3),round(e,3)])
TB=WO('T6','wer');TK=WO('E1','schreib')
PI=[('a1','ti','🌴 TAG 6',C['l1']+.05,TB-.08,226),('a2','ms','muscheltal.de',WO('T6','muscheltal')-.05,TB-.08,370),
('b1','ti','🔍 SPUR 1',C['m1']+.03,C['m2']-.05,250),('b2','ti','🆕 Riesenschnauzer',WO('S1','riesen')-.10,C['m3']-.04,480),('c1','ti','🔍 SPUR 2',C['n1']+.03,WO('S2','getunt')-.08,250),('c2','ti','🆕 Tuning in der Werkstatt',WO('S2','getunt')-.05,C['n2']-.04,250),
('d1','ti','🔍 SPUR 3: Flohmarkt',C['o1']+.03,C['o2']-.04,250),('e1','ti','🎣 Angel Fieber',WO('S4','angel')-.08,WO('S4','da')-.10,250),
('f2','ti','👇 Ab in die Kommentare!',WO('E1','schreib')+.05,C['q2']-.05,226),('g1','ms','muscheltal.de',WO('E2','muscheltal')-.30,C['q3']-.05,250),('g2','sc','🔗 Link in Bio',WO('E2','muscheltal')+.25,C['q3']-.05,410)]
KH=[];BI=[];AL=[(q[0],q[3],q[4]) for q in PI]
html=f"""<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .w {{ position:absolute; left:60px; right:60px; top:1290px; height:180px; display:flex; align-items:center; justify-content:center; font-family:"Lilita One",sans-serif; line-height:1; color:#fff; -webkit-text-stroke:22px #0b0f1c; paint-order:stroke fill; white-space:nowrap; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.35)); }}
    .w.hi {{ color:#ffe14a; }}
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
    {''.join(a+b for a,b in KH)}{''.join(f'<div class="bi" id="s01-{i}" style="left:{x}px;top:{y}px;width:{b}px;height:{h}px"><img src="assets/{i}.png"></div>' for i,b,h,x,y,_,_ in BI)}
    {''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}{H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), $ = s => "#s01-" + s;
      {json.dumps(J)}.forEach(([i, a, e]) => {{ if (i) tl.fromTo($("w" + i), {{ opacity: 0, scale: .72 }}, {{ opacity: 1, scale: 1, duration: Math.max(.02, Math.min(.1, (e - a) * .5)), ease: "back.out(2)", immediateRender: false }}, a); else tl.set($("w0"), {{ opacity: 1 }}, 0); tl.set($("w" + i), {{ opacity: 0 }}, e); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,a,b in AL])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .26, ease: "back.out(1.8)", immediateRender: false }}, a); if (b < {DUR:.3f}) tl.to($(i), {{ opacity: 0, duration: .07 }}, b); }});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
"""
(P/'scenes/s01.html').write_text(html);print('ok',DUR,{k:round(v,2) for k,v in C.items()})
