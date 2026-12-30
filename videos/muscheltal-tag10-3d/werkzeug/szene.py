#!/usr/bin/env python3
"""Ein-Wort-Untertitel, Original-Kommentare mit Namen, echte Menü-Bilder und Hinweise über dem Film -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
HI='hilfe! mit! muscheltal kostenloses jeder eigene hütte! laternenfest! wunsch fliegen täglich nur 2. januar 12 alle da! festhalten! zehn döner pünktlich! silvester-party allen 30. dezember code dich! das muscheltal.de muschel-taler glückskeks nachbar markier freunde! folgt wunsch!'.split()
W=[]
for l in T['lines']:
    q=[dict(w) for w in l['words']];i=0
    while i<len(q):   # Zusammengehöriges gemeinsam zeigen
        d=q[i]['display']
        if d=='2.' or d=='30.':W.append(dict(display=d+' '+q[i+1]['display'].strip(','),start=q[i]['start'],end=q[i+1]['end']));i+=2
        elif d.startswith('12'):W.append(dict(display='12 Uhr!',start=q[i]['start'],end=q[min(len(q)-1,i+1)]['end']));i+=2
        elif d=='…':i+=1
        else:W.append(q[i]);i+=1
W.sort(key=lambda w:w['start'])
W=[w for w in W if not C['z2']+.1<w['start']<C['d1']-.1]   # Namensschilder der Seilkette frei lassen
for a,b in zip(W,W[1:]):b['start']=max(b['start'],a['start']+.1)
H='';J=[]
for i,w in enumerate(W):
    s='muscheltal.de' if 'muscheltal' in w['display'] else w['display'].strip('„“.,:');e=min(max(w['end'],w['start']+.1)+.30,W[i+1]['start'] if i+1<len(W) else DUR);kl=s.lower().strip('!?:').replace(' ','')
    H+=f'<div class="w{" hi" if (kl in [h.strip('!?:') for h in HI] or kl[:2] in('2.','30','12')) else ""}" id="s01-w{i}" style="top:{1290 if not(C['k1']<=w['start']<C['n1']) else 1300}px;font-size:{min(150,int(1480/max(1,len(s))))}px">{s}</div>';J.append([i,round(w['start'],3),round(e,3)])
PI=[('a1','al','🚨 HILFE!!!',.0,C['m1']-.05,236),
('m1','ms','Das ist Muschel-Tal!',WO('M1','das')-.05,WO('M1','kostenlos')-.06,222),('m2','sc','🎮 Kostenloses Online-Spiel',WO('M1','kostenlos')-.02,C['m2']-.05,226),('m3','ti','🛖 Jeder Follower: eigene Hütte!',C['m2']+.05,C['l1']-.05,226),
('l1','al','🏮 LATERNENFEST!',WO('L1','laternen')-.05,C['l2']-.05,236),('l2','ti','✍️ Wunsch aufschreiben',C['l2']+.05,WO('L1','fliegen')-.10,226),('l3','ti','🏮 Und fliegen lassen!',WO('L1','fliegen')-.05,C['l3']-.05,226),('l4','al','⏰ Nur bis 2. Januar!',WO('L1','nur')-.05,C['w1']-.05,236),
('mo','sc','😳 Moment mal …',WO('W1','moment')-.05,C['z1']-.05,226),('z2','al','🔟 ZEHN Stück?!',WO('Z1','zehn')-.05,C['d1']-.05,236),('d1','sc','🥙 Wer war das?!',WO('D1','döner')-.05,C['f1']-.05,226),
('s1','al','🎆 SILVESTER-PARTY!',C['s1']+.05,WO('S1','vom')-.08,236),('s2','ti','30.12. – 2.1. · je 12 Uhr',WO('S1','vom')-.03,C['c1']-.05,226),
('c1','ti','🎁 Dein Geschenk-Code!',WO('C1','das')-.02,C['c2']-.05,226),('c2','ms','muscheltal.de',C['c2']+.05,WO('C1','muschel-taler')-.06,212),('c3','ti','1. Muschel-Taler antippen',WO('C1','muschel-taler')-.02,WO('C1','ganz')-.06,218),('c4','ti','2. Ganz nach unten',WO('C1','ganz')-.02,WO('C1','eingeben')-.28,218),('c5','ti','3. MUSCHELTAL2027 eingeben',WO('C1','eingeben')-.24,C['k1']-.05,218),
('k1','al','🥠 GLÜCKSKEKS!',WO('K1','glücks')-.05,C['n1']-.05,226),('k2','co','🔑 MUSCHELTAL2027',WO('K1','glücks')+.35,C['n1']-.05,1478),('k3','kl','+ Glücks-Taler + Feuerwerk-Schild · bis 23. Januar',WO('K1','glücks')+.50,C['n1']-.05,1602),
('n1','ti','🏝️ Hier ist noch Platz!',C['n1']+.05,WO('N1','markier')-.06,226),('n2','ti','👇 Markier deine Freunde!',WO('N1','markier')-.02,WO('N1','folgt')-.06,236),('n3','al','➕ Jetzt folgen!',WO('N1','folgt')-.02,C['e1']-.05,236),
('e1','ms','muscheltal.de',C['e1']+.10,WO('E1','lass')-.05,222)]
KH=[];BI=[];AL=[(q[0],q[3],q[4]) for q in PI]
html=f"""<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .w {{ position:absolute; left:60px; right:60px; top:1290px; height:180px; display:flex; align-items:center; justify-content:center; font-family:"Lilita One",sans-serif; line-height:1; color:#fff; -webkit-text-stroke:22px #0b0f1c; paint-order:stroke fill; white-space:nowrap; opacity:0; filter:drop-shadow(0 10px 0 rgba(0,0,0,.35)); }}
    .w.hi {{ color:#ffe14a; }}
    .ms,.sc,.ti,.al,.bl,.stp,.co,.kl {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; box-sizing:border-box; display:flex; align-items:center; justify-content:center; white-space:nowrap; font-family:"Lilita One",sans-serif; line-height:1; opacity:0; border-radius:99px; }}
    .ms {{ height:138px; padding:0 58px 6px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font-size:86px; }}
    .sc {{ height:112px; padding:0 46px 5px; background:#fff; color:#d6146c; font-size:60px; box-shadow:0 12px 30px rgba(0,20,50,.35); }}
    .ti {{ height:128px; padding:0 44px 6px; border-radius:38px; background:#d6146c; border:7px solid #fff; color:#fff; font-size:62px; box-shadow:0 14px 34px rgba(60,0,40,.45); }}
    .al {{ height:150px; padding:0 50px 7px; border-radius:38px; background:#6a1fc9; border:9px solid #ffe14a; color:#fff; font-size:84px; box-shadow:0 0 60px rgba(255,200,60,.6); }}
    .co {{ height:118px; padding:0 48px 6px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 0 60px rgba(255,190,60,.8); color:#4a2300; font-size:74px; }}
    .kl {{ height:74px; padding:0 32px 3px; background:rgba(12,16,40,.88); color:#fff; font-size:38px; }}
    .bl {{ width:880px; padding:30px 44px 36px; border-radius:46px 46px 46px 10px; background:#fff; color:#1a1d2b; font:700 52px/1.18 Inter,sans-serif; white-space:normal; flex-direction:column; align-items:flex-start; box-shadow:0 18px 44px rgba(10,0,40,.5); }} .bl b {{ font-size:38px; color:#6f7485; margin-bottom:10px; }}
    .rot {{ position:absolute; inset:0; opacity:0; box-shadow:inset 0 0 0 26px rgba(255,48,64,.95), inset 0 0 190px 70px rgba(255,30,50,.65); }}
    .stp {{ height:168px; padding:0 48px 8px; background:#fff; border:12px solid #e0156e; border-radius:28px; color:#e0156e; font-size:104px; box-shadow:0 20px 50px rgba(40,0,30,.45); }}
    .kk {{ position:absolute; box-sizing:border-box; border-radius:32px; border:5px solid #fff; overflow:hidden; background:#000; box-shadow:0 18px 44px rgba(0,0,0,.5); opacity:0; }} .kk img {{ display:block; width:100%; }}
    .kn {{ position:absolute; height:84px; display:flex; align-items:center; padding:0 36px 4px; border-radius:99px; background:#7a3ff0; border:5px solid #fff; color:#fff; font:400 48px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 12px 28px rgba(20,0,60,.4); opacity:0; }}
    .bi {{ position:absolute; box-sizing:border-box; border-radius:34px; border:7px solid #fff; overflow:hidden; background:#fff6e4; box-shadow:0 20px 50px rgba(0,10,40,.45); opacity:0; }} .bi img {{ display:block; width:100%; }}
    .fi {{ position:absolute; font-size:150px; line-height:1; opacity:0; filter:drop-shadow(0 8px 12px rgba(0,0,0,.45)); }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="rot" id="s01-rot"></div>{''.join(a+b for a,b in KH)}{''.join(f'<div class="bi" id="s01-{i}" style="left:{x}px;top:{y}px;width:{b}px;height:{h}px"><img src="assets/{i}.png"></div>' for i,b,h,x,y,_,_ in BI)}
    {''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}{H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), $ = s => "#s01-" + s;
      {json.dumps(J)}.forEach(([i, a, e]) => {{ if (i) tl.fromTo($("w" + i), {{ opacity: 0, scale: .72 }}, {{ opacity: 1, scale: 1, duration: Math.max(.02, Math.min(.1, (e - a) * .5)), ease: "back.out(2)", immediateRender: false }}, a); else tl.set($("w0"), {{ opacity: 1 }}, 0); tl.set($("w" + i), {{ opacity: 0 }}, e); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,a,b in AL])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .26, ease: "back.out(1.8)", immediateRender: false }}, a); if (b < {DUR:.3f}) tl.to($(i), {{ opacity: 0, duration: .07 }}, b); }});
      for (let t = 0; t < {C['m1']:.3f} - .3; t += .46) {{ tl.set($("rot"), {{ opacity: .95 }}, t); tl.to($("rot"), {{ opacity: .12, duration: .40, ease: "power1.in" }}, t + .05); }}
      tl.set($("rot"), {{ opacity: 0 }}, {C['m1']:.3f}); tl.to($("rot"), {{ opacity: .95, duration: .30, ease: "power2.in" }}, {DUR-.32:.3f});   // Alarm schwillt an und geht nahtlos in Bild 0 über
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
"""
(P/'scenes/s01.html').write_text(html);print('ok',DUR,{k:round(v,2) for k,v in C.items()})
