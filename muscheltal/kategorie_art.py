"""Hintergrundbilder der Kategorie-Knöpfe auf der Erfolge-Seite (28.12.2026, Alex: süß, detailliert, passend zur Kategorie).
Zeichenfläche 360 x 66; links steht der Text (heller Schleier), die Figuren sitzen ab x = 170, ganz rechts die Zahl."""
import math
K = '#2a1b12'


def G(i, *f):  # senkrechter Verlauf
    n = len(f) - 1
    return f'<linearGradient id="kg{i}" x1="0" y1="0" x2="0" y2="1">' + ''.join(f'<stop offset="{k / n:.2f}" stop-color="{c}"/>' for k, c in enumerate(f)) + '</linearGradient>'


def g(x, y, s, inh, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{inh}</g>'
def aug(x, y, a=3.2, r=1): return ''.join(f'<circle cx="{x + v * a}" cy="{y}" r="{r}" fill="{K}" stroke="none"/><circle cx="{x + v * a + .35}" cy="{y - .35}" r="{r * .35:.2f}" fill="#fff" stroke="none"/>' for v in (-1, 1))
def lach(x, y, b=1.7): return f'<path d="M{x - b} {y}q{b} {b * 1.1:.1f} {2 * b} 0" fill="none" stroke-width="1"/>'
def back(x, y, a=5): return ''.join(f'<ellipse cx="{x + v * a}" cy="{y}" rx="1.5" ry="1" fill="#ff8fa8" opacity=".75" stroke="none"/>' for v in (-1, 1))
def ges(x, y, a=3.2, r=1): return aug(x, y, a, r) + lach(x, y + 1.6, 1.5) + back(x, y + 2, a + 2)
def stern(x, y, r, f='#ffd23f', w=1.3):
    return '<path d="M' + 'L'.join(f'{x + math.sin(k * math.pi / 5) * (r if k % 2 == 0 else r * .47):.1f} {y - math.cos(k * math.pi / 5) * (r if k % 2 == 0 else r * .47):.1f}' for k in range(10)) + f'Z" fill="{f}" stroke-width="{w}"/>'
def herz(x, y, s, f='#ff5f8d'): return g(x, y, s, f'<path d="M0 5C-9 -1-6-8 0-3.5 6-8 9-1 0 5Z" fill="{f}"/><path d="M-3.6-2.800q-1.4 1-.9 2.6" fill="none" stroke="#fff" stroke-width="1.1"/>')
def wolke(x, y, s, f='#fff', ge=True): return g(x, y, s, f'<path d="M-13 6a6 6 0 0 1 1-11.5 8.5 8.5 0 0 1 15-3 7 7 0 0 1 10 6.500A4.5 4.5 0 0 1 12 6Z" fill="{f}"/>' + (ges(0, -1) if ge else ''))
def funkel(x, y, r=3, f='#fff'): return f'<path d="M{x} {y - r}q{r * .18:.1f} {r * .82:.1f} {r} {r}q-{r * .82:.1f} {r * .18:.1f}-{r} {r}q-{r * .18:.1f}-{r * .82:.1f}-{r}-{r}q{r * .82:.1f}-{r * .18:.1f} {r}-{r}Z" fill="{f}" stroke="none"/>'
def palme(x, y, s): return g(x, y, s, '<path d="M-2 0Q1-12-2-22L2-22Q5-11 3 0Z" fill="#b57a45"/><path d="M-.5-6h3M0-11h3M0-16h3" stroke-width=".9" fill="none"/>' + ''.join(f'<path d="M0-22Q{a} {b} {c} {d}Q{a * .6:.1f} {b + 5} 0-22Z" fill="{f}" stroke-width="1.2"/>' for a, b, c, d, f in ((-9, -30, -15, -19, '#3fa85c'), (9, -30, 15, -19, '#3fa85c'), (-6, -36, -9, -33, '#57c274'), (7, -36, 10, -33, '#57c274'))) + '<circle cx="-2" cy="-20.5" r="2" fill="#7a4a26"/><circle cx="2.5" cy="-20" r="2" fill="#7a4a26"/>')
def huette(x, y, s, d='#e2b25a', w='#c98d55'): return g(x, y, s, f'<rect x="-9" y="-11" width="18" height="11" fill="{w}"/><path d="M-13-10Q-7-13 0-25 7-13 13-10Q0-6.5-13-10Z" fill="{d}"/><path d="M-6-12l3-6M0-10v-9M6-12l-3-6" fill="none" stroke-width=".9"/><path d="M-3 0v-5a3 3 0 0 1 6 0v5Z" fill="#6b3f1d"/><circle cx="-6.3" cy="-5" r="1.7" fill="#ffe58a" stroke-width=".9"/><circle cx="6.3" cy="-5" r="1.7" fill="#ffe58a" stroke-width=".9"/>')
def konf(P): return ''.join(f'<rect x="{x}" y="{y}" width="2.6" height="4" rx=".8" fill="{f}" stroke="none" transform="rotate({r} {x} {y})"/>' for x, y, f, r in P)
def kopf(x, y, s, haut, haar, sh, art): return g(x, y, s, f'<path d="M-9 17q0-10 9-10t9 10Z" fill="{sh}"/>' + (f'<path d="M-9 8V-2a9 9 0 0 1 18 0V8Z" fill="{haar}"/>' if art else '') + f'<circle r="7.6" fill="{haut}"/><path d="M-8-1C-8-10 8-10 8-1 5-3 4-5 1-5-2-5-5-3-8-1Z" fill="{haar}"/>' + ges(0, 1.2, 3, 1))


def szenen():
    A = {}
    A['entdecken'] = (G('entdecken', '#8fd8f8', '#d8f4ff', '#fff3c8'),
        ''.join(f'<path d="M{176 + k * 3.6:.1f} 66a{44 - k * 3.6:.1f} {44 - k * 3.6:.1f} 0 0 1 {88 - k * 7.2:.1f} 0" fill="none" stroke="{f}" stroke-width="3.8"/>' for k, f in enumerate(('#ff7b8a', '#ffb055', '#ffe26a', '#7fdc8a', '#7ab8f5')))
        + '<path d="M0 58Q60 44 130 55T260 52 360 56V66H0Z" fill="#9bdc7c"/><path d="M0 63Q90 53 190 61T360 60V66H0Z" fill="#6cc25f"/>'
        + ''.join(f'<path d="M272 24L{272 + math.cos(a * math.pi / 5) * 15:.1f} {24 + math.sin(a * math.pi / 5) * 15:.1f}" stroke="#ffb01f" stroke-width="2.6"/>' for a in range(10)) + '<circle cx="272" cy="24" r="9.5" fill="#ffd84a"/>' + ges(272, 23)
        + wolke(202, 18, .95) + ''.join(f'<path d="M{x} 27q-2.2 3.6 0 4.6 2.2-1 0-4.600Z" fill="#4fb0ee" stroke-width=".9"/>' for x in (194, 202, 210))
        + g(246, 57, .9, '<path d="M-1.5 0V-24h3V0Z" fill="#a8703c"/><path d="M-13-23H8l5 4-5 4H-13Z" fill="#ffe9b8"/><path d="M13-13H-8l-5 4 5 4H13Z" fill="#ffc87a"/><path d="M-8-19H4M-4-9H8" stroke-width="1.1"/>')
        + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{f}" stroke-width=".8"/>' for x, y, f in ((228, 60, '#ff8fb3'), (262, 61, '#fff'), (300, 58, '#ffd23f'), (214, 62, '#fff'), (318, 61, '#ff8fb3'))))
    A['tiere'] = (G('tiere', '#bdeefc', '#5fc9e6', '#2794c6'),
        '<path d="M0 26q15-7 30 0t30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0V66H0Z" fill="#48b8dc" stroke="none"/><path d="M0 40q15-6 30 0t30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0 30 0V66H0Z" fill="#2f9fcd" stroke="none"/>'
        + g(212, 42, 1, '<path d="M-19 0C-19-13-6-16 3-14 12-12 16-4 19-7 18-13 22-15 26-12 26-8 23-6 21-4 20 10 8 13-3 13-13 13-19 8-19 0Z" fill="#5b8fd9"/><path d="M-18.5 3C-12 8 2 8 12 5 8 12 2 13-3 13-12 13-18 9-18.5 3Z" fill="#e8f5ff" stroke-width="1.2"/><path d="M-11 9v3M-6 9.500v3M-1 9.500v3" stroke-width=".8"/><path d="M-4-15q-1-6-6-7M-4-15q1-7 6-7" fill="none" stroke="#fff" stroke-width="2"/>' + ges(-11, -2, 3.3, 1.2))
        + g(262, 30, .95, '<path d="M-13 6C-9-8 5-11 12-2 9-1 8 0 8 2 3-2-5 0-9 8Z" fill="#8fd0ee"/><path d="M-1-6.500Q2-12 6-10 4-7 4-4.500Z" fill="#6db7dd"/><path d="M-9 8q-6 0-7 4 5 1 8-1 2 3 5 1 0-3-6-4Z" fill="#6db7dd"/><path d="M8 2l7-1-3-3Z" fill="#8fd0ee"/><circle cx="6" cy="-3" r="1.2" fill="#2a1b12" stroke="none"/>', -8)
        + g(296, 52, .9, '<ellipse cx="-12" cy="6" rx="4.5" ry="2.5" fill="#8fd67a" transform="rotate(-25-12 6)"/><ellipse cx="8" cy="7" rx="4.5" ry="2.5" fill="#8fd67a" transform="rotate(25 8 7)"/><circle cx="14" cy="-1" r="5.5" fill="#a8e492"/><path d="M-14 4C-13-11 9-11 10 4Z" fill="#4c9a5a"/><path d="M-7-5l5-1 4 3-2 5h-6l-3-3Z" fill="#7cc47a" stroke-width="1"/><circle cx="16" cy="-2.5" r="1.1" fill="#2a1b12" stroke="none"/><path d="M14 1.500q2 1.5 4 0" fill="none" stroke-width=".9"/>')
        + g(240, 56, .7, '<path d="M-7 0Q0-7 8 0 0 7-7 0ZM-7 0l-6-5v10Z" fill="#ffb347"/><path d="M1-4v8" stroke="#fff" stroke-width="2"/><circle cx="4" cy="-1" r="1.1" fill="#2a1b12" stroke="none"/>')
        + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".45" stroke="#fff" stroke-width=".8"/>' for x, y, r in ((178, 52, 2.5), (184, 44, 1.6), (274, 58, 2), (280, 50, 1.4), (316, 42, 2.4), (322, 34, 1.5), (180, 34, 1.3)))
        + '<path d="M250 14q3-4 6 0 3-4 6 0" fill="none" stroke-width="1.3"/>')
    A['unterwegs'] = (G('unterwegs', '#ffd9a0', '#ffeecb', '#a8e4ee'),
        '<circle cx="300" cy="22" r="10" fill="#ff9d5c" stroke="none" opacity=".85"/><path d="M0 38H360V66H0Z" fill="#58c0d8" stroke="none"/><path d="M0 44q12-4 24 0t24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0 24 0" fill="none" stroke="#c9f2f7" stroke-width="1.4"/><path d="M0 54Q110 47 210 55T360 58V66H0Z" fill="#f3d79b"/>'
        + palme(186, 60, .85)
        + g(214, 51, 1, '<circle cx="-11" cy="6" r="5" fill="#3a3a44"/><circle cx="-11" cy="6" r="2" fill="#e9edf2" stroke-width=".8"/><circle cx="12" cy="6" r="5" fill="#3a3a44"/><circle cx="12" cy="6" r="2" fill="#e9edf2" stroke-width=".8"/><path d="M-17 4C-17-5-8-6-2-6L0 2H5L8-13H12L15 1C10 0 7 2 6 6H-5C-6 0-12-1-17 4Z" fill="#ff6f8f"/><path d="M-14-6.500Q-8-10-1-7.500L-2-5H-14Z" fill="#7a4a2c"/><path d="M6-14h7" stroke-width="2.4"/><circle cx="14" cy="-8" r="2" fill="#ffe58a" stroke-width="1"/>')
        + g(262, 42, 1, '<path d="M-15 0H16L11 8H-10Z" fill="#c9814a"/><path d="M-13 3H14" stroke="#fff3d8" stroke-width="1.3"/><path d="M-1 0V-24" stroke-width="1.7"/><path d="M1-23Q14-14 13-3H1Z" fill="#fff"/><path d="M1-16q7 2 10 5M1-9q8 0 12 2" stroke="#ff8a6a" stroke-width="1.7" fill="none"/><path d="M-3-20Q-11-11-11-3H-3Z" fill="#ffd23f"/>')
        + '<path d="M326 62L300 32" stroke="#8a5a30" stroke-width="2.2"/><path d="M300 32Q290 36 291 47" fill="none" stroke-width=".9"/><circle cx="291" cy="48" r="2.6" fill="#ff4d5e" stroke-width="1"/><path d="M288.5 47.500h5" stroke="#fff" stroke-width="1.2"/>'
        + g(306, 52, .75, '<path d="M-7 0Q0-7 8 0 0 7-7 0ZM-7 0l-6-5v10Z" fill="#6fb8f0"/><circle cx="4" cy="-1" r="1.2" fill="#2a1b12" stroke="none"/>', -28))
    A['spiel'] = (G('spiel', '#ffe08a', '#fff2c4', '#ffd2a0'),
        ''.join(f'<path d="M248 40L{248 + math.cos(a) * 260:.0f} {40 + math.sin(a) * 260:.0f} {248 + math.cos(a + .13) * 260:.0f} {40 + math.sin(a + .13) * 260:.0f}Z" fill="#fff" opacity=".55" stroke="none"/>' for a in [k * math.pi / 12 for k in range(24)])
        + '<path d="M0 58H360V66H0Z" fill="#d98a4f"/><path d="M226 58V50H270V58M206 58V54H226M270 58V55H290V58" fill="#f0b070"/>'
        + g(248, 30, 1.05, '<path d="M-10-14C-19-15-19-2-8-1M10-14C19-15 19-2 8-1" fill="none" stroke="#2a1b12" stroke-width="4.6"/><path d="M-10-14C-19-15-19-2-8-1M10-14C19-15 19-2 8-1" fill="none" stroke="#ffc52e" stroke-width="2"/><path d="M-11-18H11C11-4 7 5 0 7-7 5-11-4-11-18Z" fill="#ffd23f"/><path d="M-3 7H3V13H-3ZM-9 13H9V19H-9Z" fill="#ffb01f"/><path d="M-8-15q0 9 4 14" stroke="#fff" stroke-width="1.7" fill="none"/>' + ges(1, -8, 3.4, 1.15))
        + g(208, 42, 1, '<circle r="9.5" fill="#d6f04a"/><path d="M-8-5Q-1 0-6 8M8-5Q1 0 6 8" fill="none" stroke="#fff" stroke-width="1.9"/>' + ges(0, -.5, 2.8, 1))
        + g(290, 40, .95, '<path d="M-7-22L-1-6 5-22Z" fill="#ff5f7a"/><path d="M5-22L0-8-4-22Z" fill="#5aa8f0"/><circle cy="2" r="10" fill="#dfe6ee"/><circle cy="2" r="7" fill="#c3cedb" stroke-width="1"/>' + ges(0, 1, 2.7, .95))
        + konf([(182, 14, '#ff6f91', 20), (196, 22, '#4fb0ee', -30), (222, 10, '#5fc97a', 40), (270, 14, '#b07ae8', 15), (312, 18, '#ff9d3c', -20), (306, 52, '#4fb0ee', 30), (186, 46, '#b07ae8', -15), (322, 44, '#ff6f91', 35)]))
    A['gemein'] = (G('gemein', '#ffc4dc', '#ffe3ea', '#fff0d6'),
        '<path d="M160 4Q210 24 262 8T360 10" fill="none" stroke-width="1.2"/>' + herz(184, 13, .7, '#ff8fb3') + herz(212, 18, .75) + herz(240, 15, .7, '#ffc14a') + herz(270, 12, .7, '#8fd0ee')
        + '<path d="M0 57Q100 48 200 56T360 55V66H0Z" fill="#a8dc8a"/>' + huette(198, 60, .78) + huette(312, 60, .9, '#7cc47a', '#e0a070')
        + kopf(222, 44, 1, '#f6cda8', '#7a4526', '#4fb8b0', 0) + kopf(246, 45, 1, '#b9815a', '#2f1d16', '#ff8a5c', 1)
        + kopf(270, 44, 1, '#fbdcc0', '#f0b84a', '#8f7ae0', 1) + herz(234, 33, .65) + herz(258, 33, .65, '#ff8fb3'))
    A['events'] = (G('events', '#6a5ac8', '#b98ae6', '#ffc3dd'),
        ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff" stroke="none" opacity=".9"/>' for x, y in ((170, 22), (192, 34), (236, 26), (262, 40), (292, 24), (322, 34), (214, 16), (306, 10)))
        + ''.join(f'<path d="M{x + math.cos(a) * 3:.1f} {y + math.sin(a) * 3:.1f}L{x + math.cos(a) * r:.1f} {y + math.sin(a) * r:.1f}" stroke="{f}" stroke-width="1.9"/>' for x, y, r, f in ((228, 24, 11, '#ffe26a'), (290, 28, 9, '#7ff0e0')) for a in [k * math.pi / 5 for k in range(10)])
        + '<path d="M150 2Q205 18 260 6T362 4" fill="none" stroke-width="1.3"/>' + ''.join(f'<path d="M{x} {y}h9l-4.5 9Z" fill="{f}" stroke-width="1.2"/>' for x, y, f in ((166, 6, '#ff6f91'), (184, 10, '#ffd23f'), (202, 11, '#6fd0f0'), (244, 9, '#ff9d3c'), (264, 5, '#7fdc8a')))
        + ''.join(g(x, y, .85, f'<path d="M0 10Q-3 18 1 27" fill="none" stroke-width="1.1"/><path d="M-8-1a8 9.5 0 0 1 16 0C8 6 3 9 0 10-3 9-8 6-8-1Z" fill="{f}"/><path d="M-4.5-4q1-3 3-3.5" stroke="#fff" stroke-width="1.5" fill="none"/>' + ges(0, 0, 2.6, .95)) for x, y, f in ((194, 35, '#ff7fa6'), (212, 41, '#6fd0f0')))
        + '<path d="M0 60Q90 54 200 60T360 59V66H0Z" fill="#7c4fb8"/>'
        + g(262, 48, 1, '<path d="M-20-9H20V-3.500a3.5 3.5 0 0 0 0 7V9H-20V3.500a3.5 3.5 0 0 0 0-7Z" fill="#ffd86a"/><path d="M10-8V8" stroke-dasharray="2 2" stroke-width="1.2"/>' + ges(-5, -1, 3.2, 1.1) + stern(15, 0, 3, '#ff7f5c', 1), -8)
        + g(312, 50, .9, '<path d="M-10 12L0-14 10 12Z" fill="#ff8fb3"/><path d="M-6 2H6M-3-6H3M-8.5 8H8.5" stroke="#fff" stroke-width="2"/><circle cy="-15" r="3" fill="#ffe26a"/>'))
    A['shoppen'] = (G('shoppen', '#ffe2ee', '#fff3e2', '#ffd9b8'),
        ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" stroke="none" opacity=".9"/>' for x in range(8, 360, 22) for y in ((14, 36) if (x // 22) % 2 else (25, 47)))
        + '<path d="M0 57H360V66H0Z" fill="#e8b078"/>'
        + g(198, 57, 1, '<rect x="-20" y="-28" width="40" height="28" fill="#fff6e6"/><rect x="-16" y="-17" width="17" height="11" fill="#bfeaf5"/><path d="M5 0V-17H16V0Z" fill="#c9814a"/><circle cx="13" cy="-8" r="1" fill="#ffd23f" stroke-width=".7"/><path d="M-14-6v-6h5v6M-6-6v-8h5v8" fill="#ff9fbf" stroke-width="1"/>' + ''.join(f'<path d="M{-24 + k * 8}-32H{-16 + k * 8}V-23a4 4 0 0 1-8 0Z" fill="{"#ff6f91" if k % 2 == 0 else "#fff"}"/>' for k in range(6)) + '<path d="M-24-32L-20-38H20L24-32Z" fill="#ff8fa8"/>')
        + g(240, 46, 1, '<path d="M-9 0H9L6 11H-6Z" fill="#8fd0ee"/><path d="M-4 1l1 9M0 1v9M4 1l-1 9" stroke-width=".9"/><path d="M-11 0C-12-6-7-7-6-7-6-12-2-13 0-16 2-12 7-12 6-7 11-7 12-2 11 0Z" fill="#ffb3cf"/><circle cy="-16" r="2.8" fill="#ff4d5e"/>' + ges(0, -4, 3, 1))
        + g(272, 45, 1, '<circle r="11.5" fill="#e8a860"/><path d="M0-10.500C8-10.5 11-4 10 1 9 5 7 4 5 7 2 10-2 7-5 8-9 6-11 0-9-5-7-9-4-10.5 0-10.500Z" fill="#ff8fb3" stroke-width="1.2"/><circle r="3.4" fill="#fff0de"/><path d="M-6-3l2-1M-3 5l2 1M4 4l2-1M5-5l1 2M-1-8l2 0" stroke="#fff" stroke-width="1.7"/>')
        + g(303, 47, 1, '<path d="M-5-7V-11a5 5 0 0 1 10 0V-7" fill="none"/><path d="M-10-8H10L12 11H-12Z" fill="#4fc4b4"/>' + ges(0, 0, 3.3, 1.1)) + funkel(224, 20, 4, '#ff9fbf') + funkel(286, 24, 4, '#ffb347'))
    A['fleiss'] = (G('fleiss', '#c8f2cc', '#ecfbe0', '#fff2c0'),
        '<path d="M0 57Q90 48 180 57T360 55V66H0Z" fill="#8fd67a"/>'
        + g(196, 36, 1, '<rect x="-14" y="-20" width="28" height="39" rx="3" fill="#c9814a"/><rect x="-11" y="-16" width="22" height="32" rx="1.5" fill="#fffdf4" stroke-width="1.2"/><rect x="-6" y="-23" width="12" height="6" rx="2" fill="#cfd8e2"/>' + ''.join(f'<path d="M-8 {y}l2 2.4 3.8-4.8" stroke="#2fae5a" stroke-width="2.2" fill="none"/><path d="M1 {y}h7" stroke="#a89888" stroke-width="1.6"/>' for y in (-9, 0, 9)), -5)
        + g(236, 38, 1.05, '<path d="M0-20C3-12 12-9 11 4 10 13 4 16 0 16-5 16-11 12-11 4-11-3-6-5-6-11-3-10-1-14 0-20Z" fill="#ff8a3c"/><path d="M1-6C3 0 7 1 6 8 5 13 2 14 0 14-3 14-6 12-6 8-6 3 0 1 1-6Z" fill="#ffd84a" stroke="none"/>' + ges(0, 6, 3, 1.1))
        + g(274, 38, 1, '<rect x="-15" y="-15" width="30" height="31" rx="4" fill="#fffdf4"/><path d="M-15-6V-11a4 4 0 0 1 4-4H11a4 4 0 0 1 4 4V-6Z" fill="#ff6f7f"/><path d="M-7-19v7M7-19v7" stroke-width="2.4"/>' + ''.join(f'<rect x="{-11 + (k % 4) * 6}" y="{-2 + (k // 4) * 6}" width="4" height="4" rx="1" fill="{"#5fc97a" if k < 9 else "#e8e0d4"}" stroke="none"/>' for k in range(12)))
        + stern(303, 40, 11.5) + ges(303, 39.5, 2.8, 1) + g(331, 57, .8, '<path d="M0 6V-4M0 0Q-7 0-7-6 0-6 0 0ZM0-2Q7-2 7-9 0-9 0-2Z" fill="#4fb85c"/>') + funkel(256, 14, 4, '#ffc52e') + funkel(218, 14, 3.4, '#fff'))
    A['besonders'] = (G('besonders', '#ffd27a', '#ffeab8', '#ffd0dc'),
        ''.join(f'<path d="M252 44L{252 + math.cos(a) * 240:.0f} {44 + math.sin(a) * 240:.0f} {252 + math.cos(a + .17) * 240:.0f} {44 + math.sin(a + .17) * 240:.0f}Z" fill="#fff" opacity=".45" stroke="none"/>' for a in [k * math.pi / 9 for k in range(18)])
        + '<path d="M0 59Q90 53 190 59T360 58V66H0Z" fill="#f3c98a"/>'
        + g(252, 47, 1.15, '<path d="M-15 0C-19-13-9-20 0-21 9-20 19-13 15 0L8 4H-8Z" fill="#ffb3cf"/><path d="M0-20V2M-7-18L-4 2M7-18L4 2M-13-11L-7 2M13-11L7 2" fill="none" stroke="#e0709c" stroke-width="1.2"/><path d="M-16 1C-14 11 14 11 16 1 8-3-8-3-16 1Z" fill="#ff9fc0"/><circle cy="0" r="5.5" fill="#fff"/>' + aug(0, -.3, 2, .8) + lach(0, 1.3, 1.1))
        + g(204, 47, 1, '<rect x="-13" y="-10" width="26" height="21" rx="2" fill="#8f7ae0"/><rect x="-15" y="-15" width="30" height="7" rx="2" fill="#a896f0"/><path d="M-3-15H3V11H-3Z" fill="#ffd23f"/><path d="M0-15C-4-24-13-22-10-17-8-14-3-15 0-15ZM0-15C4-24 13-22 10-17 8-14 3-15 0-15Z" fill="#ffd23f"/>' + aug(0, -1, 7, 1.1) + back(0, 2, 8.5))
        + g(299, 45, 1, '<path d="M-14 12L-17-9-7-1 0-13 7-1 17-9 14 12Z" fill="#ffd23f"/><path d="M-14 7H14" stroke-width="1.3"/><circle cx="-17" cy="-10" r="2.2" fill="#ff6f91"/><circle cy="-14" r="2.6" fill="#6fd0f0"/><circle cx="17" cy="-10" r="2.2" fill="#7fdc8a"/>' + ges(0, 1.5, 3.2, 1.1))
        + konf([(178, 16, '#ff6f91', 20), (222, 20, '#4fb0ee', -25), (278, 16, '#5fc97a', 40), (322, 20, '#b07ae8', -10), (184, 38, '#4fb0ee', 30)]) + funkel(228, 34, 4) + funkel(274, 32, 4) + funkel(204, 13, 4))
    A['abzeichen'] = (G('abzeichen', '#bcd4f8', '#dfeaff', '#cfd6fa'),
        '<path d="M0 0H360V12Q330 24 300 12T240 12 180 12 120 12 60 12 0 12Z" fill="#7a8fe0" stroke-width="1.3"/><path d="M0 60H360V66H0Z" fill="#b98a5c"/>'
        + ''.join(g(x, 38, 1, f'<path d="M-8-22L-2-6H4L8-22H2L0-14-2-22Z" fill="{b}"/><circle cy="4" r="12" fill="{f}"/><circle cy="4" r="9" fill="{h}" stroke-width="1"/>' + ges(0, 3, 3, 1.1)) for x, f, h, b in ((204, '#e8a870', '#f6c79a', '#5fc97a'), (246, '#ffcf3a', '#ffe58a', '#ff6f7f'), (288, '#cfd8e4', '#eef3f8', '#5aa8f0')))
        + funkel(225, 26, 4) + funkel(268, 52, 4) + funkel(312, 30, 4))
    A['geheim'] = (G('geheim', '#4a3f8f', '#8a72cc', '#e0c4f2'),
        ''.join(stern(x, y, r, '#fff3b0', .6) for x, y, r in ((176, 14, 2.4), (206, 24, 1.8), (232, 10, 2.4), (270, 20, 1.8), (322, 26, 2.2), (190, 38, 1.7)))
        + '<path d="M304 6a12 12 0 1 0 9 20 13.5 13.5 0 0 1-9-20Z" fill="#ffe99a"/><circle cx="296" cy="17" r="1" fill="#2a1b12" stroke="none"/><path d="M294 21q2 1.5 4 .5" fill="none" stroke-width="1"/>'
        + '<path d="M0 58Q90 50 190 58T360 57V66H0Z" fill="#6a55a8"/>'
        + g(244, 47, 1.1, '<path d="M-17-5C-17-18 17-18 17-5Z" fill="#c9814a"/><rect x="-17" y="-5" width="34" height="16" rx="2" fill="#b06a38"/><path d="M-11-13.500V11M11-13.500V11" stroke="#ffd23f" stroke-width="3"/><path d="M-17-5H17" stroke-width="2.2"/><rect x="-4" y="-8" width="8" height="9" rx="2" fill="#ffd23f"/><circle cy="-4.5" r="1.3" fill="#2a1b12" stroke="none"/>' + aug(0, 5, 5.5, 1.2) + back(0, 7.5, 7) + lach(0, 6.5, 1.6))
        + g(204, 46, 1, '<circle cy="-8" r="7" fill="#ffd23f"/><circle cy="-8" r="2.8" fill="#8a72cc"/><path d="M-1.8-1H1.800V14H-1.800ZM1.8 6H7V9H1.800ZM1.8 11H6V14H1.800Z" fill="#ffd23f"/>', 24)
        + g(284, 50, .95, '<path d="M-6-11Q0-21 6-11" fill="none" stroke-width="1.7"/><rect x="-7" y="-11" width="14" height="19" rx="3" fill="#5a4a3a"/><rect x="-4.5" y="-8" width="9" height="13" rx="2" fill="#ffe26a" stroke-width="1"/><path d="M0-5q4 4 0 8-4-4 0-8Z" fill="#ff8a3c" stroke-width=".8"/>')
        + ''.join(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="900" fill="#fff" stroke-width="2.6" paint-order="stroke" text-anchor="middle" transform="rotate({r} {x} {y})">?</text>' for x, y, z, r in ((222, 28, 17, -12), (264, 32, 14, 12), (318, 52, 15, 10))))
    # --- 28.12.: Sticker-Seite
    gras = lambda f1, f2: f'<path d="M0 56Q90 46 190 55T360 53V66H0Z" fill="{f1}"/><path d="M0 62Q110 54 220 61T360 60V66H0Z" fill="{f2}"/>'
    bl = lambda P: ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{f}" stroke-width=".8"/>' for x, y, f in P)
    muschel = lambda x, y, s, f: g(x, y, s, f'<path d="M-15 0C-19-13-9-20 0-21 9-20 19-13 15 0L8 4H-8Z" fill="{f}"/><path d="M0-20V2M-7-18L-4 2M7-18L4 2M-13-11L-7 2M13-11L7 2" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.2"/>' + ges(0, -5, 4, 1.3))
    fisch = lambda x, y, s, f, r=0: g(x, y, s, f'<path d="M-9 0Q0-9 10 0 0 9-9 0ZM-9 0l-7-6v12Z" fill="{f}"/><path d="M1-5Q-2 0 1 5" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="1.4"/><circle cx="5.5" cy="-1.4" r="1.3" fill="{K}" stroke="none"/><circle cx="5.9" cy="-1.8" r=".45" fill="#fff" stroke="none"/><path d="M6 2q1.500 .6 2.4-.6" fill="none" stroke-width=".9"/>', r)
    welle = lambda y, f: f'<path d="M0 {y}q15-6 30 0' + 't30 0' * 11 + f'V66H0Z" fill="{f}" stroke="none"/>'
    blas = lambda P: ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".5" stroke="#fff" stroke-width=".8"/>' for x, y, r in P)
    A['haupt'] = (G('haupt', '#9adcf6', '#d9f5ff', '#fdf3cf'),
        wolke(196, 16, .8) + wolke(318, 14, .6, ge=False) + gras('#9bdc7c', '#6cc25f')
        + g(252, 58, 1.05, '<path d="M-28 0V-22H28V0Z" fill="#ffd9e6"/><path d="M-32-20V-34H-20V-20ZM20-20V-34H32V-20Z" fill="#ffc4d8"/><path d="M-34-34Q-26-50-18-34ZM18-34Q26-50 34-34Z" fill="#ff7fa8"/><path d="M-15-22C-17-36-8-43 0-44 8-43 17-36 15-22Z" fill="#ff9dbd"/><path d="M0-43V-22M-7-40L-4-22M7-40L4-22" stroke="#fff" stroke-width="1.2" fill="none"/><path d="M-6 0V-9a6 6 0 0 1 12 0V0Z" fill="#8a4a2a"/><circle cx="-17" cy="-11" r="3" fill="#ffe99a"/><circle cx="17" cy="-11" r="3" fill="#ffe99a"/>')
        + huette(196, 60, .72) + huette(306, 61, .72, '#7cc47a', '#e0a070') + bl(((178, 61, '#ff8fb3'), (216, 62, '#fff'), (288, 62, '#ffd23f'), (322, 60, '#ff8fb3'))))
    A['kokos'] = (G('kokos', '#ffd3a0', '#ffeecb', '#a9ecec'),
        '<circle cx="236" cy="30" r="13" fill="#ff9d5c" stroke="none" opacity=".9"/>' + welle(40, '#58c9da') + welle(47, '#38b4cf') + '<path d="M150 66Q230 46 360 56V66Z" fill="#ffe2a8"/>'
        + palme(214, 60, 1.1) + palme(312, 61, 1.3) + g(262, 56, .85, '<circle r="9" fill="#8a5632"/><path d="M-9-1Q0 4 9-1 8-10 0-10-8-10-9-1Z" fill="#fffaf0"/><path d="M2-8L10-20" stroke="#ff6f91" stroke-width="2.2"/>' + ges(0, -3, 3, 1.1))
        + g(286, 60, .6, stern(0, 0, 8, '#ff9f6a') + ges(0, 0, 2.4, 1)))
    A['perle'] = (G('perle', '#8fe0ee', '#4fb8d8', '#2a7fae'),
        blas(((178, 40, 2.6), (186, 28, 1.8), (232, 20, 2.2), (300, 18, 2.4), (320, 36, 1.8), (274, 30, 1.500))) + '<path d="M0 60Q100 52 200 60T360 58V66H0Z" fill="#f3dca2"/>'
        + g(226, 58, .9, '<path d="M-22 0C-26-26-12-38 0-38S26-26 22 0Z" fill="#d8f8ff" fill-opacity=".85"/><path d="M-9 0V-14H9V0Z" fill="#ffd9a0"/><path d="M-12-13Q0-26 12-13Z" fill="#ff8fb3"/><path d="M-15-24Q-10-32-4-33" fill="none" stroke="#fff" stroke-width="2"/>')
        + g(290, 61, 1, '<path d="M-6 0C-3-10-5-18-8-24L8-24C5-18 3-10 6 0Z" fill="#a8703c"/><path d="M-26-24C-30-38-14-44-8-42-4-50 8-50 11-42 24-44 28-30 22-24 12-18-14-18-26-24Z" fill="#7fce7a"/>' + ges(0, -31, 5, 1.4)) + fisch(252, 40, .75, '#ffb347'))
    A['event'] = (A['events'][0].replace('kgevents', 'kgevent'), A['events'][1])
    A['natur'] = (G('natur', '#ffd9b0', '#ffeed0', '#d8f2c0'),
        '<circle cx="300" cy="24" r="12" fill="#ffb35c" stroke="none" opacity=".85"/>' + gras('#a9dc7c', '#7cc661')
        + g(236, 52, 1.1, '<path d="M-22 7C-26-9-10-15 4-14 6-20 22-20 24-9 26-3 22 1 18 2 18 6 16 8 14 8H-17Q-21 9-22 7Z" fill="#c08a55"/><path d="M7-15q-1-5 3-5 3 1 2 5ZM16-16q0-4 3-4 3 2 1 5Z" fill="#a8703c"/><circle cx="15" cy="-9" r="1.4" fill="#2a1b12" stroke="none"/><path d="M20-6q3-1 3 1M17-2q3 2 5 0" fill="none" stroke-width="1.1"/><circle cx="11" cy="-5" r="2" fill="#ff8fa8" stroke="none" opacity=".7"/><path d="M-8-15q4-7 9-5 0 6-9 5Z" fill="#7fbf4a"/>')
        + g(288, 40, .9, '<path d="M0 0C-4-12-15-10-13-3-12 2-5 3 0 0ZM0 0C4-12 15-10 13-3 12 2 5 3 0 0ZM0 0C-4 8-11 9-10 4ZM0 0C4 8 11 9 10 4Z" fill="#b58af0"/><path d="M0-5V6" stroke-width="2"/>', 12)
        + g(196, 58, .8, '<path d="M-13 0H13L10 12H-10Z" fill="#d99a54"/><path d="M-13 0Q0-20 13 0" fill="none"/><circle cx="-5" cy="-2" r="4" fill="#ff5f6d"/><circle cx="4" cy="-2" r="4" fill="#8fd05a"/>') + bl(((214, 62, '#fff'), (272, 62, '#ff8fb3'), (314, 60, '#ffd23f'))))
    A['besond'] = (A['geheim'][0].replace('kggeheim', 'kgbesond'), A['geheim'][1])
    for n_, (f1, f2, f3, w1, w2) in enumerate((('#c9f1ff', '#8fdcf2', '#3fa9d0', '#5cc4e2', '#38a6cc'), ('#ffdcae', '#ffeecb', '#6fd6dc', '#5ed0d6', '#35b0bf'), ('#a9e6f4', '#4fb4d6', '#1f6a9c', '#3f9dc8', '#2478a8'), ('#d6f6cf', '#a8e6cf', '#3f9f8c', '#5cc2a8', '#37997f'))):
        bei = ('<path d="M176 32H226V37H176ZM182 37V66M218 37V66" fill="#c98d55" stroke-width="1.7"/>' + '<path d="M222 32L262 8" stroke="#8a5a30" stroke-width="2.2"/><path d="M262 8V40" stroke-width=".9"/><path d="M262 40q0 5 3 4" fill="none" stroke-width="1.4"/>',
               palme(216, 62, 1.05) + '<path d="M170 66Q214 54 250 66Z" fill="#ffe2a8"/>', muschel(214, 58, 1.0, '#c8a8f4'),
               g(214, 62, .85, '<path d="M-6 0C-3-10-5-18-8-24L8-24C5-18 3-10 6 0Z" fill="#a8703c"/><path d="M-26-24C-30-38-14-44-8-42-4-50 8-50 11-42 24-44 28-30 22-24 12-18-14-18-26-24Z" fill="#7fce7a"/>' + ges(0, -31, 5, 1.4)))[n_]
        P = ((262, 52, 1, '#ff9f4a', 0), (300, 42, 1.15, '#ffd23f', -10), (322, 57, .7, '#ff7fa0', 0)) if n_ == 0 else ((250, 48, 1.05, '#ff7f6a', -6), (290, 56, .85, '#6fd0f0', 0), (314, 42, .95, '#ffd23f', 8)) if n_ == 1 else ((246, 40, .9, '#7fe0d0', -8), (282, 52, 1.2, '#ffb347', 0), (320, 38, .7, '#ff8fd0', 0)) if n_ == 2 else ((252, 54, .9, '#ffe26a', 0), (290, 44, 1.2, '#ff8f5a', -6), (324, 57, .7, '#b58af0', 0))
        A[f'fisch{n_}'] = (G(f'fisch{n_}', f1, f2, f3), welle(30, w1) + welle(42, w2) + bei + ''.join(fisch(*p) for p in P) + blas(((238, 58, 1.8), (274, 36, 2), (308, 30, 1.6), (334, 46, 2))))
    A['planung'] = (G('planung', '#bfe6fa', '#e6f6ff', '#ffeac2'),
        '<path d="M0 11H360M0 22H360M0 33H360M0 44H360' + ''.join(f'M{x} 0V66' for x in range(11, 360, 11)) + '" stroke="#fff" stroke-width=".7" opacity=".75"/>' + wolke(290, 14, .7)
        + '<path d="M0 58H360V66H0Z" fill="#e0b478"/>'
        + g(204, 58, 1, '<path d="M-3 0V-46H3V0" fill="#ffc52e"/><path d="M-3-8L3-16-3-24 3-32-3-40" fill="none" stroke-width="1.1"/><path d="M-16-46H40V-41H-16Z" fill="#ffc52e"/><path d="M-10-46l4 5M0-46l4 5M10-46l4 5M20-46l4 5M30-46l4 5" stroke-width="1"/><rect x="-18" y="-46" width="7" height="10" fill="#8a94a4"/><path d="M34-41V-30" stroke-width="1.2"/><path d="M34-30q4 1 2 4t-4 0" fill="none" stroke-width="1.7"/>')
        + g(238, 58, .85, '<rect x="-14" y="-15" width="28" height="15" fill="#f6d9a8"/><path d="M-14-8H14M-5-15v7M5-15v7M0-8v8M-9-8v8M9-8v8" stroke-width=".9"/><path d="M-18-15H18" stroke="#8a5a30" stroke-width="3"/>')
        + g(276, 47, 1, '<path d="M-14 4C-14-13 14-13 14 4Z" fill="#ffd23f"/><path d="M-3-9.500Q0-12 3-9.500V4H-3Z" fill="#ffe99a"/><path d="M-17 4H17Q17 8 13 8H-13Q-17 8-17 4Z" fill="#ffb01f"/>')
        + g(311, 49, 1, '<path d="M-10 10L-3-13H3L10 10Z" fill="#ff7a3c"/><path d="M-6-3H6L8 3H-8Z" fill="#fff"/><path d="M-13 10H13" stroke-width="3"/>' + ges(0, 5.5, 2.4, .9)))
    return A


def svg(k):
    v, inh = szenen()[k]
    return (f'<svg class="gbg" viewBox="0 0 360 66" preserveAspectRatio="xMaxYMax slice" aria-hidden="true"><defs>{v}</defs><rect width="360" height="66" fill="url(#kg{k})"/>'
            f'<g stroke="{K}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{inh}</g></svg>')


# Überschrift der Kategorie (Anfang) -> Bild
KAT = {'Entdecken': 'entdecken', 'Tiere': 'tiere', 'Unterwegs': 'unterwegs', 'Spiel': 'spiel', 'Gemeinschaft': 'gemein', 'Events': 'events', 'Shoppen': 'shoppen', 'Fleiß': 'fleiss', 'Besonderes': 'besonders',
       'Deine Abzeichen': 'abzeichen', 'Geheime': 'geheim', 'In Planung': 'planung'}


def einsetzen(html):
    import re
    def r(m):
        n = next((b for a, b in KAT.items() if a in m.group(1)), None)
        if not n:
            print('ACHTUNG – Erfolgs-Kategorie ohne Bild:', m.group(1)[-40:])
            return m.group(0)
        return m.group(0).replace('</summary>', svg(n) + '</summary>')
    return re.sub(r'<summary><span>(.*?)</span><b class="gz".*?</summary>', r, html)
