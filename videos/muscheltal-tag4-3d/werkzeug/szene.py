#!/usr/bin/env python3
"""Texte über dem Tag-4-Film: Kommentarflut in der eingefrorenen Zeit, echte Kommentare + Name extra, Stempel, Code-Schritte, Untertitel. -> scenes/s01.html"""
import json,random
from pathlib import Path
P=Path(__file__).resolve().parent.parent;T=json.loads((P/'assets/voice/timings.json').read_text());DUR=T['duration'];C={};q=0
for a,_,n in json.loads((P/'werkzeug/schnitt.json').read_text())['reihe']:C[a]=q/24;q+=n
LI={l['id']:l for l in T['lines']};WO=lambda l,w,k=0:[x['start'] for x in LI[l]['words'] if w in x['display'].lower()][k]
FA=['#e0247a','#0a7f7c','#7a3ff0','#1763c4'];HI2='döner lauf zack echt job kostenlos geheimer heute erfolg weg riesen-pizza muscheltal.de vier heiligabend wünsche matcha café zack leitung bizeps-bucht team föhn flut winter-herz schlittschuh karussell rodeln ihr geschenk dich weihnacht26 muschel-taler unten überraschung du jetzt wunsch erfüllt folgt weihnachten das'.split()
esc=lambda s:s.replace('&','&amp;')
G=[]
for l in T['lines']:
    c=[];n=0;W=l['words']
    for i,w in enumerate(W):
        c.append(w);n+=len(w['display'])+1;r=sum(len(x['display'])+1 for x in W[i+1:]);z=w['display'][-1]
        if (z in '.!?' and n>=6) or (z in ':–,' and n>=12 and r>=8) or (n>=22 and r>=7):G.append(c);c=[];n=0
    if c:G.append(c)
H='';J=[]
for k,c in enumerate(G):
    e=min(c[-1]['end']+.35,G[k+1][0]['start']-.06 if k+1<len(G) else DUR);H+=f'<div class="ut" id="s01-u{k}"><b style="background:{FA[k%4]}">'+' '.join(f'<span class="{"hi" if w["display"].lower().strip("„“‚‘,.!?…") in HI2 else ""}" id="s01-u{k}w{i}">{esc(w["display"])}</span>' for i,w in enumerate(c))+'</b></div>\n';J.append([k,[[i,round(w['start'],3)] for i,w in enumerate(c)],round(e,3)])
# Kommentarflut (Beispiel-Wünsche, ohne Namen)
WU=['Pizza aufs Dach 🍕','Ich will einen Pool! 🏊','Rosa Hütte bitte 💗','Kann ich ein Pony haben? 🐴','Ein Rutsche ins Meer','Bitte ein Eiscafé 🍦','Hütte neben meiner Freundin','Darf ich im Hotel arbeiten?','Ein Riesenrad! 🎡','Mehr Katzen 🐱','Einhorn im Garten 🦄','Ich will Bürgermeister werden','Baut ein Kino! 🍿','Hund bitte 🐶','Disco am Strand 🪩','Achterbahn!!! 🎢','Ein Schloss 🏰','Kann mein Haus blau sein?','Leuchtturm bitte','Ich will Taucher sein 🤿','Sushi-Laden 🍣','Ein Baumhaus 🌴','Bitte bitte ein Papagei 🦜','Trampolin!','Mehr Schnee ❄️','Karaoke-Bar 🎤','Skatepark 🛹','Ich brauch ein Boot ⛵','Fußballplatz ⚽','Burger aufs Dach 🍔','Ich will auch!!','Wasserfall 💦','Hängematte pls','Pinguin als Haustier 🐧','Neue Insel!','Bäckerei 🥐','Ein Vulkan 🌋','Darf ich Rettungsschwimmer sein?','Glitzer-Hütte ✨','Donut-Pool 🍩']
WU[4]='Eine Rutsche ins Meer';R=random.Random(12);N=230;F='';FT_=[]
for i in range(N):
    u=i/N;t=C['b0']+1.62+2.7*u**.62;s=R.uniform(.62,1.25)*(1.25-.35*u);x=R.uniform(-130,760);y=(i*0.618%1)*1840+20
    if i<14:x=R.uniform(40,420);y=[330,980,560,1180,240,760,1090,430,880,650,1240,300,1010,520][i];s=1.05
    F+=f'<div class="fl" id="s01-f{i}" style="left:{x:.0f}px;top:{y:.0f}px;transform:rotate({R.uniform(-7,7):.1f}deg)"><i style="background:{R.choice(["#ff5a8a","#4db4ff","#ffb52e","#7ad04f","#a46bff","#2fc7b0"])}"></i><span>{WU[i%40] if i<40 else R.choice(WU)}</span></div>';FT_.append([round(t,3),round(s,2),R.randint(-160,160),R.randint(60,240)])
def kom(id_,b,h,name,top):return f'<div class="kk" id="s01-{id_}" style="top:{top}px;width:{b}px;height:{h}px"><img src="assets/kom{id_[1]}.png"></div><div class="kn" id="s01-{id_}n" style="top:{top+h+18}px">{name}</div>'
# echte Kommentare als Originalbild (ohne Nutzernamen, Nachname unkenntlich), Name extra darunter
KO=[('k0',870,168,'@georg.traden1',WO('L2','georg')-.08,WO('L2','schau')-.12,236),('k1',780,380,'@nxemi.blk',C['b1']+.12,C['b2']-.06,236),('k2',870,232,'@_bxsti7',C['b2']+.1,C['b3']-.06,236),('k3',870,300,'@buddiesmum91',C['b3']+.1,C['j1']-.08,236)]
ST=[('s1','LEITUNG!',WO('L6','leitung'),C['b2']-.06,1130),('s2','NEU IM TEAM!',WO('L7','neu'),C['b3']-.06,1130),('s3','LEITUNG!',WO('L8','salon'),C['j1']-.08,1130)]
PI=[('p0','ti','WER hat sich DAS gewünscht?!',-1,WO('L2','georg')-.12,262),('p3','ms','muscheltal.de',WO('L2','schau')-.05,C['b0']-.08,262),('p4','ti','🎄 Es ist Heiligabend!',WO('L5','heiligabend')-.15,C['b1']-.08,262),('j9','ms','muscheltal.de',C['j1']+.1,C['w0']-.08,236),
 ('p5','ti','❄️ Winter-Herz',WO('L9','winter')-.1,C['f1']-.08,262),('fz','sc','⛴️ Die Fahrt ist kostenlos!',C['f1']+.05,C['w1']-.08,262),('w1','sc','⛸️ Schlittschuh laufen',C['w1']+.02,C['w2']-.05,262),('w2','sc','🎠 Karussell fahren',C['w2']+.02,C['w3']-.05,262),('w3','sc','🛷 Rodeln',C['w3']+.02,C['w4']-.04,262),('w4','ms','muscheltal.de',C['w4']+.1,C['s1']-.08,262),('s9','ti','🤫 Geheimer Erfolg',C['s1']+.12,C['k1']-.08,262),
 ('h9','ms','muscheltal.de',C['k1']+.12,C['g1']-.08,244),('g0','sc','🎁 Geheimcode aus dem Video',WO('L10','geheimcode')-.1,C['c1']-.05,262),('c0','ms','muscheltal.de',C['c1']+.02,C['e1']-.08,244),('e0','ti','💬 Was wünschst DU dir?',C['e1']+.1,C['e2']-.08,262),
 ('e8','ti','WER hat sich DAS gewünscht?!',C['e4']+.05,DUR+1,262),('e9','sc','💬 „Eine RIESEN-Pizza bitte!“ 🍕',WO('L14','riesen')-.12,DUR+1,420)]
A=C['c1'];t1,t2,t3,t4=WO('L11','muschel-taler')-.55,WO('L11','unten')-.45,WO('L11','code')-.12,WO('L11','überraschung')-.05
EF,EZ,ES,EM=WO('L13','folgt'),WO('L13','zieh'),WO('L13','spiel'),WO('L13','muscheltal')
html=f'''<template>
  <style>
    /*__COMMON_CSS__*/
    @font-face {{ font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }}
    .ut {{ position:absolute; left:90px; right:130px; top:1385px; text-align:center; opacity:0; }}
    .ut b {{ display:inline-block; padding:18px 40px 24px; border-radius:40px; border:6px solid #fff; box-shadow:0 14px 34px rgba(0,15,45,.42); font:400 70px/1.12 "Lilita One",sans-serif; color:#fff; }}
    .ut span {{ display:inline-block; margin:0 .03em; }} .ut span.hi {{ color:#ffe45c; }}
    .stp,.ms,.sc,.ti,.kn {{ position:absolute; left:0; right:0; margin:0 auto; width:fit-content; box-sizing:border-box; display:flex; align-items:center; justify-content:center; white-space:nowrap; font-family:"Lilita One",sans-serif; line-height:1; opacity:0; }}
    .stp {{ height:176px; padding:0 52px 8px; background:#fff; border:12px solid #e0156e; border-radius:28px; color:#e0156e; font-size:112px; box-shadow:0 20px 50px rgba(40,0,30,.45); }}
    .ms {{ height:138px; padding:0 58px 6px; border-radius:99px; background:linear-gradient(180deg,#ffe27a,#ffb52e); box-shadow:0 0 0 7px #fff,0 16px 36px rgba(0,20,50,.38); color:#4a2300; font-size:86px; }}
    .sc {{ height:112px; padding:0 46px 5px; border-radius:99px; background:#fff; color:#d6146c; font-size:58px; box-shadow:0 12px 30px rgba(0,20,50,.35); }}
    .ti {{ height:132px; padding:0 44px 6px; border-radius:38px; background:#d6146c; border:7px solid #fff; color:#fff; font-size:66px; box-shadow:0 14px 34px rgba(60,0,40,.45); }}
    .fl {{ position:absolute; height:92px; display:flex; align-items:center; gap:18px; padding:0 34px 0 18px; border-radius:26px; background:rgba(22,24,35,.93); border:2px solid rgba(255,255,255,.16); box-shadow:0 10px 26px rgba(0,0,0,.4); white-space:nowrap; opacity:0; }}
    .fl i {{ width:56px; height:56px; border-radius:50%; flex:none; }} .fl span {{ font:700 40px/1 "Inter",sans-serif; color:#fff; }}
    .kk {{ position:absolute; left:80px; display:block; box-sizing:border-box; border-radius:34px; border:5px solid #fff; overflow:hidden; background:#000; box-shadow:0 18px 44px rgba(0,0,0,.5); opacity:0; }}
    .kk img {{ display:block; width:100%; }}
    .kn {{ height:92px; padding:0 40px 4px; border-radius:99px; background:#7a3ff0; border:5px solid #fff; color:#fff; font-size:54px; box-shadow:0 12px 28px rgba(20,0,60,.4); }}
    .ca {{ position:absolute; left:80px; right:130px; opacity:0; }} .ca img {{ display:block; width:100%; }}
    .cr {{ position:absolute; overflow:hidden; border-radius:34px; border:6px solid #fff; background:#fff6e4; box-shadow:0 20px 50px rgba(0,10,40,.45); }}
    .nr {{ position:absolute; width:104px; height:104px; border-radius:50%; background:#d6146c; border:7px solid #fff; box-sizing:border-box; display:flex; align-items:center; justify-content:center; font:400 62px/1 "Lilita One",sans-serif; color:#fff; opacity:0; box-shadow:0 10px 24px rgba(0,0,0,.35); }}
    .fi {{ position:absolute; font-size:130px; line-height:1; opacity:0; filter:drop-shadow(0 8px 12px rgba(0,0,0,.45)); }}
    .bl {{ position:absolute; inset:0; background:#fff; opacity:0; }} .dk {{ position:absolute; inset:0; background:rgba(6,12,40,.45); opacity:0; }}
    .jb {{ position:absolute; left:80px; width:870px; border-radius:34px; opacity:0; filter:drop-shadow(0 16px 26px rgba(0,10,40,.45)); }} .hg {{ position:absolute; left:260px; top:420px; width:560px; opacity:0; filter:drop-shadow(0 0 60px rgba(255,205,80,.75)); }}
    .ei {{ position:absolute; left:80px; right:130px; top:1176px; height:128px; box-sizing:border-box; display:flex; align-items:center; padding:0 26px 0 44px; justify-content:space-between; border-radius:99px; background:#fff; box-shadow:0 14px 36px rgba(0,10,40,.45); opacity:0; }} .ei span {{ font:600 46px/1 "Inter",sans-serif; color:#222; white-space:nowrap; }} .ei b {{ width:88px; height:88px; border-radius:50%; background:#fe2c55; display:flex; align-items:center; justify-content:center; font:700 54px/1 "Inter",sans-serif; color:#fff; }}
    .hw {{ position:absolute; left:0; right:0; top:540px; text-align:center; font:700 32px/1 "Inter",sans-serif; color:#fff; -webkit-text-stroke:6px rgba(6,24,58,.75); paint-order:stroke fill; opacity:0; }}
  </style>
  <div id="s01-root" data-composition-id="s01" data-width="1080" data-height="1920" data-duration="{DUR:.3f}">
    <div class="bl" id="s01-bl"></div>
    {F}
    <div class="dk" id="s01-dk"></div>
    {''.join(kom(i,b,h,nm,y) for i,b,h,nm,_,_,y in KO)}
    {''.join(f'<div class="stp" id="s01-{i}" style="top:{y}px">{s}</div>' for i,s,_,_,y in ST)}
    {''.join(f'<div class="{k}" id="s01-{i}" style="top:{y}px">{s}</div>' for i,k,s,_,_,y in PI)}
    <div class="ca" id="s01-c1" style="top:430px"><div class="cr" style="left:0;right:0;top:0;height:268px"><img src="assets/karte.png" style="margin-top:-155px" /></div></div><div class="nr" id="s01-n1" style="left:44px;top:392px">1</div>
    <div class="nr" id="s01-n2" style="left:44px;top:746px">2</div><div class="sc" id="s01-c2" style="top:742px;left:-20px">Ganz nach unten scrollen</div>
    <div class="ca" id="s01-c3" style="top:912px"><div class="cr" style="left:0;right:0;top:0;height:330px"><img id="s01-v0" src="assets/code_leer.png" /><img id="s01-v1" src="assets/code_voll.png" style="position:absolute;left:0;top:0;opacity:0" /></div></div><div class="nr" id="s01-n3" style="left:22px;top:868px">3</div>
    <div class="fi" id="s01-f_a" style="left:560px;top:590px">👆</div><div class="fi" id="s01-f_b" style="left:880px;top:752px;font-size:96px">⬇️</div><div class="fi" id="s01-f_c" style="left:800px;top:1160px">👆</div>
    {''.join(f'<img class="jb" id="s01-j{i}" src="assets/job{i}.png" style="top:{y}px">' for i,y in enumerate((408,692,1046)))}
    <img class="hg" id="s01-hg" src="assets/heilig.png"><div class="stp" id="s01-hh" style="top:1010px;font-size:96px;height:150px">NUR HEUTE!</div>
    <div class="ei" id="s01-ei"><span>Ich wünsche mir …</span><b>↑</b></div>
    <div class="sc" id="s01-z1" style="top:252px">➕ Folgen</div><div class="sc" id="s01-z2" style="top:252px">🥥 Einziehen</div><div class="ms" id="s01-z3" style="top:386px">muscheltal.de</div>
    {H}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}), J = {json.dumps(J)}, F = {json.dumps(FT_)}, $ = s => "#s01-" + s;
      J.forEach(([k, w, e]) => {{ const t0 = Math.max(0, w[0][1] - .06); if (k) tl.fromTo($("u" + k), {{ opacity: 0, scale: .7, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: .2, ease: "back.out(1.9)", immediateRender: false }}, t0); else tl.set($("u0"), {{ opacity: 1 }}, 0); tl.set($("u" + k), {{ opacity: 0 }}, e); w.forEach(([i, t]) => tl.fromTo($("u" + k + "w" + i), {{ scale: 1 }}, {{ scale: 1.05, duration: .10, yoyo: true, repeat: 1, immediateRender: false }}, Math.max(0, t - .02))); }});
      const pop = (id, t, d = .3) => tl.fromTo($(id), {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: d, ease: "back.out(1.9)", immediateRender: false }}, t);
      const weg = (id, t) => tl.to($(id), {{ opacity: 0, duration: .1 }}, t);
      F.forEach(([t, s, dx, dy], i) => {{ tl.fromTo($("f" + i), {{ opacity: 0, scale: s * .4, x: dx, y: dy }}, {{ opacity: 1, scale: s, x: 0, y: 0, duration: .22, ease: "back.out(1.8)", immediateRender: false }}, t); tl.to($("f" + i), {{ opacity: 0, scale: s * 1.5, x: dx * 5, y: -dy * 3, duration: .3, ease: "power2.in" }}, {C['b1']-.42:.3f} + (i % 9) * .012); }});
      tl.fromTo($("bl"), {{ opacity: .75 }}, {{ opacity: 0, duration: .3, immediateRender: false }}, {1.80:.3f});
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,_,a,b,_ in PI])}.forEach(([i, a, b]) => {{ a < 0 ? tl.set($(i), {{ opacity: 1 }}, 0) : pop(i, a); weg(i, b - .1); }});
      tl.fromTo($("p0"), {{ scale: 1 }}, {{ scale: 1.06, duration: .24, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }}, .1);
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,_,_,a,b,_ in KO])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, x: -300 }}, {{ opacity: 1, x: 0, duration: .26, ease: "back.out(1.5)", immediateRender: false }}, a); pop(i + "n", a + .22); weg(i, b - .1); weg(i + "n", b - .1); }});
      {json.dumps([[i,round(a,3),round(b,3)] for i,_,a,b,_ in ST])}.forEach(([i, a, b]) => {{ tl.fromTo($(i), {{ opacity: 0, scale: 2.8, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: -7, duration: .2, ease: "power3.in", immediateRender: false }}, a - .06); weg(i, b - .1); }});
      [[{C['j1']:.3f}, {C['w0']-.1:.3f}], [{C['k1']:.3f}, {C['g1']-.1:.3f}]].forEach(([a, b]) => {{ tl.to($("dk"), {{ opacity: 1, duration: .25 }}, a); weg("dk", b); }}); tl.to($("dk"), {{ opacity: 1, duration: .25 }}, {A:.3f}); weg("dk", {C['e1']-.1:.3f});
      pop("c1", {t1:.3f}); pop("n1", {t1+.1:.3f}); pop("f_a", {t1+.25:.3f}); tl.to($("f_a"), {{ y: -34, duration: .16, yoyo: true, repeat: 3 }}, {t1+.5:.3f}); weg("f_a", {t2:.3f});
      pop("c2", {t2:.3f}); pop("n2", {t2+.08:.3f}); pop("f_b", {t2+.12:.3f}); tl.to($("f_b"), {{ y: 34, duration: .2, yoyo: true, repeat: 5 }}, {t2+.3:.3f});
      pop("c3", {t3:.3f}); pop("n3", {t3+.08:.3f}); tl.set($("v1"), {{ opacity: 1 }}, {t3+.5:.3f}); pop("f_c", {t4-.35:.3f}); tl.to($("f_c"), {{ y: -30, scale: .85, duration: .12, yoyo: true, repeat: 3 }}, {t4-.05:.3f}); tl.fromTo($("bl"), {{ opacity: .6 }}, {{ opacity: 0, duration: .45, immediateRender: false }}, {t4+.12:.3f});
      ["c1", "n1", "c2", "n2", "f_b", "c3", "n3", "f_c"].forEach(i => weg(i, {C['e1']-.1:.3f}));
      [0, 1, 2].forEach(i => {{ pop("j" + i, {C['j1']+.22:.3f} + i * .30); weg("j" + i, {C['w0']-.1:.3f}); }});
      pop("hg", {WO('LH','heute')-.05:.3f}, .5); tl.fromTo($("hg"), {{ rotation: -5 }}, {{ rotation: 5, duration: .8, yoyo: true, repeat: 6, ease: "sine.inOut", immediateRender: false }}, {WO('LH','heute')+.5:.3f}); weg("hg", {C['g1']-.1:.3f}); tl.fromTo($("hh"), {{ opacity: 0, scale: 2.8, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: -7, duration: .2, ease: "power3.in", immediateRender: false }}, {WO('LH','heute')+.35:.3f}); weg("hh", {C['g1']-.1:.3f});
      pop("ei", {WO('L12','schreib')-.1:.3f}); tl.fromTo($("ei"), {{ scale: 1 }}, {{ scale: 1.05, duration: .3, yoyo: true, repeat: 7, immediateRender: false }}, {WO('L12','schreib')+.3:.3f}); weg("ei", {C['e2']-.1:.3f});
      pop("z1", {EF-.05:.3f}); weg("z1", {EZ-.1:.3f}); pop("z2", {EZ-.02:.3f}); pop("z3", {ES-.05:.3f}); tl.fromTo($("z3"), {{ scale: 1 }}, {{ scale: 1.12, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }}, {EM-.1:.3f}); ["z2", "z3"].forEach(i => weg(i, {C['e3']-.1:.3f}));
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''
(P/'scenes/s01.html').write_text(html);print('ok',DUR,[' '.join(w['display'] for w in c) for c in G]);print({k:round(v,2) for k,v in C.items()});print(t1,t2,t3,t4)
