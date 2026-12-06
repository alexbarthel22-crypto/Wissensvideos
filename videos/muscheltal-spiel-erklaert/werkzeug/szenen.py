#!/usr/bin/env python3
"""v2 (6.12.): Szenen s01–s08 für „Sowas gab es auf TikTok noch nie!“. Mehr Bewegung: Ken-Burns auf Bildern,
schwebende Elemente, aufsteigende Blasen in jeder Szene; jede Animation auf ihrem Wort (at/line)."""
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "scenes"

CSS = r"""
@font-face { font-family: 'Lilita One'; src: url('assets/fonts/LilitaOne-Regular.woff2') format('woff2'); }
.bgx { position:absolute; inset:-60px; background: radial-gradient(1100px 1000px at 50% 52%, #1f6aa0 0%, #123a6b 45%, #0b1a3a 100%); }
.bub { position:absolute; border-radius:50%; border:4px solid rgba(255,255,255,.35); background:radial-gradient(circle at 35% 35%, rgba(255,255,255,.35), rgba(255,255,255,.04) 60%); }
.card { position:absolute; border-radius:38px; overflow:hidden; border:9px solid #fff; background:#fff; box-shadow:0 18px 0 rgba(0,0,0,.28), 0 0 70px rgba(95,232,255,.35); }
.card img { display:block; width:100%; height:100%; object-fit:cover; transform-origin:50% 50%; }
.lbl { position:absolute; left:40px; right:40px; text-align:center; font-family:'Lilita One',sans-serif; color:#fff; line-height:.98; -webkit-text-stroke:14px #0b1a3a; paint-order:stroke fill; }
.y { color:#ffd23f; } .p { color:#ff5aa8; } .g { color:#7ef09a; } .t { color:#5fe8ff; } .r { color:#ff4b5c; }
.pill { position:absolute; padding:12px 30px 16px; border-radius:999px; background:#ffd23f; color:#2a1b12; font-family:'Lilita One',sans-serif; font-size:50px; box-shadow:0 8px 0 rgba(0,0,0,.28); white-space:nowrap; }
.box { position:absolute; border-radius:32px; background:#fffaf0; color:#2a1b12; box-shadow:0 10px 0 rgba(0,0,0,.28); font-family:'Lilita One',sans-serif; }
.tile { position:absolute; width:440px; height:200px; border-radius:34px; background:#fffaf0; box-shadow:0 10px 0 rgba(0,0,0,.28); font-family:'Lilita One',sans-serif; color:#2a1b12; font-size:54px; display:flex; align-items:center; gap:18px; padding:0 26px; opacity:0; }
.tile .ic { font-size:96px; }
.stamp { position:absolute; font-family:'Lilita One',sans-serif; color:#ff4b5c; border:12px solid #ff4b5c; border-radius:26px; padding:6px 34px 14px; transform:rotate(-9deg); background:rgba(255,255,255,.92); opacity:0; }
.bar { position:absolute; left:110px; right:110px; height:90px; border-radius:45px; background:rgba(255,255,255,.18); border:6px solid #fff; overflow:hidden; }
.bar i { position:absolute; left:0; top:0; bottom:0; width:0; background:linear-gradient(90deg,#7ef09a,#2fb3a0); border-radius:45px; }
.step { position:absolute; left:110px; right:110px; height:150px; border-radius:34px; background:#fffaf0; box-shadow:0 10px 0 rgba(0,0,0,.28); font-family:'Lilita One',sans-serif; font-size:58px; color:#2a1b12; display:flex; align-items:center; gap:22px; padding:0 30px; opacity:0; }
.step .n { width:84px; height:84px; border-radius:50%; background:#ff5aa8; color:#fff; display:flex; align-items:center; justify-content:center; font-size:54px; }
"""

def scene(sid, body, js, seed):
    bubs = "".join(f'<div class="bub" id="{sid}-b{i}" style="left:{(i*137+seed*53)%1000+20}px;top:{1950+(i*211)%300}px;width:{26+(i*17)%40}px;height:{26+(i*17)%40}px"></div>' for i in range(12))
    return f"""<template>
  <style>
    /*__COMMON_CSS__*/
{CSS}
  </style>
  <div id="root" data-composition-id="{sid}" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="{sid}-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
      <div class="bgx" id="{sid}-bg"></div>
      {bubs}
{body}
    </div>
  </div>
  <script>
    (() => {{
      /*__CUE_HELPERS__*/
      const tl = gsap.timeline({{ paused: true }}), D = C.__dur;
      const pop = (sel, t, from = {{}}) => tl.fromTo(sel, {{ opacity: 0, scale: .5, y: 50, rotation: -8, ...from }}, {{ opacity: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: .36, ease: "back.out(2.4)", immediateRender: t > 0.01 ? false : true }}, Math.max(0, t - .04));
      const kb = (sel, a = 1, b = 1.14) => tl.fromTo(sel, {{ scale: a }}, {{ scale: b, duration: D, ease: "none" }}, 0);
      const bob = (sel, t, amp = 12, per = 1.1) => tl.to(sel, {{ y: "-=" + amp, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor((D - t) / (per / 2)) - 1) }}, t + .4);
      const shake = (t, k = 16) => [[k,-k*.6],[-k*.9,k*.5],[k*.5,k*.4],[0,0]].forEach(([x,y],i) => tl.to("#{sid}-stage", {{ x, y, duration: .04 }}, t + i*.04));
      tl.fromTo("#{sid}-bg", {{ scale: 1, rotation: 0 }}, {{ scale: 1.08, rotation: 2, duration: D, ease: "none" }}, 0);
      for (let i = 0; i < 12; i++) tl.to("#{sid}-b" + i, {{ y: -2300, x: (i % 2 ? 40 : -40), duration: 4 + (i % 4), ease: "none", repeat: 3 }}, (i * .37) % 2.5);
{js}
      tl.to("#{sid}-stage > *", {{ opacity: 0, filter: "blur(8px)", duration: 0.18 }}, D - 0.18);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

S = {}
# s01 – HOOK: ab Bild 0 voll: Spiel-Welt im Handy, riesige Schrift, Herzen, „NIE!“-Stempel auf seinem Wort
S["s01"] = scene("s01", """
      <div class="card" id="s01-full" style="left:-40px;right:-40px;top:-40px;bottom:-40px;border:0;border-radius:0"><img src="assets/img/haupt.jpg" style="filter:saturate(1.2) brightness(.55) blur(2px)"></div>
      <div id="s01-ray" style="position:absolute;left:-500px;top:-200px;width:2080px;height:2080px;background:conic-gradient(from 0deg, rgba(255,90,168,.0) 0 20deg, rgba(255,90,168,.22) 20deg 30deg, rgba(95,232,255,0) 30deg 60deg, rgba(95,232,255,.2) 60deg 70deg, rgba(255,210,63,0) 70deg 110deg, rgba(255,210,63,.2) 110deg 120deg, transparent 120deg 360deg);border-radius:50%"></div>
      <div class="lbl" id="s01-t1" style="top:150px;font-size:150px">SOWAS GAB ES</div>
      <div class="lbl" id="s01-t2" style="top:300px;font-size:170px"><span id="s01-tt" style="color:#5fe8ff;text-shadow:7px 6px 0 #ff2d6b">AUF TIKTOK</span></div>
      <div class="lbl" id="s01-t3" style="top:470px;font-size:190px;white-space:nowrap;left:0;right:0"><span class="y">NOCH</span> <span class="r" id="s01-nie" style="display:inline-block">NIE!</span></div>
      <div id="s01-ph" style="position:absolute;left:265px;width:550px;top:720px;height:1000px;border-radius:70px;border:16px solid #111;background:#111;box-shadow:0 0 0 6px #555, 0 30px 80px rgba(0,0,0,.6), 0 0 120px rgba(255,90,168,.5);overflow:hidden">
        <img id="s01-pi" src="assets/img/palast.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
        <div style="position:absolute;right:18px;bottom:180px;display:flex;flex-direction:column;gap:30px;font-size:62px;text-align:center">
          <span id="s01-h">❤️</span><span>💬</span><span>🐚</span></div>
        <div style="position:absolute;left:24px;bottom:40px;font:900 40px 'Lilita One',sans-serif;color:#fff;-webkit-text-stroke:8px #000;paint-order:stroke fill">@muscheltal</div>
      </div>
      <div class="pill" id="s01-neu" style="left:50px;top:900px;background:#ff4b5c;color:#fff;transform:rotate(-12deg)">🚨 NEU</div>
      <div id="s01-hz"></div>
      <div id="s01-fl" style="position:absolute;inset:0;background:#fff;opacity:0"></div>
""", """
      kb("#s01-full img", 1.05, 1.25); kb("#s01-pi", 1, 1.3);
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 90, duration: D, ease: "none" }, 0);
      tl.fromTo("#s01-ph", { y: 0, rotation: -4 }, { y: -30, rotation: 4, duration: D / 2, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0);
      tl.fromTo(["#s01-t1","#s01-t2","#s01-t3"], { scale: 1 }, { scale: 1.06, duration: .5, ease: "sine.inOut", yoyo: true, repeat: 1, stagger: .08 }, 0);
      tl.fromTo("#s01-tt", { x: -8 }, { x: 8, duration: .07, yoyo: true, repeat: Math.max(1, Math.floor(D / .07) - 1), ease: "none" }, 0);
      tl.to("#s01-neu", { rotation: -4, scale: 1.12, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor(D / .3) - 1), ease: "sine.inOut" }, 0);
      const hz = document.querySelector("#s01-hz"), r = rng(7);
      for (let i = 0; i < 14; i++) { const e = document.createElement("div"); e.textContent = ["❤️","💖","🐚","✨"][i % 4]; e.style.cssText = "position:absolute;font-size:" + (50 + r() * 40) + "px;left:" + (640 + r() * 220) + "px;top:1500px;opacity:0"; hz.appendChild(e);
        tl.fromTo(e, { y: 0, opacity: 0, x: 0 }, { y: -900 - r() * 400, x: (r() - .5) * 260, opacity: 1, duration: 1.6, ease: "power1.out", immediateRender: false }, .05 + i * .13);
        tl.to(e, { opacity: 0, duration: .3 }, 1.4 + i * .13); }
      const t = at("L1", "nie");
      tl.fromTo("#s01-nie", { scale: 1 }, { scale: 1.45, duration: .08, ease: "power4.out", immediateRender: false }, t - .03);
      tl.to("#s01-nie", { scale: 1, duration: .3, ease: "back.out(3)" }, t + .08);
      tl.fromTo("#s01-fl", { opacity: .6 }, { opacity: 0, duration: .2, immediateRender: false }, t);
      shake(t, 22);
""", 1)
# s02 – Browser-Spiel auf muscheltal.de + offene Schleife
S["s02"] = scene("s02", """
      <div id="s02-win" style="position:absolute;left:80px;right:80px;top:500px;height:860px;border-radius:34px;background:#fffaf0;box-shadow:0 18px 0 rgba(0,0,0,.28),0 0 70px rgba(95,232,255,.35);overflow:hidden">
        <div style="height:96px;background:#e9e2d3;display:flex;align-items:center;gap:14px;padding:0 24px">
          <i style="width:26px;height:26px;border-radius:50%;background:#ff5f57"></i><i style="width:26px;height:26px;border-radius:50%;background:#febc2e"></i><i style="width:26px;height:26px;border-radius:50%;background:#28c840"></i>
          <div style="flex:1;margin-left:14px;height:62px;border-radius:31px;background:#fff;display:flex;align-items:center;padding:0 24px;font:900 40px 'Lilita One',sans-serif;color:#2a1b12">🔒&nbsp;<span id="s02-url"></span><span id="s02-cur" style="color:#ff5aa8">|</span></div></div>
        <div style="position:absolute;left:0;right:0;top:96px;bottom:0;overflow:hidden"><img id="s02-img" src="assets/img/karte.jpg" style="width:100%;height:100%;object-fit:cover"></div>
      </div>
      <div class="pill" id="s02-a" style="left:90px;top:1300px;background:#5fe8ff">🌐 Browser-Spiel</div>
      <div class="pill" id="s02-b" style="right:90px;top:1300px;background:#ff5aa8;color:#fff">🏠 du wohnst hier</div>
      <div class="lbl" id="s02-q" style="top:1450px;font-size:110px;opacity:0">WIE ZIEHST<br>DU <span class="g">EIN?</span> 👀</div>
      <div class="pill" id="s02-e" style="left:50%;top:1700px;transform:translateX(-50%);background:#ffd23f;opacity:0">⏳ am Ende!</div>
""", """
      pop("#s02-win", 0, { scale: .8 }); kb("#s02-img", 1, 1.2);
      const url = "muscheltal.de", ue = document.querySelector("#s02-url"), uo = { n: 0 };
      tl.to(uo, { n: url.length, duration: .7, ease: "none", onUpdate: () => { ue.textContent = url.slice(0, Math.round(uo.n)); } }, at("L2", "muscheltal") - .1);
      tl.to("#s02-cur", { opacity: 0, duration: .25, yoyo: true, repeat: Math.max(1, Math.floor(D / .25) - 1), ease: "steps(1)" }, 0);
      pop("#s02-a", at("L2", "Browser"), { x: -80 }); bob("#s02-a", at("L2", "Browser"));
      pop("#s02-b", at("L2", "wohnst"), { x: 80 }); bob("#s02-b", at("L2", "wohnst"), 10, 1.3);
      pop("#s02-q", at("L3", "einziehst"), { scale: 1.6 });
      tl.to("#s02-q .g", { scale: 1.2, duration: .25, yoyo: true, repeat: 3 }, at("L3", "einziehst") + .3);
      pop("#s02-e", at("L3", "zeig")); shake(at("L3", "Ende"), 10);
""", 2)
# s03 – Erkunden: Karte mit Fähre + Moped, dann Palast/Strandbar/Turm
S["s03"] = scene("s03", """
      <svg class="abs" id="s03-m" style="left:0;top:500px" width="1080" height="1000" viewBox="0 0 1080 1000">
        <path id="s03-f" d="M260 420 C400 330 560 320 640 220 C700 150 820 150 900 200 M260 420 C330 560 500 620 640 680" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="26 20" stroke-linecap="round" opacity="0"/>
        <g id="s03-i1"><circle cx="260" cy="420" r="130" fill="#7ed957" stroke="#f3dca0" stroke-width="22"/><text x="260" y="420" text-anchor="middle" font-size="90">🏰</text></g>
        <g id="s03-i2"><circle cx="640" cy="680" r="150" fill="#a8d98a" stroke="#f3dca0" stroke-width="22"/><text x="640" y="700" text-anchor="middle" font-size="96">🥥</text></g>
        <g id="s03-i3"><circle cx="640" cy="220" r="70" fill="#f7cdb8" stroke="#d9a63a" stroke-width="12"/><text x="640" y="245" text-anchor="middle" font-size="64">🫧</text></g>
        <g id="s03-i4"><circle cx="900" cy="200" r="80" fill="#7ed957" stroke="#f3dca0" stroke-width="14"/><text x="900" y="225" text-anchor="middle" font-size="70">🌳</text></g>
        <text id="s03-boot" x="0" y="0" font-size="80" opacity="0">⛴️</text>
        <text id="s03-mo" x="120" y="470" font-size="80" opacity="0">🛵</text>
        <text id="s03-fig" x="200" y="380" font-size="84" opacity="0">🚶</text>
      </svg>
""", """
      ["#s03-i1","#s03-i2","#s03-i3","#s03-i4"].forEach((s,i) => { tl.fromTo(s, { opacity: 0, scale: .2, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .4, ease: "back.out(2)", immediateRender: i ? false : true }, Math.max(0, at("L4", "Inseln") - .5 + i*.12)); });
      tl.to(["#s03-i1","#s03-i2","#s03-i3","#s03-i4"], { y: -10, duration: .9, yoyo: true, repeat: 7, ease: "sine.inOut", stagger: .2 }, .6);
      pop("#s03-fig", at("L4", "Figur")); tl.to("#s03-fig", { attr: { x: 330 }, duration: 1.2, ease: "none" }, at("L4", "Figur"));
      tl.to("#s03-mo", { opacity: 1, duration: .1 }, at("L4", "Moped")); tl.fromTo("#s03-mo", { attr: { x: 60 } }, { attr: { x: 520 }, duration: 1.1, ease: "power1.in", immediateRender: false }, at("L4", "Moped"));
      tl.to("#s03-f", { opacity: .9, duration: .2 }, at("L4", "Fähre") - .1);
      tl.fromTo("#s03-f", { strokeDashoffset: 600 }, { strokeDashoffset: 0, duration: 1.6, ease: "none", immediateRender: false }, at("L4", "Fähre") - .1);
      const path = document.querySelector("#s03-f"), boot = document.querySelector("#s03-boot"), PL = path.getTotalLength() * .42, PP = [...Array(41).keys()].map(i => path.getPointAtLength(PL * i / 40)), bp = { t: 0 };
      tl.to(boot, { opacity: 1, duration: .15 }, at("L4", "Fähre"));
      tl.to(bp, { t: 1, duration: 1.8, ease: "power1.inOut", onUpdate: () => { const f = bp.t * 40, i = Math.min(39, Math.floor(f)), u = f - i, a = PP[i], b = PP[i + 1]; boot.setAttribute("x", a.x + (b.x - a.x) * u - 40); boot.setAttribute("y", a.y + (b.y - a.y) * u + 25); } }, at("L4", "Fähre"));
""", 3)
# s04 – Muscheln + Shop: Muschel dreht, Muscheln fliegen in den Shop, Kategorien hüpfen
S["s04"] = scene("s04", """
      <div class="lbl" id="s04-m" style="top:520px;font-size:230px">🐚</div>
      <div id="s04-fly"></div>
      <div class="card" id="s04-s" style="left:150px;right:150px;top:880px;height:520px;opacity:0"><img src="assets/img/inventar.jpg" style="object-position:50% 8%"></div>
      <div class="pill" id="s04-sh" style="left:50%;top:840px;transform:translateX(-50%);background:#ff5aa8;color:#fff;opacity:0">🛍️ SHOP</div>
      <div class="pill" id="s04-o" style="left:60px;top:1470px;opacity:0">👕 Outfits</div>
      <div class="pill" id="s04-f" style="left:380px;top:1600px;opacity:0;background:#5fe8ff">🛵 Fahrzeuge</div>
      <div class="pill" id="s04-d" style="right:60px;top:1470px;opacity:0;background:#7ef09a">🌸 Deko</div>
""", """
      pop("#s04-m", 0, { scale: .2 }); tl.to("#s04-m", { rotation: 360, duration: 1.4, ease: "power2.inOut" }, at("L5", "Muscheln") - .2); bob("#s04-m", .5, 16, 1);
      const fl = document.querySelector("#s04-fly"), r = rng(11);
      for (let i = 0; i < 10; i++) { const e = document.createElement("div"); e.textContent = "🐚"; e.style.cssText = "position:absolute;font-size:70px;left:" + (480 + (r() - .5) * 200) + "px;top:640px;opacity:0"; fl.appendChild(e);
        tl.fromTo(e, { opacity: 1, x: 0, y: 0, scale: 1 }, { x: (r() - .5) * 500, y: 420 + r() * 200, rotation: r() * 360, scale: .5, opacity: 0, duration: .9, ease: "power2.in", immediateRender: false }, at("L5", "Shop") - .1 + i * .06); }
      pop("#s04-s", at("L5", "Shop"), { y: 200, scale: .8 }); kb("#s04-s img", 1, 1.12);
      pop("#s04-sh", at("L5", "Shop") + .1); bob("#s04-sh", at("L5", "Shop"), 8, .8);
      [["#s04-o","Outfits"],["#s04-f","Fahrzeuge"],["#s04-d","Deko"]].forEach(([s,w],i) => { pop(s, at("L5", w), { scale: 1.8 }); bob(s, at("L5", w), 12, 1 + i * .15); });
""", 4)
# s05 – Was man alles macht: 8 Kacheln (ohne Zahlen), springen rein und wackeln
T = [("🎣","Angeln","L6","angeln"),("🧁","Backen","L6","backen"),("🎁","Geschenke","L6","Geschenke"),("🐾","Haustier","L7","Haustier"),
     ("🎮","Minispiele","L7","Minispiele"),("💼","Jobs","L8","Jobs"),("🏅","Erfolge","L8","Erfolge"),("🚪","Geheime Tür","L8","geheime")]
tiles = "".join(f'<div class="tile" id="s05-t{i}" style="left:{70 if i%2==0 else 570}px;top:{500+(i//2)*230}px"><span class="ic">{e}</span><span>{n}</span></div>' for i,(e,n,_,_) in enumerate(T))
S["s05"] = scene("s05", tiles + """
      <div id="s05-glow" style="position:absolute;left:540px;top:1170px;width:480px;height:240px;border-radius:40px;box-shadow:0 0 80px 20px #ffd23f;opacity:0"></div>
""", "".join(f"""
      pop("#s05-t{i}", at("{l}", "{w}"), {{ x: {-200 if i%2==0 else 200}, rotation: {-14 if i%2==0 else 14} }});
      tl.to("#s05-t{i} .ic", {{ rotation: 10, duration: .35, yoyo: true, repeat: Math.max(1, Math.floor((D - at("{l}", "{w}")) / .35) - 2), ease: "sine.inOut" }}, at("{l}", "{w}") + .4);""" for i,(_,_,l,w) in enumerate(T)) + """
      tl.fromTo("#s05-glow", { opacity: 0 }, { opacity: 1, duration: .3, yoyo: true, repeat: 3, immediateRender: false }, at("L8", "Tür"));
      shake(at("L8", "geheime"), 12);
""", 5)
# s06 – jeden Tag anders: Tag/Nacht-Scheibe, Event-Karten, Wunsch → Bau
S["s06"] = scene("s06", """
      <div id="s06-dial" style="position:absolute;left:340px;top:480px;width:400px;height:400px;border-radius:50%;background:conic-gradient(#ffd23f 0 50%, #1d2a5a 50% 100%);box-shadow:0 0 60px rgba(255,210,63,.5)"><span style="position:absolute;left:150px;top:30px;font-size:100px">☀️</span><span style="position:absolute;left:150px;top:270px;font-size:100px">🌙</span></div>
      <div class="lbl" id="s06-t" style="top:900px;font-size:110px;opacity:0">JEDEN TAG <span class="y">ANDERS</span></div>
      <div id="s06-ev" style="position:absolute;inset:0">
      <div class="pill" id="s06-e1" style="left:60px;top:1060px;opacity:0;background:#7ef09a">🍎 Markt</div>
      <div class="pill" id="s06-e2" style="left:380px;top:1060px;opacity:0;background:#ff5aa8;color:#fff">🎆 Feuerwerk</div>
      <div class="pill" id="s06-e3" style="right:60px;top:1060px;opacity:0;background:#5fe8ff">🎬 Kino</div>
      <div class="pill" id="s06-n" style="left:50%;top:1190px;transform:translateX(-50%);opacity:0">🆕 neue Sachen im Shop</div>
      </div>
      <div class="lbl" id="s06-ib" style="top:1010px;font-size:124px;white-space:nowrap;left:0;right:0;opacity:0">👑 <span class="y">IHR</span> BESTIMMT</div>
      <div class="pill" id="s06-k1" style="left:60px;top:1230px;font-size:58px;opacity:0;background:#fff">💬 Kommentare</div>
      <div class="pill" id="s06-k2" style="right:60px;top:1380px;font-size:58px;opacity:0;background:#ffd23f">🗳️ Abstimmungen</div>
      <div class="pill" id="s06-k3" style="left:25%;top:1530px;font-size:58px;transform:translateX(-50%);opacity:0;background:#7ef09a">🎉 Events</div>
""", """
      pop("#s06-dial", 0, { scale: .3 }); tl.to("#s06-dial", { rotation: 720, duration: D, ease: "none" }, 0);
      pop("#s06-t", at("L9", "verändert"), { scale: 1.6 }); tl.to("#s06-t .y", { scale: 1.2, duration: .2, yoyo: true, repeat: 1 }, at("L9", "Tag"));
      [["#s06-e1","Markt"],["#s06-e2","Feuerwerk"],["#s06-e3","Kino"]].forEach(([s,w],i) => { pop(s, at("L10", w), { y: -120, rotation: (i - 1) * 20 }); bob(s, at("L10", w), 10, 1 + i * .2); });
      pop("#s06-n", at("L10", "neue"), { scale: 1.8 });
      tl.to(["#s06-dial","#s06-t"], { opacity: 0, scale: .6, duration: .3, ease: "power2.in" }, line("L11")[0] - .1);
      tl.to("#s06-ev", { y: -420, duration: .45, ease: "power2.inOut" }, line("L11")[0] - .05);
      pop("#s06-ib", at("L11", "bestimmt"), { scale: 2.2 }); shake(at("L11", "bestimmt"), 16);
      tl.to("#s06-ib .y", { scale: 1.25, duration: .25, yoyo: true, repeat: 5 }, at("L11", "bestimmt") + .3);
      [["#s06-k1","Kommentaren"],["#s06-k2","Abstimmungen"],["#s06-k3","Events"]].forEach(([s,w],i) => { pop(s, at("L11", w), { y: 150, rotation: (i - 1) * 18 }); bob(s, at("L11", w), 12, 1 + i * .2); });
""", 6)
# s07 – Geheimnis Weltenbaum
S["s07"] = scene("s07", """
      <div class="card" id="s07-w" style="left:110px;right:110px;top:520px;height:820px"><img src="assets/img/wb.jpg"></div>
      <div id="s07-q"></div>
      <div class="lbl" id="s07-x" style="top:1400px;font-size:150px;opacity:0"><span class="r">???</span></div>
      <div class="stamp" id="s07-s" style="left:150px;top:1580px;font-size:96px">KEINER WEISS ES</div>
""", """
      pop("#s07-w", 0, { scale: .85 }); kb("#s07-w img", 1.05, 1.35);
      const qq = document.querySelector("#s07-q"), r = rng(5);
      for (let i = 0; i < 9; i++) { const e = document.createElement("div"); e.textContent = i % 3 ? "✨" : "❓"; e.setAttribute("data-layout-ignore", ""); e.style.cssText = "position:absolute;font-size:" + (60 + r() * 50) + "px;left:" + (160 + r() * 700) + "px;top:" + (600 + r() * 600) + "px;opacity:0"; qq.appendChild(e);
        tl.fromTo(e, { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .3, immediateRender: false }, at("L12", "Baum") + i * .12);
        tl.to(e, { y: -60, duration: 1, yoyo: true, repeat: 3, ease: "sine.inOut" }, at("L12", "Baum") + .3 + i * .12); }
      pop("#s07-x", at("L12", "kann"), { scale: 2.2 }); tl.to("#s07-x", { scale: 1.15, duration: .25, yoyo: true, repeat: 5 }, at("L12", "kann") + .4);
      tl.fromTo("#s07-s", { opacity: 0, scale: 2.4, rotation: -20 }, { opacity: 1, scale: 1, rotation: -9, duration: .22, ease: "power4.in", immediateRender: false }, at("L12", "keiner") - .05);
      shake(at("L12", "keiner") + .17, 18);
""", 7)
# s08 – Auflösung: So ziehst du ein (3 Schritte) + großes Spiel
S["s08"] = scene("s08", """
      <div class="lbl" id="s08-t" style="top:500px;font-size:120px;opacity:0">SO ZIEHST DU <span class="g">EIN!</span></div>
      <div class="step" id="s08-1" style="top:700px"><span class="n">1</span><span>❤️ Folg <span style="color:#ff5aa8">@muscheltal</span></span></div>
      <div class="card" id="s08-h" style="left:150px;right:150px;top:880px;height:420px;opacity:0"><img src="assets/img/huette.jpg"></div>
      <div class="pill" id="s08-n" style="left:50%;top:1240px;transform:translateX(-50%);background:#fff;font-size:56px;opacity:0">🏠 DEIN NAME</div>
      <div class="step" id="s08-3" style="top:1370px"><span class="n">2</span><span>🌐 muscheltal<span style="color:#ff5aa8">.de</span></span></div>
      <div class="bar" id="s08-b" style="top:1560px;opacity:0"><i id="s08-bi"></i></div>
      <div class="lbl" id="s08-g" style="top:1670px;font-size:96px;opacity:0">🎮 <span class="y">GROSSES SPIEL</span> bei 1.000!</div>
      <div id="s08-k"></div>
""", """
      pop("#s08-t", at("L13", "ein"), { scale: 1.8 }); tl.to("#s08-t .g", { scale: 1.2, duration: .25, yoyo: true, repeat: 3 }, at("L13", "ein") + .3);
      pop("#s08-1", at("L14", "Folg"), { x: -250 }); bob("#s08-1", at("L14", "Folg"), 8, 1.2);
      pop("#s08-h", at("L14", "Hütte"), { scale: .6 }); kb("#s08-h img", 1, 1.18);
      pop("#s08-n", at("L14", "Namen"), { scale: 2.2 }); tl.to("#s08-n", { scale: 1.1, duration: .3, yoyo: true, repeat: 7 }, at("L14", "Namen") + .4);
      pop("#s08-3", at("L15", "muscheltal"), { x: 250 });
      tl.to("#s08-b", { opacity: 1, duration: .15 }, at("L15", "Bewohnern") - .2);
      tl.fromTo("#s08-bi", { width: "0%" }, { width: "100%", duration: .9, ease: "power2.in", immediateRender: false }, at("L15", "Bewohnern") - .2);
      pop("#s08-g", at("L15", "startet"), { scale: 2 }); shake(at("L15", "startet"), 18);
      const kk = document.querySelector("#s08-k"), r = rng(3);
      for (let i = 0; i < 24; i++) { const e = document.createElement("div"); e.style.cssText = "position:absolute;left:540px;top:1600px;width:22px;height:30px;border-radius:5px;opacity:0;background:" + ["#ffd23f","#ff5aa8","#5fe8ff","#7ef09a"][i % 4]; kk.appendChild(e);
        tl.fromTo(e, { opacity: 1, x: 0, y: 0, rotation: 0 }, { x: (r() - .5) * 1000, y: -400 - r() * 700, rotation: r() * 720, duration: 1.4, ease: "power2.out", immediateRender: false }, at("L15", "startet") + .05);
        tl.to(e, { y: "+=900", opacity: 0, duration: 1.2, ease: "power1.in" }, at("L15", "startet") + 1.45); }
""", 8)

for f in D.glob("s*.html"):
    f.unlink()
for k, v in S.items():
    (D / f"{k}.html").write_text(v)
print("Szenen:", ", ".join(S))
