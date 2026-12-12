#!/usr/bin/env python3
"""Der Muschelschatz (Shelly): scenes/s01.html aus timings.json.
Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import figuren_wahl as F, kulisse as K

T = json.loads((P/'assets/voice/timings.json').read_text()); L = {l['id']: l for l in T['lines']}
st = lambda i: round(L[i]['start'], 3); en = lambda i: round(L[i]['end'], 3)
def w(lid, word, k=0):
    r = [x['start'] for x in L[lid]['words'] if x['display'].lower().strip('„“"…–-').startswith(word)]
    if not r: print('!! Wort fehlt', lid, word)
    return round(r[min(k, len(r)-1)] if r else L[lid]['start'], 3)

D = dict(L={k: [st(k), en(k)] for k in L}, end=en('L14'),
  hundert=w('L1', '99'), einer=w('L1', 'einer'), eing=w('L2', 'eingesperrt'),
  wm=w('L3', 'tablet'), geh=w('L3', 'geheim'), selbst=w('L4', 'selbst'), verb=w('L4', 'verboten'), teil=w('L4', 'teilen'), auch=w('L4', 'auch'),
  n99=w('L5', '99'), kein=w('L5', 'keinen'), flut=w('L5', 'flut'),
  gier=w('L6', 'gier'), rocco=w('L6', 'rocco'), zehn=w('L6', 'zehn'),
  kai=w('L7', 'kai'), zw=w('L7', 'zwanzig'), teil7=w('L7', 'teilen'), luegt=w('L7', 'lügt'),
  keiner=w('L8', 'keiner'), drei=w('L8', 'drei'),
  sh9=w('L9', 'shelly'), nimmt=w('L9', 'nimmt'), wirft=w('L9', 'wirft'), meer=w('L9', 'meer'),
  verr=w('L10', 'verrückt'), luecke=w('L10', 'lücke'),
  hoe=w('L11', 'höchstens'), n98=w('L11', '98'), sh11=w('L11', 'shelly'), n99b=w('L11', '99'),
  entw=w('L12', 'entweder'), flut12=w('L12', 'flut'),
  schreibt=w('L13', 'schreibt'), ploetz=w('L13', 'plötzlich'), alle=w('L13', 'alle'),
  komm=w('L14', 'kommentare'))

SHELL = ('<svg viewBox="0 0 60 84" width="84" height="118"><rect x="2" y="2" width="56" height="80" rx="8" fill="#1d1b3a" stroke="#0a0a14" stroke-width="3"/>'
         '<rect x="7" y="9" width="46" height="62" rx="3" fill="#ff6fae"/><rect x="7" y="9" width="46" height="12" fill="#e0508e"/>'
         + ''.join(f'<rect x="{10+c*14}" y="{25+r*15}" width="11" height="11" rx="2" fill="#fff"/>' for r in range(3) for c in range(3)) +
         '<circle cx="30" cy="77" r="2.5" fill="#555"/><path d="M12,12 L24,12" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')
HAND = ('<svg viewBox="0 0 400 520" width="400" height="520" overflow="visible">'
        '<rect x="85" y="185" width="130" height="400" rx="55" fill="#ff6fae" stroke="#2a1a2e" stroke-width="7" transform="rotate(-35 150 185)"/>'
        '<g transform="rotate(-45 20 300)"><rect x="20" y="286" width="300" height="28" rx="6" fill="#20212e" stroke="#0c0c14" stroke-width="5"/>'
        '<path d="M20,288 L-4,295 L-6,305 L20,312Z" fill="#ff2d6a" stroke="#0c0c14" stroke-width="4"/><rect x="262" y="284" width="62" height="32" rx="7" fill="#ff2d6a" stroke="#0c0c14" stroke-width="5"/></g>'
        '<ellipse cx="150" cy="185" rx="70" ry="62" fill="#ffd9b8" stroke="#2a1a2e" stroke-width="7"/>'
        '<path d="M96,160 Q82,186 104,200 M110,196 Q96,222 120,230 M128,222 Q120,246 142,246" stroke="#2a1a2e" stroke-width="6" fill="none" stroke-linecap="round"/></svg>')

CSS = r'''  <style>
    /*__COMMON_CSS__*/
@font-face { font-family: "Lilita One"; src: url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
    .lay { position:absolute; left:0; top:0; width:1080px; height:1920px; opacity:0; overflow:hidden; }
    .cam { position:absolute; left:0; top:0; width:1080px; height:1920px; transform-origin:0 0; }
    .act { position:absolute; left:0; top:0; transform-origin:0 0; opacity:0; }
    .fl { position:absolute; inset:0; background:#fff; opacity:0; }
    .vg { position:absolute; inset:0; background:radial-gradient(circle at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,10,.6)); }
    .dim { position:absolute; inset:0; background:rgba(4,6,30,.55); opacity:0; }
    .c { position:absolute; opacity:0; font-family:"Lilita One",sans-serif; color:#fff; text-align:center; }
    .big { left:60px; right:60px; top:250px; padding:34px 20px 40px; border-radius:40px; background:rgba(10,14,50,.82); box-shadow:0 0 0 6px #ffcf3a, 0 0 80px rgba(255,200,60,.55), 0 24px 60px rgba(0,0,0,.6); }
    .big i { display:block; font-style:normal; font-size:200px; line-height:.95; color:#ffe14a; text-shadow:0 10px 0 #8a5a08, 0 0 50px rgba(255,200,60,.9); -webkit-text-stroke:6px #5a3a06; }
    .big b { display:block; font-weight:400; font-size:122px; line-height:1; white-space:nowrap; color:#ffe14a; text-shadow:0 8px 0 #8a5a08, 0 0 40px rgba(255,200,60,.8); -webkit-text-stroke:5px #5a3a06; }
    .big span { display:inline-block; margin-top:14px; padding:10px 34px 16px; border-radius:22px; background:#e8143f; font-size:60px; box-shadow:0 0 0 5px #ffcf3a; }
    .pill { left:50%; transform:translateX(-50%); white-space:nowrap; padding:12px 40px 18px; border-radius:26px; font-size:70px; box-shadow:0 14px 34px rgba(0,0,0,.5); }
    .panel { left:110px; right:110px; border-radius:34px; background:linear-gradient(#141a52,#0b0f36); border:5px solid #4ce0ff; box-shadow:0 0 50px rgba(76,224,255,.45), 0 20px 50px rgba(0,0,0,.6); padding:26px 30px 34px; }
    .panel h4 { margin:0 0 10px; font-weight:400; font-size:46px; color:#4ce0ff; letter-spacing:.04em; }
    .tm .d { font-size:190px; line-height:1; color:#fff; text-shadow:0 0 30px rgba(76,224,255,.9); font-variant-numeric:tabular-nums; }
    .tm small { display:block; font-size:50px; color:#ffcf3a; margin-top:6px; }
    .tab { left:150px; right:150px; top:330px; border-radius:40px; background:#fff6e8; border:6px solid #2a1a2e; box-shadow:0 0 0 10px #ffcf3a, 0 26px 60px rgba(0,0,0,.6); padding:0 0 26px; overflow:hidden; color:#2a1a2e; }
    .tab h4 { margin:0; padding:18px 0 20px; font-weight:400; font-size:54px; background:#ff6fae; color:#fff; letter-spacing:.05em; }
    .tab .g { display:grid; grid-template-columns:repeat(3,1fr); gap:20px; padding:26px 34px 6px; }
    .tab .g i { font-style:normal; display:block; padding:14px 0 20px; border-radius:20px; background:#fff; border:4px solid #2a1a2e; font-size:70px; box-shadow:0 6px 0 #2a1a2e; position:relative; }
    .tab .g i.me { background:#ffe14a; }
    .tab .g i.me:after { content:"DU"; position:absolute; left:0; right:0; bottom:-4px; font-size:22px; color:#8a2a5a; }
    .tab .ft { margin:18px 34px 0; padding:12px 0 16px; border-radius:18px; background:#2a1a2e; color:#fff; font-size:44px; }
    .tab .ft.no { background:#e8143f; }
    .fin { position:absolute; font-size:150px; opacity:0; filter:drop-shadow(0 10px 10px rgba(0,0,0,.5)); }
    .rule { left:120px; right:120px; top:420px; border-radius:32px; background:#141a52; border:6px solid #e8143f; box-shadow:0 0 60px rgba(232,20,63,.6), 0 20px 50px rgba(0,0,0,.6); overflow:hidden; }
    .rule h4 { margin:0; padding:14px 0 18px; background:#e8143f; font-weight:400; font-size:54px; letter-spacing:.06em; }
    .rule p { margin:0; padding:26px 20px 34px; font-size:80px; line-height:1.05; }
    .rule p span { color:#ff4b6e; }
    .win { left:250px; right:250px; top:520px; border-radius:30px; background:rgba(10,14,52,.92); border:6px solid #ffcf3a; box-shadow:0 0 50px rgba(255,207,58,.6); padding:18px 10px 26px; }
    .win small { display:block; font-size:38px; color:#ffcf3a; }
    .win b { display:block; font-weight:400; font-size:150px; line-height:1; color:#ffe14a; }
    .off { left:170px; right:170px; top:330px; border-radius:30px; background:#fff; color:#2a1a2e; border:6px solid #1fa35a; box-shadow:0 22px 50px rgba(0,0,0,.6); overflow:hidden; }
    .off h4 { margin:0; padding:12px 0 16px; background:#1fa35a; color:#fff; font-weight:400; font-size:48px; letter-spacing:.06em; }
    .off p { margin:14px 0 4px; font-size:44px; } .off b { display:block; font-weight:400; font-size:110px; line-height:1; color:#1fa35a; }
    .off em { display:inline-block; margin:12px 0 22px; padding:8px 30px 12px; border-radius:16px; background:#1fa35a; color:#fff; font-style:normal; font-size:42px; }
    .off.k { border-color:#2f8cff; } .off.k h4, .off.k em { background:#2f8cff; } .off.k b { color:#2f8cff; }
    .stamp { left:50%; top:820px; transform:translateX(-50%) rotate(-10deg); white-space:nowrap; padding:10px 50px 18px; border:10px solid #e8143f; border-radius:24px; color:#e8143f; background:rgba(255,255,255,.92); font-size:120px; box-shadow:0 20px 40px rgba(0,0,0,.5); }
    .clk { left:110px; right:110px; top:380px; }
    .clk .row { display:flex; justify-content:space-around; } .clk .row div small { display:block; font-size:36px; color:#9fb4ff; }
    .clk .row div b { font-weight:400; font-size:120px; line-height:1; } .clk .row div b.r { color:#ffcf3a; }
    .sb { left:110px; right:110px; top:380px; }
    .sb .row { display:grid; grid-template-columns:1fr 1fr; gap:12px 40px; font-size:60px; text-align:left; padding:6px 20px; }
    .sb .row span { display:flex; justify-content:space-between; border-bottom:2px solid #2c357e; padding-bottom:6px; } .sb .row span i { font-style:normal; color:#ffcf3a; }
    .sb .mx { margin-top:18px; padding:12px 0 16px; border-radius:18px; background:#e8143f; font-size:52px; }
    .m1 { left:50%; top:420px; transform:translateX(-50%) rotate(-4deg); white-space:nowrap; padding:12px 46px 18px; border-radius:24px; background:#1d1b3a; color:#ff4b6e; font-size:100px; box-shadow:0 0 0 7px #ff4b6e, 0 0 60px rgba(255,75,110,.7); }
    .qm { position:absolute; font:400 120px "Lilita One"; color:#ffe14a; text-shadow:0 6px 0 #8a5a08; opacity:0; }
    .rl { left:90px; right:90px; top:360px; text-align:left; }
    .rl h4 { text-align:center; }
    .rl li { list-style:none; margin:10px 0; padding:12px 20px 16px; border-radius:16px; font-size:50px; line-height:1.05; background:rgba(255,255,255,.06); display:flex; gap:20px; }
    .rl li i { font-style:normal; color:#4ce0ff; min-width:40px; }
    .rl ul { margin:0; padding:0; }
    .cc { top:360px; width:430px; border-radius:30px; background:#141a52; padding:16px 10px 24px; }
    .cc small { display:block; font-size:34px; line-height:1.1; } .cc b { display:block; font-weight:400; font-size:130px; line-height:1.05; }
    .cc u { text-decoration:none; font-size:80px; }
    .c98 { left:70px; border:6px solid #e8143f; box-shadow:0 0 40px rgba(232,20,63,.6); } .c98 small, .c98 b, .c98 u { color:#ff4b6e; }
    .c99 { right:70px; border:6px solid #1fd17a; box-shadow:0 0 40px rgba(31,209,122,.6); } .c99 small, .c99 b, .c99 u { color:#3dfa95; }
    .fw { left:150px; right:150px; top:420px; border-radius:30px; background:#e8143f; padding:18px 10px 26px; font-size:84px; line-height:1.05; box-shadow:0 0 60px rgba(232,20,63,.8); }
    .f3 { left:200px; right:200px; top:380px; border-color:#e8143f; box-shadow:0 0 60px rgba(232,20,63,.6); }
    .f3 h4 { color:#ff4b6e; } .f3 .d { color:#ff4b6e; text-shadow:0 0 30px rgba(255,75,110,.9); font-size:124px; }
    .vc { left:150px; right:150px; top:360px; }
    .vc .d { font-size:170px; line-height:1; font-variant-numeric:tabular-nums; }
    .vc .bar { margin:16px 20px 6px; height:30px; border-radius:15px; background:#2c357e; overflow:hidden; } .vc .bar i { display:block; height:100%; width:0; background:linear-gradient(90deg,#ffcf3a,#3dfa95); }
    .vc small { font-size:38px; color:#9fb4ff; }
    .wn { left:50%; top:900px; transform:translateX(-50%) rotate(-3deg); white-space:nowrap; padding:12px 46px 18px; border-radius:28px; background:#1fa35a; font-size:72px; box-shadow:0 0 0 7px #fff, 0 20px 40px rgba(0,0,0,.5); }
    .qq { left:60px; right:60px; top:270px; font-size:96px; line-height:1.02; color:#fff; text-shadow:0 6px 0 #000, 0 0 30px rgba(0,0,0,.6); -webkit-text-stroke:3px #000; }
    .qq span { color:#ffe14a; }
    .km { display:none; left:50%; top:1150px; font-size:44px !important; transform:translateX(-50%); white-space:nowrap; padding:14px 36px 18px; border-radius:26px; background:#fe2c55; box-shadow:0 0 0 6px #fff, 0 16px 36px rgba(0,0,0,.5); }
    .sp { position:absolute; left:540px; font-size:70px; opacity:0; }
  </style>'''

def html():
    actors = ''.join(f'<div id="s01-c{k}" class="act">{F.SVG[k]}</div>' for k in ('R', 'K', 'S'))
    nums = [6, 11, 12, 14, 23, 38, 53, 60, 64]
    tab = ''.join(f'<i id="s01-n{n}"{" class=me" if n == 38 else ""}>{n}</i>' for n in nums)
    rules = [('1', 'Die Wahl ist geheim'), ('2', 'Für sich selbst stimmen verboten'), ('3', 'Sieg nur mit allen 99 Stimmen'), ('4', 'Geld teilen verboten'), ('5', 'Kein Sieger → die Flut holt alles')]
    rl = ''.join(f'<li id="s01-r{i}"><i>{i}</i><span>{t}</span></li>' for i, t in rules)
    sp = ''.join(f'<div id="s01-sp{k}" class="sp">{"🐚" if k % 2 else "✨"}</div>' for k in range(8))
    return f'''<template>
{CSS}
  <div id="root" data-composition-id="s01" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
    <div id="s01-stage" class="clip stage" data-start="0" data-duration="__DUR__" data-track-index="0" style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden">
    {K.DEFS}
    <div id="s01-inner" class="lay" style="opacity:1">
      <div id="s01-world" class="lay" style="opacity:1"><div id="s01-cam" class="cam">{K.world()}</div></div>
      <div id="s01-gold" class="lay"><div id="s01-gcam" class="cam">{K.goldwall()}</div></div>
      <div id="s01-sea" class="lay"><div id="s01-scam" class="cam">{K.sea()}</div></div>
      <div id="s01-sand" class="lay"><div id="s01-dcam" class="cam">{K.sand()}</div><div id="s01-hand" style="position:absolute;left:0;top:0">{HAND}</div></div>
      <div id="s01-dim" class="dim"></div>
      {actors}
      <div id="s01-shell" style="position:absolute;left:0;top:0;opacity:0;transform-origin:50% 50%">{SHELL}</div>
      <div id="s01-qa" class="qm">?!</div><div id="s01-qb" class="qm">?!</div><div id="s01-qc" class="qm" style="font-size:240px">?</div>
      <div class="vg"></div>
    </div>
    <div id="s01-big" class="c big"><b>1.000.000.000</b><i>EURO</i><span>💶 EINE MILLIARDE</span></div>
    <div id="s01-hb" class="c pill" style="top:330px;background:#141a52;box-shadow:0 0 0 6px #4ce0ff,0 14px 34px rgba(0,0,0,.5)">😈 99 GIERIGE BEWOHNER</div>
    <div id="s01-n1" class="c pill" style="top:330px;background:#ffcf3a;color:#2a1a2e">☝️ NUR 1 GEWINNT</div>
    <div id="s01-tm" class="c panel tm" style="top:420px"><h4>NOCH</h4><div class="d" id="s01-tmd">24:00:00</div><small>🔒 IM MUSCHELPALAST EINGESPERRT</small></div>
    <div id="s01-tab" class="c tab"><h4>📱 GEHEIME WAHL</h4><div class="g">{tab}</div><div class="ft" id="s01-ft">STIMME ABGEBEN</div></div>
    <div id="s01-fg" class="fin">👆</div>
    <div id="s01-rule" class="c rule"><h4>REGEL</h4><p>GELD TEILEN<br><span>VERBOTEN</span></p></div>
    <div id="s01-win" class="c win"><small>FÜR DEN SIEG</small><b>99 / 99</b><small>STIMMEN</small></div>
    <div id="s01-fw" class="c fw">🌊 KEIN SIEGER =<br>FLUT HOLT ALLES</div>
    <div id="s01-oR" class="c off"><h4>ANGEBOT</h4><p>JE</p><b>10 MIO. €</b><p>FÜR JEDEN</p><em>WÄHL #18</em></div>
    <div id="s01-oK" class="c off k"><h4>ANGEBOT</h4><p>JE</p><b>20 MIO. €</b><p>FÜR JEDEN</p><em>WÄHL #60</em></div>
    <div id="s01-lg" class="c stamp">LÜGE?!</div>
    <div id="s01-clk" class="c panel clk"><h4>⏳ 18 STUNDEN SPÄTER</h4><div class="row"><div><small>VERGANGEN</small><b>18:00</b></div><div><small>RESTZEIT</small><b class="r">06:00</b></div></div></div>
    <div id="s01-sb" class="c panel sb"><h4>STIMMEN · SPITZENREITER</h4><div class="row"><span>#18<i>3</i></span><span>#60<i>3</i></span><span>#9<i>2</i></span><span>#46<i>2</i></span><span>#71<i>1</i></span><span>#93<i>1</i></span></div><div class="mx" id="s01-mx">MAXIMAL: 3 STIMMEN</div></div>
    <div id="s01-m1" class="c m1">#38 · −1 STIMME</div>
    <div id="s01-rl" class="c panel rl"><h4>REGELN</h4><ul>{rl}</ul></div>
    <div id="s01-c98" class="c cc c98"><small>JEDER ANDERE<br>höchstens</small><b>98/99</b><u>✕</u></div>
    <div id="s01-c99" class="c cc c99"><small>SHELLY #38<br>kann holen</small><b>99/99</b><u>✓</u></div>
    <div id="s01-fw2" class="c fw" style="top:300px;left:90px;right:90px;font-size:70px;white-space:nowrap">SHELLY 🏆 ODER 🌊 FLUT</div>
    <div id="s01-f3" class="c panel f3 tm"><h4>⚠️ BIS ZUR FLUT</h4><div class="d" id="s01-f3d">00:03:00</div></div>
    <div id="s01-vc" class="c panel vc"><h4>STIMMEN FÜR SHELLY #38</h4><div class="d" id="s01-vcd">0</div><div class="bar"><i id="s01-vcb"></i></div><small>VON 99</small></div>
    <div id="s01-wn" class="c wn">🏆 SHELLY GEWINNT!</div>
    <div id="s01-qq" class="c qq">WAS HAT SHELLY<br><span>GESCHRIEBEN?</span></div>
    <div id="s01-km" class="c km">💬 SCHREIB'S IN DIE KOMMENTARE!</div>
    {sp}
    <div id="s01-fl" class="fl"></div>
    </div>
  </div>
  <script>
    (() => {{
      const D = {json.dumps(D)};
      const tl = gsap.timeline({{ paused: true }});
      const IN = (s, t, o) => tl.fromTo(s, Object.assign({{ opacity: 0, scale: .6, y: 40 }}, o || {{}}), Object.assign({{ opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)" }}, o && o.x !== undefined ? {{ x: 0 }} : {{}}), t);
      const OUT = (s, t) => tl.to(s, {{ opacity: 0, scale: .85, y: -20, duration: .18, ease: "power2.in" }}, t - .18);
      const CUT = (s, t) => tl.set(s, {{ opacity: 0 }}, t);
      const SLAM = (s, t) => tl.fromTo(s, {{ opacity: 0, scale: 2.6 }}, {{ opacity: 1, scale: 1, duration: .22, ease: "back.out(2.5)" }}, t);
      const FLASH = (t, o) => tl.fromTo("#s01-fl", {{ opacity: o || .35 }}, {{ opacity: 0, duration: .2, immediateRender: false }}, t);
      const SHAKE = t => tl.fromTo("#s01-stage", {{ x: 0, y: 0 }}, {{ x: 12, y: -8, duration: .04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, t);
      const PULSE = (s, t, n) => tl.fromTo(s, {{ scale: 1 }}, {{ scale: 1.07, duration: .25, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }}, t);
      const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {{
        tl.fromTo("#s01-sp" + k, {{ opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }}, {{ opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out" }}, t);
        tl.to("#s01-sp" + k, {{ opacity: 0, scale: .4, duration: .25 }}, t + .45); }});
      const COUNT = (sel, a, b, t, d, fmt) => {{ const o = {{ v: a }}; tl.to(o, {{ v: b, duration: d, ease: "power1.inOut", onUpdate: () => {{ const e = document.querySelector(sel); if (e) e.textContent = fmt ? fmt(o.v) : Math.round(o.v); }} }}, t); }};
      const CV = (sc, cx, cy, sy) => [sc, Math.min(0, Math.max(1080 - 1080 * sc, 540 - cx * sc)), Math.min(0, Math.max(1920 - 1920 * sc, (sy || 900) - cy * sc))];
      const CAM = (sel, t, sc, cx, cy, d, sy, ease) => {{ const [s, x, y] = CV(sc, cx, cy, sy); if (d) tl.to(sel, {{ scale: s, x, y, duration: d, ease: ease || "power2.inOut" }}, t); else tl.set(sel, {{ scale: s, x, y }}, t); }};
      // Szenen-Ebenen (harte Schnitte)
      const LAYS = ["#s01-gold", "#s01-world", "#s01-sea", "#s01-sand"];
      const SHOT = (lay, t) => LAYS.forEach(l => tl.set(l, {{ opacity: l === lay ? 1 : 0 }}, t));
      const BLUR = (t, on) => tl.set("#s01-world", {{ filter: on ? "blur(7px) brightness(.62)" : "none" }}, t);
      const DIM = (t, o) => tl.set("#s01-dim", {{ opacity: o }}, t);
      // Darsteller
      const ACTS = ["S", "R", "K"];
      const ACT = (k, t, x, y, sc, drift) => {{ tl.set("#s01-c" + k, {{ opacity: 1, x, y, scale: sc }}, t); if (drift) tl.to("#s01-c" + k, {{ scale: sc * (1 + drift), x: x - 60 * sc * drift, y: y - 70 * sc * drift, duration: 2.6, ease: "sine.out" }}, t); }};
      const HIDE = (t, ks) => (ks || ACTS).forEach(k => tl.set("#s01-c" + k, {{ opacity: 0 }}, t));
      const CLOSE = (k, t, drift) => ACT(k, t, 540 - 60 * 6.2, 820 - 62 * 6.2 + (k === "S" ? 0 : 200), 6.2, drift === undefined ? .05 : drift);
      const SPLIT = (k, side, t) => ACT(k, t, (side ? 780 : 300) - 60 * 4, 800 - 62 * 4, 4, .03);
      {F.JS}
      // ---------- L1: Hook – Goldmuscheln ----------
      SHOT("#s01-world", 0); CAM("#s01-cam", 0, 1.75, 575, 1020, 0, 1300); CAM("#s01-cam", 0, 1.55, 575, 1020, D.hundert, 1300, "sine.out");
      tl.fromTo("#s01-glint", {{ attr: {{ transform: "translate(-300,0) skewX(-20)" }} }}, {{ attr: {{ transform: "translate(700,0) skewX(-20)" }}, duration: 1.4, ease: "power2.inOut", repeat: 30, repeatDelay: 2.2, immediateRender: false }}, .3);
      SLAM("#s01-big", 0); FLASH(0, .6); SHAKE(.05); PULSE("#s01-big b", .5, 3);
      OUT("#s01-big", D.hundert);
      CAM("#s01-cam", D.hundert, 1.0, 540, 960, .7, 960, "power2.inOut");
      IN("#s01-hb", D.hundert + .05); OUT("#s01-hb", D.einer);
      CAM("#s01-cam", D.einer, 2.3, 620, 1000, .45, 1000, "power3.in"); SLAM("#s01-n1", D.einer + .1); FLASH(D.einer + .4, .3);
      OUT("#s01-n1", D.L.L2[0]);
      // ---------- L2: 24 Stunden eingesperrt ----------
      BLUR(D.L.L2[0], 1); CAM("#s01-cam", D.L.L2[0], 1.3, 540, 1000, 0, 1000); DIM(D.L.L2[0], .3);
      SLAM("#s01-tm", D.L.L2[0]); COUNT("#s01-tmd", 86400, 86396, D.L.L2[0] + .2, 4, v => {{ v = Math.round(v); const h = Math.floor(v / 3600), m = Math.floor(v % 3600 / 60), s = v % 60; return [h, m, s].map(x => String(x).padStart(2, "0")).join(":"); }});
      PULSE("#s01-tm small", D.eing, 1); SHAKE(D.eing);
      OUT("#s01-tm", D.L.L3[0]);
      // ---------- L3/L4: Geheime Wahl ----------
      IN("#s01-tab", D.L.L3[0], {{ y: 200 }});
      tl.set("#s01-fg", {{ left: 820, top: 1250, opacity: 0 }}, 0);
      tl.to("#s01-fg", {{ opacity: 1, left: 560, top: 640, duration: .5, ease: "power2.out" }}, D.wm);
      tl.to("#s01-fg", {{ scale: .85, duration: .08, yoyo: true, repeat: 1 }}, D.geh); tl.set("#s01-n12", {{ background: "#4ce0ff" }}, D.geh + .08);
      tl.set("#s01-n12", {{ background: "#fff" }}, D.selbst);
      tl.to("#s01-fg", {{ left: 520, top: 790, duration: .35, ease: "power2.inOut" }}, D.selbst);
      tl.to("#s01-fg", {{ scale: .85, duration: .08, yoyo: true, repeat: 1 }}, D.verb - .1);
      tl.set("#s01-n38", {{ background: "#e8143f", color: "#fff" }}, D.verb); tl.set("#s01-ft", {{ className: "ft no", textContent: "✕ SELBSTWAHL VERBOTEN" }}, D.verb);
      SHAKE(D.verb); FLASH(D.verb, .25); PULSE("#s01-ft", D.verb, 1);
      OUT("#s01-tab", D.teil); OUT("#s01-fg", D.teil);
      SLAM("#s01-rule", D.auch - .05); SHAKE(D.auch); OUT("#s01-rule", D.L.L5[0]);
      // ---------- L5: 99 Stimmen / Flut ----------
      BLUR(D.L.L5[0], 0); DIM(D.L.L5[0], 0); CAM("#s01-cam", D.L.L5[0], 1.9, 600, 1010, 0, 980); CAM("#s01-cam", D.L.L5[0], 1.7, 600, 1030, D.kein - D.L.L5[0], 980, "sine.out");
      SLAM("#s01-win", D.n99 - .1); PULSE("#s01-win b", D.n99 + .3, 2); OUT("#s01-win", D.kein);
      CAM("#s01-cam", D.kein, 1.0, 540, 960, .5, 960);
      tl.set("#s01-flood", {{ attr: {{ opacity: 1 }} }}, D.kein + .3); tl.fromTo("#s01-flood", {{ attr: {{ transform: "translate(0,1950)" }} }}, {{ attr: {{ transform: "translate(-300,1020)" }}, duration: 1.4, ease: "power2.out", immediateRender: false }}, D.kein + .3);
      SLAM("#s01-fw", D.flut); SHAKE(D.flut); FLASH(D.flut, .3);

      // Flut: alles schwimmt weg
      const FL = D.kein + .3;
      document.querySelectorAll(".s01-cw").forEach((el, i) => {{
        const x = +el.dataset.x, y = +el.dataset.y, r = ((i * 37) % 70) - 35, dx = (x < 540 ? -1 : 1) * (260 + (i * 53) % 420), dy = 985 - y;
        const t0 = FL + .8 + Math.max(0, (1430 - y) / 380) * .35, T = a => `translate(${{a[0]}},${{a[1]}}) rotate(${{a[2]}} ${{x}} ${{y}})`;
        tl.fromTo(el, {{ attr: {{ transform: T([0, 0, 0]) }} }}, {{ attr: {{ transform: T([dx * .2, dy, r * .4]) }}, duration: .6, ease: "power2.out", immediateRender: false }}, t0);
        tl.to(el, {{ attr: {{ transform: T([dx, dy + 25, r]) }}, duration: 1.0, ease: "sine.inOut" }}, t0 + .6);
        tl.set(el, {{ attr: {{ transform: T([0, 0, 0]) }} }}, D.L.L6[0]);
      }});
      document.querySelectorAll(".s01-fn").forEach((el, i) => {{
        const x = +el.dataset.x + 29, y = +el.dataset.y + 13, r = ((i * 41) % 160) - 80, dx = (x < 590 ? -1 : 1) * (200 + (i * 67) % 520), dy = 975 - y - (i % 5) * 14;
        const t0 = FL + 1.0 + (i % 7) * .05, T = a => `translate(${{a[0]}},${{a[1]}}) rotate(${{a[2]}} ${{x}} ${{y}})`;
        tl.set(el, {{ attr: {{ opacity: 1 }} }}, t0);
        tl.fromTo(el, {{ attr: {{ transform: T([0, 0, 0]) }} }}, {{ attr: {{ transform: T([dx * .25, dy, r * .5]) }}, duration: .55, ease: "power2.out", immediateRender: false }}, t0);
        tl.to(el, {{ attr: {{ transform: T([dx, dy + 15, r]) }}, duration: 1.0, ease: "sine.inOut" }}, t0 + .55);
        tl.set(el, {{ attr: {{ opacity: 0, transform: T([0, 0, 0]) }} }}, D.L.L6[0]);
      }});
      tl.fromTo("#s01-cash", {{ attr: {{ opacity: 1 }} }}, {{ attr: {{ opacity: 0 }}, duration: .5, immediateRender: false }}, FL + 1.0);
      tl.set("#s01-cash", {{ attr: {{ opacity: 1 }} }}, D.L.L6[0]);
      OUT("#s01-fw", D.L.L6[0]); tl.set("#s01-flood", {{ attr: {{ opacity: 0 }} }}, D.L.L6[0]);
      // ---------- L6/L7: Gier – Rocco & Kai ----------
      BLUR(D.L.L6[0], 1); CAM("#s01-cam", D.L.L6[0], 1.5, 540, 1000, 0, 1000);
      CLOSE("R", D.L.L6[0]); FACE("R", "mg", D.L.L6[0]); BROW("R", 18, D.L.L6[0]); LOOK("R", 2, 0, D.L.L6[0]);
      tl.fromTo("#s01-cR svg", {{ rotation: 0 }}, {{ rotation: -2, duration: .3, yoyo: true, repeat: 3, transformOrigin: "50% 100%", immediateRender: false }}, D.gier);
      
      IN("#s01-oR", D.zehn - .3); ARM("R", "R", -60, D.zehn);
      OUT("#s01-oR", D.L.L7[0]);
      HIDE(D.L.L7[0], ["R"]); CLOSE("K", D.L.L7[0]);
      FACE("K", "ms", D.L.L7[0]); BROW("K", -12, D.L.L7[0]); SWEAT("K", D.L.L7[0] + .2, D.teil7);
      IN("#s01-oK", D.zw - .25); ARM("K", "L", 50, D.zw); OUT("#s01-oK", D.teil7);
      HIDE(D.teil7, ["K"]); SPLIT("R", 0, D.teil7); SPLIT("K", 1, D.teil7); ARM("R", "R", 0, D.teil7, .01); ARM("K", "L", 0, D.teil7, .01);
      FACE("R", "ms", D.teil7); BROW("R", 0, D.teil7); LOOK("R", 4, 0, D.teil7); LOOK("K", -4, 0, D.teil7); FACE("K", "mf", D.teil7);
      SLAM("#s01-lg", D.luegt); SHAKE(D.luegt); FACE("R", "mg", D.luegt); BROW("R", 18, D.luegt); BROW("K", 15, D.luegt); SWEAT("K", D.luegt, D.L.L8[0]);
      OUT("#s01-lg", D.L.L8[0]); HIDE(D.L.L8[0]);
      // ---------- L8: 18 Stunden später ----------
      DIM(D.L.L8[0], .35); CAM("#s01-cam", D.L.L8[0], 1.15, 540, 980, 0, 960);
      SLAM("#s01-clk", D.L.L8[0]); OUT("#s01-clk", D.keiner);
      IN("#s01-sb", D.keiner); tl.set("#s01-mx", {{ opacity: 0 }}, 0); SLAM("#s01-mx", D.drei); SHAKE(D.drei); PULSE("#s01-mx", D.drei + .3, 2);
      OUT("#s01-sb", D.L.L9[0]);
      // ---------- L9: Shelly wirft die Muschel ins Meer ----------
      DIM(D.L.L9[0], 0); BLUR(D.L.L9[0], 1); CAM("#s01-cam", D.L.L9[0], 1.4, 540, 1100, 0, 1050);
      ACT("S", D.sh9 - .05, 540 - 60 * 3.6, 1460 - 210 * 3.6 + 300, 3.6);
      tl.to("#s01-cS", {{ y: 1460 - 210 * 3.6, duration: .35, ease: "back.out(1.6)" }}, D.sh9 - .05);
      FACE("S", "ms", D.sh9); BROW("S", 14, D.sh9); LOOK("S", 0, 0, D.sh9);
      ARM("S", "R", -150, D.nimmt, .3);
      const hx = () => 540 - 60 * 3.6 + 109 * 3.6 - 48, hy = () => 1460 - 210 * 3.6 + 58 * 3.6 - 44;
      tl.fromTo("#s01-shell", {{ opacity: 0, x: hx(), y: hy(), scale: .3, rotation: 0 }}, {{ opacity: 1, scale: 1.2, duration: .3, ease: "back.out(2)" }}, D.nimmt + .25);
      tl.fromTo("#s01-shell", {{ rotation: -6 }}, {{ rotation: 6, duration: .2, yoyo: true, repeat: 5, immediateRender: false }}, D.nimmt + .55);
      CAM("#s01-cam", D.nimmt + .3, 1.7, 540, 1000, 1.0, 1000);
      tl.to("#s01-cS", {{ scale: 4.4, x: 540 - 60 * 4.4, y: 1500 - 210 * 4.4, duration: 1.0, ease: "power2.inOut" }}, D.nimmt + .3);
      tl.to("#s01-shell", {{ x: 540 - 60 * 4.4 + 109 * 4.4 - 48, y: 1500 - 210 * 4.4 + 58 * 4.4 - 44, scale: 1.45, duration: 1.0, ease: "power2.inOut" }}, D.nimmt + .3);
      ARM("S", "R", -200, D.wirft - .25, .15); ARM("S", "R", -40, D.wirft - .05, .12);
      tl.to("#s01-shell", {{ y: "-=700", x: "+=120", rotation: 360, scale: .8, duration: .3, ease: "power2.in" }}, D.wirft - .05);
      SHOT("#s01-sea", D.wirft + .25); HIDE(D.wirft + .25, ["S"]); BLUR(D.wirft + .25, 0);
      tl.fromTo("#s01-scam", {{ scale: 1.15, x: -80, y: -140 }}, {{ scale: 1.0, x: 0, y: 0, duration: 2.5, ease: "sine.out" }}, D.wirft + .25);
      tl.fromTo("#s01-shell", {{ x: 200, y: 1600, scale: 1.4, rotation: 0 }}, {{ x: 512, y: 1286, scale: .5, rotation: 720, duration: D.meer + .1 - (D.wirft + .25), ease: "power1.in", immediateRender: false }}, D.wirft + .25);
      tl.set("#s01-shell", {{ opacity: 0 }}, D.meer + .1);
      tl.fromTo("#s01-spl", {{ opacity: 1, y: 30, scale: .3 }}, {{ y: -40, scale: 1.3, duration: .35, ease: "power2.out", svgOrigin: "560 1330", immediateRender: false }}, D.meer + .1);
      tl.to("#s01-spl", {{ opacity: 0, y: 40, duration: .35 }}, D.meer + .45);
      tl.fromTo("#s01-rip", {{ opacity: 1, scale: .4 }}, {{ opacity: 0, scale: 2.4, svgOrigin: "560 1330", duration: 1.6, ease: "power1.out", immediateRender: false }}, D.meer + .15);
      SLAM("#s01-m1", D.meer + .35); SHAKE(D.meer + .1); OUT("#s01-m1", D.L.L10[0]);
      tl.fromTo(".wv", {{ x: -20 }}, {{ x: 20, duration: 1.2, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, D.wirft + .25);
      // ---------- L10: verrückt / Lücke ----------
      SHOT("#s01-world", D.L.L10[0]); BLUR(D.L.L10[0], 1); CAM("#s01-cam", D.L.L10[0], 1.5, 540, 1000, 0, 1000);
      ARM("S", "R", 0, D.L.L10[0], .01); BROW("S", 0, D.L.L10[0], .01);
      SPLIT("R", 0, D.L.L10[0]); SPLIT("K", 1, D.L.L10[0]); FACE("R", "mo", D.L.L10[0]); FACE("K", "mo", D.L.L10[0]); BROW("R", -16, D.L.L10[0]); BROW("K", -16, D.L.L10[0]);
      LOOK("R", 0, -3, D.L.L10[0]); LOOK("K", 0, -3, D.L.L10[0]); HOP("R", D.verr); HOP("K", D.verr + .08);
      tl.set("#s01-qa", {{ left: 230, top: 330 }}, 0); tl.set("#s01-qb", {{ left: 720, top: 330 }}, 0);
      IN("#s01-qa", D.verr); IN("#s01-qb", D.verr + .1); OUT("#s01-qa", D.luecke); OUT("#s01-qb", D.luecke);
      FACE("R", "mg", D.verr + .5); SHAKEH("R", D.verr + .5, 3);
      HIDE(D.luecke - .05, ["R", "K"]); DIM(D.luecke - .05, .35);
      IN("#s01-rl", D.luecke - .05);
      [2, 3].forEach((i, n) => {{ tl.to("#s01-r" + i, {{ background: "#ffe14a", scale: 1.04, duration: .2 }}, D.luecke + .4 + n * .3); tl.to(["#s01-r" + i + " span", "#s01-r" + i + " i"], {{ color: "#2a1a2e", duration: .2 }}, D.luecke + .4 + n * .3); }});
      tl.to(["#s01-r1", "#s01-r4", "#s01-r5"], {{ opacity: .35, duration: .2 }}, D.luecke + .4);
      OUT("#s01-rl", D.L.L11[0] + .1);
      // ---------- L11: 98 vs 99 ----------
      DIM(D.L.L11[0], .2);
      ACT("S", D.L.L11[0], 540 - 60 * 3.6, 653, 3.6); FACE("S", "ms", D.L.L11[0]); BROW("S", 10, D.L.L11[0]); LOOK("S", 0, 0, D.L.L11[0]);
      tl.fromTo("#s01-cS", {{ y: 1150 }}, {{ y: 653, duration: .4, ease: "back.out(1.4)", immediateRender: false }}, D.L.L11[0]);
      SLAM("#s01-c98", D.n98 - .1); SHAKE(D.n98);
      SLAM("#s01-c99", D.n99b - .1); PULSE("#s01-c99", D.n99b + .2, 2); HOP("S", D.sh11); NOD("S", D.n99b, 2);
      OUT("#s01-c98", D.L.L12[0]); OUT("#s01-c99", D.L.L12[0]);
      // ---------- L12: Shelly oder Flut ----------
      HIDE(D.L.L12[0], ["S"]); DIM(D.L.L12[0], 0);
      SPLIT("R", 0, D.L.L12[0]); SPLIT("K", 1, D.L.L12[0]); FACE("R", "mf", D.L.L12[0]); FACE("K", "mf", D.L.L12[0]); BROW("R", 22, D.L.L12[0]); BROW("K", 22, D.L.L12[0]);
      LOOK("R", 0, 0, D.L.L12[0]); LOOK("K", 0, 0, D.L.L12[0]); SWEAT("R", D.entw, D.L.L13[0]);
      SLAM("#s01-fw2", D.flut12 - .1); SHAKE(D.flut12); OUT("#s01-fw2", D.L.L13[0]);
      // ---------- L13: 3 Minuten / Glasvitrine / Abstimmung ----------
      HIDE(D.L.L13[0], ["R", "K"]); DIM(D.L.L13[0], .4);
      SLAM("#s01-f3", D.L.L13[0]); COUNT("#s01-f3d", 180, 176, D.L.L13[0] + .2, 4, v => "00:0" + Math.floor(Math.round(v) / 60) + ":" + String(Math.round(v) % 60).padStart(2, "0"));
      OUT("#s01-f3", D.schreibt - .1);
      SHOT("#s01-sand", D.schreibt - .1); DIM(D.schreibt - .1, 0);
      tl.fromTo("#s01-dcam", {{ scale: 1.1, x: -54, y: -96 }}, {{ scale: 1.0, x: 0, y: 0, duration: D.ploetz - D.schreibt, ease: "sine.out" }}, D.schreibt - .1);
      const drawD = Math.max(.8, D.ploetz - D.schreibt - .25);
      tl.fromTo("#s01-scr", {{ attr: {{ "stroke-dashoffset": 1000 }} }}, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: drawD, ease: "none", immediateRender: false }}, D.schreibt);
      tl.fromTo("#s01-hand", {{ x: 148, y: 560 }}, {{ x: 768, y: 560, duration: drawD, ease: "none", immediateRender: false }}, D.schreibt);
      tl.fromTo("#s01-hand", {{ rotation: -2 }}, {{ rotation: 2, y: "+=34", duration: .14, yoyo: true, repeat: Math.floor(drawD / .14), ease: "sine.inOut", immediateRender: false, transformOrigin: "0% 60%" }}, D.schreibt);
      SHOT("#s01-world", D.ploetz - .05); BLUR(D.ploetz - .05, 0); CAM("#s01-cam", D.ploetz - .05, 1.0, 540, 960, 0, 960); CAM("#s01-cam", D.ploetz - .05, 1.15, 560, 1050, 2.2, 960, "sine.inOut");
      IN("#s01-vc", D.ploetz - .05);
      COUNT("#s01-vcd", 0, 99, D.ploetz + .1, Math.max(1.2, D.alle + .55 - D.ploetz));
      tl.fromTo("#s01-vcb", {{ width: "0%" }}, {{ width: "100%", duration: Math.max(1.2, D.alle + .55 - D.ploetz), ease: "power1.inOut", immediateRender: false }}, D.ploetz + .1);
      tl.to("#s01-vcd", {{ color: "#3dfa95", duration: .1 }}, D.alle + .6);
      SLAM("#s01-wn", D.alle + .65); FLASH(D.alle + .65, .5); BURST(D.alle + .65, "1000px"); SHAKE(D.alle + .65);
      OUT("#s01-vc", D.L.L14[0]); OUT("#s01-wn", D.L.L14[0]);
      // ---------- L14: Was hat sie geschrieben? ----------
      BLUR(D.L.L14[0], 1); DIM(D.L.L14[0], .15);
      ACT("S", D.L.L14[0], 540 - 60 * 5.4, 1560 - 210 * 5.4 + 260, 5.4, .04); FACE("S", "ms", D.L.L14[0]); BROW("S", -10, D.L.L14[0]); LOOK("S", 4, -2, D.L.L14[0]);
      tl.set("#s01-qc", {{ left: 760, top: 560 }}, 0);
      IN("#s01-qq", D.L.L14[0]); tl.fromTo("#s01-qc", {{ opacity: 0, scale: .3, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 10, duration: .35, ease: "back.out(2.5)" }}, D.L.L14[0] + .3);
      tl.fromTo("#s01-qc", {{ y: 0 }}, {{ y: -20, duration: .5, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }}, D.L.L14[0] + .7);
      FACE("S", "mg", D.L.L14[0] + .9); BROW("S", -14, D.L.L14[0] + .9);
      SLAM("#s01-km", D.komm - .1); PULSE("#s01-km", D.komm + .3, 5);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["s01"] = tl;
    }})();
  </script>
</template>
'''

out = P/'scenes/s01.html'
dur = round(D['end'] + 1.2, 2)
out.write_text(html().replace('__DUR__', str(dur)))
print('Szene ok', D['end'])
