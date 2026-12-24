"""24.12.: Logo „Muschel mit Perle vor Sonnenuntergang“ im feinen Stil → alle Seiten-Icons + Kopfzeile. Aufruf: python3 logo.py && node logo.cjs"""
import re
M = lambda x, y: (540 + (x - 32) * 15.6, 800 + (y - 47) * 17.8)
P = lambda x, y: "%.0f %.0f" % M(x, y)
R = [(8.8, 40.8), (5, 34, 12.7, 32.7), (11.6, 25, 19.2, 26.7), (21, 19.1, 27.5, 23.4), (32, 17, 36.5, 23.4), (43, 19.1, 44.8, 26.7), (52.4, 25, 51.3, 32.7), (59, 34, 55.2, 40.8)]
form = "M" + P(32, 47) + "L" + P(*R[0]) + "".join("Q" + P(*r[:2]) + " " + P(*r[2:]) for r in R[1:]) + "Z"
K = [R[0]] + [r[2:] for r in R[1:]]
hell = dunkel = ""
def keil(a, b, u, v):
    q = lambda t: P(32 + (a[0] + (b[0] - a[0]) * t - 32) * 1.4, 47 + (a[1] + (b[1] - a[1]) * t - 47) * 1.4)
    return "M" + P(32, 47) + "L" + q(u) + "L" + q(v) + "Z"
for a, b in zip(K, K[1:]):
    dunkel += keil(a, b, 0, .2); hell += keil(a, b, .38, .62)
def svg(rund, k):
    """rund: Kreis mit dunklem Ring, sonst volles Quadrat; k: Vorsilbe der Kennungen (im HTML eindeutig)"""
    g = lambda i, kind, at, *s: f'<{kind} id="{k}{i}" {at}>' + "".join(f'<stop offset="{o}" stop-color="{f}"/>' for o, f in s) + f"</{kind}>"
    U = 'gradientUnits="userSpaceOnUse"'
    d = (g("h", "linearGradient", f'{U} x1="0" y1="0" x2="0" y2="740"', (0, "#ff6f61"), (.35, "#ff9a5a"), (.72, "#ffd04a"), (1, "#fff0b8"))
         + g("m", "linearGradient", f'{U} x1="0" y1="740" x2="0" y2="1080"', (0, "#2cc6d2"), (.5, "#1296b4"), (1, "#0a5c80"))
         + g("s", "radialGradient", f'{U} cx="540" cy="800" r="560"', (.1, "#fffaf2"), (.36, "#ffdccb"), (.68, "#ff9fb6"), (1, "#e94f86"))
         + g("g", "linearGradient", f'{U} x1="150" y1="240" x2="900" y2="800"', (0, "#fff0b4"), (.28, "#efbe4e"), (.6, "#c98e26"), (.82, "#e6b448"), (1, "#8f5f14"))
         + g("p", "radialGradient", f'{U} cx="508" cy="634" r="160"', (0, "#fff"), (.45, "#f7eeff"), (.8, "#c9b2f2"), (1, "#967cd0"))
         + f'<clipPath id="{k}k"><path d="{form}"/></clipPath>' + (f'<clipPath id="{k}c"><circle cx="540" cy="540" r="520"/></clipPath>' if rund else ""))
    b = (f'<path fill="url(#{k}h)" d="M0 0H1080V745H0Z"/><path fill="url(#{k}m)" d="M0 740H1080V1080H0Z"/>'
         f'<path d="{form}" fill="none" stroke="#3a1c12" stroke-width="72" stroke-linejoin="round"/><path d="{form}" fill="url(#{k}s)"/>'
         f'<g clip-path="url(#{k}k)"><path d="{dunkel}" fill="#b0205c" opacity=".3"/><path d="{hell}" fill="#fff" opacity=".5"/></g>'
         f'<path d="{form}" fill="none" stroke="url(#{k}g)" stroke-width="42" stroke-linejoin="round"/>'
         '<path d="M-20 868q125-62 250 0t250 0 250 0 250 0 250 0M-120 962q125-62 250 0t250 0 250 0 250 0 250 0" fill="none" stroke="#fff" stroke-width="18" opacity=".7"/>'
         f'<path d="M404 860Q428 762 480 754H600Q652 762 676 860Q540 892 404 860Z" fill="url(#{k}g)" stroke="#3a1c12" stroke-width="24" stroke-linejoin="round"/>'
         f'<circle cx="540" cy="672" r="112" fill="url(#{k}p)" stroke="#3a1c12" stroke-width="24"/><ellipse cx="502" cy="630" rx="28" ry="18" transform="rotate(-40 502 630)" fill="#fff"/>'
         '<path d="M770 150Q782 218 850 230Q782 242 770 310Q758 242 690 230Q758 218 770 150Z" fill="#fff"/>')
    if rund: b = f'<g clip-path="url(#{k}c)">{b}</g><circle cx="540" cy="540" r="512" fill="none" stroke="#2a1b12" stroke-width="52"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080"><defs>{d}</defs>{b}</svg>'
if __name__ == "__main__":
    open("favicon.svg", "w").write(svg(True, "f")); open("icon-quadrat.svg", "w").write(svg(False, "q"))
    p = "../vorlage.html"; s = open(p, encoding="utf-8").read()
    neu = svg(True, "lg").replace("<svg ", '<svg width="40" height="40" aria-hidden="true" ', 1)
    s, n = re.subn(r'(<div class="logo">)<svg.*?</svg>', lambda m: m[1] + neu, s, count=1); assert n == 1
    open(p, "w", encoding="utf-8").write(s)
