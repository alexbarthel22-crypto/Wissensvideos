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
.gpf { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:0; }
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
# s01 – HOOK (v4): hochwertiger Hintergrund – dieselbe Spielwelt wechselt Tag → Nacht → Regen → Schnee (Echtzeit), LIVE-Plakette, Feature-Chips
S["s01"] = scene("s01", """
      <div id="s01-bgw" style="position:absolute;left:-60px;right:-60px;top:-60px;bottom:-60px">
        <img id="s01-w0" src="assets/img/wx_tag.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
        <img id="s01-w1" src="assets/img/wx_nacht.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0">
        <img id="s01-w2" src="assets/img/wx_regen.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0">
        <img id="s01-w3" src="assets/img/wx_schnee.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0">
      </div>
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,16,40,.92) 0%,rgba(8,16,40,.55) 30%,rgba(8,16,40,.05) 52%,rgba(8,16,40,.15) 72%,rgba(8,16,40,.85) 100%)"></div>
      <div style="position:absolute;inset:0;box-shadow:inset 0 0 220px 60px rgba(0,0,0,.55)"></div>
      <div id="s01-ray" style="position:absolute;left:-500px;top:-400px;width:2080px;height:2080px;mix-blend-mode:screen;background:conic-gradient(from 0deg, transparent 0 20deg, rgba(255,90,168,.18) 20deg 28deg, transparent 28deg 64deg, rgba(95,232,255,.16) 64deg 72deg, transparent 72deg 112deg, rgba(255,210,63,.16) 112deg 120deg, transparent 120deg 360deg);border-radius:50%"></div>
      <div class="pill" id="s01-live" style="left:0;right:0;margin:0 auto;width:fit-content;top:230px;background:rgba(8,16,40,.85);color:#fff;border:4px solid #ff4b5c;font-size:40px"><span id="s01-dot" style="display:inline-block;width:22px;height:22px;border-radius:50%;background:#ff4b5c;margin-right:12px;vertical-align:middle"></span>LIVE · <span id="s01-wl">☀️ TAG</span></div>
      <div class="lbl" id="s01-w" style="top:330px;font-size:190px"><span class="r" style="display:inline-block;text-shadow:0 0 70px rgba(255,75,92,.85)">STOPP!</span></div>
      <div class="lbl" style="top:560px;font-size:84px;white-space:nowrap;left:0;right:0">DAS GAB'S AUF <span class="p">TIKTOK</span></div>
      <div class="lbl" style="top:675px;font-size:80px;white-space:nowrap;left:0;right:0"><span class="g" id="s01-gg" style="display:inline-block;font-size:104px;text-shadow:0 0 60px rgba(126,240,154,.8)">NOCH NIE! 🤯</span></div>
      <div class="lbl" style="top:805px;font-size:64px;white-space:nowrap;left:0;right:0">EIN SPIEL, IN DEM <span class="y" id="s01-bd" style="display:inline-block;text-shadow:0 0 50px rgba(255,210,63,.85)">DU WOHNST!</span></div>
      <div id="s01-ph" style="position:absolute;left:340px;width:400px;top:940px;height:720px;border-radius:64px;border:14px solid #111;background:#111;box-shadow:0 0 0 5px #666, 0 40px 90px rgba(0,0,0,.65), 0 0 140px rgba(95,232,255,.45);overflow:hidden">
        <img id="s01-pi" src="assets/img/palast.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
        <div style="position:absolute;left:0;right:0;top:0;height:70px;background:linear-gradient(#000a,transparent)"></div>
        <div style="position:absolute;left:22px;bottom:30px;font:900 36px 'Lilita One',sans-serif;color:#fff;-webkit-text-stroke:8px #000;paint-order:stroke fill">@muscheltal</div>
      </div>
      <div class="pill" id="s01-c1" style="left:85px;top:960px;background:#5fe8ff;font-size:44px">🎮 Browser-Spiel</div>
      <div class="pill" id="s01-c2" style="right:85px;top:1160px;background:#ffd23f;font-size:44px">🌦️ echtes Wetter</div>
      <div class="pill" id="s01-c3" style="left:85px;top:1370px;background:#ff5aa8;color:#fff;font-size:44px">🌙 Tag &amp; Nacht</div>
      <div class="pill" id="s01-c4" style="right:85px;top:1530px;background:#7ef09a;font-size:44px">👑 ihr bestimmt</div>
      <div id="s01-sp"></div>
      <div id="s01-al" style="position:absolute;inset:0;pointer-events:none"><div style="position:absolute;inset:0;box-shadow:inset 0 0 160px 50px rgba(255,30,50,.75)"></div><div style="position:absolute;left:64px;right:64px;top:64px;bottom:64px;border-radius:70px;border:14px solid rgba(255,45,65,.95);box-shadow:0 0 50px 14px rgba(255,30,50,.9), inset 0 0 70px 18px rgba(255,30,50,.75)"></div></div>
      <div id="s01-fl" style="position:absolute;inset:0;background:#fff;opacity:0"></div>
""", """
      tl.fromTo("#s01-bgw", { scale: 1.02 }, { scale: 1.16, duration: D, ease: "none" }, 0);
      kb("#s01-pi", 1, 1.3);
      const W = ["☀️ TAG", "🌙 NACHT", "🌧️ REGEN", "❄️ SCHNEE"], wl = document.querySelector("#s01-wl"), seg = Math.max(.45, (D - .2) / 4);
      for (let k = 1; k < 4; k++) { tl.to("#s01-w" + k, { opacity: 1, duration: .18, ease: "none" }, k * seg); tl.call(() => {}, null, k * seg);
        const ws = { v: 0 }; tl.to(ws, { v: 1, duration: .01, onUpdate: () => { wl.textContent = W[k]; } , onReverseComplete: () => { wl.textContent = W[k - 1]; } }, k * seg); }
      tl.to("#s01-dot", { opacity: .2, duration: .3, yoyo: true, repeat: Math.max(1, Math.floor(D / .3) - 1), ease: "steps(1)" }, 0);
      tl.fromTo("#s01-ray", { rotation: 0 }, { rotation: 70, duration: D, ease: "none" }, 0);
      tl.fromTo("#s01-ph", { y: 0, rotation: -3 }, { y: -24, rotation: 3, duration: D / 2, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-w", { scale: 1 }, { scale: 1.08, duration: .22, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0); shake(.05, 14);
      tl.fromTo("#s01-w span", { textShadow: "0 0 20px rgba(255,75,92,.5)", color: "#ff4b5c" }, { textShadow: "0 0 90px rgba(255,90,100,1), 0 0 30px #fff", color: "#ff8a95", duration: .25, yoyo: true, repeat: Math.max(1, Math.floor(D / .25) - 1), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-al", { opacity: 1 }, { opacity: .25, duration: .25, yoyo: true, repeat: Math.max(1, Math.floor(D / .25) - 1), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-gg", { scale: 1 }, { scale: 1.08, duration: .12, ease: "power4.out", immediateRender: false }, at("L1", "NIE") - .05);
      tl.to("#s01-gg", { scale: 1, duration: .35, ease: "back.out(3)" }, at("L1", "NIE") + .1); shake(at("L1", "NIE"), 16);
      tl.fromTo("#s01-bd", { scale: 1 }, { scale: 1.1, duration: .12, ease: "power4.out", immediateRender: false }, at("L1", "DU") - .05);
      tl.to("#s01-bd", { scale: 1, duration: .35, ease: "back.out(3)" }, at("L1", "DU") + .1);
      tl.fromTo("#s01-fl", { opacity: .5 }, { opacity: 0, duration: .2, immediateRender: false }, at("L1", "DU"));
      ["#s01-c1","#s01-c2","#s01-c3","#s01-c4"].forEach((c, i) => { const t0 = i === 0 ? 0 : .35 + i * .5;
        tl.fromTo(c, { opacity: i === 0 ? 1 : 0, scale: i === 0 ? 1 : .2, x: i === 0 ? 0 : (i % 2 ? 200 : -200), rotation: i % 2 ? 12 : -12 }, { opacity: 1, scale: 1, x: 0, rotation: i % 2 ? 3 : -3, duration: .3, ease: "back.out(2.6)", immediateRender: true }, t0);
        tl.to(c, { y: -12, duration: .45, yoyo: true, repeat: Math.max(1, Math.floor((D - t0) / .45) - 2), ease: "sine.inOut" }, t0 + .3); });/* nacheinander: 1. ab Bild 0, dann alle 0,5 s */
      const sp = document.querySelector("#s01-sp"), r = rng(9);
      for (let i = 0; i < 16; i++) { const e = document.createElement("div"); e.setAttribute("data-layout-ignore", ""); e.textContent = ["✨","⭐","✨","💫"][i % 4]; e.style.cssText = "position:absolute;font-size:" + (30 + r() * 34) + "px;left:" + (r() * 1000) + "px;top:" + (750 + r() * 1000) + "px;opacity:0"; sp.appendChild(e);
        tl.fromTo(e, { opacity: 0, scale: .2 }, { opacity: 1, scale: 1, duration: .25, yoyo: true, repeat: 1, immediateRender: false }, (i * .15) % (D - .4)); }
""", 1)
# s02 – Browser-Spiel auf muscheltal.de (hochwertig: Kamerafahrt über die Karte, 3D-Fenster, Lichtschimmer, Community-Bubbles)
S["s02"] = scene("s02", """
      <div id="s02-bgk" style="position:absolute;left:-200px;right:-200px;top:-200px;bottom:-200px;opacity:0"><img src="assets/img/karte_alle.jpg" style="width:100%;height:100%;object-fit:cover;filter:blur(6px) saturate(1.2) brightness(.55)"></div>
      <div style="position:absolute;inset:0;background:radial-gradient(800px 700px at 50% 45%,rgba(11,26,58,0) 0%,rgba(11,26,58,.75) 100%)"></div>
      <div id="s02-pv" style="position:absolute;left:50px;right:50px;top:470px;height:820px;perspective:1600px">
      <div id="s02-win" style="position:absolute;inset:0;border-radius:34px;background:#fffaf0;box-shadow:0 30px 60px rgba(0,0,0,.45),0 0 0 6px rgba(255,255,255,.9),0 0 90px rgba(95,232,255,.55);overflow:hidden;transform-origin:50% 100%">
        <div style="height:90px;background:linear-gradient(#f3ecdd,#e2d8c3);display:flex;align-items:center;gap:14px;padding:0 24px">
          <i style="width:24px;height:24px;border-radius:50%;background:#ff5f57"></i><i style="width:24px;height:24px;border-radius:50%;background:#febc2e"></i><i style="width:24px;height:24px;border-radius:50%;background:#28c840"></i>
          <div style="flex:1;margin-left:14px;height:58px;border-radius:29px;background:#fff;display:flex;align-items:center;padding:0 24px;font:900 38px 'Lilita One',sans-serif;color:#2a1b12;box-shadow:inset 0 2px 4px rgba(0,0,0,.12)">🔒&nbsp;<span id="s02-url"></span><span id="s02-cur" style="color:#ff5aa8">|</span></div></div>
        <div id="s02-vp" style="position:absolute;left:0;right:0;top:90px;bottom:0;overflow:hidden;background:#1fa3c4">
          <img id="s02-img" src="assets/img/karte_alle.jpg" style="position:absolute;left:0;top:0;width:1640px;height:1848px;transform-origin:0 0">
          <div id="s02-bub"></div>
          <div style="position:absolute;inset:0;box-shadow:inset 0 0 60px rgba(0,30,60,.35)"></div>
        </div>
        <div id="s02-sh" style="position:absolute;top:-20%;bottom:-20%;width:160px;left:-300px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:rotate(18deg)"></div>
      </div></div>
      <div class="pill" id="s02-a" style="left:50px;top:1330px;background:#5fe8ff">🌐 Browser-Spiel</div>
      <div class="pill" id="s02-b" style="right:50px;top:1330px;background:#ff5aa8;color:#fff">👥 Community-Spiel</div>
      <div class="lbl" id="s02-q" style="top:1450px;font-size:70px;opacity:0">WIE DU <span class="g">EINZIEHST</span><br>&amp; <span class="g">MITSPIELST</span> 👀</div>
      <div class="pill" id="s02-e" style="left:0;right:0;margin:0 auto;width:fit-content;top:1620px;background:#ffd23f;opacity:0;font-size:42px">⏳ am Ende!</div>
""", """
      tl.fromTo("#s02-bgk", { opacity: 0, scale: 1.1 }, { opacity: 1, scale: 1.25, duration: D, ease: "none" }, 0);
      tl.fromTo("#s02-win", { rotationX: 28, y: 160, scale: .82, opacity: 0 }, { rotationX: 0, y: 0, scale: 1, opacity: 1, duration: .6, ease: "power3.out" }, 0);
      tl.to("#s02-pv", { y: -8, duration: 1.2, yoyo: true, repeat: Math.max(1, Math.floor(D / 1.2) - 1), ease: "sine.inOut" }, .6);
      // Kamerafahrt in der Karte: Haupt-Insel nah → rauszoomen → Kokos-Küste → alle Inseln
      const im = "#s02-img";
      tl.fromTo(im, { scale: .95, x: -180, y: -480 }, { scale: .72, x: -110, y: -330, duration: 1.6, ease: "power2.inOut" }, 0);
      tl.to(im, { scale: .68, x: -130, y: -500, duration: 1.8, ease: "power2.inOut" }, 1.6);
      tl.to(im, { scale: .61, x: -10, y: -260, duration: Math.max(1, D - 3.4), ease: "sine.inOut" }, 3.4);
      tl.fromTo("#s02-sh", { x: 0 }, { x: 1500, duration: .9, ease: "power2.inOut", immediateRender: false }, at("L2", "muscheltal") + .3);
      tl.fromTo("#s02-sh", { x: 0 }, { x: 1500, duration: .9, ease: "power2.inOut", immediateRender: false }, .55);
      const url = "muscheltal.de", ue = document.querySelector("#s02-url"), uo = { n: 0 };
      tl.to(uo, { n: url.length, duration: .7, ease: "none", onUpdate: () => { ue.textContent = url.slice(0, Math.round(uo.n)); } }, at("L2", "muscheltal") - .1);
      tl.to("#s02-cur", { opacity: 0, duration: .25, yoyo: true, repeat: Math.max(1, Math.floor(D / .25) - 1), ease: "steps(1)" }, 0);
      // Community: Sprechblasen ploppen über den Inseln auf
      const bb = document.querySelector("#s02-bub"), r = rng(31), TX = ["👋 Hi!", "❤️", "💬 lol", "🎉", "🐚 +5", "👀", "🔥", "✨ wow"];
      for (let i = 0; i < 10; i++) { const e = document.createElement("div"); e.setAttribute("data-layout-ignore", ""); e.textContent = TX[i % TX.length];
        e.style.cssText = "position:absolute;padding:6px 16px 10px;border-radius:22px;background:#fff;border:3px solid #2a1b12;box-shadow:0 5px 0 rgba(0,0,0,.25);font:400 34px 'Lilita One',sans-serif;color:#2a1b12;white-space:nowrap;left:" + (60 + r() * 760) + "px;top:" + (80 + r() * 560) + "px;opacity:0"; bb.appendChild(e);
        const t0 = at("L2", "Community") - .3 + i * .22;
        tl.fromTo(e, { opacity: 0, scale: .2, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: .25, ease: "back.out(3)", immediateRender: false }, t0);
        tl.to(e, { y: -50, opacity: 0, duration: .5, ease: "power1.in" }, t0 + 1.1); }
      pop("#s02-a", at("L2", "Browser"), { x: -80 }); bob("#s02-a", at("L2", "Browser"));
      pop("#s02-b", at("L2", "Community"), { x: 80 }); bob("#s02-b", at("L2", "Community"), 10, 1.3);
      pop("#s02-q", at("L3", "einziehst"), { scale: 1.6 });
      tl.to("#s02-q .g", { scale: 1.15, duration: .25, yoyo: true, repeat: 3 }, at("L3", "einziehst") + .3);
      pop("#s02-e", at("L3", "zeig")); shake(at("L3", "Ende"), 10);
""", 2)
# s02b – Frage „Was ist Muschel-Tal eigentlich?“
S["s02b"] = scene("s02b", """
      <div class="card" id="s02b-k" style="left:120px;right:120px;top:560px;height:780px;opacity:.35"><img src="assets/img/haupt.jpg" style="filter:blur(3px)"></div>
      <div class="lbl" id="s02b-q" style="top:1380px;font-size:300px"><span class="y">?</span></div>
      <div id="s02b-qq"></div>
""", """
      pop("#s02b-k", 0, { scale: .9 }); kb("#s02b-k img", 1, 1.2);
      pop("#s02b-q", at("L3q", "eigentlich"), { scale: 2.4, rotation: -30 }); tl.to("#s02b-q", { rotation: 12, duration: .25, yoyo: true, repeat: 5, ease: "sine.inOut" }, at("L3q", "eigentlich") + .3);
      const qq = document.querySelector("#s02b-qq"), r = rng(21);
      for (let i = 0; i < 8; i++) { const e = document.createElement("div"); e.setAttribute("data-layout-ignore", ""); e.textContent = "?"; e.style.cssText = "position:absolute;font:400 " + (70 + r() * 70) + "px 'Lilita One',sans-serif;color:" + ["#ffd23f","#ff5aa8","#5fe8ff","#7ef09a"][i % 4] + ";left:" + (100 + r() * 820) + "px;top:" + (600 + r() * 700) + "px;opacity:0"; qq.appendChild(e);
        tl.fromTo(e, { opacity: 0, scale: .2, rotation: (r() - .5) * 60 }, { opacity: 1, scale: 1, rotation: 0, duration: .3, ease: "back.out(2)", immediateRender: false }, .05 + i * .1); tl.to(e, { y: -40, duration: .6, yoyo: true, repeat: 2, ease: "sine.inOut" }, .4 + i * .1); }
""", 22)
# s03 – echte Spielszenen: Figur läuft, Moped, Fähre (Bildfolge aus dem Spiel, 20 Bilder/s) im Handy-Rahmen
NA, NB, NC = 56, 24, 20
GP = "".join(f'<img class="gpf" id="s03-{k}{n:03d}" src="assets/img/gp/{k}{n:03d}.jpg">' for k, N in (("a", NA), ("b", NB), ("c", NC)) for n in range(1, N + 1))
S["s03"] = scene("s03", """
      <div id="s03-ph" style="position:absolute;left:215px;width:650px;top:470px;height:1000px;border-radius:70px;border:16px solid #111;background:#111;box-shadow:0 0 0 6px #555,0 40px 90px rgba(0,0,0,.55),0 0 120px rgba(95,232,255,.45);overflow:hidden">
        """ + GP + """
        <div style="position:absolute;inset:0;box-shadow:inset 0 0 50px rgba(0,0,0,.35)"></div>
      </div>
      <div class="pill" id="s03-m1" style="left:40px;top:560px;background:#7ef09a;font-size:52px;opacity:0">🚶 Laufen</div>
      <div class="pill" id="s03-m2" style="right:40px;top:860px;background:#ffd23f;font-size:52px;opacity:0">🛵 Moped</div>
      <div class="pill" id="s03-m3" style="left:40px;top:1160px;background:#5fe8ff;font-size:52px;opacity:0">⛴️ Fähre</div>
""", """
      tl.fromTo("#s03-ph", { rotationY: -25, scale: .8, opacity: 0, x: 120 }, { rotationY: 0, scale: 1, opacity: 1, x: 0, duration: .45, ease: "power3.out" }, 0);
      tl.to("#s03-ph", { y: -14, rotation: 1.5, duration: 1, yoyo: true, repeat: Math.max(1, Math.floor(D / 1) - 1), ease: "sine.inOut" }, .45);
      const seg = (k, N, t0, t1) => { for (let n = 1; n <= N; n++) { const t = t0 + (n - 1) / 20; if (t >= t1) break; const id = "#s03-" + k + String(n).padStart(3, "0"), te = Math.min(t1, t0 + n / 20); tl.set(id, { opacity: 1 }, t); if (n < N && te < t1) tl.set(id, { opacity: 0 }, te); else tl.set(id, { opacity: 0 }, t1); } };
      const tM = at("L4", "Moped") - .1, tF = at("L4", "Fähre") - .15;
      seg("a", 56, 0, tM); seg("b", 24, tM, tF); seg("c", 20, tF, D + .1);
      tl.fromTo("#s03-ph", { filter: "brightness(1.8)" }, { filter: "brightness(1)", duration: .2, immediateRender: false }, tM);
      tl.fromTo("#s03-ph", { filter: "brightness(1.8)" }, { filter: "brightness(1)", duration: .2, immediateRender: false }, tF);
      pop("#s03-m1", at("L4", "läufst"), { x: -150, rotation: -12 }); bob("#s03-m1", at("L4", "läufst"), 10, 1);
      pop("#s03-m2", at("L4", "Moped"), { x: 150, rotation: 12 }); bob("#s03-m2", at("L4", "Moped"), 10, 1);
      pop("#s03-m3", at("L4", "Fähre"), { x: -150, rotation: -12 });
""", 3)
# s04 – Muscheln + Shop: Muschel dreht, Muscheln fliegen in den Shop, Kategorien hüpfen
S["s04"] = scene("s04", """
      <div class="lbl" id="s04-m" style="top:520px;font-size:230px">🐚</div>
      <div id="s04-fly"></div>
      <div class="card" id="s04-s" style="left:150px;right:150px;top:880px;height:520px;opacity:0"><img src="assets/img/inventar.jpg" style="object-position:50% 8%"></div>
      <div class="pill" id="s04-sh" style="left:0;right:0;margin:0 auto;width:fit-content;top:770px;background:#ff5aa8;color:#fff;opacity:0">🛍️ SHOP</div>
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
     ("🎮","Minispiele","L7","Minispiele"),("💼","Jobs","L8","Jobs"),("🏅","Erfolge","L8","Erfolge"),("🤫","Geheimnisse","L8","Geheimnisse")]
T7 = T[:7]
tiles = "".join(f'<div class="tile" id="s05-t{i}" style="left:{70 if i%2==0 else 570}px;top:{500+(i//2)*230}px"><span class="ic">{e}</span><span>{n}</span></div>' for i,(e,n,_,_) in enumerate(T7))
tiles += '<div class="tile" id="s05-t7" style="left:570px;top:1190px;justify-content:center;background:linear-gradient(135deg,#7a3dff,#ff5aa8);color:#fff;font-size:58px;box-shadow:0 10px 0 rgba(0,0,0,.3),0 0 50px rgba(255,90,168,.7);border:5px solid #ffd23f">GEHEIMNISSE</div>'

S["s05"] = scene("s05", tiles + """
      <div id="s05-glow" style="position:absolute;left:570px;top:1190px;width:440px;height:200px;border-radius:34px;box-shadow:0 0 90px 24px #ff5aa8;opacity:0"></div>
""", "".join(f"""
      pop("#s05-t{i}", at("{l}", "{w}"), {{ x: {-200 if i%2==0 else 200}, rotation: {0 if i==7 else (-14 if i%2==0 else 14)} }});
      if ({i} < 7) tl.to("#s05-t{i} .ic", {{ rotation: 10, duration: .35, yoyo: true, repeat: Math.max(1, Math.floor((D - at("{l}", "{w}")) / .35) - 2), ease: "sine.inOut" }}, at("{l}", "{w}") + .4);""" for i,(_,_,l,w) in enumerate(T)) + """
      tl.fromTo("#s05-glow", { opacity: 0 }, { opacity: 1, duration: .3, yoyo: true, repeat: 5, immediateRender: false }, at("L8", "Geheimnisse") + .2); tl.to("#s05-t7", { scale: 1.08, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut" }, at("L8", "Geheimnisse") + .4);
      shake(at("L8", "Geheimnisse"), 12);
""", 5)
# s06 – jeden Tag anders: Tag/Nacht-Scheibe, Event-Karten, Wunsch → Bau
S["s06"] = scene("s06", """
      <div id="s06-grid" style="position:absolute;left:90px;right:90px;top:500px;height:500px">
        <div class="card" id="s06-g0" style="left:0;top:0;width:440px;height:230px;opacity:0"><img src="assets/img/wx_tag.jpg"></div>
        <div class="card" id="s06-g1" style="right:0;top:0;width:440px;height:230px;opacity:0"><img src="assets/img/wx_nacht.jpg"></div>
        <div class="card" id="s06-g2" style="left:0;top:262px;width:440px;height:230px;opacity:0"><img src="assets/img/wx_regen.jpg"></div>
        <div class="card" id="s06-g3" style="right:0;top:262px;width:440px;height:230px;opacity:0"><img src="assets/img/wx_schnee.jpg"></div>
        <div class="pill" id="s06-l0" style="left:12px;top:150px;font-size:38px;opacity:0">☀️ Tag</div>
        <div class="pill" id="s06-l1" style="right:12px;top:150px;font-size:38px;opacity:0;background:#1d2a5a;color:#fff">🌙 Nacht</div>
        <div class="pill" id="s06-l2" style="left:12px;top:412px;font-size:38px;opacity:0;background:#5fe8ff">🌧️ Regen</div>
        <div class="pill" id="s06-l3" style="right:12px;top:412px;font-size:38px;opacity:0;background:#fff">❄️ Schnee</div>
      </div>
      <div class="lbl" id="s06-t" style="top:1020px;font-size:120px;opacity:0">⏱️ <span class="y">ECHTZEIT</span></div>
      <div id="s06-ev" style="position:absolute;inset:0">
      <div class="pill" id="s06-e1" style="left:60px;top:1200px;opacity:0;background:#7ef09a">🍎 Markt</div>
      <div class="pill" id="s06-e2" style="left:380px;top:1200px;opacity:0;background:#ff5aa8;color:#fff">🎆 Feuerwerk</div>
      <div class="pill" id="s06-e3" style="right:60px;top:1200px;opacity:0;background:#5fe8ff">🎬 Kino</div>
      <div class="pill" id="s06-vm" style="left:0;right:0;margin:0 auto;width:fit-content;top:1330px;opacity:0;background:#fff">➕ noch viele mehr</div>
      <div class="pill" id="s06-n" style="left:0;right:0;margin:0 auto;width:fit-content;top:1460px;opacity:0">🆕 neue Sachen im Shop</div>
      </div>
      <div class="pill" id="s06-tt" style="left:0;right:0;margin:0 auto;width:fit-content;top:930px;background:#111;color:#fff;border:5px solid #25f4ee;box-shadow:6px 6px 0 #fe2c55;font-size:52px;opacity:0">🎵 gestaltet auf TikTok</div>
      <div class="lbl" id="s06-ib" style="top:1080px;font-size:124px;white-space:nowrap;left:0;right:0;opacity:0">👑 <span class="y">IHR</span> BESTIMMT</div>
      <div class="pill" id="s06-k1" style="left:60px;top:1270px;font-size:58px;opacity:0;background:#fff">💬 Kommentare</div>
      <div class="pill" id="s06-k2" style="right:60px;top:1410px;font-size:58px;opacity:0;background:#ffd23f">🗳️ Abstimmungen</div>
      <div class="pill" id="s06-k3" style="left:0;right:0;margin:0 auto;width:fit-content;top:1550px;font-size:58px;opacity:0;background:#7ef09a">🎉 Events</div>
""", """
      pop("#s06-g0", at("L9", "Tag"), { x: -120 }); pop("#s06-l0", at("L9", "Tag") + .1);
      pop("#s06-t", at("L9", "Echtzeit"), { scale: 1.8 }); tl.to("#s06-t .y", { scale: 1.2, duration: .25, yoyo: true, repeat: 3 }, at("L9", "Echtzeit") + .3); shake(at("L9", "Echtzeit"), 12);
      pop("#s06-g2", at("L9", "Wetter"), { y: 120 }); pop("#s06-l2", at("L9", "Wetter") + .1);
      pop("#s06-g3", at("L9", "Wetter") + .25, { x: 120 }); pop("#s06-l3", at("L9", "Wetter") + .35);
      pop("#s06-g1", at("L9", "Nacht"), { x: 120 }); pop("#s06-l1", at("L9", "Nacht") + .1);
      ["#s06-g0","#s06-g1","#s06-g2","#s06-g3"].forEach((g, i) => kb(g + " img", 1, 1.25));
      [["#s06-e1","Markt"],["#s06-e2","Feuerwerk"],["#s06-e3","Kino"]].forEach(([s,w],i) => { pop(s, at("L10", w), { y: -120, rotation: (i - 1) * 20 }); bob(s, at("L10", w), 10, 1 + i * .2); });
      pop("#s06-vm", at("L10", "viele"), { scale: 1.8 }); bob("#s06-vm", at("L10", "viele"), 10, 1.1);
      pop("#s06-n", at("L10", "neue"), { scale: 1.8 });
      tl.to(["#s06-grid","#s06-t"], { opacity: 0, scale: .6, duration: .3, ease: "power2.in" }, line("L11")[0] - .1);
      tl.to("#s06-ev", { y: -640, duration: .45, ease: "power2.inOut" }, line("L11")[0] - .05);
      pop("#s06-tt", at("L11", "TikTok"), { scale: 1.8 }); bob("#s06-tt", at("L11", "TikTok"), 10, 1);
      pop("#s06-ib", at("L11", "bestimmt"), { scale: 2.2 }); shake(at("L11", "bestimmt"), 16);
      tl.to("#s06-ib .y", { scale: 1.25, duration: .25, yoyo: true, repeat: 5 }, at("L11", "bestimmt") + .3);
      [["#s06-k1","Kommentaren"],["#s06-k2","Abstimmungen"],["#s06-k3","Events"]].forEach(([s,w],i) => { pop(s, at("L11", w), { y: 150, rotation: (i - 1) * 18 }); bob(s, at("L11", w), 12, 1 + i * .2); });
""", 6)
# s07 – Karte mit allen Inseln, jede auf ihrem Wort markiert
S["s07"] = scene("s07", """
      <div class="card" id="s07-k" style="left:60px;right:60px;top:470px;height:1082px"><img id="s07-ki" src="assets/img/karte_alle.jpg" style="transform-origin:30% 35%"></div>
      <div id="s07-r1" style="position:absolute;left:150px;top:730px;width:250px;height:250px;border-radius:50%;border:10px solid #ffd23f;box-shadow:0 0 40px #ffd23f;opacity:0"></div>
      <div class="pill" id="s07-p1" style="left:90px;top:990px;opacity:0">🏰 Haupt-Insel</div>
      <div id="s07-r2" style="position:absolute;left:440px;top:950px;width:390px;height:390px;border-radius:50%;border:10px solid #7ef09a;box-shadow:0 0 40px #7ef09a;opacity:0"></div>
      <div class="pill" id="s07-p2" style="left:430px;top:1340px;opacity:0;background:#7ef09a">🥥 Kokos-Küste</div>
      <div id="s07-r3" style="position:absolute;left:620px;top:640px;width:160px;height:160px;border-radius:50%;border:9px solid #ff5aa8;box-shadow:0 0 40px #ff5aa8;opacity:0"></div>
      <div class="pill" id="s07-p3" style="left:520px;top:560px;opacity:0;background:#ff5aa8;color:#fff">🫧 Sunken Pearl</div>
      <div id="s07-r4" style="position:absolute;left:900px;top:680px;width:150px;height:150px;border-radius:50%;border:9px solid #5fe8ff;box-shadow:0 0 40px #5fe8ff;opacity:0"></div>
      <div class="pill" id="s07-p4" style="right:40px;top:840px;opacity:0;background:#5fe8ff">🌳 Weltenbaum</div>
      <div id="s07-w" style="position:absolute;left:84px;top:494px;width:220px;height:220px;border-radius:50%;overflow:hidden;border:8px solid #fff;box-shadow:0 0 0 5px #9fd8ff,0 0 50px rgba(159,216,255,.9);opacity:0"><img src="assets/img/winterherz.jpg" style="width:100%;height:100%;object-fit:cover"></div>
      <div class="pill" id="s07-wp" style="left:300px;top:560px;opacity:0;background:#eaf6ff;font-size:44px">❄️ Winter-Herz <span style="font-size:32px">↑ Norden · Dezember</span></div>
      <div class="pill" id="s07-p5" style="left:0;right:0;margin:0 auto;width:fit-content;top:1600px;opacity:0;background:#fff">🔒 neue Inseln kommen!</div>
""", """
      pop("#s07-k", 0, { scale: .85 }); tl.fromTo("#s07-ki", { scale: 1.25 }, { scale: 1, duration: 1.4, ease: "power2.out" }, 0); tl.to("#s07-ki", { scale: 1.06, duration: Math.max(.5, D - 1.4), ease: "none" }, 1.4);
      const M = [["1","L12","Haupt"],["2","L12b","Kokos"],["3","L12c","Sunken"],["4","L12d","Weltenbaum"]];
      M.forEach(([n,l,w]) => { tl.fromTo("#s07-r" + n, { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)", immediateRender: false }, at(l, w) - .05);
        tl.to("#s07-r" + n, { scale: 1.08, duration: .4, yoyo: true, repeat: 3, ease: "sine.inOut" }, at(l, w) + .3);
        pop("#s07-p" + n, at(l, w) + .05, { scale: 1.6 }); bob("#s07-p" + n, at(l, w), 8, 1.1); });
      tl.to("#s07-p3", { opacity: 0, scale: .6, duration: .2 }, at("L12d", "Winter") - .15);
      pop("#s07-w", at("L12d", "Winter"), { scale: .2, y: -80 }); tl.to("#s07-w", { rotation: 6, duration: .5, yoyo: true, repeat: 5, ease: "sine.inOut" }, at("L12d", "Winter") + .4);
      pop("#s07-wp", at("L12d", "Winter") + .1, { x: 120 }); bob("#s07-wp", at("L12d", "Winter"), 8, 1.1);
      pop("#s07-p5", at("L12d", "neue"), { scale: 1.8 }); shake(at("L12d", "neue"), 10);
""", 7)
# s08 – Auflösung: So ziehst du ein (3 Schritte) + großes Spiel
S["s08"] = scene("s08", """
      <div class="lbl" id="s08-t" style="top:560px;font-size:80px;opacity:0">SO ZIEHST DU <span class="g">EIN</span><br>&amp; <span class="g">SPIELST MIT!</span></div>
      <div class="step" id="s08-1" style="top:770px"><span class="n">1</span><span>❤️ Folg <span style="color:#ff5aa8">@muscheltal</span></span></div>
      <div class="card" id="s08-h" style="left:190px;right:190px;top:950px;height:300px;opacity:0"><img src="assets/img/huette.jpg"></div>
      <div class="pill" id="s08-n" style="left:0;right:0;margin:0 auto;width:fit-content;top:1205px;background:#fff;font-size:56px;opacity:0">🏠 DEIN NAME</div>
      <div class="step" id="s08-3" style="top:1320px"><span class="n">2</span><span>🌐 muscheltal<span style="color:#ff5aa8">.de</span></span></div>
      <div class="bar" id="s08-b" style="top:1500px;opacity:0"><i id="s08-bi"></i></div>
      <div class="lbl" id="s08-g" style="top:1600px;font-size:72px;opacity:0">🎮 <span class="y">SPIEL GEHT ONLINE</span> bei 1.000!</div>
      <div id="s08-k"></div>
      <div class="lbl" id="s08-gt" style="top:540px;font-size:92px;opacity:0">🤫 <span style="color:#ff5aa8">GEHEIMTIPP</span></div>
      <div id="s08-w" style="position:absolute;left:110px;right:110px;top:700px;height:900px;border-radius:44px;background:#fff;box-shadow:0 0 0 8px #ffd23f,0 30px 80px rgba(0,0,0,.55);overflow:hidden;opacity:0">
        <div style="height:92px;background:#eef1f6;display:flex;align-items:center;gap:14px;padding:0 28px;font:700 40px/1 system-ui;color:#333"><span style="font-size:34px">🔒</span><span style="background:#fff;border-radius:999px;padding:12px 26px;flex:1">muscheltal<b style="color:#ff2d7a">.de</b></span></div>
        <div style="background:linear-gradient(#7b5cff,#ff6fb5);padding:34px 30px 40px;text-align:center"><div style="font:900 58px/1 system-ui;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.2)">🔎 Finde deine Hütte</div>
          <div id="s08-in" style="margin:28px auto 0;width:600px;height:96px;border-radius:24px;background:#fff;text-align:left;padding:0 28px;font:800 50px/96px system-ui;color:#222;white-space:nowrap;overflow:hidden">@<span id="s08-ty"></span><i id="s08-cu" style="display:inline-block;width:5px;height:56px;background:#7b5cff;vertical-align:middle;margin-left:4px"></i></div></div>
        <div id="s08-r" style="position:absolute;left:0;right:0;top:345px;bottom:0;opacity:0;text-align:center;background:linear-gradient(#8fe0ff,#e9f9ff 70%,#f5deb0 70%)">
          <img src="assets/img/huette.jpg" style="margin-top:50px;width:460px;height:320px;object-fit:cover;border-radius:30px;border:6px solid #fff;box-shadow:0 12px 30px rgba(0,0,0,.3)">
          <div style="margin:22px auto 0;width:fit-content;padding:12px 30px;border-radius:999px;background:#2fd06a;color:#fff;font:900 50px/1 system-ui">✅ Hier wohnst du!</div></div>
      </div>
""", """
      pop("#s08-t", at("L13", "ein"), { scale: 1.8 }); tl.to("#s08-t .g", { scale: 1.2, duration: .25, yoyo: true, repeat: 3 }, at("L13", "ein") + .3);
      pop("#s08-1", at("L14", "Folg"), { x: -250 }); bob("#s08-1", at("L14", "Folg"), 8, 1.2);
      pop("#s08-h", at("L14", "Hütte"), { scale: .6 }); kb("#s08-h img", 1, 1.18);
      pop("#s08-n", at("L14", "Namen"), { scale: 2.2 }); tl.to("#s08-n", { scale: 1.1, duration: .3, yoyo: true, repeat: 7 }, at("L14", "Namen") + .4);
      pop("#s08-3", at("L15", "muscheltal"), { x: 250 });
      tl.to("#s08-b", { opacity: 1, duration: .15 }, at("L15", "Bewohnern") - .2);
      tl.fromTo("#s08-bi", { width: "0%" }, { width: "100%", duration: .9, ease: "power2.in", immediateRender: false }, at("L15", "Bewohnern") - .2);
      pop("#s08-g", at("L15", "online"), { scale: 2 }); shake(at("L15", "online"), 18);
      const kk = document.querySelector("#s08-k"), r = rng(3);
      for (let i = 0; i < 24; i++) { const e = document.createElement("div"); e.style.cssText = "position:absolute;left:540px;top:1600px;width:22px;height:30px;border-radius:5px;opacity:0;background:" + ["#ffd23f","#ff5aa8","#5fe8ff","#7ef09a"][i % 4]; kk.appendChild(e);
        tl.fromTo(e, { opacity: 1, x: 0, y: 0, rotation: 0 }, { x: (r() - .5) * 1000, y: -400 - r() * 700, rotation: r() * 720, duration: 1.4, ease: "power2.out", immediateRender: false }, at("L15", "online") + .05);
        tl.to(e, { y: "+=900", opacity: 0, duration: 1.2, ease: "power1.in" }, at("L15", "online") + 1.45); }
      // Geheimtipp: schon jetzt auf muscheltal.de nachschauen, wo man wohnt
      const g0 = at("L16", "Geheimtipp");
      tl.to(["#s08-t", "#s08-1", "#s08-h", "#s08-n", "#s08-3", "#s08-b", "#s08-g"], { opacity: 0, scale: .85, duration: .3 }, g0 - .3);
      pop("#s08-gt", g0, { scale: 2.2 }); tl.to("#s08-gt", { rotation: -3, duration: .2, yoyo: true, repeat: 5 }, g0 + .3);
      pop("#s08-w", at("L16", "muscheltal"), { y: 300, scale: .8 });
      const ty = document.querySelector("#s08-ty"), nm = "deinname", t1 = at("L16", "muscheltal") + .45;
      for (let i = 1; i <= nm.length; i++) tl.set(ty, { textContent: nm.slice(0, i) }, t1 + i * .09);
      tl.to("#s08-cu", { opacity: 0, duration: .01, yoyo: true, repeat: 15, repeatDelay: .25 }, t1);
      tl.fromTo("#s08-r", { opacity: 0, y: 80 }, { opacity: 1, y: 0, duration: .4, ease: "back.out(1.6)", immediateRender: false }, at("L16", "wohnst") - .15);
      tl.to("#s08-r img", { scale: 1.08, duration: .35, yoyo: true, repeat: 3 }, at("L16", "wohnst") + .3);
""", 8)

for f in D.glob("s*.html"):
    f.unlink()
for k, v in S.items():
    (D / f"{k}.html").write_text(v)
print("Szenen:", ", ".join(S))
