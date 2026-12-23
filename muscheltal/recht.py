"""23.12.: Rechtsseiten (Impressum, Datenschutz, AGB) im feinen Zeichenstil.
Nur Schmuck: gezeichnetes Kopfbild, Karten je Abschnitt, kleine Zeichen vor den Überschriften (aria-hidden).
Der Rechtstext selbst wird NIE verändert – pruefe() bricht den Bau ab, wenn sich auch nur ein Wort unterscheidet."""
import html, os, re
import popkunst as P

K = "#2a1b12"
_n = [0]


def bildchen(k, x, y, g, dreh=0):
    """popkunst-Zeichnung als Teil des Kopfbilds (eigene ids, damit sich Verläufe nicht überschneiden)"""
    _n[0] += 1
    s, pre = P.A[k], f"rk{_n[0]}_"
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m[1]}"', s)
    s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{pre}{m[1]})', s)
    s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m[1]}"', s)
    s = re.sub(r"^<svg[^>]*>", f'<svg x="{x}" y="{y}" width="{g}" height="{g}" viewBox="0 0 64 64">', s, count=1)
    return f'<g transform="rotate({dreh} {x + g / 2} {y + g / 2})">{s}</g>' if dreh else s


def palme(x, y, s, sp=1):
    w = "".join(f'<path d="M0 0Q{a * .5:.0f} {b - 9} {a} {b}Q{a * .45:.0f} {b * .5 - 1:.0f} 0 0z" fill="{f}" stroke="{K}" stroke-width="1.3" stroke-linejoin="round"/>'
                f'<path d="M0 0Q{a * .48:.0f} {b * .75 - 5:.0f} {a * .86:.0f} {b * .9:.0f}" fill="none" stroke="#d8f0a0" stroke-opacity=".6" stroke-width=".9"/>'
                for a, b, f in ((-27, 9, "#2f9550"), (27, 10, "#2f9550"), (-21, -9, "#48b35f"), (22, -8, "#48b35f"), (-9, 16, "#3aa556"), (11, 17, "#3aa556")))
    r = "".join(f'<path d="M{-3.2 + i * .5:.1f} {-7 - i * 7.6:.1f}q3.500 2 7 0" fill="none" stroke="#6b3d1c" stroke-width="1.100"/>' for i in range(6))
    return (f'<g transform="translate({x} {y}) scale({s * sp} {s})"><ellipse cx="3" cy="1" rx="13" ry="2.600" fill="{K}" fill-opacity=".18"/>'
            f'<path d="M-4.500 0Q-3-28 3-54l5 1Q3-26 4.500 0z" fill="url(#rst)" stroke="{K}" stroke-width="1.400"/>{r}'
            f'<g transform="translate(5.500 -53)">{w}<circle cx="-3" cy="4" r="3.200" fill="#8a5228" stroke="{K}" stroke-width="1.100"/><circle cx="3.500" cy="5" r="3.200" fill="#9c6232" stroke="{K}" stroke-width="1.100"/></g></g>')


def wolke(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 9a8.500 8.500 0 0 1 1-17 12 12 0 0 1 22-4 9.500 9.500 0 0 1 15 7 7.500 7.500 0 0 1 3 14z" fill="#fff" fill-opacity=".92"/>'
            '<path d="M-22 9a8.500 8.500 0 0 1-5-5q14 4 26 1t23 0q-1 3-3 4z" fill="#bfe3f2"/></g>')


def rathaus():
    """Impressum: kleines Insel-Büro mit Fahne, Säulen und Muschel im Giebel"""
    o = f'stroke="{K}" stroke-width="1.500" stroke-linejoin="round"'
    s = '<path d="M180 32V8" stroke="#6b3d1c" stroke-width="2.400" stroke-linecap="round"/><path d="M181 8q9-4 15 0t13 0v11q-7 4-13 0t-15 0z" fill="#e8467c" ' + o + '/><circle cx="194" cy="13.500" r="2.600" fill="#fff"/>'
    s += f'<rect x="128" y="56" width="104" height="52" fill="url(#rwa)" {o}/><path d="M118 57L180 28l62 29z" fill="url(#rda)" {o}/><path d="M133 53.500L180 33l47 20.500z" fill="#ffe7bd" stroke="{K}" stroke-opacity=".5"/>'
    s += bildchen("🐚", 170, 34, 20)
    for x in (134, 156, 196, 218):
        s += f'<rect x="{x}" y="60" width="8" height="45" fill="url(#rsa)" {o}/><rect x="{x - 2}" y="57" width="12" height="4.500" rx="1.500" fill="#fff8e8" {o}/><rect x="{x - 2}" y="103" width="12" height="5" rx="1.500" fill="#fff8e8" {o}/>'
    s += f'<path d="M170 108V82a10 10 0 0 1 20 0v26z" fill="#8a4a24" {o}/><path d="M180 73v35" stroke="{K}" stroke-width="1.100"/><circle cx="177" cy="92" r="1.300" fill="#ffd23f"/><circle cx="183" cy="92" r="1.300" fill="#ffd23f"/>'
    for x in (146, 204):
        s += f'<rect x="{x}" y="70" width="8" height="17" rx="4" fill="#8fd6ee" {o}/><path d="M{x + 1.500} {84}l5-11" stroke="#fff" stroke-opacity=".8" stroke-width="1.200"/>'
    s += f'<rect x="122" y="107" width="116" height="6" rx="2" fill="#f5e3c2" {o}/><rect x="116" y="112" width="128" height="6" rx="2" fill="#e6cfa6" {o}/>'
    return s


KOPF = {
    "impressum.html": (rathaus, [("✉", 262, 74, 40, 6), ("🐚", 82, 92, 24, -14)]),
    "datenschutz.html": (lambda: bildchen("🔐", 135, 18, 96), [("🗝", 244, 66, 44, 14), ("🦀", 78, 78, 40, 0)]),
    "agb.html": (lambda: bildchen("📜", 135, 18, 96), [("✏", 240, 58, 46, 10), ("🤝", 74, 70, 46, 0)]),
}


def kopfbild(datei):
    mitte, dazu = KOPF[datei]
    d = ('<linearGradient id="rhi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd4ee"/><stop offset=".62" stop-color="#d9f3f4"/><stop offset="1" stop-color="#ffe9c0"/></linearGradient>'
         '<linearGradient id="rme" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f9fc4"/><stop offset="1" stop-color="#4fd0cf"/></linearGradient>'
         '<linearGradient id="rsd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b8"/><stop offset="1" stop-color="#eec583"/></linearGradient>'
         '<linearGradient id="rst"><stop offset="0" stop-color="#c98d55"/><stop offset="1" stop-color="#8a5228"/></linearGradient>'
         '<linearGradient id="rwa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6df"/><stop offset="1" stop-color="#f0d5a4"/></linearGradient>'
         '<linearGradient id="rda" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0795a"/><stop offset="1" stop-color="#c94a35"/></linearGradient>'
         '<linearGradient id="rsa"><stop offset="0" stop-color="#e3cda4"/><stop offset=".4" stop-color="#fffaf0"/><stop offset="1" stop-color="#d4b98a"/></linearGradient>')
    wl = "".join(f'<path d="M{(i * 83) % 350} {87 + (i * 11) % 34}q5-3 10 0t10 0" fill="none" stroke="#e8fbff" stroke-opacity=".7" stroke-width="1.300" stroke-linecap="round"/>' for i in range(11))
    k = "".join(f'<circle cx="{54 + (i * 47) % 252}" cy="{121 + (i * 7) % 14}" r="{.7 + (i % 3) * .3:.1f}" fill="#b98a4c" fill-opacity=".55"/>' for i in range(24))
    return (f'<div class="rbild" aria-hidden="true"><svg viewBox="0 0 360 140" preserveAspectRatio="xMidYMid slice" focusable="false"><defs>{d}</defs><rect width="360" height="140" fill="url(#rhi)"/>'
            f'<circle cx="318" cy="26" r="21" fill="#fff3b8" fill-opacity=".55"/><circle cx="318" cy="26" r="13" fill="#ffd23f" stroke="#e8a51e" stroke-width="1.200"/>'
            + wolke(62, 26, .95) + wolke(262, 20, .6) + '<rect y="82" width="360" height="58" fill="url(#rme)"/>' + wl
            + f'<path d="M22 140Q34 112 92 108q88-10 176 0 58 4 70 32z" fill="#fff" fill-opacity=".6"/><path d="M30 140q14-25 66-28 84-9 168 0 52 3 66 28z" fill="url(#rsd)" stroke="{K}" stroke-opacity=".35"/>{k}'
            + palme(52, 126, .92, -1) + palme(306, 126, .86) + mitte() + "".join(bildchen(*b) for b in dazu) + "</svg></div>")


ZEICHEN = {
    "impressum.html": ["🏛", "✉", "✏", "🤝", "📋"],
    "datenschutz.html": ["👤", "📚", "🗄|💼", "🍪", "📱", "🗺", "🐚", "💌", "🎥|🎬", "📊", "⛅", "🎵", "📲", "✉", "📦", "ℹ", "🧸", "🔑", "🔒", "🔄"],
    "agb.html": {"agb": "📜", "widerruf": "🔁", "formular": "📋"},
}
CSS = """
.rbild{margin:16px auto 0;max-width:460px;border:3px solid var(--ink);border-radius:20px;overflow:hidden;box-shadow:4px 4px 0 var(--ink);line-height:0;background:#d9f3f4}
.rbild>svg{position:static!important;width:100%!important;height:auto!important;display:block}
.legal .rk{background:#fff;border:3px solid var(--ink);border-radius:20px;padding:14px 16px;margin:0 0 14px;box-shadow:4px 4px 0 var(--ink)}
.legal .rk>:last-child{margin-bottom:0}.legal .rk>h3:first-child,.legal .rk>p:first-child{margin-top:0}
@media(max-width:360px){.top h1{font-size:26px}}
.legal .rk h2{font-size:19px;hyphenate-limit-chars:14 5 5;display:flex;align-items:center;gap:10px;margin:0 0 8px;line-height:1.25;scroll-margin-top:12px}
.legal .rk h2>span:last-child{min-width:0;overflow-wrap:break-word;hyphens:auto}
.legal .rz{flex:none;width:42px;height:42px;border-radius:50%;background:#fff3cf;border:2.5px solid var(--ink);display:grid;place-items:center;font-size:25px;line-height:1}
.legal .rk .box{box-shadow:none;border-width:2px;background:#fffaf0}
.legal a{color:#c2255c;font-weight:900;overflow-wrap:anywhere}.legal code{overflow-wrap:anywhere}
"""


def _text(t):
    t = re.sub(r"<!--.*?-->|<style.*?</style>|<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r'<div class="rbild".*?</svg></div>', "", t, flags=re.S)
    t = re.sub(r'<span class="rz" aria-hidden="true">[^<]*</span>', "", t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def zeichen(datei, i, h2):
    z = ZEICHEN[datei]
    if isinstance(z, dict):
        m = re.search(r'id="(\w+)"', h2)
        z = z.get(m[1] if m else "", "📜")
    else:
        z = z[i] if i < len(z) else "🐚"
    return next((q for q in z.split("|") if q in P.A), "🐚")


def verschoenere(datei, t):
    vorher = _text(t)
    a = t.index('<main class="legal">') + len('<main class="legal">')
    b = t.index("</main>", a)
    teile = re.split(r"(?=<h2\b)" + (r"|(?=<h3\b)" if datei == "agb.html" else ""), t[a:b])
    aus, i = [], 0
    for x in teile:
        if not x.strip():
            continue
        if x.startswith("<h2"):
            z = zeichen(datei, i, x)
            i += 1
            x = re.sub(r"^(<h2[^>]*>)(.*?)(</h2>)", lambda m: f'{m[1]}<span class="rz" aria-hidden="true">{z}</span><span>{m[2]}</span>{m[3]}', x, count=1, flags=re.S)
        aus.append(f'<section class="rk">\n{x.strip()}\n</section>')
    t = t[:a] + "\n" + "\n".join(aus) + "\n" + t[b:]
    t = t.replace("</h1>", "</h1>\n" + kopfbild(datei), 1).replace("</style>", CSS + "</style>", 1)
    if _text(t) != vorher:
        raise SystemExit(f"recht.py: Text von {datei} hätte sich geändert – Bau abgebrochen")
    return t
