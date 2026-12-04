#!/usr/bin/env python3
"""Erzeugt scenes/s01.html (Hook, Weltenbaum-Karten, Fische, Reuse, Backen, Haustier, Winter-Herz, Schluss) aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
T=json.loads((P/'assets/voice/timings.json').read_text());L={l['id']:l for l in T['lines']}
FI=json.loads((P/'assets/fische/fische.json').read_text())
st=lambda i:round(L[i]['start'],3);en=lambda i:round(L[i]['end'],3)
def w(lid,word,k=0):
    r=[x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'],3)
W1=L['L1']['words'];grp=[[0,1,2,3],[4,5,6,7],[8,9]]
D=dict(ws=[round(x['start'],3) for x in W1],grp=grp,hook_end=st('L2'),etwas=w('L1','etwas'),neu=w('L1','neu'),
 tz=[st('L2'),en('L2')+.2],ins=[st('L3'),en('L3')+.15],osten=w('L3','osten'),faehre=w('L3','muschel'),
 baum=[st('L4'),en('L6')+.15],klein=w('L4','klein'),giess=w('L5','gießen'),musch=w('L5','muscheln'),zus=[st('L6'),w('L6','zusammen')],
 wb8=[st('L7'),en('L7')+.1],acht=w('L7','8'),gl=[st('L8'),en('L8')+.15],nachts=w('L8','nachts'),
 alb=[st('L9'),en('L9')+.15],gez=w('L9','gezeichnet'),reu=[st('L10'),en('L10')+.15],r1=w('L10','auslegen'),r2=w('L10','acht'),r3=w('L10','fisch'),
 bak=[st('L11'),en('L11')+.15],b1=w('L11','muffins'),b2=w('L11','kuchen'),b3=w('L11','torten'),nach=w('L11','nachbarn'),
 tier=[st('L12'),en('L12')+.15],tmu=w('L12','muscheln'),wh=[st('L13'),en('L13')+.15],dez=w('L13','nur'),jt=w('L13','jeden'),
 gr=[st('L14'),en('L14')+.1],groesser=w('L14','größer'),geh=[st('L15'),en('L15')+.25],geheim=w('L15','geheim'),
 folg=w('L16','folg'),hutte=w('L16','eine'),end=st('L17')-.1)
WB=['wb_blatt','wb_wurzelaal','wb_eichel','wb_moos','wb_tropfen','wb_sonne','wb_gluehw','wb_karpfen']
WBN=['Blattfisch','Wurzelaal','Eichelkrebs','Moosschildkröte','Tropfenfisch','Sonnenblatt-Barsch','Glühwürmchen-Fisch','Kronen-Karpfen']
img=lambda k,s:'<img src="data:image/svg+xml;utf8,%s" width="%d" height="%d">'%(FI[k].replace('"',"'").replace('#','%23'),s,s)
wb8=''.join('<div class="fz" id="s01-f%d">%s<b>%s</b></div>'%(i,img(k,150),n) for i,(k,n) in enumerate(zip(WB,WBN)))
alb=''.join('<span class="ai" id="s01-a%d">%s</span>'%(i,img(k,92)) for i,k in enumerate(FI))
html=r'''<template>
  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
    .fl { position:absolute; inset:0; background:#fff; opacity:0; }
    .hv { position:absolute; left:0; right:0; top:0; height:1100px; background:linear-gradient(rgba(5,8,30,.55),rgba(5,8,30,.25) 55%,rgba(5,8,30,0)); opacity:0; }
    .cw { position:absolute; left:60px; right:60px; top:420px; text-align:center; }
    .cw .ph { position:absolute; left:0; right:0; top:0; opacity:0; }
    .cw .w { position:relative; display:inline-block; margin:8px 6px; padding:4px 24px 14px; border-radius:24px; background:rgba(12,10,28,.82); font:900 108px/1.05 Inter,Arial,sans-serif; letter-spacing:-.02em; color:#fff; box-shadow:0 10px 30px rgba(0,0,0,.35), inset 0 -6px 0 rgba(255,255,255,.08); opacity:0; }
    .cw .w.y { background:#ffe14a; color:#111; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(255,225,74,.9), 0 12px 34px rgba(0,0,0,.35); transform-origin:50% 60%; }
    .cw .w.g { background:#3fc35a; color:#fff; box-shadow:0 0 0 6px #fff, 0 0 60px rgba(90,230,110,.9), 0 12px 34px rgba(0,0,0,.35); transform-origin:50% 60%; }
    .cw .bu { position:absolute; left:50%; top:50%; width:620px; height:620px; margin:-310px 0 0 -310px; border-radius:50%; background:radial-gradient(circle, rgba(200,255,150,.95) 0%, rgba(120,230,90,.55) 30%, rgba(120,230,90,0) 62%); opacity:0; }
    .cw .sp { position:absolute; font-size:70px; opacity:0; }
    .nw { position:absolute; left:50%; top:262px; transform:translateX(-50%); white-space:nowrap; padding:14px 38px 16px; border-radius:60px; background:#fe2c55; color:#fff; font:400 62px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(254,44,85,.8), 0 12px 30px rgba(0,0,0,.35); }
    .nw i { font-style:normal; display:inline-block; }
    .rg { position:absolute; left:540px; top:1010px; width:280px; height:280px; margin:-140px 0 0 -140px; border-radius:50%; border:10px solid #ffe14a; box-shadow:0 0 40px #ffe14a, inset 0 0 40px rgba(255,225,74,.6); opacity:0; }
    .rq { position:absolute; left:660px; top:720px; font:400 150px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,225,74,.9), 0 6px 0 rgba(0,0,0,.3); opacity:0; }
    .tz { position:absolute; left:60px; right:60px; top:300px; text-align:center; font:400 104px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .tz .y { color:#ffe14a; } .tz i { display:block; font-style:normal; font-size:150px; margin-top:10px; }
    .tt { position:absolute; left:60px; right:60px; top:300px; text-align:center; opacity:0; }
    .tt b { display:block; font:400 118px/1.0 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); }
    .tt b .y { color:#ffe14a; }
    .ch { display:inline-block; margin:18px 8px 0; padding:10px 26px; border-radius:40px; background:rgba(255,255,255,.94); font:800 38px Inter,sans-serif; color:#2a1b12; box-shadow:0 6px 18px rgba(0,0,0,.2); }
    .pp { position:absolute; left:120px; width:840px; top:300px; border-radius:40px; background:linear-gradient(170deg,#2f8a4a 0%,#7ed957 55%,#fff4c8 100%); padding:30px 40px 36px; text-align:center; box-shadow:0 0 0 6px #fff, 0 20px 60px rgba(0,0,0,.4); opacity:0; }
    .pp h2 { margin:0; font:400 66px "Lilita One",sans-serif; color:#fff; text-shadow:0 4px 0 rgba(0,0,0,.2); }
    .pp p { margin:10px 0 0; font:700 36px/1.25 Inter,sans-serif; color:#1d3a12; }
    .pp .bt { position:relative; display:inline-block; margin-top:22px; padding:18px 44px; border-radius:26px; background:linear-gradient(90deg,#fe2c55,#ff8a3c); color:#fff; font:400 60px "Lilita One",sans-serif; box-shadow:0 8px 0 rgba(0,0,0,.2); }
    .pp .ok { position:absolute; inset:0; border-radius:26px; background:#22b35a; color:#fff; line-height:inherit; padding:18px 0; white-space:nowrap; opacity:0; }
    .tap { position:absolute; left:640px; top:640px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }
    .sh { position:absolute; left:560px; top:930px; font-size:140px; opacity:0; }
    .dr { position:absolute; font-size:64px; opacity:0; }
    .pl { position:absolute; left:50%; top:1020px; transform:translateX(-50%); white-space:nowrap; font:400 120px "Lilita One",sans-serif; color:#ffe14a; text-shadow:0 0 30px rgba(255,200,40,.9),0 6px 0 rgba(0,0,0,.3); opacity:0; }
    .gz { position:absolute; left:60px; right:60px; top:330px; text-align:center; opacity:0; }
    .gz span { display:inline-block; padding:14px 40px 18px; border-radius:30px; background:#1fa3e0; color:#fff; font:400 92px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(31,163,224,.8), 0 12px 30px rgba(0,0,0,.35); }
    .cd { position:absolute; left:60px; right:60px; top:270px; border-radius:40px; background:rgba(255,255,255,.96); padding:26px 20px 24px; text-align:center; box-shadow:0 20px 60px rgba(0,0,0,.4); opacity:0; }
    .cd h3 { margin:0 0 10px; font:400 58px "Lilita One",sans-serif; color:#2f5a1a; }
    .fz { display:inline-block; width:225px; vertical-align:top; margin:4px 0; opacity:0; }
    .fz img { display:block; margin:0 auto; } .fz b { display:block; font:800 25px/1.1 Inter,sans-serif; color:#2a1b12; }
    .gw { position:absolute; left:140px; width:800px; top:300px; height:800px; border-radius:50%; background:radial-gradient(circle, rgba(240,255,140,.7), rgba(240,255,140,0) 65%); opacity:0; }
    .gw img { position:absolute; left:150px; top:150px; }
    .gwt { position:absolute; left:60px; right:60px; top:1050px; text-align:center; opacity:0; }
    .gwt b { display:inline-block; padding:12px 36px; border-radius:40px; background:#14204a; color:#eaff7a; font:400 66px "Lilita One",sans-serif; box-shadow:0 0 0 5px #eaff7a, 0 0 40px rgba(234,255,122,.7); }
    .nt { position:absolute; inset:0; background:radial-gradient(circle at 50% 40%, rgba(10,20,70,.35), rgba(5,10,40,.85)); opacity:0; }
    .ff { position:absolute; width:14px; height:14px; border-radius:50%; background:#eaff7a; box-shadow:0 0 18px 6px rgba(234,255,122,.8); opacity:0; }
    .ab { position:absolute; left:40px; right:40px; top:250px; border-radius:40px; background:#fff8e8; padding:24px 10px; text-align:center; box-shadow:0 0 0 6px #fff, 0 20px 60px rgba(0,0,0,.45); opacity:0; }
    .ab h3 { margin:0 0 6px; font:400 62px "Lilita One",sans-serif; color:#1f4f8a; } .ab h3 .y { color:#e8467c; }
    .ai { display:inline-block; width:104px; height:100px; opacity:0; }
    .ste { position:absolute; left:60px; right:60px; top:330px; text-align:center; }
    .ste .s { display:inline-block; margin:10px 8px; padding:16px 30px; border-radius:30px; background:#fff; font:400 62px "Lilita One",sans-serif; color:#2a1b12; box-shadow:0 0 0 5px rgba(255,255,255,.5), 0 12px 30px rgba(0,0,0,.35); opacity:0; }
    .ste .s.y { background:#ffe14a; } .ste .s.g { background:#22b35a; color:#fff; }
    .ste .hd { display:block; margin:0 auto 10px; font:400 110px "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .bk { position:absolute; left:60px; right:60px; top:300px; text-align:center; }
    .bk .it { display:inline-block; width:290px; margin:0 6px; padding:20px 0 16px; border-radius:34px; background:#fff; box-shadow:0 12px 30px rgba(0,0,0,.35); opacity:0; }
    .bk .it i { display:block; font-style:normal; font-size:120px; line-height:1.1; } .bk .it b { display:block; font:400 46px "Lilita One",sans-serif; color:#7a4a24; } .bk .it span { font:700 28px Inter,sans-serif; color:#999; }
    .bk .vs { display:inline-block; margin-top:30px; padding:18px 44px; border-radius:30px; background:#e8467c; color:#fff; font:400 66px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 40px rgba(232,70,124,.7); opacity:0; }
    .pt { position:absolute; left:0; right:0; top:1060px; text-align:center; }
    .pt .e { position:absolute; font-size:170px; opacity:0; }
    .pt .sb { position:absolute; left:610px; top:-110px; padding:8px 24px; border-radius:30px; background:#fff; font-size:80px; box-shadow:0 10px 24px rgba(0,0,0,.3); opacity:0; }
    .wh { position:absolute; left:60px; right:60px; top:300px; text-align:center; opacity:0; }
    .wh b { display:inline-block; padding:14px 40px 18px; border-radius:30px; background:#c0262d; color:#fff; font:400 92px "Lilita One",sans-serif; box-shadow:0 0 0 6px #fff, 0 0 50px rgba(255,80,80,.7), 0 12px 30px rgba(0,0,0,.35); }
    .wh .ch { margin-top:22px; }
    .jt { position:absolute; left:50%; top:1080px; padding:16px 40px; border-radius:24px; background:#22b35a; color:#fff; font:400 84px "Lilita One",sans-serif; transform:translateX(-50%) rotate(-6deg); border:6px solid #fff; box-shadow:0 10px 30px rgba(0,0,0,.35); white-space:nowrap; opacity:0; }
    .gh { position:absolute; left:50%; top:820px; transform:translateX(-50%); white-space:nowrap; padding:20px 60px 26px; border-radius:40px; background:#14102a; color:#fff; font:400 150px "Lilita One",sans-serif; box-shadow:0 0 0 8px #ffe14a, 0 0 80px rgba(255,225,74,.8); opacity:0; }
    .dk { position:absolute; inset:0; background:radial-gradient(circle at 50% 45%, rgba(0,0,0,0), rgba(0,0,0,.8)); opacity:0; }
    .fb { position:absolute; left:290px; width:500px; top:360px; height:130px; border-radius:30px; background:#fe2c55; color:#fff; font:400 72px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .fb2 { position:absolute; left:240px; width:600px; top:360px; height:130px; border-radius:30px; background:#22b35a; color:#fff; font:400 66px/130px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
    .tap2 { position:absolute; left:620px; top:440px; width:90px; height:90px; border-radius:50%; background:rgba(255,255,255,.85); border:6px solid rgba(0,0,0,.25); opacity:0; }
    .en { position:absolute; left:60px; right:60px; top:290px; text-align:center; font:400 104px/1.04 "Lilita One",sans-serif; color:#fff; text-shadow:0 6px 0 rgba(0,0,0,.28),0 10px 34px rgba(0,0,0,.45); opacity:0; }
    .en .y { color:#ffe14a; }
    .bar { position:absolute; left:140px; right:220px; top:1010px; height:120px; opacity:0; }
    .bar .tr { position:absolute; left:0; right:0; top:58px; height:44px; border-radius:22px; background:rgba(10,20,50,.55); border:5px solid #fff; overflow:hidden; }
    .bar .fl2 { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#2fb3a0,#ffe14a); }
    .bar .tx { position:absolute; left:0; right:0; top:0; text-align:center; font:400 46px "Lilita One",sans-serif; color:#fff; text-shadow:0 3px 12px rgba(0,0,0,.6); }
    .fe { position:absolute; left:150px; width:720px; top:1180px; height:120px; border-radius:30px; background:#fe2c55; color:#fff; font:400 58px/120px "Lilita One",sans-serif; text-align:center; opacity:0; box-shadow:0 12px 30px rgba(0,0,0,.3); }
  </style>
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div id="s01-nt" class="nt"></div>__FF__
      <div id="s01-dk" class="dk"></div>
      <div id="s01-fl" class="fl"></div>
      <div id="s01-hv" class="hv"></div>
      <div id="s01-rg" class="rg"></div><div id="s01-rq" class="rq">?</div>
      <div id="s01-nw" class="nw"><i>🆕</i> NEUE INSEL <i>🌳</i></div>
      <div id="s01-hk" class="cw">__CW__</div>
      <div id="s01-tz" class="tz">AM ENDE:<br>WAS <span class="y">DARAUS</span><br>WIRD<i>🌱❓</i></div>
      <div id="s01-ins" class="tt"><b>WELTENBAUM-<br><span class="y">INSEL</span></b><span class="ch" id="s01-c1">📍 ganz im Osten</span><span class="ch" id="s01-c2">⛴️ mit der Fähre erreichbar</span></div>
      <div id="s01-pp" class="pp"><h2>🌳 Der Weltenbaum</h2><p>Alle Bewohner gießen ihn gemeinsam.</p><div class="bt" id="s01-bt">💧 Gießen · +4 🐚<span class="ok" id="s01-ok">💧 Gegossen! +4 🐚</span></div></div>
      <div id="s01-tap" class="tap"></div>
      <div id="s01-sh" class="sh">🚿</div>__DR__
      <div id="s01-pl" class="pl">+4 🐚</div>
      <div id="s01-gz" class="gz"><span>💧 ALLE ZUSAMMEN 💧</span></div>
      <div id="s01-wb8" class="cd"><h3>🎣 Nur am Weltenbaum</h3>__WB8__</div>
      <div id="s01-gw" class="gw">__GLUEH__</div><div id="s01-gwt" class="gwt"><b>🌙 NUR NACHTS</b></div>
      <div id="s01-ab" class="ab"><h3>🐟 FISCH-ALBUM · <span class="y">45</span></h3>__ALB__</div>
      <div id="s01-reu" class="ste"><span class="hd" id="s01-rh">🧺 DIE REUSE</span><span class="s" id="s01-r1">1 · Auslegen</span><span class="s y" id="s01-r2">⏳ 8 Stunden</span><span class="s g" id="s01-r3">🐟 Fisch drin!</span></div>
      <div id="s01-bak" class="bk"><span class="it" id="s01-b1"><i>🧁</i><b>Muffin</b><span>2 Std.</span></span><span class="it" id="s01-b2"><i>🐚</i><b>Muschel&shy;kuchen</b><span>4 Std.</span></span><span class="it" id="s01-b3"><i>🎂</i><b>Torte</b><span>8 Std.</span></span><br><span class="vs" id="s01-vs">🎁 Verschenken</span></div>
      <div id="s01-pet" class="pt"><span class="e" id="s01-pe" style="left:400px">🐶</span><span class="sb" id="s01-n1">👃</span><span class="sb" id="s01-n2">❗</span><span class="e" id="s01-ps" style="left:640px;font-size:120px">🐚</span></div>
      <div id="s01-wh" class="wh"><b>🎄 WINTER-HERZ</b><br><span class="ch">❄️ nur im Dezember</span></div>
      <div id="s01-jt" class="jt">🎁 JEDEN TAG</div>
      <div id="s01-gr" class="tt"><b>JE MEHR IHR<br><span class="y">GIESST</span> 💧</b></div>
      <div id="s01-gh" class="gh">🤫 GEHEIM</div>
      <div id="s01-fb" class="fb">+ FOLGEN</div><div id="s01-fb2" class="fb2">✓ EINGEZOGEN 🏠</div><div id="s01-tap2" class="tap2"></div>
      <div id="s01-en" class="en">BEI <span class="y">1.000</span> BEWOHNERN<br>STARTET DAS<br><span class="y">OPEN-WORLD-<br>SPIEL</span> 🎮</div>
      <div id="s01-bar" class="bar"><div class="tx">ÜBER 800 VON 1.000 🐚</div><div class="tr"><div class="fl2"></div></div></div>
      <div id="s01-fe" class="fe">+ FOLGEN &amp; EINZIEHEN 🏠</div>
    </div>
  </div>
  <script>
    (() => {
      /*__CUE_HELPERS__*/
      const D = __DATA__;
      const tl = gsap.timeline({ paused: true });
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .7 }, o || {}), { opacity: 1, scale: 1, y: 0, x: 0, duration: .3, ease: "back.out(2.2)" }, t);
      const OUT = (s, t) => tl.to(s, { opacity: 0, y: -30, duration: .18, ease: "power2.in" }, t - .18);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .18, immediateRender: false }, t);
      tl.set("#s01-fl", { opacity: 0 }, 0);
      // Hook: Wort-Boxen, erste Phrase ab Bild 0
      D.grp.forEach((ix, g) => {
        const t0 = g === 0 ? 0 : D.ws[ix[0]] - .04, t1 = g < D.grp.length - 1 ? D.ws[D.grp[g + 1][0]] - .04 : D.hook_end - .15;
        tl.set("#s01-p" + g, { opacity: 1 }, t0);
        ix.forEach((i) => {
          const at = g === 0 ? 0 : D.ws[i] - .05;
          if (at <= 0) tl.set("#s01-w" + i, { opacity: 1, y: 0, scale: 1 }, 0);
          else tl.fromTo("#s01-w" + i, { opacity: 0, y: 40, scale: 1.45, rotation: (i % 2 ? 4 : -4) }, { opacity: 1, y: 0, scale: 1, rotation: 0, duration: .2, ease: "back.out(3)" }, at);
        });
        tl.set("#s01-p" + g, { opacity: 0 }, t1);
      });
      tl.set("#s01-hv", { opacity: 1 }, 0); tl.to("#s01-hv", { opacity: 0, duration: .25 }, D.hook_end - .2);
      tl.set("#s01-nw", { opacity: 1, scale: 1 }, 0);
      tl.fromTo("#s01-nw i", { rotation: -12 }, { rotation: 12, duration: .25, yoyo: true, repeat: 9, ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-nw", { scale: 1 }, { scale: 1.12, duration: .12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.neu);
      OUT("#s01-nw", D.hook_end);
      // „etwas“: grüner Knall + Ring um den Keimling + Fragezeichen
      tl.fromTo("#s01-w9", { scale: 1 }, { scale: 1.16, rotation: -3, duration: .12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.etwas + .18);
      tl.fromTo("#s01-bu", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1.2, duration: .25, ease: "power2.out" }, D.etwas - .02);
      tl.to("#s01-bu", { opacity: 0, scale: 1.6, duration: .35, ease: "power2.in" }, D.etwas + .25);
      [[-330,-120],[300,-150],[-260,90],[340,70],[-40,-200],[60,150]].forEach(([dx, dy], k) => {
        tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, left: "50%", top: "40%", scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 60, duration: .35, ease: "power3.out" }, D.etwas);
        tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, D.etwas + .45);
      });
      tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, D.etwas);
      FLASH(D.etwas, .45);
      tl.fromTo("#s01-rg", { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, D.etwas + .1);
      tl.fromTo("#s01-rg", { scale: 1 }, { scale: 1.1, duration: .35, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.etwas + .4);
      IN("#s01-rq", D.etwas + .3, { y: 40 });
      tl.fromTo("#s01-rq", { rotation: -10 }, { rotation: 10, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, D.etwas + .6);
      OUT("#s01-rg", D.tz[1]); OUT("#s01-rq", D.tz[1]);
      IN("#s01-tz", D.tz[0]); tl.fromTo("#s01-tz i", { rotation: -8 }, { rotation: 8, duration: .3, yoyo: true, repeat: 5, ease: "sine.inOut" }, D.tz[0] + .3); OUT("#s01-tz", D.tz[1]);
      // Insel
      FLASH(D.ins[0], .3); IN("#s01-ins", D.ins[0]); IN("#s01-c1", D.osten - .1, { y: 30 }); IN("#s01-c2", D.faehre - .1, { y: 30 }); OUT("#s01-ins", D.ins[1]);
      // Weltenbaum gießen
      IN("#s01-pp", D.baum[0] + .2, { y: 60 });
      tl.fromTo("#s01-bt", { scale: 1 }, { scale: 1.08, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, D.baum[0] + .6);
      tl.fromTo("#s01-tap", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.giess - .1);
      tl.to("#s01-tap", { opacity: 0, duration: .2 }, D.giess + .2);
            tl.fromTo("#s01-ok", { opacity: 0 }, { opacity: 1, duration: .15 }, D.giess + .15);
      IN("#s01-sh", D.giess + .1, { rotation: -30 });
      for (let k = 0; k < 10; k++) tl.fromTo("#s01-d" + k, { opacity: 0, x: 0, y: 0 }, { opacity: 1, x: (k % 5 - 2) * 18, y: 160 + (k % 3) * 40, duration: .5, ease: "power1.in" }, D.giess + .25 + k * .09).to("#s01-d" + k, { opacity: 0, duration: .1 }, D.giess + .75 + k * .09);
      tl.to("#s01-sh", { opacity: 0, duration: .2 }, D.musch + .6);
      tl.fromTo("#s01-pl", { opacity: 0, y: 60, scale: .5 }, { opacity: 1, y: 0, scale: 1.1, duration: .3, ease: "back.out(2.5)" }, D.musch - .1);
      tl.to("#s01-pl", { opacity: 0, y: -80, duration: .4 }, D.musch + .9);
      OUT("#s01-pp", D.zus[0] + .1);
      IN("#s01-gz", D.zus[1] - .2, { y: 40 }); OUT("#s01-gz", D.baum[1]);
      for (let k = 10; k < 22; k++) { const a = k * 1.7; tl.fromTo("#s01-d" + k, { opacity: 0, x: Math.cos(a) * 520, y: -350 + Math.sin(a) * 300 }, { opacity: 1, x: 0, y: 250, duration: .55, ease: "power2.in" }, D.zus[0] + (k - 10) * .1).to("#s01-d" + k, { opacity: 0, duration: .08 }, D.zus[0] + .55 + (k - 10) * .1); }
      // 8 Weltenbaum-Fische
      FLASH(D.wb8[0], .3); IN("#s01-wb8", D.wb8[0], { y: 60 });
      for (let k = 0; k < 8; k++) tl.fromTo("#s01-f" + k, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.acht - .2 + k * .1);
      OUT("#s01-wb8", D.wb8[1]);
      // Glühwürmchen-Fisch nachts
      tl.to("#s01-nt", { opacity: 1, duration: .35 }, D.gl[0]); tl.to("#s01-nt", { opacity: 0, duration: .25 }, D.gl[1] - .2);
      for (let k = 0; k < 14; k++) tl.fromTo("#s01-ff" + k, { opacity: 0 }, { opacity: 1, y: -60 - (k % 4) * 20, x: (k % 3 - 1) * 30, duration: .8, yoyo: true, repeat: 1, ease: "sine.inOut" }, D.gl[0] + .1 + k * .08);
      IN("#s01-gw", D.gl[0] + .15);
      tl.fromTo("#s01-gw img", { y: 0 }, { y: -18, duration: .5, yoyo: true, repeat: 3, ease: "sine.inOut" }, D.gl[0] + .4);
      IN("#s01-gwt", D.nachts - .1, { y: 40 }); OUT("#s01-gw", D.gl[1]); OUT("#s01-gwt", D.gl[1]);
      // Fisch-Album 45
      FLASH(D.alb[0], .3); IN("#s01-ab", D.alb[0], { y: 60 });
      for (let k = 0; k < 45; k++) tl.fromTo("#s01-a" + k, { opacity: 0, scale: .2 }, { opacity: 1, scale: 1, duration: .2, ease: "back.out(2.5)" }, D.alb[0] + .25 + k * .04);
      tl.fromTo("#s01-ab h3 .y", { scale: 1 }, { scale: 1.4, duration: .15, yoyo: true, repeat: 1, immediateRender: false }, D.alb[0] + 2.1);
      OUT("#s01-ab", D.alb[1]);
      // Reuse
      FLASH(D.reu[0], .3); IN("#s01-rh", D.reu[0]); IN("#s01-r1", D.r1 - .1, { y: 40 }); IN("#s01-r2", D.r2 - .1, { y: 40 }); IN("#s01-r3", D.r3 - .1, { y: 40 }); OUT("#s01-reu", D.reu[1]);
      // Backen
      FLASH(D.bak[0], .3); IN("#s01-b1", D.b1 - .1, { y: 50 }); IN("#s01-b2", D.b2 - .1, { y: 50 }); IN("#s01-b3", D.b3 - .1, { y: 50 }); IN("#s01-vs", D.nach - .5, { y: 40 });
      tl.fromTo("#s01-vs", { rotation: -4 }, { rotation: 4, duration: .2, yoyo: true, repeat: 3, immediateRender: false }, D.nach);
      OUT("#s01-bak", D.bak[1]);
      // Haustier buddelt
      FLASH(D.tier[0], .3); IN("#s01-pe", D.tier[0] + .05, { x: -200 });
      IN("#s01-n1", D.tier[0] + .5); tl.to("#s01-n1", { opacity: 0, duration: .1 }, D.tier[0] + 1.2); IN("#s01-n2", D.tier[0] + 1.2); tl.to("#s01-n2", { opacity: 0, duration: .1 }, D.tmu - .2);
      tl.fromTo("#s01-pe", { y: 0 }, { y: -20, duration: .1, yoyo: true, repeat: 7, immediateRender: false }, D.tier[0] + 1.3);
      tl.fromTo("#s01-ps", { opacity: 0, y: 100, scale: .3 }, { opacity: 1, y: -220, scale: 1.2, duration: .45, ease: "power3.out" }, D.tmu - .2);
      tl.fromTo("#s01-pl", { opacity: 0, y: 60, scale: .5 }, { opacity: 1, y: -80, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.tmu + .1);
      tl.to("#s01-pl", { opacity: 0, duration: .2 }, D.tier[1] - .2);
      OUT("#s01-pet", D.tier[1]);
      // Winter-Herz
      FLASH(D.wh[0], .5); IN("#s01-wh", D.wh[0]); OUT("#s01-wh", D.jt - .2);
      tl.fromTo("#s01-jt", { opacity: 0, scale: 2.4 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.jt - .05); OUT("#s01-jt", D.wh[1]);
      // Wachsen + Geheim
      IN("#s01-gr", D.gr[0] + .3); OUT("#s01-gr", D.gr[1]);
      tl.to("#s01-dk", { opacity: 1, duration: .4 }, D.geh[0] + .3);
      tl.fromTo("#s01-gh", { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }, D.geheim - .05);
      tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: 10, y: -6, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, D.geheim + .15);
      OUT("#s01-gh", D.geh[1]); tl.to("#s01-dk", { opacity: 0, duration: .2 }, D.geh[1] - .1);
      // Folgen + Schluss
      tl.fromTo("#s01-fb", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg - .2);
      tl.fromTo("#s01-tap2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: .8, duration: .2, ease: "power2.out" }, D.folg + .45);
      tl.to("#s01-tap2", { opacity: 0, duration: .2 }, D.folg + .7);
      tl.to("#s01-fb", { scale: .9, duration: .1, yoyo: true, repeat: 1 }, D.folg + .5);
      tl.to("#s01-fb", { opacity: 0, duration: .12 }, D.folg + .75);
      tl.fromTo("#s01-fb2", { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.folg + .75);
      tl.to("#s01-fb2", { opacity: 0, y: -30, duration: .2 }, D.end - .1);
      tl.fromTo("#s01-en", { opacity: 0, scale: .7 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }, D.end);
      tl.fromTo("#s01-bar", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .3, ease: "back.out(2)" }, D.end + .5);
      tl.fromTo("#s01-bar .fl2", { width: "0%" }, { width: "83%", duration: 1.4, ease: "power2.out" }, D.end + .6);
      tl.fromTo("#s01-fe", { opacity: 0, scale: .5 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.end + 1.6);
      tl.fromTo("#s01-fe", { scale: 1 }, { scale: 1.07, duration: .4, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, D.end + 2.0);
      window.__timelines["s01"] = tl;
    })();
  </script>
</template>
'''
cw=''.join('<div class="ph" id="s01-p%d">'%g+''.join('<span class="w%s" id="s01-w%d">%s</span>'%(' y' if W1[i]['display'].lower().startswith('neu') else (' g' if W1[i]['display'].lower().startswith('etwas') else ''),i,W1[i]['display']) for i in ix)+('<div class="bu" id="s01-bu"></div>'+''.join('<span class="sp" id="s01-sp%d">%s</span>'%(k,e) for k,e in enumerate('✨🍃✨🍃✨🍃')) if g==2 else '')+'</div>' for g,ix in enumerate(grp))
dr=''.join('<span class="dr" id="s01-d%d" style="left:%dpx;top:%dpx">💧</span>'%(k,(660 if k<10 else 510),(1010 if k<10 else 900)) for k in range(22))
ff=''.join('<span class="ff" id="s01-ff%d" style="left:%dpx;top:%dpx"></span>'%(k,90+(k*137)%900,500+(k*211)%1000) for k in range(14))
html=(html.replace('__CW__',cw).replace('__DR__',dr).replace('__FF__',ff).replace('__WB8__',wb8).replace('__ALB__',alb)
 .replace('__GLUEH__',img('wb_gluehw',500)).replace('__DATA__',json.dumps(D,ensure_ascii=False)))
(P/'scenes/s01.html').write_text(html)
print('Szene ok',round(D['end'],2))
