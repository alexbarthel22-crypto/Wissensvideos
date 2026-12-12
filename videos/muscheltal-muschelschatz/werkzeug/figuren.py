"""Gerigte Cartoon-Figuren (SVG) + Animations-Helfer für Shellys Rätsel."""
O='#2a1a2e'
def eyes(k,y=66,dx=13,cx=60,glasses=False):
    e=f'<g id="s01-{k}-ey">'
    for x in (cx-dx,cx+dx):
        e+=f'<ellipse cx="{x}" cy="{y}" rx="7.5" ry="9.5" fill="#fff" stroke="{O}" stroke-width="2.5"/><g class="iri"><circle cx="{x+1}" cy="{y+1}" r="5" fill="{O}"/><circle cx="{x+2.6}" cy="{y-1.8}" r="2" fill="#fff"/></g>'
    e+='</g>'
    if glasses: e+=f'<circle cx="{cx-dx}" cy="{y}" r="12" fill="none" stroke="#5a4a3a" stroke-width="3"/><circle cx="{cx+dx}" cy="{y}" r="12" fill="none" stroke="#5a4a3a" stroke-width="3"/><path d="M{cx-dx+12},{y} L{cx+dx-12},{y}" stroke="#5a4a3a" stroke-width="3"/>'
    return e
def mouths(k,y=86,cx=60):
    return (f'<path id="s01-{k}-ms" d="M{cx-10},{y} Q{cx},{y+10} {cx+10},{y}" stroke="{O}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path id="s01-{k}-mf" d="M{cx-9},{y+6} Q{cx},{y-3} {cx+9},{y+6}" stroke="{O}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0"/>'
            f'<g id="s01-{k}-mo" opacity="0"><path d="M{cx-11},{y-2} Q{cx},{y+20} {cx+11},{y-2}Z" fill="#7a1e32" stroke="{O}" stroke-width="2.5"/><ellipse cx="{cx}" cy="{y+9}" rx="5" ry="3" fill="#ff7a8a"/></g>')
def arm(k,side,sleeve,skin,extra=''):
    x=36 if side=='L' else 84; r=10 if side=='L' else -10
    return f'<g id="s01-{k}-a{side}"><g transform="rotate({r} {x} 102)"><rect x="{x-7}" y="98" width="14" height="50" rx="7" fill="{sleeve}" stroke="{O}" stroke-width="2.5"/><circle cx="{x}" cy="152" r="8" fill="{skin}" stroke="{O}" stroke-width="2.5"/>{extra}</g></g>'
def leg(k,side,pants,shoe,skin=None,top=146):
    x=50 if side=='L' else 70
    c=skin or pants
    return f'<g id="s01-{k}-l{side}"><rect x="{x-6}" y="{top}" width="12" height="{200-top}" rx="6" fill="{c}" stroke="{O}" stroke-width="2.5"/><path d="M{x-10},{206} Q{x-10},{196} {x},{196} Q{x+12},{196} {x+12},{206}Z" fill="{shoe}" stroke="{O}" stroke-width="2.5"/></g>'
def human(k,skin,body,hair_back,hair_front,arms,legs,extra_front=''):
    return (f'<svg viewBox="0 0 120 220" width="120" height="220" overflow="visible"><ellipse cx="60" cy="210" rx="34" ry="7" fill="rgba(0,0,0,.35)"/>'
      f'<g id="s01-{k}-bd">{legs}{arms[0]}{body}{arms[1]}<rect x="53" y="90" width="14" height="12" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
      f'<g id="s01-{k}-hd">{hair_back}<circle cx="24" cy="68" r="7" fill="{skin}" stroke="{O}" stroke-width="2.5"/><circle cx="96" cy="68" r="7" fill="{skin}" stroke="{O}" stroke-width="2.5"/>'
      f'<circle cx="60" cy="62" r="35" fill="{skin}" stroke="{O}" stroke-width="3"/><ellipse cx="40" cy="78" rx="7" ry="4" fill="#ff8aa0" opacity=".55"/><ellipse cx="80" cy="78" rx="7" ry="4" fill="#ff8aa0" opacity=".55"/>'
      f'{eyes(k, glasses=(k=="O"))}{mouths(k)}{hair_front}</g>{extra_front}</g></svg>')
def shelly():
    sk='#ffd9b8'
    body=(f'<path d="M42,98 L78,98 L92,160 Q76,168 60,162 Q44,168 28,160 Z" fill="#ff6fae" stroke="{O}" stroke-width="3"/>'
          f'<path d="M30,152 Q45,160 60,154 Q75,160 90,152" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/><path d="M48,98 L60,112 L72,98" fill="#fff" stroke="{O}" stroke-width="2.5"/><circle cx="60" cy="124" r="3" fill="#fff"/><circle cx="60" cy="138" r="3" fill="#fff"/>')
    hb=f'<path d="M24,64 Q20,22 60,22 Q100,22 96,64 L98,96 Q90,104 84,92 L36,92 Q30,104 22,96Z" fill="#8a4f2a" stroke="{O}" stroke-width="3"/>'
    hf=(f'<path d="M27,56 Q34,30 60,30 Q86,30 93,56 Q80,44 70,48 Q62,38 52,48 Q40,42 27,56Z" fill="#9c5a30" stroke="{O}" stroke-width="2.5"/>'
        f'<g><path d="M30,30 Q60,-14 90,30 Q60,22 30,30Z" fill="#ff9cc8" stroke="{O}" stroke-width="3"/>'+''.join(f'<path d="M60,28 L{60+dx},{2+abs(dx)//3}" stroke="#e0508e" stroke-width="2"/>' for dx in (-22,-11,0,11,22))+f'<circle cx="60" cy="27" r="5" fill="#fff" stroke="{O}" stroke-width="2"/></g>'
        f'<path d="M66,40 Q64,32 72,32" stroke="#fff" stroke-width="2" fill="none" opacity=".5"/>')
    return human('S',sk,body,hb,hf,(arm('S','L','#ff6fae',sk),arm('S','R','#ff6fae',sk)),leg('S','L','',"#e0508e",sk,top=158)+leg('S','R','',"#e0508e",sk,top=158))
def kai():
    sk='#e3a77c'
    body=(f'<rect x="38" y="96" width="44" height="52" rx="12" fill="#2f8cff" stroke="{O}" stroke-width="3"/><path d="M46,122 Q53,114 60,122 Q67,130 74,122" stroke="#fff" stroke-width="4" fill="none"/>'
          f'<rect x="39" y="140" width="42" height="22" rx="6" fill="#26324a" stroke="{O}" stroke-width="3"/>')
    hb=''
    hf=f'<path d="M25,58 L28,36 L36,44 L40,24 L50,38 L56,18 L64,36 L72,20 L78,38 L88,28 L88,46 L96,44 L94,60 Q78,42 60,44 Q40,42 25,58Z" fill="#1d1d2b" stroke="{O}" stroke-width="2.5"/>'
    shoe='#ffffff'
    return human('K',sk,body,hb,hf,(arm('K','L','#2f8cff',sk),arm('K','R','#2f8cff',sk)),leg('K','L','',shoe,sk,top=156)+leg('K','R','',shoe,sk,top=156))
def opa():
    sk='#f2c9a6'
    body=(f'<rect x="36" y="96" width="48" height="60" rx="14" fill="#3f9b5e" stroke="{O}" stroke-width="3"/><path d="M60,98 L60,154" stroke="{O}" stroke-width="2"/>'
          +''.join(f'<circle cx="64" cy="{y}" r="3" fill="#f5e6c8" stroke="{O}" stroke-width="1.5"/>' for y in (110,124,138))+f'<path d="M50,98 L60,112 L70,98" fill="#fff" stroke="{O}" stroke-width="2"/>')
    hb=f'<ellipse cx="28" cy="56" rx="10" ry="14" fill="#dfe3ea" stroke="{O}" stroke-width="2.5"/><ellipse cx="92" cy="56" rx="10" ry="14" fill="#dfe3ea" stroke="{O}" stroke-width="2.5"/>'
    hf=(f'<path d="M44,36 Q60,30 76,36" stroke="#fff" stroke-width="4" fill="none" opacity=".6"/><path d="M38,52 Q46,46 54,52" stroke="#e9edf2" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M66,52 Q74,46 82,52" stroke="#e9edf2" stroke-width="6" stroke-linecap="round" fill="none"/>'
        f'<path d="M44,82 Q52,74 60,80 Q68,74 76,82 Q68,88 60,84 Q52,88 44,82Z" fill="#f4f6fa" stroke="{O}" stroke-width="2"/>')
    cane=f'<path d="M84,150 L84,212" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><path d="M84,150 Q84,140 74,142" stroke="#8a5a2b" stroke-width="6" fill="none" stroke-linecap="round"/>'
    a=(arm('O','L','#3f9b5e',sk),f'<g id="s01-O-aR"><g transform="rotate(-6 84 102)"><rect x="77" y="98" width="14" height="50" rx="7" fill="#3f9b5e" stroke="{O}" stroke-width="2.5"/>{cane}<circle cx="84" cy="152" r="8" fill="{sk}" stroke="{O}" stroke-width="2.5"/></g></g>')
    return human('O',sk,body,hb,hf,a,leg('O','L','#5a4636','#2a1f18',top=150)+leg('O','R','#5a4636','#2a1f18',top=150))
def tilda():
    hexes=''.join(f'<path d="M{x},{y} l10,-6 l10,6 l0,12 l-10,6 l-10,-6Z" fill="#4fb46a" stroke="#256b3a" stroke-width="2"/>' for x,y in [(50,140),(70,128),(90,140),(60,158),(80,158),(40,160),(100,160),(70,148)])
    legs=''.join(f'<g id="s01-T-g{i}"><ellipse cx="{x}" cy="200" rx="13" ry="10" fill="#8fd07a" stroke="{O}" stroke-width="2.5"/></g>' for i,x in enumerate((40,62,98,120)))
    return (f'<svg viewBox="0 0 160 220" width="160" height="220" overflow="visible"><ellipse cx="80" cy="210" rx="62" ry="8" fill="rgba(0,0,0,.35)"/><g id="s01-T-bd">{legs}'
      f'<g id="s01-T-hd"><path d="M118,178 Q132,150 140,142" stroke="#8fd07a" stroke-width="20" stroke-linecap="round" fill="none"/><path d="M118,178 Q132,150 140,142" stroke="{O}" stroke-width="24" stroke-linecap="round" fill="none" opacity="0"/>'
      f'<ellipse cx="142" cy="132" rx="22" ry="19" fill="#8fd07a" stroke="{O}" stroke-width="3"/><ellipse cx="128" cy="140" rx="5" ry="3" fill="#ff8aa0" opacity=".6"/>'
      f'<g id="s01-T-ey"><ellipse cx="146" cy="126" rx="6" ry="8" fill="#fff" stroke="{O}" stroke-width="2.5"/><g class="iri"><circle cx="148" cy="127" r="4" fill="{O}"/><circle cx="149.5" cy="125" r="1.6" fill="#fff"/></g></g>'
      f'<path id="s01-T-ms" d="M140,142 Q148,148 156,140" stroke="{O}" stroke-width="2.5" fill="none" stroke-linecap="round"/><path id="s01-T-mf" d="M141,146 Q148,140 155,146" stroke="{O}" stroke-width="2.5" fill="none" opacity="0"/><g id="s01-T-mo" opacity="0"><ellipse cx="149" cy="144" rx="7" ry="6" fill="#7a1e32" stroke="{O}" stroke-width="2"/></g></g>'
      f'<path d="M20,196 Q22,112 80,108 Q138,112 140,196Z" fill="#3aa35a" stroke="{O}" stroke-width="3"/>{hexes}<path d="M18,194 L142,194" stroke="#e8c45a" stroke-width="10" stroke-linecap="round"/><path d="M18,194 L142,194" stroke="{O}" stroke-width="2" fill="none" opacity=".4"/>'
      f'<g transform="translate(70,104)"><circle r="8" fill="#ff6fae" stroke="{O}" stroke-width="2"/><circle cx="-10" r="6" fill="#ff9cc8"/><circle cx="10" r="6" fill="#ff9cc8"/><circle r="4" fill="#ffe14a"/></g></g></svg>')
SVG=dict(S=shelly(),K=kai(),O=opa(),T=tilda())
JS=r'''
      const HU = ["S", "K", "O"];
      const P = (k, s) => "#s01-" + k + "-" + s;
      const WALK = (k, t, d) => { const n = Math.max(1, Math.round(d / .16)); const o = { duration: .16, yoyo: true, repeat: n - 1, ease: "sine.inOut", immediateRender: false };
        if (k === "T") { [0, 1, 2, 3].forEach(i => tl.fromTo(P("T", "g" + i), { y: i % 2 ? -6 : 0 }, Object.assign({ y: i % 2 ? 0 : -6 }, o), t)); tl.fromTo(P("T", "hd"), { rotation: -4 }, Object.assign({ rotation: 4, svgOrigin: "118 178" }, o), t); tl.fromTo(P("T", "bd"), { y: 0 }, Object.assign({ y: -4 }, o), t); tl.set([P("T", "g0"), P("T", "g1"), P("T", "g2"), P("T", "g3"), P("T", "hd"), P("T", "bd")], { y: 0, rotation: 0 }, t + d + .01); return; }
        tl.fromTo(P(k, "lL"), { rotation: -22 }, Object.assign({ rotation: 22, svgOrigin: "50 148" }, o), t); tl.fromTo(P(k, "lR"), { rotation: 22 }, Object.assign({ rotation: -22, svgOrigin: "70 148" }, o), t);
        tl.fromTo(P(k, "aL"), { rotation: 24 }, Object.assign({ rotation: -24, svgOrigin: "36 102" }, o), t); if (k !== "O") tl.fromTo(P(k, "aR"), { rotation: -24 }, Object.assign({ rotation: 24, svgOrigin: "84 102" }, o), t);
        tl.fromTo(P(k, "bd"), { y: 0 }, Object.assign({ y: -6, duration: .08, repeat: n * 2 - 1 }, o), t);
        tl.set([P(k, "lL"), P(k, "lR"), P(k, "aL"), P(k, "aR"), P(k, "bd")], { rotation: 0, y: 0 }, t + d + .01); };
      const FACE = (k, m, t) => ["ms", "mf", "mo"].forEach(x => tl.set(P(k, x), { opacity: x === m ? 1 : 0 }, t));
      const BLINK = (k, t) => tl.fromTo(P(k, "ey"), { scaleY: 1 }, { scaleY: .1, svgOrigin: k === "T" ? "146 126" : "60 66", duration: .06, yoyo: true, repeat: 1, immediateRender: false }, t);
      ["S", "K", "O", "T"].forEach((k, i) => { for (let t = .9 + i * .8; t < D.end; t += 2.9 + (i % 3) * .5) BLINK(k, t); });
      HU.forEach((k, i) => tl.fromTo(P(k, "hd"), { rotation: -2 }, { rotation: 2, svgOrigin: "60 96", duration: 1.6 + i * .3, yoyo: true, repeat: Math.ceil(D.end / (1.6 + i * .3)), ease: "sine.inOut" }, 0));
      const LOOK = (dx, t) => tl.to(".iri", { x: dx, duration: .2 }, t);
      // Winken am Anfang
      tl.fromTo(P("S", "aR"), { rotation: 0 }, { rotation: -150, svgOrigin: "84 102", duration: .25, ease: "back.out(2)" }, .2);
      tl.fromTo(P("S", "aR"), { rotation: -150 }, { rotation: -120, svgOrigin: "84 102", duration: .15, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, .45);
      tl.to(P("S", "aR"), { rotation: 0, svgOrigin: "84 102", duration: .25 }, 1.7); FACE("S", "mo", .2); FACE("S", "ms", 1.8);
      // Tempi: jede Figur reagiert
      [["S", D.s1], ["K", D.k2], ["O", D.o5], ["T", D.t10]].forEach(([k, t]) => { FACE(k, "mo", t); FACE(k, "ms", t + .5); tl.fromTo(P(k, "bd"), { y: 0 }, { y: -18, duration: .14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t); });
      // Nachdenken
      HU.forEach((k, i) => { tl.to(P(k, "aR"), { rotation: k === "O" ? -40 : -150, svgOrigin: "84 102", duration: .3, ease: "back.out(2)" }, D.ps + i * .1); tl.fromTo(P(k, "aR"), { x: 0 }, { x: 3, duration: .1, yoyo: true, repeat: 15, immediateRender: false }, D.ps + .4); FACE(k, "mf", D.ps + i * .1); tl.to(P(k, "aR"), { rotation: 0, x: 0, svgOrigin: "84 102", duration: .2 }, D.L.L8[0] - .3); FACE(k, "ms", D.L.L8[0] - .3); });
      LOOK(-2, D.ps); LOOK(2, D.ps + 1.2); LOOK(0, D.L.L8[0] - .3);
      ["S", "K", "O", "T"].forEach((k, i) => tl.fromTo("#s01-q" + k, { opacity: 0, y: 20, scale: .5 }, { opacity: 1, y: 0, scale: 1, duration: .3, ease: "back.out(2.5)" }, D.ps + .2 + i * .15));
      ["S", "K", "O", "T"].forEach(k => tl.to("#s01-q" + k, { opacity: 0, duration: .2 }, D.L.L8[0] - .3));
      // Zu spät: traurig
      ["S", "K", "O", "T"].forEach(k => { FACE(k, "mf", D.zs); FACE(k, "ms", D.L.L9[0] - .1); });
      tl.to(".iri", { y: 3, duration: .2 }, D.zs); tl.to(".iri", { y: 0, duration: .2 }, D.L.L9[0] - .1);
      // Geschafft: Jubel
      HU.forEach(k => { tl.to(P(k, "aL"), { rotation: 160, svgOrigin: "36 102", duration: .25, ease: "back.out(2)" }, D.ge); if (k !== "O") tl.to(P(k, "aR"), { rotation: -160, svgOrigin: "84 102", duration: .25, ease: "back.out(2)" }, D.ge); else tl.to(P(k, "aR"), { rotation: -60, svgOrigin: "84 102", duration: .25 }, D.ge); FACE(k, "mo", D.ge); });
      FACE("T", "mo", D.ge);
      ["S", "K", "O", "T"].forEach((k, i) => tl.fromTo(P(k, "bd"), { scaleY: 1 }, { keyframes: [{ scaleY: .9, duration: .08 }, { scaleY: 1.06, duration: .12 }, { scaleY: 1, duration: .1 }], svgOrigin: "60 210", repeat: 3, immediateRender: false }, D.ge + i * .06));
'''
