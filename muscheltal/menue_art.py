"""Banner in den Fenstern „Meine Sammlung“ und „Insel-Infos“ (28.12.2026, Alex: schöner, in der Art der Erfolge-Banner).
Zeichenfläche 300 x 84: links steht der Text (heller Schleier), die Figuren sitzen ab x = 168. Gegenstände kommen aus popkunst.py."""
import re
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


def bilder():
    return {'mn_' + k: (f'<svg viewBox="0 0 300 84" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><defs>{v}</defs><rect width="300" height="84" fill="url(#kgm_{k})"/>'
                        f'<g stroke="{K}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{inh}</g></svg>') for k, (v, inh) in szenen().items()}
