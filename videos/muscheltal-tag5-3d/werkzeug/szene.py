#!/usr/bin/env python3
"""Ein-Wort-Untertitel, Original-Kommentare mit Namen, echte Menü-Bilder und Hinweise über dem Film -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
HI='achtung einhorn steckt horn muscheltal.de fünf wünsche eskalieren dilara luisa meerkauf zack eingestellt neu einkaufen muschel-talern fertig schaufel kokos-küste schatzkarte psst dir muschelpass bild hautfarbe haare föhn&flut outfit coast&cotton rahmen titel hintergrund muschel-shop folg einzug nacht rausziehen'.split()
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
    H+=f'<div class="w{" hi" if kl in HI else ""}" id="s01-w{i}" style="font-size:{min(150,int(1480/max(1,len(s))))}px">{s}</div>';J.append([i,round(w['start'],3),round(e,3)])
def kom(i,b,h,name,x,top):return f'<div class="kk" id="s01-{i}" style="left:{x}px;top:{top}px;width:{b}px;height:{h}px"><img src="assets/{i}.png"></div>',f'<div class="kn" id="s01-{i}n" style="left:{x+34}px;top:{top+h+14}px">{name}</div>'
Z=WO('M1','zack');E_=WO('E1','einzug')
KO=[('komb',900,264,'@buddiesmum91',60,236,C['x3']+.04,C['x5']-.06),('komd',790,241,'@dilara.kss1',50,226,C['x7']+.06,Z-.03),('koml',790,307,'@_luisa906',190,582,C['x7']+.22,Z-.03)]
BI=[('spiel',800,517,60,290,WO('H3','horn')-.15,C['x6']-.08),('regal',620,910,230,300,WO('M2','regal')-.12,WO('M2','mit')-.10),('pass',820,650,70,236,WO('A1','muschelpass')-.10,WO('A1','hautfarbe')-.22),('haut',500,443,60,236,WO('A1','hautfarbe')-.18,C['xd']-.06)]
PI=[('a1','ti','So sieht’s im Spiel aus 👇',WO('H3','horn')-.10,C['x6']-.08,226),('a2','ms','muscheltal.de',WO('H3','muscheltal')-.05,C['x6']-.08,868),('b1','ti','🌴 TAG 5',C['x6']+.05,C['x7']-.05,250),
('c1','stp','EINGESTELLT!',WO('M1','eingest')-.08,C['x8']-.05,1080),('c2','ms','muscheltal.de',WO('M1','alle')-.05,C['x8']-.05,232),('d1','ti','🛒 NEU: der Meerkauf',WO('M2','neu')-.05,C['x9']-.05,240),
('d2','sc','1️⃣ Zur Tür laufen',C['x9']+.02,WO('M2','regal')-.14,250),('d3','sc','3️⃣ Mit Muschel-Talern zahlen',WO('M2','mit')-.06,C['xa']-.05,250),
('e1','ti','🗺️ Schatzkarte versteckt!',WO('S2','schatz')-.10,WO('S2','psst')-.08,240),('e2','ti','🤫 PSSST!',WO('S2','psst')-.05,C['xc']-.06,240),
('f0','ti','✨ So änderst du deinen Avatar',C['xc']+.10,WO('A1','muschelpass')-.14,250),('f2','ti','💇 Haare',C['xd']+.05,WO('A2','okay')-.5,226),('f3','ti','👕 Outfit',C['xe']+.03,C['xf']-.05,226),
('g1','ti','🖼️ Profilrahmen',WO('A4','rahmen')-.05,WO('A4','titel')-.03,250),('g2','ti','🏷️ Titel „Wellenreiter“',WO('A4','titel'),WO('A4','hinter')-.03,250),('g3','ti','🌅 Hintergrund',WO('A4','hinter'),WO('A4','muschel-shop')-.06,250),('g4','ms','muscheltal.de',WO('A4','muschel-shop')-.03,C['xg']-.05,250),
('h1','sc','➕ Folgen',WO('E1','folg'),C['xh']-.05,240),('h2','ti','💬 „EINZUG“ kommentieren',E_-.10,C['xh']-.05,372),('i1','ms','muscheltal.de',WO('E2','muscheltal')-.35,C['xj']-.05,250),('j1','sc','💬 „EINZUG“ kommentieren',C['xj']+.10,DUR+1,250),('j2','ms','muscheltal.de',C['xj']+.18,DUR+1,382)]
KH=[kom(*q[:6]) for q in KO];AL=[(q[0],q[6],q[7]) for q in KO]+[(q[0]+'n',q[6]+.10,q[7]) for q in KO]+[(q[0],q[5],q[6]) for q in BI]+[(q[0],q[3],q[4]) for q in PI]
TP_=WO('A1','bild')-.10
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
    <div class="fi" id="s01-fi" style="left:125px;top:345px">👇</div>
    {''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}{H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), $ = s => "#s01-" + s;
      {json.dumps(J)}.forEach(([i, a, e]) => {{ if (i) tl.fromTo($("w" + i), {{ opacity: 0, scale: .72 }}, {{ opacity: 1, scale: 1, duration: Math.max(.02, Math.min(.1, (e - a) * .5)), ease: "back.out(2)", immediateRender: false }}, a); else tl.set($("w0"), {{ opacity: 1 }}, 0); tl.set($("w" + i), {{ opacity: 0 }}, e); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,a,b in AL])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .26, ease: "back.out(1.8)", immediateRender: false }}, a); if (b < {DUR:.3f}) tl.to($(i), {{ opacity: 0, duration: .07 }}, b); }});
      tl.fromTo($("fi"), {{ opacity: 0, x: 120, y: -140 }}, {{ opacity: 1, x: 0, y: 0, duration: .3, ease: "power2.out", immediateRender: false }}, {TP_:.3f}); tl.to($("fi"), {{ scale: .8, duration: .09, yoyo: true, repeat: 1 }}, {TP_+.42:.3f}); tl.set($("fi"), {{ opacity: 0 }}, {WO('A1','hautfarbe')-.22:.3f});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
"""
(P/'scenes/s01.html').write_text(html);print('ok',DUR,{k:round(v,2) for k,v in C.items()})
