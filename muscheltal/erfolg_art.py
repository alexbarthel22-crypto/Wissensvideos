"""Eigene Artworks für Erfolge (statt Emojis). Flache SVGs, 64×64, ohne Filter – billig zu rendern."""
K='#2a1b12'
def S(body):
    return ('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg"><g stroke="%s" stroke-width="2.5" '
            'stroke-linejoin="round" stroke-linecap="round">%s</g></svg>') % (K, body)
def T(x,y,t,s=14,f='#fff'):
    return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="900" font-size="{s}" text-anchor="middle" fill="{f}" stroke="none">{t}</text>'
WAVE='<path d="M4 52q7-5 14 0t14 0 14 0 14 0v8H4z" fill="#4fb3e8"/>'
FISH=lambda x,y,c='#ff9a3c',s=1:f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0q10-10 20 0q-10 10-20 0z" fill="{c}"/><path d="M8 0l8-6v12z" fill="{c}"/><circle cx="-6" cy="-1.5" r="1.3" fill="{K}" stroke="none"/></g>'
HEART=lambda x,y,s,c='#ff5c8a':f'<path transform="translate({x} {y}) scale({s})" d="M0 6C-9-1-9-9-4-10c2-.5 3.5.5 4 2 .5-1.5 2-2.5 4-2 5 1 5 9-4 16z" fill="{c}" stroke-width="{2.4/s:.2f}"/>'
CAL=lambda top,txt,col='#ff5c5c':f'<rect x="10" y="12" width="44" height="42" rx="6" fill="#fff"/><path d="M10 26V18a6 6 0 0 1 6-6h32a6 6 0 0 1 6 6v8z" fill="{col}"/><path d="M22 8v8M42 8v8"/>'+T(32,48,txt,17,K)+top
A={
'LEBKUCHEN':S('<circle cx="32" cy="16" r="9" fill="#c9773a"/><path d="M24 26h16l12 6-3 6-9-4v8l6 14-6 3-6-11-6 11-6-3 6-14v-8l-9 4-3-6z" fill="#c9773a"/><path d="M28 15h0M36 15h0M29 20q3 2 6 0" stroke="#fff"/><circle cx="32" cy="32" r="1.6" fill="#fff" stroke="none"/><circle cx="32" cy="38" r="1.6" fill="#fff" stroke="none"/>'),
'SEEBAER':S(WAVE+'<path d="M8 40h48l-6 10H14z" fill="#fff"/><rect x="16" y="28" width="28" height="12" fill="#ff5c5c"/><rect x="22" y="18" width="10" height="10" fill="#ffd23f"/><path d="M20 34h0M28 34h0M36 34h0" stroke-width="3.5"/>'),
'HUEPFER':S(WAVE+'<path d="M2 52q8-10 18 0zM40 52q10-12 22 0z" fill="#f3d58a"/><path d="M12 46V30M50 46V30" /><path d="M12 30q-8-2-9 4M12 30q8-3 10 3M50 30q-8-2-9 4M50 30q8-3 10 3" fill="none" stroke="#2f9a4a" stroke-width="3"/><path d="M16 24q16-22 30 0" fill="none" stroke-dasharray="3 5"/>'),
'REGENGANG':S('<path d="M8 32a24 22 0 0 1 48 0q-4-4-8 0-4-4-8 0-4-4-8 0-4-4-8 0-4-4-8 0-4-4-8 0z" fill="#4a7bd5"/><path d="M32 32v18q0 6-6 6" fill="none"/><path d="M12 8v4M24 4v4M44 6v4M54 12v4" stroke="#4fb3e8" stroke-width="3"/>'),
'DEJAVU':S(FISH(24,22,'#7aa7ff')+FISH(40,42,'#7aa7ff')+'<path d="M50 14a20 20 0 0 1 4 18M14 50a20 20 0 0 1-4-18" fill="none"/><path d="M50 8l1 7-7 0M14 56l-1-7 7 0" fill="none"/>'),
'SCHNAPS':S('<rect x="6" y="14" width="52" height="36" rx="8" fill="#ffd23f"/>'+T(32,41,'111',22,K)),
'BRUCH':S('<path d="M32 4l5 14 14-6-6 14 14 5-14 5 6 14-14-6-5 14-5-14-14 6 6-14-14-5 14-5-6-14 14 6z" fill="#ff7a2f"/><circle cx="32" cy="32" r="10" fill="#fff"/><circle cx="32" cy="32" r="4" fill="#555"/>'),
'FAULPELZ':S('<path d="M6 34q26 20 52 0" fill="#ffb35c"/><path d="M6 34L4 20M58 34l2-14" /><circle cx="26" cy="32" r="7" fill="#b08a62"/>'+T(44,20,'Z',14,K)+T(53,10,'z',10,K)),
'PIZZA':S('<path d="M8 12q24-8 48 0L32 58z" fill="#ffd27a"/><path d="M8 12q24-8 48 0l-3 6q-21-7-42 0z" fill="#c9773a"/><circle cx="28" cy="24" r="4" fill="#e8433c"/><circle cx="38" cy="30" r="4" fill="#e8433c"/><circle cx="31" cy="40" r="3.5" fill="#e8433c"/>'),
'PENDLER':S('<rect x="6" y="16" width="52" height="32" rx="5" fill="#fff"/><path d="M42 16v32" stroke-dasharray="3 4"/><path d="M12 36h24l-4 6H16z" fill="#4a7bd5"/><rect x="18" y="28" width="10" height="8" fill="#ff5c5c"/>'+T(50,37,'5×',11,K)),
'GROSSHERZ':S(HEART(32,30,2.6)+'<path d="M38 40l14 14M46 38l8-8 6 6-8 8z" fill="#9aa4ad"/>'),
'TYPWECHSEL':S('<circle cx="16" cy="48" r="8" fill="#ff8fb8"/><circle cx="34" cy="52" r="8" fill="#ff8fb8"/><path d="M20 42L48 8M30 46L52 14" fill="none" stroke-width="4"/><path d="M24 40l6 4" />'),
'DUELLSERIE':S('<path d="M32 4q16 14 14 32a14 14 0 0 1-28 0q0-10 8-16 0 8 6 10 0-14 0-26z" fill="#ff7a2f"/>'+T(32,50,'3',18,'#fff')),
'RACHE':S('<path d="M14 18l-4-12 12 6M50 18l4-12-12 6" fill="#9b4dca"/><circle cx="32" cy="36" r="22" fill="#9b4dca"/><path d="M20 30l8 4M44 30l-8 4" /><path d="M20 42q12 10 24 0" fill="#fff"/>'),
'TAG365':S(CAL('<path d="M22 2l4 6 6-6 6 6 4-6v10H22z" fill="#ffd23f"/>','365')),
'COZY':S('<path d="M12 28h34v14a14 14 0 0 1-14 14h-6a14 14 0 0 1-14-14z" fill="#c9773a"/><path d="M46 32h4a6 6 0 0 1 0 12h-4" fill="none"/><path d="M22 22q-3-4 0-8M30 22q-3-4 0-8M38 22q-3-4 0-8" fill="none" stroke="#aaa"/><path d="M40 10a6 6 0 0 1 12-2 5 5 0 0 1 2 10H40a4 4 0 0 1 0-8z" fill="#cfd8e3"/><path d="M44 22v3M50 22v3" stroke="#4fb3e8"/>'),
'FREUNDE7':S(HEART(24,26,2,'#ff8fb8')+HEART(40,32,2,'#ff5c8a')+T(32,60,'7',12,K)),
'RIESENFANG':S('<path d="M4 32q20-22 40 0q-20 22-40 0z" fill="#4a7bd5"/><path d="M44 32l14-12v24z" fill="#4a7bd5"/><circle cx="14" cy="29" r="2" fill="'+K+'" stroke="none"/><rect x="4" y="50" width="56" height="8" fill="#ffd23f"/><path d="M12 50v4M20 50v4M28 50v4M36 50v4M44 50v4M52 50v4" stroke-width="1.5"/>'),
'ANGELMARA':S('<path d="M8 58L44 6" stroke-width="3.5"/><path d="M44 6q14 10 8 30" fill="none" stroke-width="1.5"/><path d="M52 36q2 6-3 6" fill="none"/>'+T(30,56,'100',14,K)),
'MEISTERANGLER':S('<path d="M20 4l8 18M44 4l-8 18" stroke="#e8433c" stroke-width="6"/><circle cx="32" cy="40" r="18" fill="#ffd23f"/>'+FISH(32,40,'#4a7bd5',.9)),
'SPENDABEL':S('<rect x="10" y="26" width="44" height="30" rx="3" fill="#ff5c8a"/><rect x="6" y="18" width="52" height="10" rx="3" fill="#ff8fb8"/><path d="M32 18v38" stroke="#ffd23f" stroke-width="5"/><path d="M32 18q-14-14-14-2zM32 18q14-14 14-2z" fill="#ffd23f"/>'),
'GEBBOTE1':S('<rect x="8" y="34" width="48" height="22" rx="3" fill="#ffb86b"/><path d="M8 34l8-6h32l8 6" fill="#ffd7a0"/><path d="M32 28v28" stroke="#ff5c8a" stroke-width="4"/><path d="M16 28q-2-6 4-8 2-8 12-6 10-2 12 6 6 2 4 8z" fill="#fff3e0"/><path d="M18 22q14 4 28 0" fill="none" stroke="#e0468a" stroke-width="2"/><circle cx="32" cy="13" r="3" fill="#e8433c"/>'+T(32,52,'1',13,'#fff')),
'GEBBOTE3':S('<rect x="8" y="34" width="48" height="22" rx="3" fill="#ffb86b"/><path d="M8 34l8-6h32l8 6" fill="#ffd7a0"/><path d="M32 28v28" stroke="#ff5c8a" stroke-width="4"/><path d="M16 28q-2-6 4-8 2-8 12-6 10-2 12 6 6 2 4 8z" fill="#fff3e0"/><path d="M18 22q14 4 28 0" fill="none" stroke="#e0468a" stroke-width="2"/><circle cx="32" cy="13" r="3" fill="#e8433c"/>'+T(32,52,'3',13,'#fff')),
'GEBBOTE5':S('<rect x="8" y="34" width="48" height="22" rx="3" fill="#ffb86b"/><path d="M8 34l8-6h32l8 6" fill="#ffd7a0"/><path d="M32 28v28" stroke="#ff5c8a" stroke-width="4"/><path d="M16 28q-2-6 4-8 2-8 12-6 10-2 12 6 6 2 4 8z" fill="#fff3e0"/><path d="M18 22q14 4 28 0" fill="none" stroke="#e0468a" stroke-width="2"/><circle cx="32" cy="13" r="3" fill="#e8433c"/>'+T(32,52,'5',13,'#fff')),
'GEBBOTE10':S('<rect x="8" y="34" width="48" height="22" rx="3" fill="#ffb86b"/><path d="M8 34l8-6h32l8 6" fill="#ffd7a0"/><path d="M32 28v28" stroke="#ff5c8a" stroke-width="4"/><path d="M16 28q-2-6 4-8 2-8 12-6 10-2 12 6 6 2 4 8z" fill="#fff3e0"/><path d="M18 22q14 4 28 0" fill="none" stroke="#e0468a" stroke-width="2"/><circle cx="32" cy="13" r="3" fill="#e8433c"/>'+T(32,52,'10',13,'#fff')),
'GEBBOTE25':S('<rect x="8" y="34" width="48" height="22" rx="3" fill="#ffb86b"/><path d="M8 34l8-6h32l8 6" fill="#ffd7a0"/><path d="M32 28v28" stroke="#ff5c8a" stroke-width="4"/><path d="M16 28q-2-6 4-8 2-8 12-6 10-2 12 6 6 2 4 8z" fill="#fff3e0"/><path d="M18 22q14 4 28 0" fill="none" stroke="#e0468a" stroke-width="2"/><circle cx="32" cy="13" r="3" fill="#e8433c"/>'+T(32,52,'25',13,'#fff')),
'SHOPPER1':S('<path d="M14 26h36l3 30H11z" fill="#ff8fb8"/><path d="M22 26v-6a10 10 0 0 1 20 0v6" fill="none"/><circle cx="32" cy="42" r="10" fill="#fff3e0"/><path d="M32 34q-7 3-7 8t7 8q7-3 7-8t-7-8z" fill="#ffd7a0"/>'+'<circle cx="49" cy="51" r="11" fill="#c9356e"/>'+T(49,54.5,'100',10,'#fff')),
'SHOPPER2':S('<path d="M14 26h36l3 30H11z" fill="#ff8fb8"/><path d="M22 26v-6a10 10 0 0 1 20 0v6" fill="none"/><circle cx="32" cy="42" r="10" fill="#fff3e0"/><path d="M32 34q-7 3-7 8t7 8q7-3 7-8t-7-8z" fill="#ffd7a0"/>'+'<circle cx="49" cy="51" r="11" fill="#c9356e"/>'+T(49,54.5,'500',10,'#fff')),
'SHOPPER3':S('<path d="M14 26h36l3 30H11z" fill="#ff8fb8"/><path d="M22 26v-6a10 10 0 0 1 20 0v6" fill="none"/><circle cx="32" cy="42" r="10" fill="#fff3e0"/><path d="M32 34q-7 3-7 8t7 8q7-3 7-8t-7-8z" fill="#ffd7a0"/>'+'<circle cx="49" cy="51" r="11" fill="#c9356e"/>'+T(49,54.5,'1K',10,'#fff')),
'SHOPPER4':S('<path d="M14 26h36l3 30H11z" fill="#ff8fb8"/><path d="M22 26v-6a10 10 0 0 1 20 0v6" fill="none"/><circle cx="32" cy="42" r="10" fill="#fff3e0"/><path d="M32 34q-7 3-7 8t7 8q7-3 7-8t-7-8z" fill="#ffd7a0"/>'+'<circle cx="49" cy="51" r="11" fill="#c9356e"/>'+T(49,54,'2,5K',8,'#fff')),
'SHOPPER5':S('<path d="M14 26h36l3 30H11z" fill="#ff8fb8"/><path d="M22 26v-6a10 10 0 0 1 20 0v6" fill="none"/><circle cx="32" cy="42" r="10" fill="#fff3e0"/><path d="M32 34q-7 3-7 8t7 8q7-3 7-8t-7-8z" fill="#ffd7a0"/>'+'<circle cx="49" cy="51" r="11" fill="#c9356e"/>'+T(49,54.5,'5K',10,'#fff')),
'BAECKER1':S('<path d="M16 36a9 9 0 0 1 4-16 10 10 0 0 1 24 0 9 9 0 0 1 4 16z" fill="#fff"/><path d="M18 36h28v14H18z" fill="#fff"/><path d="M18 44h28" stroke="#d9822b" stroke-width="3"/><path d="M26 24q0 6 0 10M38 24q0 6 0 10" fill="none" stroke="#cfc8bd" stroke-width="1.5"/>'+'<circle cx="49" cy="50" r="10" fill="#e07a1f"/>'+T(49,54,'1',12,'#fff')),
'BAECKER2':S('<path d="M16 36a9 9 0 0 1 4-16 10 10 0 0 1 24 0 9 9 0 0 1 4 16z" fill="#fff"/><path d="M18 36h28v14H18z" fill="#fff"/><path d="M18 44h28" stroke="#d9822b" stroke-width="3"/><path d="M26 24q0 6 0 10M38 24q0 6 0 10" fill="none" stroke="#cfc8bd" stroke-width="1.5"/>'+'<circle cx="49" cy="50" r="10" fill="#e07a1f"/>'+T(49,54,'5',12,'#fff')),
'BAECKER3':S('<path d="M16 36a9 9 0 0 1 4-16 10 10 0 0 1 24 0 9 9 0 0 1 4 16z" fill="#fff"/><path d="M18 36h28v14H18z" fill="#fff"/><path d="M18 44h28" stroke="#d9822b" stroke-width="3"/><path d="M26 24q0 6 0 10M38 24q0 6 0 10" fill="none" stroke="#cfc8bd" stroke-width="1.5"/>'+'<circle cx="49" cy="50" r="10" fill="#e07a1f"/>'+T(49,54,'10',12,'#fff')),
'BAECKER4':S('<path d="M16 36a9 9 0 0 1 4-16 10 10 0 0 1 24 0 9 9 0 0 1 4 16z" fill="#fff"/><path d="M18 36h28v14H18z" fill="#fff"/><path d="M18 44h28" stroke="#d9822b" stroke-width="3"/><path d="M26 24q0 6 0 10M38 24q0 6 0 10" fill="none" stroke="#cfc8bd" stroke-width="1.5"/>'+'<circle cx="49" cy="50" r="10" fill="#e07a1f"/>'+T(49,54,'20',12,'#fff')),
'BAECKER5':S('<path d="M16 36a9 9 0 0 1 4-16 10 10 0 0 1 24 0 9 9 0 0 1 4 16z" fill="#fff"/><path d="M18 36h28v14H18z" fill="#fff"/><path d="M18 44h28" stroke="#d9822b" stroke-width="3"/><path d="M26 24q0 6 0 10M38 24q0 6 0 10" fill="none" stroke="#cfc8bd" stroke-width="1.5"/>'+'<circle cx="49" cy="50" r="10" fill="#e07a1f"/>'+T(49,54,'50',12,'#fff')),
'TORTENFAN':S('<rect x="10" y="38" width="44" height="16" rx="3" fill="#ff8fb8"/><rect x="16" y="26" width="32" height="14" rx="3" fill="#fff3e0"/><rect x="22" y="16" width="20" height="12" rx="3" fill="#ffb86b"/><path d="M10 42q6 4 11 0t11 0 11 0 11 0" fill="none" stroke="#fff" stroke-width="2"/><circle cx="32" cy="12" r="3.6" fill="#e8433c"/><path d="M32 8q2-4 5-4" fill="none"/>'),
'NASCHKATZE':S('<path d="M12 56h40l-4-22H16z" fill="#ffb86b"/><path d="M14 36q18 6 36 0" fill="none" stroke="#e08a2f"/><path d="M12 34q-2-14 12-14 4-8 12-6 10 0 12 8 10 2 4 12z" fill="#ff9ec8"/><path d="M24 20l-6-10 10 4zM44 20l6-10-10 4z" fill="#ff9ec8"/><circle cx="26" cy="30" r="1.6" fill="#2a1b12" stroke="none"/><circle cx="40" cy="30" r="1.6" fill="#2a1b12" stroke="none"/><path d="M30 34q3 3 6 0" fill="none"/><circle cx="50" cy="22" r="6" fill="#fff4e0" stroke-width="0"/>'),
'NASCHDEALER':S('<path d="M8 22h48l-4-12H12z" fill="#e8467c"/><path d="M16 10l-2 12M24 10l0 12M32 10l0 12M40 10l0 12M48 10l2 12" stroke="#fff" stroke-width="3"/><rect x="12" y="22" width="40" height="30" rx="2" fill="#ffd7a0"/><rect x="8" y="42" width="48" height="12" rx="2" fill="#b07a45"/><circle cx="24" cy="38" r="5" fill="#ffb86b"/><circle cx="38" cy="38" r="5" fill="#ff9ec8"/><circle cx="48" cy="30" r="5" fill="#ffd23f"/>'+T(48,33,'1',7,'#a86a00')),
'FREUNDE30':S('<circle cx="22" cy="18" r="8" fill="#ffd2a8"/><circle cx="42" cy="18" r="8" fill="#e0a070"/><path d="M8 56q0-26 14-26 8 0 10 8 2-8 10-8 14 0 14 26z" fill="#4fb3e8"/><path d="M14 40q18 10 36 0" fill="none"/>'),
'OG':S('<path d="M32 4l8 18 20 2-15 13 5 20-18-11-18 11 5-20L4 24l20-2z" fill="#ffd23f"/>'+T(32,42,'OG',14,K)),
'FRUEHVOGEL':S('<path d="M4 46a28 28 0 0 1 56 0z" fill="#ffd23f"/><path d="M32 12v-6M12 22l-5-4M52 22l5-4" stroke="#ffb35c"/><ellipse cx="30" cy="38" rx="13" ry="9" fill="#ff8a3d"/><circle cx="43" cy="31" r="7" fill="#ff8a3d"/><path d="M49 30l8 3-8 3z" fill="#ffd23f"/><circle cx="44" cy="29" r="1.6" fill="'+K+'" stroke="none"/><path d="M18 38l-9-5 2 9z" fill="#e8672a"/><path d="M26 46v7M33 46v7" stroke-width="2"/><path d="M4 54h56" stroke="#4fb3e8"/>'),
'LABORRATTE':S('<path d="M8 20h12l-3 10a8 8 0 1 0 4 0l-3-10" fill="#c8f5ec"/><path d="M12 26h8" stroke-width="1.6"/><ellipse cx="34" cy="44" rx="17" ry="10" fill="#b8b8c8"/><circle cx="50" cy="40" r="8" fill="#b8b8c8"/><circle cx="47" cy="32" r="4.5" fill="#ffb3c8"/><path d="M56 41l5 1-5 2z" fill="#ff86a8"/><circle cx="52" cy="38" r="1.5" fill="'+K+'" stroke="none"/><path d="M18 46q-10 4-12-6" fill="none" stroke="#ff86a8"/><path d="M28 53v4M40 53v4" stroke-width="2"/>'),
'QUIZFUCHS':S('<circle cx="32" cy="34" r="20" fill="#fff"/><path d="M24 28q2-10 12-8t3 12q-1 4-6 6v4" fill="none" stroke="#6a4fd0" stroke-width="4"/><circle cx="32" cy="46" r="2.4" fill="#6a4fd0" stroke="none"/>'+T(32,12,'?',12,K)),
'SUNSETFAN':S('<path d="M4 40a28 28 0 0 1 56 0z" fill="#ffb347"/>'+WAVE+'<path d="M44 14l4 10 10 2-8 6 2 10-8-6-8 6 2-10-8-6 10-2z" fill="#ffe08a"/>'),
'STRANDYOGI':S(WAVE+'<circle cx="32" cy="18" r="7" fill="#f2c9a0"/><path d="M32 25v14M32 30l-14 8M32 30l14 8M32 39l-12 8M32 39l12 8" fill="none" stroke-width="4"/>'),
'TURNIERGAST':S('<path d="M14 14h36v10a18 18 0 0 1-36 0z" fill="#ffd23f"/><path d="M14 18H6q0 12 10 14M50 18h8q0 12-10 14" fill="none"/><rect x="26" y="40" width="12" height="8" fill="#ffd23f"/><rect x="18" y="48" width="28" height="8" rx="3" fill="#ff3dbe"/>'),
'NACHTSCHW':S('<circle cx="32" cy="32" r="22" fill="#c9b6ff"/><path d="M10 32h44M32 10v44M16 16l32 32M48 16L16 48" fill="none" stroke-width="1.6"/><path d="M50 8l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#ffe08a"/>'),
'EVENTPROFI':S('<path d="M6 20h52v10a5 5 0 0 0 0 10v10H6V40a5 5 0 0 0 0-10z" fill="#ffd23f"/><path d="M40 20v30" stroke-dasharray="3 4" fill="none"/>'+T(23,41,'10',16,K)),
'NACHBARCHECK':S('<path d="M4 34l14-14 14 14v20H4z" fill="#ffe0a8"/><path d="M30 38l14-14 14 14v16H30z" fill="#c9f0c0"/><path d="M11 54V44h8v10M38 54V46h8v8" fill="#fff"/><circle cx="48" cy="14" r="10" fill="#2fb36a"/><path d="M43 14l4 4 7-8" fill="none" stroke="#fff" stroke-width="3.2"/>'),
'WETTERNERD':S('<circle cx="22" cy="20" r="9" fill="#ffd23f"/><path d="M22 4v4M6 20h4M10 8l3 3M34 8l-3 3" stroke="#ffb35c"/><path d="M14 46q-6 0-6-7t8-7q2-8 12-8 11 0 12 9 8 0 8 7t-8 6z" fill="#e6edf7"/><path d="M36 36l-6 10h7l-4 10 12-13h-7l4-7z" fill="#ffd23f" stroke="#a86a00" stroke-width="1.2"/><path d="M14 52l-2 5M22 52l-2 5" stroke="#4fb3e8" stroke-width="2"/>'),
'WETTERLEUCHT':S('<path d="M10 40q0-14 14-14 2-10 14-10 12 0 14 12 8 2 8 12z" fill="#59647a"/><path d="M32 36l-7 12h8l-5 12 14-16h-8l5-8z" fill="#ffd23f" stroke="#a86a00" stroke-width="1.2"/><path d="M8 56q8-4 16 0t16 0t16 0" fill="none" stroke="#8fd3ff" stroke-width="2.2"/>'),
'AHNEN':S('<path d="M8 30l36-16 6 12-36 16z" fill="#c9773a"/><path d="M44 14l10-4 6 12-10 4z" fill="#ffd23f"/><path d="M24 36l-6 22M28 34l10 24" fill="none"/>'),
'DUELLANT':S('<path d="M10 8l34 34M54 8L20 42" stroke-width="5" stroke="#9aa4ad"/><path d="M10 8l34 34M54 8L20 42" fill="none" stroke-width="1"/><path d="M38 46l8-8M26 46l-8-8M44 44l8 8M20 44l-8 8" stroke-width="4"/>'),
'FRUEHANGEL':S('<path d="M4 44a28 28 0 0 1 56 0z" fill="#ffb35c"/><path d="M14 30l-6-4M32 18v-8M50 30l6-4" stroke="#ffb35c"/>'+WAVE.replace('52','44').replace('v8','v16')+'<path d="M40 58L58 20M58 20q4 14-2 24" fill="none"/>'),
'MITTERNACHT':S('<path d="M40 6a26 26 0 1 0 18 34A20 20 0 0 1 40 6z" fill="#ffd23f"/><circle cx="26" cy="36" r="12" fill="#fff"/><path d="M26 28v8h6" fill="none"/>'),
'TAGWERK':S('<circle cx="32" cy="32" r="16" fill="#ffd23f"/><path d="M32 4v6M32 54v6M4 32h6M54 32h6M12 12l4 4M48 48l4 4M52 12l-4 4M12 52l4-4" /><path d="M24 32l6 6 10-12" fill="none" stroke-width="3.5"/>'),
'TUER':S('<circle cx="18" cy="22" r="12" fill="#ffd23f"/><circle cx="18" cy="22" r="4" fill="#fff"/><path d="M27 30l26 26M42 46l6-6M48 52l6-6" stroke-width="5" stroke="#c89a1a"/><path d="M27 30l26 26" fill="none" stroke-width="1"/>'),
'PETRI':S('<path d="M40 2v20q0 8-8 8" fill="none"/>'+FISH(30,42,'#ff9a3c',1.5)),
'STURMFANG':S('<path d="M12 22a10 10 0 0 1 18-8 8 8 0 0 1 14 2 8 8 0 0 1 4 14H14a8 8 0 0 1-2-8z" fill="#7a8796"/><path d="M30 30l-6 10h8l-4 10" fill="none" stroke="#ffd23f" stroke-width="3"/>'+FISH(44,50,'#4a7bd5',.9)),
'REGENBOGEN':S('<path d="M4 50a28 28 0 0 1 56 0" fill="none" stroke="#e8433c" stroke-width="5"/><path d="M10 50a22 22 0 0 1 44 0" fill="none" stroke="#ffd23f" stroke-width="5"/><path d="M16 50a16 16 0 0 1 32 0" fill="none" stroke="#2f9a4a" stroke-width="5"/><path d="M22 50a10 10 0 0 1 20 0" fill="none" stroke="#4a7bd5" stroke-width="5"/><path d="M2 54a6 6 0 0 1 8-8 6 6 0 0 1 10 4v4zM44 54a6 6 0 0 1 8-8 6 6 0 0 1 10 4v4z" fill="#fff"/>'),
'ALLROUNDER':S('<path d="M10 22h44a8 8 0 0 1 8 8l-2 16a8 8 0 0 1-14 4l-4-6H22l-4 6a8 8 0 0 1-14-4L2 30a8 8 0 0 1 8-8z" fill="#9b4dca"/><path d="M16 30v10M11 35h10" stroke="#fff" stroke-width="3"/><circle cx="44" cy="31" r="2.5" fill="#ffd23f"/><circle cx="50" cy="37" r="2.5" fill="#ff5c8a"/>'),
'REKORD':S('<path d="M6 6v52h52" fill="none"/><path d="M12 48l12-12 8 8 18-20" fill="none" stroke="#2f9a4a" stroke-width="4"/><path d="M42 22h10v10" fill="none" stroke="#2f9a4a" stroke-width="4"/>'),
'TIERFREUND':S('<ellipse cx="32" cy="42" rx="14" ry="12" fill="#c9773a"/><ellipse cx="14" cy="28" rx="6" ry="8" fill="#c9773a"/><ellipse cx="50" cy="28" rx="6" ry="8" fill="#c9773a"/><ellipse cx="24" cy="14" rx="6" ry="8" fill="#c9773a"/><ellipse cx="40" cy="14" rx="6" ry="8" fill="#c9773a"/>'),
'FRUEH':S('<circle cx="32" cy="36" r="20" fill="#ff5c5c"/><circle cx="32" cy="36" r="14" fill="#fff"/><path d="M32 26v10l6 4" fill="none"/><circle cx="14" cy="12" r="7" fill="#ffd23f"/><circle cx="50" cy="12" r="7" fill="#ffd23f"/><path d="M18 56l-4 4M46 56l4 4"/>'),
'TIEFSEE':S('<rect x="4" y="4" width="56" height="56" rx="12" fill="#163a6b"/><circle cx="20" cy="44" r="8" fill="#4fb3e8"/><circle cx="38" cy="26" r="6" fill="#4fb3e8"/><circle cx="46" cy="46" r="4" fill="#4fb3e8"/><circle cx="26" cy="16" r="3" fill="#4fb3e8"/>'),
'NACHT':S('<path d="M14 14l6 8h24l6-8v30a18 16 0 0 1-36 0z" fill="#8a6a4a"/><circle cx="25" cy="30" r="7" fill="#fff"/><circle cx="39" cy="30" r="7" fill="#fff"/><circle cx="25" cy="30" r="2.5" fill="'+K+'"/><circle cx="39" cy="30" r="2.5" fill="'+K+'"/><path d="M29 38l3 4 3-4z" fill="#ffb35c"/>'),
'MARATHON':S('<path d="M6 40q2-16 16-18l8-12 10 6q4 10 14 12a6 6 0 0 1 6 6v6H6z" fill="#ff5c5c"/><path d="M6 46h54v6a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z" fill="#fff"/><path d="M28 24l6 4M24 30l6 4" fill="none" stroke="#fff"/>'),
'KLUG':S('<path d="M2 24l30-14 30 14-30 14z" fill="#3a3f55"/><path d="M14 30v14q18 10 36 0V30l-18 8z" fill="#3a3f55"/><path d="M54 28v16" /><circle cx="54" cy="46" r="3" fill="#ffd23f"/>'),
'STURM':S('<path d="M8 10h48M14 22h38M20 34h26M26 46h14M30 56h6" stroke="#7a8796" stroke-width="7"/>'),
'WOCHENSIEGER':S('<path d="M18 2l10 22M46 2L36 24" stroke="#4a7bd5" stroke-width="7"/><circle cx="32" cy="40" r="18" fill="#ffd23f"/>'+T(32,48,'1',22,K)),
'HERZ':S(HEART(32,30,2.8)+'<path d="M6 52L54 12" stroke-width="3"/><path d="M54 12l-10 2 8 6zM6 52l4-8M6 52l8-4" fill="#ffd23f"/>'),
'KLOPF':S('<path d="M12 58V28a20 20 0 0 1 40 0v30l-7-6-6 6-7-6-7 6-6-6z" fill="#fff"/><circle cx="25" cy="28" r="3" fill="'+K+'"/><circle cx="39" cy="28" r="3" fill="'+K+'"/><ellipse cx="32" cy="40" rx="4" ry="5" fill="'+K+'"/>'),
'DETEKTIV':S('<path d="M8 30q24-30 48 0z" fill="#8a6a4a"/><path d="M4 30h56" stroke-width="4"/><circle cx="36" cy="44" r="10" fill="#cfe8ff"/><path d="M28 52l-10 8" stroke-width="5"/>'),
'MOND':S('<circle cx="32" cy="32" r="26" fill="#fff3b0"/><circle cx="22" cy="24" r="5" fill="#e8d27a"/><circle cx="40" cy="40" r="7" fill="#e8d27a"/><circle cx="42" cy="20" r="3" fill="#e8d27a"/>'),
'SCHILD':S('<ellipse cx="32" cy="36" rx="20" ry="14" fill="#2f9a4a"/><path d="M22 32h20M26 26l-4 6 4 8M38 26l4 6-4 8" fill="none"/><circle cx="56" cy="34" r="6" fill="#8fd18f"/><path d="M16 48l-4 6M48 48l4 6M14 26l-4-4M50 24l3-5" stroke-width="4"/>'),
'REGPROFI':S('<path d="M10 44h44l-6 10H16z" fill="#9a6a3c"/><path d="M32 8v36" fill="none"/><path d="M34 10q16 14 18 32H34z" fill="#e8433c"/><path d="M30 14q-14 12-16 28h16z" fill="#fff"/><path d="M32 8l10 4-10 4z" fill="#ffd23f"/>'),
'SCHMETT5':S('<ellipse cx="20" cy="26" rx="14" ry="12" fill="#9b5de5"/><ellipse cx="44" cy="26" rx="14" ry="12" fill="#e8679a"/><ellipse cx="22" cy="44" rx="9" ry="8" fill="#ffd23f"/><ellipse cx="42" cy="44" rx="9" ry="8" fill="#3fa0e8"/><path d="M32 18v32M32 18q-4-8-8-10M32 18q4-8 8-10" fill="none"/><circle cx="32" cy="8" r="3" fill="#ffd23f"/>'),
'EWIG':S('<path d="M10 58h44v-6H10z" fill="#f4ecd8"/><path d="M16 52V22q0-7 8-8 8-6 16 0 8 1 8 8v30z" fill="#b9b4b2"/><path d="M21 48V24q0-4 5-5 6-4 12 0 5 1 5 5v24" fill="none" stroke="#7d787a" stroke-width="1.6"/><path d="M32 22l2.6 5.4 6 .8-4.4 4.1 1.1 5.9-5.3-2.9-5.3 2.9 1.1-5.9-4.4-4.1 6-.8z" fill="#ffd23f"/><path d="M25 42h14M27 46h10" fill="none" stroke="#5a5054" stroke-width="2"/>'),
'GRANDSLAM':S('<path d="M10 22l10 10 12-18 12 18 10-10-4 28H14z" fill="#ffd23f"/><circle cx="10" cy="20" r="4" fill="#e8467c"/><circle cx="32" cy="12" r="4" fill="#3fa0e8"/><circle cx="54" cy="20" r="4" fill="#2f9a4a"/><path d="M16 44h32" fill="none"/>'),
'DELFIN':S('<path d="M6 42q6-22 28-22 10 0 18 8l8-6-3 12q-4 12-24 12-18 0-27-4z" fill="#6f8fb3"/><path d="M14 44q14 6 32 0" fill="none" stroke="#fff"/><circle cx="40" cy="30" r="2" fill="'+K+'" stroke="none"/><path d="M26 20q2-8 8-8" fill="none"/>'),
'SCHMETTER':S('<ellipse cx="20" cy="26" rx="14" ry="12" fill="#ff8a3c"/><ellipse cx="44" cy="26" rx="14" ry="12" fill="#e8679a"/><ellipse cx="22" cy="44" rx="9" ry="8" fill="#ffd23f"/><ellipse cx="42" cy="44" rx="9" ry="8" fill="#9b5de5"/><path d="M32 18v32M32 18q-4-8-8-10M32 18q4-8 8-10" fill="none"/>'),
'TINTE':S('<ellipse cx="32" cy="24" rx="16" ry="14" fill="#9b7bff"/><circle cx="26" cy="24" r="4" fill="#fff"/><circle cx="38" cy="24" r="4" fill="#fff"/><circle cx="26" cy="25" r="1.6" fill="'+K+'" stroke="none"/><circle cx="38" cy="25" r="1.6" fill="'+K+'" stroke="none"/><path d="M18 36q-4 10-10 12M26 38q-2 10-6 16M38 38q2 10 6 16M46 36q4 10 10 12" fill="none" stroke="#7be3d8" stroke-width="3"/>'),
'WAL':S('<path d="M4 38q0-16 22-16t30 12l6-10v24l-6-6q-8 14-30 14T4 38z" fill="#4a7bd5"/><path d="M4 42q24 8 44 0" fill="none" stroke="#fff"/><circle cx="16" cy="34" r="2" fill="'+K+'" stroke="none"/><path d="M24 20q-4-10-10-10M24 20q4-10 10-10" fill="none" stroke="#4fb3e8"/>'),
'AUFG10':S('<rect x="12" y="8" width="40" height="52" rx="5" fill="#fff"/><rect x="22" y="4" width="20" height="8" rx="3" fill="#9aa4ad"/><path d="M20 34l8 8 16-18" fill="none" stroke="#2f9a4a" stroke-width="5"/>'),
'AUFG100':S('<rect x="12" y="8" width="40" height="52" rx="5" fill="#fff"/><rect x="22" y="4" width="20" height="8" rx="3" fill="#9aa4ad"/><path d="M18 22l3 3 6-6M18 36l3 3 6-6M18 50l3 3 6-6" fill="none" stroke="#2f9a4a" stroke-width="3"/><path d="M32 22h12M32 36h12M32 50h12" />'),
'AUFG500':S('<path d="M18 8h28v14a14 14 0 0 1-28 0z" fill="#ffd23f"/><path d="M18 12H8q0 14 12 14M46 12h10q0 14-12 14" fill="none"/><path d="M28 36h8v10h-8z" fill="#ffd23f"/><rect x="18" y="46" width="28" height="10" rx="2" fill="#8a6a4a"/>'),
'BOTSCHAFTER':S('<path d="M4 30L60 6 46 56 30 40z" fill="#fff"/><path d="M60 6L30 40v18l8-12" fill="#cfe8ff"/>'),
'LIVE':S('<rect x="4" y="12" width="56" height="38" rx="6" fill="#3a3f55"/><rect x="10" y="20" width="44" height="24" rx="3" fill="#ff2d55"/>'+T(32,37,'LIVE',13)+'<path d="M24 58h16M32 50v8"/>'),
'NACHBAR':S('<path d="M2 32l14-14 14 14v24H2z" fill="#ffb35c"/><path d="M34 32l14-14 14 14v24H34z" fill="#7aa7ff"/><rect x="11" y="42" width="10" height="14" fill="#8a6a4a"/><rect x="43" y="42" width="10" height="14" fill="#8a6a4a"/>'+HEART(32,11,.8,'#ff5c8a')),
'SCHOEPFER':S('<path d="M51.0 28.0L57.0 28.0" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M48.5 37.5L53.7 40.5" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M41.5 44.5L44.5 49.7" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M32.0 47.0L32.0 53.0" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M22.5 44.5L19.5 49.7" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M15.5 37.5L10.3 40.5" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M13.0 28.0L7.0 28.0" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M15.5 18.5L10.3 15.5" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M22.5 11.5L19.5 6.3" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M32.0 9.0L32.0 3.0" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M41.5 11.5L44.5 6.3" stroke="#ffd23f" stroke-width="2.2" fill="none"/><path d="M48.5 18.5L53.7 15.5" stroke="#ffd23f" stroke-width="2.2" fill="none"/><circle cx="32" cy="28" r="17" fill="#fff3b0"/><path d="M2 56L13 43" stroke="#2a1b12" stroke-width="8" fill="none"/><path d="M2 56L13 43" stroke="#f0b98a" stroke-width="4.8" fill="none"/><ellipse cx="17" cy="38" rx="8.5" ry="6" transform="rotate(28 17 38)" fill="#ffd2a8"/><path d="M12 33L23.8 29.5" stroke="#2a1b12" stroke-width="5.6" fill="none"/><path d="M12 33L23.8 29.5" stroke="#ffd2a8" stroke-width="2.3999999999999995" fill="none"/><path d="M23 42L27 37.5" stroke="#2a1b12" stroke-width="4.4" fill="none"/><path d="M23 42L27 37.5" stroke="#ffd2a8" stroke-width="1.2000000000000002" fill="none"/><path d="M62 56L51 43" stroke="#2a1b12" stroke-width="8" fill="none"/><path d="M62 56L51 43" stroke="#e8b21a" stroke-width="4.8" fill="none"/><ellipse cx="47" cy="38" rx="8.5" ry="6" transform="rotate(-28 47 38)" fill="#ffe27a"/><path d="M52 33L40.2 29.5" stroke="#2a1b12" stroke-width="5.6" fill="none"/><path d="M52 33L40.2 29.5" stroke="#ffe27a" stroke-width="2.3999999999999995" fill="none"/><path d="M41 42L37 37.5" stroke="#2a1b12" stroke-width="4.4" fill="none"/><path d="M41 42L37 37.5" stroke="#ffe27a" stroke-width="1.2000000000000002" fill="none"/><path d="M32 20l2 5.6 5.6 2-5.6 2L32 35.2l-2-5.6-5.6-2 5.6-2z" fill="#fff" stroke-width="1.3"/><circle cx="10" cy="12" r="1.6" fill="#ffd23f" stroke="none"/><circle cx="54" cy="12" r="1.6" fill="#ffd23f" stroke="none"/><circle cx="32" cy="4.5" r="1.4" fill="#fff" stroke="none"/>'),
'TAG7':S('<path d="M32 4q18 16 16 34a16 16 0 0 1-32 0q0-12 8-18 0 8 6 10 0-14 2-26z" fill="#ff7a2f"/>'+T(32,52,'7',18)),
'TAG30':S(CAL('','30','#4a7bd5')),
'TAG100':S('<circle cx="32" cy="32" r="26" fill="#e8433c"/><circle cx="32" cy="32" r="20" fill="none" stroke="#fff" stroke-dasharray="3 4"/>'+T(32,40,'100',20)),
'HEILIG':S('<path d="M32 6l14 18h-6l12 16h-8l12 14H8l12-14h-8l12-16h-6z" fill="#2f9a4a"/><rect x="28" y="54" width="8" height="8" fill="#8a6a4a"/><circle cx="26" cy="30" r="2.5" fill="#e8433c"/><circle cx="38" cy="42" r="2.5" fill="#ffd23f"/><circle cx="24" cy="46" r="2.5" fill="#4fb3e8"/><path d="M32 2l2 4h-4z" fill="#ffd23f"/>'),
'FREUND':S('<rect x="8" y="30" width="48" height="28" rx="5" fill="#c9773a"/><path d="M24 30v-4h16v4" fill="none"/><rect x="26" y="38" width="12" height="4" rx="2" fill="#2a1b12"/>'+HEART(32,16,1.1)),
'SILVESTER':S('<rect x="0" y="0" width="64" height="64" rx="12" fill="#1b2340" stroke="none"/><path d="M32 30V8M32 30l16-14M32 30l20 4M32 30l14 16M32 30L16 46M32 30L12 32M32 30L16 14" stroke="#ffd23f" stroke-width="3"/><path d="M32 30v28" stroke="#ff5c8a" stroke-width="3" stroke-dasharray="2 4"/><circle cx="32" cy="30" r="4" fill="#fff"/>'),
}

# ---------- Zusatz-Details je Erfolg (werden vor dem Veredeln eingefügt) ----------
W_='#ffffff'
EXTRA = {
 'LEBKUCHEN': '<path d="M26 30l3 2 3-2 3 2 3-2M24 48l3-2 3 2M34 48l3-2 3 2" fill="none" stroke="#fff" stroke-width="1.6"/><circle cx="32" cy="44" r="1.6" fill="#ff5c8a" stroke="none"/>',
 'SEEBAER': '<circle cx="27" cy="23" r="1.6" fill="#fff" stroke="none"/><path d="M27 18v-6" /><path d="M27 12l6 2-6 2z" fill="#ff5c5c" stroke-width="1"/>',
 'PIZZA': '<circle cx="24" cy="18" r="2" fill="#57b85a" stroke="none"/><circle cx="34" cy="20" r="1.6" fill="#57b85a" stroke="none"/><circle cx="34" cy="46" r="1.6" fill="#57b85a" stroke="none"/><path d="M40 20q2 3 0 6" fill="none" stroke="#ffe9a8" stroke-width="1.5"/>',
 'RACHE': '<path d="M26 44l2 3 2-3M34 44l2 3 2-3" fill="#fff" stroke-width="1"/><circle cx="18" cy="40" r="3" fill="#ff8fb8" stroke="none" opacity=".7"/><circle cx="46" cy="40" r="3" fill="#ff8fb8" stroke="none" opacity=".7"/>',
 'KLOPF': '<circle cx="19" cy="36" r="3" fill="#ffb3c8" stroke="none"/><circle cx="45" cy="36" r="3" fill="#ffb3c8" stroke="none"/><path d="M54 20l4-2M55 27h5" stroke-width="2"/>',
 'STURM': '<path d="M50 8q8 2 4 8M44 22q6 2 2 6" fill="none" stroke="#fff" stroke-width="2"/><circle cx="8" cy="40" r="2.5" fill="#8fd18f"/><path d="M50 40l6-2-2 6z" fill="#8fd18f"/>',
 'REKORD': '<rect x="14" y="44" width="6" height="12" fill="#ffd23f"/><rect x="26" y="38" width="6" height="18" fill="#ffd23f"/><rect x="38" y="30" width="6" height="26" fill="#ffd23f"/>',
 'TIEFSEE': '<path d="M38 46q6-6 12 0q-6 6-12 0zM50 46l5-4v8z" fill="#ffd23f" stroke-width="1.5"/><path d="M14 58q2-8 0-14M20 58q-2-6 2-10" fill="none" stroke="#2f9a4a" stroke-width="2"/>',
 'WOCHENSIEGER': '<path d="M23 3l6 13M41 3l-6 13" stroke="#fff" stroke-width="1.5"/><circle cx="32" cy="40" r="13" fill="none" stroke="#c89a1a" stroke-width="1.5"/>',
 'AUFG500': '<path d="M32 13l2 4.5 5 .5-3.7 3.3 1 5L32 24l-4.3 2.3 1-5L25 18l5-.5z" fill="#fff" stroke-width="1"/><rect x="22" y="49" width="20" height="4" rx="1" fill="#ffd23f" stroke-width="1"/>',
 'DETEKTIV': '<path d="M10 30q22-8 44 0" fill="none" stroke="#5a3a1a" stroke-width="3"/><circle cx="33" cy="41" r="3" fill="#fff" stroke="none" opacity=".8"/>',
 'FAULPELZ': '<path d="M22 30q2-2 4 0M28 30q2-2 4 0" fill="none" stroke-width="1.5"/><path d="M8 34q24 14 48 0" fill="none" stroke="#c97a1a" stroke-width="1.5" stroke-dasharray="3 3"/>',
 'MOND': '<circle cx="52" cy="10" r="1.5" fill="#fff3b0"/><circle cx="8" cy="52" r="1.2" fill="#fff3b0"/><circle cx="20" cy="40" r="2" fill="#e8d27a"/>',
 'NACHT': '<path d="M24 44h16M24 48h16M26 52h12" stroke="#c9a37a" stroke-width="1.5"/><path d="M8 54h48" stroke="#8a5a2b" stroke-width="3"/>',
 'TIERFREUND': '<ellipse cx="29" cy="39" rx="3" ry="2" fill="#fff" stroke="none" opacity=".35"/>',
 'MARATHON': '<path d="M34 34h20" stroke="#fff" stroke-width="2"/><path d="M2 30h6M0 36h6M4 42h4" stroke="#9aa4ad" stroke-width="2"/>',
 'WAL': '<path d="M44 40q4 4 8 2" fill="none" stroke-width="1.5"/><path d="M26 46q6 6 12 2" fill="none" stroke="#fff" stroke-width="1.5"/>',
 'SCHILD': '<circle cx="58" cy="32" r="1.3" fill="#2a1b12" stroke="none"/><path d="M18 36h4M42 36h4" stroke="#8fd18f" stroke-width="1.5"/>',
 'HEILIG': '<path d="M20 20h6M30 32h8M18 44h10M36 48h10" stroke="#ffd23f" stroke-width="1.5"/><circle cx="40" cy="26" r="2.5" fill="#ff5c8a"/>',
 'SPENDABEL': '<path d="M14 34h36" stroke="#fff" stroke-width="1.5" opacity=".6"/><circle cx="20" cy="46" r="2" fill="#fff" stroke="none" opacity=".6"/><circle cx="44" cy="44" r="2" fill="#fff" stroke="none" opacity=".6"/>',
 'TAG100': '<path d="M14 18l3 3M48 46l3 3" stroke="#fff" stroke-width="2"/>',
 'NACHBAR': '<rect x="6" y="34" width="6" height="6" fill="#cfe8ff"/><rect x="50" y="34" width="6" height="6" fill="#cfe8ff"/><path d="M0 58h64" stroke="#57b85a" stroke-width="3"/>',
 'WETTERLEUCHT': '<circle cx="52" cy="14" r="2.4" fill="#fff"/><path d="M14 14l3 6M48 30l2 5" stroke="#ffd23f" stroke-width="1.6"/>',
 'AHNEN': '<circle cx="54" cy="16" r="3" fill="#cfe8ff"/><path d="M20 26l20-9" stroke="#8a5a2b" stroke-width="1.5"/>',
 'TUER': '<path d="M12 16a8 8 0 0 1 8-4" fill="none" stroke="#fff" stroke-width="2"/>',
 'OG': '<path d="M20 14l2 4M44 14l-2 4" stroke="#ffd23f" stroke-width="2"/>',
 'FREUND': '<path d="M14 36h36" stroke="#8a4a1a" stroke-width="1.5"/><circle cx="16" cy="50" r="1.5" fill="#ffd23f" stroke="none"/><circle cx="48" cy="50" r="1.5" fill="#ffd23f" stroke="none"/>',
 'GROSSHERZ': '<path d="M20 22q-4 6 0 12" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/>',
}
for _i,(_k,_r) in enumerate([('BOTSCHAFTER1','I'),('BOTSCHAFTER2','II'),('BOTSCHAFTER3','III'),('BOTSCHAFTER4','IV'),('BOTSCHAFTER5','V')]):
    A[_k] = A['BOTSCHAFTER'].replace('</g></svg>', '<circle cx="51" cy="51" r="11" fill="#1f8a6a"/>' + T(51, 56, _r, 12 if len(_r) < 3 else 10) + '</g></svg>', 1)
A['STARTHILFE']=S('<circle cx="22" cy="20" r="8" fill="#fff"/><circle cx="44" cy="22" r="7" fill="#ffd7a0"/><path d="M8 52q0-15 14-15t14 15z" fill="#ff86a8"/><path d="M30 54q0-13 14-13t14 13z" fill="#cfe8ff"/><path d="M26 30l6 4 6-4" fill="none"/>')
A['GIESSER']=S('<path d="M14 26h26v22a6 6 0 0 1-6 6H20a6 6 0 0 1-6-6z" fill="#7fd1ff"/><path d="M40 32l14-8v10l-14 4" fill="#7fd1ff"/><path d="M14 30q-8 0-8 8t8 8" fill="none"/><path d="M50 40v4M54 44v4M46 44v4" stroke="#4fb3e8"/><path d="M20 20h14" fill="none"/>')
for _i,(_k,_r) in enumerate([('STARTHILFE1','I'),('STARTHILFE2','II'),('STARTHILFE3','III')]):
    A[_k] = A['STARTHILFE'].replace('</g></svg>', '<circle cx="51" cy="51" r="11" fill="#e0468a"/>' + T(51, 56, _r, 12 if len(_r) < 3 else 10) + '</g></svg>', 1)
for _i,(_k,_r) in enumerate([('GIESSER1','I'),('GIESSER2','II'),('GIESSER3','III')]):
    A[_k] = A['GIESSER'].replace('</g></svg>', '<circle cx="51" cy="51" r="11" fill="#2f9a4a"/>' + T(51, 56, _r, 12 if len(_r) < 3 else 10) + '</g></svg>', 1)
A['FORSCHALL']=S('<circle cx="28" cy="28" r="14" fill="#cfe8ff"/><path d="M38 38l16 16" stroke-width="5" fill="none"/><path d="M28 20l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z" fill="#ffd23f"/>')
A['GYMRAT1']=S('<path d="M14 32h36" stroke-width="5"/><rect x="8" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="47" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="3" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><rect x="55" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><circle cx="32" cy="48" r="11" fill="#e8622f"/>'+T(32,53,'1',13,'#fff'))
A['GYMRAT3']=S('<path d="M14 32h36" stroke-width="5"/><rect x="8" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="47" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="3" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><rect x="55" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><circle cx="32" cy="48" r="11" fill="#e8622f"/>'+T(32,53,'3',13,'#fff'))
A['GYMRAT5']=S('<path d="M14 32h36" stroke-width="5"/><rect x="8" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="47" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="3" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><rect x="55" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><circle cx="32" cy="48" r="11" fill="#e8622f"/>'+T(32,53,'5',13,'#fff'))
A['GYMRAT8']=S('<path d="M14 32h36" stroke-width="5"/><rect x="8" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="47" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="3" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><rect x="55" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><circle cx="32" cy="48" r="11" fill="#e8622f"/>'+T(32,53,'8',13,'#fff'))
A['GYMRAT10']=S('<path d="M14 32h36" stroke-width="5"/><rect x="8" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="47" y="20" width="9" height="24" rx="3" fill="#e8433c"/><rect x="3" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><rect x="55" y="25" width="6" height="14" rx="2" fill="#3fa0e8"/><circle cx="32" cy="48" r="11" fill="#e8622f"/>'+T(32,53,'10',13,'#fff'))
A['ANGEKOMMEN']=S('<path d="M10 30L32 12l22 18z" fill="#e0605a"/><path d="M15 30h34v24H15z" fill="#ffd7a0"/><path d="M27 54V40h10v14z" fill="#8a4a1a"/><path d="M19 35h6v6h-6zM39 35h6v6h-6z" fill="#7fd1ff"/><path d="M6 54h52" stroke-width="3" fill="none"/>')
# 23.12.: Angeln, Sternschnuppen, Meerkauf, Haustiere
A['MONDFAENGER']=S('<circle cx="32" cy="24" r="18" fill="#fff3b0"/><circle cx="26" cy="19" r="3.5" fill="#f0d878" stroke="none"/><circle cx="39" cy="26" r="2.6" fill="#f0d878" stroke="none"/><path d="M6 50q6.5-6 13 0t13 0 13 0 13 0" fill="none" stroke="#4aa8e0" stroke-width="3.5"/>'+FISH(32,41,'#7fd1ff',1.35))
A['NEBELFAENGER']=S('<path d="M8 16q6-5 12 0t12 0 12 0 12 0M14 8q5-4 10 0t10 0 12 0" fill="none" stroke="#a9c0cf" stroke-width="4"/>'+FISH(32,34,'#b9d3e2',1.5)+'<path d="M6 52q6.5-5 13 0t13 0 13 0 13 0M14 59q5-4 10 0t10 0 12 0" fill="none" stroke="#8fb0c4" stroke-width="4"/>')
A['WUNSCH']=S('<path d="M30 30L6 54M24 24L6 40M38 38L20 56" fill="none" stroke="#ffb03f" stroke-width="4"/><path d="M42 6l5 11 12 1.5-9 8 2.5 12-10.5-6-10.5 6 2.5-12-9-8 12-1.5z" fill="#ffd23f"/>')
A['STIEFEL']=S('<path d="M20 6h20v26q0 5 6 7 13 3 13 13v5H20z" fill="#8a5a34"/><rect x="18" y="5" width="24" height="9" rx="3" fill="#c08a55"/><path d="M18 57h42v4H18z" fill="#4a2e1a"/><path d="M33 22h8M33 29h8" fill="none" stroke="#ffe0b0" stroke-width="2.500"/><path d="M6 20q5-7 0-12M10 40a4 4 0 1 1-.1 0z" fill="#9fd8ee"/>')
A['CARDIO']=S('<circle cx="15" cy="49" r="9" fill="#5b6570"/><circle cx="50" cy="49" r="9" fill="#5b6570"/><path d="M6 42q2-10 13-10h8l3 8h9l4-22h8l3 6-4 2 4 18H22z" fill="#e8433c"/><rect x="8" y="27" width="19" height="6" rx="3" fill="#4a2e1a"/><path d="M22 6h14l-2 19H24z" fill="#ffd9ec"/><rect x="20" y="3" width="18" height="5" rx="2" fill="#2fb3a0"/>')
A['PFAU']=S('<path d="M32 50C8 48 4 26 12 12q20-10 40 0c8 14 4 36-20 38z" fill="#2fb36b"/><circle cx="16" cy="19" r="4.500" fill="#ffd23f"/><circle cx="27" cy="13" r="4.500" fill="#ffd23f"/><circle cx="38" cy="13" r="4.500" fill="#ffd23f"/><circle cx="48" cy="19" r="4.500" fill="#ffd23f"/><circle cx="32" cy="27" r="6" fill="#2a6fd0"/><path d="M27 32h10l2 12H25z" fill="#2a6fd0"/><rect x="10" y="38" width="44" height="22" rx="5" fill="#4a5260"/><rect x="24" y="34" width="16" height="6" rx="2" fill="#4a5260"/><circle cx="32" cy="49" r="8" fill="#bfe6ff"/>')
A['BADHAIR']=S('<path d="M14 24a10 10 0 0 1 9-13 12 12 0 0 1 22 1 8 8 0 0 1 5 15H18a6 6 0 0 1-4-3z" fill="#9fb2c4"/><circle cx="32" cy="48" r="12" fill="#ffd9b0"/><path d="M19 49q-6-3-3-9 2-9 9-6 4-7 9-1 7-3 8 4 7 1 5 8 0 3-3 4-2-9-12-9t-13 9z" fill="#e0602a"/><path d="M8 32l-3 7M55 32l-3 7M58 46l-3 7M9 48l-3 7" fill="none" stroke="#3a8ee0" stroke-width="3.500"/><path d="M27 54q5-4 10 0" fill="none" stroke="#2a1b12" stroke-width="2.500"/>')
A['GLUECKGLAS']=S('<rect x="14" y="16" width="36" height="42" rx="8" fill="#d8f6ee"/><rect x="12" y="6" width="40" height="11" rx="4" fill="#ffd23f"/><path d="M21 48q5-7 11 0t11 0" fill="none" stroke="#ff7f9c" stroke-width="5"/><path d="M32 22l3 6.5 7 .8-5.2 4.8 1.4 7-6.2-3.5-6.2 3.5 1.4-7-5.2-4.8 7-.8z" fill="#ffd23f"/>')
A['GERETTET']=S('<circle cx="32" cy="32" r="25" fill="#fff"/><path d="M32 7a25 25 0 0 1 17.7 7.300L39.8 24.2A11 11 0 0 0 32 21zM57 32a25 25 0 0 1-7.300 17.7L39.8 39.8A11 11 0 0 0 43 32zM32 57a25 25 0 0 1-17.7-7.300l9.9-9.9A11 11 0 0 0 32 43zM7 32a25 25 0 0 1 7.300-17.7l9.9 9.9A11 11 0 0 0 21 32z" fill="#e8433c"/><circle cx="32" cy="32" r="11" fill="#fff3c4"/><path d="M32 23q8 7 5 13a5.5 5.5 0 0 1-10 0q-1-4 2-6 0 3 2 3 2-4 1-10z" fill="#ff8a2f"/>')
A['SCHNAEPP']=S('<path d="M6 30L30 6h22a5 5 0 0 1 5 5v22L33 57a4 4 0 0 1-6 0L6 36a4 4 0 0 1 0-6z" fill="#ffd23f"/><circle cx="47" cy="17" r="4.5" fill="#fff"/>'+T(29,42,'%',24,'#e8433c'))
_pf='<ellipse cx="29" cy="42" rx="13" ry="11" fill="#c9773a"/><ellipse cx="12" cy="29" rx="5.5" ry="7.5" fill="#c9773a"/><ellipse cx="46" cy="29" rx="5.5" ry="7.5" fill="#c9773a"/><ellipse cx="22" cy="16" rx="5.5" ry="7.5" fill="#c9773a"/><ellipse cx="37" cy="16" rx="5.5" ry="7.5" fill="#c9773a"/>'
for _k,_r in (('ZOO1','3'),('ZOO2','5'),('ZOO3','10')): A[_k]=S(_pf+'<circle cx="49" cy="50" r="11" fill="#2f9a4a"/>'+T(49,55,_r,12 if len(_r)<2 else 11,'#fff'))
# 22.12.: Gemeinschafts-Erfolge
A['BEGRUESS']=S('<path d="M10 34L28 20l18 14v22H10z" fill="#ffd7a0"/><path d="M6 36L28 17l22 19" fill="none" stroke-width="4" stroke="#e0605a"/><rect x="23" y="40" width="10" height="16" fill="#8a4a1a"/><ellipse cx="50" cy="15" rx="8" ry="10" fill="#ff5c8a"/><path d="M50 25q-4 8 0 16" fill="none"/>')
A['WECKRUF']=S('<circle cx="32" cy="36" r="19" fill="#fff"/><path d="M32 24v12l8 5" fill="none" stroke-width="3.5"/><circle cx="15" cy="16" r="7" fill="#ffd23f"/><circle cx="49" cy="16" r="7" fill="#ffd23f"/><path d="M19 52l-4 6M45 52l4 6" stroke-width="4"/>')
A['GUTNACHBAR']=S('<path d="M4 34l12-12 12 12v20H4z" fill="#ffd7a0"/><path d="M36 34l12-12 12 12v20H36z" fill="#cfe8ff"/><rect x="12" y="42" width="8" height="12" fill="#8a4a1a"/><rect x="44" y="42" width="8" height="12" fill="#8a4a1a"/>'+HEART(32,16,.95))
A['GEGENLIEBE']=S(HEART(22,27,1.55)+HEART(43,41,1.35,'#ff9a3c'))
A['TAUSCH']=S('<rect x="6" y="26" width="22" height="18" rx="2" fill="#ff86a8"/><path d="M17 26v18" stroke="#ffd23f" stroke-width="4"/><rect x="36" y="26" width="22" height="18" rx="2" fill="#7fd1ff"/><path d="M47 26v18" stroke="#ffd23f" stroke-width="4"/><path d="M16 18q16-13 32 0l-1-7M48 52q-16 12-32 0l1 7" fill="none" stroke-width="3"/>')
A['VOLLHAUS']=S('<path d="M6 12h52v8q-26 9-52 0z" fill="#e8433c"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{c}"/>' for x,y,c in [(16,32,'#ffd7a0'),(32,30,'#c98a5a'),(48,32,'#ffe3c4')])+''.join(f'<path d="M{x-8} 58q0-14 8-14t8 14z" fill="{c}"/>' for x,c in [(16,'#3fa0e8'),(32,'#ffd23f'),(48,'#ff5c8a')]))
A['LEUCHTFEUER']=S('<path d="M28 15L3 6v17zM36 15l25-9v17z" fill="#ffe27a"/><path d="M6 58q6-9 14-7 4-5 12-4t12 4q8-1 14 7z" fill="#9a8f86"/><path d="M24 24h16l4 26H20z" fill="#fff"/><path d="M23.200 30h17.600l1.200 8H22z" fill="#ff4f6e"/><path d="M21 44h22l1 6H20z" fill="#ff4f6e"/><rect x="25" y="10" width="14" height="11" fill="#ffd23f"/><rect x="21" y="20" width="22" height="4" rx="1.500" fill="#7a4a24"/><path d="M23 10q9-10 18 0z" fill="#ff4f6e"/><path d="M32 18.500l-3.600-3.600a2.200 2.200 0 0 1 3.600-2.500 2.200 2.200 0 0 1 3.600 2.500z" fill="#ff4f86" stroke-width="1.200"/>')
A['RUECKENWIND']=S('<path d="M10 44h44l-7 12H17z" fill="#c9773a"/><path d="M32 44V8" stroke-width="3.4" stroke="#8a4a1a" fill="none"/><path d="M35 10q20 8 18 30H35z" fill="#fff"/><path d="M29 14q-14 10-15 26h15z" fill="#ffd23f"/><path d="M43.500 34l-5.500-5.500a3.400 3.400 0 0 1 5.500-4 3.400 3.400 0 0 1 5.500 4z" fill="#ff4f86"/><path d="M4 14h12M2 21h9" fill="none" stroke="#4aa8e0"/>')
A['GIESSBANDE']=S('<path d="M8 30h22v18a5 5 0 0 1-5 5H13a5 5 0 0 1-5-5z" fill="#7fd1ff"/><path d="M30 35l10-7v8l-10 6" fill="#7fd1ff"/><path d="M13 24h12" fill="none"/><path d="M50 58V44" stroke-width="4" stroke="#8a4a1a"/><circle cx="50" cy="34" r="11" fill="#5fc26a"/><path d="M42 18v4M50 14v4M58 18v4" stroke="#4fb3e8" stroke-width="3"/>')
A['PATE']=S('<path d="M14 40q0-20 18-20t18 20q0 16-18 16T14 40z" fill="#ffd23f"/><circle cx="26" cy="35" r="2.4" fill="'+K+'"/><circle cx="38" cy="35" r="2.4" fill="'+K+'"/><path d="M28 41l4 5 4-5z" fill="#ff8a2f"/><path d="M32 20q-5-8 0-11 5 3 0 11z" fill="#ffb03f"/>')
A['BUMMLER']=S('<circle cx="32" cy="32" r="23" fill="#fff"/><path d="M32 14l7 18-7 18-7-18z" fill="#fff"/><path d="M32 14l7 18H25z" fill="#e8433c"/><path d="M32 50l7-18H25z" fill="#3fa0e8"/><circle cx="32" cy="32" r="2.5" fill="#ffd23f"/>')
for _b,_n,_f in (('PATE',3,'#e0468a'),('BUMMLER',5,'#1f8a6a')):
    for _i,_r in enumerate(['I','II','III','IV','V'][:_n]):
        A[f'{_b}{_i+1}'] = A[_b].replace('</g></svg>', f'<circle cx="51" cy="51" r="11" fill="{_f}"/>' + T(51, 56, _r, 12 if len(_r) < 3 else 10) + '</g></svg>', 1)
for _k, _x in EXTRA.items():
    A[_k] = A[_k].replace('</g></svg>', _x + '</g></svg>', 1)

# ---------- Medaille wie die Gründer-Münze: Metallrand je Kategorie, heller Innenkreis, Glanz + Funkeln ----------
KAT = {
 'teal':   ('#2fb3a0','#c8f5ec','#0f6b5e', 'CARDIO BADHAIR WUNSCH ZOO1 ZOO2 ZOO3 GIESSBANDE BUMMLER BUMMLER1 BUMMLER2 BUMMLER3 BUMMLER4 BUMMLER5 GYMRAT1 GYMRAT3 GYMRAT5 GYMRAT8 GYMRAT10 ANGEKOMMEN GIESSER GIESSER1 GIESSER2 GIESSER3 TIEFSEE MOND SCHILD WAL REGENBOGEN MARATHON HUEPFER REGENGANG COZY WETTERLEUCHT STURM NACHT MITTERNACHT WETTERNERD FRUEHVOGEL LABORRATTE'),
 'blau':   ('#3a8ee0','#d4e8ff','#164f8a', 'MONDFAENGER NEBELFAENGER GLUECKGLAS STIEFEL SEEBAER PENDLER PIZZA BRUCH PETRI FRUEHANGEL STURMFANG DEJAVU MEISTERANGLER ANGELMARA RIESENFANG'),
 'lila':   ('#9b4dca','#eedcff','#4f1f78', 'EWIG PFAU FORSCHALL ALLROUNDER REKORD DUELLANT DUELLSERIE RACHE WOCHENSIEGER QUIZFUCHS SUNSETFAN STRANDYOGI TURNIERGAST NACHTSCHW EVENTPROFI'),
 'pink':   ('#ff5c8a','#ffdbe6','#a3214a', 'RUECKENWIND LEUCHTFEUER BEGRUESS WECKRUF GUTNACHBAR GEGENLIEBE TAUSCH VOLLHAUS PATE PATE1 PATE2 PATE3 STARTHILFE STARTHILFE1 STARTHILFE2 STARTHILFE3 NACHBAR NACHBARCHECK FREUNDE7 FREUNDE30 SPENDABEL GEBBOTE1 GEBBOTE3 GEBBOTE5 GEBBOTE10 GEBBOTE25 SHOPPER1 SHOPPER2 SHOPPER3 SHOPPER4 SHOPPER5 KLOPF DETEKTIV HERZ BOTSCHAFTER BOTSCHAFTER1 BOTSCHAFTER2 BOTSCHAFTER3 BOTSCHAFTER4 BOTSCHAFTER5 LIVE TIERFREUND FREUND GROSSHERZ'),
 'orange': ('#ff8a2f','#ffe4c8','#a34a0a', 'GERETTET SCHNAEPP BAECKER1 BAECKER2 BAECKER3 BAECKER4 BAECKER5 TORTENFAN NASCHKATZE NASCHDEALER TAGWERK AUFG10 AUFG100 AUFG500 KLUG TAG7 TAG30 TAG100 TAG365'),
}
def _farbe(k):
    for b, l, d, ks in KAT.values():
        if k in ks.split(): return b, l, d
    return '#ffd23f', '#fff6c4', '#a86a00'  # Besonderes/geheim: Gold
# 19.12.: thematische Innenfarben (statt fast weißem Innenkreis): (hell, dunkler, Schlüsselwörter)
THEMA = [
 ('#bfe9ff', '#5fb8ec', 'TIEFSEE SEEBAER PENDLER PETRI FRUEHANGEL STURMFANG MEISTERANGLER ANGELMARA RIESENFANG WAL REGENBOGEN REUSE PETRIALLE'),
 ('#a9b4f0', '#4a58b8', 'MONDFAENGER WUNSCH MOND NACHT MITTERNACHT NACHTEULE FRUEHVOGEL'),
 ('#c9f0c0', '#6bc46a', 'ZOO1 ZOO2 ZOO3 SCHILD TIERFREUND REGENGANG GIESSEN BAUM WELTENBAUM LEBKUCHEN COZY'),
 ('#ffe0a8', '#ffa24a', 'MARATHON HUEPFER BAECKER1 BAECKER2 BAECKER3 BAECKER4 BAECKER5 TORTENFAN NASCHKATZE NASCHDEALER PIZZA BRUCH'),
 ('#d3c4ee', '#8d6cc4', 'STURM WETTERLEUCHT WETTERNERD LABORRATTE DUELLANT DUELLSERIE RACHE REKORD ALLROUNDER'),
 ('#ffc9d9', '#ff86a8', 'NACHBAR NACHBARCHECK FREUNDE7 FREUNDE30 SPENDABEL KLOPF HERZ BOTSCHAFTER BOTSCHAFTER1 BOTSCHAFTER2 BOTSCHAFTER3 BOTSCHAFTER4 BOTSCHAFTER5 LIVE GROSSHERZ FREUND DETEKTIV'),
]
def _thema(k, l, b):
    for h, d, ks in THEMA:
        if k in ks.split(): return h, d
    return l, _mix(b, l, .5)
def medaille(k, art):
    b, l, d = _farbe(k)
    th, td = _thema(k, l, b)
    inner = art.replace('<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">', '<svg x="19" y="19" width="62" height="62" viewBox="0 0 64 64">', 1)
    return ('<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><defs>'
      f'<radialGradient id="a" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{l}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{d}"/></radialGradient>'
      f'<radialGradient id="b" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="{th}"/><stop offset="1" stop-color="{td}"/></radialGradient></defs>'
      f'<circle cx="50" cy="50" r="47" fill="url(#a)" stroke="{d}" stroke-width="3"/>'
      f'<circle cx="50" cy="50" r="42" fill="none" stroke="{d}" stroke-width="3" stroke-dasharray="1.6 2.2" opacity=".55"/>'
      f'<circle cx="50" cy="50" r="37" fill="url(#b)" stroke="{d}" stroke-width="2"/>' + inner +
      '<path d="M22 34 A32 32 0 0 1 46 15" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
      '<path d="M78 20 l2 6 6 2 -6 2 -2 6 -2 -6 -6 -2 6 -2z" fill="#fff"/></svg>')
# ---------- Veredelung: jede Füllfarbe als weicher Verlauf (oben hell, unten dunkler), Glanzlicht und Bodenschatten ----------
import re as _re
def _mix(c, t, f):
    c = [int(c[i:i+2], 16) for i in (1, 3, 5)]; t = [int(t[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(a + (b - a) * f) for a, b in zip(c, t))
def veredeln(svg):
    cols = sorted(set(_re.findall(r'fill="(#[0-9a-fA-F]{6})"', svg)))
    defs = ''.join(f'<linearGradient id="v{c[1:]}" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="{_mix(c,"#ffffff",.38)}"/>'
                   f'<stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{_mix(c,"#000000",.22)}"/></linearGradient>' for c in cols
                   if c.lower() not in ('#ffffff', '#2a1b12'))
    for c in cols:
        if c.lower() not in ('#ffffff', '#2a1b12'):
            svg = svg.replace(f'fill="{c}"', f'fill="url(#v{c[1:]})"')
    svg = svg.replace('<g stroke=', '<defs>' + defs + '<radialGradient id="vsh"><stop offset="0" stop-color="#000" stop-opacity=".28"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>'
                      '<ellipse cx="32" cy="60" rx="22" ry="3.5" fill="url(#vsh)"/><g stroke=', 1)
    # Glanzlichter: über jede farbige Fläche eine weiße Spiegelung (oben kräftig, zur Mitte auslaufend) + kleiner Lichtpunkt
    def _glanz(m):
        el = m.group(0)
        if 'url(#v' not in el or 'stroke-dasharray' in el: return el
        g = _re.sub(r'fill="url\(#v[0-9a-fA-F]+\)"', 'fill="url(#vgl)"', el)
        g = g.replace('/>', ' stroke="none"/>', 1) if 'stroke="' not in g else _re.sub(r'stroke="[^"]*"', 'stroke="none"', g)
        return el + g
    svg = _re.sub(r'<(?:path|circle|ellipse|rect)\b[^>]*/>', _glanz, svg)
    svg = svg.replace('<radialGradient id="vsh">', '<linearGradient id="vgl" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/>'
                      '<stop offset=".22" stop-color="#fff" stop-opacity=".35"/><stop offset=".46" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="vsh">', 1)
    return svg.replace('stroke="#2a1b12" stroke-width="2.5"', 'stroke="#3b2519" stroke-width="1.8"', 1)
A = {k: veredeln(v) for k, v in A.items()}
