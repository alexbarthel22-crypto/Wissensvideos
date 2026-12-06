#!/usr/bin/env python3
"""Erzeugt scenes/s01–s10.html (Erklärvideo „Kein Spiel. Noch nicht.“). Jede Animation hängt an ihrem Wort (at/line)."""
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "scenes"

CSS = r"""
@font-face { font-family: 'Lilita One'; src: url('assets/fonts/LilitaOne-Regular.woff2') format('woff2'); }
.bgx { position:absolute; inset:0; background: radial-gradient(1100px 1000px at 50% 52%, #1f6aa0 0%, #123a6b 45%, #0b1a3a 100%); }
.bgx::after { content:""; position:absolute; inset:0; background: radial-gradient(circle at 20% 80%, rgba(255,255,255,.06) 0 3px, transparent 4px) 0 0/90px 90px; }
.card { position:absolute; border-radius:38px; overflow:hidden; border:9px solid #fff; background:#fff; box-shadow:0 18px 0 rgba(0,0,0,.28), 0 0 70px rgba(95,232,255,.35); }
.card img { display:block; width:100%; height:100%; object-fit:cover; }
.lbl { position:absolute; left:40px; right:40px; text-align:center; font-family:'Lilita One',sans-serif; color:#fff; line-height:.98; -webkit-text-stroke:14px #0b1a3a; paint-order:stroke fill; }
.y { color:#ffd23f; } .p { color:#ff5aa8; } .g { color:#7ef09a; } .t { color:#5fe8ff; } .r { color:#ff4b5c; }
.pill { position:absolute; padding:12px 30px 16px; border-radius:999px; background:#ffd23f; color:#2a1b12; font-family:'Lilita One',sans-serif; font-size:46px; box-shadow:0 8px 0 rgba(0,0,0,.28); white-space:nowrap; }
.box { position:absolute; border-radius:32px; background:#fffaf0; color:#2a1b12; box-shadow:0 10px 0 rgba(0,0,0,.28); font-family:'Lilita One',sans-serif; }
.row { position:absolute; left:90px; right:90px; height:138px; display:flex; align-items:center; gap:26px; padding:0 30px; border-radius:30px; background:#fffaf0; box-shadow:0 9px 0 rgba(0,0,0,.28); font-family:'Lilita One',sans-serif; font-size:52px; color:#2a1b12; opacity:0; }
.row .ic { font-size:72px; width:90px; text-align:center; } .row .ok { margin-left:auto; width:70px; height:70px; border-radius:50%; background:#2fb3a0; color:#fff; font-size:46px; display:flex; align-items:center; justify-content:center; }
.row small { display:block; font-size:34px; color:#8a6a40; }
.arrow { position:absolute; left:50%; width:0; height:0; margin-left:-30px; border-left:30px solid transparent; border-right:30px solid transparent; border-top:40px solid #ffd23f; opacity:0; }
.bar { position:absolute; left:90px; right:90px; height:86px; border-radius:43px; background:rgba(255,255,255,.18); border:6px solid #fff; overflow:hidden; }
.bar i { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#7ef09a,#2fb3a0); border-radius:43px; }
.stamp { position:absolute; font-family:'Lilita One',sans-serif; color:#ff4b5c; border:12px solid #ff4b5c; border-radius:26px; padding:6px 34px 14px; transform:rotate(-9deg); background:rgba(255,255,255,.9); opacity:0; }
"""

def scene(sid, body, js, extra_css=""):
    return f"""<template>
  <style>
    /*__COMMON_CSS__*/
{CSS}{extra_css}
  </style>
  <div id="root" data-composition-id="{sid}" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="{sid}-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div class="bgx"></div>
{body}
    </div>
  </div>
  <script>
    (() => {{
      /*__CUE_HELPERS__*/
      const tl = gsap.timeline({{ paused: true }});
      const pop = (sel, t, from = {{}}) => tl.fromTo(sel, {{ opacity: 0, scale: .6, y: 40, ...from }}, {{ opacity: 1, scale: 1, x: 0, y: 0, duration: .32, ease: "back.out(2.2)", immediateRender: t > 0.01 ? false : true }}, Math.max(0, t - .04));
{js}
      tl.to("#{sid}-stage > *", {{ opacity: 0, filter: "blur(8px)", duration: 0.18 }}, C.__dur - 0.18);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

S = {}
# s01 – Hook: ganzer Satz ab Bild 0 groß, „NOCH NICHT“ als Stempel auf seinem Wort
S["s01"] = scene("s01", """
      <div class="card" style="left:70px;right:70px;top:300px;height:820px;border-color:#ffd23f"><img src="assets/img/haupt.jpg" style="filter:saturate(1.15)"></div>
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,26,58,.15),rgba(11,26,58,.55) 55%,rgba(11,26,58,.92))"></div>
      <div class="pill" style="left:50%;top:190px;transform:translateX(-50%);background:#ff5aa8;color:#fff">🐚 MUSCHEL-TAL</div>
      <div id="s01-h" class="lbl" style="top:1030px;font-size:150px">DAS HIER IST<br><span class="r">KEIN SPIEL.</span></div>
      <div id="s01-st" class="stamp" style="left:190px;top:1420px;font-size:120px">NOCH NICHT.</div>
      <div class="lbl" id="s01-z" style="top:1700px;font-size:84px;opacity:0">ÜBER <span class="y">830</span> WOHNEN<br>SCHON HIER 🏠</div>
""", """
      tl.fromTo("#s01-h", { scale: 1.12 }, { scale: 1, duration: .25, ease: "power3.out" }, 0);
      tl.fromTo("#s01-st", { opacity: 0, scale: 2.4, rotation: -20 }, { opacity: 1, scale: 1, rotation: -9, duration: .22, ease: "power4.in", immediateRender: false }, at("L1", "Noch") - .05);
      [[16,-10],[-14,8],[8,6],[0,0]].forEach(([x,y],i) => tl.to("#s01-stage", { x, y, duration: .04 }, at("L1","Noch") + .17 + i*.04));
      pop("#s01-z", line("L2")[0]);
      tl.to("#s01-z .y", { scale: 1.3, duration: .2, yoyo: true, repeat: 1 }, at("L2", "830"));
""")
# s02 – 830 Bewohner + „nur noch eins“
S["s02"] = scene("s02", """
      <div class="card" id="s02-k" style="left:110px;right:110px;top:520px;height:640px"><img src="assets/img/karte.jpg"></div>
      <div class="box" id="s02-c" style="left:210px;right:210px;top:1220px;height:230px;text-align:center"><div style="font-size:40px;color:#8a6a40;margin-top:20px">BEWOHNER</div><div id="s02-n" style="font-size:130px;line-height:1">0</div></div>
      <div class="lbl" id="s02-q" style="top:1500px;font-size:110px;opacity:0">Es fehlt <span class="y">1</span> Sache <span class="p">?</span></div>
""", """
      pop("#s02-k", 0, { scale: .9 });
      pop("#s02-c", 0);
      count(tl, "#s02-n", 0, 830, .05, .8);
      pop("#s02-q", at("L3", "fehlt"));
      tl.to("#s02-q .y", { scale: 1.5, duration: .2, yoyo: true, repeat: 1 }, at("L3", "eins"));
      tl.to("#s02-q .p", { scale: 1.4, duration: .25, yoyo: true, repeat: 3 }, at("L3", "eins") + .2);
""")
# s03 – Ablauf: Folgen → Hütte → Name
S["s03"] = scene("s03", """
      <div class="card" id="s03-h" style="left:170px;right:170px;top:580px;height:500px"><img src="assets/img/huette.jpg"></div>
      <div class="row" id="s03-a" style="top:1130px"><span class="ic">❤️</span><span>Folge <span class="p">@muscheltal</span></span></div>
      <div class="arrow" id="s03-p1" style="top:1280px"></div>
      <div class="row" id="s03-b" style="top:1335px"><span class="ic">🏠</span><span>Deine eigene Hütte</span></div>
      <div class="arrow" id="s03-p2" style="top:1485px"></div>
      <div class="row" id="s03-c" style="top:1540px"><span class="ic">🪪</span><span>Mit <span class="y" style="-webkit-text-stroke:6px #2a1b12">deinem Namen</span></span></div>
""", """
      pop("#s03-h", line("L4")[0], { scale: .9 });
      pop("#s03-a", at("L4", "folgt"), { x: -80 });
      pop("#s03-p1", at("L5", "bekommt"));
      pop("#s03-b", at("L5", "Hütte"), { x: 80 });
      pop("#s03-p2", at("L5", "mit"));
      pop("#s03-c", at("L5", "Namen"), { x: -80 });
""")
# s04 – Inselkarte (5 Inseln, Fähre, neue Inseln mit Schloss)
S["s04"] = scene("s04", """
      <svg class="abs" style="left:0;top:470px" width="1080" height="1250" viewBox="0 0 1080 1250">
        <path id="s04-f" d="M300 520 C420 440 560 420 640 300 C700 220 820 210 900 260 M300 520 C360 640 520 700 640 760 M640 300 C600 160 520 120 430 90" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="26 20" stroke-linecap="round" opacity="0"/>
        <g id="s04-i1"><circle cx="300" cy="520" r="120" fill="#7ed957" stroke="#f3dca0" stroke-width="22"/><text x="300" y="532" text-anchor="middle" font-family="Lilita One" font-size="36" fill="#2a1b12">Haupt-Insel</text></g>
        <g id="s04-i2"><circle cx="640" cy="760" r="150" fill="#a8d98a" stroke="#f3dca0" stroke-width="22"/><text x="640" y="775" text-anchor="middle" font-family="Lilita One" font-size="40" fill="#2a1b12">Kokos-Küste</text></g>
        <g id="s04-i3"><circle cx="640" cy="300" r="62" fill="#f7cdb8" stroke="#d9a63a" stroke-width="12"/><text x="640" y="390" text-anchor="middle" font-family="Lilita One" font-size="34" fill="#fff">Sunken Pearl</text></g>
        <g id="s04-i4"><circle cx="900" cy="260" r="72" fill="#7ed957" stroke="#f3dca0" stroke-width="14"/><text x="900" y="275" text-anchor="middle" font-size="58">🌳</text><text x="900" y="370" text-anchor="middle" font-family="Lilita One" font-size="34" fill="#fff">Weltenbaum</text></g>
        <g id="s04-i5"><circle cx="430" cy="90" r="64" fill="#eaf6ff" stroke="#bfe3ff" stroke-width="12"/><text x="430" y="108" text-anchor="middle" font-size="52">🎄</text><text x="430" y="190" text-anchor="middle" font-family="Lilita One" font-size="34" fill="#fff">Winter-Herz</text></g>
        <g id="s04-l1" opacity="0"><circle cx="160" cy="900" r="95" fill="#5a6f8a" opacity=".85"/><text x="160" y="900" text-anchor="middle" font-size="60">🔒</text><text x="160" y="950" text-anchor="middle" font-family="Lilita One" font-size="30" fill="#fff">ab 2.000</text></g>
        <g id="s04-l2" opacity="0"><circle cx="140" cy="200" r="80" fill="#5a6f8a" opacity=".85"/><text x="140" y="200" text-anchor="middle" font-size="54">🔒</text><text x="140" y="246" text-anchor="middle" font-family="Lilita One" font-size="28" fill="#fff">ab 5.000</text></g>
        <g id="s04-l3" opacity="0"><circle cx="900" cy="1080" r="85" fill="#5a6f8a" opacity=".85"/><text x="900" y="1080" text-anchor="middle" font-size="56">🔒</text><text x="900" y="1128" text-anchor="middle" font-family="Lilita One" font-size="28" fill="#fff">ab 10.000</text></g>
        <text id="s04-boot" x="0" y="0" font-size="64" opacity="0">⛴️</text>
      </svg>
      <div class="box" id="s04-n" style="left:330px;right:330px;top:1690px;height:120px;text-align:center;font-size:72px;line-height:120px;opacity:0"><span id="s04-z">0</span> Inseln</div>
""", """
      ["#s04-i1","#s04-i2","#s04-i3","#s04-i4","#s04-i5"].forEach((s,i) => tl.fromTo(s, { opacity: 0, scale: .2, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)", immediateRender: false }, Math.max(0, at("L6","fünf") - .3 + i*.12)));
      pop("#s04-n", at("L6", "fünf") - .1);
      count(tl, "#s04-z", 0, 5, at("L6", "fünf"), .6);
      tl.to("#s04-f", { opacity: .9, duration: .2 }, at("L7", "Fähre") - .1);
      tl.fromTo("#s04-f", { strokeDashoffset: 600 }, { strokeDashoffset: 0, duration: 1.6, ease: "none", immediateRender: false }, at("L7", "Fähre") - .1);
      const path = document.querySelector("#s04-f"), boot = document.querySelector("#s04-boot"), PL = path.getTotalLength() * .42, PP = [...Array(41).keys()].map(i => path.getPointAtLength(PL * i / 40)), bp = { t: 0 };/* Punkte einmal vorab berechnen (keine DOM-Messung im Callback) */
      tl.to(boot, { opacity: 1, duration: .15 }, at("L7", "Fähre"));
      tl.to(bp, { t: 1, duration: 1.8, ease: "power1.inOut", onUpdate: () => { const f = bp.t * 40, i = Math.min(39, Math.floor(f)), u = f - i, a = PP[i], b = PP[i + 1]; boot.setAttribute("x", a.x + (b.x - a.x) * u - 32); boot.setAttribute("y", a.y + (b.y - a.y) * u + 20); } }, at("L7", "Fähre"));
      ["#s04-l1","#s04-l2","#s04-l3"].forEach((s,i) => tl.fromTo(s, { opacity: 0, scale: .3, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }, at("L8", "neue") + i*.18));
""")
# s05 – Muschel-Kreislauf + Shop jeden Tag neu
S["s05"] = scene("s05", """
      <div class="lbl" id="s05-m" style="top:560px;font-size:200px">🐚</div>
      <div class="box" id="s05-c" style="left:360px;right:360px;top:800px;height:110px;text-align:center;font-size:64px;line-height:110px;opacity:0">+<span id="s05-z">0</span> 🐚</div>
      <div class="pill" id="s05-a" style="left:70px;top:980px;opacity:0">📋 Aufgaben</div>
      <div class="pill" id="s05-b" style="left:340px;top:1090px;opacity:0;background:#5fe8ff">🔥 Login-Serie</div>
      <div class="pill" id="s05-e" style="right:70px;top:980px;opacity:0;background:#7ef09a">🚶 Erkunden</div>
      <div class="card" id="s05-s" style="left:150px;right:150px;top:1230px;height:420px;opacity:0"><img src="assets/img/inventar.jpg" style="object-position:50% 12%"></div>
      <div class="pill" id="s05-n" style="left:50%;top:1600px;transform:translateX(-50%) rotate(-4deg);background:#ff5aa8;color:#fff;opacity:0">🕛 JEDEN TAG NEU</div>
""", """
      pop("#s05-m", line("L9")[0]);
      tl.to("#s05-m", { rotation: 360, duration: 1.2, ease: "power2.inOut" }, line("L9")[0] + .1);
      pop("#s05-c", at("L9", "Muscheln"));
      pop("#s05-a", at("L9", "Aufgaben"), { x: -60 });
      count(tl, "#s05-z", 0, 5, at("L9", "Aufgaben"), .4);
      pop("#s05-b", at("L9", "Login"), { y: 60 });
      count(tl, "#s05-z", 5, 15, at("L9", "Login"), .4);
      pop("#s05-e", at("L9", "Erkunden"), { x: 60 });
      count(tl, "#s05-z", 15, 25, at("L9", "Erkunden"), .4);
      pop("#s05-s", at("L10", "Shop"), { y: 120, scale: .9 });
      pop("#s05-n", at("L10", "jeden"));
""")
# s06 – Checkliste mit Haken + Podium
S["s06"] = scene("s06", """
      <div class="row" id="s06-1" style="top:520px"><span class="ic">🎣</span><span>Angeln<small>45 Fänge im Album</small></span><span class="ok">✓</span></div>
      <div class="row" id="s06-2" style="top:670px"><span class="ic">🧁</span><span>Backen<small>& verschenken</small></span><span class="ok">✓</span></div>
      <div class="row" id="s06-3" style="top:820px"><span class="ic">🐾</span><span>Haustier<small>aus dem Tierheim</small></span><span class="ok">✓</span></div>
      <div class="row" id="s06-4" style="top:970px"><span class="ic">🎮</span><span>Minispiele<small>im Golden Pearl</small></span><span class="ok">✓</span></div>
      <svg class="abs" id="s06-pod" style="left:240px;top:1130px;opacity:0" width="600" height="330" viewBox="0 0 600 330">
        <rect x="200" y="90" width="200" height="240" rx="16" fill="#ffd23f"/><rect x="0" y="160" width="190" height="170" rx="16" fill="#cfd8e6"/><rect x="410" y="210" width="190" height="120" rx="16" fill="#e0a06a"/>
        <text x="300" y="70" text-anchor="middle" font-size="64">🥇</text><text x="95" y="140" text-anchor="middle" font-size="56">🥈</text><text x="505" y="190" text-anchor="middle" font-size="52">🥉</text>
        <text x="300" y="230" text-anchor="middle" font-family="Lilita One" font-size="62" fill="#2a1b12">30 🐚</text><text x="95" y="270" text-anchor="middle" font-family="Lilita One" font-size="52" fill="#2a1b12">20 🐚</text><text x="505" y="295" text-anchor="middle" font-family="Lilita One" font-size="48" fill="#2a1b12">10 🐚</text>
      </svg>
      <div class="row" id="s06-5" style="top:1480px"><span class="ic">💼</span><span>Jobs & Ämter</span><span class="ok">✓</span></div>
      <div class="row" id="s06-6" style="top:1630px"><span class="ic">🏅</span><span>Über 50 Erfolge</span><span class="ok">✓</span></div>
""", """
      const R = [["#s06-1","L11","angelst"],["#s06-2","L12","backst"],["#s06-3","L12","Haustier"],["#s06-4","L13","Minispiele"],["#s06-5","L15","Jobs"],["#s06-6","L15","Erfolge"]];
      R.forEach(([s,l,w]) => { pop(s, at(l, w), { x: -120, scale: .9 }); tl.fromTo(s + " .ok", { scale: 0 }, { scale: 1, duration: .25, ease: "back.out(3)", immediateRender: false }, at(l, w) + .25); });
      pop("#s06-pod", at("L14", "Top"), { y: 80 });
""")
# s07 – Jeden Tag anders: Wochenkalender + Wunsch → Bau
S["s07"] = scene("s07", """
      <div class="lbl" id="s07-t" style="top:520px;font-size:110px">JEDEN TAG<br><span class="y">ANDERS</span></div>
      <div id="s07-cal" style="position:absolute;left:70px;right:70px;top:700px;display:grid;grid-template-columns:repeat(7,1fr);gap:10px;opacity:0">
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Mo</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Di</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Mi</div><div id="s07-e1" style="font-size:66px;opacity:0">🍎</div><div id="s07-e1t" style="font-size:28px;opacity:0">Markt</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Do</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Fr</div><div id="s07-e2" style="font-size:66px;opacity:0">🎆</div><div id="s07-e2t" style="font-size:28px;opacity:0;letter-spacing:-1px">Feuer­werk</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">Sa</div><div id="s07-e3" style="font-size:66px;opacity:0">🎬</div><div id="s07-e3t" style="font-size:28px;opacity:0">Kino</div></div>
        <div class="box" style="position:relative;height:250px;text-align:center"><div style="font-size:40px;padding-top:12px">So</div><div id="s07-e4" style="font-size:66px;opacity:0">🎵</div><div id="s07-e4t" style="font-size:28px;opacity:0">Konzert</div></div>
      </div>
      <div class="row" id="s07-w1" style="top:1090px"><span class="ic">💬</span><span>Ihr wünscht euch was</span></div>
      <div class="arrow" id="s07-p1" style="top:1240px"></div>
      <div class="row" id="s07-w2" style="top:1295px"><span class="ic">🏗️</span><span>Es wird gebaut</span></div>
      <div class="bar" id="s07-b" style="top:1470px;opacity:0"><i id="s07-bi"></i></div>
      <div class="lbl" id="s07-ok" style="top:1590px;font-size:90px;opacity:0">🏠 <span class="g">FERTIG!</span></div>
""", """
      pop("#s07-t", line("L16")[0]);
      tl.to("#s07-t .y", { scale: 1.15, duration: .2, yoyo: true, repeat: 1 }, at("L16", "jeden"));
      pop("#s07-cal", line("L17")[0], { y: 60, scale: .95 });
      [["1","Wochenmarkt"],["2","Feuerwerk"],["3","Kino"],["4","Konzert"]].forEach(([n,w]) => { pop("#s07-e" + n, at("L17", w), { scale: 0 }); tl.to("#s07-e" + n + "t", { opacity: 1, duration: .2 }, at("L17", w)); });
      tl.to("#s07-t", { opacity: 0, duration: .2 }, line("L18")[0] - .1);
      tl.to("#s07-cal", { y: 0, scale: .9, duration: .35, ease: "power2.inOut" }, line("L18")[0] - .1);
      pop("#s07-w1", at("L18", "wünscht"), { x: -100 });
      pop("#s07-p1", at("L18", "Gebäude"));
      pop("#s07-w2", at("L18", "werden"), { x: 100 });
      tl.to("#s07-b", { opacity: 1, duration: .15 }, at("L18", "werden"));
      tl.fromTo("#s07-bi", { width: "0%" }, { width: "100%", duration: .9, ease: "power1.inOut", immediateRender: false }, at("L18", "werden"));
      pop("#s07-ok", at("L18", "gebaut") + .2);
""")
# s08 – Weltenbaum gemeinsam gießen, Geheimnis
S["s08"] = scene("s08", """
      <div class="card" id="s08-w" style="left:120px;right:120px;top:480px;height:760px"><img src="assets/img/wb.jpg"></div>
      <div id="s08-d" style="position:absolute;left:0;right:0;top:520px;height:400px">
        <i style="position:absolute;left:480px;top:0;width:26px;height:40px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#5ec8ff;opacity:0"></i>
        <i style="position:absolute;left:560px;top:-60px;width:26px;height:40px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#5ec8ff;opacity:0"></i>
        <i style="position:absolute;left:620px;top:20px;width:26px;height:40px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#5ec8ff;opacity:0"></i>
        <i style="position:absolute;left:420px;top:-40px;width:26px;height:40px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#5ec8ff;opacity:0"></i>
      </div>
      <div class="lbl" id="s08-x" style="top:1290px;font-size:84px;opacity:0">💧 alle gießen <span class="t">zusammen</span></div>
      <div class="bar" id="s08-b" style="top:1430px;opacity:0"><i id="s08-bi"></i></div>
      <div class="lbl" id="s08-s" style="top:1540px;font-size:72px;opacity:0">🌱 → <span class="y">❓</span></div>
      <div class="stamp" id="s08-g" style="left:250px;top:1610px;font-size:120px">GEHEIM 🤫</div>
""", """
      pop("#s08-w", line("L19")[0], { scale: .9 });
      document.querySelectorAll("#s08-d i").forEach((e, i) => { tl.fromTo(e, { opacity: 0, y: 0 }, { opacity: 1, y: 320, duration: .7, ease: "power1.in", repeat: 2, immediateRender: false }, at("L19", "gießen") + i*.15); });
      pop("#s08-x", at("L19", "zusammen"));
      tl.to("#s08-b", { opacity: 1, duration: .15 }, at("L19", "Weltenbaum"));
      tl.fromTo("#s08-bi", { width: "0%" }, { width: "62%", duration: .9, ease: "power2.out", immediateRender: false }, at("L19", "Weltenbaum"));
      pop("#s08-s", at("L20", "wächst"));
      tl.fromTo("#s08-g", { opacity: 0, scale: 2.4, rotation: -20 }, { opacity: 1, scale: 1, rotation: -9, duration: .22, ease: "power4.in", immediateRender: false }, at("L20", "Geheim") - .05);
      [[14,-10],[-12,8],[6,4],[0,0]].forEach(([x,y],i) => tl.to("#s08-stage", { x, y, duration: .04 }, at("L20","Geheim") + .17 + i*.04));
""")
# s09 – Auflösung: noch 170, bei 1.000 startet das Spiel
S["s09"] = scene("s09", """
      <div class="lbl" id="s09-q" style="top:560px;font-size:110px">WAS <span class="y">FEHLT?</span></div>
      <div class="box" id="s09-c" style="left:200px;right:200px;top:760px;height:250px;text-align:center;opacity:0"><div style="font-size:42px;color:#8a6a40;margin-top:22px">NOCH</div><div style="font-size:120px;line-height:1"><span id="s09-n">0</span> 👥</div></div>
      <div class="bar" id="s09-b" style="top:1060px;height:110px;opacity:0"><i id="s09-bi"></i></div>
      <div class="lbl" id="s09-z" style="top:1190px;font-size:64px;opacity:0"><span id="s09-v">830</span> / 1.000 Bewohner</div>
      <div class="lbl" id="s09-go" style="top:1360px;font-size:150px;opacity:0">🎮 <span class="g">DAS SPIEL</span><br><span class="y">STARTET!</span></div>
      <div id="s09-fl" style="position:absolute;inset:0;background:#fff;opacity:0"></div>
""", """
      pop("#s09-q", line("L21")[0]);
      pop("#s09-c", at("L21", "170") - .15);
      count(tl, "#s09-n", 0, 170, at("L21", "170"), .7);
      tl.to("#s09-b", { opacity: 1, duration: .15 }, at("L21", "Bewohner"));
      tl.fromTo("#s09-bi", { width: "0%" }, { width: "83%", duration: .7, ease: "power2.out", immediateRender: false }, at("L21", "Bewohner"));
      tl.to("#s09-z", { opacity: 1, duration: .2 }, at("L21", "Bewohner"));
      tl.to("#s09-bi", { width: "100%", duration: .5, ease: "power2.in" }, at("L22", "1000") - .1);
      count(tl, "#s09-v", 830, 1000, at("L22", "1000") - .1, .5);
      tl.fromTo("#s09-fl", { opacity: .8 }, { opacity: 0, duration: .35, immediateRender: false }, at("L22", "startet"));
      pop("#s09-go", at("L22", "startet"), { scale: 1.6 });
      [[18,-12],[-16,10],[8,6],[0,0]].forEach(([x,y],i) => tl.to("#s09-stage", { x, y, duration: .04 }, at("L22","Spiel") + i*.04));
""")
# s10 – Aufruf
S["s10"] = scene("s10", """
      <div class="card" id="s10-h" style="left:150px;right:150px;top:480px;height:620px"><img src="assets/img/huette.jpg"></div>
      <div class="pill" id="s10-n" style="left:50%;top:1000px;transform:translateX(-50%);background:#fff;font-size:54px;opacity:0">🏠 DEIN NAME</div>
      <div class="box" id="s10-u" style="left:140px;right:140px;top:1170px;height:150px;text-align:center;font-size:96px;line-height:150px;opacity:0">muscheltal<span class="p">.de</span></div>
      <div class="pill" id="s10-f" style="left:50%;top:1380px;transform:translateX(-50%);font-size:60px;background:#ff5aa8;color:#fff;opacity:0">❤️ @muscheltal folgen</div>
      <div class="lbl" id="s10-e" style="top:1500px;font-size:130px;opacity:0">👆</div>
""", """
      pop("#s10-h", line("L23")[0], { scale: .9 });
      pop("#s10-u", at("L23", "muscheltal"));
      pop("#s10-f", at("L23", "Folg"));
      pop("#s10-n", at("L23", "Folg") + .3, { scale: 0 });
      pop("#s10-e", at("L23", "ein"));
      tl.to("#s10-e", { y: -30, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut" }, at("L23", "ein") + .3);
      tl.to("#s10-f", { scale: 1.08, duration: .3, yoyo: true, repeat: 5 }, at("L23", "ein") + .3);
""")

for k, v in S.items():
    (D / f"{k}.html").write_text(v)
print("Szenen:", ", ".join(S))
