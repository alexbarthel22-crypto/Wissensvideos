"""Figuren für 'Der Muschelschatz': Shelly, Rocco, Kai mit Startnummer, Brauen, Grinsen, Schweißtropfen.
Baut auf figuren.py auf (gleiche Teile-IDs: s01-{k}-aL/aR/lL/lR/bd/hd/ey/ms/mf/mo + neu mg, bl, br, sw)."""
from figuren import O, eyes, mouths, arm, leg

def extras(k, brow='#2a1a2e', w=6):
    # Grinsen mit Zähnen, Brauen, Schweißtropfen
    return (f'<g id="s01-{k}-mg" opacity="0"><clipPath id="s01-{k}-mc"><path d="M44,82 Q60,100 76,82 Z"/></clipPath>'
            f'<path d="M44,82 Q60,100 76,82 Z" fill="#7a1f35"/>'
            f'<g clip-path="url(#s01-{k}-mc)"><rect x="40" y="80" width="40" height="8.5" fill="#fff"/><ellipse cx="60" cy="97" rx="9" ry="5" fill="#ff7a8a"/>'
            f'<path d="M50,81 L50,88.5 M55,81 L55,88.5 M60,81 L60,88.5 M65,81 L65,88.5 M70,81 L70,88.5" stroke="#c9c9d6" stroke-width="1.2"/></g>'
            f'<path d="M44,82 Q60,100 76,82 Z" fill="none" stroke="{O}" stroke-width="3" stroke-linejoin="round"/></g>'
            f'<path id="s01-{k}-bl" d="M38,46 Q46,41 54,45" stroke="{brow}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path id="s01-{k}-br" d="M66,45 Q74,41 82,46" stroke="{brow}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path id="s01-{k}-sw" d="M92,40 Q100,54 96,60 Q90,64 87,58 Q86,50 92,40Z" fill="#8fd8ff" stroke="{O}" stroke-width="2" opacity="0"/>')

def badge(n):
    return (f'<g><rect x="42" y="114" width="36" height="24" rx="5" fill="#fff" stroke="{O}" stroke-width="2.5"/>'
            f'<text x="60" y="132" text-anchor="middle" font-family="Lilita One" font-size="18" fill="{O}">{n}</text></g>')

def human(k, skin, body, hb, hf, arms, legs, num, brow, glasses=False):
    return (f'<svg viewBox="0 0 120 220" width="120" height="220" overflow="visible"><ellipse cx="60" cy="210" rx="34" ry="7" fill="rgba(0,0,0,.35)"/>'
      f'<g id="s01-{k}-bd">{legs}{arms[0]}{body}{badge(num)}{arms[1]}<rect x="53" y="90" width="14" height="12" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
      f'<g id="s01-{k}-hd">{hb}<circle cx="24" cy="68" r="7" fill="{skin}" stroke="{O}" stroke-width="2.5"/><circle cx="96" cy="68" r="7" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
      f'<circle cx="60" cy="62" r="35" fill="{skin}" stroke="{O}" stroke-width="3"/><ellipse cx="40" cy="78" rx="7" ry="4" fill="#ff8aa0" opacity=".45"/><ellipse cx="80" cy="78" rx="7" ry="4" fill="#ff8aa0" opacity=".45"/>'
      f'{eyes(k, glasses=glasses)}{mouths(k)}{extras(k, brow)}{hf}</g></g></svg>')

def shelly():
    k='S'; sk='#ffd9b8'
    body=(f'<path d="M42,98 L78,98 L92,160 Q76,168 60,162 Q44,168 28,160 Z" fill="#ff6fae" stroke="{O}" stroke-width="3"/>'
          f'<path d="M30,152 Q45,160 60,154 Q75,160 90,152" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/><path d="M48,98 L60,112 L72,98" fill="#fff" stroke="{O}" stroke-width="2.5"/>')
    hb=f'<path d="M24,64 Q20,22 60,22 Q100,22 96,64 L98,96 Q90,104 84,92 L36,92 Q30,104 22,96Z" fill="#8a4f2a" stroke="{O}" stroke-width="3"/>'
    hf=(f'<path d="M27,56 Q34,30 60,30 Q86,30 93,56 Q80,44 70,48 Q62,38 52,48 Q40,42 27,56Z" fill="#9c5a30" stroke="{O}" stroke-width="2.5"/>'
        f'<g><path d="M30,30 Q60,-14 90,30 Q60,22 30,30Z" fill="#ff9cc8" stroke="{O}" stroke-width="3"/>'+''.join(f'<path d="M60,28 L{60+dx},{2+abs(dx)//3}" stroke="#e0508e" stroke-width="2"/>' for dx in (-22,-11,0,11,22))+f'<circle cx="60" cy="27" r="5" fill="#fff" stroke="{O}" stroke-width="2"/></g>')
    return human(k,sk,body,hb,hf,(arm(k,'L','#ff6fae',sk),arm(k,'R','#ff6fae',sk)),leg(k,'L','',"#e0508e",sk,top=158)+leg(k,'R','',"#e0508e",sk,top=158),'38','#6a3a1e')

def rocco():
    k='R'; sk='#c98e64'
    body=(f'<path d="M34,100 Q60,92 86,100 L90,162 L30,162Z" fill="#23232e" stroke="{O}" stroke-width="3"/>'
          f'<path d="M46,100 Q60,126 74,100" stroke="#ffcf3a" stroke-width="4" fill="none"/><circle cx="60" cy="116" r="5" fill="#ffcf3a" stroke="{O}" stroke-width="1.5"/>'
          f'<path d="M44,150 L76,150" stroke="#3a3a4a" stroke-width="5"/>')
    hb=''
    hf=(f'<path d="M24,58 Q22,24 58,20 Q92,18 96,52 Q90,36 74,34 Q84,22 64,24 Q44,24 40,38 Q30,40 24,58Z" fill="#141018" stroke="{O}" stroke-width="2.5"/>'
        +''.join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#5a3a28"/>' for x,y in [(44,88),(50,92),(56,94),(64,94),(70,92),(76,88),(48,84),(72,84),(60,96)]))
    return human(k,sk,body,hb,hf,(arm(k,'L','#23232e',sk),arm(k,'R','#23232e',sk)),leg(k,'L','#2c2c3a','#ffffff',top=156)+leg(k,'R','#2c2c3a','#ffffff',top=156),'18','#141018')

def kai():
    k='K'; sk='#e3a77c'
    body=(f'<rect x="38" y="96" width="44" height="52" rx="12" fill="#2f8cff" stroke="{O}" stroke-width="3"/><path d="M46,108 Q53,100 60,108 Q67,116 74,108" stroke="#fff" stroke-width="4" fill="none"/>'
          f'<rect x="39" y="140" width="42" height="22" rx="6" fill="#26324a" stroke="{O}" stroke-width="3"/>')
    hf=f'<path d="M25,58 L28,36 L36,44 L40,24 L50,38 L56,18 L64,36 L72,20 L78,38 L88,28 L88,46 L96,44 L94,60 Q78,42 60,44 Q40,42 25,58Z" fill="#1d1d2b" stroke="{O}" stroke-width="2.5"/>'
    return human(k,sk,body,'',hf,(arm(k,'L','#2f8cff',sk),arm(k,'R','#2f8cff',sk)),leg(k,'L','',"#ffffff",sk,top=156)+leg(k,'R','',"#ffffff",sk,top=156),'60','#1d1d2b')

SVG=dict(S=shelly(),R=rocco(),K=kai())

# Mini-Bewohner für die Menge (keine IDs)
def mini(skin, shirt, hair, n):
    return (f'<g><ellipse cx="0" cy="44" rx="16" ry="4" fill="rgba(0,0,0,.35)"/><rect x="-12" y="8" width="24" height="34" rx="8" fill="{shirt}" stroke="{O}" stroke-width="2"/>'
            f'<circle cx="0" cy="-2" r="13" fill="{skin}" stroke="{O}" stroke-width="2"/><path d="M-13,-4 Q-12,-17 0,-17 Q12,-17 13,-4 Q6,-10 0,-9 Q-6,-10 -13,-4Z" fill="{hair}" stroke="{O}" stroke-width="1.5"/>'
            f'<circle cx="-4.5" cy="-1" r="1.8" fill="{O}"/><circle cx="4.5" cy="-1" r="1.8" fill="{O}"/>'
            f'<rect x="-8" y="18" width="16" height="10" rx="2" fill="#fff"/><text x="0" y="26.5" text-anchor="middle" font-family="Lilita One" font-size="8" fill="{O}">{n}</text></g>')

JS = r'''
      const P = (k, s) => "#s01-" + k + "-" + s;
      const FACE = (k, m, t) => ["ms", "mf", "mo", "mg"].forEach(x => tl.set(P(k, x), { opacity: x === m ? 1 : 0 }, t));
      const BROW = (k, a, t, d) => { tl.to(P(k, "bl"), { rotation: a, y: a > 0 ? 3 : (a < 0 ? -3 : 0), svgOrigin: "46 45", duration: d || .15 }, t); tl.to(P(k, "br"), { rotation: -a, y: a > 0 ? 3 : (a < 0 ? -3 : 0), svgOrigin: "74 45", duration: d || .15 }, t); };
      const SWEAT = (k, t, t2) => { tl.fromTo(P(k, "sw"), { opacity: 0, y: -4 }, { opacity: 1, y: 0, duration: .2 }, t); tl.fromTo(P(k, "sw"), { y: 0 }, { y: 16, duration: .9, repeat: Math.max(0, Math.floor((t2 - t) / .9) - 1), ease: "power1.in", immediateRender: false }, t + .2); tl.to(P(k, "sw"), { opacity: 0, duration: .1 }, t2); };
      const BLINK = (k, t) => tl.fromTo(P(k, "ey"), { scaleY: 1 }, { scaleY: .1, svgOrigin: "60 66", duration: .06, yoyo: true, repeat: 1, immediateRender: false }, t);
      const LOOK = (k, dx, dy, t) => tl.to(P(k, "ey") + " .iri", { x: dx, y: dy || 0, duration: .18 }, t);
      const ARM = (k, s, r, t, d) => tl.to(P(k, "a" + s), { rotation: r, svgOrigin: s === "L" ? "36 102" : "84 102", duration: d || .22, ease: "back.out(1.8)" }, t);
      const NOD = (k, t, n) => tl.fromTo(P(k, "hd"), { rotation: 0 }, { rotation: 7, svgOrigin: "60 96", duration: .12, yoyo: true, repeat: (n || 2) * 2 - 1, immediateRender: false }, t);
      const SHAKEH = (k, t, n) => tl.fromTo(P(k, "hd"), { rotation: -7 }, { rotation: 7, svgOrigin: "60 96", duration: .1, yoyo: true, repeat: (n || 3) * 2 - 1, immediateRender: false }, t);
      const HOP = (k, t) => tl.fromTo(P(k, "bd"), { y: 0 }, { y: -16, duration: .12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t);
      ["S", "R", "K"].forEach((k, i) => { for (let t = .7 + i * .9; t < D.end; t += 2.6 + i * .4) BLINK(k, t); });
      ["S", "R", "K"].forEach((k, i) => tl.fromTo(P(k, "hd"), { rotation: -1.5 }, { rotation: 1.5, svgOrigin: "60 96", duration: 1.4 + i * .3, yoyo: true, repeat: Math.ceil(D.end / (1.4 + i * .3)), ease: "sine.inOut" }, 0));
      ["S", "R", "K"].forEach((k, i) => tl.fromTo(P(k, "bd"), { scaleY: 1 }, { scaleY: 1.012, svgOrigin: "60 210", duration: 1.1 + i * .2, yoyo: true, repeat: Math.ceil(D.end / (1.1 + i * .2)), ease: "sine.inOut" }, 0));
'''
