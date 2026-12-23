#!/usr/bin/env python3
"""Kommentar-Flut + Texte über dem 3D-Film „STOPP“. Jeder Kommentar ploppt auf, stürzt nach unten und wird zur Hütte.
-> scenes/s01.html, werkzeug/karten.json (Zeitpunkte für die Plings in ton.py). Kommentare ohne Nutzernamen: Beispiele, keine echten Zitate."""
import json,random
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings_roh.json').read_text());C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
DUR=q/24;LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
R=random.Random(4);TX=['Hütte!!','Ich will einziehen 😭','ICH AUCH!!','Hütte bitte 🥺','Kann ich noch rein??','HÜTTEEEE','ich ich ich 🙋','Mama, ich zieh aus 😂','Will neben meiner BFF wohnen','hütte 🥥','Bitte mit Meerblick 🌊','Wo ist meine Hütte?','Ich zieh ein!!','Für mich auch eine 🏝️','Hütte Hütte Hütte','Noch was frei??','JAAA ich will 😍','Ich pack schon Koffer 🧳','Einziehen pls 🙏','HÜTTE. JETZT.']
AV=[('🐼','#ffd6e5'),('🦊','#ffe2c4'),('🐸','#d8f7cf'),('🦄','#ead9ff'),('🐱','#fff0b8'),('🐶','#d4ecff'),('🐨','#e3e7ee'),('🐙','#ffd2d2'),('🐵','#f3dfc8'),('🐯','#ffe6b0')]
K=[]   # (rein, raus, x-Mitte, y-Mitte, Größe, Drehung, Text, Modus)  Modus: 'b' bleibt bis raus, 'f' stürzt nach unten
def k(t,r,x,y,s,d,tx,m='f'):r=max(r,t+.36);K.append((round(t,3),round(r,3),x,y,s,d,tx,m))
# Hook: drei sind schon da, dann Flut
HK=[(0,300,520,.95),(0,800,600,.9),(.22,560,560,1.),(.45,250,650,.85),(.62,850,720,.85),(.80,225,790,.8),(.95,880,850,.8),(1.10,520,480,.95),(1.24,860,590,.9),(1.38,205,930,.75),(1.50,895,980,.75),(1.62,300,600,.95),(1.74,780,500,.95),(1.86,540,640,1.),(1.98,235,1060,.75),(2.08,870,1110,.75),(2.18,430,540,1.05),(2.28,690,600,1.05)]
for i,(t,x,y,s) in enumerate(HK):k(t,C['n2'],x,y,s,R.uniform(-7,7),TX[i%20],'b')
for a,x,y,s,i in((.42,250,470,.9,0),(.82,830,450,.9,2),(1.15,270,640,.72,9),(1.48,800,640,.72,4)):k(C['n2']+a-.42,C['n2']+a,x,y,s,R.uniform(-5,5),TX[i])
k(WO('L2','hütte')-.10,C['n2']+1.93,540,360,1.5,-3,'Hütte!! 🏝️')
for i,(a,x) in enumerate(((.10,330),(.55,760),(.95,320),(1.32,770),(1.72,330),(2.10,760),(2.48,340),(2.82,750),(3.2,330),(3.6,760))):k(C['n3']+max(0,a-.46),C['n3']+a,x,330+60*(i%2),1.05,R.uniform(-6,6),TX[(i*3+3)%20])
for i in range(8):k(C['n4']+.0+i*.085,C['n4']+.52+i*.05,[230,800,520,300,820,560,260,780][i],[300,320,430,520,560,680,760,800][i],.95,R.uniform(-8,8),TX[(i*7+1)%20])
for i in range(8):t=C['n4']+1.45+i*.14;k(t,t+.50,[215,860,230,850,540][i%5]+R.uniform(-25,25),[660,700,860,900,790][i%5]+R.uniform(-30,30),.78,R.uniform(-8,8),TX[(i*3+2)%20])
(P/'werkzeug/karten.json').write_text(json.dumps([[t,.8 if m=='b' else .6] for t,_,_,_,_,_,_,m in K if t>0]))
def karte(i,q):
    t,r,x,y,s,d,tx,m=q;e,f=AV[(i*7+3)%10];return f'<div class="k" id="s01-k{i}" style="left:{x-540:.0f}px;top:{y-62:.0f}px"><b class="ki"><i style="background:{f}">{e}</i><span><small>Neuer Kommentar</small>{tx}</span></b></div>'
KH='\n'.join(karte(i,q) for i,q in enumerate(K));KJ=[[i,q[0],q[1],q[4],round(q[5],1),q[7]] for i,q in enumerate(K)]
# Untertitel
FA=['#e0247a','#0a7f7c','#7a3ff0','#1763c4'];HI={'hütte','zack','kracht','himmel','noch','hilfe','explodiert','1.200','rundes','melone','folg','nacht','muscheltal.de','jetzt','mathelehrer','morgen','nö'};G=[];rein=lambda s:s.lower().strip('„“,.!?…')
for l in T['lines']:
    if l['id'] in('L1','L11'):continue
    c=[];n=0;W=[w for w in l['words'] if w['display'].strip('–… ')]
    for i,w in enumerate(W):
        c.append(w);n+=len(w['display'])+1;r=sum(len(x['display'])+1 for x in W[i+1:]);nx=W[i+1]['display'] if i+1<len(W) else '';e_=w['display'][-1] in '.!?'
        if (e_ and n>=6) or (w['display'][-1]==',' and n>=9 and r>=8) or (n>=20 and r>=6 and not(nx[-1:] in '.!?:,' and n+len(nx)<34)):G.append(c);c=[];n=0
    if c:G.append(c)
H='';J=[]
for i,c in enumerate(G):
    nx=G[i+1][0]['start']-.05 if i+1<len(G) else DUR;e=min(c[-1]['end']+.30,nx);H+=f'<div class="ut{' ob' if C['n5']-.05<=c[0]['start']<C['n8']-.1 or c[0]['display']=='Über' and c[1]['display']=='1.200' else ''}" id="s01-u{i}"><b style="background:{FA[i%4]}">'+' '.join(f'<span class="{"hi" if rein(w["display"]) in HI else ""}" id="s01-u{i}w{j}">{w["display"]}</span>' for j,w in enumerate(c))+'</b></div>\n';J.append([i,[[j,round(w['start'],3)] for j,w in enumerate(c)],round(e,3)])
hoert=WO('L1','hört');komm=WO('L1','komment');NEIN=LI['L11']['start'];SM=C['n7']+3.50;tz=NEIN+.62;fj=WO('L9','jetzt');sch=WO('L7','schreib');MA=WO('L6','hütte')+.34;ML=WO('L5','melone')
PI=[('p1','sc','1. Folgen',WO('L7','folg')-.06,sch-.06),('p2','sc','2. „Hütte“ kommentieren',sch,C['p2']-.03),('p3','sc','3. Über Nacht wird gebaut',C['p2'],C['p3']-.04),('p4','sc','4. Morgen mitspielen!',C['p3'],C['n6']-.04),('p8','ti','JETZT FOLGEN!',fj-.08,WO('L9','sonst')-.05),('p9','mel','MELONE?!',ML-.04,C['n8']+4.16),('p10','man','+1 Mandarine 🍊',MA+.04,21.66),('p11','mel','MEINE MELONE!',WO('L10','meine')-.05,SM-.04)]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:90px; right:130px; top:1385px; text-align:center; opacity:0; }}
    .ob {{ top:270px; }}
    .ut b {{ display:inline-block; padding:18px 40px 24px; border-radius:40px; border:6px solid #fff; box-shadow:0 14px 34px rgba(0,15,45,.42); font:400 74px/1.12 "Lilita One",sans-serif; color:#fff; }}
    .ut span {{ display:inline-block; }} .ut b {{ word-spacing:.06em; }} .ut span.hi {{ color:#ffe45c; }}
    .k {{ position:absolute; width:1080px; height:124px; display:flex; justify-content:center; opacity:0; }}
    .ki {{ display:flex; align-items:center; gap:18px; height:124px; box-sizing:border-box; padding:0 34px 0 16px; border-radius:34px; background:#fff; box-shadow:0 12px 30px rgba(0,15,45,.38); white-space:nowrap; font-weight:400; }}
    .ki i {{ width:88px; height:88px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-style:normal; font-size:56px; flex:none; }}
    .ki span {{ display:flex; flex-direction:column; gap:5px; text-align:left; font:800 46px/1.05 "Inter",sans-serif; color:#14161d; }} .ki small {{ font:600 24px/1 "Inter",sans-serif; color:#7d828e; }}
    .st {{ position:absolute; left:0; right:0; margin:0 auto; top:222px; width:fit-content; padding:8px 54px 26px; border-radius:44px; background:#e3122d; border:12px solid #fff; box-shadow:0 22px 60px rgba(60,0,10,.55); color:#fff; font:400 214px/1 "Lilita One",sans-serif; white-space:nowrap; opacity:0; }}
    .s2 {{ position:absolute; left:0; right:0; margin:0 auto; top:1408px; width:fit-content; text-align:center; font:400 92px/1.04 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:18px #14161d; paint-order:stroke fill; white-space:nowrap; opacity:0; }} .s2 b {{ font-weight:400; color:#ffe45c; font-size:122px; }}
    .ex {{ position:absolute; left:0; right:0; margin:0 auto; top:250px; width:fit-content; text-align:center; font:400 118px/1.0 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:20px #c3135f; paint-order:stroke fill; white-space:nowrap; opacity:0; }} .ex b {{ font-weight:400; color:#ffe45c; font-size:172px; }}
    .on {{ position:absolute; left:0; right:0; margin:0 auto; top:330px; width:fit-content; font:400 200px/1 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:26px #e3122d; paint-order:stroke fill; white-space:nowrap; opacity:0; }}
    .ms {{ position:absolute; left:0; right:0; margin:0 auto; top:370px; width:fit-content; padding:20px 54px 26px; border-radius:99px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font:400 92px/1 "Lilita One",sans-serif; white-space:nowrap; opacity:0; }}
    .sc {{ position:absolute; left:0; right:0; margin:0 auto; top:246px; width:fit-content; padding:16px 44px 22px; border-radius:99px; background:#fff; color:#d6146c; font:400 64px/1 "Lilita One",sans-serif; box-shadow:0 12px 30px rgba(0,20,50,.35); white-space:nowrap; opacity:0; }}
    .ti {{ position:absolute; left:0; right:0; margin:0 auto; top:256px; width:fit-content; padding:20px 50px 28px; border-radius:40px; background:#e0156e; border:7px solid #fff; color:#fff; font:400 88px/1 "Lilita One",sans-serif; box-shadow:0 14px 34px rgba(60,0,40,.4); white-space:nowrap; opacity:0; }}
    .ein {{ position:absolute; left:0; right:0; margin:0 auto; top:372px; width:700px; height:108px; box-sizing:border-box; border-radius:60px; background:#fff; box-shadow:0 14px 34px rgba(0,15,45,.4); display:flex; align-items:center; padding:0 14px 0 40px; font:800 54px/1 "Inter",sans-serif; color:#14161d; opacity:0; }} .ein span {{ opacity:0; }} .ein u {{ margin-left:auto; width:80px; height:80px; border-radius:50%; background:#fe2c55; color:#fff; text-decoration:none; display:flex; align-items:center; justify-content:center; font-size:46px; }}
    .mel {{ position:absolute; left:0; right:0; margin:0 auto; top:300px; width:fit-content; font:400 170px/1 "Lilita One",sans-serif; color:#ff4d6d; -webkit-text-stroke:26px #1f7a34; paint-order:stroke fill; white-space:nowrap; opacity:0; }} #s01-p11 {{ font-size:122px; }}
    .man {{ position:absolute; left:0; right:0; margin:0 auto; top:420px; width:fit-content; padding:18px 48px 26px; border-radius:99px; background:#ff8a1e; border:7px solid #fff; color:#fff; font:400 78px/1 "Lilita One",sans-serif; box-shadow:0 14px 34px rgba(80,30,0,.4); white-space:nowrap; opacity:0; }}
    .ph {{ position:absolute; left:470px; top:400px; width:500px; height:880px; border-radius:64px; background:#14161d; padding:20px; box-sizing:border-box; box-shadow:0 30px 70px rgba(0,15,45,.5); opacity:0; }} .ph div {{ position:relative; width:460px; height:840px; border-radius:46px; overflow:hidden; background:#fdf1dc; }} .ph u {{ display:block; height:84px; background:#fff; border-bottom:3px solid #d9dde4; text-decoration:none; text-align:center; font:800 40px/84px "Inter",sans-serif; color:#0a7f7c; }} .ph img {{ position:absolute; left:0; top:87px; width:474px; opacity:0; }}
    .hw {{ position:absolute; left:0; right:0; top:572px; text-align:center; font:700 32px/1 "Inter",sans-serif; color:#fff; -webkit-text-stroke:7px rgba(6,24,58,.8); paint-order:stroke fill; opacity:0; }}
    .bl,.rt {{ position:absolute; inset:0; background:#fff; opacity:0; }} .rt {{ background:none; box-shadow:inset 0 0 150px 60px rgba(255,20,40,.85); }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="rt" id="s01-rt"></div>
    {KH}
    <div class="st" id="s01-st">STOPP!</div><div class="s2" id="s01-s2">Hört auf zu<br><b>KOMMENTIEREN!</b></div>
    <div class="ex" id="s01-ex">Muschel-Tal<br><b>EXPLODIERT!</b></div>
    {''.join(f'<div class="{c}" id="s01-{i}">{s}</div>' for i,c,s,_,_ in PI)}
    <div class="ph" id="s01-ph"><div><u>muscheltal.de</u><img id="s01-g1" src="assets/bilder/spiel1.jpg"><img id="s01-g2" src="assets/bilder/spiel2.jpg"><img id="s01-g3" src="assets/bilder/spiel3.jpg"></div></div>
    <div class="ein" id="s01-ein">{''.join(f'<span id="s01-e{i}">{b}</span>' for i,b in enumerate('Hütte'))}<u>↑</u></div>
    <div class="on" id="s01-on">NEEEIN!</div>
    <div class="ti" id="s01-z1" style="top:236px;font-size:76px">Folgen + „Hütte“ schreiben</div><div class="ms" id="s01-z2" style="top:396px;font-size:112px">muscheltal.de</div><div class="hw" id="s01-hw">3D-Filmszenen – das Spiel selbst ist in 2D</div>
    {H}
    <div class="bl" id="s01-bl"></div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), J = {json.dumps(J)}, K = {json.dumps(KJ)}, $ = s => "#s01-" + s;
      K.forEach(([i, a, b, s, d, m]) => {{
        if (a === 0) tl.set($("k" + i), {{ opacity: 1, scale: s, rotation: d }}, 0);
        else tl.fromTo($("k" + i), {{ opacity: 0, scale: s * .3, rotation: d * 3 }}, {{ opacity: 1, scale: s, rotation: d, duration: .15, ease: "back.out(2.4)", immediateRender: false }}, a);
        if (m === "b") tl.set($("k" + i), {{ opacity: 0 }}, b);
        else {{ tl.to($("k" + i), {{ y: 420, scale: s * .35, duration: .17, ease: "power2.in" }}, b - .17); tl.set($("k" + i), {{ opacity: 0 }}, b); }}
      }});
      J.forEach(([k, w, e]) => {{ const t0 = Math.max(0, w[0][1] - .06); tl.fromTo($("u" + k), {{ opacity: 0, scale: .7, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: .18, ease: "back.out(1.9)", immediateRender: false }}, t0); tl.set($("u" + k), {{ opacity: 0 }}, e); w.forEach(([i, t]) => tl.fromTo($("u" + k + "w" + i), {{ scale: 1 }}, {{ scale: 1.04, duration: .09, yoyo: true, repeat: 1, immediateRender: false }}, Math.max(0, t - .02))); }});
      const pop = (id, t, d = .26) => tl.fromTo($(id), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: d, ease: "back.out(2)", immediateRender: false }}, Math.max(0, t));
      const weg = (id, t) => tl.to($(id), {{ opacity: 0, y: -40, duration: .12 }}, t);
      pop("ph", {C['ph']:.3f}); tl.set($("g1"), {{ opacity: 1 }}, {C['ph']:.3f}); [["g2", {C['ph']+.42:.3f}], ["g3", {C['ph']+.86:.3f}]].forEach(([g, t]) => tl.fromTo($(g), {{ opacity: 0, scale: .8 }}, {{ opacity: 1, scale: 1, duration: .16, immediateRender: false }}, t)); tl.set($("ph"), {{ opacity: 0 }}, {C['n6']-.01:.3f});
      // Hook
      tl.set($("st"), {{ opacity: 1, scale: 1.0, rotation: -4 }}, 0); tl.to($("st"), {{ scale: 1.10, rotation: 4, duration: .07, yoyo: true, repeat: 7, ease: "sine.inOut" }}, .04);
      tl.fromTo($("s2"), {{ opacity: 0, scale: 1.7 }}, {{ opacity: 1, scale: 1, duration: .16, ease: "power3.in", immediateRender: false }}, {hoert-.10:.3f}); tl.to($("s2"), {{ scale: 1.07, duration: .08, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {komm:.3f});
      tl.set([$("st"), $("s2")], {{ opacity: 0 }}, {C['n2']:.3f});
      tl.set($("rt"), {{ opacity: .9 }}, 0); tl.to($("rt"), {{ opacity: .15, duration: .19, yoyo: true, repeat: 11, ease: "sine.inOut" }}, .02); tl.set($("rt"), {{ opacity: 0 }}, {C['n2']:.3f});
      tl.fromTo($("rt"), {{ opacity: .1 }}, {{ opacity: .9, duration: .16, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }}, {NEIN-.03:.3f}); tl.set($("rt"), {{ opacity: 0 }}, {tz:.3f});
      {json.dumps([round(C['n2']+1.93,3),round(C['n4']+.97,3),round(C['n6']+2.30,3),round(C['n8']+4.2,3),round(SM,3)])}.forEach(t => tl.fromTo($("bl"), {{ opacity: .5 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, t));
      tl.fromTo($("ex"), {{ opacity: 0, scale: 2.4, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: .2, ease: "power3.in", immediateRender: false }}, {WO('L4','explodiert')-.06:.3f}); weg("ex", {WO('L4','1.200')-.26:.3f});
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,_,a,b in PI])}.forEach(([i, a, b]) => {{ pop(i, a); weg(i, b - .12); }});
      pop("ein", {sch-.02:.3f}); for (let i = 0; i < 5; i++) tl.set($("e" + i), {{ opacity: 1 }}, {sch+.10:.3f} + i * .09); weg("ein", {C['p2']-.05:.3f});
      tl.to($("p8"), {{ scale: 1.08, duration: .16, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {fj+.22:.3f});
      tl.fromTo($("on"), {{ opacity: 0, scale: 2 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: .14, ease: "power3.in", immediateRender: false }}, {NEIN-.04:.3f}); tl.to($("on"), {{ scale: 1.08, duration: .06, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {NEIN+.12:.3f}); tl.set($("on"), {{ opacity: 0 }}, {tz-.03:.3f});
      pop("z1", {tz:.3f}); pop("z2", {tz+.12:.3f}); tl.to($("z2"), {{ scale: 1.06, duration: .2, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {tz+.42:.3f}); tl.fromTo($("hw"), {{ opacity: 0 }}, {{ opacity: 1, duration: .15, immediateRender: false }}, {tz+.05:.3f});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,len(K),[' '.join(w['display'] for w in c) for c in G])
