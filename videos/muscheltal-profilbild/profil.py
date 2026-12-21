"""Weihnachtliches Muschel-Tal-Profilbild (1080x1080, kreis-sicher). python3 profil.py && node render.cjs"""
import random
random.seed(7)
def stars():
    o=[]
    for _ in range(70):
        x,y=random.randint(0,1080),random.randint(0,520);r=random.choice([1.5,2,2.5,3.5])
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{random.uniform(.4,1):.2f}"/>')
    return ''.join(o)
def snow():
    o=[]
    for _ in range(55):
        x,y=random.randint(0,1080),random.randint(0,1080);r=random.uniform(3,9)
        o.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="#fff" opacity="{random.uniform(.35,.85):.2f}" filter="url(#bl)"/>')
    return ''.join(o)
def lights():
    # Lichterkette spiralförmig um den Palmenstamm
    o=[];cols=['#ff4d4d','#ffd34d','#4dff88','#4dc3ff','#ff7ae0']
    for i in range(14):
        t=i/13;y=820-t*360;x=300+30*t+ (18 if i%2 else -18)
        c=cols[i%5]
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="{c}" opacity=".35" filter="url(#gl)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{c}"/>')
    return ''.join(o)
def gift(x,y,w,h,c,rb):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>'
            f'<rect x="{x+w/2-9}" y="{y}" width="18" height="{h}" fill="{rb}"/>'
            f'<rect x="{x}" y="{y+h*0.35}" width="{w}" height="16" fill="{rb}"/>'
            f'<ellipse cx="{x+w/2-20}" cy="{y-8}" rx="22" ry="13" fill="{rb}" transform="rotate(-20 {x+w/2-20} {y-8})"/>'
            f'<ellipse cx="{x+w/2+20}" cy="{y-8}" rx="22" ry="13" fill="{rb}" transform="rotate(20 {x+w/2+20} {y-8})"/></g>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a4a"/><stop offset=".45" stop-color="#3a2a7a"/><stop offset=".72" stop-color="#c2507a"/><stop offset="1" stop-color="#ffb070"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2bb3c9"/><stop offset="1" stop-color="#0d5d86"/></linearGradient>
<radialGradient id="sand" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#ffe7b0"/><stop offset="1" stop-color="#e9b86a"/></radialGradient>
<radialGradient id="moon" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe6"/><stop offset=".6" stop-color="#ffe9a8"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>
<linearGradient id="shell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd7e4"/><stop offset=".55" stop-color="#ff9fbf"/><stop offset="1" stop-color="#f06a98"/></linearGradient>
<linearGradient id="trunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5a2b"/><stop offset="1" stop-color="#c58a4a"/></linearGradient>
<filter id="bl"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="gl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="sh" x="-.2" y="-.2" width="1.4" height="1.4"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#2a0b2a" flood-opacity=".45"/></filter>
</defs>
<rect width="1080" height="1080" fill="url(#sky)"/>
{stars()}
<circle cx="800" cy="250" r="150" fill="url(#moon)" opacity=".55"/><circle cx="800" cy="250" r="62" fill="#fff6d6"/>
<!-- Meer -->
<rect y="640" width="1080" height="440" fill="url(#sea)"/>
<path d="M0 660 Q 135 645 270 660 T 540 660 T 810 660 T 1080 660" stroke="#bff4ff" stroke-width="5" fill="none" opacity=".6"/>
<path d="M0 720 Q 135 705 270 720 T 540 720 T 810 720 T 1080 720" stroke="#bff4ff" stroke-width="4" fill="none" opacity=".35"/>
<!-- Insel -->
<ellipse cx="540" cy="900" rx="520" ry="170" fill="#f2c983" opacity=".5"/>
<ellipse cx="540" cy="890" rx="470" ry="140" fill="url(#sand)"/>
<!-- Palme -->
<path d="M300 860 C 290 740 300 620 340 470" stroke="url(#trunk)" stroke-width="44" fill="none" stroke-linecap="round"/>
<g fill="#1f9d55" stroke="#157a41" stroke-width="4">
<path d="M340 470 C 260 420 180 440 130 500 C 210 470 270 480 340 480Z"/>
<path d="M340 470 C 290 380 220 350 160 360 C 230 390 280 430 340 478Z"/>
<path d="M340 470 C 360 380 420 330 490 330 C 430 370 390 420 345 478Z"/>
<path d="M340 470 C 430 430 510 450 560 510 C 480 480 410 480 342 482Z"/>
<path d="M340 470 C 330 390 350 330 330 280 C 310 350 315 420 338 478Z"/>
</g>
<circle cx="325" cy="495" r="16" fill="#7a4a1e"/><circle cx="352" cy="500" r="16" fill="#6a3e17"/>
<!-- Stern auf der Palme -->
<g transform="translate(332 262)"><circle r="60" fill="#ffe27a" opacity=".5" filter="url(#gl)"/>
<path d="M0 -40 L11 -12 41 -12 17 6 26 36 0 18 -26 36 -17 6 -41 -12 -11 -12Z" fill="#ffd23f" stroke="#fff3b0" stroke-width="3"/></g>
{lights()}
<!-- Geschenke -->
{gift(705,835,110,90,'#e53950','#ffd23f')}
{gift(800,860,90,70,'#2f9e5a','#fff')}
{gift(230,880,85,62,'#3b7bff','#ffd23f')}
<!-- Muschel mit Mütze -->
<g filter="url(#sh)" transform="translate(560 640)">
<path d="M-193 60 Q-222 26 -204 -14 Q-215 -55 -179 -85 Q-169 -126 -122 -140 Q-93 -174 -43 -171 Q-0 -192 43 -171 Q93 -174 122 -140 Q169 -126 179 -85 Q215 -55 204 -14 Q222 26 193 60 C 200 120 120 175 0 175 C -120 175 -200 120 -193 60Z" fill="url(#shell)"/>
<g stroke="#e05a88" stroke-width="7" fill="none" stroke-linecap="round" opacity=".85">
<path d="M0 165 L0 -150"/><path d="M0 165 C -40 60 -70 -40 -75 -140"/><path d="M0 165 C 40 60 70 -40 75 -140"/>
<path d="M0 165 C -80 80 -130 -10 -145 -95"/><path d="M0 165 C 80 80 130 -10 145 -95"/>
<path d="M0 165 C -110 110 -170 50 -190 -20"/><path d="M0 165 C 110 110 170 50 190 -20"/></g>
<path d="M-70 175 Q 0 215 70 175 L 50 205 Q 0 230 -50 205Z" fill="#f06a98"/>
<ellipse cx="-70" cy="-80" rx="38" ry="22" fill="#fff" opacity=".45" transform="rotate(-30 -70 -80)"/>
<!-- Gesicht -->
<ellipse cx="-58" cy="20" rx="20" ry="26" fill="#3a1630"/><ellipse cx="58" cy="20" rx="20" ry="26" fill="#3a1630"/>
<circle cx="-50" cy="10" r="8" fill="#fff"/><circle cx="66" cy="10" r="8" fill="#fff"/>
<ellipse cx="-105" cy="65" rx="26" ry="15" fill="#ff5f8f" opacity=".6"/><ellipse cx="105" cy="65" rx="26" ry="15" fill="#ff5f8f" opacity=".6"/>
<path d="M-40 70 Q 0 115 40 70" stroke="#3a1630" stroke-width="9" fill="#a8234f" stroke-linecap="round"/>
<!-- Weihnachtsmütze -->
<path d="M-178 -125 C -160 -250 -40 -330 80 -318 C 175 -305 238 -235 250 -150 C 225 -200 185 -222 140 -228 C 170 -190 182 -150 180 -125Z" fill="#e3233f"/><path d="M-120 -170 C -80 -260 20 -300 110 -290" stroke="#ff6a7d" stroke-width="12" fill="none" opacity=".45" stroke-linecap="round"/><rect x="-190" y="-150" width="380" height="62" rx="31" fill="#fff"/>
<rect x="-190" y="-150" width="380" height="20" rx="10" fill="#f1f5ff"/>
<circle cx="252" cy="-140" r="42" fill="#fff"/><circle cx="240" cy="-152" r="14" fill="#f1f5ff"/>
</g>
{snow()}
<!-- Schriftzug -->
<g transform="translate(540 935)">
<rect x="-250" y="-52" width="500" height="96" rx="48" fill="#ffffff" filter="url(#sh)"/>
<text x="0" y="18" text-anchor="middle" font-family="'Baloo 2','Fredoka','Arial Rounded MT Bold',Arial,sans-serif" font-weight="800" font-size="60" fill="#e3233f" letter-spacing="1">MUSCHEL-TAL</text>
</g>
</svg>'''
open('profil.svg','w').write(svg)
open('profil.html','w').write(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:#000}}</style>{svg}')
a=svg.index("<!-- Schriftzug -->");b=svg.index("</g>",a)+4
open("profil_ohne_text.html","w").write(f"<!doctype html><meta charset=\"utf-8\"><style>html,body{{margin:0;background:#000}}</style>{svg[:a]+svg[b:]}")
