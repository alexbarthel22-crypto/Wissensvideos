import json
import sys
from pathlib import Path
D = Path(sys.argv[1]); LOGO = Path(sys.argv[2]).read_text().strip()
SHELL = '<svg viewBox="0 0 64 64"><path d="M32 47 L8.8 40.8 Q5.0 34.0 12.7 32.7 Q11.6 25.0 19.2 26.7 Q21.0 19.1 27.5 23.4 Q32.0 17.0 36.5 23.4 Q43.0 19.1 44.8 26.7 Q52.4 25.0 51.3 32.7 Q59.0 34.0 55.2 40.8 Z" fill="#ffc7b2" stroke="#2a1b12" stroke-width="3" stroke-linejoin="round"/><path d="M32 45L13.9 33.6M32 45L20.0 27.9M32 45L27.8 24.9M32 45L36.2 24.9M32 45L44.0 27.9M32 45L50.1 33.6" stroke="#c43d6b" stroke-width="2" stroke-linecap="round"/></svg>'
LILITA = '@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); font-weight: 400; }'

V1 = ""

def scene(sid, css, html, js, blur=True, wipe_in=True):
    css = css + V1 + """
    .wp { position: absolute; left: -140px; top: 0; width: 1360px; height: 1920px; transform: skewX(-12deg); z-index: 50;
      background: linear-gradient(90deg, #13c8d8 0%, #3ff0ff 30%, #ff3dbd 70%, #7a3dff 100%); pointer-events: none; }
    .wp::after { content: "🐚"; position: absolute; left: 50%; top: 50%; font-size: 200px; transform: translate(-50%, -50%) skewX(12deg); }"""
    html = html + '\n      <div class="wp" data-layout-ignore></div>'
    end = (f'tl.fromTo("#{sid}-stage .wp", {{ xPercent: 110 }}, {{ xPercent: 0, duration: 0.22, ease: "power2.in", immediateRender: false }}, C.__dur - 0.22);') if blur else ""
    if wipe_in:
        js = f'      tl.fromTo("#{sid}-stage .wp", {{ xPercent: 0 }}, {{ xPercent: -110, duration: 0.32, ease: "power2.out" }}, 0);\n' + js
    else:
        js = f'      tl.set("#{sid}-stage .wp", {{ xPercent: 110 }}, 0);\n' + js
    (D / f"{sid}.html").write_text(f"""<template>
  <style>
    /*__COMMON_CSS__*/
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="{sid}-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0">
{html}
    </div>
  </div>
  <script>
    (() => {{
      /*__CUE_HELPERS__*/
      /*__COMMON_JS__*/
      wrapBt("#{sid}-stage");
      const tl = gsap.timeline({{ paused: true }});
{js}
      {end}
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
""")

def tk(cid, col, ini, user, text, likes, extra=""):
    return (f'<div id="{cid}" class="tk-c"><div class="tk-a" style="background:{col}">{ini}</div><div><div class="tk-u">{user}{extra}</div>'
            f'<div class="tk-t">{text}</div><div class="tk-m">vor 2 Std.<span>Antworten</span></div></div>'
            f'<div class="tk-l"><div class="hz"></div><i>{likes}</i></div></div>')


def cards(pref, items, top):
    out = []
    for i, (em, lab, col) in enumerate(items):
        x = 90 + (i % 2) * 460; y = top + (i // 2) * 300
        out.append(f'<div id="{pref}{i}" class="wc" style="left:{x}px;top:{y}px"><div class="wce">{em}</div><div class="wcl" style="background:{col}">{lab}</div></div>')
    return "\n      ".join(out)

CONF_JS = """const R = rng(SEED), box = document.getElementById("BOX"), cols = ["#ffd23f", "#e8467c", "#2fb3a0", "#fff", "#7b4fe0", "#ff7a59"];
      for (let k = 0; k < 60; k++) { const d = document.createElement("div"); d.className = "cf"; d.style.background = cols[k % cols.length]; box.appendChild(d);
        const a = R() * Math.PI * 2, v = 380 + R() * 560, dx = Math.cos(a) * v, dy = Math.sin(a) * v * .8 - 300;
        tl.fromTo(d, { opacity: 0, x: 0, y: 0, rotation: 0, scale: .6 }, { opacity: 1, x: dx * .7, y: dy * .7, rotation: (R() - .5) * 720, scale: 1, duration: .45, ease: "power3.out" }, T0);
        tl.to(d, { x: dx, y: dy + 700, rotation: "+=" + Math.round((R() - .5) * 540), opacity: 0, duration: 1.4, ease: "power1.in" }, T0 + .45); }"""
CF_CSS = ".cf { position: absolute; left: 530px; top: 700px; width: 20px; height: 30px; border-radius: 4px; }"
WC_CSS = """.wc { position: absolute; width: 400px; height: 270px; border-radius: 34px; background: #fff; box-shadow: 0 0 0 6px #1a0f08, 0 14px 0 rgba(0,0,0,.35); overflow: hidden; }
    .wce { height: 180px; display: grid; place-items: center; font-size: 120px; background: linear-gradient(180deg, #bfefff, #fff); }
    .wcl { height: 90px; display: grid; place-items: center; font-family: "Inter", sans-serif; font-weight: 900; font-size: 40px; color: #fff; }"""


PILL = """.pl { position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; padding: 8px 28px 12px; border-radius: 999px; color: #fff;
      font-family: "Inter", sans-serif; font-weight: 900; box-shadow: 0 0 0 5px #2a1b12, 0 10px 0 rgba(0,0,0,.25); white-space: nowrap; }"""
FOLLOW = """    .fbtn { position: absolute; left: 0; right: 0; margin: 0 auto; width: 420px; height: 120px; border-radius: 60px; background: #fe2c55; color: #fff;
      font-family: "Inter", sans-serif; font-weight: 900; font-size: 56px; display: grid; place-items: center; box-shadow: 0 0 0 5px #2a1b12, 0 12px 0 rgba(0,0,0,.25); }
    .fbtn2 { position: absolute; inset: 0; border-radius: 60px; background: #fff; color: #0a78c2; display: grid; place-items: center; opacity: 0; }
    .fhand { position: absolute; font-size: 120px; }"""


def drops(cid, n, seed, t, cx, cy, ch, spread=520, up=700):
    """Partikel (Emoji) fliegen aus (cx, cy) heraus."""
    html = "".join(f'<div class="pt" id="{cid}{i}" style="left:{cx - 40}px;top:{cy - 40}px">{ch}</div>' for i in range(n))
    js = f"""      {{ const R = rng({seed}); for (let i = 0; i < {n}; i++) {{ const dx = (R() - .5) * {spread} * 2, dy = -{up} * (.5 + R() * .6);
        tl.fromTo("#{cid}" + i, {{ opacity: 0, x: 0, y: 0, scale: .4, rotation: 0 }}, {{ opacity: 1, x: dx * .6, y: dy * .6, scale: 1, rotation: (R() - .5) * 400, duration: .4, ease: "power3.out" }}, {t});
        tl.to("#{cid}" + i, {{ x: dx, y: dy * .6 + 900, opacity: 0, rotation: "+=" + Math.round((R() - .5) * 300), duration: 1.3, ease: "power1.in" }}, {t} + .4); }} }}"""
    return html, js
PT = ".pt { position: absolute; width: 80px; height: 80px; font-size: 70px; text-align: center; line-height: 80px; opacity: 0; }"

CAN = """.can { position: absolute; top: -200px; width: 64px; height: 168px; background: url(assets/img/can.png) center/contain no-repeat; opacity: 0; filter: drop-shadow(0 6px 6px rgba(0,0,0,.35)); }"""

FL = """    .fl { position: absolute; inset: 0; background: #fff; opacity: 0; }"""

def rain(cid, n, seed, t0, t1):
    html = "".join(f'<div class="can" id="{cid}{i}" data-layout-ignore></div>' for i in range(n))
    js = f"""      {{ const R = rng({seed}), T0 = {t0}, T1 = {t1}; for (let i = 0; i < {n}; i++) {{ const x = 20 + R() * 1000, d = .9 + R() * .7, st = T0 + R() * Math.max(.1, T1 - T0 - d);
        document.getElementById("{cid}" + i).style.left = x + "px"; const sz = .7 + R() * .6; document.getElementById("{cid}" + i).style.transform = "scale(" + sz + ")";
        const y0 = (T0 === 0 && i < {n} / 3) ? 200 + R() * 1500 : 0, st2 = y0 ? 0 : st;
        tl.fromTo("#{cid}" + i, {{ opacity: 1, y: y0, rotation: (R() - .5) * 60 }}, {{ y: 2300, rotation: "+=" + Math.round((R() - .5) * 540), duration: y0 ? d * (2300 - y0) / 2300 + .2 : d, ease: y0 ? "none" : "power1.in" }}, st2); }} }}"""
    return html, js

BIG = """.big { position: absolute; left: 0; right: 0; width: fit-content; max-width: 980px; white-space: nowrap; margin: 0 auto; text-align: center; padding: 10px 26px 20px; border-radius: 36px; color: #fff; font-family: "Lilita One", sans-serif; line-height: 1; box-shadow: 0 0 0 8px #2a1b12, 0 16px 0 rgba(0,0,0,.3); }"""
CMT = """.cmt { position: absolute; left: 140px; width: 800px; border-radius: 30px; padding: 8px; background: linear-gradient(135deg, #5fe0ff, #ff7ac0); box-shadow: 0 14px 30px rgba(0,0,0,.45); transform: rotate(-1.5deg); }
    .cmt img { display: block; width: 100%; border-radius: 23px; }"""




GL = """.gl { position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; padding: 18px 34px 20px; border-radius: 28px;
      background: rgba(255,255,255,.16); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); box-shadow: inset 0 0 0 1.5px rgba(255,255,255,.55), 0 20px 50px rgba(30,10,40,.35);
      color: #fff; font-family: "Inter", sans-serif; text-align: center; }
    .gl small { display: block; font-weight: 700; font-size: 26px; letter-spacing: .32em; text-transform: uppercase; opacity: .85; }
    .gl b { display: block; font-weight: 900; font-size: 92px; letter-spacing: -.02em; line-height: 1; }"""

NEO = """
    .neo { position: absolute; left: 60px; right: 190px; margin: 0 auto; width: fit-content; max-width: 830px; padding: 14px 34px 18px; border-radius: 30px; opacity: 0;
      background: linear-gradient(160deg, rgba(24,10,48,.9), rgba(8,4,24,.92)); border: 5px solid #3ff0ff; box-shadow: 0 0 30px rgba(63,240,255,.7), inset 0 0 24px rgba(63,240,255,.25);
      font-family: "Lilita One", sans-serif; color: #fff; text-align: center; line-height: 1.02; white-space: normal; }
    .neo.pk { border-color: #ff3dbd; box-shadow: 0 0 30px rgba(255,61,189,.75), inset 0 0 24px rgba(255,61,189,.25); }
    .neo.li { border-color: #b6ff3b; box-shadow: 0 0 30px rgba(182,255,59,.7), inset 0 0 24px rgba(182,255,59,.25); }
    .neo.go { border-color: #ffd23f; box-shadow: 0 0 34px rgba(255,210,63,.8), inset 0 0 24px rgba(255,210,63,.25); }
    .neo small { display: block; font: 900 30px Inter, sans-serif; letter-spacing: .14em; color: #3ff0ff; margin-bottom: 6px; }
    .neo.pk small { color: #ff3dbd; } .neo.li small { color: #b6ff3b; } .neo.go small { color: #ffd23f; }
    .big { position: absolute; left: 60px; right: 190px; text-align: center; font-family: "Lilita One", sans-serif; color: #fff; line-height: .92; opacity: 0;
      -webkit-text-stroke: 16px #0a0418; paint-order: stroke fill; }
    .big .c { color: #3ff0ff; } .big .p { color: #ff3dbd; } .big .l { color: #b6ff3b; } .big .g { color: #ffd23f; }
    .fl { position: absolute; inset: 0; background: #fff; opacity: 0; }
"""
def Z(sel, t):
    return f'tl.fromTo("{sel}", {{ opacity: 0, scale: 3, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: .24, ease: "back.out(2.2)" }}, {t});'
def OUT(sel, t):
    return f'tl.to("{sel}", {{ opacity: 0, scale: .6, duration: .14, ease: "power2.in" }}, {t});'
def SHAKE(sid, t):
    return f'[[22,-12],[-24,10],[16,14],[-12,-10],[0,0]].forEach(([x, y], i) => tl.to("#{sid}-stage", {{ x, y, duration: .04, ease: "none" }}, {t} + i * .04));'
def FLASH(t, o=.8):
    return f'tl.fromTo(".fl", {{ opacity: {o} }}, {{ opacity: 0, duration: .28, immediateRender: false }}, {t});'
CMT_ = ""

SLOT_CSS = """.slot { position: absolute; left: 110px; width: 720px; height: 300px; border-radius: 30px; background: #fff; overflow: hidden; opacity: 0;
      box-shadow: 0 0 0 7px var(--c), 0 0 40px var(--c); }
    .slot .col { position: absolute; left: 0; right: 0; top: 0; }
    .slot .col div { height: 100px; display: grid; place-items: center; font: 900 46px Inter, sans-serif; color: #1a0f08; white-space: nowrap; }
    .slot .col .win { color: #ff3dbd; font-size: 54px; }
    .slot .band { position: absolute; left: 10px; right: 10px; top: 100px; height: 100px; border-radius: 20px; border: 5px solid var(--c); background: rgba(255,255,255,.0); }
    .slot .fd { position: absolute; left: 0; right: 0; top: 0; bottom: 0; background: linear-gradient(#fff 0%, rgba(255,255,255,0) 32%, rgba(255,255,255,0) 68%, #fff 100%); }
    .slot .pt2 { position: absolute; top: 128px; font-size: 44px; } 
    .slk { position: absolute; left: 110px; width: 720px; text-align: center; font: 900 34px Inter, sans-serif; letter-spacing: .12em; color: #fff; opacity: 0;
      -webkit-text-stroke: 8px #0a0418; paint-order: stroke fill; }"""
def slot(sid, names, win, top, col, label):
    rows = names + [win, names[0]]
    return (f'<div class="slk" id="{sid}k" style="top:{top-52}px">{label}</div><div class="slot" id="{sid}" style="top:{top}px;--c:{col}">'
            f'<div class="col" id="{sid}c">' + "".join(f'<div{" class=win" if i == len(names) else ""} id="{sid}r{i}">{n}</div>' for i, n in enumerate(rows))
            + f'</div><div class="fd"></div><div class="band"></div><div class="pt2" style="left:24px">▶</div><div class="pt2" style="right:24px">◀</div></div>')
def slotjs(sid, n, t0, tw):
    # Rad läuft (erste Zeile in der Mitte) und bremst genau auf dem Gewinner ab (Zeile n in der Mitte)
    return (f'tl.fromTo(["#{sid}", "#{sid}k"], {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .25, ease: "back.out(2.5)" }}, {t0} - .3);\n'
            f'      tl.fromTo("#{sid}c", {{ y: 100 }}, {{ y: 100 - {n} * 100, duration: {tw} - ({t0}), ease: "sine.out" }}, {t0});\n'
            f'      tl.fromTo("#{sid}c", {{ filter: "blur(3px)" }}, {{ filter: "blur(0px)", duration: ({tw} - ({t0})) * .8, ease: "power2.in", immediateRender: false }}, {t0});\n'
            f'      tl.fromTo("#{sid}r{n}", {{ scale: 1 }}, {{ scale: 1.15, duration: .15, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, {tw});')


GULL_CSS = """#gl { position: absolute; left: 0; top: 0; width: 780px; height: 450px; opacity: 0; }
    #gl .gf { position: absolute; inset: 0; width: 780px; height: 450px; opacity: 0; }"""
def gulljs(t0, dur, y0, y1):
    return (f'tl.set("#gl", {{ opacity: 1 }}, {t0}); tl.fromTo("#gl", {{ x: -800, y: {y0} }}, {{ x: 1140, y: {y1}, duration: {dur}, ease: "none" }}, {t0}); tl.set("#gl", {{ opacity: 0 }}, {t0} + {dur});\n'
            f'      for (let k = 0; k < Math.ceil({dur} / .06); k++) {{ const i = k % 8, a = {t0} + k * .06; tl.set("#gf" + i, {{ opacity: 1 }}, a); tl.set("#gf" + i, {{ opacity: 0 }}, a + .06); }}')


ANTON = '@font-face { font-family: "Anton"; src: url("assets/fonts/Anton.woff2") format("woff2"); }'
CIN = ANTON + """
    .hd { position: absolute; left: 70px; right: 70px; text-align: center; font-family: "Anton", sans-serif; color: #fff; text-transform: uppercase; line-height: 1.02; letter-spacing: .01em;
      text-shadow: 0 4px 0 rgba(0,0,0,.35), 0 8px 30px rgba(0,0,0,.55); opacity: 0; }
    .hd .y { color: #ffd23f; }
    .cap { position: absolute; left: 90px; right: 210px; top: 1300px; text-align: center; font-family: "Anton", sans-serif; font-size: 66px; line-height: 1.08; color: #fff; text-transform: uppercase;
      text-shadow: 0 3px 0 rgba(0,0,0,.4), 0 6px 22px rgba(0,0,0,.6); opacity: 0; }
    .cap .y { color: #ffd23f; }
    .lb { position: absolute; left: 70px; right: 70px; text-align: center; color: #fff; opacity: 0; text-shadow: 0 6px 26px rgba(0,0,0,.55); }
    .lb b { display: block; font: 400 104px/1 "Anton", sans-serif; letter-spacing: .08em; text-transform: uppercase; }
    .lb i { display: block; font: 600 34px Inter, sans-serif; font-style: normal; letter-spacing: .04em; margin-top: 10px; opacity: .92; }
    .chip { position: absolute; left: 0; right: 0; top: 120px; text-align: center; font: 400 34px "Anton", sans-serif; letter-spacing: .3em; color: #fff; opacity: .9; text-shadow: 0 2px 10px rgba(0,0,0,.5); }
    .grain { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(20,6,30,.22) 100%); pointer-events: none; }
"""
def IN(sel, t, d=.55):
    return f'tl.fromTo("{sel}", {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: {d}, ease: "power3.out" }}, {t});'
def OUTC(sel, t):
    return f'tl.to("{sel}", {{ opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }}, {t});'

scene("s01", CIN + """
    .lb b { font-size: 96px; } .lb i { font-size: 32px; }""", """
      <div class="grain"></div>
      <div class="chip">MUSCHEL-TAL</div>
      <div id="h1" class="hd" style="top:280px;font-size:122px;text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 40px rgba(255,210,63,.55)">AUF DIESER INSEL<br><span class="y">WIRD GEBAUT,<br>WAS IHR SAGT.</span></div>
      <div id="w0" class="lb" style="top:330px"><b>DIE GEHEIME INSEL</b><i>im Norden von Muschel-Tal</i></div>
      <div id="w1" class="lb" style="top:330px"><b>WINTER-HERZ</b><i>nur im Dezember</i></div>
      <div id="w2" class="lb" style="top:330px"><b>WEIHNACHTSBAUM</b><i></i></div>
      <div id="w3" class="lb" style="top:330px"><b>ELFEN-WERKSTATT</b><i></i></div>
      <div id="w4" class="lb" style="top:330px"><b>SCHLITTEN</b><i>vom Weihnachtsmann</i></div>
      <div id="w5" class="lb" style="top:330px"><b>LEBKUCHEN-DORF</b><i></i></div>
      <div id="w6" class="lb" style="top:330px"><b>RENTIER-STALL</b><i></i></div>
      <div id="w7" class="lb" style="top:330px"><b>ZUCKERSTANGEN-WALD</b><i></i></div>
      <div id="w8" class="lb" style="top:330px"><b>RODELHÜGEL</b><i></i></div>
      <div id="w9" class="lb" style="top:330px"><b>KARUSSELL</b><i></i></div>
      <div id="w10" class="lb" style="top:330px"><b>EISLAUFBAHN</b><i></i></div>
      <div id="w11" class="lb" style="top:330px"><b>WEIHNACHTSMARKT</b><i></i></div>
      <div id="w12" class="lb" style="top:330px"><b>JEDEN TAG EIN GESCHENK</b><i></i></div>
      <div id="w13" class="lb" style="top:330px"><b>FÄHRE KOSTENLOS</b><i>den ganzen Dezember</i></div>
      <div id="w14" class="lb" style="top:330px"><b>AB 1.000 BEWOHNERN</b><i>selbst erkunden</i></div>
      <div id="w15" class="lb" style="top:330px"><b>FOLG MIR</b><i>= Hütte mit deinem Namen</i></div>
      <div id="h5" class="hd" style="top:420px;font-size:124px">KOMMENTIERT:<br><span class="y">WAS BAUEN WIR<br>ALS NÄCHSTES?</span></div>
""",
"""
      const L2 = line("L2")[0], L5 = line("L15")[0];
      tl.fromTo("#h1", { opacity: 1, y: 0, filter: "blur(0px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.01 }, 0); tl.to("#h1", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L2")[0] - .3);
      tl.fromTo("#w0", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L2")[0] + .05); tl.to("#w0", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L3", "Winter-Herz") - .35);
      tl.fromTo("#w1", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L3", "Winter-Herz")); tl.to("#w1", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L4", "riesiger") - .35);
      tl.fromTo("#w2", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L4", "riesiger")); tl.to("#w2", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L5")[0] + .2 - .35);
      tl.fromTo("#w3", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L5")[0] + .2); tl.to("#w3", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L6")[0] + .2 - .35);
      tl.fromTo("#w4", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L6")[0] + .2); tl.to("#w4", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L7")[0] + .1 - .35);
      tl.fromTo("#w5", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L7")[0] + .1); tl.to("#w5", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L7", "Rentier") - .35);
      tl.fromTo("#w6", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L7", "Rentier")); tl.to("#w6", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L8")[0] + .1 - .35);
      tl.fromTo("#w7", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L8")[0] + .1); tl.to("#w7", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L9", "Rodelhügel") - .1 - .35);
      tl.fromTo("#w8", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L9", "Rodelhügel") - .1); tl.to("#w8", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L9", "Karussell") - .1 - .35);
      tl.fromTo("#w9", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L9", "Karussell") - .1); tl.to("#w9", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L9", "Eislaufbahn") - .1 - .35);
      tl.fromTo("#w10", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L9", "Eislaufbahn") - .1); tl.to("#w10", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L10")[0] + .1 - .35);
      tl.fromTo("#w11", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L10")[0] + .1); tl.to("#w11", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, at("L11", "Baum") - .35);
      tl.fromTo("#w12", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, at("L11", "Baum")); tl.to("#w12", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L12")[0] + .1 - .35);
      tl.fromTo("#w13", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L12")[0] + .1); tl.to("#w13", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L13")[0] + .1 - .35);
      tl.fromTo("#w14", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L13")[0] + .1); tl.to("#w14", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, line("L14")[0] + .1 - .35);
      tl.fromTo("#w15", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }, line("L14")[0] + .1); tl.to("#w15", { opacity: 0, y: -14, filter: "blur(6px)", duration: .35, ease: "power2.in" }, L5 - .35);
      tl.fromTo("#h5", { opacity: 0, y: 26, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "power3.out" }, L5 - .05);
""", blur=False, wipe_in=False)
