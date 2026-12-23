"""Seiten-Icon (Browser-Tab, Startbildschirm) – erzeugt favicon.svg und icon-quadrat.svg; PNG/ICO daraus mit Chromium gerendert."""
import math, os
K = "#2a1b12"
H = os.path.dirname(os.path.abspath(__file__))
def muschel(n=7, cx=256, cy=392, R=248, a0=-164, a1=-16):
    P = lambda a, r: (cx + math.cos(math.radians(a)) * r, cy + math.sin(math.radians(a)) * r * .98)
    st = (a1 - a0) / n
    rad = lambda t: R * (.86 + .14 * math.sin(math.pi * t))      # in der Mitte höher
    g = [(P(a0 + i * st, rad(i / n)), P(a0 + (i + 1) * st, rad((i + 1) / n)), P(a0 + (i + .5) * st, rad((i + .5) / n) * 1.24)) for i in range(n)]
    f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
    um = f"M{cx} {cy + 6}L{f(g[0][0])}" + "".join(f"Q{f(c)} {f(b)}" for a, b, c in g) + "Z"
    o = f'<path d="{um}" fill="url(#mu)" stroke="{K}" stroke-width="20" stroke-linejoin="round"/>'
    for i, (a, b, c) in enumerate(g):                              # helle Wölbung je Rippe
        m = a0 + (i + .5) * st; r = rad((i + .5) / n)
        p, q, s = P(m - st * .2, r * .97), P(m + st * .12, r * .97), P(m, r * .34)
        o += f'<path d="M{f(s)}L{f(p)}Q{f(P(m, r * 1.07))} {f(q)}Z" fill="#fff" opacity=".42"/>'
    for a, b, c in g[:-1]:                                         # Rillen
        dx, dy = b[0] - cx, b[1] - cy
        o += f'<path d="M{cx + dx * .2:.1f} {cy + dy * .2:.1f}L{cx + dx * .97:.1f} {cy + dy * .97:.1f}" stroke="#b02a5c" stroke-width="10" stroke-linecap="round"/>'
    o += f'<path d="M176 {cy + 34}Q180 {cy - 26} 222 {cy - 30}H290Q332 {cy - 26} 336 {cy + 34}Q256 {cy + 58} 176 {cy + 34}Z" fill="url(#sc)" stroke="{K}" stroke-width="18" stroke-linejoin="round"/>'
    o += f'<circle cx="256" cy="{cy - 20}" r="40" fill="url(#pe)" stroke="{K}" stroke-width="14"/><ellipse cx="243" cy="{cy - 34}" rx="11" ry="8" fill="#fff"/>'
    return o
DEF = ('<defs><linearGradient id="hi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb14a"/><stop offset=".5" stop-color="#ffe27a"/><stop offset=".66" stop-color="#fff3c4"/></linearGradient>'
 '<linearGradient id="me" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2fd0d6"/><stop offset="1" stop-color="#0b7f9c"/></linearGradient>'
 '<linearGradient id="mu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffa3bd"/><stop offset=".55" stop-color="#ff6f97"/><stop offset="1" stop-color="#d93a72"/></linearGradient>'
 '<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0cc"/><stop offset="1" stop-color="#ff9f86"/></linearGradient>'
 '<radialGradient id="pe" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fdeefa"/><stop offset="1" stop-color="#b9c6ea"/></radialGradient>'
 '<clipPath id="kr"><circle cx="256" cy="256" r="244"/></clipPath></defs>')
BG = ('<rect width="512" height="512" fill="url(#hi)"/><path d="M0 322Q43 300 85 322T171 322 256 322 341 322 427 322 512 322V512H0Z" fill="url(#me)"/>'
 '<path d="M0 322Q43 300 85 322T171 322 256 322 341 322 427 322 512 322" fill="none" stroke="#fff" stroke-width="12" opacity=".85"/>')
kopf = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">' + DEF
open(H + "/favicon.svg", "w").write(kopf + f'<g clip-path="url(#kr)">{BG}</g><g transform="translate(256 262) scale(.86) translate(-256 -276)">{muschel()}</g><circle cx="256" cy="256" r="243" fill="none" stroke="{K}" stroke-width="24"/></svg>')
open(H + "/icon-quadrat.svg", "w").write(kopf + BG + f'<g transform="translate(256 262) scale(.88) translate(-256 -276)">{muschel()}</g></svg>')
