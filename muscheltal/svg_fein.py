"""Feiner Zeichenstil für kleine SVG-Bilder (Fische, Erfolge, Sticker): aus flachen Farbflächen werden Verläufe mit Licht von
links oben, die dicken schwarzen Konturen werden dünner und bekommen den dunklen Ton der Fläche. Läuft nur beim Bauen."""
import re
def _t(h, k):
    h = h.lstrip("#"); h = "".join(c * 2 for c in h) if len(h) == 3 else h
    r = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(round(v + (255 - v) * k) if k > 0 else round(v * (1 + k)) for v in r)
def _hell(h):
    h = _t(h, 0).lstrip("#"); return sum(int(h[i:i + 2], 16) * g for i, g in ((0, .3), (2, .59), (4, .11)))
def fein(svg, pre="f"):
    defs, ids = [], {}
    def verlauf(f, rund):
        k = (_t(f, 0), rund)
        if k not in ids:
            ids[k] = i = f"{pre}{len(ids)}"
            weiss = _hell(f) > 235
            st = (("#fff", 0), (f, .5), (_t(f, -.14), 1)) if weiss else ((_t(f, .5), 0), (f, .48), (_t(f, -.3), 1))
            s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for c, o in st)
            defs.append(f'<radialGradient id="{i}" cx=".36" cy=".3" r=".78">{s}</radialGradient>' if rund else f'<linearGradient id="{i}" x1=".25" y1="0" x2=".7" y2="1">{s}</linearGradient>')
        return ids[k]
    def el(m):
        t, a, e = m[1], m[2], m[3]
        fm = re.search(r'\sfill="(#[0-9a-fA-F]{3,6})"', a)
        if not fm or t in ("text", "stop") or _hell(fm[1]) < 42: return m[0]
        f = fm[1]; a = a.replace(fm[0], f' fill="url(#{verlauf(f, t in ("circle", "ellipse"))})"', 1)
        if t != "g":
            sm = re.search(r'\sstroke="([^"]+)"', a); dk = _t(f, -.6 if _hell(f) < 200 else -.52)
            if sm and sm[1].lower() == "#2a1b12": a = a.replace(sm[0], f' stroke="{dk}"', 1)
            elif not sm: a += f' stroke="{dk}"' if GRUPPE[0] else ""
            wm = re.search(r'\sstroke-width="([\d.]+)"', a)
            if (sm and sm[1].lower() == "#2a1b12") or (not sm and GRUPPE[0]):
                a = a.replace(wm[0], f' stroke-width="{max(.8, float(wm[1]) * .7):.2g}"', 1) if wm else a + (' stroke-width="1.5"' if GRUPPE[0] else "")
        return f"<{t}{a}{e}>"
    GRUPPE = [bool(re.search(r'<g stroke="#2a1b12"', svg))]
    kopf, rest = re.match(r"(<svg[^>]*>)(.*)$", svg, re.S).groups()
    alt = re.findall(r"<defs>.*?</defs>", rest, re.S)  # vorhandene Verläufe unangetastet lassen
    for i, d in enumerate(alt): rest = rest.replace(d, f"\0{i}\0", 1)
    rest = re.sub(r"<(path|circle|ellipse|rect|polygon|g)(\s[^<>]*?)(/?)>", el, rest)
    for i, d in enumerate(alt): rest = rest.replace(f"\0{i}\0", d, 1)
    rest = rest.replace('stroke="#2a1b12"', 'stroke="#3b2519"')
    return kopf + ("<defs>" + "".join(defs) + "</defs>" if defs else "") + rest
