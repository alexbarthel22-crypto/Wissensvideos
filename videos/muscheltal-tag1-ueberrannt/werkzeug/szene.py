#!/usr/bin/env python3
"""„Tag 1 – Muschel-Tal wurde überrannt!“ (21.12.): scenes/s01.html aus timings.json.
Neue Form: Insel-Feed (Benachrichtigungs-Flut echter Erfolge/Einzüge), Ranglisten-Karten, Wunsch-Karten,
Geheimcode mit echtem Eingabefeld. Aufruf aus dem Projektordner: python3 werkzeug/szene.py"""
import json, csv, random
from pathlib import Path
P = Path(__file__).resolve().parent.parent
T = json.loads((P/'assets/voice/timings.json').read_text()); L = {l['id']: l for l in T['lines']}
st = lambda i: round(L[i]['start'], 3); en = lambda i: round(L[i]['end'], 3)
def w(lid, word, k=0):
    r = [x['start'] for x in L[lid]['words'] if x['display'].lower().startswith(word)]
    return round(r[k] if r else L[lid]['start'], 3)
rnd = random.Random(21)

D = dict(L={k: [st(k), en(k)] for k in L},
  was=w('L0a', 'was'), dg=w('L0a', 'das'), mt0=w('L0a', 'muschel'), ueb=w('L0a', 'überrannt'), tag=w('L0b', 'tag'), pas=w('L0b', 'passiert'),
  ang=w('L1', 'geangelt'), sam=w('L1', 'gesammelt'), lau=w('L1', 'gelaufen'), fei=w('L1', 'gefeiert'), ueba=w('L1', 'überall'),
  obe=w('L2', 'oben'), tr=w('L2', 'taler'), er=w('L2', 'erfolge'), kae=w('L2', 'gekämpft'),
  bud=w('L3', 'buddies'), wer=w('L3', 'wer'),
  wu=w('L4', 'wünsche'), wa=w('L4', 'wahr'),
  jam=w('L5', 'jamal'), hau=w('L5', 'haustier'), cap=w('L5', 'capybaras'), tie=w('L5', 'tierheim'),
  lil=w('L6', 'lilas'), arb=w('L6', 'arbeiten'), bae=w('L6', 'bäckerei'), geh=w('L6', 'gehalt'),
  kom=w('L7', 'kommentiert'), bau=w('L7', 'bauen'),
  psst=w('L8', 'psst'), gh=w('L8', 'geheimnisse'), zu=w('L8', 'zuerst'),
  gc=w('L9', 'geheimcode'), code=w('L9', 'weihnacht'),
  url10=w('L10', 'muscheltal'), tipp=w('L10', 'tipp'), scr=w('L10', 'scroll'), gc10=w('L10', 'geheimcode'), ueb10=w('L10', 'überraschung'),
  noch=w('L11', 'noch'), zieh=w('L11', 'zieh'), link=w('L11', 'link'), url11=w('L11', 'muscheltal'), seh=w('L11', 'sehen'),
  end=en('L11'))
DUR = round(D['end'] + 0.7, 3)

# ---------- Benachrichtigungs-Flut: echte Erfolge vom 20./21.12. + echte neue Bewohner ----------
E = json.loads((P/'werkzeug/erfolge_tag1.json').read_text())
rnd.shuffle(E)
R = [r['name'] for r in csv.DictReader(open(P.parent.parent/'muscheltal/daten/einwohner.csv'))][-14:]
feed = []
used = {}
for n, k, e, t in E:
    if used.get(n, 0) >= 2: continue
    used[n] = used.get(n, 0) + 1
    feed.append((e, n, f'Erfolg: {t}', '#ffd43b'))
for n in R: feed.append(('🏡', '@' + n.lstrip('@'), 'ist eingezogen!', '#1fd1c1'))
rnd.shuffle(feed)
# keine zwei gleichen Namen hintereinander
for i in range(1, len(feed)):
    if feed[i][1] == feed[i-1][1]:
        for j in range(i+1, len(feed)):
            if feed[j][1] != feed[i-1][1]: feed[i], feed[j] = feed[j], feed[i]; break
FEED_T0, FEED_T1, GAP = D['ueb'] - .1, D['L']['L2'][0] - .2, .34
NF = int((FEED_T1 - FEED_T0) / GAP)
feed = (feed * 3)[:NF]
NOT = ''.join(f'<div class="nt" id="s01-nt{k}"><i style="background:{c}">{e}</i><span><b>{n}</b><small>{t}</small></span><em>jetzt</em></div>' for k, (e, n, t, c) in enumerate(feed))

TALER = ['@buddiesmum91', '@luana.mus1c', '@miolone', '@e.l0780', '@lilas_85']
ERF = ['@buddiesmum91', '@luana.mus1c', '@miolone', '@miav.l.09', '@swg.seliii']
MED = ['🥇', '🥈', '🥉', '4', '5']
def board(i, title, names, top, grad):
    rows = ''.join(f'<div class="rw{" r1" if k == 0 else ""}" id="s01-r{i}{k}"><em>{MED[k]}</em><span>{n}</span>{"<i>👑</i>" if k == 0 else ""}</div>' for k, n in enumerate(names))
    return f'<div class="bo" id="s01-bo{i}" style="top:{top}px;background:{grad}"><h3>{title}</h3>{rows}</div>'
BOARDS = board(0, '🐚 Taler-Rangliste', TALER, 400, 'linear-gradient(160deg,#ff9f1c,#ff3d8b)') + board(1, '🏅 Erfolge-Rangliste', ERF, 1060, 'linear-gradient(160deg,#1fd1c1,#6b3cff)')

CAPY = '''<svg viewBox="0 0 520 400" width="520" height="400">
<ellipse cx="260" cy="372" rx="200" ry="20" fill="rgba(0,0,0,.22)"/>
<rect x="110" y="300" width="46" height="70" rx="20" fill="#7a4f2c"/><rect x="330" y="300" width="46" height="70" rx="20" fill="#7a4f2c"/>
<ellipse cx="290" cy="235" rx="190" ry="120" fill="#a8743f"/>
<ellipse cx="300" cy="200" rx="150" ry="70" fill="#b9854d" opacity=".6"/>
<rect x="170" y="310" width="48" height="62" rx="20" fill="#8f5f34"/><rect x="390" y="300" width="48" height="70" rx="20" fill="#8f5f34"/>
<path d="M150 120 C 150 70 210 50 250 70 L 300 110 C 300 180 270 230 210 240 C 140 240 120 200 120 170 Z" fill="#a8743f"/>
<rect x="40" y="120" width="190" height="130" rx="60" fill="#b07a44"/>
<ellipse cx="70" cy="170" rx="14" ry="10" fill="#3a2414"/><ellipse cx="66" cy="166" rx="5" ry="3" fill="#fff" opacity=".6"/>
<path d="M60 215 Q 80 228 100 215" stroke="#3a2414" stroke-width="6" fill="none" stroke-linecap="round"/>
<ellipse cx="160" cy="150" rx="13" ry="16" fill="#2a1a10"/><circle cx="164" cy="145" r="5" fill="#fff"/>
<ellipse cx="225" cy="85" rx="24" ry="18" fill="#7a4f2c"/><ellipse cx="225" cy="88" rx="13" ry="9" fill="#d29a6a"/>
<ellipse cx="135" cy="200" rx="22" ry="12" fill="#ff8fa3" opacity=".55"/>
<circle cx="205" cy="62" r="34" fill="#ff9f1c"/><path d="M205 30 q 8 -14 22 -12 q -6 12 -22 12" fill="#3fbf5a"/>
<ellipse cx="196" cy="52" rx="10" ry="7" fill="#fff" opacity=".45"/>
</svg>'''

COLS = ['#ffd43b', '#ff3d8b', '#1fd1c1', '#7bff7a', '#b98cff', '#ff9f1c', '#ffffff']
CF = ''; CFJ = []
for i in range(36):
    x = rnd.randint(0, 1060); d = rnd.uniform(3.2, 5.5); dl = rnd.uniform(0, 4); c = rnd.choice(COLS)
    CF += f'<i class="cf" id="s01-cf{i}" style="left:{x}px;width:{rnd.choice([14,18])}px;height:{rnd.choice([8,10,26])}px;background:{c}"></i>'
    CFJ.append([round(d, 2), round(dl, 2), rnd.choice([-1, 1])*rnd.randint(180, 720), rnd.randint(-120, 120)])
FWS = [[280, 620, '#ffd43b'], [800, 540, '#ff3d8b'], [540, 1250, '#1fd1c1'], [230, 1100, '#7bff7a']]
FW = ''.join(f'<i class="fw" id="s01-fw{f}_{k}" style="left:{x}px;top:{y}px;background:{c};box-shadow:0 0 14px {c}"></i>' for f, (x, y, c) in enumerate(FWS) for k in range(18))
SP = ''.join(f'<span class="sp" id="s01-sp{k}">{e}</span>' for k, e in enumerate('✨🎉✨🥳✨🎊✨⭐'))
QM = ''.join(f'<span class="qm" id="s01-qm{k}" style="left:{x}px;top:{y}px;font-size:{s}px">?</span>' for k, (x, y, s) in enumerate([(120, 520, 150), (820, 480, 190), (170, 1220, 170), (840, 1180, 140), (480, 380, 120), (90, 900, 110), (900, 880, 120)]))
CODE = ''.join(f'<span id="s01-cc{k}">{c}</span>' for k, c in enumerate('WEIHNACHT26'))
BLOB = ''.join(f'<div class="blob" id="s01-bl{k}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c}"></div>' for k, (x, y, s, c) in enumerate([(-200, 150, 760, '#ff3d8b'), (560, 700, 820, '#1fd1c1'), (-120, 1250, 700, '#ff9f1c'), (620, -80, 560, '#6b3cff')]))
DECO = ''.join(f'<span class="dc" id="s01-dc{k}" style="left:{x}px;top:{y}px;font-size:{s}px">{e}</span>' for k, (e, x, y, s) in enumerate([('🐚', 70, 300, 90), ('🌺', 930, 360, 80), ('⭐', 120, 1650, 70), ('🐚', 940, 1640, 80), ('🌴', 960, 1000, 90), ('🎄', 40, 1000, 80)]))

CSS = '''<style>
/*__COMMON_CSS__*/
@font-face { font-family:"Lilita One"; src:url("assets/fonts/LilitaOne-Regular.woff2") format("woff2"); }
.gb { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; background:linear-gradient(165deg,#3b0d6e 0%,#7a1f8f 38%,#e0367a 72%,#ff8a3d 100%); }
.blob { position:absolute; border-radius:50%; filter:blur(90px); opacity:.55; }
.dc { position:absolute; line-height:1; opacity:.55; filter:drop-shadow(0 8px 0 rgba(0,0,0,.18)); }
.stripes { position:absolute; inset:0; background:repeating-linear-gradient(135deg,rgba(255,255,255,.045) 0 40px,rgba(255,255,255,0) 40px 110px); }
.vg { position:absolute; inset:0; background:radial-gradient(circle at 50% 42%,rgba(0,0,0,0) 35%,rgba(30,0,40,.6) 100%); }
.al { position:absolute; left:0; top:0; width:1080px; height:1920px; box-shadow:inset 0 0 0 30px rgba(255,20,50,.95),inset 0 0 260px 90px rgba(255,0,40,.7); opacity:0; }
.redf { position:absolute; inset:0; background:radial-gradient(circle at 50% 45%,rgba(255,40,70,0) 15%,rgba(200,0,30,.6) 100%); opacity:0; }
.sir { position:absolute; top:150px; font-size:150px; line-height:1; opacity:0; filter:drop-shadow(0 0 40px rgba(255,40,60,1)); }
.was { position:absolute; left:0; right:0; margin:0 auto; top:420px; width:fit-content; padding:10px 60px 30px; border:14px solid #fff; border-radius:40px; background:#ff1744; color:#fff; font:400 230px/1 "Lilita One",sans-serif; white-space:nowrap; text-shadow:0 10px 0 rgba(0,0,0,.25); box-shadow:0 0 0 10px #3b0d6e,0 0 140px rgba(255,23,68,.95),0 24px 60px rgba(0,0,0,.5); opacity:0; }
.omg { position:absolute; left:0; right:0; top:800px; text-align:center; font-size:330px; line-height:1; opacity:0; filter:drop-shadow(0 20px 0 rgba(0,0,0,.3)); }
.dim { position:absolute; inset:0; background:rgba(30,6,60,.0); }
.fl { position:absolute; inset:0; background:#fff; opacity:0; }
.cf { position:absolute; top:-60px; border-radius:3px; opacity:0; }
.fw { position:absolute; width:16px; height:16px; margin:-8px 0 0 -8px; border-radius:50%; opacity:0; }
.sp { position:absolute; left:500px; font-size:90px; line-height:1; opacity:0; }
.pill { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#fff; color:#3b0d6e; font:400 60px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #ffd43b,0 16px 40px rgba(0,0,0,.4); opacity:0; }
.stm { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:16px 50px 26px; border:12px solid #fff; border-radius:34px; background:linear-gradient(135deg,#ff3d8b,#ff9f1c); color:#fff; font:400 150px/1 "Lilita One",sans-serif; white-space:nowrap; text-shadow:0 8px 0 rgba(0,0,0,.2); box-shadow:0 0 0 8px #3b0d6e,0 24px 60px rgba(0,0,0,.5),0 0 120px rgba(255,61,139,.8); opacity:0; }
.ttl { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; text-align:center; font:400 110px/1.02 "Lilita One",sans-serif; color:#fff; white-space:nowrap; text-shadow:0 8px 0 rgba(0,0,0,.25),0 0 40px rgba(255,255,255,.3); opacity:0; }
.ttl em { font-style:normal; color:#ffd43b; }
/* Feed */
.nt { position:absolute; left:110px; width:860px; top:0; height:104px; display:flex; align-items:center; gap:20px; padding:0 26px 0 14px; box-sizing:border-box; border-radius:30px; background:rgba(255,255,255,.96); box-shadow:0 12px 30px rgba(20,0,40,.35); opacity:0; }
.nt i { flex:none; width:78px; height:78px; border-radius:24px; font-style:normal; font-size:50px; line-height:78px; text-align:center; }
.nt span { flex:1; min-width:0; }
.nt b { display:block; font:400 40px/1.05 "Lilita One",sans-serif; color:#3b0d6e; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.nt small { display:block; margin-top:4px; font:700 30px/1.1 Inter,Arial,sans-serif; color:#7a5a8f; white-space:nowrap; }
.nt em { font:700 26px Inter,Arial,sans-serif; font-style:normal; color:#ff3d8b; }
.ac { position:absolute; width:230px; height:230px; border-radius:50%; background:#fff; text-align:center; box-shadow:0 0 0 9px var(--c),0 20px 40px rgba(0,0,0,.4); opacity:0; }
.ac i { display:block; padding-top:28px; font-size:110px; line-height:1; font-style:normal; }
.ac span { display:block; margin-top:8px; font:400 36px/1 "Lilita One",sans-serif; color:#3b0d6e; }
/* Ranglisten */
.bo { position:absolute; left:90px; width:900px; padding:22px 30px 26px; box-sizing:border-box; border-radius:46px; box-shadow:0 0 0 8px #fff,0 26px 60px rgba(0,0,0,.45); opacity:0; }
.bo h3 { margin:0 0 14px; text-align:center; font:400 66px/1 "Lilita One",sans-serif; color:#fff; white-space:nowrap; text-shadow:0 6px 0 rgba(0,0,0,.2); }
.rw { position:relative; display:flex; align-items:center; gap:22px; height:84px; margin-top:12px; padding:0 26px; border-radius:26px; background:rgba(255,255,255,.93); opacity:0; }
.rw em { flex:none; width:60px; text-align:center; font:400 50px/1 "Lilita One",sans-serif; font-style:normal; color:#3b0d6e; }
.rw span { font:400 50px/1 "Lilita One",sans-serif; color:#3b0d6e; white-space:nowrap; }
.rw.r1 { background:#ffd43b; }
.rw i { position:absolute; right:22px; top:6px; font-size:62px; font-style:normal; line-height:1; opacity:0; }
.ask { position:absolute; left:0; right:0; margin:0 auto; top:1620px; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#3b0d6e; color:#fff; font:400 58px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #ffd43b,0 14px 34px rgba(0,0,0,.4); opacity:0; }
/* Wünsche */
.bub { position:absolute; left:0; right:0; margin:0 auto; top:760px; width:520px; height:400px; border-radius:60px; background:#fff; box-shadow:0 0 0 10px #ffd43b,0 30px 70px rgba(0,0,0,.45); text-align:center; opacity:0; }
.bub:after { content:""; position:absolute; left:90px; bottom:-60px; border:40px solid transparent; border-top:50px solid #fff; border-left:10px solid transparent; }
.bub i { display:block; padding-top:50px; font-size:200px; line-height:1; font-style:normal; }
.shot { position:absolute; left:0; right:0; margin:0 auto; border-radius:34px; overflow:hidden; box-shadow:0 0 0 8px #fff,0 26px 60px rgba(0,0,0,.5); opacity:0; }
.shot img { display:block; width:100%; }
.who { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:12px 34px 18px; border-radius:999px; background:#ff3d8b; color:#fff; font:400 54px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #fff,0 12px 30px rgba(0,0,0,.35); opacity:0; }
.ok { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:14px 46px 22px; border:10px solid #fff; border-radius:30px; background:#22c55e; color:#fff; font:400 96px/1 "Lilita One",sans-serif; white-space:nowrap; transform:rotate(-5deg); box-shadow:0 18px 44px rgba(0,0,0,.45),0 0 80px rgba(34,197,94,.7); opacity:0; }
.capy { position:absolute; left:280px; top:1080px; width:520px; height:400px; opacity:0; }
.hrt { position:absolute; font-size:80px; line-height:1; opacity:0; }
.sign { position:absolute; left:0; right:0; margin:0 auto; top:960px; width:fit-content; padding:14px 40px 20px; border-radius:22px; background:#7a4f2c; color:#fff3d6; font:400 58px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 6px #f1c27d,0 14px 30px rgba(0,0,0,.4); opacity:0; }
.bk { position:absolute; left:220px; top:1010px; width:640px; height:470px; opacity:0; }
.bk .aw { position:absolute; left:0; right:0; top:0; height:120px; border-radius:30px 30px 10px 10px; background:repeating-linear-gradient(90deg,#ff3d8b 0 80px,#fff 80px 160px); box-shadow:0 10px 0 rgba(0,0,0,.15); }
.bk .ct { position:absolute; left:30px; right:30px; top:150px; height:300px; border-radius:26px; background:#f6d8a8; box-shadow:inset 0 -18px 0 rgba(0,0,0,.08),0 18px 40px rgba(0,0,0,.35); text-align:center; }
.bk .ct i { display:block; padding-top:36px; font-size:150px; font-style:normal; line-height:1; letter-spacing:-10px; }
.bk .ct b { display:block; margin-top:20px; font:400 66px/1 "Lilita One",sans-serif; color:#7a3d10; }
.coin { position:absolute; top:-100px; font-size:84px; line-height:1; opacity:0; }
.sal { position:absolute; left:0; right:0; margin:0 auto; top:1470px; width:fit-content; padding:14px 40px 20px; border-radius:999px; background:#ffd43b; color:#3b0d6e; font:400 64px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 14px 34px rgba(0,0,0,.4); opacity:0; }
.cin { position:absolute; left:90px; right:90px; top:1080px; height:150px; border-radius:75px; background:#fff; box-shadow:0 0 0 8px #1fd1c1,0 20px 50px rgba(0,0,0,.4); display:flex; align-items:center; padding:0 40px; gap:20px; opacity:0; overflow:hidden; }
.cin i { font-style:normal; font-size:70px; }
.cin span { flex:1; font:400 56px/1 "Lilita One",sans-serif; color:#3b0d6e; white-space:nowrap; overflow:hidden; }
.cin b { flex:none; width:100px; height:100px; border-radius:50%; background:#ff3d8b; color:#fff; font-size:56px; line-height:100px; text-align:center; }
.cur { display:inline-block; width:6px; height:60px; background:#ff3d8b; vertical-align:middle; margin-left:4px; }
.tool { position:absolute; left:0; right:0; top:1300px; text-align:center; font-size:150px; line-height:1; opacity:0; }
/* Geheimnisse */
.myst { position:absolute; inset:0; background:radial-gradient(circle at 50% 50%,rgba(60,10,120,.25),rgba(15,0,40,.85)); opacity:0; }
.qm { position:absolute; font:400 120px/1 "Lilita One",sans-serif; color:#d8b4ff; text-shadow:0 0 30px #b98cff,0 0 60px #6b3cff; opacity:0; }
.lock { position:absolute; left:0; right:0; top:760px; text-align:center; font-size:300px; line-height:1; opacity:0; filter:drop-shadow(0 0 50px rgba(185,140,255,.95)); }
/* Code */
.tk { position:absolute; left:80px; right:80px; top:640px; height:560px; border-radius:50px; background:linear-gradient(135deg,#ffe37a,#ffb020 55%,#ff8a3d); box-shadow:0 0 0 10px #fff,0 0 0 18px #3b0d6e,0 30px 80px rgba(0,0,0,.5),0 0 140px rgba(255,212,59,.7); text-align:center; opacity:0; overflow:hidden; }
.tk:before,.tk:after { content:""; position:absolute; top:240px; width:90px; height:90px; border-radius:50%; background:#7a1f8f; }
.tk:before { left:-45px; } .tk:after { right:-45px; }
.tk h4 { margin:56px 0 0; font:400 76px/1 "Lilita One",sans-serif; color:#3b0d6e; white-space:nowrap; }
.tk .cd { margin:44px auto 0; width:fit-content; padding:20px 40px 30px; border-radius:30px; background:#3b0d6e; font:400 108px/1 "Lilita One",sans-serif; color:#fff; letter-spacing:0; white-space:nowrap; box-shadow:inset 0 0 0 5px rgba(255,255,255,.25); }
.tk .cd span { display:inline-block; opacity:0; }
.tk p { margin:40px 0 0; font:400 56px/1 "Lilita One",sans-serif; color:#3b0d6e; white-space:nowrap; }
.shine { position:absolute; top:0; left:-300px; width:200px; height:100%; background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.7),rgba(255,255,255,0)); transform:skewX(-20deg); }
.ph { position:absolute; left:150px; top:500px; width:780px; height:1000px; border-radius:70px; background:#14102a; box-shadow:0 0 0 6px #fff,0 30px 80px rgba(0,0,0,.55); opacity:0; }
.ph .scr { position:absolute; left:22px; top:22px; right:22px; bottom:22px; border-radius:52px; overflow:hidden; background:#fff6e3; }
.ph .scr img { position:absolute; left:0; top:0; width:736px; }
.ph .nb { position:absolute; left:50%; top:30px; width:200px; height:36px; margin-left:-100px; border-radius:18px; background:#14102a; }
.hl { position:absolute; left:30px; top:512px; width:676px; height:262px; border-radius:30px; box-shadow:0 0 0 8px #ffd43b,0 0 50px #ffd43b; opacity:0; }
.fing { position:absolute; left:400px; top:1235px; font-size:150px; line-height:1; transform:rotate(-20deg); opacity:0; filter:drop-shadow(0 10px 12px rgba(0,0,0,.4)); }
.tap { position:absolute; width:110px; height:110px; margin:-55px 0 0 -55px; border-radius:50%; border:8px solid #fff; opacity:0; }
.st { position:absolute; left:0; right:0; margin:0 auto; top:300px; width:fit-content; display:flex; align-items:center; gap:18px; padding:12px 36px 18px 14px; border-radius:999px; background:#fff; color:#3b0d6e; font:400 58px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #1fd1c1,0 14px 34px rgba(0,0,0,.4); opacity:0; }
.st b { flex:none; width:80px; height:80px; border-radius:50%; background:#ff3d8b; color:#fff; font-weight:400; display:flex; align-items:center; justify-content:center; padding-bottom:6px; box-sizing:border-box; }
.gift { position:absolute; left:0; right:0; top:1300px; text-align:center; font-size:220px; line-height:1; opacity:0; filter:drop-shadow(0 0 40px rgba(255,212,59,.9)); }
.sur { position:absolute; left:0; right:0; margin:0 auto; top:1520px; width:fit-content; padding:14px 44px 22px; border-radius:30px; background:linear-gradient(135deg,#ff3d8b,#6b3cff); color:#fff; font:400 82px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 8px #fff,0 18px 44px rgba(0,0,0,.45); opacity:0; }
/* Finale */
.url { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; padding:18px 50px 26px; border-radius:999px; background:#fff; color:#d61f6e; font:400 100px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 9px #ff3d8b,0 0 90px 18px rgba(255,61,139,.6),0 20px 50px rgba(0,0,0,.4); opacity:0; }
.lib { position:absolute; left:0; right:0; margin:0 auto; width:fit-content; display:flex; align-items:center; gap:20px; padding:14px 36px 20px 16px; border-radius:999px; background:#fe2c55; color:#fff; font:400 70px/1 "Lilita One",sans-serif; white-space:nowrap; box-shadow:0 0 0 7px #fff,0 16px 40px rgba(0,0,0,.4); opacity:0; }
.lib i { font-style:normal; width:94px; height:94px; border-radius:50%; background:#fff; display:flex; align-items:center; justify-content:center; font-size:58px; }
</style>'''

BODY = f'''
<div id="root" data-composition-id="s01" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
 <div id="s01-stage" class="clip stage" data-start="0" data-duration="{DUR}" data-track-index="0">
  <div id="s01-dim" class="dim"></div>
  <div id="s01-gb" class="gb">{BLOB}<div class="stripes"></div>{DECO}</div>
  <div class="vg"></div>
  <div id="s01-myst" class="myst"></div>{QM}
  {NOT}
  <div id="s01-redf" class="redf"></div><div id="s01-al" class="al"></div><span id="s01-si0" class="sir" style="left:40px">🚨</span><span id="s01-si1" class="sir" style="left:890px">🚨</span>
  <div id="s01-was" class="was">WAS?!</div><div id="s01-omg" class="omg">😱</div>
  <div id="s01-dg" class="pill" style="top:1200px;font-size:74px;background:#ff1744;color:#fff;box-shadow:0 0 0 7px #fff,0 16px 40px rgba(0,0,0,.4)">🤯 Das gibt’s doch nicht!</div>
  <div id="s01-t1" class="pill" style="top:300px">🏝️ TAG 1 · MUSCHEL-TAL</div>
  <div id="s01-ue" class="stm" style="top:620px;transform:rotate(-6deg)">ÜBERRANNT!</div>
  <div id="s01-24" class="pill" style="top:900px;font-size:64px;box-shadow:0 0 0 7px #1fd1c1,0 16px 40px rgba(0,0,0,.4)">⏱️ 24 Stunden nach dem Start</div>
  <div id="s01-ac0" class="ac" style="left:70px;top:330px;--c:#1fd1c1"><i>🎣</i><span>geangelt</span></div>
  <div id="s01-ac1" class="ac" style="left:780px;top:360px;--c:#ffd43b"><i>🧩</i><span>gesammelt</span></div>
  <div id="s01-ac2" class="ac" style="left:110px;top:690px;--c:#ff3d8b"><i>🛴</i><span>gelaufen</span></div>
  <div id="s01-ac3" class="ac" style="left:740px;top:720px;--c:#b98cff"><i>🎉</i><span>gefeiert</span></div>
  <div id="s01-ub" class="pill" style="top:560px;font-size:72px;background:#ff3d8b;color:#fff;box-shadow:0 0 0 7px #fff,0 16px 40px rgba(0,0,0,.4)">🔥 Überall ist was los!</div>
  <div id="s01-ob" class="ttl" style="top:280px;font-size:84px">Jeder will <em>nach oben!</em> ⬆️</div>
  {BOARDS}
  <div id="s01-ask" class="ask">⚔️ Wer überholt als Nächstes?</div>
  <div id="s01-wt" class="ttl" style="top:420px">Eure <em>Wünsche</em><br>werden <em>wahr!</em></div>
  <div id="s01-bub" class="bub"><i>💬</i></div>
  <div id="s01-wsp" class="ttl" style="top:1290px;font-size:200px">✨</div>
  <div id="s01-s1" class="shot" style="top:300px;width:620px"><img src="assets/img/kommentar_jamal.png"></div>
  <div id="s01-w1" class="who" style="top:1010px">💬 @jamalo825</div>
  <div id="s01-sg" class="sign">🐾 Tierheim Pfotenkuss</div>
  <div id="s01-cp" class="capy">{CAPY}</div>
  <div id="s01-h0" class="hrt" style="left:230px;top:1110px">💖</div><div id="s01-h1" class="hrt" style="left:780px;top:1080px">💕</div><div id="s01-h2" class="hrt" style="left:500px;top:1050px">💗</div>
  <div id="s01-cn" class="pill" style="top:1430px;font-size:66px">🦫 Capybaras adoptieren!</div>
  <div id="s01-ok1" class="ok" style="top:1560px;font-size:80px">✅ UMGESETZT!</div>
  <div id="s01-s2" class="shot" style="top:330px;width:560px"><img src="assets/img/kommentar_lilas.png"></div>
  <div id="s01-w2" class="who" style="top:920px">💬 @lilas_85</div>
  <div id="s01-bk" class="bk"><div class="aw"></div><div class="ct"><i>🥐🥖🍪</i><b>BÄCKEREI</b></div></div>
  {''.join(f'<span class="coin" id="s01-co{k}" style="left:{x}px">🐚</span>' for k, x in enumerate([160, 330, 520, 700, 860, 250, 610, 800, 420]))}
  <div id="s01-sal" class="sal">💼 Job · 🐚 Gehalt im Spiel</div>
  <div id="s01-ok2" class="ok" style="top:1600px;font-size:80px">✅ UMGESETZT!</div>
  <div id="s01-km" class="ttl" style="top:480px;font-size:100px">💬 <em>Kommentiert</em><br>eure Wünsche!</div>
  <div id="s01-cin" class="cin"><i>💬</i><span id="s01-cit"></span><b>➤</b></div>
  <div id="s01-tool" class="tool">🛠️✨🏝️</div>
  <div id="s01-bt" class="pill" style="top:1500px;font-size:62px">Wir bauen sie ins Spiel ein!</div>
  <div id="s01-ps" class="pill" style="top:300px;background:#3b0d6e;color:#fff;box-shadow:0 0 0 7px #b98cff,0 16px 40px rgba(0,0,0,.4)">🤫 Psst …</div>
  <div id="s01-lk" class="lock">🔐</div>
  <div id="s01-gt" class="ttl" style="top:1130px;font-size:120px;color:#e9d5ff;text-shadow:0 0 30px #b98cff,0 8px 0 rgba(0,0,0,.3)">GEHEIMNISSE</div>
  <div id="s01-zu" class="pill" style="top:1340px;box-shadow:0 0 0 7px #b98cff,0 16px 40px rgba(0,0,0,.4)">🔎 Wer findet sie zuerst?</div>
  <div id="s01-tk" class="tk"><div class="shine" id="s01-shine"></div><h4>🎁 DEIN GEHEIMCODE</h4><div class="cd">{CODE}</div><p>Gilt für eine Überraschung!</p></div>
  <div id="s01-st1" class="st"><b>1</b>🌐 muscheltal.de</div>
  <div id="s01-st2" class="st"><b>2</b>🐚 „Deine Muschel-Taler“</div>
  <div id="s01-st3" class="st"><b>3</b>🔑 Runter zum Geheimcode</div>
  <div id="s01-ph" class="ph"><div class="scr"><img id="s01-im0" src="assets/img/code_leer.png"><img id="s01-im1" src="assets/img/code_voll.png" style="opacity:0"><div id="s01-hl" class="hl"></div></div><div class="nb"></div></div>
  <div id="s01-tap" class="tap" style="left:440px;top:1228px"></div>
  <div id="s01-fg" class="fing">👆</div>
  <div id="s01-gf" class="gift">🎁</div>
  <div id="s01-sur" class="sur">✨ ÜBERRASCHUNG!</div>
  <div id="s01-nd" class="pill" style="top:300px;font-size:70px">🤔 Noch nicht dabei?</div>
  <div id="s01-zh" class="stm" style="top:560px;font-size:118px;transform:rotate(-4deg)">🏡 ZIEH EIN!</div>
  <div id="s01-lb" class="lib" style="top:900px"><i>👤</i><b>LINK IN BIO</b><span>⬆️</span></div>
  <div id="s01-url" class="url" style="top:1100px">🌐 muscheltal.de</div>
  <div id="s01-si" class="pill" style="top:1340px;font-size:66px;background:#ffd43b">🏝️ Wir sehen uns auf der Insel!</div>
  {FW}{CF}{SP}
  <div id="s01-fl" class="fl"></div>
 </div>
</div>'''

JS = '''<script>
(() => {
 /*__CUE_HELPERS__*/
 const D = __DATA__, CFJ = __CFJ__, NF = __NF__, FT0 = __FT0__, GAP = __GAP__;
 const tl = gsap.timeline({ paused: true }); const LL = D.L;
 const IN = (s, t, o) => tl.fromTo(s, Object.assign({ opacity: 0, scale: .6, y: 40 }, o || {}), { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(2.2)", immediateRender: false }, t);
 const OUT = (s, t) => tl.to(s, { opacity: 0, scale: .85, duration: .18, ease: "power2.in" }, t - .18);
 const SLAM = (s, t, r) => tl.fromTo(s, { opacity: 0, scale: 2.4, rotation: r || 0 }, { opacity: 1, scale: 1, rotation: r || 0, duration: .24, ease: "back.out(2.5)", immediateRender: false }, t);
 const FLASH = (t, o) => tl.fromTo("#s01-fl", { opacity: o || .35 }, { opacity: 0, duration: .25, immediateRender: false }, t);
 const PULSE = (s, t, n, k) => tl.fromTo(s, { scale: 1 }, { scale: k || 1.07, duration: .2, yoyo: true, repeat: n || 3, ease: "sine.inOut", immediateRender: false }, t);
 const SHAKE = (t, s) => tl.fromTo("#s01-stage", { x: 0, y: 0 }, { x: s || 14, y: -(s || 14) * .6, duration: .05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }, t);
 const GB = (t, v) => tl.fromTo("#s01-gb", { opacity: 1 - v }, { opacity: v, duration: .2, immediateRender: false }, t);
 const BURST = (t, y) => [[-330,-140],[300,-170],[-280,110],[340,90],[-40,-240],[60,180],[-180,-30],[200,10]].forEach(([dx, dy], k) => {
   tl.fromTo("#s01-sp" + k, { opacity: 0, x: 0, y: 0, top: y, scale: .3, rotation: 0 }, { opacity: 1, x: dx, y: dy, scale: 1.1, rotation: k * 45, duration: .35, ease: "power3.out", immediateRender: false }, t);
   tl.to("#s01-sp" + k, { opacity: 0, scale: .4, duration: .25 }, t + .45); });
 const FIRE = (f, t) => { for (let k = 0; k < 18; k++) { const a = k / 18 * Math.PI * 2, r = 200 + (k % 3) * 45;
   tl.fromTo("#s01-fw" + f + "_" + k, { opacity: 1, x: 0, y: 0, scale: 1.2 }, { x: Math.cos(a) * r, y: Math.sin(a) * r + 40, scale: .3, opacity: 0, duration: 1.1, ease: "power2.out", immediateRender: false }, t); } };
 const CONF = (t, sp) => CFJ.forEach((c, i) => { const [d, dl, rot, dx] = c; tl.fromTo("#s01-cf" + i, { opacity: 1, y: -80 - dl * 150, x: 0, rotation: 0 }, { y: 2100, x: dx, rotation: rot, duration: d * (sp || 1), ease: "none", immediateRender: false }, t); tl.set("#s01-cf" + i, { opacity: 0 }, t + d * (sp || 1)); });
 // Hintergrund lebt
 [0,1,2,3].forEach(k => tl.fromTo("#s01-bl" + k, { x: 0, y: 0, scale: 1 }, { x: (k % 2 ? -1 : 1) * 160, y: (k < 2 ? 1 : -1) * 120, scale: 1.25, duration: 6, yoyo: true, repeat: Math.ceil(D.end / 6), ease: "sine.inOut" }, 0));
 [0,1,2,3,4,5].forEach(k => tl.fromTo("#s01-dc" + k, { y: 0, rotation: -8 }, { y: -30, rotation: 8, duration: 1.6 + k * .2, yoyo: true, repeat: Math.ceil(D.end / 1.6), ease: "sine.inOut" }, 0));
 tl.set("#s01-gb", { opacity: 0 }, 0);
 // ===== FEED: Benachrichtigungs-Flut (Karte) =====
 for (let k = 0; k < NF; k++) { const t = FT0 + k * GAP, d = 1.5;
   tl.fromTo("#s01-nt" + k, { opacity: 0, y: 1640, x: 160, scale: .9 }, { opacity: 1, x: 0, scale: 1, duration: .22, ease: "back.out(2)", immediateRender: false }, t);
   tl.fromTo("#s01-nt" + k, { y: 1640 }, { y: 1640 - 4.4 * 118, duration: d, ease: "none", immediateRender: false }, t);
   tl.to("#s01-nt" + k, { opacity: 0, scale: .9, duration: .2 }, Math.min(t + d - .2, LL.L2[0] - .35)); }
 // HOOK
 tl.fromTo("#s01-stage", { scale: 1.25 }, { scale: 1, duration: .35, ease: "power3.out" }, 0);
 // Alarm-Phase: fassungslos
 tl.fromTo("#s01-al", { opacity: 1 }, { opacity: .25, duration: .18, yoyo: true, repeat: Math.floor((D.ueb - .1) / .18) - 1, ease: "none", immediateRender: false }, 0);
 tl.fromTo("#s01-redf", { opacity: .9 }, { opacity: .3, duration: .18, yoyo: true, repeat: Math.floor((D.ueb - .1) / .18) - 1, ease: "none", immediateRender: false }, 0);
 tl.set(["#s01-al","#s01-redf"], { opacity: 0 }, D.ueb - .05);
 [0,1].forEach(k => { tl.fromTo("#s01-si" + k, { opacity: 1, scale: 1, rotation: -15 }, { rotation: 15, scale: 1.15, duration: .12, yoyo: true, repeat: Math.floor((D.ueb - .1) / .12) - 1, ease: "sine.inOut", immediateRender: false }, 0); tl.to("#s01-si" + k, { opacity: 0, scale: .3, duration: .15 }, D.ueb - .1); });
 SLAM("#s01-was", D.was); SHAKE(D.was + .02, 22); FLASH(D.was, .7);
 tl.fromTo("#s01-was", { rotation: -4 }, { rotation: 4, duration: .07, yoyo: true, repeat: 9, ease: "none", immediateRender: false }, D.was + .25);
 tl.fromTo("#s01-omg", { opacity: 0, scale: .2, y: 100 }, { opacity: 1, scale: 1, y: 0, duration: .3, ease: "back.out(3)", immediateRender: false }, D.dg - .1);
 tl.fromTo("#s01-omg", { scale: 1 }, { scale: 1.12, duration: .1, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, D.dg + .25);
 SLAM("#s01-dg", D.dg + .05); SHAKE(D.dg + .1, 12);
 tl.fromTo("#s01-stage", { scale: 1 }, { scale: 1.08, duration: .09, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.dg);
 tl.fromTo("#s01-stage", { scale: 1 }, { scale: 1.1, duration: .09, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, D.mt0);
 SHAKE(D.mt0, 16); FLASH(D.mt0, .4);
 ["#s01-was","#s01-omg","#s01-dg"].forEach(s => OUT(s, D.ueb - .02));
 IN("#s01-t1", D.ueb - .1); SLAM("#s01-ue", D.ueb - .15, -6); SHAKE(D.ueb, 24); FLASH(D.ueb, .8); FIRE(0, D.ueb); FIRE(1, D.ueb + .15); FIRE(2, D.ueb + .3); FIRE(3, D.ueb + .45); BURST(D.ueb, "780px"); BURST(D.ueb + .5, "1100px");
 tl.fromTo("#s01-ue", { scale: 1 }, { scale: 1.08, duration: .16, yoyo: true, repeat: 5, immediateRender: false }, D.ueb + .3);
 CONF(D.ueb - .1, .7);
 IN("#s01-24", D.tag - .1); PULSE("#s01-24", D.pas, 1);
 ["#s01-t1","#s01-ue","#s01-24"].forEach(s => OUT(s, LL.L1[0]));
 // L1: Aktivitäten
 FLASH(LL.L1[0] - .02, .3);
 [[0, D.ang], [1, D.sam], [2, D.lau], [3, D.fei]].forEach(([k, t]) => { tl.fromTo("#s01-ac" + k, { opacity: 0, scale: .2, rotation: -30 }, { opacity: 1, scale: 1, rotation: 0, duration: .32, ease: "back.out(2.6)", immediateRender: false }, t - .12);
   tl.fromTo("#s01-ac" + k, { y: 0 }, { y: -16, duration: .3, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, t + .25); });
 tl.to(["#s01-ac0","#s01-ac1","#s01-ac2","#s01-ac3"], { y: -40, duration: .25 }, D.ueba - .3);
 SLAM("#s01-ub", D.ueba - .1); SHAKE(D.ueba, 8); FIRE(2, D.ueba); FIRE(3, D.ueba + .2);
 ["#s01-ac0","#s01-ac1","#s01-ac2","#s01-ac3","#s01-ub"].forEach(s => OUT(s, LL.L2[0]));
 // L2/L3: Ranglisten (Grafik)
 GB(LL.L2[0] - .15, 1); FLASH(LL.L2[0] - .1, .4);
 SLAM("#s01-ob", LL.L2[0] + .05);
 tl.fromTo("#s01-bo0", { opacity: 0, x: -900, rotation: -6 }, { opacity: 1, x: 0, rotation: 0, duration: .45, ease: "back.out(1.6)", immediateRender: false }, D.tr - .25);
 tl.fromTo("#s01-bo1", { opacity: 0, x: 900, rotation: 6 }, { opacity: 1, x: 0, rotation: 0, duration: .45, ease: "back.out(1.6)", immediateRender: false }, D.er - .25);
 [0,1].forEach(b => [4,3,2,1,0].forEach((k, j) => tl.fromTo("#s01-r" + b + k, { opacity: 0, x: 80 }, { opacity: 1, x: 0, duration: .22, ease: "back.out(2)", immediateRender: false }, (b ? D.er : D.tr) + .1 + j * .12)));
 tl.to("#s01-ob", { opacity: 0, duration: .2 }, D.kae + .2);
 tl.to("#s01-bo0", { y: -110, duration: .3 }, D.kae + .2); tl.to("#s01-bo1", { y: -100, duration: .3 }, D.kae + .2);
 // buddiesmum91 vorne in beiden
 [0,1].forEach(b => { tl.fromTo("#s01-r" + b + "0", { scale: 1 }, { scale: 1.07, duration: .18, yoyo: true, repeat: 7, immediateRender: false }, D.bud - .1);
   tl.fromTo("#s01-r" + b + "0 i", { opacity: 0, y: -60, scale: .3 }, { opacity: 1, y: 0, scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }, D.bud - .05); });
 FLASH(D.bud, .3); BURST(D.bud, "600px"); FIRE(1, D.bud); FIRE(0, D.bud + .2);
 IN("#s01-ask", D.wer - .1); PULSE("#s01-ask", D.wer + .3, 3);
 ["#s01-bo0","#s01-bo1","#s01-ask"].forEach(s => OUT(s, LL.L4[0]));
 // L4: Wünsche werden wahr
 SLAM("#s01-wt", D.wu - .2); IN("#s01-bub", LL.L4[0] + .05);
 tl.fromTo("#s01-bub", { rotation: -6 }, { rotation: 6, duration: .2, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, LL.L4[0] + .4);
 SLAM("#s01-wsp", D.wa - .1); FLASH(D.wa, .45); BURST(D.wa, "1000px"); FIRE(2, D.wa); CONF(D.wa - .2, .6);
 ["#s01-wt","#s01-bub","#s01-wsp"].forEach(s => OUT(s, LL.L5[0]));
 // L5: Jamal – Capybaras
 tl.fromTo("#s01-s1", { opacity: 0, y: 200, rotation: 8, scale: .7 }, { opacity: 1, y: 0, rotation: -3, scale: 1, duration: .4, ease: "back.out(1.8)", immediateRender: false }, LL.L5[0] - .1);
 IN("#s01-w1", D.jam + .1);
 tl.to("#s01-s1", { scale: .62, y: -150, rotation: -5, duration: .35, ease: "power2.inOut" }, D.cap - .45);
 tl.to("#s01-w1", { y: -420, scale: .9, duration: .35, ease: "power2.inOut" }, D.cap - .45);
 tl.fromTo("#s01-cp", { opacity: 0, y: 300, scale: .5 }, { opacity: 1, y: -180, scale: 1, duration: .4, ease: "back.out(2)", immediateRender: false }, D.cap - .15);
 tl.fromTo("#s01-cp", { rotation: -3 }, { rotation: 3, duration: .3, yoyo: true, repeat: 9, ease: "sine.inOut", immediateRender: false }, D.cap + .3);
 [0,1,2].forEach(k => tl.fromTo("#s01-h" + k, { opacity: 0, y: 0, scale: .3 }, { opacity: 1, y: -260, scale: 1.1, duration: 1.4, ease: "power1.out", immediateRender: false }, D.cap + .1 + k * .25));
 [0,1,2].forEach(k => tl.to("#s01-h" + k, { opacity: 0, duration: .3 }, D.cap + 1.3 + k * .25));
 IN("#s01-cn", D.cap + .15); tl.fromTo("#s01-sg", { opacity: 0, y: -80 }, { opacity: 1, y: -230, duration: .3, ease: "back.out(2)", immediateRender: false }, D.tie - .1);
 SLAM("#s01-ok1", D.tie + .35, -5); FLASH(D.tie + .35, .3); BURST(D.tie + .35, "1420px");
 tl.set("#s01-ok1", { rotation: -5 }, D.tie + .6);
 ["#s01-s1","#s01-w1","#s01-cp","#s01-cn","#s01-sg","#s01-ok1"].forEach(s => OUT(s, LL.L6[0]));
 // L6: Lilas – Bäckerei
 tl.fromTo("#s01-s2", { opacity: 0, y: 200, rotation: -8, scale: .7 }, { opacity: 1, y: 0, rotation: 3, scale: 1, duration: .4, ease: "back.out(1.8)", immediateRender: false }, LL.L6[0] - .1);
 IN("#s01-w2", D.lil + .05);
 tl.to("#s01-s2", { scale: .7, y: -110, duration: .35, ease: "power2.inOut" }, D.bae - .5);
 tl.to("#s01-w2", { y: -230, duration: .35, ease: "power2.inOut" }, D.bae - .5);
 tl.fromTo("#s01-bk", { opacity: 0, y: 300, scale: .5 }, { opacity: 1, y: -40, scale: 1, duration: .4, ease: "back.out(2)", immediateRender: false }, D.bae - .2);
 [0,1,2,3,4,5,6,7,8].forEach(k => tl.fromTo("#s01-co" + k, { opacity: 1, y: 0, rotation: 0 }, { y: 1500 + (k % 3) * 120, rotation: 360 * (k % 2 ? 1 : -1), duration: 1.2 + (k % 3) * .2, ease: "power1.in", immediateRender: false }, D.geh - .25 + k * .07));
 IN("#s01-sal", D.geh - .1); PULSE("#s01-sal", D.geh + .3, 3);
 SLAM("#s01-ok2", LL.L6[1] - .45, -5); FLASH(LL.L6[1] - .45, .3);
 tl.set("#s01-ok2", { rotation: -5 }, LL.L6[1] - .2);
 [0,1,2,3,4,5,6,7,8].forEach(k => tl.set("#s01-co" + k, { opacity: 0 }, LL.L7[0]));
 ["#s01-s2","#s01-w2","#s01-bk","#s01-sal","#s01-ok2"].forEach(s => OUT(s, LL.L7[0]));
 // L7: Kommentiert eure Wünsche
 SLAM("#s01-km", D.kom - .15); SHAKE(D.kom, 8);
 IN("#s01-cin", LL.L7[0] + .1);
 const txt = "Ich wünsche mir …✨"; const o = { v: 0 };
 tl.fromTo(o, { v: 0 }, { v: txt.length, duration: 1.3, ease: "none", immediateRender: false, onUpdate: () => { const e = document.querySelector("#s01-cit"); e.innerHTML = txt.slice(0, Math.round(o.v)) + '<i class="cur"></i>'; } }, D.kom + .1);
 tl.fromTo("#s01-tool", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.6)", immediateRender: false }, D.bau - .2);
 tl.fromTo("#s01-tool", { rotation: -6 }, { rotation: 6, duration: .15, yoyo: true, repeat: 5, immediateRender: false }, D.bau + .1);
 IN("#s01-bt", D.bau); FLASH(D.bau, .3);
 ["#s01-km","#s01-cin","#s01-tool","#s01-bt"].forEach(s => OUT(s, LL.L8[0]));
 // L8: Geheimnisse (Karte, dunkel)
 GB(LL.L8[0] - .15, 0);
 tl.fromTo("#s01-myst", { opacity: 0 }, { opacity: 1, duration: .4, immediateRender: false }, LL.L8[0] - .1);
 IN("#s01-ps", D.psst - .1);
 [0,1,2,3,4,5,6].forEach(k => { tl.fromTo("#s01-qm" + k, { opacity: 0, scale: .3, rotation: -20 }, { opacity: .9, scale: 1, rotation: 0, duration: .35, ease: "back.out(2.4)", immediateRender: false }, D.gh - .5 + k * .1);
   tl.fromTo("#s01-qm" + k, { y: 0 }, { y: -30, duration: .6, yoyo: true, repeat: 4, ease: "sine.inOut", immediateRender: false }, D.gh + k * .1); });
 tl.fromTo("#s01-lk", { opacity: 0, scale: .3 }, { opacity: 1, scale: 1, duration: .4, ease: "back.out(2.4)", immediateRender: false }, D.gh - .3);
 tl.fromTo("#s01-lk", { rotation: -8 }, { rotation: 8, duration: .12, yoyo: true, repeat: 9, immediateRender: false }, D.gh + .2);
 SLAM("#s01-gt", D.gh - .05); IN("#s01-zu", D.zu - .5); PULSE("#s01-zu", D.zu, 2);
 tl.to("#s01-myst", { opacity: 0, duration: .2 }, LL.L9[0] - .15);
 ["#s01-ps","#s01-lk","#s01-gt","#s01-zu","#s01-qm0","#s01-qm1","#s01-qm2","#s01-qm3","#s01-qm4","#s01-qm5","#s01-qm6"].forEach(s => OUT(s, LL.L9[0]));
 // L9: Geheimcode-Ticket
 GB(LL.L9[0] - .15, 1); FLASH(LL.L9[0] - .1, .4);
 tl.fromTo("#s01-tk", { opacity: 0, scale: .3, rotation: -12 }, { opacity: 1, scale: 1, rotation: 0, duration: .45, ease: "back.out(2)", immediateRender: false }, D.gc - .25);
 for (let k = 0; k < 11; k++) tl.fromTo("#s01-cc" + k, { opacity: 0, y: -60, scale: 2 }, { opacity: 1, y: 0, scale: 1, duration: .16, ease: "back.out(3)", immediateRender: false }, D.code - .05 + k * .07);
 tl.fromTo("#s01-shine", { x: 0 }, { x: 1300, duration: .7, ease: "power2.inOut", immediateRender: false }, D.code + .8);
 FLASH(D.code + .75, .4); SHAKE(D.code + .75, 10); BURST(D.code + .75, "900px"); FIRE(0, D.code + .75); FIRE(1, D.code + .9);
 PULSE("#s01-tk", D.code + 1, 2, 1.04);
 OUT("#s01-tk", LL.L10[0]);
 // L10: Wo eingeben – echtes Eingabefeld
 tl.fromTo("#s01-ph", { opacity: 0, y: 300 }, { opacity: 1, y: 0, duration: .4, ease: "back.out(1.6)", immediateRender: false }, LL.L10[0] - .05);
 tl.fromTo("#s01-im0", { y: 120 }, { y: 0, duration: .9, ease: "power2.out", immediateRender: false }, D.scr - .1);
 tl.fromTo("#s01-im1", { y: 120 }, { y: 0, duration: .9, ease: "power2.out", immediateRender: false }, D.scr - .1);
 IN("#s01-st1", D.url10 - .1); OUT("#s01-st1", D.tipp - .05);
 IN("#s01-st2", D.tipp - .05); OUT("#s01-st2", D.scr - .05);
 IN("#s01-st3", D.scr - .05);
 tl.fromTo("#s01-hl", { opacity: 0 }, { opacity: 1, duration: .2, immediateRender: false }, D.gc10 - .1);
 tl.fromTo("#s01-hl", { scale: 1 }, { scale: 1.03, duration: .2, yoyo: true, repeat: 5, immediateRender: false }, D.gc10 + .1);
 tl.fromTo("#s01-fg", { opacity: 0, x: 300, y: 400 }, { opacity: 1, x: 0, y: 0, duration: .4, ease: "power3.out", immediateRender: false }, D.gc10 - .3);
 tl.to("#s01-fg", { y: 20, scale: .92, duration: .08, yoyo: true, repeat: 1 }, D.gc10 + .15);
 tl.fromTo("#s01-tap", { opacity: .9, scale: .3 }, { opacity: 0, scale: 1.8, duration: .45, immediateRender: false }, D.gc10 + .2);
 tl.fromTo("#s01-im1", { opacity: 0 }, { opacity: 1, duration: .15, immediateRender: false }, D.gc10 + .3);
 tl.to("#s01-fg", { opacity: 0, x: 200, y: 300, duration: .3 }, D.ueb10 - .5);
 tl.to("#s01-ph", { scale: .82, y: -120, duration: .3 }, D.ueb10 - .35);
 tl.fromTo("#s01-gf", { opacity: 0, scale: .2, rotation: -20 }, { opacity: 1, scale: 1, rotation: 0, duration: .35, ease: "back.out(2.8)", immediateRender: false }, D.ueb10 - .15);
 tl.fromTo("#s01-gf", { rotation: -8 }, { rotation: 8, duration: .1, yoyo: true, repeat: 5, immediateRender: false }, D.ueb10 + .2);
 SLAM("#s01-sur", D.ueb10 + .05); FLASH(D.ueb10 + .05, .4); BURST(D.ueb10 + .1, "1300px"); FIRE(2, D.ueb10 + .1);
 ["#s01-ph","#s01-st3","#s01-gf","#s01-sur"].forEach(s => OUT(s, LL.L11[0]));
 // L11: Finale (Karte)
 GB(LL.L11[0] - .15, 0); FLASH(LL.L11[0] - .1, .4);
 IN("#s01-nd", D.noch - .05);
 SLAM("#s01-zh", D.zieh - .1, -4); SHAKE(D.zieh, 10); tl.set("#s01-zh", { rotation: -4 }, D.zieh + .3);
 SLAM("#s01-lb", D.link - .1); tl.fromTo("#s01-lb", { y: 0 }, { y: -18, duration: .16, yoyo: true, repeat: 7, immediateRender: false }, D.link + .25);
 SLAM("#s01-url", D.url11 - .1); SHAKE(D.url11, 10); PULSE("#s01-url", D.url11 + .3, 9);
 GB(D.seh - .3, 1);
 IN("#s01-si", D.seh - .1); FIRE(0, D.seh); FIRE(3, D.seh + .2); FIRE(1, D.seh + .4); FIRE(2, D.seh + .6); BURST(D.seh, "1340px"); CONF(D.seh - .5, .8);
 window.__timelines["s01"] = tl;
})();
</script>'''

html = '<template>\n' + CSS + BODY + '\n' + JS + '\n</template>\n'
html = (html.replace('__DATA__', json.dumps(D, ensure_ascii=False)).replace('__CFJ__', json.dumps(CFJ))
        .replace('__NF__', str(NF)).replace('__FT0__', str(FEED_T0)).replace('__GAP__', str(GAP)))
(P/'scenes/s01.html').write_text(html)
print('ok', DUR, 'feed', NF)
