"""Kulissen für 'Der Muschelschatz': Thronsaal im Muschelpalast, Glas-Vitrine mit goldenen Muscheln,
Goldmuschel-Wand (Hook), Meer bei Nacht (Wurf), Sand-Nahaufnahme (Schreiben)."""
import math, random
from figuren_wahl import mini
O = '#2a1a2e'

DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
  '<linearGradient id="s01-gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".45" stop-color="#ffcf3a"/><stop offset="1" stop-color="#c98a12"/></linearGradient>'
  '<linearGradient id="s01-gg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="1" stop-color="#b8780c"/></linearGradient>'
  '<symbol id="s01-gs" viewBox="-22 -22 44 40" overflow="visible"><path d="M0,16 L-19,-4 Q-14,-20 0,-20 Q14,-20 19,-4 Z" fill="url(#s01-gg)" stroke="#8a5a08" stroke-width="2"/>'
  '<path d="M0,16 L-11,-17 M0,16 L-4,-19.5 M0,16 L4,-19.5 M0,16 L11,-17 M0,16 L-17,-9 M0,16 L17,-9" stroke="#b07a10" stroke-width="1.6"/>'
  '<path d="M-6,12 L6,12 L4,18 L-4,18Z" fill="#e0a520" stroke="#8a5a08" stroke-width="1.5"/><path d="M-9,-14 Q-4,-18 2,-17" stroke="#fff" stroke-width="2.4" fill="none" opacity=".8" stroke-linecap="round"/></symbol>'
  '<symbol id="s01-bn" viewBox="0 0 120 56" overflow="visible"><rect x="2" y="2" width="116" height="52" rx="3" fill="#8fd19e" stroke="#2f6b45" stroke-width="2.5"/><rect x="8" y="7" width="104" height="42" rx="2" fill="none" stroke="#4f9a68" stroke-width="1.5"/><circle cx="34" cy="28" r="12" fill="#bfe8c8" stroke="#4f9a68" stroke-width="1.5"/><text x="34" y="33" text-anchor="middle" font-family="Lilita One" font-size="15" fill="#2f6b45">€</text><text x="98" y="22" text-anchor="middle" font-family="Lilita One" font-size="14" fill="#2f6b45">100</text><path d="M70,36 l8,-14 l8,14 l8,-14" stroke="#4f9a68" stroke-width="1.5" fill="none"/><rect x="52" y="0" width="14" height="56" fill="#f4ead2" stroke="#b9a77a" stroke-width="1.5"/></symbol><symbol id="s01-bnp" viewBox="0 0 120 56" overflow="visible"><rect x="2" y="2" width="116" height="52" rx="3" fill="#c7a6e8" stroke="#5a3a8a" stroke-width="2.5"/><rect x="8" y="7" width="104" height="42" rx="2" fill="none" stroke="#7d5bb0" stroke-width="1.5"/><circle cx="34" cy="28" r="12" fill="#e2d2f4" stroke="#7d5bb0" stroke-width="1.5"/><text x="34" y="33" text-anchor="middle" font-family="Lilita One" font-size="15" fill="#5a3a8a">€</text><text x="98" y="22" text-anchor="middle" font-family="Lilita One" font-size="14" fill="#5a3a8a">500</text><rect x="52" y="0" width="14" height="56" fill="#f4ead2" stroke="#b9a77a" stroke-width="1.5"/></symbol><symbol id="s01-bk" viewBox="0 0 64 26" overflow="visible"><rect x="1" y="1" width="62" height="24" rx="2" fill="#a9dcb5" stroke="#2f6b45" stroke-width="2"/><path d="M3,7 H61 M3,12 H61 M3,17 H61 M3,21 H61" stroke="#e8f6ea" stroke-width="1.4"/><rect x="26" y="0" width="12" height="26" fill="#f4ead2" stroke="#b9a77a" stroke-width="1.4"/></symbol>'
  '<filter id="s01-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
  '</defs></svg>')

def gs(x, y, s=1, r=0, o=1):
    return f'<use href="#s01-gs" x="-22" y="-22" width="44" height="40" transform="translate({x:.1f},{y:.1f}) rotate({r:.0f}) scale({s:.2f})" opacity="{o}"/>'

def pile(cx, base, w, h, n, seed):
    rnd = random.Random(seed); o = []
    for i in range(n):
        u = rnd.random(); v = rnd.random() ** .7
        x = cx + (u - .5) * w * (1 - .55 * v)
        y = base - v * h + rnd.uniform(-6, 6)
        o.append((y, gs(x, y, rnd.uniform(.8, 1.15), rnd.uniform(-35, 35))))
    return ''.join(s for _, s in sorted(o))

def cash(cx, base, w, h):
    o = []; bw, bh = 64, 26; rows = int(h // (bh - 2))
    for r in range(rows):
        n = max(1, int((w - r * 9) // (bw - 2)))
        x0 = cx - n * (bw - 2) / 2 + (r % 2) * 6
        for i in range(n):
            o.append(f'<use href="#s01-bk" x="{x0 + i*(bw-2):.0f}" y="{base - (r+1)*(bh-2):.0f}" width="{bw}" height="{bh}"/>')
    rnd = random.Random(8); ytop = base - rows * (bh - 2)
    for i in range(10):
        x = cx - w / 2 + 30 + i * (w - 80) / 9 + rnd.uniform(-6, 6); y = ytop - 22 + rnd.uniform(-4, 3)
        o.append(f'<use href="#s01-bn" x="{x:.0f}" y="{y:.0f}" width="58" height="27" transform="rotate({rnd.uniform(-9,9):.1f} {x+29:.0f} {y+13:.0f})"/>')
    o.append(f'<rect x="{cx-w/2:.0f}" y="{ytop:.0f}" width="{w:.0f}" height="{base-ytop:.0f}" fill="url(#s01-cshade)"/>')
    o.append('<linearGradient id="s01-cshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#001a10" stop-opacity=".35"/></linearGradient>')
    return ''.join(o)

def cube(cx=540, base=1200, W=360, H=360, D=70, flood=False):
    """Glasvitrine (Front + Oberseite angedeutet) mit Goldberg."""
    x0, x1, top = cx - W / 2, cx + W / 2, base - H
    o = [f'<g id="s01-cube">',
         f'<ellipse cx="{cx}" cy="{base+16}" rx="{W*.75:.0f}" ry="40" fill="#5fe08a" opacity=".22" filter="url(#s01-glow)"/>',
         f'<path d="M{x0},{base} L{x0+D},{base-D*.55} L{x1+D},{base-D*.55} L{x1},{base}Z" fill="#2a3170"/>',
         f'<rect x="{x0-14}" y="{base}" width="{W+D+28}" height="34" rx="6" fill="#151a48" stroke="#4ce0ff" stroke-width="3"/>',
         '<g id="s01-cash" opacity="1">' + cash(cx + D / 2, base - 4, W + D - 30, H * .9) + '</g>',
         f'<rect x="{x0+D}" y="{top-D*.55}" width="{W}" height="{H}" fill="rgba(160,230,255,.06)" stroke="rgba(190,240,255,.5)" stroke-width="3"/>',
         f'<path d="M{x0},{top} L{x0+D},{top-D*.55} L{x1+D},{top-D*.55} L{x1},{top}Z" fill="rgba(190,240,255,.16)" stroke="rgba(210,245,255,.8)" stroke-width="3"/>',
         f'<path d="M{x1},{top} L{x1+D},{top-D*.55} L{x1+D},{base-D*.55} L{x1},{base}Z" fill="rgba(160,230,255,.1)" stroke="rgba(190,240,255,.6)" stroke-width="3"/>',
         f'<rect id="s01-glass" x="{x0}" y="{top}" width="{W}" height="{H}" fill="rgba(170,235,255,.12)" stroke="rgba(220,250,255,.95)" stroke-width="4"/>',
         f'<path d="M{x0+30},{top+20} L{x0+90},{top+20} L{x0+20},{base-40}Z" fill="#fff" opacity=".12"/>',
         f'<clipPath id="s01-gc"><rect x="{x0}" y="{top}" width="{W}" height="{H}"/></clipPath><g clip-path="url(#s01-gc)"><rect id="s01-glint" x="{x0-160}" y="{top-60}" width="70" height="{H+120}" fill="#fff" opacity=".35" transform="translate(-300,0) skewX(-20)"/></g>',
         ''.join(f'<rect x="{px-7}" y="{top-6}" width="14" height="{H+8}" rx="4" fill="url(#s01-gpost)" stroke="#5a3a06" stroke-width="2"/>' for px in (x0, x1)),
         f'<rect x="{x0-12}" y="{top-14}" width="{W+24}" height="16" rx="5" fill="url(#s01-gpost)" stroke="#5a3a06" stroke-width="2"/>',
         f'<linearGradient id="s01-gpost" x1="0" x2="1"><stop offset="0" stop-color="#8a5a08"/><stop offset=".45" stop-color="#ffe9a0"/><stop offset="1" stop-color="#b07a14"/></linearGradient>',
         f'<path d="M{x1-70},{top+30} L{x1-50},{top+30} L{x1-130},{base-20} L{x1-150},{base-20}Z" fill="#fff" opacity=".08"/>',
         '</g>']
    return ''.join(o)

def hall():
    rnd = random.Random(3)
    o = [f'<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">',
         '<defs><linearGradient id="s01-hw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090c2c"/><stop offset="1" stop-color="#1b2266"/></linearGradient>'
         '<linearGradient id="s01-hf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a52"/><stop offset="1" stop-color="#070a26"/></linearGradient>'
         '<linearGradient id="s01-ws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a7a"/><stop offset=".62" stop-color="#5a3f8f"/><stop offset=".63" stop-color="#173a7a"/><stop offset="1" stop-color="#0c2152"/></linearGradient>'
         '<radialGradient id="s01-sp" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#s01-hw)"/>']
    # Bogenfenster mit Meerblick
    for i, cx in enumerate((180, 540, 900)):
        w, top, bot = 230, 330, 900
        o.append(f'<path d="M{cx-w/2},{bot} L{cx-w/2},{top+w/2} A{w/2},{w/2} 0 0 1 {cx+w/2},{top+w/2} L{cx+w/2},{bot}Z" fill="url(#s01-ws)" stroke="#ffcf3a" stroke-width="8"/>')
        for k in range(6):
            o.append(f'<circle cx="{cx+rnd.uniform(-90,90):.0f}" cy="{rnd.uniform(top+30,top+250):.0f}" r="{rnd.uniform(1.5,3):.1f}" fill="#fff" opacity=".8"/>')
        o.append(f'<path d="M{cx-w/2},{top+w/2+260} Q{cx},{top+w/2+240} {cx+w/2},{top+w/2+260}" stroke="#7fb4ff" stroke-width="3" fill="none" opacity=".5"/>')
        o.append(f'<path d="M{cx},{top} L{cx},{bot} M{cx-w/2},{top+w/2+120} L{cx+w/2},{top+w/2+120}" stroke="#ffcf3a" stroke-width="5" opacity=".8"/>')
    o.append('<circle cx="585" cy="520" r="44" fill="#fff6cf" opacity=".9"/><circle cx="585" cy="520" r="80" fill="#fff6cf" opacity=".12"/>')
    # Säulen mit Neonstreifen
    for x in (0, 360, 720, 1080):
        o.append(f'<rect x="{x-38}" y="200" width="76" height="760" fill="#121747" stroke="#2c357e" stroke-width="3"/>'
                 f'<rect x="{x-6}" y="230" width="12" height="700" rx="6" fill="#4ce0ff" filter="url(#s01-glow)" opacity=".9"/>')
    # Goldmuschel-Emblem
    o.append(gs(540, 250, 3.4, 0, 1))
    o.append('<rect x="0" y="940" width="1080" height="980" fill="url(#s01-hf)"/>'
             '<rect x="0" y="930" width="1080" height="14" fill="#2c357e"/>')
    # Neon-Ringe am Boden
    for rx, ry, op in ((520, 200, .9), (400, 150, .55), (280, 100, .35)):
        o.append(f'<ellipse cx="540" cy="1240" rx="{rx}" ry="{ry}" fill="none" stroke="#4ce0ff" stroke-width="5" opacity="{op}" filter="url(#s01-glow)"/>')
    o.append('<ellipse cx="540" cy="1240" rx="520" ry="200" fill="#4ce0ff" opacity=".05"/>')
    # Spotlights
    o.append('<path d="M480,0 L600,0 L760,1240 L320,1240Z" fill="url(#s01-sp)" opacity=".35"/>')
    o.append('</svg>')
    return ''.join(o)

def crowd():
    """Menge rund um den Ring: hinten (vor der Vitrine gezeichnet) und vorne."""
    rnd = random.Random(11)
    skins = ['#ffd9b8', '#e3a77c', '#c98e64', '#8d5a3b', '#f2c9a6']
    shirts = ['#2f8cff', '#3f9b5e', '#ff6fae', '#ffb02e', '#8b5cf6', '#e8143f', '#2ac7b5', '#555a74']
    hairs = ['#1d1d2b', '#8a4f2a', '#e0b15a', '#6b3a1e', '#d9dde3']
    back, front = [], []
    nums = rnd.sample(range(1, 100), 40)
    for i in range(40):
        a = math.pi * 2 * i / 40 + .04
        x = 540 + 500 * math.cos(a); y = 1240 + 190 * math.sin(a)
        s = 1.25 + .9 * (y - 1050) / 380
        g = (f'<g transform="translate({x:.0f},{y-40*s:.0f}) scale({s:.2f})"><rect x="-22" y="40" width="44" height="14" rx="4" fill="#232a6e" stroke="#4ce0ff" stroke-width="1.5"/>'
             + mini(rnd.choice(skins), rnd.choice(shirts), rnd.choice(hairs), nums[i]) + '</g>')
        g = f'<g class="s01-cw" data-x="{x:.0f}" data-y="{y:.0f}" transform="translate(0,0) rotate(0 {x:.0f} {y:.0f})">' + g + '</g>'
        (back if y < 1240 else front).append((y, g))
    f = lambda L: ''.join(g for _, g in sorted(L))
    return f(back), f(front)

def world():
    b, f = crowd()
    return (hall() + '<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0" overflow="visible">'
            + b + cube() +
            '<g id="s01-flood" opacity="0"><path d="M-200,0 Q0,-40 200,0 T600,0 T1000,0 T1400,0 L1400,1400 L-200,1400Z" fill="#1fa0ff" opacity=".78"/>'
            '<path d="M-200,0 Q0,-40 200,0 T600,0 T1000,0 T1400,0" stroke="#c9f1ff" stroke-width="10" fill="none"/></g>'
            + ''.join(f'<use class="s01-fn" href="#s01-{"bnp" if i % 4 == 0 else "bn"}" data-x="{380 + (i * 47) % 420}" data-y="{900 + (i * 61) % 300}" x="{380 + (i * 47) % 420}" y="{900 + (i * 61) % 300}" width="58" height="27" opacity="0" transform="translate(0,0) rotate(0 {409 + (i * 47) % 420} {913 + (i * 61) % 300})"/>' for i in range(34)) +
            ''
            + f + '</svg>')

def goldwall():
    rnd = random.Random(5); o = ['<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0"><rect width="1080" height="1920" fill="#1f4a30"/>']
    for r in range(-1, 38):
        for c in range(-1, 10):
            x = c * 122 + (61 if r % 2 else 0) + rnd.uniform(-4, 4); y = r * 54 + rnd.uniform(-3, 3)
            sym = '#s01-bnp' if rnd.random() < .22 else '#s01-bn'
            o.append(f'<use href="{sym}" x="{x:.0f}" y="{y:.0f}" width="120" height="56" transform="rotate({rnd.uniform(-4,4):.1f} {x+60:.0f} {y+28:.0f})"/>')
    for i in range(16):
        o.append(f'<g class="tw" transform="translate({rnd.uniform(60,1020):.0f},{rnd.uniform(100,1820):.0f})"><path d="M0,-22 L5,-5 L22,0 L5,5 L0,22 L-5,5 L-22,0 L-5,-5Z" fill="#fff"/></g>')
    o.append('<rect width="1080" height="1920" fill="url(#s01-gv)"/><defs><radialGradient id="s01-gv" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs></svg>')
    return ''.join(o)

def sea():
    rnd = random.Random(8)
    o = ['<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">'
         '<defs><linearGradient id="s01-sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b2a"/><stop offset="1" stop-color="#3b2f7a"/></linearGradient>'
         '<linearGradient id="s01-se" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16367a"/><stop offset="1" stop-color="#081538"/></linearGradient></defs>'
         '<rect width="1080" height="900" fill="url(#s01-sk)"/>']
    for i in range(50):
        o.append(f'<circle cx="{rnd.uniform(0,1080):.0f}" cy="{rnd.uniform(0,820):.0f}" r="{rnd.uniform(1.2,3.2):.1f}" fill="#fff" opacity="{rnd.uniform(.4,.95):.2f}"/>')
    o.append('<circle cx="760" cy="330" r="90" fill="#fff4c8"/><circle cx="760" cy="330" r="170" fill="#fff4c8" opacity=".1"/>'
             '<circle cx="735" cy="310" r="16" fill="#e8dcae"/><circle cx="790" cy="360" r="11" fill="#e8dcae"/>'
             '<rect y="880" width="1080" height="1040" fill="url(#s01-se)"/>'
             '<path d="M700,900 L820,900 L900,1500 L620,1500Z" fill="#fff4c8" opacity=".12"/>')
    for i in range(40):
        y = rnd.uniform(920, 1880); x = rnd.uniform(-50, 1050); w = rnd.uniform(60, 180)
        o.append(f'<path class="wv" d="M{x:.0f},{y:.0f} q{w/4:.0f},-10 {w/2:.0f},0 t{w/2:.0f},0" stroke="#7fb4ff" stroke-width="4" fill="none" opacity="{rnd.uniform(.25,.6):.2f}"/>')
    o.append('<g id="s01-rip" opacity="0"><ellipse cx="560" cy="1330" rx="60" ry="16" fill="none" stroke="#c9f1ff" stroke-width="6"/>'
             '<ellipse cx="560" cy="1330" rx="120" ry="32" fill="none" stroke="#c9f1ff" stroke-width="4" opacity=".6"/></g>')
    o.append('<g id="s01-spl" opacity="0">' + ''.join(
        f'<circle cx="{560+dx}" cy="{1320+dy}" r="{r}" fill="#c9f1ff"/>' for dx, dy, r in [(-40,-60,12),(30,-90,10),(0,-120,14),(-70,-30,9),(70,-40,11),(15,-50,8),(-20,-150,7),(50,-130,8)]) + '</g>')
    # Balkon-Geländer im Vordergrund
    o.append('<rect x="0" y="1700" width="1080" height="40" fill="#e8d6a8" stroke="#8a6a3a" stroke-width="4"/>')
    for x in range(30, 1080, 90):
        o.append(f'<rect x="{x}" y="1740" width="34" height="180" rx="12" fill="#d8c28e" stroke="#8a6a3a" stroke-width="4"/>')
    o.append('</svg>')
    return ''.join(o)

def sand():
    """Nahaufnahme der Glasvitrine (voller Geld) – Shelly schreibt mit Marker aufs Glas."""
    rnd = random.Random(4)
    o = ['<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0"><defs>'
         '<linearGradient id="s01-gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bff0ff" stop-opacity=".22"/><stop offset=".5" stop-color="#bff0ff" stop-opacity=".06"/><stop offset="1" stop-color="#bff0ff" stop-opacity=".18"/></linearGradient>'
         '<radialGradient id="s01-gv2" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient></defs>'
         '<rect width="1080" height="1920" fill="#16301f"/>']
    for r in range(-1, 24):
        for c in range(-1, 6):
            x = c * 210 + (105 if r % 2 else 0) + rnd.uniform(-6, 6); y = r * 84 + rnd.uniform(-4, 4)
            o.append(f'<use href="#s01-bk" x="{x:.0f}" y="{y:.0f}" width="212" height="86"/>')
    o.append('<rect width="1080" height="1920" fill="#0a1430" opacity=".28"/><rect width="1080" height="1920" fill="url(#s01-gl)"/>')
    o.append('<path d="M-40,0 L260,0 L-40,700Z" fill="#fff" opacity=".10"/><path d="M700,1920 L1080,1100 L1080,1300 L820,1920Z" fill="#fff" opacity=".07"/>')
    o.append('<rect x="0" y="0" width="1080" height="34" fill="url(#s01-gpost)"/><rect x="0" y="1886" width="1080" height="34" fill="url(#s01-gpost)"/>')
    o.append('<rect width="1080" height="1920" fill="url(#s01-gv2)"/>')
    o.append('<path id="s01-scr" pathLength="1000" d="M150,900 q20,-60 40,0 t40,0 q15,-80 30,-10 t30,10 q20,-40 40,0 q10,-70 25,-5 t35,5 q25,-50 45,0 t40,0 q15,-60 30,-5 t35,5 q20,-45 40,0 t45,0 q15,-70 30,-10 t35,10 q20,-40 40,0 t40,0" '
             'stroke="#ff2d6a" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1000" stroke-dashoffset="1000" style="filter:drop-shadow(0 0 10px rgba(255,45,106,.8))"/>')
    o.append('</svg>')
    return ''.join(o)
