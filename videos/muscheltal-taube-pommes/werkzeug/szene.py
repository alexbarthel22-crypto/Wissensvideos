#!/usr/bin/env python3
"""Ein-Wort-Untertitel, HUSS!-Einschläge und kurze Hinweise über dem Film -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
HI='399 400 399! mieeeeete günther vermieter pommes vierhundert muschel-taler kartoffel dreihundertneunundneunzig letzte cousin lecker fisch bodyguards finanzamt versteuert freitag elon musk mond miete sofort frei folg hütte muscheltal.de viernes papa frita oma'.split()
W=[dict(w) for l in T['lines'] for w in l['words']]
for b in(3,7,11):   # Sprechchor
    f=C['s14']+b*60/128;W+=[dict(display=d,start=f+o,end=f+o+e) for d,o,e in(('¡VIERNES',-1.06,.5),('DE',-.55,.15),('PAPA',-.36,.33),('FRITA!',0,.42))]
W.sort(key=lambda w:w['start'])
for a,b in zip(W,W[1:]):b['start']=max(b['start'],a['start']+.1)  # jedes Wort mindestens 0,1 s
H='';J=[]
for i,w in enumerate(W):
    if w['display'].lower().startswith('freitag'):continue  # steht schon groß auf dem Kalender
    s=w['display'].strip('„“.,?…') if 'muscheltal' not in w['display'] else 'muscheltal.de';s={'dreihundertneunundneunzig!':'399!','vierhundert':'400'}.get(s,s);e=min(max(w['end'],w['start']+.1)+.30,W[i+1]['start'] if i+1<len(W) else DUR)
    H+=f'<div class="w{" hi" if s.lower().strip('¡!') in HI else ""}" id="s01-w{i}" style="font-size:{min(150,int(1480/max(1,len(s))))}px{';top:1470px' if C['s5']-.1<w['start']<C['s6']-.1 else ''}">{s}</div>';J.append([i,round(w['start'],3),round(e,3)])
HT=[C['sh1']+.025+x+.97*b for b in range(4) for x in(.07,.28,.48)];XY=[(90,300),(430,420),(200,560)]
HU=''.join(f'<div class="hu" id="s01-h{i}" style="left:{XY[i%3][0]}px;top:{XY[i%3][1]-90*(i>5)}px;font-size:{170 if i%3<2 else 210}px">HUSS!</div>' for i in range(12));HJ=[[round(h,3),round(min(HT[i-i%3]+.92,C['s8']-.02),3),(-9,7,-4)[i%3]] for i,h in enumerate(HT)]
ST=WO('L7','versteuert')+.92
PI=[('p1','sc','🐦 Günther (Vermieter)',C['s2']+.30,[l for l in T['lines'] if l['id']=='L2b'][0]['start']-.25,300),('p2','sc','➕ Folgen',WO('L11','folg'),C['s20']-.08,262),('p3','sc','💬 „Hütte“ kommentieren',WO('L11','hütte')-.1 if 0 else [q['start'] for q in LI['L11']['words'] if 'Hütte' in q['display']][1]-.1,C['s20']-.08,392),('p4','ms','muscheltal.de',WO('L11','muscheltal')-.05,DUR+1,522)]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .w {{ position:absolute; left:60px; right:60px; top:1290px; height:180px; display:flex; align-items:center; justify-content:center; font-family:"Lilita One",sans-serif; line-height:1; color:#fff; -webkit-text-stroke:22px #0b0f1c; paint-order:stroke fill; white-space:nowrap; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.35)); }}
    .w.hi {{ color:#ffe14a; }}
    .hu {{ position:absolute; font-family:"Lilita One",sans-serif; line-height:1; color:#ff8a1f; -webkit-text-stroke:26px #fff; paint-order:stroke fill; opacity:0; filter:drop-shadow(0 12px 0 rgba(10,10,40,.55)); }}
    .stp {{ position:absolute; left:120px; width:840px; top:640px; height:470px; box-sizing:border-box; border:22px solid #d3121f; border-radius:44px; outline:7px solid #d3121f; outline-offset:12px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; font-family:"Lilita One",sans-serif; line-height:1; color:#d3121f; background:rgba(255,248,240,.90); opacity:0; white-space:nowrap; }}
    .stp b {{ font-weight:400; font-size:150px; }} .stp i {{ font-style:normal; font-size:52px; }}
    .ms,.sc {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; box-sizing:border-box; display:flex; align-items:center; justify-content:center; white-space:nowrap; font-family:"Lilita One",sans-serif; line-height:1; opacity:0; border-radius:99px; }}
    .ms {{ height:138px; padding:0 58px 6px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font-size:86px; }}
    .sc {{ height:112px; padding:0 46px 5px; background:#fff; color:#d6146c; font-size:60px; box-shadow:0 12px 30px rgba(0,20,50,.35); }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="stp" id="s01-stp"><b>ILLEGALE</b><b>POMMES</b><i>Finanzamt Muschel-Tal</i></div>
    {HU}{''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}{H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), $ = s => "#s01-" + s;
      {json.dumps(J)}.forEach(([i, a, e]) => {{ if (i) tl.fromTo($("w" + i), {{ opacity: 0, scale: .72 }}, {{ opacity: 1, scale: 1, duration: Math.max(.02, Math.min(.1, (e - a) * .5)), ease: "back.out(2)", immediateRender: false }}, a); else tl.set($("w0"), {{ opacity: 1 }}, 0); tl.set($("w" + i), {{ opacity: 0 }}, e); }});
      {json.dumps(HJ)}.forEach(([a, e, r], i) => {{ tl.fromTo($("h" + i), {{ opacity: 0, scale: 2.4, rotation: r * 3 }}, {{ opacity: 1, scale: 1, rotation: r, duration: .07, ease: "power3.in", immediateRender: false }}, a - .05); tl.set($("h" + i), {{ opacity: 0 }}, e); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,_,a,b,_ in PI])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .28, ease: "back.out(1.9)", immediateRender: false }}, a); if (b < {DUR:.3f}) tl.to($(i), {{ opacity: 0, duration: .08 }}, b); }});
      tl.fromTo($("stp"), {{ opacity: 0, scale: 2.6, rotation: -24 }}, {{ opacity: 1, scale: 1, rotation: -11, duration: .11, ease: "power3.in", immediateRender: false }}, {ST-.09:.3f}); tl.set($("stp"), {{ opacity: 0 }}, {C['s12']-.01:.3f});
      tl.to($("p4"), {{ top: 250, duration: .25, ease: "power2.out" }}, {C['s20']-.05:.3f});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,{k:round(v,2) for k,v in C.items()})
