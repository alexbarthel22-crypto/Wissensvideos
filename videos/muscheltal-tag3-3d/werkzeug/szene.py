#!/usr/bin/env python3
"""Texte über dem 3D-Film im Stil des „Insel gekauft“-Videos: Hook-Pillen, Stempel, bunte Untertitel-Pillen, Stellenliste, Aufruf. -> scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][0]
FA=['#e0247a','#0a7f7c','#7a3ff0','#1763c4'];HI={'haupt-insel','voll!','kokos-hütte!','50','drei','muscheltal.de','folgst','nacht','deinem','namen!','miolone','thron','basti','kokos-turm','luana','muschel-memory!','niemand!','euch!','sieben','trainer','bizeps-bucht!','pearl','golden','meerkauf','cococare','föhn','flut!','leitung','matcha','café!','kommentaren!','folg','kokos-hütte','eigenes','haus!'}
HI2={h.strip('!,.?') for h in HI}
G=[]
for l in T['lines']:
    c=[];n=0;W=[w for w in l['words'] if not(l['id']=='L1' and w['start']<1.2)]
    for i,w in enumerate(W):
        c.append(w);n+=len(w['display'])+1;r=sum(len(x['display'])+1 for x in W[i+1:]);s=w['display'][-1] in '.!?:–,'
        e_=w['display'][-1] in '.!?';nx=W[i+1]['display'] if i+1<len(W) else ''
        if (e_ and n>=6) or (s and n>=12 and r>=8) or (n>=22 and r>=6 and not(nx.isupper() and n+len(nx)<34) and not(nx[-1:] in '.!?:,' and n+len(nx)<36)):G.append((l['id'],c));c=[];n=0
    if c:G.append((l['id'],c))
H='';J=[]
for k,(lid,c) in enumerate(G):
    e=min(c[-1]['end']+.35,G[k+1][1][0]['start']-.06 if k+1<len(G) else DUR);H+=f'<div class="ut" id="s01-u{k}"><b style="background:{FA[k%4]}">'+' '.join(f'<span class="{"hi" if w["display"].lower().strip("„“,.!?") in HI2 else ""}" id="s01-u{k}w{i}">{w["display"].rstrip("–").strip()}</span>' for i,w in enumerate(c) if w['display'].strip('– '))+'</b></div>\n';J.append([k,[[i,round(w['start'],3)] for i,w in enumerate(c) if w['display'].strip('– ')],round(e,3)])
hz=[('ICH HABE',['ich','hab']),('EUCH EINE',['euch','eine']),('INSEL',['insel']),('GEKAUFT!',['gekauft'])];w1=LI['L1']['words'];t1=lambda q:[w['start'] for w in w1 if w['display'].lower().startswith(q)][0]
HK=''.join(f'<div class="hp" id="s01-h{i}">{s}</div>' for i,(s,_) in enumerate(hz));HT=[round(t1(q[0]),3) for _,q in hz];HE=round(t1('jeder')-.1 if any(w['display'].lower().startswith('jeder') for w in w1) else 1.6,3)
JO=[('💪','Bizeps-Bucht','2 Trainer',WO('L8','bizeps')),('🎰','Golden Pearl','Personal',WO('L8','pearl')-.2),('🛒','Meerkauf','Personal',WO('L8','meerkauf')),('🧴','CocoCare','Personal',WO('L8','cococare')),('💇','Föhn & Flut','Personal',WO('L8','föhn')),('🍵','Matcha Café','Leitung',WO('L8','matcha'))];JO[1]=('🦪',)+JO[1][1:]
JH=''.join(f'<div class="jz" id="s01-j{i}"><i>{a}</i><span>{b.replace("&","&amp;")}</span></div>' for i,(a,b,c,_) in enumerate(JO))
MS=[(WO('L3','muscheltal')-.08,C['p1']-.1,262),(WO('L5','muscheltal')-.08,C['c1']-.1,262)]
SC=[('s1','1. Folgen',C['p1']+.15,C['p2']-.05),('s2','2. Über Nacht wird gebaut',C['p2']+.1,C['p3']-.05),('s3','3. Einziehen &amp; spielen',C['p3']+.1,WO('L5','muscheltal')-.15)]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:90px; right:130px; top:1385px; text-align:center; opacity:0; }}
    .ut b {{ display:inline-block; padding:18px 40px 24px; border-radius:40px; border:6px solid #fff; box-shadow:0 14px 34px rgba(0,15,45,.42); font:400 70px/1.12 "Lilita One",sans-serif; color:#fff; }}
    .ut span {{ display:inline-block; }} .ut span.hi {{ color:#ffe45c; }}
    .hp {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; height:158px; box-sizing:border-box; display:flex; align-items:center; justify-content:center; padding:0 56px 8px; border-radius:48px; background:linear-gradient(180deg,#ff4f9e,#e0156e); border:8px solid #fff; box-shadow:0 16px 40px rgba(40,0,30,.45); font:400 124px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; opacity:0; }}
    .stp {{ position:absolute; left:0; right:0; margin:0 auto; top:1090px; width:fit-content; padding:20px 50px 28px; background:#fff; border:12px solid #e0156e; border-radius:26px; color:#e0156e; font:400 118px/1 "Lilita One",sans-serif; box-shadow:0 20px 50px rgba(40,0,30,.45); opacity:0; }}
    .ms {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:20px 54px 26px; border-radius:99px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font:400 84px/1 "Lilita One",sans-serif; white-space:nowrap; opacity:0; }}
    .sc {{ position:absolute; left:0; right:0; margin:0 auto; top:262px; width:fit-content; padding:16px 44px 22px; border-radius:99px; background:#fff; color:#d6146c; font:400 62px/1 "Lilita One",sans-serif; box-shadow:0 12px 30px rgba(0,20,50,.35); white-space:nowrap; opacity:0; }}
    .ti {{ position:absolute; left:0; right:0; margin:0 auto; top:262px; width:fit-content; padding:18px 48px 25px; border-radius:36px; background:#7a3ff0; border:6px solid #fff; color:#fff; font:400 74px/1 "Lilita One",sans-serif; box-shadow:0 14px 34px rgba(20,0,60,.4); white-space:nowrap; opacity:0; }}
    .jl {{ position:absolute; left:92px; right:132px; top:232px; display:grid; grid-template-columns:1fr 1fr; gap:10px 14px; }} .jz {{ height:68px; box-sizing:border-box; display:flex; align-items:center; gap:14px; padding:0 20px; border-radius:22px; background:rgba(255,255,255,.96); border:5px solid #e0156e; box-shadow:0 8px 20px rgba(0,20,50,.28); font:400 40px/1 "Lilita One",sans-serif; color:#0b2a55; white-space:nowrap; opacity:0; }} .jz i {{ font-style:normal; font-size:36px; }}
    .hw {{ position:absolute; left:0; right:0; top:560px; text-align:center; font:700 32px/1 "Inter",sans-serif; color:#fff; -webkit-text-stroke:6px rgba(6,24,58,.75); paint-order:stroke fill; opacity:0; }}
    .bl {{ position:absolute; inset:0; background:#fff; opacity:0; }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="bl" id="s01-bl"></div>
    {HK}<div class="stp" id="s01-stp">GEKAUFT!</div>
    <div class="ti" id="s01-t3">Erst TAG 3!</div>
    <div class="ti" id="s01-th">Neue Champions!</div>
    <div class="ti" id="s01-ws">Wer schlägt die beiden?</div>
    <div class="ti" id="s01-bw">Jetzt bewerben! 👇</div>
    {''.join(f'<div class="ms" id="s01-m{i}" style="top:{y}px">muscheltal.de</div>' for i,(_,_,y) in enumerate(MS))}
    {''.join(f'<div class="sc" id="s01-{i}">{s}</div>' for i,s,_,_ in SC)}
    <div class="jl" id="s01-jl">{JH}</div>
    <div class="sc" id="s01-z1" style="top:250px">Folgen &amp; Kokos-Hütte sichern</div><div class="ms" id="s01-zu" style="top:388px">muscheltal.de</div>
    <div class="hw" id="s01-hw">3D-Filmszenen – das Spiel selbst ist in 2D</div>
    {H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), J = {json.dumps(J)}, $ = s => "#s01-" + s;
      J.forEach(([k, w, e]) => {{ const t0 = Math.max(0, w[0][1] - .06); tl.fromTo($("u" + k), {{ opacity: 0, scale: .7, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: .22, ease: "back.out(1.9)", immediateRender: false }}, t0); tl.set($("u" + k), {{ opacity: 0 }}, e); w.forEach(([i, t]) => tl.fromTo($("u" + k + "w" + i), {{ scale: 1 }}, {{ scale: 1.13, duration: .10, yoyo: true, repeat: 1, immediateRender: false }}, Math.max(0, t - .02))); }});
      const pop = (id, t, d = .32) => tl.fromTo($(id), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: d, ease: "back.out(1.9)", immediateRender: false }}, Math.max(0, t));
      const weg = (id, t) => tl.to($(id), {{ opacity: 0, y: -40, duration: .16 }}, t);
      {json.dumps(HT)}.forEach((t, i) => {{ tl.set($("h" + i), {{ opacity: 1, top: 300 + i * 176 }}, 0); tl.fromTo($("h" + i), {{ scale: 1, color: "#fff" }}, {{ scale: 1.09, color: "#ffe45c", duration: .14, yoyo: true, repeat: 1, immediateRender: false }}, t); tl.to($("h" + i), {{ opacity: 0, scale: .8, duration: .16 }}, {HE+1.0:.3f}); }});
      tl.fromTo($("stp"), {{ opacity: 0, scale: 3, rotation: -22 }}, {{ opacity: 1, scale: 1, rotation: -9, duration: .24, ease: "power3.in", immediateRender: false }}, {HT[3]+.05:.3f}); tl.fromTo($("bl"), {{ opacity: .55 }}, {{ opacity: 0, duration: .4, immediateRender: false }}, {HT[3]+.29:.3f}); tl.to($("stp"), {{ opacity: 0, scale: .8, duration: .16 }}, {HE+1.0:.3f});
      pop("t3", {WO('L3','drei')-.1:.3f}); weg("t3", {WO('L3','muscheltal')-.2:.3f});
      {json.dumps([[f'm{i}',round(a,3),round(b,3)] for i,(a,b,_) in enumerate(MS)]+[[i,round(a,3),round(b,3)] for i,_,a,b in SC]+[['th',round(C['c2']+.05,3),round(C['c3']-.1,3)],['ws',round(C['c3']+.1,3),round(C['j1']-.1,3)],['bw',round(C['j4']+.1,3),round(C['z1']-.1,3)]])}.forEach(([i, a, b]) => {{ pop(i, a); weg(i, b); }});
      {json.dumps([round(x[3],3) for x in JO])}.forEach((t, i) => tl.fromTo($("j" + i), {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: .28, ease: "back.out(1.6)", immediateRender: false }}, t - .1)); tl.to($("jl"), {{ opacity: 0, duration: .15 }}, {C['j4']-.1:.3f});
      pop("z1", {WO('L10','folg')-.08:.3f}); pop("zu", {WO('L10','muscheltal')-.9:.3f}, .4); tl.fromTo($("zu"), {{ scale: 1 }}, {{ scale: 1.06, duration: .32, yoyo: true, repeat: 11, ease: "sine.inOut", immediateRender: false }}, {WO('L10','muscheltal')-.4:.3f}); tl.fromTo($("hw"), {{ opacity: 0 }}, {{ opacity: 1, duration: .3, immediateRender: false }}, {WO('L10','muscheltal')-.5:.3f});
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,HT,HE,[(' '.join(w['display'] for w in c)) for _,c in G])
