// Muschel-Tal LIVE – Spiele mit eigener Mechanik (Runden, Ausscheiden, Entdecken, Teamwork). Nur Chat, keine Herzen/Geschenke nötig.
import { normal, anstoessig } from './filter.mjs';
const zufall = a => a[Math.floor(Math.random() * a.length)], misch = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const GRAU = '#b9b2a6', GRUEN = '#54b457', GELB = '#ffc62e', BLAU = '#3d93ea', ROT = '#ee4a42', PINK = '#ff5c98', WEISS = '#ffffff';
const oft = (e, p, ms) => { e._oft ||= {}; if (Date.now() - (e._oft[p.id] || 0) < ms) return true; e._oft[p.id] = Date.now(); return false; };
const alt = e => (Date.now() - e.t0) / 1000;                 // Sekunden seit Beginn
const DINGE = [['🐚', 'muschel'], ['🌴', 'palme'], ['🦀', 'krabbe'], ['🍦', 'eis'], ['⭐', 'stern'], ['☀️', 'sonne'], ['🥥', 'kokos'], ['🍍', 'ananas'], ['👑', 'krone'], ['🐠', 'fisch'], ['⚓', 'anker'], ['🍉', 'melone']];
const istDing = (t, [sym, wort]) => normal(t).includes(normal(wort)) || t.includes(sym.replace('\uFE0F', ''));
const leute = n => n === 1 ? '1 Person' : `${n} Leute`;

export function neueSpiele(api) {
  const alle = (l, n, x) => [...l].forEach(p => api.belohne(typeof p === 'string' ? api.spieler(p) : p, n, x));
  const DEFS = {
    wortrettung: {
      titel: 'Buchstaben-Rettung', icon: '🦀',
      start(e) { e.wort = zufall(['HORIZONT', 'KOMPASS', 'TREIBHOLZ', 'ABENTEUER', 'GEZEITEN', 'KOKOSNUSS', 'STRANDKORB', 'VULKAN', 'KORALLE', 'GEWITTER']); e.auf = new Set(); e.falsch = []; e.dabei = new Set(); return 'Buchstaben-Rettung! Schreibt einen einzelnen Buchstaben und rettet das Wort, bevor die Krabben es wegtragen!'; },
      kommentar(e, p, t) {
        if (e.voll) return; if (normal(t) === normal(e.wort)) { e.voll = p; [...e.wort].forEach(c => e.auf.add(c)); api.belohne(p, 40); e.frueh = true; return true; }
        if (!/^[a-zäöü]$/.test(t)) return; const c = t.toUpperCase(); if (e.auf.has(c) || e.falsch.includes(c)) return true;
        if (e.wort.includes(c)) { e.auf.add(c); e.dabei.add(p); api.belohne(p, 10); if ([...e.wort].every(x => e.auf.has(x))) { e.voll = p; e.frueh = true; } } else { e.falsch.push(c); if (e.falsch.length >= 9) e.frueh = true; } return true;
      },
      anzeige: e => ({ text: `Schreib EINEN Buchstaben! Falsch: ${e.falsch.length} von 9${e.falsch.length ? ' (' + e.falsch.join(' ') + ')' : ''}`, kacheln: { spalten: e.wort.length, l: [...e.wort].map(c => e.auf.has(c) ? { s: c, f: GRUEN } : { s: '?', f: WEISS }) } }),
      ende: e => e.voll ? { text: `Gerettet: ${e.wort}!`, sag: 'Das Wort ist gerettet!', gut: true, id: e.voll.id } : { text: `Die Krabben waren schneller. Es war: ${e.wort}`, sag: 'Oh nein, die Krabben haben das Wort weggetragen.' },
    },
    heissekokos: {
      titel: 'Heiße Kokosnuss', icon: '🥥',
      start(e) { e.knall = Date.now() + 26000 + Math.random() * 26000; e.wer = new Map(); e.letzter = null; e.n = 0; return 'Heiße Kokosnuss! Schreibt wirf, dann werft ihr sie weiter. Wer sie zuletzt hat, wenn sie platzt, wird nass!'; },
      kommentar(e, p, t) { if (!/^wer?f|^wirf|^werfe/.test(t)) return; if (e.letzter === p || oft(e, p, 2500)) return true; e.letzter = p; e.wer.set(p.id, p); e.n++; return true; },
      tick(e) { if (e.letzter && e.wer.size > 1 && Date.now() > e.knall) e.frueh = true; },
      anzeige: e => ({ text: e.letzter ? `Schreib „wirf“! Die Kokosnuss hat: ${e.letzter.name}` : 'Schreib „wirf“ und wirf die Kokosnuss weiter!', kacheln: { spalten: 6, l: Array.from({ length: 6 }, (_, i) => i === e.n % 6 ? { s: '🥥', f: GELB } : { s: '', f: WEISS }) } }),
      ende(e) { const g = [...e.wer.values()].filter(p => p !== e.letzter); if (!g.length) return { text: 'Keiner hat geworfen …', sag: 'Da wollte wohl keiner nass werden.' }; alle(g, 15); return { text: `Platsch! ${e.letzter.name} ist nass. Alle anderen: je 15 🪙`, sag: 'Platsch! Die Kokosnuss ist geplatzt!', gut: true }; },
    },
    scheresteinpapier: {
      titel: 'Gegen Cappy!', icon: '👑',
      start(e) { e.runde = 1; e.wahl = {}; e.sieg = {}; e.zuletzt = null; e.naechste = Date.now() + 19000; return 'Schere, Stein, Papier gegen mich! Schreibt schere, stein oder papier. Drei Runden, jeder Sieg zählt!'; },
      kommentar(e, p, t) { const w = ['schere', 'stein', 'papier'].find(x => normal(t).includes(x)); if (!w || e.runde > 3) return; e.wahl[p.id] = w; return true; },
      tick(e) { if (e.runde > 3 || Date.now() < e.naechste) return; const ich = zufall(['schere', 'stein', 'papier']), schlaegt = { schere: 'stein', stein: 'papier', papier: 'schere' }[ich]; let n = 0;
        for (const [id, w] of Object.entries(e.wahl)) if (w === schlaegt) { n++; e.sieg[id] = (e.sieg[id] || 0) + 1; api.belohne(api.spieler(id), 15); }
        e.zuletzt = [ich, n]; e.wahl = {}; e.runde++; e.naechste = Date.now() + 18000; api.sag({ schere: 'Ich habe Schere!', stein: 'Ich habe Stein!', papier: 'Ich habe Papier!' }[ich], 0); if (e.runde > 3) e.frueh = true; api.zustand(); },
      anzeige: e => ({ text: `Runde ${Math.min(3, e.runde)}/3: „schere“, „stein“ oder „papier“?`, kacheln: { spalten: 3, l: [['schere', 'Schere'], ['stein', 'Stein'], ['papier', 'Papier']].map(([k, n]) => ({ s: n, f: e.zuletzt?.[0] === k ? PINK : WEISS, k: e.zuletzt?.[0] === k ? 'Cappy' : '' })) } }),
      ende(e) { const top = Object.entries(e.sieg).sort((a, b) => b[1] - a[1]); if (!top.length) return { text: 'Cappy hat gewonnen!', sag: 'Ha, ich habe gewonnen!' }; const p = api.spieler(top[0][0]); return { text: `${leute(top.length)} haben Cappy geschlagen! Beste: ${p.name} (${top[0][1]}×)`, sag: 'Ihr habt mich geschlagen!', gut: true, id: p.id }; },
    },
    glasbruecke: {
      titel: 'Wackel-Brücke', icon: '🏝️',
      start(e) { e.schritt = 0; e.weg = Array.from({ length: 5 }, () => zufall(['links', 'rechts'])); e.wahl = {}; e.drauf = new Map(); e.raus = new Set(); e.naechste = Date.now() + 15000; return 'Wackel-Brücke! Schreibt links oder rechts. Nur ein Brett hält, wer falsch tippt, plumpst ins Wasser!'; },
      kommentar(e, p, t) { const w = /^links?\b|^li$/.test(t) ? 'links' : /^rechts?\b|^re$/.test(t) ? 'rechts' : null; if (!w) return; if (e.raus.has(p.id) || (e.schritt > 1 && !e.drauf.has(p.id))) return true; e.wahl[p.id] = w; e.drauf.set(p.id, p); return true; },
      tick(e) { if (e.schritt > 4 || Date.now() < e.naechste) return; const ok = e.weg[e.schritt]; for (const id of [...e.drauf.keys()]) if (e.wahl[id] !== ok) { e.drauf.delete(id); e.raus.add(id); } e.wahl = {}; e.schritt++; e.naechste = Date.now() + 10000; if (e.schritt > 4 || (!e.drauf.size && e.schritt > 1)) e.frueh = true; else if (e.schritt === 2 || e.schritt === 4) api.sag(e.schritt === 2 ? 'Weiter, nächstes Brett! Links oder rechts?' : 'Letztes Brett! Links oder rechts?', 0); api.zustand(); },
      anzeige: e => ({ text: `Brett ${Math.min(5, e.schritt + 1)} von 5: Schreib „links“ oder „rechts“!`, kacheln: { spalten: 5, l: Array.from({ length: 5 }, (_, i) => i < e.schritt ? { s: e.weg[i] === 'links' ? '◀' : '▶', f: GRUEN } : { s: i === e.schritt ? '?' : '', f: i === e.schritt ? GELB : WEISS }) } }),
      ende(e) { const l = e.schritt > 4 ? [...e.drauf.values()] : []; alle(l, 40); return l.length ? { text: `Geschafft! ${leute(l.length)} sicher drüben: je 40 🪙`, sag: 'Geschafft, ihr seid drüben!', gut: true, id: l[0].id } : { text: 'Platsch! Alle sind im Wasser gelandet.', sag: 'Platsch! Alle im Wasser. Zum Glück ist es warm.' }; },
    },
    merkspiel: {
      titel: 'Merk-Spiel', icon: '🐢',
      start(e) { e.l = misch(DINGE).slice(0, 5); e.frage = Math.floor(Math.random() * 5); e.sieger = []; e.zu = Date.now() + 14000; return 'Merk-Spiel! Prägt euch die fünf Bilder ein. Gleich decke ich sie zu und frage nach einem!'; },
      tick(e) { if (!e.gesagt && Date.now() > e.zu) { e.gesagt = true; api.sag('Zugedeckt! Was lag unter dem Fragezeichen? Schreibt es in den Chat!', 0); api.zustand(); } },
      kommentar(e, p, t) { if (Date.now() < e.zu || !istDing(t, e.l[e.frage])) return DINGE.some(d => istDing(t, d)) || undefined; if (!e.sieger.includes(p) && e.sieger.length < 5) { e.sieger.push(p); api.belohne(p, 25); if (e.sieger.length >= 5) e.frueh = true; } return true; },
      anzeige: e => ({ text: Date.now() < e.zu ? 'Gut merken! Gleich sind die Bilder weg …' : `Was lag unter dem Fragezeichen? Schreib es! (${e.sieger.length}/5)`, kacheln: { spalten: 5, l: e.l.map(([s], i) => Date.now() < e.zu ? { s, f: WEISS } : { s: i === e.frage ? '?' : '', f: i === e.frage ? GELB : GRAU }) } }),
      ende: e => ({ text: `Es war: ${e.l[e.frage][0]} ${e.l[e.frage][1].toUpperCase()}`, sag: e.sieger.length ? 'Super gemerkt!' : 'Das war schwer, oder?', gut: e.sieger.length > 0, id: e.sieger[0]?.id }),
    },
    tresorcode: {
      titel: 'Tresor knacken', icon: '💰',
      start(e) { e.code = Array.from({ length: 3 }, () => 1 + Math.floor(Math.random() * 6)); e.auf = [false, false, false]; e.n = 0; return 'Tresor knacken! Schreibt drei Ziffern von eins bis sechs. Richtige Ziffern leuchten grün und bleiben offen!'; },
      kommentar(e, p, t) { const m = t.replace(/[\s.,-]/g, '').match(/^([1-6])([1-6])([1-6])$/); if (!m) return; if (oft(e, p, 2000)) return true; e.n++; e.letzter = m.slice(1).join(' '); m.slice(1).forEach((z, i) => { if (+z === e.code[i] && !e.auf[i]) { e.auf[i] = true; api.belohne(p, 20); } }); if (e.auf.every(Boolean)) { e.held = p; e.frueh = true; } return true; },
      anzeige: e => ({ text: `Schreib 3 Ziffern von 1 bis 6, z. B. „254“!${e.letzter ? '  Zuletzt: ' + e.letzter : ''}`, kacheln: { spalten: 3, l: e.code.map((c, i) => e.auf[i] ? { s: String(c), f: GRUEN } : { s: '?', f: WEISS }) } }),
      ende(e) { if (!e.held) return { text: `Der Code war ${e.code.join(' ')}`, sag: 'Der Tresor bleibt zu. Fast!' }; api.belohne(e.held, 30); return { text: `Geknackt! ${e.held.name} öffnet den Tresor`, sag: 'Der Tresor ist offen!', gut: true, id: e.held.id }; },
    },
    krabbenversteck: {
      titel: 'Krabben-Versteck', icon: '🦀',
      start(e) { e.wo = 1 + Math.floor(Math.random() * 9); e.leer = new Set(); e.gef = []; return 'Krabben-Versteck! Hinter einem der neun Felder sitzt eine Krabbe. Schreibt eine Zahl von eins bis neun!'; },
      kommentar(e, p, t) { if (!/^[1-9]$/.test(t)) return; if (oft(e, p, 2500)) return true; if (+t === e.wo) { e.gef.push(p); api.belohne(p, 25); e.fund = [e.wo, Date.now()]; let w; do w = 1 + Math.floor(Math.random() * 9); while (w === e.wo); e.wo = w; e.leer = new Set(); if (e.gef.length >= 6) e.frueh = true; } else e.leer.add(+t); return true; },
      anzeige: e => ({ text: `Wo sitzt die Krabbe? Schreib 1 bis 9! (${e.gef.length}/6)`, kacheln: { spalten: 9, l: Array.from({ length: 9 }, (_, i) => e.fund && e.fund[0] === i + 1 && Date.now() - e.fund[1] < 3000 ? { s: '🦀', f: GRUEN } : { s: String(i + 1), f: e.leer.has(i + 1) ? GRAU : GELB }) } }),
      ende: e => e.gef.length ? { text: `${e.gef.length} ${e.gef.length === 1 ? "Krabbe" : "Krabben"} gefunden!`, sag: 'Gut gesucht!', gut: true, id: e.gef.at(-1).id } : { text: `Die Krabbe saß hinter der ${e.wo}`, sag: 'Die Krabbe hat sich zu gut versteckt.' },
    },
    krake: {
      titel: 'Der Riesen-Krake!', icon: '🌊',
      start(e) { e.max = e.hp = Math.max(8, Math.min(60, Math.round(api.aktive(5).length * 2.2))); e.dabei = new Map(); e.worte = misch(['paddel', 'segel', 'anker', 'netz', 'boje', 'ruder', 'welle']); return 'Achtung, ein Riesen-Krake! Schreibt das Wort von der Tafel, jedes Mal verliert er Kraft. Das Wort wechselt ständig!'; },
      wort: e => e.worte[Math.floor(alt(e) / 10) % e.worte.length],
      kommentar(e, p, t) { const i = Math.floor(alt(e) / 10), ok = [e.worte[i % 7], alt(e) % 10 < 4 ? e.worte[(i + 6) % 7] : null].some(w => w && normal(t).includes(w)); if (!ok) return; if (!oft(e, p, 1500)) { e.hp--; e.dabei.set(p.id, p); if (e.hp <= 0) e.frueh = true; } return true; },
      anzeige: e => ({ text: `Schreib jetzt: „${DEFS.krake.wort(e).toUpperCase()}“!`, balken: [{ name: '🌊 Kraft des Kraken', wert: Math.max(0, e.hp), max: e.max, farbe: ROT }] }),
      ende(e) { if (e.hp <= 0) { alle(e.dabei.values(), 20); return { text: `Der Krake taucht ab! ${leute(e.dabei.size)} bekommen je 20 🪙`, sag: 'Geschafft, der Krake taucht ab!', gut: true }; } alle(e.dabei.values(), 5, { trost: true }); return { text: 'Der Krake war zu stark. Trostpreis: je 5 🪙', sag: 'Puh, der Krake war zu stark. Nächstes Mal kriegen wir ihn!' }; },
    },
    wortkette: {
      titel: 'Wort-Kette', icon: '⚓',
      start(e) { e.w = zufall(['Strand', 'Insel', 'Palme', 'Boot', 'Sonne', 'Ananas']); e.n = 0; e.alt = new Set([e.w.toLowerCase()]); e.dabei = new Map(); e.letzter = null; return 'Wort-Kette! Schreibt ein Wort, das mit dem letzten Buchstaben des vorigen Wortes anfängt!'; },
      kommentar(e, p, t) { if (!/^[a-zäöüß]{3,14}$/.test(t) || t[0] !== e.w.at(-1).toLowerCase().replace('ß', 's')) return; if (e.letzter === p.id || e.alt.has(t) || anstoessig(t)) return true; e.alt.add(t); e.w = t[0].toUpperCase() + t.slice(1); e.letzter = p.id; e.n++; e.dabei.set(p.id, p); api.belohne(p, 8); return true; },
      anzeige: e => ({ text: `${e.w} → Schreib ein Wort mit „${e.w.at(-1).toUpperCase()}“ am Anfang!`, rennen: [{ name: 'Kette', wert: Math.min(15, e.n), max: 15 }] }),
      ende: e => e.n ? { text: `Eure Kette hat ${e.n} ${e.n === 1 ? 'Wort' : 'Wörter'}!`, sag: 'Was für eine Kette!', gut: true } : { text: 'Die Kette ist gerissen …', sag: 'Schade, die Kette ist gerissen.' },
    },
    ampelrennen: {
      titel: 'Rot oder Grün', icon: '🟢',
      start(e) { e.gruen = true; e.wechsel = Date.now() + 14000; e.rotSeit = 0; e.s = new Map(); return 'Rot oder Grün! Bei Grün schreibt ihr lauf und geht einen Schritt vor. Bei Rot schön still sein, sonst geht es zurück an den Start!'; },
      tick(e) { if (Date.now() < e.wechsel) return; e.gruen = !e.gruen; if (!e.gruen) e.rotSeit = Date.now(); e.wechsel = Date.now() + (e.gruen ? 9000 : 6500) + Math.random() * 2500; api.sag(e.gruen ? 'Grün!' : 'Rot! Stopp!', 0); api.zustand(); },
      kommentar(e, p, t) { if (!/^lau+f+|^lauf/.test(t)) return; const x = e.s.get(p.id) || { p, n: 0 }; e.s.set(p.id, x); if (e.gruen) { if (!oft(e, p, 1500)) x.n++; if (x.n >= 7) { e.held = p; e.frueh = true; } } else if (Date.now() - e.rotSeit > 4000) x.n = 0; return true; },
      anzeige: e => ({ text: e.gruen ? 'GRÜN! Schreib „lauf“, so schnell du kannst!' : 'ROT! Nichts schreiben, sonst zurück zum Start!', rennen: [...e.s.values()].sort((a, b) => b.n - a.n).slice(0, 4).map(x => ({ name: x.p.name, wert: x.n, max: 7 })).concat(e.s.size ? [] : [{ name: 'Start', wert: 0, max: 7 }]) }),
      ende(e) { const top = e.held ? { p: e.held } : [...e.s.values()].sort((a, b) => b.n - a.n)[0]; if (!top || (!e.held && !top.n)) return { text: 'Keiner ist losgelaufen …', sag: 'Heute wollte keiner laufen.' }; api.belohne(top.p, 45); [...e.s.values()].forEach(x => x.p !== top.p && api.belohne(x.p, 5, { trost: true })); return { text: `${top.p.name} gewinnt das Rennen! +45 🪙`, sag: 'Zieleinlauf!', gut: true, id: top.p.id }; },
    },
    wettangeln: {
      titel: 'Wett-Angeln', icon: '🐠',
      start(e) { e.f = {}; e.letzte = null; return 'Wett-Angeln! Schreibt angeln und schaut, was anbeißt. Ihr dürft immer wieder auswerfen, der schwerste Fang gewinnt!'; },
      kommentar(e, p, t) { if (!/^ang(el|le)/.test(t)) return; if (oft(e, p, 4000)) return true; const [n, a, b] = zufall([['einen alten Schuh', .3, 1], ['eine Sardine', .1, .3], ['eine Krabbe', .4, 2], ['einen Thunfisch', 20, 90], ['eine Makrele', .5, 2.5], ['einen Lachs', 4, 15], ['einen Kugelfisch', 1, 6], ['einen Schwertfisch', 40, 160]]), kg = Math.round((a + Math.random() * (b - a)) * 10) / 10; e.letzte = [p, n, kg]; if (!(e.f[p.id]?.kg >= kg)) e.f[p.id] = { p, n, kg }; return true; },
      anzeige: e => { const top = Object.values(e.f).sort((a, b) => b.kg - a.kg).slice(0, 3); return { text: e.letzte ? `Schreib „angeln“! ${e.letzte[0].name} fängt ${e.letzte[1]}` : 'Schreib „angeln“ und wirf deine Angel aus!', balken: top.map((x, i) => ({ name: `🐠 ${x.p.name}`, wert: x.kg, max: Math.max(1, top[0].kg), farbe: [GELB, BLAU, GRUEN][i] })) }; },
      ende(e) { const top = Object.values(e.f).sort((a, b) => b.kg - a.kg); if (!top.length) return { text: 'Keiner hat geangelt …', sag: 'Die Fische hatten heute Ruhe.' }; api.belohne(top[0].p, 40); top.slice(1).forEach(x => api.belohne(x.p, 5, { trost: true })); return { text: `${top[0].p.name} fängt ${top[0].n} mit ${String(top[0].kg).replace('.', ',')} kg! +40 🪙`, sag: 'Was für ein Fang!', gut: true, id: top[0].p.id }; },
    },
    teilenklauen: {
      titel: 'Teilen oder klauen?', icon: '💎',
      start(e) { e.w = {}; return 'Teilen oder klauen? Schreibt teilen oder klauen. Klauer bekommen mehr, aber wenn zu viele klauen, gehen alle leer aus!'; },
      kommentar(e, p, t) { const w = /teil/.test(t) ? 'teilen' : /klau/.test(t) ? 'klauen' : null; if (!w) return; e.w[p.id] = w; return true; },
      anzeige: e => ({ text: `Schreib „teilen“ oder „klauen“! (${Object.keys(e.w).length} dabei)`, kacheln: { spalten: 2, l: [{ s: 'teilen', f: GRUEN, k: '15 🪙' }, { s: 'klauen', f: ROT, k: '30 🪙' }] } }),
      ende(e) { const l = Object.entries(e.w), k = l.filter(([, w]) => w === 'klauen'); if (!l.length) return { text: 'Der Schatz bleibt liegen …', sag: 'Da hat sich keiner getraut.' }; if (k.length * 3 > l.length) return { text: `${k.length} von ${l.length} wollten klauen. Alle gehen leer aus!`, sag: 'Zu viele Klauer! Alle gehen leer aus.' }; l.forEach(([id, w]) => api.belohne(api.spieler(id), w === 'klauen' ? 30 : 15)); return { text: `Es hat geklappt! Teiler je 15 🪙, Klauer je 30 🪙 (${k.length})`, sag: 'Es hat geklappt, der Schatz gehört euch!', gut: true }; },
    },
    letztezahl: {
      titel: 'Die letzte Zahl', icon: '🎲',
      start(e) { e.w = {}; e.da = Array.from({ length: 10 }, (_, i) => i + 1); e.folge = misch(e.da); e.naechste = Date.now() + 20000; return 'Die letzte Zahl! Schreibt eine Zahl von eins bis zehn. Dann fliegt eine nach der anderen raus, die letzte gewinnt!'; },
      kommentar(e, p, t) { if (!/^(10|[1-9])$/.test(t)) return; if (e.da.length === 10) e.w[p.id] = +t; return true; },
      tick(e) { if (Date.now() < e.naechste || e.da.length < 2) return; const z = e.folge.pop(); e.da = e.da.filter(x => x !== z); e.naechste = Date.now() + (e.da.length > 4 ? 3000 : 4500); if (e.da.length === 9) api.sag('Zahlen gesperrt! Jetzt fliegen sie raus!', 0); if (e.da.length === 1) e.frueh = true; api.zustand(); },
      anzeige: e => { const n = z => Object.values(e.w).filter(x => x === z).length; return { text: e.da.length === 10 ? `Schreib eine Zahl von 1 bis 10! (${Object.keys(e.w).length} dabei)` : `Noch ${e.da.length} Zahlen im Rennen … Daumen drücken!`, kacheln: { spalten: 10, l: Array.from({ length: 10 }, (_, i) => ({ s: String(i + 1), f: e.da.includes(i + 1) ? (n(i + 1) ? GELB : WEISS) : GRAU })) } }; },
      ende(e) { const z = e.da[0], g = Object.entries(e.w).filter(([, x]) => x === z).map(([id]) => api.spieler(id)); alle(g, 40); return { text: g.length ? `Die ${z} bleibt übrig! ${leute(g.length)} mit je 40 🪙` : `Die ${z} bleibt übrig. Die hatte keiner!`, sag: g.length ? 'Die letzte Zahl steht fest!' : 'Die letzte Zahl hatte diesmal keiner.', gut: g.length > 0, id: g[0]?.id }; },
    },
    bilderjagd: {
      titel: 'Bilder-Jagd', icon: '⭐',
      start(e) { e.l = misch(DINGE).slice(0, 7); e.i = 0; e.wer = []; e.pkt = {}; e.naechste = Date.now() + 13000; return 'Bilder-Jagd! Schreibt ganz schnell, was ihr auf dem gelben Feld seht. Alle paar Sekunden kommt ein neues Bild!'; },
      weiter(e) { e.i++; e.wer = []; e.naechste = Date.now() + 8500; if (e.i > 6) { e.i = 6; e.frueh = true; } api.zustand(); },
      tick(e) { if (Date.now() > e.naechste) DEFS.bilderjagd.weiter(e); },
      kommentar(e, p, t) { if (!istDing(t, e.l[e.i])) return DINGE.some(d => istDing(t, d)) || undefined; if (!e.wer.includes(p.id) && e.wer.length < 5) { e.wer.push(p.id); e.pkt[p.id] = (e.pkt[p.id] || 0) + 1; api.belohne(p, 8); } return true; },
      anzeige: e => ({ text: `Was ist auf dem gelben Feld? Schreib es! (${e.i + 1}/7)`, kacheln: { spalten: 7, l: e.l.map(([s], i) => i < e.i ? { s, f: GRAU } : i === e.i ? { s, f: GELB } : { s: '?', f: WEISS }) } }),
      ende(e) { const top = Object.entries(e.pkt).sort((a, b) => b[1] - a[1])[0]; if (!top) return { text: 'Kein Bild erkannt …', sag: 'Die Bilder waren wohl zu schnell.' }; const p = api.spieler(top[0]); return { text: `${p.name} hat ${top[1]} ${top[1] === 1 ? 'Bild' : 'Bilder'} erkannt!`, sag: 'Schnelle Augen, schnelle Finger!', gut: true, id: p.id }; },
    },
  };
  // Zwischenrufe: sagen vor allem, was man schreiben muss
  const LIVE = {
    wortrettung: () => ['Schreibt einen einzelnen Buchstaben!', 'Wer das Wort schon kennt: ganz ausschreiben!'],
    heissekokos: () => ['Schnell, schreibt wirf!', 'Weg mit der Kokosnuss! Schreibt wirf!'],
    scheresteinpapier: () => ['Schreibt schere, stein oder papier!', 'Was nehmt ihr jetzt? Schere, Stein oder Papier?'],
    glasbruecke: () => ['Schreibt links oder rechts!'],
    merkspiel: e => e.gesagt ? ['Was lag da? Schreibt es in den Chat!'] : ['Gut hinschauen und merken!'],
    tresorcode: () => ['Drei Ziffern von eins bis sechs, einfach in den Chat!', 'Grüne Ziffern stimmen schon. Ratet die anderen!'],
    krabbenversteck: () => ['Schreibt eine Zahl von eins bis neun!', 'Graue Felder sind leer. Probiert ein anderes!'],
    krake: () => ['Schaut auf die Tafel und schreibt das Wort!', 'Weiter so, alle zusammen gegen den Kraken!'],
    wortkette: () => ['Der letzte Buchstabe zählt! Schreibt ein neues Wort!', 'Schreibt das nächste Wort in den Chat!'],
    ampelrennen: e => e.gruen ? ['Schreibt lauf!'] : null,
    wettangeln: () => ['Schreibt angeln, ihr dürft immer wieder!', 'Da geht noch ein größerer Fisch! Schreibt angeln!'],
    teilenklauen: () => ['Schreibt teilen oder klauen!'],
    letztezahl: e => e.da.length === 10 ? ['Schreibt eine Zahl von eins bis zehn!'] : ['Ist eure Zahl noch dabei?'],
    bilderjagd: () => ['Was seht ihr auf dem gelben Feld? Schnell schreiben!'],
  };
  const PREIS = {
    wortrettung: 'Jeder richtige Buchstabe bringt zehn Muschel-Taler.', heissekokos: 'Alle, die trocken bleiben, bekommen fünfzehn Muschel-Taler.', scheresteinpapier: 'Jeder Sieg gegen mich bringt fünfzehn Muschel-Taler.',
    glasbruecke: 'Wer drüben ankommt, bekommt vierzig Muschel-Taler.', merkspiel: 'Die ersten fünf bekommen fünfundzwanzig Muschel-Taler.', tresorcode: 'Jede richtige Ziffer bringt zwanzig Muschel-Taler.',
    krabbenversteck: 'Jede gefundene Krabbe bringt fünfundzwanzig Muschel-Taler.', krake: 'Besiegt ihr ihn, bekommen alle Helfer zwanzig Muschel-Taler.', wortkette: 'Jedes neue Wort bringt acht Muschel-Taler.',
    ampelrennen: 'Der Sieger bekommt fünfundvierzig Muschel-Taler.', wettangeln: 'Der schwerste Fang bringt vierzig Muschel-Taler.', teilenklauen: 'Teilen bringt fünfzehn, klauen dreißig Muschel-Taler.',
    letztezahl: 'Die letzte Zahl bringt vierzig Muschel-Taler.', bilderjagd: 'Jedes erkannte Bild bringt acht Muschel-Taler.',
  };
  return { DEFS, LIVE, PREIS };
}
