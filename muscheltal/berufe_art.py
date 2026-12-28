"""💼 28.12.2026 (Alex): Berufe-Seite, jeder Arbeitsort mit eigenem gezeichneten Bild und eigenen Farben passend zum Beruf.
Ein Bild = Raum (Farben, Muster, Möbel) + Gegenstände aus popkunst.py. Neuer Ort: unten in ORT eintragen (sonst kommt das neutrale Strandbild)."""
import re, math
import popkunst as PK
K = '#2a1208'
A = {k.replace('\ufe0f', ''): v for k, v in PK.A.items()}
USED = {}
def vorrat():
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(f'<g id="{i}">' + re.sub(r'^<svg[^>]*>|</svg>$', '', A[e]) + '</g>' for e, i in USED.items()) + '</defs></svg>'
def ding(e, x, y, s=1.0, dreh=0):
    """Gegenstand aus popkunst: x = Mitte, y = Unterkante, s = Größe (1 = 32 px)"""
    if e not in USED:  # jede Zeichnung steht nur einmal in der Seite (vorrat()), hier nur ein Verweis
        USED[e] = 'bz' + str(len(USED))
    b = f'<use href="#{USED[e]}"/>'; q = s * .5
    return f'<g transform="translate({x-32*q:.1f} {y-61*q:.1f}) scale({q:.3f})' + (f' rotate({dreh} 32 32)' if dreh else '') + f'">{b}</g>'
R = lambda x, y, w, h, f, r=0, z='': f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {z}/>'
P = lambda d, f, z='': f'<path d="{d}" fill="{f}" {z}/>'
L = lambda d, f, w=2, z='': f'<path d="{d}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round" {z}/>'
ST = f'stroke="{K}" stroke-width="2" stroke-linejoin="round"'
def markise(f1, f2='#fff', y=0, h=17):
    n = 12; b = 360 / n
    return ''.join(P(f'M{i*b:.0f} {y}h{b:.0f}v{h}a{b/2:.0f} 7 0 0 1-{b:.0f} 0Z', f1 if i % 2 else f2, f'stroke="{K}" stroke-width="1.4"') for i in range(n))
def theke(f, hell, x=34, w=292, y=78):
    return R(x + 6, y + 5, w - 12, 34, f, 3, ST) + ''.join(L(f'M{x+6+(w-12)*k/6:.0f} {y+7}v26', 'rgba(0,0,0,.14)', 2) for k in range(1, 6)) + R(x, y - 1, w, 8, hell, 3, ST)
def regal(x, y, w, f='#a9713c'):
    return R(x, y, w, 5, f, 2, ST) + P(f'M{x+8} {y+5}v7l7-7zM{x+w-8} {y+5}v7l-7-7z', f, f'stroke="{K}" stroke-width="1.4"')
def fenster(x, y, w=46, h=34, him='#a9e2f7'):
    return R(x, y, w, h, '#fff', 5, ST) + R(x + 4, y + 4, w - 8, h - 8, him, 3) + P(f'M{x+4} {y+h-4}v-7q{w*.25:.0f}-5 {w*.5-4:.0f}-1t{w*.5-4:.0f} 0v8z', '#4db8c8') + L(f'M{x+w/2} {y+4}v{h-8}', '#fff', 3)
def lichter(y=12, f=('#ffd23f', '#ff6f9a', '#6be0c8')):
    X = [k * 24 + 12 for k in range(15)]; Y = [y + 9 * math.sin((k % 5) / 5 * math.pi) for k in range(15)]
    return L('M0 ' + str(y) + ''.join(f'Q{60*k+36} {y+22} {72*k+72} {y}' for k in range(0)) + ''.join(f'L{a} {b:.1f}' for a, b in zip(X, Y)) + f'L360 {y}', K, 1.4) + ''.join(f'<circle cx="{a}" cy="{b+4:.1f}" r="4" fill="{f[i%len(f)]}" stroke="{K}" stroke-width="1.2"/>' for i, (a, b) in enumerate(zip(X, Y)))
def kacheln(f, n=20):
    return ''.join(L(f'M{x} 0V84', f, 1.2) for x in range(0, 361, n)) + ''.join(L(f'M0 {y}H360', f, 1.2) for y in range(0, 84, n))
def streifen(f, b=18):
    return ''.join(R(x, 0, b, 86, f) for x in range(0, 360, 2 * b))
def punkte(f):
    return ''.join(f'<circle cx="{x+(9 if (y//18)%2 else 0)}" cy="{y}" r="2" fill="{f}"/>' for y in range(9, 84, 18) for x in range(9, 360, 18))
def raum(wand, boden, muster=''):
    return R(0, 0, 360, 110, wand) + muster + R(0, 86, 360, 24, boden) + L('M0 86H360', K, 2)
def strand(him='#8fdcf5', meer='#2fb4cc'):
    return R(0, 0, 360, 110, him) + f'<circle cx="312" cy="24" r="13" fill="#ffd84a"/>' + P('M40 26q4-9 13-6 8-9 17 0 9-1 9 7H36q-1-1 4-1zM196 20q4-8 12-5 7-8 15 0 8-1 8 6h-38q-1-1 3-1z', '#fff') + R(0, 48, 360, 30, meer) + L('M10 57q8-5 16 0t16 0M120 62q8-5 16 0t16 0M250 56q8-5 16 0t16 0', '#c9f4fa', 2) + P('M0 78q45-8 90-3t90-1 90-2 90 3V110H0Z', '#f6dc9c')
D = ding
# Ort: (Grundfarbe der Karte, Randfarbe, Symbol für das Team, Bild)
ORT = {
 'Açaí-Stand': ('#f6ecff', '#8a4fc4', '🫐', lambda: strand() + R(70, 0, 5, 84, '#8a5228') + R(285, 0, 5, 84, '#8a5228') + theke('#8a4fc4', '#e9d3ff', 58, 244) + D('🫐', 104, 78, 1.1) + D('🍓', 144, 78, 1) + D('🍧' if '🍧' in A else '🍇', 184, 78, 1.25) + D('🍌', 224, 78, 1.05) + D('🥥', 262, 78, 1.05) + D('🌴', 28, 100, 2) + markise('#8a4fc4')),
 'Bizeps-Bucht': ('#ffeef0', '#d2374a', '💪', lambda: raum('#3b4660', '#8a93a8', streifen('rgba(255,255,255,.05)')) + R(20, 14, 84, 58, '#a8d8ea', 4, ST) + L('M32 62L62 22M50 66L88 24', '#e6f7fc', 4) + hantel(182, 88, 1.5) + ''.join(kett(x, 88) for x in (262, 298, 334)) + D('🥤', 128, 88, 1.05) + D('🏆', 298, 58, 1.15) + regal(268, 57, 60) + D('💪', 232, 50, 1.1)),
 'Boba Beach': ('#fff0f6', '#e0609a', '🧋', lambda: raum('#ffd9e8', '#e6b98a', punkte('#ffc0d8')) + theke('#e0609a', '#fff', 40, 280) + D('🧋', 90, 78, 1.5) + D('🧋', 134, 78, 1.2) + D('🍓', 176, 78, .95) + D('🧋', 220, 78, 1.5) + D('🍵', 264, 78, 1.05) + markise('#ff8fbc')),
 'Bäckerei': ('#fff4e0', '#c07a34', '🥐', lambda: raum('#ffe6bd', '#b9804a', streifen('rgba(255,255,255,.35)')) + regal(28, 44, 120) + D('🥖', 52, 44, .95) + D('🍞', 88, 44, .95) + D('🥨', 124, 44, .9) + ofen(262, 86) + theke('#c98a4c', '#f2d2a2', 24, 178) + D('🥐', 54, 78, 1.05) + D('🧁', 92, 78, 1) + D('🥐', 130, 78, 1.05) + D('🎂', 170, 78, 1.05)),
 'Café Miau': ('#fff1e8', '#c9713e', '🐱', lambda: raum('#ffdcc7', '#a8683c', punkte('#fbc7a8')) + fenster(26, 14, 62, 44) + D('🐈', 58, 62, 1) + regal(118, 40, 108) + D('🪴', 140, 40, .85) + D('☕', 172, 40, .8) + D('🧶' if '🧶' in A else '🐟', 204, 40, .8) + kratz(320, 92) + tisch(172, 96, '#c98a52') + D('☕', 158, 76, .8) + D('🧁', 188, 76, .85) + D('🐱', 262, 92, 1.4)),
 'Coast & Cotton': ('#fdeef6', '#c2558f', '👗', lambda: raum('#f7d9ea', '#c9a27e', streifen('rgba(255,255,255,.3)', 12)) + stange(30, 24, 176) + D('👗', 58, 62, 1.15) + D('👕', 96, 60, 1.05) + D('👖', 134, 62, 1.1) + D('👗', 172, 62, 1.15) + spiegel(256, 92) + D('🧢', 312, 60, .95) + regal(290, 59, 48) + D('👟', 312, 94, 1.05) + D('🛍', 214, 96, 1.05)),
 'Coco Bay': ('#e8fbf4', '#1f9e78', '🍹', lambda: strand('#ffc88a', '#e8768a') + theke('#a9713c', '#e6bd84', 70, 220) + D('🍹', 112, 78, 1.25) + D('🥥', 154, 78, 1.05) + D('🍍', 194, 78, 1.25) + D('🍹', 238, 78, 1.25) + D('🌴', 32, 102, 2.3) + D('🌴', 330, 102, 2.1) + stroh(58, 244)),
 'CocoCare': ('#eefaf0', '#4f9f63', '🧴', lambda: raum('#d5f0da', '#cfae84', kacheln('rgba(255,255,255,.7)')) + regal(36, 40, 128) + D('🧴', 62, 40, .95) + D('🥥', 100, 40, .85) + D('🧴', 138, 40, .95) + R(196, 66, 124, 10, '#fff', 5, ST) + R(204, 76, 8, 18, '#a9713c', 2, ST) + R(304, 76, 8, 18, '#a9713c', 2, ST) + R(200, 56, 30, 12, '#ffb7cf', 6, ST) + D('🌺', 296, 66, .8) + D('🌿', 176, 96, 1.2) + D('🫧', 252, 50, 1.1) + D('🧺', 74, 98, 1.3)),
 'Dönerbude': ('#fff0e4', '#d2572a', '🥙', lambda: raum('#ffe0c2', '#b06a44', kacheln('rgba(210,87,42,.18)')) + theke('#d2572a', '#ffe2b8', 36, 288) + spiess(92, 78) + D('🥙', 152, 78, 1.3) + D('🍅', 194, 78, .95) + D('🧅', 228, 78, .95) + D('🥙', 278, 78, 1.3) + markise('#d2372a')),
 'Föhn & Flut': ('#eaf6ff', '#2f84c4', '✂️', lambda: raum('#cfe9fa', '#d9c2a4', kacheln('rgba(255,255,255,.65)', 24)) + spiegel(76, 78) + spiegel(284, 78) + R(40, 76, 72, 7, '#fff', 3, ST) + R(248, 76, 72, 7, '#fff', 3, ST) + stuhl(180, 98) + foen(122, 62) + D('✂', 236, 66, 1.05) + D('🧴', 50, 76, .75) + D('🧴', 312, 76, .75) + D('💇', 180, 58, 1.1)),
 'Game Lagoon': ('#f0edff', '#6a48d8', '🎮', lambda: raum('#2b2358', '#4a3a8c', punkte('rgba(120,240,255,.25)')) + ''.join(automat(x, 94, f) for x, f in ((56, '#ff5a8a'), (112, '#33c4e8'), (248, '#ffc62e'), (304, '#7a5cf0'))) + D('🎮', 180, 62, 1.3) + D('🕹', 180, 98, 1.2) + lichter(6, ('#ff5a8a', '#6bf0ff', '#ffe04a'))),
 'Golden Pearl': ('#fff8de', '#b8860b', '💎', lambda: raum('#5a1f52', '#8e2f5a', streifen('rgba(255,210,90,.09)', 14)) + vorhang() + R(126, 74, 108, 22, '#d9a62e', 4, ST) + R(118, 70, 124, 8, '#ffe08a', 4, ST) + D('🐚', 180, 70, 1.7) + D('🎲', 146, 70, .8) + D('🏆', 218, 70, .95) + D('💎', 92, 94, 1.05) + D('💎', 268, 94, 1.05)),
 'Hotel Sandkorn': ('#fdf3e4', '#a8743a', '🏨', lambda: raum('#f6dfb8', '#a54a4a', streifen('rgba(255,255,255,.28)', 15)) + schluessel(54, 16) + theke('#8a5a34', '#e2b878', 30, 190) + D('🛎', 74, 78, 1) + D('🪴', 192, 78, 1.1) + D('📒', 130, 78, .95) + R(250, 26, 52, 62, '#7a4a28', 4, ST) + R(256, 32, 40, 56, '#b87a44', 3, ST) + '<circle cx="289" cy="62" r="2.6" fill="#ffd23f"/>' + D('🧳', 326, 98, 1.25) + D('🧳', 234, 98, 1)),
 'KOK(O)S': ('#f8eaff', '#a02fd0', '🪩', lambda: raum('#24124a', '#5c2a9c', '') + P('M180 26L60 90h50zM180 26L170 90h50zM180 26L280 90h50z', 'rgba(255,120,230,.22)') + P('M180 26L20 90h30zM180 26L230 90h30z', 'rgba(110,240,255,.2)') + D('🪩', 180, 44, 1.35) + pult(180, 96) + D('🔊', 46, 94, 1.5) + D('🔊', 314, 94, 1.5) + D('🕺', 104, 96, 1.4) + D('💃', 256, 96, 1.4) + lichter(4, ('#ff5ad0', '#6bf0ff', '#ffe04a'))),
 'Kiosk Kunterbunt': ('#fff6dc', '#e8912a', '🍦', lambda: raum('#bfeaf8', '#e9c98a', '') + theke('#ff8a5a', '#fff', 34, 292) + D('🍦', 74, 78, 1.35) + D('🍭', 112, 78, 1.15) + D('🍬', 148, 78, .9) + D('🧃', 184, 78, 1.1) + D('📰', 224, 78, 1) + D('🍦', 270, 78, 1.35) + markise('#ffc62e') + ''.join(R(30 * k, 0, 30, 6, ('#ff6f9a', '#6be0c8', '#6aa8ff')[k % 3]) for k in range(12))),
 'Kokos-Bad': ('#e6f8fd', '#2399bf', '🏊', lambda: raum('#d8f3fb', '#8edcf0', kacheln('rgba(35,153,191,.22)', 18)) + P('M0 66q30-7 60 0t60 0 60 0 60 0 60 0 60 0V110H0Z', '#35b4dc') + L('M20 80q8-5 16 0t16 0M150 86q8-5 16 0t16 0M240 78q8-5 16 0t16 0', '#c9f4fa', 2.2) + ''.join(R(30 + 26 * k, 95, 20, 7, '#ff5a5a' if k % 2 else '#fff', 3.5, f'stroke="{K}" stroke-width="1.2"') for k in range(12)) + leiter(318, 70) + D('🛟', 70, 82, 1.35) + D('🏊', 176, 84, 1.45) + D('🦆', 252, 78, .95) + D('🥥', 118, 40, .9) + regal(94, 39, 50)),
 'Matcha Café': ('#f0f8e4', '#6a9a3a', '🍵', lambda: raum('#dcebc0', '#b98a58', ''.join(L(f'M{x} 0v86', 'rgba(90,130,50,.16)', 5) for x in range(12, 360, 24))) + regal(40, 38, 120) + D('🍵', 68, 38, .8) + D('🍵', 100, 38, .8) + D('🍵', 132, 38, .8) + theke('#7a5a34', '#dcbf8a', 40, 280) + D('🍵', 86, 78, 1.35) + D('🧁', 130, 78, 1.05) + D('🍵', 180, 78, 1.35) + D('🍪', 224, 78, .95) + D('🪴', 280, 78, 1.35) + laterne(216, 0) + laterne(256, 0) + laterne(296, 0)),
 'Meerkauf': ('#e8f8f2', '#168a72', '🛒', lambda: raum('#d2f1e6', '#c4d4d8', '') + ''.join(R(18, y, 214, 6, '#6f9aa2', 2, ST) for y in (36, 70, 98)) + ''.join(D(e, 38 + 34 * k, 36, .78) for k, e in enumerate('🍎🍌🍇🍊🍅🥕')) + ''.join(D(e, 38 + 34 * k, 70, .8) for k, e in enumerate('🥛🧃🧀🍞🥫🥨'.replace('🥫', '🍪'))) + ''.join(D(e, 38 + 34 * k, 98, .72) for k, e in enumerate('📦🧺📦🪱📦🧺')) + D('🛒', 290, 100, 2)),
 'Muschelpalast': ('#fff7da', '#d79a10', '👑', lambda: R(0, 0, 360, 110, '#a9e0f6') + P('M30 26q4-9 13-6 8-9 17 0 9-1 9 7H26q-1-1 4-1z', '#fff') + P('M0 92q90-10 180-8t180 6v20H0z', '#f0d9a8') + palast(180, 94) + D('🌴', 36, 100, 1.9) + D('🌴', 324, 100, 1.9)),
 'Ocean Nails': ('#fdeef4', '#d24a86', '💅', lambda: raum('#ffd6e4', '#d9b2a0', punkte('#ffc1d6')) + regal(40, 36, 130) + ''.join(flakon(56 + 20 * k, 36, f) for k, f in enumerate(('#e8375f', '#ff8ab0', '#8a5ae0', '#2fb3c4', '#ffb43a', '#ff5ad0'))) + theke('#fff', '#ffb4cd', 54, 252, 76) + D('💅', 128, 76, 1.4) + flakon(176, 76, '#e8375f', 1.4) + flakon(200, 76, '#2fb3c4', 1.4) + D('🌺', 246, 76, 1.05) + lampe(286, 76)),
 'Palm Court': ('#edf8e6', '#3f8a3a', '🎾', lambda: R(0, 0, 360, 110, '#a4e2f6') + R(0, 34, 360, 22, '#2f7a3e') + ''.join(f'<circle cx="{x}" cy="36" r="9" fill="#3f9a4c"/>' for x in range(6, 360, 15)) + P('M0 54H360V110H0Z', '#c9643c') + P('M44 60H316L350 110H10Z', '#3f8fd0') + L('M44 60H316L346 108M44 60L14 108M180 60V108M30 84H330', '#fff', 2) + netz() + D('🎾', 116, 76, .85) + schlaeger(72, 78, -28) + schlaeger(288, 78, 28) + D('🌴', 22, 74, 1.7) + D('🌴', 338, 74, 1.7)),
 'Porto Pizza': ('#fff2e4', '#c8402c', '🍕', lambda: raum('#ffe3c4', '#a8643c', '') + ''.join(R(20 * k, y, 19, 9, '#e8b48a' if (k + y // 10) % 2 else '#dd9f72', 1) for y in (0, 10, 20) for k in range(18)) + ofen(66, 86, '#c8543a') + theke('#f7efe2', '#c8402c', 126, 214) + D('🍕', 162, 78, 1.35) + D('🍅', 202, 78, .9) + D('🧀', 236, 78, .95) + D('🍕', 276, 78, 1.35) + D('🌿', 316, 78, 1)),
 'Strandbar': ('#fff3dc', '#e07a2a', '🍹', lambda: strand('#ffd2a0', '#3fb4c4') + buehne(276, 96) + D('🎤', 262, 84, 1.05) + D('🎸', 298, 84, 1.25) + theke('#a9713c', '#e6bd84', 26, 176) + D('🍹', 62, 78, 1.25) + D('🍊', 98, 78, .85) + D('🍸', 134, 78, 1.15) + D('🍋' if '🍋' in A else '🥥', 170, 78, .9) + stroh(16, 196) + D('🎵', 326, 44, .8) + D('🎶', 238, 42, .8)),
 'Tierheim Pfotenkuss': ('#fff0ea', '#d2694a', '🐾', lambda: raum('#ffe2d2', '#c79a68', ''.join(D('🐾', x, y, .42) for x, y in ((24, 26), (92, 18), (160, 30), (228, 18), (300, 28), (344, 60)))) + haus(66, 96) + D('🐶', 128, 96, 1.4) + D('🐱', 180, 96, 1.3) + D('🐰', 230, 96, 1.3) + R(262, 86, 32, 10, '#3fa0e8', 4, ST) + D('🦴', 278, 86, .75) + D('🧸', 324, 96, 1.25)),
 'Werkstatt': ('#eef2f6', '#56687c', '🔧', lambda: raum('#c4d0da', '#8a94a0', '') + R(30, 10, 128, 42, '#a9713c', 4, ST) + D('🔧', 54, 48, .95) + D('🔨', 88, 48, .95) + D('⚙', 124, 46, .95) + lichter(5, ('#fff1a8',)) + R(186, 78, 150, 8, '#ffc62e', 2, ST) + ''.join(P(f'M{190+24*k} 79h10l-6 6h-10z', K) for k in range(6)) + D('🛵', 260, 87, 1.9) + D('🧰', 66, 98, 1.35) + reifen(122, 84) + reifen(150, 84)),
}
def hantel(x, y, s): return f'<g transform="translate({x} {y}) scale({s})">' + R(-22, -13, 44, 5, '#dfe5ec', 2, ST) + ''.join(R(q * 20 - 4, -23, 8, 25, '#d2374a', 3, ST) + R(q * 28 - 3, -19, 6, 17, '#7a1f2c', 2, ST) for q in (-1, 1)) + '</g>'
def kett(x, y): return R(x - 11, y - 15, 22, 16, '#2b3040', 7, ST) + L(f'M{x-6} {y-14}q0-9 6-9t6 9', K, 4)
def ofen(x, y, f='#b9643c'): return P(f'M{x-42} {y+8}v-30q0-36 42-36t42 36v30z', f, ST) + P(f'M{x-24} {y+4}v-22q0-20 24-20t24 20v22z', K) + D('🔥', x, y + 4, 1.15) + L(f'M{x-32} {y-30}q8-18 26-21', 'rgba(255,255,255,.45)', 4)
def tisch(x, y, f): return R(x - 4, y - 18, 8, 22, f, 2, ST) + R(x - 38, y - 22, 76, 7, f, 3, ST)
def kratz(x, y): return R(x - 5, y - 58, 10, 58, '#d9b27a', 3, ST) + ''.join(L(f'M{x-5} {y-8-8*k}l10-4', '#a97a44', 1.5) for k in range(6)) + R(x - 20, y - 64, 40, 8, '#ff9ab4', 4, ST) + R(x - 22, y - 4, 44, 8, '#ff9ab4', 4, ST)
def stange(x, y, w): return L(f'M{x} {y}h{w}M{x+4} {y}v68M{x+w-4} {y}v68', K, 5) + L(f'M{x} {y}h{w}M{x+4} {y}v68M{x+w-4} {y}v68', '#e6b54a', 2.4)
def spiegel(x, y): return R(x - 24, y - 70, 48, 68, '#e6b54a', 22, ST) + R(x - 18, y - 64, 36, 56, '#cfeefa', 17) + L(f'M{x-10} {y-28}l18-26M{x-2} {y-20}l12-18', '#fff', 3)
def stroh(x, w): return P(f'M{x-8} 24L{x+20} 0H{x+w-20}L{x+w+8} 24' + ''.join(f'l-6 6-6-6' for _ in range(int((w + 16) // 12))) + 'z', '#e0b45c', ST) + ''.join(L(f'M{x+14+14*k} 4l-5 18', '#b8863a', 1.6) for k in range(int((w - 20) // 14)))
def spiess(x, y): return R(x - 20, y - 5, 40, 6, '#c7d0d8', 2, ST) + L(f'M{x} {y-54}v50', '#8a949e', 3) + P(f'M{x-15} {y-48}q15-6 30 0l-6 40q-9 4-18 0z', '#b8683a', ST) + ''.join(L(f'M{x-13+k} {y-41+8*k}q{13-k} 5 {26-2*k} 0', '#e2a066', 2.4) for k in range(4)) + R(x + 22, y - 48, 7, 44, '#ff8a3a', 3, ST)
def stuhl(x, y): return R(x - 3, y - 14, 6, 12, '#8a949e', 1, ST) + R(x - 16, y - 3, 32, 5, '#8a949e', 2, ST) + R(x - 20, y - 24, 40, 12, '#e8467c', 5, ST) + R(x - 25, y - 34, 7, 20, '#e8467c', 3, ST) + R(x + 18, y - 34, 7, 20, '#e8467c', 3, ST)
def foen(x, y): return P(f'M{x-14} {y-22}h20l10 4v8l-10 4h-20q-7-1-7-8t7-8z', '#e8467c', ST) + P(f'M{x-11} {y-7}h9l2 17h-9z', '#b82f5c', ST) + L(f'M{x+21} {y-19}h9M{x+21} {y-14}h12M{x+21} {y-9}h9', '#4fa8dc', 2)
def automat(x, y, f): return P(f'M{x-20} {y}v-46l6-24h28l6 24v46z', f, ST) + R(x - 13, y - 61, 26, 20, '#0f1430', 3, ST) + R(x - 9, y - 57, 8, 5, '#6bf0ff', 1) + R(x + 1, y - 51, 7, 5, '#ffe04a', 1) + P(f'M{x-17} {y-36}h34l3 9h-40z', '#fff', ST) + f'<circle cx="{x-7}" cy="{y-33}" r="3" fill="#e5383b"/><circle cx="{x+5}" cy="{y-32}" r="2.2" fill="#2fb36a"/><circle cx="{x+12}" cy="{y-32}" r="2.2" fill="#ffc62e"/>' + R(x - 9, y - 20, 18, 12, 'rgba(0,0,0,.25)', 2)
def vorhang(): return ''.join(P(f'M{a} 0h{q*62}q{-q*8} 46 {-q*44} 88h{-q*18}z', '#c8324a', ST) + ''.join(L(f'M{a+q*(14+14*k)} 0q{-q*2} 40 {-q*(8+7*k)} 82', '#8e1f34', 2) for k in range(3)) for a, q in ((0, 1), (360, -1))) + R(0, 0, 360, 9, '#ffd23f', 0, ST)
def schluessel(x, y): return R(x - 14, y - 6, 124, 38, '#7a4a28', 4, ST) + ''.join(D('🔑', x + 4 + 22 * k, y + 28, .66) for k in range(5))
def pult(x, y): return R(x - 34, y - 26, 68, 28, '#3a2470', 4, ST) + ''.join(f'<circle cx="{x+q*17}" cy="{y-17}" r="8.500" fill="#10101c" stroke="#ff5ad0" stroke-width="2"/><circle cx="{x+q*17}" cy="{y-17}" r="2" fill="#ffe04a"/>' for q in (-1, 1)) + R(x - 26, y - 5, 52, 3, '#6bf0ff', 1)
def leiter(x, y): return L(f'M{x-8} {y+24}v-44q0-7 7-7M{x+10} {y+24}v-44q0-7 7-7', K, 5) + L(f'M{x-8} {y+24}v-44q0-7 7-7M{x+10} {y+24}v-44q0-7 7-7M{x-8} {y-6}h18M{x-8} {y+6}h18', '#e8eef3', 2.6)
def laterne(x, y): return L(f'M{x} {y}v12', K, 1.6) + f'<ellipse cx="{x}" cy="{y+24}" rx="13" ry="12" fill="#fff3cf" {ST}/>' + L(f'M{x-12} {y+20}q12 4 24 0M{x-12} {y+28}q12 4 24 0', '#e0c78c', 1.4)
def flakon(x, y, f, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + R(-6, -12, 12, 12, f, 3, ST) + R(-3, -23, 6, 11, '#2a2230', 2, ST) + L('M-3-9v5', 'rgba(255,255,255,.7)', 1.8) + '</g>'
def lampe(x, y): return L(f'M{x} {y}v-20l-14-14', K, 4) + P(f'M{x-28} {y-30}l12-13 11 11q-12 8-23 2z', '#8a5ae0', ST) + R(x - 9, y - 4, 18, 5, '#8a5ae0', 2, ST)
def netz(): return R(20, 78, 320, 17, 'rgba(255,255,255,.35)') + ''.join(L(f'M{x} 78v17', 'rgba(255,255,255,.75)', 1) for x in range(26, 340, 9)) + ''.join(L(f'M20 {y}h320', 'rgba(255,255,255,.75)', 1) for y in (84, 90)) + R(18, 75, 324, 5, '#fff', 2, f'stroke="{K}" stroke-width="1.4"') + R(16, 72, 6, 26, '#8a5228', 2, ST) + R(338, 72, 6, 26, '#8a5228', 2, ST)
def schlaeger(x, y, d): return f'<g transform="translate({x} {y}) rotate({d})">' + R(-3, 0, 6, 20, '#8a5228', 2, ST) + f'<ellipse cx="0" cy="-14" rx="13" ry="16" fill="#fff8" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-14" rx="13" ry="16" fill="none" stroke="#e8467c" stroke-width="3"/>' + L('M-6-27v26M0-29v30M6-27v26M-12-20h24M-12-13h24M-12-6h24', '#fff', 1) + '</g>'
def buehne(x, y): return R(x - 62, y - 14, 124, 16, '#8a5228', 3, ST) + ''.join(L(f'M{x-40+27*k} {y-12}v12', 'rgba(0,0,0,.2)', 1.6) for k in range(4)) + ''.join(f'<circle cx="{x-54+18*k}" cy="{y+1}" r="3" fill="#ffd23f" stroke="{K}" stroke-width="1"/>' for k in range(7))
def haus(x, y): return R(x - 28, y - 32, 56, 34, '#e0a05a', 3, ST) + P(f'M{x-36} {y-30}L{x} {y-58}L{x+36} {y-30}z', '#d2694a', ST) + P(f'M{x-13} {y+2}v-14q0-13 13-13t13 13v14z', K) + D('❤', x, y - 32, .55)
def reifen(x, y): return f'<circle cx="{x}" cy="{y}" r="15" fill="#2b3040" {ST}/><circle cx="{x}" cy="{y}" r="7" fill="#c4d0da" stroke="{K}" stroke-width="1.6"/>'
def palast(x, y):
    f = ''.join(P(f'M{x} {y-6}Q{x+math.cos(a-.12)*46:.1f} {y-6+math.sin(a-.12)*46:.1f} {x+math.cos(a-.13)*74:.1f} {y-6+math.sin(a-.13)*74:.1f}Q{x+math.cos(a)*86:.1f} {y-6+math.sin(a)*86:.1f} {x+math.cos(a+.13)*74:.1f} {y-6+math.sin(a+.13)*74:.1f}Q{x+math.cos(a+.12)*46:.1f} {y-6+math.sin(a+.12)*46:.1f} {x} {y-6}Z', '#ffb4cf' if i % 2 else '#ff93b8', ST) for i, a in enumerate([-math.pi / 2 + k * .31 for k in (-4, 4, -3, 3, -2, 2, -1, 1, 0)]))
    return f + ''.join(R(x + q * 88 - 14, y - 46, 28, 48, '#fff3dc', 2, ST) + P(f'M{x+q*88-18} {y-45}l18-22 18 22z', '#e8609a', ST) + R(x + q * 88 - 5, y - 32, 10, 15, '#3f7fc4', 5, ST) for q in (-1, 1)) + R(x - 74, y - 22, 148, 24, '#fff3dc', 3, ST) + ''.join(R(x + q - 4, y - 16, 8, 14, '#3f7fc4', 4, f'stroke="{K}" stroke-width="1.4"') for q in (-56, -36, 36, 56)) + P(f'M{x-14} {y+2}v-22q0-14 14-14t14 14v22z', '#a9713c', ST) + D('👑', x, y - 60, .9)
def bild(ort):
    f, rand, em, z = ORT.get(ort) or ('#fff', K, '🐚', lambda: strand() + D('🌴', 60, 100, 2) + D('🐚', 180, 98, 1.5) + D('🏖', 290, 100, 1.8))
    b = re.sub(r'(\d\.\d)\d+', r'\1', z())
    return f, rand, em, f'<svg class="obild" viewBox="0 0 360 110" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{b}</svg>'
