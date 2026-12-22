#!/usr/bin/env python3
"""Untertitel, Kommentar-Karten, Stempel, Aufruf-Schilder und Endkarte über dem 3D-Film: scenes/s01.html"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
WO=lambda l,w:[x['start'] for z in T['lines'] if z['id']==l for x in z['words'] if x['display'].lower().startswith(w)][0]
END={l['id']:l['end'] for l in T['lines']}
G=[]
for l in T['lines']:
    c=[];n=0
    W=l['words']
    for i,w in enumerate(W):
        c.append(w);n+=len(w['display'])+1;r=sum(len(x['display'])+1 for x in W[i+1:]);s=w['display'][-1] in '.!?:–'
        if (s and n>=14 and r>=8) or (n>=30 and r>=12):G.append((l['id'],c));c=[];n=0
    if c:G.append((l['id'],c))
H='';J=[]
for k,(lid,c) in enumerate(G):
    e=min(c[-1]['end']+.35,G[k+1][1][0]['start']-.06 if k+1<len(G) else DUR);H+=f'<div class="ut{" tief" if lid in("L7","L8") else ""}" id="s01-u{k}">'+' '.join(f'<span id="s01-u{k}w{i}">{w["display"]}</span>' for i,w in enumerate(c))+'</div>\n';J.append([k,[round(w['start'],3) for w in c],round(e,3)])
HK='<svg viewBox="0 0 24 24"><path d="M4 13l5 5L20 6" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
Z=dict(sam=[WO('L5','sam')-.05,WO('L6','bizeps'),C['b3']-.05],wilma=[WO('L7','wilma')-.05,WO('L7','job'),C['c2']-.03],bud=[WO('L8','buddies')-.02,WO('L8','job'),C['d1']-.03])
MT=[(WO('L10','muscheltal')-.08,C['d3']+3.6),(WO('L12','jeder')-.1,WO('L13','kommentiere')-.25)]   # dezentes Homepage-Schild
CF=(WO('L11','gib')-.1,WO('L11','berra') if 0 else C['e1']+4.85)
CTA=[('c1',WO('L13','kommentiere')),('c2',WO('L13','folg')),('c3',WO('L13','zieh'))]
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:110px; right:150px; top:1370px; text-align:center; font:400 78px/1.14 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:12px rgba(6,24,58,.85); paint-order:stroke fill; text-shadow:0 8px 24px rgba(0,15,45,.6); opacity:0; }}
    .ut.tief {{ top:1500px; font-size:66px; }}
    .ut span {{ display:inline-block; opacity:0; }}
    .ka {{ position:absolute; left:0; right:0; margin:0 auto; opacity:0; }} .ka img {{ display:block; width:100%; }}
    .nm {{ position:absolute; padding:12px 30px 14px; border-radius:99px; background:#fff; color:#0b2a55; font:800 38px/1 "Inter",sans-serif; box-shadow:0 8px 24px rgba(0,20,50,.35); white-space:nowrap; }}
    .st {{ position:absolute; display:flex; align-items:center; gap:14px; padding:14px 30px 16px; border-radius:22px; background:#17b45f; border:6px solid #fff; color:#fff; font:400 52px/1 "Lilita One",sans-serif; box-shadow:0 12px 30px rgba(0,30,20,.45); white-space:nowrap; opacity:0; }} .st svg {{ width:48px; height:48px; }}
    #s01-sam {{ top:285px; width:800px; }} #s01-sam .im {{ background:#1e1e1e; border-radius:44px; padding:16px 24px; box-shadow:0 18px 44px rgba(0,15,45,.45); }} #s01-sam .nm {{ left:34px; bottom:-58px; }} #s01-sam .st {{ right:-10px; bottom:-74px; }}
    #s01-wilma {{ top:1130px; width:830px; }} #s01-wilma img,#s01-bud img {{ filter:drop-shadow(0 14px 26px rgba(0,15,45,.5)); }} #s01-wilma .nm {{ left:90px; bottom:-62px; }} #s01-wilma .st {{ right:-20px; top:-58px; }}
    #s01-bud {{ top:1110px; width:780px; }} #s01-bud .nm {{ left:225px; top:42px; }} #s01-bud .st {{ right:-30px; top:-58px; }}
    .pl {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; display:flex; align-items:center; justify-content:center; border-radius:999px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 18px 40px rgba(0,20,50,.4); font:400 92px/1 "Lilita One",sans-serif; color:#4a2300; white-space:nowrap; padding:20px 58px 26px; opacity:0; }}
    .kl {{ position:absolute; left:0; right:0; text-align:center; font:400 58px/1 "Lilita One",sans-serif; color:#fff; -webkit-text-stroke:10px rgba(6,24,58,.85); paint-order:stroke fill; opacity:0; }}
    .ct {{ position:absolute; left:0; right:0; margin:0 auto; width:720px; height:98px; box-sizing:border-box; display:flex; align-items:center; gap:26px; padding:0 40px 0 14px; border-radius:99px; background:#fff; box-shadow:0 12px 30px rgba(0,20,50,.35); font:400 56px/1 "Lilita One",sans-serif; color:#0b2a55; opacity:0; }} .ct i {{ flex:none; width:72px; height:72px; border-radius:50%; background:#ff4f86; color:#fff; display:flex; align-items:center; justify-content:center; font-style:normal; font-size:46px; }}
    .cf {{ position:absolute; left:0; right:0; margin:0 auto; top:262px; width:640px; border-radius:28px; overflow:hidden; box-shadow:0 18px 40px rgba(0,10,40,.5); opacity:0; }} .cf img {{ display:block; width:100%; }} .cf .rl {{ position:absolute; border:7px solid #ffc23a; border-radius:22px; left:3.2%; width:65.5%; top:35%; bottom:14%; opacity:0; }}
    .ms {{ position:absolute; left:0; right:0; margin:0 auto; top:262px; width:fit-content; padding:15px 40px 19px; border-radius:99px; background:rgba(255,255,255,.95); color:#d6246e; font:400 56px/1 "Lilita One",sans-serif; box-shadow:0 10px 26px rgba(0,20,50,.32); opacity:0; }}
    .hw {{ position:absolute; left:0; right:0; top:402px; text-align:center; font:700 32px/1 "Inter",sans-serif; color:#fff; -webkit-text-stroke:6px rgba(6,24,58,.75); paint-order:stroke fill; opacity:0; }}
    .wb {{ position:absolute; inset:0; background:#fff3d8; opacity:0; }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="wb" id="s01-wb"></div>
    <div class="kl" id="s01-k0" style="top:240px;opacity:1;font-size:70px">Hier rasten alle aus!</div>
    <div class="pl" id="s01-h0" style="top:336px;opacity:1">muscheltal.de</div>
    <div class="ms" id="s01-m0">muscheltal.de</div><div class="ms" id="s01-m1">muscheltal.de</div>
    <div class="cf" id="s01-cf"><img src="assets/img/code_feld.png"><div class="rl" id="s01-rl"></div></div>
    <div class="ka" id="s01-sam"><div class="im"><img src="assets/img/k_sam.png"></div><div class="nm">@sam5961059</div><div class="st" id="s01-samst">{HK}Erfüllt!</div></div>
    <div class="ka" id="s01-wilma"><img src="assets/img/k_wilma.png"><div class="nm">@wilma.bchmn</div><div class="st" id="s01-wilmast">{HK}Job bekommen!</div></div>
    <div class="ka" id="s01-bud"><img src="assets/img/k_buddies.png"><div class="nm">@buddiesmum91</div><div class="st" id="s01-budst">{HK}Job bekommen!</div></div>
    <div class="ct" id="s01-c1" style="top:230px"><i>1</i>Kommentiere „Hütte“</div>
    <div class="ct" id="s01-c2" style="top:346px"><i>2</i>Folg mir</div>
    <div class="ct" id="s01-c3" style="top:462px"><i>3</i>Zieh heute noch ein!</div>
    <div class="pl" id="s01-zu" style="top:250px">muscheltal.de</div>
    <div class="hw" id="s01-hw">3D-Filmszenen – das Spiel selbst ist in 2D</div>
    {H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), J = {json.dumps(J)}, Z = {json.dumps({k:[round(x,3) for x in v] for k,v in Z.items()})}, K = {json.dumps([[a,round(b,3)] for a,b in CTA])}, G2 = {C['g2']:.3f}, $ = s => "#s01-" + s;
      J.forEach(([k, w, e]) => {{ tl.set($("u" + k), {{ opacity: 1 }}, Math.max(0, w[0] - .05)); tl.set($("u" + k), {{ opacity: 0 }}, e); w.forEach((t, i) => tl.fromTo($("u" + k + "w" + i), {{ opacity: 0, y: 26, scale: .8 }}, {{ opacity: 1, y: 0, scale: 1, duration: .2, ease: "back.out(2)", immediateRender: false }}, Math.max(0, t - .05))); }});
      const pop = (id, t, d = .35) => tl.fromTo($(id), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: d, ease: "back.out(1.9)", immediateRender: false }}, t);
      tl.fromTo($("h0"), {{ scale: 1 }}, {{ scale: 1.06, duration: .22, yoyo: true, repeat: 39, ease: "sine.inOut", immediateRender: false }}, .1);
      tl.to([$("h0"), $("k0")], {{ opacity: 0, y: -60, duration: .25 }}, {C["a1"]-.1:.3f});
      Object.entries(Z).forEach(([k, [a, b, c]]) => {{ pop(k, a); tl.fromTo($(k + "st"), {{ opacity: 0, scale: 2.4, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: .28, ease: "power3.in", immediateRender: false }}, b - .2); tl.set($(k), {{ opacity: 0 }}, c); }});
      {json.dumps([[round(a,3),round(b,3)] for a,b in MT])}.forEach(([a, b], i) => {{ pop("m" + i, a, .3); tl.to($("m" + i), {{ opacity: 0, y: -40, duration: .2 }}, b); }});
      tl.fromTo($("cf"), {{ opacity: 0, y: -50, scale: .9 }}, {{ opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.6)", immediateRender: false }}, {CF[0]:.3f}); tl.fromTo($("rl"), {{ opacity: 0 }}, {{ opacity: 1, duration: .22, yoyo: true, repeat: 7, immediateRender: false }}, {CF[0]+.5:.3f}); tl.to($("cf"), {{ opacity: 0, y: -50, duration: .2 }}, {CF[1]:.3f});
      K.forEach(([k, t]) => pop(k, t - .08, .3)); tl.to([$("c1"), $("c2"), $("c3")], {{ opacity: 0, duration: .15 }}, G2 - .15);
      tl.fromTo($("wb"), {{ opacity: .5 }}, {{ opacity: 0, duration: .5, immediateRender: false }}, {C['b2']:.3f});
      pop("zu", G2 + .5, .4); tl.fromTo($("zu"), {{ scale: 1 }}, {{ scale: 1.05, duration: .35, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }}, G2 + 1); tl.fromTo($("hw"), {{ opacity: 0 }}, {{ opacity: 1, duration: .3, immediateRender: false }}, G2 + .8);
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,[(' '.join(w['display'] for w in c)) for _,c in G])
