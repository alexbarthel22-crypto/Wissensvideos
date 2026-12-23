#!/usr/bin/env python3
"""Kommentar-Flut + Texte über dem 3D-Film „STOPP“. Jeder Kommentar ploppt auf, stürzt nach unten und wird zur Hütte.
-> scenes/s01.html, werkzeug/karten.json (Zeitpunkte für die Plings in ton.py). Kommentare ohne Nutzernamen: Beispiele, keine echten Zitate."""
import json,random
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings_roh.json').read_text());C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
DUR=q/24;LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
R=random.Random(4);TX=['HAUS!!','Haus','haus 😭','Haus Haus Haus','HAAAUS','Ich auch! Haus!!','haus bitte 🥺','Haus!! 🏠','HAUS HAUS HAUS','Noch ein Haus 😂','Mein Haus?? 👀','haus haus','Haus, schnell!!','HAUUUS 🔥','ich will ein Haus 🙋','haus jetzt 😤']
AV=[('🐼','#ffd6e5'),('🦊','#ffe2c4'),('🐸','#d8f7cf'),('🦄','#ead9ff'),('🐱','#fff0b8'),('🐶','#d4ecff'),('🐨','#e3e7ee'),('🐙','#ffd2d2'),('🐵','#f3dfc8'),('🐯','#ffe6b0')]
K=[]   # (rein, raus, x-Mitte, y-Mitte, Größe, Drehung, Text, Modus)  Modus: 'b' bleibt bis raus, 'f' stürzt nach unten
def k(t,r,x,y,s,d,tx,m='f'):r=max(r,t+.36);K.append((round(t,3),round(r,3),x,y,s,d,tx,m))
for i,(t,x,y,s) in enumerate([(0,290,560,.95),(0,810,640,.95),(.25,540,480,1.),(.55,230,740,.85),(.8,860,800,.85),(1.1,200,900,.8),(1.45,885,960,.8),(1.8,320,520,.95),(2.05,770,540,1.),(2.3,210,1060,.8),(2.5,540,600,1.05),(2.7,880,1110,.8),(2.85,300,660,1.),(3.0,790,720,1.),(3.15,540,470,1.15),(3.3,240,820,.95),(3.42,850,880,.95),(3.55,480,700,1.1),(3.68,640,560,1.1),(3.8,330,590,1.1),(3.92,760,650,1.1)]):k(t,C['h2'],x,y,s,R.uniform(-7,7),TX[i%16],'b')
for i in range(26):t=C['h2']+.02+i*.155;k(t,t+.62,[230,800,520,330,850,600,250,760][i%8]+R.uniform(-30,30),[560,640,760,860,540,960,700,900][i%8]+R.uniform(-30,30),R.uniform(.72,.95),R.uniform(-8,8),TX[(i*5+2)%16])
TK=C['h4']+3.79;TF=C['h4']+5.87;k(14.98,TK,740,560,1.35,3,'haus 😇')
for i in range(16):k(TF-.30+i*.055,DUR-.0 if i in(1,2) and 0 else TF+.95+i*.02,[270,800,540,250,830,560,300,790][i%8],[430,480,560,640,700,780,860,930][i%8]+(i//8)*50,1.,R.uniform(-8,8),TX[(i*7+4)%16])
(P/'werkzeug/karten.json').write_text(json.dumps([[t,.8 if m=='b' else .6] for t,_,_,_,_,_,_,m in K if t>0]))
def karte(i,q):
    t,r,x,y,s,d,tx,m=q;e,f=AV[(i*7+3)%10];return f'<div class="k" id="s01-k{i}" style="left:{x-540:.0f}px;top:{y-62:.0f}px"><b class="ki"><i style="background:{f}">{e}</i><span><small>Neuer Kommentar</small>{tx}</span></b></div>'
KH='\n'.join(karte(i,q) for i,q in enumerate(K));KJ=[[i,q[0],q[1],q[4],round(q[5],1),q[7]] for i,q in enumerate(K)]
# Untertitel
FA=['#e0247a','#0a7f7c','#7a3ff0','#1763c4'];HI={'haus','live','alle','kracht','sofort','livestream','rechts','profilbild','gar','keinen','hilfe'};G=[];rein=lambda s:s.lower().strip('„“,.!?…')
for l in T['lines']:
    if l['id'] in('L6',):continue
    c=[];n=0;W=[w for w in l['words'] if w['display'].strip('–… ')]
    for i,w in enumerate(W):
        c.append(w);n+=len(w['display'])+1;r=sum(len(x['display'])+1 for x in W[i+1:]);nx=W[i+1]['display'] if i+1<len(W) else '';e_=w['display'][-1] in '.!?'
        if (e_ and n>=4) or (w['display'][-1]==',' and n>=9 and r>=8) or (n>=20 and r>=6 and not(nx[-1:] in '.!?:,' and n+len(nx)<34)):G.append(c);c=[];n=0
    if c:G.append(c)
H='';J=[]
for i,c in enumerate(G):
    nx=G[i+1][0]['start']-.05 if i+1<len(G) else DUR;e=min(c[-1]['end']+.30,nx);H+=f'<div class="ut{' ob' if C['h2']-.05<=c[0]['start']<C['h3']-.1 else ''}" id="s01-u{i}"><b style="background:{FA[i%4]}">'+' '.join(f'<span class="{"hi" if rein(w["display"]) in HI else ""}" id="s01-u{i}w{j}">{w["display"]}</span>' for j,w in enumerate(c))+'</b></div>\n';J.append([i,[[j,round(w['start'],3)] for j,w in enumerate(c)],round(e,3)])
NEIN=LI['L6']['start'];PB=WO('L3','rechts');tz=NEIN+.80
PI=[('p1','ti','Komm in den LIVE!',WO('L3','komm')-.04,PB-.10),('p2','ti','Rechts aufs Profilbild!',PB-.06,C['h4']-.04),('p3','no','NICHT „HAUS“ SCHREIBEN!',WO('L4','gar')-.08,14.93)]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:90px; right:130px; top:1385px; text-align:center; opacity:0; }}
    .ob {{ top:345px; }}
    .ut b {{ display:inline-block; padding:18px 40px 24px; border-radius:40px; border:6px solid #fff; box-shadow:0 14px 34px rgba(0,15,45,.42); font:400 74px/1.12 "Lilita One",sans-serif; color:#fff; }}
    .ut span {{ display:inline-block; }} .ut b {{ word-spacing:.06em; }} .ut span.hi {{ color:#ffe45c; }}
    .k {{ position:absolute; width:1080px; height:124px; display:flex; justify-content:center; opacity:0; }}
    .ki {{ display:flex; align-items:center; gap:18px; height:124px; box-sizing:border-box; padding:0 34px 0 16px; border-radius:34px; background:#fff; box-shadow:0 12px 30px rgba(0,15,45,.38); white-space:nowrap; font-weight:400; }}
    .ki i {{ width:88px; height:88px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-style:normal; font-size:56px; flex:none; }}
    .ki span {{ display:flex; flex-direction:column; gap:5px; text-align:left; font:800 46px/1.05 "Inter",sans-serif; color:#14161d; }} .ki small {{ font:600 24px/1 "Inter",sans-serif; color:#7d828e; }}
    .st {{ position:absolute; left:0; right:0; margin:0 auto; top:335px; width:fit-content; padding:8px 54px 26px; border-radius:44px; background:#e3122d; border:12px solid #fff; box-shadow:0 22px 60px rgba(60,0,10,.55); color:#fff; font:400 214px/1 "Lilita One",sans-serif; white-space:nowrap; opacity:0; }}
    .s2 {{ position:absolute; left:0; right:0; margin:0 auto; top:1408px; width:fit-content; text-align:center; font:400 92px/1.04 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:18px #14161d; paint-order:stroke fill; white-space:nowrap; opacity:0; }} .s2 b {{ font-weight:400; color:#ffe45c; font-size:122px; }}
    .ex {{ position:absolute; left:0; right:0; margin:0 auto; top:250px; width:fit-content; text-align:center; font:400 118px/1.0 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:20px #c3135f; paint-order:stroke fill; white-space:nowrap; opacity:0; }} .ex b {{ font-weight:400; color:#ffe45c; font-size:172px; }}
    .on {{ position:absolute; left:0; right:0; margin:0 auto; top:330px; width:fit-content; font:400 200px/1 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:26px #e3122d; paint-order:stroke fill; white-space:nowrap; opacity:0; }}
    .ms {{ position:absolute; left:0; right:0; margin:0 auto; top:370px; width:fit-content; padding:20px 54px 26px; border-radius:99px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font:400 92px/1 "Lilita One",sans-serif; white-space:nowrap; opacity:0; }}
    .sc {{ position:absolute; left:0; right:0; margin:0 auto; top:246px; width:fit-content; padding:16px 44px 22px; border-radius:99px; background:#fff; color:#d6146c; font:400 64px/1 "Lilita One",sans-serif; box-shadow:0 12px 30px rgba(0,20,50,.35); white-space:nowrap; opacity:0; }}
    .ti {{ position:absolute; left:0; right:0; margin:0 auto; top:335px; width:fit-content; padding:20px 50px 28px; border-radius:40px; background:#e0156e; border:7px solid #fff; color:#fff; font:400 88px/1 "Lilita One",sans-serif; box-shadow:0 14px 34px rgba(60,0,40,.4); white-space:nowrap; opacity:0; }}
    .ein {{ position:absolute; left:0; right:0; margin:0 auto; top:372px; width:700px; height:108px; box-sizing:border-box; border-radius:60px; background:#fff; box-shadow:0 14px 34px rgba(0,15,45,.4); display:flex; align-items:center; padding:0 14px 0 40px; font:800 54px/1 "Inter",sans-serif; color:#14161d; opacity:0; }} .ein span {{ opacity:0; }} .ein u {{ margin-left:auto; width:80px; height:80px; border-radius:50%; background:#fe2c55; color:#fff; text-decoration:none; display:flex; align-items:center; justify-content:center; font-size:46px; }}
    .mel {{ position:absolute; left:0; right:0; margin:0 auto; top:300px; width:fit-content; font:400 170px/1 "Lilita One",sans-serif; color:#ff4d6d; -webkit-text-stroke:26px #1f7a34; paint-order:stroke fill; white-space:nowrap; opacity:0; }} #s01-p11 {{ font-size:122px; }}
    .man {{ position:absolute; left:0; right:0; margin:0 auto; top:420px; width:fit-content; padding:18px 48px 26px; border-radius:99px; background:#ff8a1e; border:7px solid #fff; color:#fff; font:400 78px/1 "Lilita One",sans-serif; box-shadow:0 14px 34px rgba(80,30,0,.4); white-space:nowrap; opacity:0; }}
    .ph {{ position:absolute; left:470px; top:400px; width:500px; height:880px; border-radius:64px; background:#14161d; padding:20px; box-sizing:border-box; box-shadow:0 30px 70px rgba(0,15,45,.5); opacity:0; }} .ph div {{ position:relative; width:460px; height:840px; border-radius:46px; overflow:hidden; background:#fdf1dc; }} .ph u {{ display:block; height:84px; background:#fff; border-bottom:3px solid #d9dde4; text-decoration:none; text-align:center; font:800 40px/84px "Inter",sans-serif; color:#0a7f7c; }} .ph img {{ position:absolute; left:0; top:87px; width:474px; opacity:0; }}
    .lv {{ position:absolute; left:64px; top:236px; display:flex; align-items:center; gap:16px; height:76px; padding:0 30px 0 24px; border-radius:20px; background:#fe2c55; color:#fff; font:900 46px/1 "Inter",sans-serif; box-shadow:0 10px 26px rgba(60,0,20,.4); }} .lv i {{ width:24px; height:24px; border-radius:50%; background:#fff; }}
    .no {{ position:absolute; left:0; right:0; margin:0 auto; top:345px; width:fit-content; padding:20px 44px 28px; border-radius:36px; background:#fff; border:12px solid #e3122d; color:#e3122d; font:400 74px/1 "Lilita One",sans-serif; box-shadow:0 16px 40px rgba(60,0,10,.45); white-space:nowrap; opacity:0; }}
    .pf {{ position:absolute; left:745px; top:880px; width:240px; height:190px; opacity:0; }}
    .hw {{ position:absolute; left:0; right:0; top:572px; text-align:center; font:700 32px/1 "Inter",sans-serif; color:#fff; -webkit-text-stroke:7px rgba(6,24,58,.8); paint-order:stroke fill; opacity:0; }}
    .bl,.rt {{ position:absolute; inset:0; background:#fff; opacity:0; }} .rt {{ background:none; box-shadow:inset 0 0 150px 60px rgba(255,20,40,.85); }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="rt" id="s01-rt"></div>
    {KH}
    <div class="lv" id="s01-lv"><i id="s01-lp"></i>LIVE</div>
    <div class="st" id="s01-st">HILFE!</div>
    {''.join(f'<div class="{c}" id="s01-{i}">{s}</div>' for i,c,s,_,_ in PI)}
    <svg class="pf" id="s01-pf" viewBox="0 0 240 190"><path d="M14 66H128V18L228 95L128 172V124H14Z" fill="#ffd23f" stroke="#fff" stroke-width="14" stroke-linejoin="round"/></svg>
    <div class="on" id="s01-on">NEEEIN!</div>
    <div class="ti" id="s01-z1" style="top:330px;font-size:84px">Komm in den LIVE! 🔴</div><div class="ms" id="s01-z2" style="top:480px;font-size:84px">Tipp aufs Profilbild 👉</div>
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
      tl.fromTo($("lp"), {{ opacity: 1 }}, {{ opacity: .25, duration: .42, yoyo: true, repeat: {int(DUR/.42)}, ease: "sine.inOut" }}, 0);
      tl.set($("st"), {{ opacity: 1, rotation: -4 }}, 0); tl.to($("st"), {{ scale: 1.10, rotation: 4, duration: .07, yoyo: true, repeat: 7, ease: "sine.inOut" }}, .04); weg("st", 1.02);
      tl.set($("rt"), {{ opacity: .9 }}, 0); tl.to($("rt"), {{ opacity: .15, duration: .19, yoyo: true, repeat: 21, ease: "sine.inOut" }}, .02); tl.set($("rt"), {{ opacity: 0 }}, {C['h2']:.3f});
      tl.fromTo($("rt"), {{ opacity: .1 }}, {{ opacity: .9, duration: .16, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }}, {NEIN-.03:.3f});
      {json.dumps([round(C['h2'],3),round(TK,3),round(TF,3)])}.forEach(t => tl.fromTo($("bl"), {{ opacity: .45 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, t));
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,_,a,b in PI])}.forEach(([i, a, b]) => {{ pop(i, a); weg(i, b - .12); }});
      tl.to($("p3"), {{ scale: 1.06, duration: .12, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {WO('L4','gar')+.25:.3f});
      pop("pf", {PB-.04:.3f}); tl.to($("pf"), {{ x: 42, duration: .16, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {PB+.22:.3f}); tl.set($("pf"), {{ opacity: 0 }}, {C['h4']-.02:.3f});
      tl.fromTo($("on"), {{ opacity: 0, scale: 2 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: .14, ease: "power3.in", immediateRender: false }}, {NEIN-.04:.3f}); tl.to($("on"), {{ scale: 1.08, duration: .06, yoyo: true, repeat: 9, ease: "sine.inOut" }}, {NEIN+.12:.3f}); tl.set($("on"), {{ opacity: 0 }}, {tz-.03:.3f});
      pop("z1", {tz:.3f}); pop("z2", {tz+.10:.3f}); tl.to($("z2"), {{ scale: 1.05, duration: .18, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {tz+.36:.3f}); tl.set($("pf"), {{ x: 0, scale: 1 }}, {tz:.3f}); tl.set($("pf"), {{ opacity: 1 }}, {tz+.1:.3f}); tl.to($("pf"), {{ x: 42, duration: .16, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {tz+.12:.3f});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,len(K),[' '.join(w['display'] for w in c) for c in G])
