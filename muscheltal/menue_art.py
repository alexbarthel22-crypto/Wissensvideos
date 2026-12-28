"""Banner in den Fenstern „Meine Sammlung“ und „Insel-Infos“ (28.12.2026, Alex: schöner, in der Art der Erfolge-Banner).
Zeichenfläche 300 x 84: links steht der Text (heller Schleier), die Figuren sitzen ab x = 168. Gegenstände kommen aus popkunst.py."""
import re, math
import popkunst as PK
from kategorie_art import G, g, ges, stern, herz, funkel, palme, huette, konf, kopf, wolke, K
A = {k.replace('\ufe0f', ''): v for k, v in PK.A.items()}


def D(e, x, y, s=1.0, r=0):  # x = Mitte, y = Unterkante, s = 1 -> 32 px
    q = s * .5
    return f'<g stroke="none" stroke-width="0" transform="translate({x - 32 * q:.1f} {y - 61 * q:.1f}) scale({q:.3f}) rotate({r} 32 32)">' + re.sub(r'^<svg[^>]*>|</svg>$', '', A[e]) + '</g>'


def blase(*P): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".45" stroke="#fff" stroke-width=".9"/>' for x, y, r in P)
def aufkleber(inh, x, y, r): return g(x, y, 1, f'<rect x="-14" y="-14" width="28" height="28" rx="8" fill="#fff" stroke-width="1.4"/>{inh}', r)


def szenen():
    return {
        'erf': (G('m_erf', '#ffe9a0', '#ffc95c', '#ff9f5a'),
            ''.join(f'<path d="M232 60L{a} {b}L{c} {d}Z" fill="#fff" fill-opacity=".28" stroke="none"/>' for a, b, c, d in ((150, 0, 176, 0), (204, 0, 226, 0), (252, 0, 276, 0), (300, 14, 300, 34), (140, 30, 140, 50)))
            + '<path d="M0 76Q150 66 300 74V84H0Z" fill="#e8743f"/><path d="M204 84V58h56v26Z" fill="#fff3d6"/><path d="M172 84V69h32v15ZM260 84V73h34v11Z" fill="#ffe0a6"/>'
            + D('🏆', 232, 59, 1.45) + D('🏅', 188, 70, 1.05, -8) + D('🏅', 277, 74, 1.0, 8) + stern(206, 16, 6) + stern(262, 20, 7) + stern(286, 38, 4.5)
            + konf(((176, 12, '#ff5f8d', 20), (192, 26, '#4fb0ee', -30), (246, 6, '#6cc25f', 40), (284, 10, '#ff5f8d', -15), (272, 40, '#fff', 10), (168, 38, '#6cc25f', 60), (292, 56, '#4fb0ee', 30)))),
        'stk': (G('m_stk', '#ffd9ec', '#ffb9dc', '#c9a6f5'),
            ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff" fill-opacity=".6" stroke="none"/>' for x in range(150, 300, 22) for y in (10, 74))
            + '<path d="M166 17Q200 8 231 18 262 8 294 17V74Q262 66 231 76 200 66 166 74Z" fill="#8a4fd0"/><path d="M171 14Q202 6 231 16V71Q202 62 171 69Z" fill="#fffaf0"/><path d="M291 14Q260 6 231 16V71Q260 62 291 69Z" fill="#fff3d6"/>'
            + aufkleber(D('🌴', 0, 11, .75), 189, 27, -7) + aufkleber(D('🐚', 0, 10, .7), 215, 46, 6) + aufkleber(D('🐟', 0, 10, .7), 250, 32, 5) + aufkleber(D('🧩', 0, 10, .7), 275, 46, -8)
            + stern(213, 23, 5) + herz(188, 55, .8) + herz(275, 22, .7, '#ff8fb3') + stern(250, 58, 4.5, '#7fdc8a')),
        'fisch': (G('m_fisch', '#a9ecf7', '#4fc3e2', '#1f87bd'),
            '<path d="M0 72Q60 62 130 72T300 68V84H0Z" fill="#f4d793"/><path d="M150 0l-30 84h26L184 0ZM214 0l-10 70h22L236 0Z" fill="#fff" fill-opacity=".16" stroke="none"/>'
            + ''.join(f'<path d="M{x} {y}q-6-9 0-17t0-17q7 8 2 17t3 17Z" fill="{f}"/>' for x, y, f in ((170, 76, '#4caf6a'), (178, 78, '#6cc25f'), (286, 74, '#4caf6a'), (293, 76, '#6cc25f')))
            + '<path d="M228 0V20" stroke-width="1.6" fill="none"/><path d="M228 20q0 8 5 7 4-1 3-5" fill="none" stroke-width="2.2"/>'
            + D('🐟', 204, 48, 1.5) + D('🐠', 262, 40, 1.35) + D('🐙', 240, 80, 1.25) + D('🐚', 204, 82, .65) + blase((226, 40, 2.6), (232, 32, 1.8), (184, 26, 2.2), (280, 52, 2), (286, 12, 2.8), (190, 14, 1.6))),
        'einw': (G('m_einw', '#8fd8f8', '#d8f4ff', '#fff3c8'),
            wolke(186, 16, .8, ge=False) + wolke(276, 14, .7, ge=False) + '<path d="M140 46h160v14H140Z" fill="#4fc3e2" stroke="none"/><path d="M0 66Q70 50 150 54T300 52V84H0Z" fill="#9bdc7c"/><path d="M0 76Q110 64 200 72T300 70V84H0Z" fill="#f4d793"/>'
            + palme(172, 62, 1.35) + huette(206, 60, 1.35) + huette(276, 60, 1.25, '#ff9f7a', '#e0b070') + palme(294, 64, 1.0)
            + kopf(204, 66, 1.1, '#ffd9b8', '#6b3f22', '#ff6f9a', 1) + kopf(232, 63, 1.2, '#c98a5c', '#2a1b12', '#ffd23f', 0) + kopf(261, 66, 1.1, '#ffe2c8', '#f2c14e', '#4fb0ee', 1) + herz(246, 34, .7) + herz(218, 38, .5, '#ff8fb3')),
        'beruf': (G('m_beruf', '#ffe3c2', '#ffd0a0', '#f7b27c'),
            '<rect x="164" y="22" width="130" height="50" fill="#fff3d6"/>' + ''.join(f'<path d="M{160 + 23 * k} 8h23v15q-11.5 9-23 0Z" fill="{"#e8467c" if k % 2 == 0 else "#fff"}"/>' for k in range(6))
            + kopf(196, 47, 1.45, '#ffd9b8', '#6b3f22', '#fff', 0) + '<path d="M186 40q-6-10 3-13 3-5 8-2 6-4 9 2 8 2 1 13Z" fill="#fff"/>' + kopf(236, 48, 1.4, '#c98a5c', '#2a1b12', '#38b6a0', 1)
            + '<path d="M158 64h142v20H158Z" fill="#a9713c"/><path d="M155 60h145v7H155Z" fill="#c98d55"/>' + D('🧁', 177, 61, .75) + D('💼', 274, 61, 1.25) + D('☕', 216, 61, .65)),
        'bau': (G('m_bau', '#a9e2f7', '#dff5ff', '#ffe9b8'),
            wolke(196, 17, .8, ge=False) + '<path d="M0 70Q120 60 300 68V84H0Z" fill="#e9c27a"/>'
            + '<path d="M176 72V40h42v32Z" fill="#e0a05a"/><path d="M190 72V54h13v18Z" fill="#8a5228"/><path d="M170 42L197 22 224 42" fill="none" stroke-width="3.4"/><path d="M178 42V36M197 42V24M216 42V36" stroke-width="2" fill="none"/>'
            + '<path d="M224 74V30M240 74V30M220 46h24M220 60h24M224 60l16-14" fill="none" stroke="#8a5228" stroke-width="3"/>' + D('🏗', 268, 74, 1.85)
            + ''.join(f'<rect x="{x}" y="{y}" width="11" height="6" rx="1" fill="#d2694a"/>' for x, y in ((206, 76), (217, 76), (228, 76), (211, 70), (222, 70))) + kopf(186, 66, 1.0, '#ffd9b8', '#6b3f22', '#ff8a3c', 0) + '<path d="M177 62q0-9 9-9t9 9h3v2.500h-24V62Z" fill="#ffd23f"/>'),
    }


def fisch(x, y, s, f, b, r=0, st=''):  # schaut nach links
    return g(x, y, s, f'<path d="M12 0q8-9 12-8-3 8 0 16-5 0-12-8Z" fill="{b}"/><path d="M-4-9q5-7 11-5l1 7Z" fill="{b}"/><path d="M-17 1Q-9-11 3-10 12-8 16 0 11 9 2 10-10 11-17 1Z" fill="{f}"/>{st}<path d="M-7-7q5 7 0 15" fill="none" stroke-width="1.1"/><path d="M1 1q5 1 6 5-6 1-6-5Z" fill="{b}" stroke-width="1.1"/><circle cx="-10.500" cy="-1.500" r="2.300" fill="#fff" stroke-width="1"/><circle cx="-11" cy="-1.500" r="1.100" fill="{K}" stroke="none"/>', r)


def muenze(x, y, r=6): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f"/><circle cx="{x}" cy="{y}" r="{r * .66:.1f}" fill="#ffe88a" stroke="#c98a1a" stroke-width=".9"/><path d="M{x} {y + r * .38:.1f}q-{r * .5:.1f}-.4-{r * .42:.1f}-{r * .5:.1f} .6-{r * .4:.1f} {r * .42:.1f}-{r * .4:.1f} {r * .36:.1f}0 {r * .42:.1f} {r * .4:.1f} 0 {r * .4:.1f}-{r * .42:.1f} {r * .5:.1f}Z" fill="#ff9fb8" stroke="#b34a6a" stroke-width=".7"/>'


def cappy():
    v = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'vorlage.html'), encoding='utf-8').read()
    c = re.search(r"const cpBild=\(\)=>'(<svg.*?</svg>)'", v).group(1)
    return re.sub(r'(id="|\(#)(cp[fmo])#', r'\1fs\2', re.sub(r'^<svg[^>]*>|</svg>$', '', c))


def punkte():  # 28.12.2026 (Alex: „Icons besser zeichnen“): kleine Szenen für „So sammelst du Punkte“, Fläche 96 x 56
    strahl = lambda x, y, f='#fff', o='.35': ''.join(f'<path d="M{x} {y}L{x + 90 * math.cos(a):.0f} {y + 90 * math.sin(a):.0f}L{x + 90 * math.cos(a + .26):.0f} {y + 90 * math.sin(a + .26):.0f}Z" fill="{f}" fill-opacity="{o}" stroke="none"/>' for a in [k * math.pi / 6 for k in range(12)])
    return {
        'fisch': (G('fs_fisch', '#bdeafb', '#e6f8ff', '#fff3d0'),
            '<circle cx="78" cy="13" r="7" fill="#ffd23f" stroke="none"/><path d="M0 38q12-5 24 0t24 0 24 0 24 0V56H0Z" fill="#3fb4dc"/><path d="M0 47q12-4 24 0t24 0 24 0 24 0V56H0Z" fill="#2a92c4" stroke="none"/>'
            '<path d="M-2 44H22v5H-2Z" fill="#c98d55"/><path d="M6 49v8M17 49v8" stroke-width="3.200"/>'
            '<path d="M8 42Q26 22 45 8" fill="none" stroke-width="4.200"/><path d="M8 42Q26 22 45 8" fill="none" stroke="#e0a05a" stroke-width="1.800"/><path d="M6 45l7-8" stroke="#6b3f1d" stroke-width="4.500"/><circle cx="19" cy="33" r="3.600" fill="#e8467c"/>'
            '<path d="M45 8Q62 6 60 21" fill="none" stroke-width="1.100"/>' + fisch(63, 26, .78, '#ff9a3c', '#ffc65c', 62)
            + '<path d="M52 41q-5-3-7-8M58 41q-1-4-3-6M72 41q5-3 7-9M67 41q1-4 4-6" fill="none" stroke="#fff" stroke-width="2"/>'),
        'neu': (G('fs_neu', '#8fe0f2', '#46b7dc', '#1f83bb'),
            strahl(46, 30, '#fff', '.2') + '<path d="M0 50q24-5 48 0t48-1V56H0Z" fill="#f4d793"/><path d="M8 52q-5-8 0-14t0-12M88 51q5-7 0-13" fill="none" stroke="#3a9a5c" stroke-width="3.500"/>'
            + fisch(52, 33, 1.2, '#b98cf5', '#ff8fc0', -5, '<path d="M-1-9.500Q4 0-1 9.800L4 9.500Q9 0 4-9.500Z" fill="#ffe26a" stroke="none"/>')
            + '<path d="' + 'M' + 'L'.join(f'{17 + math.sin(k * math.pi / 10) * (15 if k % 2 == 0 else 12):.1f} {15 - math.cos(k * math.pi / 10) * (12.500 if k % 2 == 0 else 9.800):.1f}' for k in range(20)) + 'Z" fill="#ff4f86"/><text x="17" y="18.500" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="900" font-size="9.500" fill="#fff" stroke="none">NEU</text>'
            + funkel(76, 46, 3.5) + funkel(42, 9, 3) + blase((25, 34, 2), (20, 40, 1.400))),
        'sticker': (G('fs_stk', '#ffe0ef', '#ffc2e0', '#d9b8f7'),
            ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" fill-opacity=".6" stroke="none"/>' for x in range(8, 96, 16) for y in (8, 28, 48))
            + g(25, 31, .95, '<rect x="-15" y="-15" width="30" height="30" rx="9" fill="#fff"/><rect x="-11.500" y="-11.500" width="23" height="23" rx="6" fill="#8fd8f8" stroke-width="1"/>' + D('🐚', 0, 9, .62), -14)
            + g(72, 31, .95, '<rect x="-15" y="-15" width="30" height="30" rx="9" fill="#fff"/><rect x="-11.500" y="-11.500" width="23" height="23" rx="6" fill="#ffe26a" stroke-width="1"/>' + D('🍍', 0, 10, .68), 14)
            + g(48, 29, 1.2, '<path d="M-7-17H7A10 10 0 0 1 17-7V6L6 17H-7A10 10 0 0 1-17 7V-7A10 10 0 0 1-7-17Z" fill="#fff"/><path d="M-6-13H6A7 7 0 0 1 13-6V4L4 13H-6A7 7 0 0 1-13 6V-6A7 7 0 0 1-6-13Z" fill="#ff9f7a" stroke-width="1"/><path d="M-13 5q12-4 24 0L4 13H-6Q-12 12-13 5Z" fill="#f4d793" stroke-width="1"/>' + palme(-1, 9, .62) + '<path d="M17 6L6 17q1-9 0-10 4 1 11-1Z" fill="#e6def5"/>')),
        'erfolg': (G('fs_erf', '#fff0b0', '#ffd166', '#ffab4c'),
            strahl(48, 30, '#fff', '.4') + '<path d="M34-2h12l6 22H42ZM62-2H50l-6 22h10Z" fill="#e8467c"/><path d="M38-2h4l6 22h-4ZM58-2h-4l-6 22h4Z" fill="#fff" stroke="none"/>'
            '<circle cx="48" cy="34" r="17.500" fill="#e89a1c"/><circle cx="48" cy="33" r="16" fill="#ffd23f"/><circle cx="48" cy="33" r="11.800" fill="#ffe88a" stroke="#c98a1a" stroke-width="1.200"/>' + stern(48, 33.5, 9.5, '#ff8a3c')
            + '<path d="M37 27q3-6 9-7" fill="none" stroke="#fff" stroke-width="2"/>' + stern(16, 20, 6) + stern(80, 18, 6.5) + stern(18, 44, 4.5, '#fff') + stern(79, 44, 4.5, '#fff')
            + konf(((26, 8, '#ff5f8d', 20), (69, 7, '#4fb0ee', -25), (8, 32, '#6cc25f', 40), (88, 31, '#ff5f8d', 15), (28, 48, '#4fb0ee', 60), (67, 49, '#6cc25f', -30)))),
        'aufgabe': (G('fs_auf', '#d8f7e2', '#a8e8c0', '#74cfa0'),
            '<path d="M0 50q48-8 96 0V56H0Z" fill="#4fae7c" stroke="none"/>' + g(46, 30, 1, '<rect x="-19" y="-23" width="38" height="47" rx="5" fill="#b57a45"/><rect x="-15" y="-18" width="30" height="38" rx="2.500" fill="#fffaf0"/><path d="M-8-26H8v7H-8Z" fill="#8a97a3"/><circle cy="-24" r="2.200" fill="#fff" stroke-width="1"/>'
            + ''.join(f'<rect x="-11.500" y="{y}" width="8" height="8" rx="2" fill="#38c172" stroke-width="1.200"/><path d="M-9.800 {y + 4}l2 2.200 3-4.400" fill="none" stroke="#fff" stroke-width="1.700"/><path d="M1 {y + 4}h{w}" stroke="#b9a48c" stroke-width="2.600"/>' for y, w in ((-14, 10), (-3, 7), (8, 9))), -5)
            + g(75, 32, 1.05, '<path d="M-3.500-20h7V9L0 17-3.500 9Z" fill="#ffd23f"/><path d="M-3.500-20h7v-4q-3.500-3-7 0Z" fill="#ff7b9c"/><path d="M-3.500 9L0 17 3.500 9Z" fill="#ffe2c8"/><path d="M-1.200 14L0 17l1.200-3Z" fill="#2a1b12"/>', 28) + funkel(16, 14, 5) + funkel(14, 38, 3.2)),
        'cappy': (G('fs_cap', '#c9f3ec', '#8fdccf', '#5bbfb0'),
            strahl(48, 34, '#fff', '.25') + '<g transform="translate(19 1) scale(.9)" stroke="none" stroke-width="0">' + cappy() + '</g>'
            '<g transform="translate(-60 3)"><path d="M69 5h11q7 0 7 7v5q0 7-7 7l2 6.500-9-6.500H69q-7 0-7-7v-5q0-7 7-7Z" fill="#fff"/><text x="74.500" y="19.500" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="900" font-size="14" fill="#e8467c" stroke="none">?</text></g>'
            '<g transform="translate(1 -2)"><path d="M71 34h14q6 0 6 6v3q0 6-6 6h-7l-8 5 1.500-5.200q-6.500-.6-6.500-5.800v-3q0-6 6-6Z" fill="#ffd23f"/><circle cx="71.500" cy="41.500" r="1.800" fill="#2a1b12" stroke="none"/><circle cx="77.500" cy="41.500" r="1.800" fill="#2a1b12" stroke="none"/><circle cx="83.500" cy="41.500" r="1.800" fill="#2a1b12" stroke="none"/></g>'),
        'spiel': (G('fs_spiel', '#4a3a8c', '#7a4fc0', '#c86ad0'),
            strahl(48, 26, '#ffe26a', '.16') + '<path d="M48 40Q18 40 20 22 22 6 33 12 37 0 48 6 59 0 63 12 74 6 76 22 78 40 48 40Z" fill="#ffd23f"/><path d="M48 38L30 14M48 38L40 8M48 38L56 8M48 38L66 14" fill="none" stroke="#c98a1a" stroke-width="1.500"/><circle cx="48" cy="25" r="8" fill="#fff8ee"/><path d="M43.500 22q1.500-3 4.500-3" fill="none" stroke="#fff" stroke-width="2"/>'
            '<path d="M27 34h42q11 0 12 11 .6 9-6 9-5 0-9-7H30q-4 7-9 7-6.600 0-6-9 1-11 12-11Z" fill="#38b6e0"/><path d="M30 37v9M25.500 41.500h9" stroke-width="5.200"/><path d="M30 37v9M25.500 41.500h9" stroke="#fff" stroke-width="2.800"/><circle cx="62" cy="42" r="2.700" fill="#ff5f8d" stroke-width="1.100"/><circle cx="69" cy="42" r="2.700" fill="#ffd23f" stroke-width="1.100"/><circle cx="65.500" cy="38" r="2.300" fill="#7fdc8a" stroke-width="1.100"/><circle cx="65.500" cy="46" r="2.300" fill="#fff" stroke-width="1.100"/><path d="M44 41h8" stroke-width="2.400"/>'
            + funkel(12, 14, 4.5, '#ffe88a') + funkel(84, 14, 5, '#ffe88a') + funkel(88, 32, 3)),
        'zeit': (G('fs_zeit', '#8fd8f8', '#d8f4ff', '#fff3c8'),
            wolke(20, 12, .55, ge=False) + '<path d="M0 34h96v8H0Z" fill="#4fc3e2" stroke="none"/><path d="M0 42Q30 32 60 38T96 36V56H0Z" fill="#9bdc7c"/><path d="M0 52q30-8 96-4V56H0Z" fill="#f4d793"/>' + palme(13, 45, 1.05) + D('🚶', 43, 54, 1.45)
            + '<g transform="translate(-3 8) scale(.96)"><path d="M73 6h8v5h-8Z" fill="#8a97a3"/><path d="M89 13l3 3" stroke-width="3"/><circle cx="77" cy="25" r="14.500" fill="#e8467c"/><circle cx="77" cy="25" r="10.800" fill="#fff"/><path d="M77 25V14.200A10.800 10.800 0 0 1 86.400 19.600Z" fill="#7fdc8a" stroke-width="1"/><text x="76" y="33" text-anchor="middle" font-family="system-ui,sans-serif" font-weight="900" font-size="9" fill="#2a1b12" stroke="none">5</text></g>'),
        'spende': (G('fs_spende', '#ffe3ea', '#ffc4d3', '#ff9db8'),
            strahl(48, 26, '#fff', '.3') + muenze(35, 13, 5.5) + muenze(62, 10, 6) + muenze(49, 19, 6.5)
            + '<path d="M28 28h40l-4 24q-16 4-32 0Z" fill="#4fc3b4"/><path d="M25 24h46v7H25Z" fill="#7fe0d2"/><path d="M38 27.500h20" stroke-width="3.600"/>' + herz(48, 43, 1.25, '#ff5f8d') + herz(15, 20, .8, '#ff5f8d') + herz(82, 26, .95, '#fff') + herz(14, 44, .55, '#fff') + funkel(80, 46, 4)),
    }


def bilder():
    A1 = {'mn_' + k: (f'<svg viewBox="0 0 300 84" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><defs>{v}</defs><rect width="300" height="84" fill="url(#kgm_{k})"/>'
                        f'<g stroke="{K}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{inh}</g></svg>') for k, (v, inh) in szenen().items()}
    A1.update({'fs_' + k: (f'<svg viewBox="0 0 96 56" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs>{v}</defs><rect width="96" height="56" fill="url(#kgfs_{ID[k]})"/>'
                           f'<g stroke="{K}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{inh}</g></svg>') for k, (v, inh) in punkte().items()})
    return A1


ID = {'fisch': 'fisch', 'neu': 'neu', 'sticker': 'stk', 'erfolg': 'erf', 'aufgabe': 'auf', 'cappy': 'cap', 'spiel': 'spiel', 'zeit': 'zeit', 'spende': 'spende'}
