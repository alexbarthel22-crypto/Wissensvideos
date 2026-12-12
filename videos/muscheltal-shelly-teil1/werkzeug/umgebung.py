"""Animierte SVG-Nachtszene (Himmel, Meer, Steg, Strand, Strandbar) für Shellys Rätsel."""
import math, random
random.seed(11)
W,H=1080,1920
def wave(y,amp,lam,w=2400):
    pts=[f"M0,{y}"]
    for x in range(0,w+1,20): pts.append(f"L{x},{y+amp*math.sin(2*math.pi*x/lam):.1f}")
    pts.append(f"L{w},{H} L0,{H} Z");return ' '.join(pts)
def streak(y,amp,lam,w=2400):
    return 'M0,%s '%y+' '.join(f"L{x},{y+amp*math.sin(2*math.pi*x/lam):.1f}" for x in range(0,w+1,20))
def palm(x,y,s,id):
    fr=''.join(f'<path d="M0,0 Q{60*math.cos(a):.0f},{60*math.sin(a)-40:.0f} {120*math.cos(a):.0f},{120*math.sin(a)+10:.0f} Q{50*math.cos(a):.0f},{50*math.sin(a)-10:.0f} 0,0Z" fill="{c}"/>' for a,c in [(-2.9,'#1f6b3a'),(-2.3,'#2a8a4a'),(-1.7,'#237a40'),(-1.2,'#2e9450'),(-.6,'#237a40'),(-.1,'#1f6b3a'),(-1.5,'#35a85c')])
    return f'<g transform="translate({x},{y}) scale({s})"><g id="{id}"><path d="M0,0 Q-18,-120 14,-260" stroke="#6b4a2a" stroke-width="22" fill="none" stroke-linecap="round"/>'+''.join(f'<path d="M{-6+i*0.3},{-i*26} l22,4" stroke="#4e341c" stroke-width="4"/>' for i in range(1,10))+f'<g transform="translate(14,-262)">{fr}<circle cx="-6" cy="8" r="9" fill="#5a3a1a"/><circle cx="8" cy="10" r="9" fill="#4a2f15"/></g></g></g>'
def build():
    o=[f'<svg class="env" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="position:absolute;left:0;top:0">',
    '<defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040820"/><stop offset=".55" stop-color="#141f5c"/><stop offset=".85" stop-color="#3a3f8f"/><stop offset="1" stop-color="#7a5a9a"/></linearGradient>',
    '<linearGradient id="gsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d3f8a"/><stop offset=".4" stop-color="#0f2a63"/><stop offset="1" stop-color="#040f2c"/></linearGradient>',
    '<radialGradient id="ghalo"><stop offset="0" stop-color="#fff6d0" stop-opacity=".55"/><stop offset=".4" stop-color="#cfd8ff" stop-opacity=".18"/><stop offset="1" stop-color="#cfd8ff" stop-opacity="0"/></radialGradient>',
    '<radialGradient id="gwarm"><stop offset="0" stop-color="#ffb35c" stop-opacity=".55"/><stop offset=".5" stop-color="#ff7a5c" stop-opacity=".15"/><stop offset="1" stop-color="#ff7a5c" stop-opacity="0"/></radialGradient>',
    '<radialGradient id="gfire"><stop offset="0" stop-color="#ffd36b" stop-opacity=".6"/><stop offset="1" stop-color="#ff8a3c" stop-opacity="0"/></radialGradient>',
    '<linearGradient id="gsand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b77a"/><stop offset="1" stop-color="#a7834f"/></linearGradient>',
    '<linearGradient id="gstar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>',
    '<linearGradient id="groof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0b65a"/><stop offset="1" stop-color="#a87a2e"/></linearGradient></defs>',
    f'<rect width="{W}" height="1110" fill="url(#gsky)"/>']
    for g in range(3):
        o.append(f'<g id="s01-sg{g}">'+''.join(f'<circle cx="{random.randint(5,1075)}" cy="{random.randint(60,1000)}" r="{random.choice([1.5,2,2.5,3.5])}" fill="#fff"/>' for _ in range(45))+'</g>')
    o.append('<g id="s01-ssr" opacity="0"><line x1="0" y1="0" x2="180" y2="60" stroke="url(#gstar)" stroke-width="4" stroke-linecap="round"/></g>')
    # Mond
    o.append('<circle cx="860" cy="640" r="230" fill="url(#ghalo)" id="s01-mh"/><circle cx="860" cy="640" r="66" fill="#fff4cc"/><circle cx="838" cy="622" r="12" fill="#ece0b0"/><circle cx="880" cy="664" r="16" fill="#ece0b0"/><circle cx="884" cy="616" r="7" fill="#ece0b0"/>')
    # Wolken
    for i,(x,y,s) in enumerate([(120,380,1),(640,250,.8),(380,880,1.2)]):
        o.append(f'<g id="s01-cl{i}" opacity=".22" transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="26" fill="#c8d2ff"/><ellipse cx="-40" cy="-16" rx="60" ry="30" fill="#c8d2ff"/><ellipse cx="40" cy="-20" rx="70" ry="34" fill="#c8d2ff"/></g>')
    # Ferne Insel + Segelboot
    o.append('<path d="M120,1100 Q220,1050 330,1072 Q420,1040 520,1100 Z" fill="#101a44"/><circle cx="260" cy="1078" r="3" fill="#ffd36b"/><circle cx="300" cy="1080" r="2.5" fill="#ffd36b"/><circle cx="410" cy="1084" r="3" fill="#ffd36b"/>')
    o.append('<g id="s01-boat" transform="translate(560,1086)"><path d="M0,0 L60,0 L52,12 L8,12Z" fill="#0c1438"/><path d="M28,-2 L28,-58 L56,-4Z" fill="#1a2458"/><path d="M26,-2 L26,-46 L6,-4Z" fill="#141d4c"/></g>')
    # Meer
    o.append(f'<rect y="1100" width="{W}" height="820" fill="url(#gsea)"/>')
    o.append('<g id="s01-mr">'+''.join(f'<ellipse cx="{860+random.randint(-14,14)}" cy="{1120+i*34}" rx="{max(8,70-i*2.4):.0f}" ry="4" fill="#fff4cc" opacity="{max(.12,.75-i*.035):.2f}"/>' for i in range(22))+'</g>')
    for i,(y,a,l,c,op) in enumerate([(1180,8,240,'#24509e',.45),(1330,10,300,'#1b4590',.45),(1500,12,360,'#123778',.5),(1700,14,420,'#0a2860',.55)]):
        o.append(f'<path id="s01-wv{i}" d="{wave(y,a,l)}" fill="{c}" opacity="{op}"/>')
        o.append(f'<path id="s01-ws{i}" d="{streak(y,a,l)}" stroke="#9fc3ff" stroke-width="3" fill="none" opacity=".35" stroke-dasharray="40 80"/>')
    o.append('<g id="s01-gli">'+''.join(f'<circle cx="{random.randint(20,1060)}" cy="{random.randint(1140,1880)}" r="3" fill="#dfeaff"/>' for _ in range(26))+'</g>')
    # Fisch
    o.append('<g id="s01-fish" opacity="0"><path d="M0,0 Q20,-14 40,0 Q20,14 0,0Z M40,0 L54,-10 L54,10Z" fill="#ff9a5c"/><circle cx="10" cy="-2" r="2.5" fill="#1d1d1d"/></g><g id="s01-spl" opacity="0">'+''.join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="#cfe2ff"/>' for dx,dy in [(-14,-10),(0,-18),(14,-10),(-24,0),(24,0)])+'</g>')
    # Strand links
    o.append('<path d="M-20,1134 L380,1134 Q450,1136 500,1176 Q470,1210 -20,1220Z" fill="url(#gsand)"/><path id="s01-foam" d="M-20,1218 Q240,1206 500,1176" stroke="#e8f2ff" stroke-width="6" fill="none" opacity=".7"/>')
    o.append('<ellipse cx="60" cy="1160" rx="30" ry="12" fill="#7d6a55"/><ellipse cx="95" cy="1166" rx="18" ry="8" fill="#6a5845"/><path d="M180,1150 q6,-8 12,0 q6,-8 12,0" stroke="#e86a9a" stroke-width="4" fill="none"/>')
    o.append(palm(70,1140,1.0,'s01-p0')+palm(400,1150,.75,'s01-p1'))
    for i,x in enumerate((300,40)):
        o.append(f'<circle cx="{x}" cy="1030" r="90" fill="url(#gfire)" id="s01-fg{i}"/><rect x="{x-4}" y="1040" width="8" height="96" fill="#5a3a1a"/><rect x="{x-9}" y="1032" width="18" height="16" rx="3" fill="#3a2410"/><g id="s01-fx{i}"><path d="M{x},{998} Q{x+14},{1018} {x},{1034} Q{x-14},{1018} {x},{998}Z" fill="#ffb02e"/><path d="M{x},{1010} Q{x+7},{1022} {x},{1032} Q{x-7},{1022} {x},{1010}Z" fill="#fff0a0"/></g>')
    # Steg
    o.append('<rect x="400" y="1154" width="260" height="14" fill="#4a2f18"/>')
    o.append(''.join(f'<rect x="{x}" y="1128" width="31" height="26" fill="{"#a8794a" if i%2 else "#9a6c40"}" stroke="#6a4626" stroke-width="2"/><line x1="{x+4}" y1="1136" x2="{x+26}" y2="1136" stroke="#c49461" stroke-width="2" opacity=".6"/>' for i,x in enumerate(range(400,660,32))))
    for i,x in enumerate((420,500,580,640)):
        o.append(f'<rect x="{x-7}" y="1166" width="14" height="110" fill="#4f331b"/><ellipse id="s01-rp{i}" cx="{x}" cy="1240" rx="22" ry="6" fill="none" stroke="#9fc3ff" stroke-width="3" opacity=".6"/>')
    o.append(''.join(f'<rect x="{x-4}" y="1078" width="8" height="52" fill="#6a4626"/>' for x in (404,484,564,656))+'<path d="M404,1086 Q444,1100 484,1086 Q524,1100 564,1086 Q610,1100 656,1086" stroke="#d8c08a" stroke-width="4" fill="none"/>')
    # Strandbar-Deck rechts
    o.append('<rect x="640" y="1134" width="460" height="20" fill="#8a5a32"/><rect x="640" y="1128" width="460" height="8" fill="#b07a46"/>'+''.join(f'<rect x="{x}" y="1154" width="14" height="120" fill="#4f331b"/>' for x in (660,760,860,960,1060)))
    o.append('<circle cx="810" cy="1000" r="260" fill="url(#gwarm)" id="s01-bg"/>')
    R=random.Random(11)
    straw=''.join(f'<path d="M{x:.0f},{y:.0f} l{R.uniform(-3,3):.1f},{R.uniform(10,22):.1f}" stroke="{R.choice(["#f2d58c","#d9ad55","#b8873a","#e8c470","#9c6e2c"])}" stroke-width="{R.choice([1.5,2,2.5])}" opacity="{R.uniform(.5,.95):.2f}"/>' for x,y in [(lambda yy:(R.uniform(935-(yy-800)*1.05+8,935+(yy-800)*1.05-8),yy))(R.uniform(812,945)) for _ in range(520)])
    rows=''.join(f'<path d="M{935-(y-800)*1.05:.0f},{y} '+' '.join(f'L{935-(y-800)*1.05+i*(2*(y-800)*1.05)/n:.0f},{y+(9 if i%2 else 0)+R.randint(0,5)}' for i in range(1,n+1))+f' L{935+(y-800)*1.05:.0f},{y-14} L935,{y-60}Z" fill="{c}" opacity=".9"/>' for y,c,n in [(860,"#d9ad55",14),(900,"#c99a45",20),(935,"#b8873a",26),(962,"#a87a2e",30)])
    fringe=''.join(f'<path d="M{770+i*9.5:.1f},958 l{R.uniform(-2,2):.1f},{R.uniform(14,30):.1f}" stroke="{R.choice(["#c99a45","#a87a2e","#8a6224","#d9ad55"])}" stroke-width="3" stroke-linecap="round"/>' for i in range(35))
    planks=''.join(f'<rect x="{x}" y="944" width="17" height="190" fill="url(#gwood{i%3})"/><line x1="{x+17}" y1="944" x2="{x+17}" y2="1134" stroke="#3e2310" stroke-width="1.5" opacity=".7"/>'+''.join(f'<path d="M{x+R.uniform(3,14):.0f},{R.uniform(950,1120):.0f} q{R.uniform(-2,2):.1f},{R.uniform(8,16):.0f} 0,{R.uniform(18,30):.0f}" stroke="#4a2a12" stroke-width="1" fill="none" opacity=".45"/>' for _ in range(3)) for i,x in enumerate(range(812,1062,17)))
    o.append('<defs>'+''.join(f'<linearGradient id="gwood{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{a}"/></linearGradient>' for k,(a,b) in enumerate([("#7a4a24","#946036"),("#6e4220","#8a5830"),("#84522a","#a06a3c")]))+
      '<linearGradient id="gao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
      '<linearGradient id="gglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b3a7a"/><stop offset="1" stop-color="#0e1430"/></linearGradient>'
      '<linearGradient id="gthatch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0d080"/><stop offset=".6" stop-color="#c99a45"/><stop offset="1" stop-color="#8a6224"/></linearGradient>'
      '<radialGradient id="glamp"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".9"/><stop offset="1" stop-color="#ffb35c" stop-opacity="0"/></radialGradient></defs>')
    o.append('<g id="s01-hut" transform="translate(-120,0)">'
      '<rect x="800" y="1130" width="274" height="10" fill="#000" opacity=".35"/>'
      +planks+
      '<rect x="812" y="944" width="250" height="46" fill="url(#gao)"/>'
      '<rect x="812" y="1120" width="250" height="14" fill="#3e2310" opacity=".5"/>'
      # Tür (höher, mit Rahmen)
      '<rect x="885" y="992" width="94" height="146" fill="#3e2310"/>'
      '<rect x="893" y="1000" width="78" height="134" fill="#120a1c"/>'
      '<rect id="s01-dlt" x="893" y="1000" width="78" height="134" fill="#ffcf6b" opacity="0"/>'
      '<g id="s01-sil" opacity="0"><path d="M932,1134 L910,1134 Q906,1088 918,1074 Q911,1062 914,1050 Q920,1036 932,1036 Q944,1036 950,1050 Q953,1062 946,1074 Q958,1088 954,1134Z" fill="#05030c"/><circle id="s01-se0" cx="925" cy="1054" r="3" fill="#ffe14a"/><circle id="s01-se1" cx="939" cy="1054" r="3" fill="#ffe14a"/></g>'
      '<g id="s01-door">'+''.join(f'<rect x="{893+i*19.5:.1f}" y="1000" width="19.5" height="134" fill="{["#6a3f20","#5e371b","#734625","#64391d"][i]}" stroke="#3a2210" stroke-width="1.5"/>' for i in range(4))+
      '<rect x="893" y="1018" width="78" height="9" fill="#3a2210"/><rect x="893" y="1104" width="78" height="9" fill="#3a2210"/><path d="M897,1110 L967,1027" stroke="#3a2210" stroke-width="7"/><circle cx="961" cy="1070" r="4.5" fill="#ffd23f" stroke="#8a6224" stroke-width="1.5"/></g>'
      # Fenster mit Vorhängen
      +''.join(f'<rect x="{x-5}" y="985" width="66" height="66" fill="#3e2310"/><rect x="{x}" y="990" width="56" height="56" fill="url(#gglass)"/><path d="M{x+6},996 l14,0 l-14,14Z" fill="#fff" opacity=".18"/>'
        +(f'<rect id="s01-win" x="{x}" y="990" width="56" height="56" fill="#ffcf6b" opacity="0"/>' if win else '')+
        f'<path d="M{x},990 q10,26 2,56 l-2,0Z M{x+56},990 q-10,26 -2,56 l2,0Z" fill="#e86a9a" opacity=".85"/><line x1="{x+28}" y1="990" x2="{x+28}" y2="1046" stroke="#3e2310" stroke-width="4"/><line x1="{x}" y1="1018" x2="{x+56}" y2="1018" stroke="#3e2310" stroke-width="4"/><rect x="{x-9}" y="1050" width="74" height="8" rx="2" fill="#5a3418"/>' for x,win in ((826,False),(996,True)))+
      # Laterne + Pflanze + Matte
      '<circle id="s01-lmg" cx="874" cy="1030" r="40" fill="url(#glamp)" opacity=".5"/><path d="M874,1006 l0,8" stroke="#2a1a0a" stroke-width="2"/><rect x="866" y="1014" width="16" height="24" rx="4" fill="#ffd76a" stroke="#2a1a0a" stroke-width="2.5"/><rect x="864" y="1010" width="20" height="5" rx="2" fill="#2a1a0a"/>'
      '<path d="M1030,1134 l-6,-26 l36,0 l-6,26Z" fill="#c0603a"/><path d="M1042,1108 q-18,-30 -6,-44 M1042,1108 q4,-40 18,-46 M1042,1108 q20,-20 26,-34" stroke="#2f8a4a" stroke-width="5" fill="none" stroke-linecap="round"/>'
      '<rect x="896" y="1130" width="72" height="6" rx="3" fill="#c94a6a"/>'
      # Dach
      '<path d="M766,960 L935,796 L1104,960Z" fill="url(#gthatch)"/>'+rows+straw+fringe+
      '<path d="M766,960 L1104,960" stroke="#6e4a1a" stroke-width="3" opacity=".6"/><path d="M935,796 L766,960 M935,796 L1104,960" stroke="#8a6224" stroke-width="5" stroke-linecap="round"/>'
      '<circle cx="935" cy="800" r="10" fill="#ff9cc8" stroke="#a0406a" stroke-width="2.5"/><path d="M929,796 q6,-10 12,0" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/>'
      # Schild an Seilen
      '<path d="M868,858 L870,874 M1000,858 L998,874" stroke="#d8c08a" stroke-width="3"/>'
      '<rect x="846" y="872" width="178" height="44" rx="10" fill="#3e2310"/><rect x="850" y="875" width="170" height="38" rx="8" fill="#f4ead2"/>'
      '<text x="935" y="902" text-anchor="middle" font-family="Lilita One" font-size="24" fill="#3a1a5e" textLength="150" lengthAdjust="spacingAndGlyphs">@nachtwind</text>'
      '<rect x="912" y="920" width="46" height="20" rx="5" fill="#5a2b10"/><text x="935" y="936" text-anchor="middle" font-family="Lilita One" font-size="16" fill="#ffe14a">938</text>'
      '</g>')
    o.append('<g id="s01-ff">'+''.join(f'<circle id="s01-f{i}" cx="{random.randint(30,420)}" cy="{random.randint(950,1110)}" r="4" fill="#fff59a"/>' for i in range(8))+'</g>')
    o.append('</svg>')
    return ''.join(o)
JS=r'''
      const RP = (s, v, d, n) => tl.fromTo(s, v[0], Object.assign({ duration: d, repeat: n, ease: "none", immediateRender: false }, v[1]), 0);
      const NR = d => Math.ceil((D.end + 1) / d);
      [0, 1, 2].forEach(g => tl.fromTo("#s01-sg" + g, { opacity: .35 + g * .2 }, { opacity: 1 - g * .2, duration: .8 + g * .35, yoyo: true, repeat: NR(.8 + g * .35), ease: "sine.inOut" }, 0));
      [[0, 1.0], [1, -1.3], [2, .7], [3, -.9]].forEach(([i, sp]) => { const L = [240, 300, 360, 420][i]; tl.fromTo("#s01-wv" + i, { x: 0 }, { x: -L, duration: L / 60 / Math.abs(sp), repeat: NR(L / 60 / Math.abs(sp)), ease: "none" }, 0); tl.fromTo("#s01-ws" + i, { x: 0 }, { x: -L, duration: L / 80 / Math.abs(sp), repeat: NR(L / 80 / Math.abs(sp)), ease: "none" }, 0); });
      tl.fromTo("#s01-mr", { scaleX: 1, opacity: .8 }, { scaleX: 1.25, opacity: 1, svgOrigin: "860 1400", duration: .6, yoyo: true, repeat: NR(.6), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-gli", { opacity: .2 }, { opacity: .9, duration: .5, yoyo: true, repeat: NR(.5), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-mh", { opacity: .8 }, { opacity: 1, duration: 2, yoyo: true, repeat: NR(2), ease: "sine.inOut" }, 0);
      [0, 1, 2].forEach(i => tl.fromTo("#s01-cl" + i, { x: 0 }, { x: 60 + i * 30, duration: D.end + 1, ease: "none" }, 0));
      tl.fromTo("#s01-boat", { x: 0, y: 0 }, { x: 120, duration: D.end + 1, ease: "none" }, 0);
      tl.fromTo("#s01-boat", { rotation: -2 }, { rotation: 2, svgOrigin: "590 1098", duration: 1.4, yoyo: true, repeat: NR(1.4), ease: "sine.inOut", immediateRender: false }, 0);
      [0, 1].forEach(i => tl.fromTo("#s01-p" + i, { rotation: -2.5 }, { rotation: 2.5, svgOrigin: "0 0", duration: 1.8 + i * .4, yoyo: true, repeat: NR(1.8 + i * .4), ease: "sine.inOut" }, 0));
      [0, 1].forEach(i => { tl.fromTo("#s01-fx" + i, { scaleY: .85 }, { scaleY: 1.15, svgOrigin: (i ? "40 1034" : "300 1034"), duration: .12 + i * .03, yoyo: true, repeat: NR(.12 + i * .03), ease: "sine.inOut" }, 0); tl.fromTo("#s01-fg" + i, { opacity: .7 }, { opacity: 1, duration: .2, yoyo: true, repeat: NR(.2), ease: "none" }, 0); });
      [0, 1, 2, 3].forEach(i => tl.fromTo("#s01-rp" + i, { scale: .6, opacity: .7 }, { scale: 1.6, opacity: 0, svgOrigin: [420, 500, 580, 640][i] + " 1240", duration: 1.4, repeat: NR(1.4), ease: "power1.out", delay: i * .3 }, 0));
      tl.fromTo("#s01-foam", { opacity: .3 }, { opacity: .9, duration: 1.3, yoyo: true, repeat: NR(1.3), ease: "sine.inOut" }, 0);
      tl.fromTo("#s01-lb0", { opacity: 1 }, { opacity: .25, duration: .4, yoyo: true, repeat: NR(.4), ease: "steps(1)" }, 0);
      tl.fromTo("#s01-lb1", { opacity: .25 }, { opacity: 1, duration: .4, yoyo: true, repeat: NR(.4), ease: "steps(1)" }, 0);
      tl.set("#s01-bg", { opacity: .15 }, 0);
      for (let i = 0; i < 8; i++) tl.fromTo("#s01-f" + i, { x: 0, y: 0, opacity: .3 }, { x: (i % 2 ? 30 : -30), y: (i % 3 ? -24 : 20), opacity: 1, duration: 1.2 + (i % 4) * .3, yoyo: true, repeat: NR(1.2 + (i % 4) * .3), ease: "sine.inOut" }, 0);
      [8.5, 46.8].forEach(t => { tl.fromTo("#s01-ssr", { x: 80, y: 120, opacity: 0 }, { x: 560, y: 280, duration: .7, ease: "power1.in", keyframes: { opacity: [0, 1, 1, 0] } }, t); });
      const FJ = t => { tl.set("#s01-fish", { opacity: 1 }, t); tl.fromTo("#s01-fish", { x: 180, y: 1450, rotation: -50 }, { keyframes: { x: [180, 250, 320], y: [1450, 1330, 1450], rotation: [-50, 0, 50] }, duration: .9, ease: "none" }, t); tl.set("#s01-fish", { opacity: 0 }, t + .9);
        tl.fromTo("#s01-spl", { x: 320, y: 1450, opacity: 1, scale: .4 }, { scale: 1.4, opacity: 0, duration: .45 }, t + .85); tl.fromTo("#s01-spl", { x: 180, y: 1450, opacity: 1, scale: .4 }, { scale: 1.2, opacity: 0, duration: .4, immediateRender: false }, t); };
      FJ(19.2); FJ(53.3);
'''
