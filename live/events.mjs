// Muschel-Tal LIVE – Überraschungs-Events (alle 5 Minuten) und Geschenk-Shows.
// Alle Events laufen komplett im Stream: mitmachen per Like oder Kommentar, niemand muss den Stream verlassen.
// Verlosungen sind nie an Geschenke gebunden (TikTok-Regeln).

import { normal } from './filter.mjs';
import { neueSpiele } from './spiele.mjs';
import { fehler, gemeint, alsZiffer } from './aehnlich.mjs';
// Wort vergleichen: ähnlich geschriebene Wörter zählen auch (siehe aehnlich.mjs)
const wortGleich = (text, wort) => { const a = normal(text); return !!a && (a.includes(normal(wort)) || fehler(text, wort) < 9); };
// Feste Antwortwörter der Events: „recht“ → „rechts“, „muschle“ → „muschel“, „drei“ → „3“
const FARBEN = ['blau', 'gelb', 'grün', 'orange', 'lila'], DING = ['muschel', 'palme', 'krabbe', 'stern', 'sonne', 'kokos', 'ananas', 'krone', 'fisch', 'anker', 'melone'];
const VOKABEL = { krabbenrennen: ['blau', 'gelb', 'grün'], teamduell: ['muschel', 'kokos'], cocktail: ['mango', 'kokos', 'ananas'], blumen: ['blumen', 'blume'], volleyball: ['links', 'rechts'], surfcontest: ['surfen'], kokoswurf: ['wurf', 'wirf'],
  moewenalarm: ['fang', 'fangen'], sternschnuppe: ['wunsch'], inselfoto: ['cheese'], tauziehen: ['seestern', 'muschel'], ahoiruf: ['ahoi'], sandburg: ['sand'], wuerfeln: ['würfel', 'würfeln'], regenbogen: FARBEN, hausparty: ['party'], inselgruss: ['moin', 'hallo', 'servus', 'ahoi'],
  wahrfalsch: ['wahr', 'falsch', 'stimmt', 'nein'], inselfarbe: ['blau', 'grün'], sonnencreme: ['creme', 'sonnencreme'], gluecksmuschel: ['muschel'], bootsrennen: ['segel', 'motor'], hoeherniedriger: ['höher', 'niedriger', 'tiefer'], reaktion: ['jetzt'], kompliment: ['schön', 'super', 'toll'],
  heissekokos: ['werfen', 'wirf'], scheresteinpapier: ['schere', 'stein', 'papier'], glasbruecke: ['links', 'rechts'], merkspiel: DING, bilderjagd: DING, krake: e => e.worte, papagei: e => [e.satz], ampelrennen: ['laufen', 'lauf'], wettangeln: ['angeln', 'angel'], teilenklauen: ['teilen', 'klauen'],
  minderheit: e => e.o, wortrettung: e => [e.wort.toLowerCase()], strandquiz: e => e.f[1] };
export function korrigiert(e, t) {
  const s = String(t).trim(); if (!e || !s || s.split(/\s+/).length > 2) return null;
  let l = VOKABEL[e.id]; if (typeof l === 'function') l = l(e); const w = Array.isArray(l) ? gemeint(s, l) || s.split(/\s+/).map(x => gemeint(x, l)).find(Boolean) : null;
  if (e.id === 'strandquiz') { const i = e.f[1].findIndex(o => normal(o) ? o === w : o === s); return i < 0 ? null : 'abc'[i]; }
  return w ? w.toLowerCase() : alsZiffer(s);
}
// Kopfrechnen für Jugendliche: zwei Schritte, Quadrate, Prozente, Klammern, Teilen
export function kopfAufgabe() {
  const r = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), a = r(3, 9), b = r(12, 19), c = r(5, 29);
  return zufall([() => [`${b} × ${a}`, a * b], () => [`${a} × ${c} + ${b}`, a * c + b], () => [`${b}²`, b * b], () => { const p = zufall([5, 15, 20, 25, 30, 75]), n = r(2, 12) * 20; return [`${p} % von ${n}`, p * n / 100]; },
    () => [`(${b} + ${c}) × ${a}`, (b + c) * a], () => [`${a * b} : ${a}`, b], () => [`${b * 10 + a} − ${c * 3}`, b * 10 + a - c * 3], () => [`${b} × ${a} − ${c}`, a * b - c]])();
}
const zufall = a => a[Math.floor(Math.random() * a.length)];
const klemme = (x, a, b) => Math.max(a, Math.min(b, x));
// Wer ohne Team liked, kommt ins Team mit den wenigsten Mitgliedern
const kleinstes = (wahl, teams) => { const z = Object.fromEntries(teams.map(t => [t, 0])); Object.values(wahl).forEach(t => z[t]++); return teams.sort((a, b) => z[a] - z[b])[0]; };
// Einzahl/Mehrzahl: anz(1,'Fan bekommt','Fans bekommen') → „1 Fan bekommt“
const anz = (n, ein, mehr) => n === 1 ? `1 ${ein}` : `${n} ${mehr}`;
// Like-Ziel: ca. 80 % des normalen Like-Tempos über die Event-Dauer – schaffbar, wenn alle mitmachen
const likeZiel = (rate, sek, min) => klemme(Math.round(rate * sek / 60 * .8 / 10) * 10, min, 50000);
const zahl = n => Math.round(n).toLocaleString('de-DE');

// TikTok-Regeln: Events, bei denen Likes etwas bringen (Ziel erreichen, Team gewinnen, Belohnung), laufen nicht mehr.
// Es bleiben nur Chat-Spiele (Antworten, Raten, Abstimmen) und Überraschungen.
const LIKE_EVENTS = new Set(['sturmflut', 'strandparty', 'ballons', 'eiswagen',
  'likerekord', 'leuchtturm', 'nachbarhilfe', 'inselkoenig', 'piratenschatz', 'bootsrennen', 'muschelregen', 'bauturbo', 'happyhour']);
const punkt = (e, p) => { e.zp ||= {}; if (Date.now() - (e.zp[p.id] || 0) < 3000) return false; e.zp[p.id] = Date.now(); return true; };
const grossKlein = t => t.charAt(0).toUpperCase() + t.slice(1);
const namenListeTxt = l => l.length <= 1 ? (l[0] || '') : l.slice(0, -1).join(', ') + ' und ' + l[l.length - 1];
// Quiz-Baukasten: Frage zeigen, die ersten drei richtigen Antworten gewinnen (40/25/15)
const SCHWER = ['HORIZONT', 'KOMPASS', 'SEGELBOOT', 'VULKAN', 'ABENTEUER', 'GEZEITEN', 'TREIBHOLZ', 'LEUCHTTURM', 'FLASCHENPOST', 'KAPUZE', 'GEWITTER', 'KORALLE'];
function quizEvent(id, titel, icon, intro, fragen, frageText, zeigen = false) {   // zeigen: Rätsel steht nur auf dem Bildschirm (nicht vorlesbar)
  return { [id]: {
    titel, icon, dauer: 45,
    start(e) { e.f = zufall(fragen); e.sieger = []; return zeigen ? `${intro.split('!')[0]}! Schaut auf den Bildschirm. Die ersten drei Richtigen gewinnen!` : `${intro} ${frageText(e.f)} Die ersten drei gewinnen!`; },
    kommentar(e, p, t) { if (/^\d+$/.test(e.f[1]) ? t.trim() !== e.f[1] : !wortGleich(t, e.f[1]) || t.length > e.f[1].length + 10) return; if (!e.sieger.includes(p) && e.sieger.length < 3) { e.sieger.push(p); quizEvent.api.belohne(p, [40, 25, 15][e.sieger.length - 1]); if (e.sieger.length >= 3) e.frueh = true; } return true; },
    anzeige: e => ({ text: `${(intro.split('! ')[1] || intro)} ${frageText(e.f)}  (${e.sieger.length}/3)` }),
    ende: e => e.sieger.length ? { text: `Richtig: ${e.f[1]}! Am schnellsten: ${e.sieger.map(p => p.name).join(', ')}`, sag: `Richtig! Am schnellsten war ${quizEvent.api.name(e.sieger[0])}!`, gut: true, id: e.sieger[0].id } : { text: `Lösung: ${e.f[1]}`, sag: 'Diesmal hatte es niemand.' },
  } };
}
export function macheEvents(api) {
  quizEvent.api = api;
  const { CFG } = api;
  const MIN = (CFG.events?.alleMinuten ?? 5) * 60000;
  let ev = null, ergebnis = null, naechstes = Date.now() + (api.test ? 25000 : MIN), verlauf = [];

  const DEFS = {
    sturmflut: {
      titel: 'Sturmflut!', icon: '🌊', dauer: 60,
      start(e) { e.ziel = likeZiel(api.likeRate(), 60, 100); e.stand = 0; e.dabei = new Set();
        return `Achtung, Sturmflut! Liked zusammen ${zahl(e.ziel)} mal in 60 Sekunden, damit der Deich hält!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); if (e.stand >= e.ziel) e.frueh = true; },
      anzeige: e => ({ text: `Liked gemeinsam – der Deich muss halten!`, balken: [{ name: '🧱 Deich', wert: e.stand, max: e.ziel, farbe: '#3fa0e8' }] }),
      ende(e) {
        if (e.stand >= e.ziel) { e.dabei.forEach(p => api.belohne(p, 20)); return { text: `Der Deich hält! 🌈 Alle Helfer bekommen 20 🪙`, sag: `Geschafft! Der Deich hält! Alle Helfer bekommen 20 Muschel-Taler.`, gut: true }; }
        return { text: `Die Flut war zu stark … nächstes Mal schaffen wir das!`, sag: `Oh nein, die Flut war zu stark. Nächstes Mal schaffen wir das!` };
      },
    },
    gluecksrad: {
      titel: 'Muschel-Glücksrad', icon: '🎡', dauer: 16, moeglich: () => api.aktive(10).length >= 2,
      start(e) {
        const kand = api.aktive(10); e.namen = kand.slice(0, 40).map(p => p.name);
        e.gewinner = zufall(kand); e.preis = zufall([{ t: '150 Muschel-Taler', m: 150 }, { t: '300 Muschel-Taler', m: 300 }, { t: 'ein goldenes Dach', farbe: '#E0B43A', m: 50 }, { t: 'einen Pool', anbau: 'pool', m: 150 }, { t: '500 Muschel-Taler', m: 500 }]);
        return `Das Muschel-Glücksrad dreht sich! Alle, die gerade aktiv sind, sind im Lostopf.`;
      },
      anzeige: e => ({ text: 'Im Lostopf: alle, die in den letzten 10 Min. mitgespielt haben', rad: { namen: e.namen, gewinner: e.gewinner.name } }),
      ende(e) { api.belohne(e.gewinner, e.preis.m, e.preis); return { text: `${e.gewinner.name} gewinnt ${e.preis.t}! 🎉`, sag: `${api.name(e.gewinner)} gewinnt ${e.preis.t}! Glückwunsch!`, gut: true, id: e.gewinner.id }; },
    },
    krabbenrennen: {
      titel: 'Krabbenrennen', icon: '🦀', dauer: 60,
      start(e) { e.teams = { rot: 0, blau: 0, gelb: 0, gruen: 0 }; e.wahl = {}; e.ziel = 30;
        return `Krabbenrennen! Schreibt rot, blau, gelb oder grün, immer wieder! Jeder Kommentar bringt eure Krabbe ein Stück weiter!`; },
      kommentar(e, p, t) { const m = { rot: 'rot', blau: 'blau', gelb: 'gelb', grün: 'gruen', gruen: 'gruen' }[t]; if (m) { e.wahl[p.id] = m; if (punkt(e, p)) { e.teams[m]++; if (e.teams[m] >= e.ziel) e.frueh = true; } return true; } },
      anzeige: e => ({ text: 'rot · blau · gelb · grün schreiben – jeder Kommentar = 1 Schritt!', rennen: Object.entries(e.teams).map(([k, v]) => ({ name: k, wert: v, max: e.ziel })) }),
      ende(e) {
        const [sieger, w] = Object.entries(e.teams).sort((a, b) => b[1] - a[1])[0];
        if (!w) return { text: 'Keine Krabbe ist losgelaufen …', sag: 'Die Krabben haben sich nicht bewegt. Nächstes Mal!' };
        const fans = Object.entries(e.wahl).filter(([, t]) => t === sieger).map(([id]) => api.spieler(id)); fans.forEach(p => api.belohne(p, 25));
        const nm = { rot: 'Rot', blau: 'Blau', gelb: 'Gelb', gruen: 'Grün' }[sieger];
        return { text: `Team ${nm} gewinnt! ${anz(fans.length, 'Fan bekommt', 'Fans bekommen')} 25 🪙`, sag: `Team ${nm} gewinnt das Krabbenrennen!`, gut: true };
      },
    },
    teamduell: {
      titel: 'Team-Duell', icon: '⚔️', dauer: 75,
      start(e) { e.t = { muschel: 0, kokos: 0 }; e.wahl = {}; return `Team-Duell! Schreibt muschel oder kokos, immer wieder! Jeder Kommentar ist ein Punkt für euer Team!`; },
      kommentar(e, p, t) { const m = /mu?sch?e?l|🐚/.test(t) ? 'muschel' : /k[oa]k[oa]s|🥥/.test(t) ? 'kokos' : null; if (m) { e.wahl[p.id] = m; if (punkt(e, p)) e.t[m]++; return true; } },
      anzeige: e => { const m = Math.max(10, e.t.muschel + e.t.kokos); return { text: '„muschel“ oder „kokos“ schreiben – jeder Kommentar = 1 Punkt!', balken: [{ name: '🐚 Team Muschel', wert: e.t.muschel, max: m, farbe: '#ff8fb8' }, { name: '🥥 Team Kokos', wert: e.t.kokos, max: m, farbe: '#b07a45' }] }; },
      ende(e) {
        if (e.t.muschel === e.t.kokos) return { text: 'Unentschieden!', sag: 'Unentschieden! Was für ein Duell.' };
        const s = e.t.muschel > e.t.kokos ? 'muschel' : 'kokos'; const fans = Object.entries(e.wahl).filter(([, t]) => t === s).map(([id]) => api.spieler(id)); fans.forEach(p => api.belohne(p, 30));
        return { text: `Team ${s === 'muschel' ? '🐚 Muschel' : '🥥 Kokos'} gewinnt! Jeder im Team bekommt 30 🪙`, sag: `Team ${s === 'muschel' ? 'Muschel' : 'Kokos'} gewinnt das Duell!`, gut: true };
      },
    },
    hausbesuch: {
      titel: 'Hausbesuch', icon: '🏠', dauer: 22, moeglich: () => api.aktive(15).length > 0,
      start(e) { e.p = zufall(api.aktive(15)); api.belohne(e.p, 25); api.sende({ typ: 'kamera', id: e.p.id, ms: 20000 });
        const st = CFG.stufen[e.p.stufe].name, an = e.p.anbauten.map(a => CFG.anbauten[a]?.name).filter(Boolean);
        return `Hausbesuch! Wir schauen bei ${api.name(e.p)} vorbei. ${api.artikel(st)}${an.length ? ' mit ' + an.join(' und ') : ''}. Schön hier! Dafür gibt's 25 Muschel-Taler.`; },
      anzeige: e => ({ text: `Zu Besuch bei ${e.p.name} · +25 🪙` }),
      ende: e => ({ text: `Danke für den Besuch bei ${e.p.name}!` }),
    },
    muschelregen: {
      titel: 'Muschelregen', icon: '✨', dauer: 60, faktor: 2,
      start() { return 'Muschelregen! Eine Minute lang zählt jedes Like doppelt für euer Haus!'; },
      anzeige: () => ({ text: 'Jedes Like zählt doppelt für dein Haus!' }),
      ende: () => ({ text: 'Der Muschelregen ist vorbei.' }),
    },
    zahlenraten: {
      titel: 'Zahlenraten', icon: '🔢', dauer: 60,
      start(e) { e.zahl = 1 + Math.floor(Math.random() * 100); e.tipps = new Map(); return 'Zahlenraten! Ich denke an eine Zahl zwischen 1 und 100. Wer sie errät, gewinnt 100 Muschel-Taler!'; },
      kommentar(e, p, t) { if (/^\d{1,3}$/.test(t)) { const z = +t; if (z < 1 || z > 100) return true; if (!e.tipps.has(p.id)) e.tipps.set(p.id, z); if (z === e.zahl && !e.treffer) { e.treffer = p; e.frueh = true; } else e.hinweis = z < e.zahl ? `${z} ist zu klein ⬆️` : `${z} ist zu groß ⬇️`; return true; } },
      anzeige: e => ({ text: `Zahl zwischen 1 und 100 schreiben!${e.hinweis ? '  ' + e.hinweis : ''}` }),
      ende(e) {
        if (e.treffer) { api.belohne(e.treffer, 100); return { text: `${e.treffer.name} hat die ${e.zahl} erraten! +100 🪙`, sag: `${api.name(e.treffer)} hat die ${e.zahl} erraten!`, gut: true, id: e.treffer.id }; }
        let best = null, d = 1e9; e.tipps.forEach((z, id) => { if (Math.abs(z - e.zahl) < d) { d = Math.abs(z - e.zahl); best = id; } });
        if (!best) return { text: `Die Zahl war ${e.zahl}.`, sag: `Die Zahl war ${e.zahl}.` };
        const p = api.spieler(best); api.belohne(p, 50); return { text: `Die Zahl war ${e.zahl} – am nächsten dran: ${p.name} (+50 🪙)`, sag: `Die Zahl war ${e.zahl}. Am nächsten dran war ${api.name(p)}!`, gut: true, id: p.id };
      },
    },
    strandparty: {
      titel: 'Strandparty', icon: '🎉', dauer: 60,
      start(e) { e.ziel = likeZiel(api.likeRate(), 60, 100); e.stand = 0; e.dabei = new Set(); return `Strandparty! Liked die Stimmung auf ${zahl(e.ziel)}, dann gibt's ein Feuerwerk!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); if (e.stand >= e.ziel && !e.boom) { e.boom = true; api.sende({ typ: 'feuerwerk' }); api.sag('Die Party kocht! Feuerwerk!', 0); } },
      anzeige: e => ({ text: 'Liken = Stimmung! Bei vollem Balken: Feuerwerk', balken: [{ name: '🔊 Stimmung', wert: e.stand, max: e.ziel, farbe: '#ff6fa3' }], extra: { party: true } }),
      ende(e) { if (e.boom) { e.dabei.forEach(p => api.belohne(p, 15)); return { text: `Mega Party! Alle Feiernden bekommen 15 🪙`, sag: 'Was für eine Party! Alle Feiernden bekommen 15 Muschel-Taler.', gut: true }; } return { text: 'Die Party war ein bisschen ruhig …', sag: 'Die Party war heute eher gemütlich.' }; },
    },
    moewenalarm: {
      titel: 'Möwenalarm!', icon: '🐦', dauer: 45,
      start(e) { e.faenger = []; return 'Möwenalarm! Eine Möwe klaut Muscheln vom Strand! Die ersten fünf, die fang schreiben, holen sie zurück!'; },
      kommentar(e, p, t) { if (/fang/.test(t) && !e.faenger.includes(p) && e.faenger.length < 5) { e.faenger.push(p); api.belohne(p, 20); if (e.faenger.length >= 5) e.frueh = true; return true; } },
      anzeige: e => ({ text: `Schreib „fang“! (${e.faenger.length}/5 gefangen)`, extra: { moewe: true } }),
      ende: e => ({ text: e.faenger.length ? `Gefangen von ${e.faenger.map(p => p.name).join(', ')}` : 'Die Möwe ist entkommen!', sag: e.faenger.length ? 'Die Muscheln sind zurück!' : 'Die Möwe ist entkommen!', gut: e.faenger.length > 0 }),
    },
    bauturbo: {
      titel: 'Bau-Turbo', icon: '⚡', dauer: 45, faktor: 3,
      start() { return 'Bau-Turbo! Eine Minute lang zählt jedes Like dreifach für euer Haus!'; },
      anzeige: () => ({ text: 'Jedes Like zählt dreifach für dein Haus!' }),
      ende: () => ({ text: 'Bau-Turbo vorbei – die Krabben machen Pause.' }),
    },
    sternschnuppe: {
      titel: 'Sternschnuppe', icon: '🌠', dauer: 40,
      start(e) { e.wuensche = new Set(); return 'Eine Sternschnuppe! Schreibt wunsch, und einer von euch bekommt einen Anbau geschenkt!'; },
      kommentar(e, p, t) { if (/wunsch/.test(t)) { e.wuensche.add(p); return true; } },
      anzeige: e => ({ text: `Schreib „wunsch“! (${e.wuensche.size} Wünsche)`, extra: { stern: true } }),
      ende(e) {
        if (!e.wuensche.size) return { text: 'Niemand hat sich etwas gewünscht …' };
        const p = zufall([...e.wuensche]), frei = Object.keys(CFG.anbauten).filter(a => !p.anbauten.includes(a));
        const a = frei.length ? zufall(frei) : null; api.belohne(p, 60, a ? { anbau: a, frei: true } : null);
        return { text: `${p.name}s Wunsch geht in Erfüllung: ${a ? CFG.anbauten[a].name : '60 Muschel-Taler'}!`, sag: `Der Wunsch von ${api.name(p)} geht in Erfüllung!`, gut: true, id: p.id };
      },
    },
    // ======================= 15 weitere Events =======================
    wortjagd: {
      titel: 'Wortjagd', icon: '⌨️', dauer: 45,
      start(e) { e.wort = zufall(['SONNENUNTERGANG', 'FLASCHENPOST', 'STRANDSPAZIERGANG', 'PIRATENSCHIFF', 'RETTUNGSSCHWIMMER', 'WELLENREITER', 'KOKOSNUSSEIS', 'LEUCHTTURMWÄRTER', 'TAUCHERBRILLE', 'SCHATZSUCHE']); e.sieger = [];
        return `Wortjagd! Die ersten drei, die ${e.wort.toLowerCase()} schreiben, gewinnen!`; },
      kommentar(e, p, t) { if (wortGleich(t, e.wort) && !e.sieger.includes(p) && e.sieger.length < 3) { e.sieger.push(p); api.belohne(p, [40, 25, 15][e.sieger.length - 1]); if (e.sieger.length >= 3) e.frueh = true; return true; } },
      anzeige: e => ({ text: `Schreib so schnell du kannst: ${e.wort}  (${e.sieger.length}/3)` }),
      ende: e => e.sieger.length ? { text: `Am schnellsten: ${e.sieger.map(p => p.name).join(', ')}`, sag: `Am schnellsten war ${api.name(e.sieger[0])}!`, gut: true, id: e.sieger[0].id } : { text: 'Niemand war schnell genug …', sag: 'Diesmal war niemand schnell genug.' },
    },
    cocktail: {
      titel: 'Cocktail-Mix', icon: '🍹', dauer: 60,
      start(e) { e.w = {}; return 'Cocktail-Mix! Welche Zutat kommt in den Insel-Cocktail? Schreibt mango, kokos oder ananas!'; },
      kommentar(e, p, t) { const m = ['mango', 'kokos', 'ananas'].find(x => t.includes(x)); if (m) { e.w[p.id] = m; return true; } },
      anzeige: e => { const z = { mango: 0, kokos: 0, ananas: 0 }; Object.values(e.w).forEach(x => z[x]++); const m = Math.max(1, ...Object.values(z)); return { text: 'Schreib: mango, kokos oder ananas', balken: [['🥭 Mango', 'mango', '#ffb02e'], ['🥥 Kokos', 'kokos', '#b07a45'], ['🍍 Ananas', 'ananas', '#ffd23f']].map(([n, k, f]) => ({ name: n, wert: z[k], max: m, farbe: f })) }; },
      ende(e) { const z = { mango: 0, kokos: 0, ananas: 0 }; Object.values(e.w).forEach(x => z[x]++); const s = Object.keys(z).sort((a, b) => z[b] - z[a])[0];
        if (!z[s]) return { text: 'Der Cocktail bleibt leer …' };
        const fans = Object.entries(e.w).filter(([, x]) => x === s).map(([id]) => api.spieler(id)); fans.forEach(p => api.belohne(p, 15));
        const n = { mango: 'Mango', kokos: 'Kokos', ananas: 'Ananas' }[s]; return { text: `Heute gibt's ${n}-Cocktail! ${anz(fans.length, 'Fan bekommt', 'Fans bekommen')} 15 🪙`, sag: `Der Insel-Cocktail wird mit ${n} gemixt! Prost!`, gut: true }; },
    },
    ballons: {
      titel: 'Ballon-Platzen', icon: '🎈', dauer: 60,
      start(e) { e.schritt = Math.max(5, Math.round(likeZiel(api.likeRate(), 60, 60) / 12)); e.stand = 0; e.geplatzt = 0; e.wer = {}; return 'Ballon-Platzen! Jedes Mal, wenn ihr genug liked, platzt ein Ballon. Wer ihn zum Platzen bringt, bekommt 10 Muschel-Taler!'; },
      like(e, p, n) { e.stand += n; while (e.stand >= e.schritt && e.geplatzt < 12) { e.stand -= e.schritt; e.geplatzt++; e.wer[p.id] = (e.wer[p.id] || 0) + 1; api.belohne(p, 10); api.sende({ typ: 'ballonPlatzt', name: p.name }); } if (e.geplatzt >= 12) e.frueh = true; },
      anzeige: e => ({ text: `Liken lässt die Ballons platzen! ${e.geplatzt}/12 geplatzt`, balken: [{ name: '🎈 nächster Ballon', wert: e.stand, max: e.schritt, farbe: '#ff6fa3' }], extra: { ballons: 12 - e.geplatzt } }),
      ende: e => ({ text: `${e.geplatzt} Ballons geplatzt!`, sag: e.geplatzt >= 12 ? 'Alle Ballons sind geplatzt! Super!' : `${e.geplatzt} Ballons sind geplatzt.`, gut: e.geplatzt > 0 }),
    },
    blumen: {
      titel: 'Blumenwiese', icon: '🌺', dauer: 50,
      start(e) { e.p = new Set(); e.ziel = 25; return 'Wir pflanzen eine Blumenwiese! Jeder, der blume schreibt, pflanzt eine Blume. Bei 25 Blumen gibt es Muschel-Taler für alle!'; },
      kommentar(e, p, t) { if (/blum/.test(t)) { e.p.add(p); return true; } },
      anzeige: e => ({ text: 'Schreib „blume“ und pflanze eine Blume!', balken: [{ name: '🌺 Blumen', wert: e.p.size, max: e.ziel, farbe: '#ff8fb8' }], extra: { blumen: e.p.size } }),
      ende(e) { if (e.p.size >= e.ziel) { e.p.forEach(p => api.belohne(p, 15)); return { text: `${e.p.size} Blumen! Alle Gärtner bekommen 15 🪙`, sag: 'Was für eine schöne Blumenwiese!', gut: true }; } e.p.forEach(p => api.belohne(p, 5, { trost: true })); return { text: `${e.p.size} Blumen gepflanzt · je 5 🪙`, sag: `${e.p.size ? e.p.size : 'Keine'} Blumen sind gewachsen.`, gut: e.p.size > 0 }; },
    },
    emojiraetsel: {
      titel: 'Emoji-Rätsel', icon: '🧩', dauer: 60,
      start(e) { const r = zufall([['🌊 + 🐎', 'seepferdchen', 'Seepferdchen'], ['☀️ + 👓', 'sonnenbrille', 'Sonnenbrille'], ['🧊 + ⛰️', 'eisberg', 'Eisberg'], ['🔥 + ⛰️', 'vulkan', 'Vulkan'], ['🍾 + ✉️', 'flaschenpost', 'Flaschenpost'], ['💡 + 🗼', 'leuchtturm', 'Leuchtturm'], ['🖐️ + 👞', 'handschuh', 'Handschuh'], ['❄️ + 👨', 'schneemann', 'Schneemann'], ['🌧️ + 🏹', 'regenbogen', 'Regenbogen'], ['☀️ + 🌼', 'sonnenblume', 'Sonnenblume'], ['🦷 + 🩺', 'zahnarzt', 'Zahnarzt']]);
        e.bild = r[0]; e.loesung = r[1]; e.anzeigeLoesung = r[2]; return `Emoji-Rätsel! Welches Wort ist gemeint? Schreibt die Lösung in den Chat!`; },
      kommentar(e, p, t) { if (!e.sieger && wortGleich(t, e.loesung)) { e.sieger = p; e.frueh = true; api.belohne(p, 50); return true; } },
      anzeige: e => ({ text: `Was ist das?   ${e.bild}   → Lösung in den Chat schreiben!` }),
      ende: e => e.sieger ? { text: `${e.sieger.name} hat's: ${e.anzeigeLoesung}! +50 🪙`, sag: `Richtig! ${e.anzeigeLoesung}! ${api.name(e.sieger)} war am schnellsten.`, gut: true, id: e.sieger.id } : { text: `Die Lösung war: ${e.anzeigeLoesung}`, sag: `Die Lösung war ${e.anzeigeLoesung}.` },
    },
    volleyball: {
      titel: 'Beachvolleyball', icon: '🏐', dauer: 70,
      start(e) { e.t = { links: 0, rechts: 0 }; e.wahl = {}; return 'Beachvolleyball! Schreibt links oder rechts, immer wieder! Jeder Kommentar ist ein Ballwechsel für euer Team!'; },
      kommentar(e, p, t) { if (t.includes('links') || t.includes('rechts')) { const m = t.includes('links') ? 'links' : 'rechts'; e.wahl[p.id] = m; if (punkt(e, p)) e.t[m]++; return true; } },
      anzeige: e => { const m = Math.max(10, e.t.links + e.t.rechts); return { text: '„links“ oder „rechts“ schreiben – jeder Kommentar = 1 Punkt!', balken: [{ name: '⬅️ Team Links', wert: e.t.links, max: m, farbe: '#3fa0e8' }, { name: '➡️ Team Rechts', wert: e.t.rechts, max: m, farbe: '#ff8a2a' }] }; },
      ende(e) { if (e.t.links === e.t.rechts) return { text: 'Unentschieden – Satzball vertagt!', sag: 'Unentschieden!' }; const s = e.t.links > e.t.rechts ? 'links' : 'rechts'; const fans = Object.entries(e.wahl).filter(([, x]) => x === s).map(([id]) => api.spieler(id)); fans.forEach(p => api.belohne(p, 25)); return { text: `Team ${s === 'links' ? 'Links' : 'Rechts'} gewinnt! Je 25 🪙`, sag: `Punkt für Team ${s === 'links' ? 'Links' : 'Rechts'}!`, gut: true }; },
    },
    eiswagen: {
      titel: 'Eiswagen', icon: '🍦', dauer: 55,
      start(e) { e.ziel = likeZiel(api.likeRate(), 55, 90); e.stand = 0; e.dabei = new Set(); return `Hitzewelle! Der Eiswagen kommt, wenn ihr ${zahl(e.ziel)} mal liked. Dann gibt's Eis für alle!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); if (e.stand >= e.ziel) e.frueh = true; },
      anzeige: e => ({ text: 'Liken holt den Eiswagen!', balken: [{ name: '🍦 Eiswagen', wert: e.stand, max: e.ziel, farbe: '#ffb3d1' }] }),
      ende(e) { if (e.stand >= e.ziel) { e.dabei.forEach(p => api.belohne(p, 15)); return { text: 'Eis für alle! 15 🪙 für jeden, der geliked hat', sag: 'Der Eiswagen ist da! Eis für alle!', gut: true }; } return { text: 'Der Eiswagen ist woanders hingefahren …', sag: 'Schade, der Eiswagen ist weitergefahren.' }; },
    },
    glueckszahl: {
      titel: 'Glückszahl', icon: '🍀', dauer: 45,
      start(e) { e.zahl = 1 + Math.floor(Math.random() * 10); e.tipps = {}; return 'Glückszahl! Schreibt eine Zahl von eins bis zehn. Alle mit der richtigen Zahl gewinnen!'; },
      kommentar(e, p, t) { if (/^(10|[1-9])$/.test(t)) { e.tipps[p.id] = +t; return true; } },
      anzeige: e => ({ text: `Schreib eine Zahl von 1 bis 10!  (${Object.keys(e.tipps).length} Tipps)` }),
      ende(e) { const ok = Object.entries(e.tipps).filter(([, z]) => z === e.zahl).map(([id]) => api.spieler(id)); ok.forEach(p => api.belohne(p, 30)); return { text: `Die Glückszahl war ${e.zahl}! ${anz(ok.length, 'Gewinner bekommt', 'Gewinner bekommen')} 30 🪙`, sag: `Die Glückszahl war die ${e.zahl}!`, gut: ok.length > 0 }; },
    },
    strandquiz: {
      titel: 'Strand-Quiz', icon: '❓', dauer: 50,
      start(e) { e.f = zufall([['Wie viele Herzen hat ein Oktopus?', ['1', '3', '8'], 1], ['Wie viel Prozent der Erde sind mit Wasser bedeckt?', ['51', '71', '91'], 1], ['Wodurch entstehen Ebbe und Flut hauptsächlich?', ['Mond', 'Wind', 'Vulkane'], 0], ['Welches Tier ist kein Säugetier?', ['Delfin', 'Pinguin', 'Robbe'], 1], ['Was ist eine Koralle?', ['Pflanze', 'Stein', 'Tier'], 2], ['Wer bekommt bei den Seepferdchen die Babys?', ['Die Mutter', 'Der Vater', 'Beide'], 1], ['Wie heißt der tiefste Graben im Meer?', ['Tiberiasgraben', 'Marianengraben', 'Atlasgraben'], 1], ['Welche Farbe hat das Blut eines Kraken?', ['Rot', 'Grün', 'Blau'], 2], ['Was ist das größte Tier der Welt?', ['Walhai', 'Elefant', 'Blauwal'], 2]]);
        e.a = {}; return `Strand-Quiz! ${e.f[0]} Schreibt A, B oder C!`; },
      kommentar(e, p, t) { const i = 'abc'.indexOf(t); if (t.length === 1 && i >= 0) { e.a[p.id] = i; return true; } },
      anzeige: e => { const z = [0, 0, 0]; Object.values(e.a).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: e.f[0] + '  Schreib A, B oder C!', balken: e.f[1].map((o, i) => ({ name: 'ABC'[i] + '  ' + o, wert: z[i], max: m, farbe: ['#ffd23f', '#7fe0c8', '#ff8fb8'][i] })) }; },
      ende(e) { const ok = Object.entries(e.a).filter(([, i]) => i === e.f[2]).map(([id]) => api.spieler(id)); ok.forEach(p => api.belohne(p, 20)); return { text: `Richtig: ${'ABC'[e.f[2]]} – ${e.f[1][e.f[2]]}! ${anz(ok.length, 'richtige Antwort', 'richtige Antworten')} (+20 🪙)`, sag: `Richtig ist ${'ABC'[e.f[2]]}, ${e.f[1][e.f[2]]}!`, gut: ok.length > 0 }; },
    },
    surfcontest: {
      titel: 'Surf-Contest', icon: '🏄', dauer: 60,
      start(e) { e.punkte = {}; return 'Surf-Contest! Schreibt surf, immer wieder! Jeder Kommentar ist eine Welle. Wer die meisten Wellen reitet, gewinnt!'; },
      kommentar(e, p, t) { if (/surf/.test(t)) { if (!(p.id in e.punkte)) e.punkte[p.id] = 0; if (punkt(e, p)) e.punkte[p.id]++; return true; } },
      anzeige: e => { const top = Object.entries(e.punkte).sort((a, b) => b[1] - a[1]).slice(0, 3); const m = Math.max(1, ...top.map(x => x[1])); return { text: `„surf“ schreiben – jeder Kommentar = 1 Welle! (${Object.keys(e.punkte).length} Surfer)`, balken: top.map(([id, v], i) => ({ name: '🏄 ' + api.spieler(id).name, wert: v, max: m, farbe: ['#3fa0e8', '#7fe0c8', '#b58ad0'][i] })) }; },
      ende(e) { const top = Object.entries(e.punkte).sort((a, b) => b[1] - a[1]); if (!top.length || !top[0][1]) return { text: 'Keine Welle erwischt …', sag: 'Heute keine Welle erwischt.' }; const p = api.spieler(top[0][0]); api.belohne(p, 60); return { text: `${p.name} ist Surf-Champion! +60 🪙`, sag: `${api.name(p)} reitet die größte Welle!`, gut: true, id: p.id }; },
    },
    kokoswurf: {
      titel: 'Kokosnuss-Weitwurf', icon: '🥥', dauer: 45,
      start(e) { e.w = {}; return 'Kokosnuss-Weitwurf! Schreibt wurf, und eure Kokosnuss fliegt. Der weiteste Wurf gewinnt!'; },
      kommentar(e, p, t) { if (/wurf|wirf/.test(t) && !(p.id in e.w)) { e.w[p.id] = Math.round(5 + Math.random() * 45); return true; } },
      anzeige: e => { const top = Object.entries(e.w).sort((a, b) => b[1] - a[1]).slice(0, 3); return { text: `Schreib „wurf“! (${Object.keys(e.w).length} Würfe)`, balken: top.map(([id, v], i) => ({ name: `🥥 ${api.spieler(id).name}`, wert: v, max: 50, farbe: ['#ffd23f', '#c9d1d9', '#d9a66a'][i] })) }; },
      ende(e) { const top = Object.entries(e.w).sort((a, b) => b[1] - a[1]); if (!top.length) return { text: 'Keine Kokosnuss geflogen …' }; const p = api.spieler(top[0][0]); api.belohne(p, 40); Object.keys(e.w).forEach(id => id !== p.id && api.belohne(api.spieler(id), 5, { trost: true })); return { text: `${p.name} wirft ${top[0][1]} Meter! +40 🪙`, sag: `${top[0][1]} Meter! ${api.name(p)} gewinnt den Weitwurf!`, gut: true, id: p.id }; },
    },
    inselfoto: {
      titel: 'Inselfoto', icon: '📸', dauer: 40,
      start(e) { e.f = []; return 'Gruppenfoto! Wer aufs Inselfoto will, schreibt cheese!'; },
      kommentar(e, p, t) { if (/chee|chis|käse|kaese/.test(t) && !e.f.includes(p)) { e.f.push(p); api.belohne(p, 8); return true; } },
      anzeige: e => ({ text: `Schreib „cheese“ für das Gruppenfoto! (${e.f.length} auf dem Foto)` }),
      ende: e => e.f.length ? { text: `📸 ${e.f.slice(0, 8).map(p => p.name).join(', ')}${e.f.length > 8 ? ` und ${e.f.length - 8} weitere` : ''}`, sag: `Klick! ${e.f.length} von euch sind auf dem Inselfoto!`, gut: true } : { text: 'Niemand wollte aufs Foto …' },
    },
    // ======================= 10 weitere Events (40 insgesamt) =======================
    tauziehen: {
      titel: 'Tauziehen', icon: '🪢', dauer: 60,
      start(e) { e.t = { muschel: 0, seestern: 0 }; e.wahl = {}; return 'Tauziehen! Team Muschel gegen Team Seestern! Schreibt muschel oder seestern, immer wieder, jeder Kommentar zieht am Seil!'; },
      kommentar(e, p, t) { const m = t.includes('seestern') ? 'seestern' : t.includes('muschel') ? 'muschel' : null; if (m) { e.wahl[p.id] = m; if (punkt(e, p)) e.t[m]++; return true; } },
      anzeige: e => { const sum = Math.max(1, e.t.muschel + e.t.seestern); return { text: '„muschel“ oder „seestern“ schreiben – jeder Kommentar zieht!', seil: (e.t.muschel - e.t.seestern) / sum, balken: [{ name: '🐚 Team Muschel', wert: e.t.muschel, max: sum, farbe: '#ff8fb8' }, { name: '⭐ Team Seestern', wert: e.t.seestern, max: sum, farbe: '#ff8a2a' }] }; },
      ende(e) { if (e.t.muschel === e.t.seestern) return { text: 'Unentschieden – das Seil hält!', sag: 'Unentschieden!' }; const s = e.t.muschel > e.t.seestern ? 'muschel' : 'seestern'; Object.entries(e.wahl).filter(([, x]) => x === s).forEach(([id]) => api.belohne(api.spieler(id), 25)); return { text: `Team ${s === 'muschel' ? 'Muschel' : 'Seestern'} zieht am stärksten! Je 25 🪙`, sag: `Team ${s === 'muschel' ? 'Muschel' : 'Seestern'} gewinnt das Tauziehen!`, gut: true }; },
    },
    ahoiruf: {
      titel: 'Ahoi-Ruf', icon: '⚓', dauer: 45,
      start(e) { e.s = []; return 'Ahoi-Ruf! Schreibt ahoi in den Chat! Die ersten fünf bekommen je fünfzehn Muschel-Taler!'; },
      kommentar(e, p, t) { if (!/^a+h+o+i+\b/.test(t)) return; if (!e.s.includes(p) && e.s.length < 5) { e.s.push(p); api.belohne(p, 15); if (e.s.length >= 5) e.frueh = true; } return true; },
      anzeige: e => ({ text: `„ahoi“ schreiben! Die ersten 5 bekommen 15 🪙  (${e.s.length}/5)` }),
      ende: e => e.s.length ? { text: `Am schnellsten: ${e.s.map(p => p.name).join(', ')}`, sag: `Ahoi! Am schnellsten war ${api.name(e.s[0])}!`, gut: true, id: e.s[0].id } : { text: 'Diesmal hat keiner gerufen …', sag: 'Diesmal hat keiner Ahoi gerufen.' },
    },
    sandburg: {
      titel: 'Sandburg bauen', icon: '🏰', dauer: 50,
      start(e) { e.w = new Map(); return 'Wir bauen eine Sandburg! Schreibt sand in den Chat! Schaffen wir zwölf Baumeister, bekommt jeder zehn Muschel-Taler!'; },
      kommentar(e, p, t) { if (!/\bsand\b/.test(t)) return; e.w.set(p.id, p); return true; },
      anzeige: e => ({ text: '„sand“ schreiben – gemeinsam 12 Baumeister schaffen!', balken: [{ name: '🏰 Baumeister', wert: e.w.size, max: 12, farbe: '#e9c27a' }] }),
      ende(e) { if (e.w.size >= 12) { e.w.forEach(p => api.belohne(p, 10)); return { text: `Die Sandburg steht! ${e.w.size} Baumeister bekommen je 10 🪙`, sag: 'Die Sandburg steht! Großartig gebaut!', gut: true }; }
        return { text: `${e.w.size} von 12 Baumeistern – die Welle war schneller!`, sag: 'Knapp! Die Welle war schneller.' }; },
    },
    buchstabensalat: {
      titel: 'Buchstabensalat', icon: '🔤', dauer: 60,
      start(e) { e.wort = zufall(['STRANDKORB', 'KOMPASS', 'HORIZONT', 'ABENTEUER', 'TREIBHOLZ', 'GEZEITEN', 'LEUCHTTURM', 'KORALLE', 'LAGUNE', 'VULKAN', 'KOKOSNUSS', 'SEGELBOOT']); let m; do { m = e.wort.split('').sort(() => Math.random() - .5).join(''); } while (m === e.wort); e.salat = m;
        return 'Buchstabensalat! Die Buchstaben sind durcheinander. Wer zuerst das richtige Wort schreibt, gewinnt!'; },
      kommentar(e, p, t) { if (!e.sieger && normal(t) !== normal(e.salat) && wortGleich(t, e.wort)) { e.sieger = p; e.frueh = true; api.belohne(p, 50); return true; } },
      anzeige: e => ({ text: `Welches Wort ist das?   ${e.salat.split('').join(' ')}   → in den Chat schreiben!` }),
      ende: e => e.sieger ? { text: `${e.sieger.name} hat's: ${e.wort}! +50 🪙`, sag: `Richtig! ${e.wort.toLowerCase()}!`, gut: true, id: e.sieger.id } : { text: `Das Wort war: ${e.wort}`, sag: `Das Wort war ${e.wort.toLowerCase()}.` },
    },
    wuerfeln: {
      titel: 'Muschel-Würfeln', icon: '🎲', dauer: 45,
      start(e) { e.w = {}; return 'Muschel-Würfeln! Schreibt würfel, und ihr würfelt einmal. Wer eine Sechs würfelt, gewinnt!'; },
      kommentar(e, p, t) { if (/w(ue|ü|u)rf/.test(t) && !(p.id in e.w)) { e.w[p.id] = 1 + Math.floor(Math.random() * 6); return true; } },
      anzeige: e => { const z = [0, 0, 0, 0, 0, 0]; Object.values(e.w).forEach(v => z[v - 1]++); const m = Math.max(1, ...z); return { text: `Schreib „würfel“! (${Object.keys(e.w).length} gewürfelt)`, balken: [{ name: '🎲 Sechsen', wert: z[5], max: Math.max(1, Object.keys(e.w).length), farbe: '#ffd23f' }] }; },
      ende(e) { const ok = Object.entries(e.w).filter(([, v]) => v === 6).map(([id]) => api.spieler(id)); ok.forEach(p => api.belohne(p, 30)); Object.entries(e.w).filter(([, v]) => v !== 6).forEach(([id]) => api.belohne(api.spieler(id), 3, { trost: true })); return { text: ok.length ? `${anz(ok.length, 'Sechs', 'Sechsen')} gewürfelt! Je 30 🪙` : 'Keine Sechs dabei … Trostpreis: 3 🪙', sag: ok.length ? 'Sechs! Glückwunsch!' : 'Keine Sechs dabei. Alle bekommen einen kleinen Trostpreis.', gut: Object.keys(e.w).length > 0 }; },
    },
    papagei: {
      titel: 'Papagei', icon: '🦜', dauer: 45,
      start(e) { e.satz = zufall(['ALOHA MUSCHELTAL', 'ICH LIEBE DIE INSEL', 'KOKOS FÜR ALLE', 'SONNE SAND UND MEER', 'HALLO KRABBE']); e.sieger = []; return 'Der Papagei will etwas hören! Die ersten fünf, die seinen Satz nachsprechen, gewinnen!'; },
      kommentar(e, p, t) { if (normal(t).includes(normal(e.satz)) && !e.sieger.includes(p) && e.sieger.length < 5) { e.sieger.push(p); api.belohne(p, 20); if (e.sieger.length >= 5) e.frueh = true; return true; } },
      anzeige: e => ({ text: `Schreib nach: „${e.satz.toLowerCase()}“  (${e.sieger.length}/5)` }),
      ende: e => e.sieger.length ? { text: `Der Papagei ist glücklich! ${e.sieger.map(p => p.name).join(', ')}`, sag: 'Der Papagei ist glücklich!', gut: true } : { text: 'Der Papagei ist beleidigt weggeflogen …' },
    },
    regenbogen: {
      titel: 'Regenbogen malen', icon: '🌈', dauer: 60,
      start(e) { e.f = {}; return 'Wir malen einen Regenbogen! Schreibt die Farben rot, orange, gelb, grün, blau und lila. Sind alle sechs da, bekommen alle Maler Muschel-Taler!'; },
      kommentar(e, p, t) { const f = ['rot', 'orange', 'gelb', 'grün', 'gruen', 'blau', 'lila'].find(x => t.includes(x)); if (f) { const k = f === 'gruen' ? 'grün' : f; (e.f[k] ||= new Set()).add(p); if (Object.keys(e.f).length >= 6) e.frueh = true; return true; } },
      anzeige: e => ({ text: 'Schreib eine Farbe: rot · orange · gelb · grün · blau · lila', regenbogen: ['rot', 'orange', 'gelb', 'grün', 'blau', 'lila'].map(f => !!e.f[f]) }),
      ende(e) { const maler = new Set(); Object.values(e.f).forEach(s => s.forEach(p => maler.add(p))); const voll = Object.keys(e.f).length >= 6; maler.forEach(p => api.belohne(p, voll ? 20 : 5, voll ? null : { trost: true })); return { text: voll ? `Der Regenbogen ist komplett! ${maler.size} Maler bekommen 20 🪙` : `${Object.keys(e.f).length} von 6 Farben … je 5 🪙`, sag: voll ? 'Was für ein Regenbogen!' : 'Fast! Ein paar Farben haben gefehlt.', gut: maler.size > 0 }; },
    },
    likerekord: {
      titel: 'Like-Rekord', icon: '🏆', dauer: 30,
      start(e) { e.stand = 0; e.dabei = new Set(); e.rekord = api.rekord(); return `Like-Rekord! Schafft ihr in einer Minute mehr als ${zahl(e.rekord)} Likes? Los!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); },
      anzeige: e => ({ text: `1 Minute: Rekord brechen!`, balken: [{ name: '🏆 Rekord', wert: e.stand, max: Math.max(e.rekord, 1), farbe: '#ffd23f' }] }),
      ende(e) { if (e.stand > e.rekord) { api.rekord(e.stand); e.dabei.forEach(p => api.belohne(p, 25)); return { text: `Neuer Rekord: ${zahl(e.stand)} Likes! Je 25 🪙`, sag: `Neuer Rekord! ${zahl(e.stand)} Likes!`, gut: true }; } e.dabei.forEach(p => api.belohne(p, 5, { trost: true })); return { text: `${zahl(e.stand)} Likes – der Rekord bleibt bei ${zahl(e.rekord)}`, sag: 'Knapp! Der Rekord hält noch.' }; },
    },
    motto: {
      titel: 'Motto des Tages', icon: '🎭', dauer: 60,
      start(e) { e.wahl = zufall([['Piratentag', 'Hawaii-Party', 'Muschel-Tag'], ['Strandgala', 'Surfertag', 'Tropennacht'], ['Insel-Disko', 'Picknicktag', 'Sandburgen-Tag']]); e.st = {}; return `Motto des Tages! Schreibt 1 für ${e.wahl[0]}, 2 für ${e.wahl[1]} oder 3 für ${e.wahl[2]}!`; },
      kommentar(e, p, t) { if (/^[123]$/.test(t)) { e.st[p.id] = +t - 1; return true; } },
      anzeige: e => { const z = [0, 0, 0]; Object.values(e.st).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: 'Welches Motto? Schreib 1, 2 oder 3', balken: e.wahl.map((w, i) => ({ name: `${i + 1}  ${w}`, wert: z[i], max: m, farbe: ['#ffd23f', '#7fe0c8', '#ff8fb8'][i] })) }; },
      ende(e) { const z = [0, 0, 0]; Object.values(e.st).forEach(i => z[i]++); const m = z.indexOf(Math.max(...z)); if (!z[m]) return { text: 'Kein Motto heute …' }; Object.entries(e.st).filter(([, i]) => i === m).forEach(([id]) => api.belohne(api.spieler(id), 10)); return { text: `Heute ist ${e.wahl[m]}! Je 10 🪙 für alle, die es gewählt haben`, sag: `Das Motto heute: ${e.wahl[m]}!`, gut: true }; },
    },
    mysterybox: {
      titel: 'Mystery-Box', icon: '🎁', dauer: 40,
      start(e) { e.b = {}; return 'Mystery-Box! Schreibt box, und jeder bekommt eine Überraschung, zwischen einem und fünfzig Muschel-Talern!'; },
      kommentar(e, p, t) { if (/box/.test(t) && !(p.id in e.b)) { const r = Math.random(); e.b[p.id] = r < .05 ? 50 : r < .25 ? 20 : r < .6 ? 10 : 3; api.belohne(p, e.b[p.id]); return true; } },
      anzeige: e => ({ text: `Schreib „box“ für eine Überraschung! (${Object.keys(e.b).length} Boxen offen)` }),
      ende(e) { const top = Object.entries(e.b).sort((a, b) => b[1] - a[1])[0]; if (!top) return { text: 'Keine Box wurde geöffnet …' }; const p = api.spieler(top[0]); return { text: `${Object.keys(e.b).length} Boxen geöffnet – den Hauptgewinn (${top[1]} 🪙) hat ${p.name}!`, sag: `Den größten Gewinn hat ${api.name(p)}!`, gut: true, id: p.id }; },
    },
    werbinich: {
      titel: 'Wer bin ich?', icon: '🕵️', dauer: 60,
      start(e) { e.r = zufall([['krake|oktopus|tintenfisch', 'Krake', ['Ich habe drei Herzen.', 'Mein Blut ist blau.', 'Ich habe acht Arme.']], ['qualle', 'Qualle', ['Ich habe kein Gehirn.', 'Ich bestehe fast nur aus Wasser.', 'Wer mich berührt, den brennt es manchmal.']], ['pinguin', 'Pinguin', ['Ich bin ein Vogel, kann aber nicht fliegen.', 'Ich bin ein richtig guter Taucher.', 'Ich sehe aus, als hätte ich einen Frack an.']], ['seepferdchen', 'Seepferdchen', ['Ich schwimme aufrecht.', 'Bei uns bekommen die Väter die Babys.', 'Ich heiße fast wie ein Reittier.']], ['schildkroete', 'Schildkröte', ['Ich kann sehr alt werden.', 'Zum Eierlegen komme ich an den Strand zurück.', 'Meinen Panzer habe ich immer dabei.']], ['delfin', 'Delfin', ['Beim Schlafen bleibt eine Hälfte meines Gehirns wach.', 'Ich atme Luft, lebe aber im Meer.', 'Ich orientiere mich mit Klicklauten.']]]);
        e.t0 = Date.now(); return `Wer bin ich? Ich gebe euch drei Hinweise. Erster Hinweis: ${e.r[2][0]}`; },
      kommentar(e, p, t) { if (!e.sieger && (e.r[0].split('|').some(x => wortGleich(t, x)) || wortGleich(t, e.r[1]))) { e.sieger = p; e.frueh = true; api.belohne(p, 50); return true; } },
      anzeige: e => { const n = Math.min(3, 1 + Math.floor((Date.now() - e.t0) / 20000)); return { text: `Hinweis: ${e.r[2].slice(0, n).join('  ·  ')}  → Antwort in den Chat!` }; },
      ende: e => e.sieger ? { text: `${e.sieger.name} hat's erraten: ${e.r[1]}! +50 🪙`, sag: `Richtig, ich bin ${/^(Qualle|Schildkröte)$/.test(e.r[1]) ? 'eine' : 'ein'} ${e.r[1]}!`, gut: true, id: e.sieger.id } : { text: `Gesucht war: ${e.r[1]}`, sag: `Ich war ${/^(Qualle|Schildkröte)$/.test(e.r[1]) ? 'eine' : 'ein'} ${e.r[1]}!` },
    },
    hausparty: {
      titel: 'Hausparty!', icon: '🎉', dauer: 45, moeglich: () => api.aktive(15).length > 0,
      start(e) { e.p = zufall(api.aktive(15)); e.g = new Set(); api.sende({ typ: 'kamera', id: e.p.id, ms: 40000 });
        return `Hausparty bei ${api.name(e.p)}! Schreibt party, dann seid ihr eingeladen!`; },
      kommentar(e, p, t) { if (/part/.test(t) && p !== e.p && !e.g.has(p.id)) { e.g.add(p.id); api.belohne(p, 10); return true; } },
      anzeige: e => ({ text: `Party bei ${e.p.name}! Schreib „party“ (${e.g.size} Gäste)` }),
      ende(e) { const n = e.g.size; if (n) api.belohne(e.p, Math.min(100, n * 5)); return { text: n ? `${anz(n, 'Gast', 'Gäste')} gefeiert! ${e.p.name} bekommt ${Math.min(100, n * 5)} 🪙` : 'Keiner kam zur Party …', sag: n ? `Was für eine Party bei ${api.name(e.p)}!` : 'Schade, keiner kam zur Party.', gut: n > 0, id: e.p.id }; },
    },
    leuchtturm: {
      titel: 'Leuchtturm anzünden', icon: '🗼', dauer: 60,
      start(e) { e.ziel = likeZiel(api.likeRate(), 60, 100); e.stand = 0; e.dabei = new Set();
        return `Es wird dunkel auf dem Meer! Liked zusammen ${zahl(e.ziel)} mal, damit der Leuchtturm leuchtet!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); if (e.stand >= e.ziel) e.frueh = true; },
      anzeige: e => ({ text: 'Liked gemeinsam – der Leuchtturm braucht Strom!', balken: [{ name: '💡 Licht', wert: e.stand, max: e.ziel, farbe: '#ffd23f' }] }),
      ende(e) { if (e.stand >= e.ziel) { e.dabei.forEach(p => api.belohne(p, 20)); return { text: 'Der Leuchtturm leuchtet! 💡 Alle Helfer bekommen 20 🪙', sag: 'Der Leuchtturm leuchtet! Alle Helfer bekommen zwanzig Muschel-Taler.', gut: true }; }
        return { text: 'Noch zu dunkel … nächstes Mal!', sag: 'Fast! Nächstes Mal leuchtet er.' }; },
    },
    nachbarhilfe: {
      titel: 'Nachbarschaftshilfe', icon: '🤝', dauer: 50, moeglich: () => api.aktive(15).length > 1,
      start(e) { const a = api.aktive(15); e.p = a.reduce((m, x) => x.stufe < m.stufe ? x : m, a[0]); e.h = {}; e.summe = 0; api.sende({ typ: 'kamera', id: e.p.id, ms: 45000 });
        return `Nachbarschaftshilfe! ${api.name(e.p)} hat noch ein kleines Haus. Jedes Like von euch baut jetzt auch bei ${api.name(e.p)} mit!`; },
      like(e, p, n) { if (p === e.p || e.summe >= 300) return; const m = Math.min(n, 300 - e.summe); e.summe += m; e.h[p.id] = (e.h[p.id] || 0) + m; api.belohne(e.p, m, { trost: true }); },
      anzeige: e => ({ text: `Liken hilft ${e.p.name} beim Bauen!`, balken: [{ name: '🔨 Hilfe', wert: e.summe, max: 300, farbe: '#7fe0c8' }] }),
      ende(e) { const t = Object.entries(e.h).sort((a, b) => b[1] - a[1])[0]; if (!t) return { text: `${e.p.name} baut allein weiter …` }; const h = api.spieler(t[0]); api.belohne(h, 30);
        return { text: `${e.summe} Muschel-Taler für ${e.p.name}! Fleißigster Helfer: ${h.name} (+30 🪙)`, sag: `Danke! Am meisten geholfen hat ${api.name(h)}.`, gut: true, id: e.p.id }; },
    },
    inselgruss: {
      titel: 'Inselgruß', icon: '👋', dauer: 40,
      start(e) { e.g = new Set(); return 'Inselgruß! Schreibt moin oder hallo – jeder Gruß bringt zehn Muschel-Taler!'; },
      kommentar(e, p, t) { if (/^(moin|hallo|hi|hey|servus|hallöchen|ahoi)\b/.test(t) && !e.g.has(p.id)) { e.g.add(p.id); api.belohne(p, 10); return true; } },
      anzeige: e => ({ text: `Schreib „moin“ oder „hallo“! (${e.g.size} Grüße)` }),
      ende(e) { const n = e.g.size; return { gut: n > 0, text: n ? `${anz(n, 'Gruß', 'Grüße')} – je 10 🪙` : 'Heute grüßt keiner …', sag: n ? `Moin zurück an alle ${n === 1 ? '' : n + ' '}!`.replace(' !', '!') : 'Na gut, dann eben später!' }; },
    },
    schatzkiste: {
      titel: 'Schatzkiste', icon: '🧰', dauer: 45,
      start(e) { e.los = Math.floor(Math.random() * 3); e.w = {}; return 'Drei Schatzkisten! Nur in einer liegt Gold. Schreibt 1, 2 oder 3!'; },
      kommentar(e, p, t) { if (/^[123]$/.test(t)) { e.w[p.id] = +t - 1; return true; } },
      anzeige: e => { const z = [0, 0, 0]; Object.values(e.w).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: 'Welche Kiste? Schreib 1, 2 oder 3', balken: [0, 1, 2].map(i => ({ name: `🧰 Kiste ${i + 1}`, wert: z[i], max: m, farbe: ['#ffd23f', '#7fe0c8', '#ff8fb8'][i] })) }; },
      ende(e) { const ok = Object.entries(e.w).filter(([, i]) => i === e.los).map(([id]) => api.spieler(id)); ok.forEach(p => api.belohne(p, 30));
        return { text: `Das Gold lag in Kiste ${e.los + 1}! ${ok.length ? anz(ok.length, 'Gewinner', 'Gewinner') + ' (+30 🪙)' : 'Diesmal hat keiner richtig getippt.'}`, sag: `Das Gold lag in Kiste ${e.los + 1}!`, gut: ok.length > 0 }; },
    },
    wahrfalsch: {
      titel: 'Wahr oder falsch?', icon: '🤔', dauer: 45,
      start(e) { e.f = zufall([['Seesterne haben kein Gehirn.', true], ['Möwen können Salzwasser trinken.', true], ['Haie gab es schon vor den Dinosauriern.', true], ['Die Ostsee ist salziger als die Nordsee.', false], ['Ein Blitz ist heißer als die Oberfläche der Sonne.', true], ['Die Chinesische Mauer sieht man mit bloßem Auge vom Mond aus.', false], ['Bananen sind botanisch gesehen Beeren.', true], ['Erdbeeren sind botanisch gesehen echte Beeren.', false], ['Delfine sind Fische.', false], ['Quallen bestehen fast nur aus Wasser.', true]]);
        e.a = {}; return `Wahr oder falsch? ${e.f[0]} Schreibt wahr oder falsch!`; },
      kommentar(e, p, t) { if (/^(falsch|nein|stimmt nicht|nicht wahr|unwahr)\b/.test(t)) { e.a[p.id] = false; return true; } if (/^(wahr|stimmt|ja)\b/.test(t)) { e.a[p.id] = true; return true; } },
      anzeige: e => { const w = Object.values(e.a).filter(Boolean).length, f = Object.values(e.a).length - w, m = Math.max(1, w, f); return { text: `${e.f[0]}  Schreib „wahr“ oder „falsch“`, balken: [{ name: '✅ wahr', wert: w, max: m, farbe: '#7fe0c8' }, { name: '❌ falsch', wert: f, max: m, farbe: '#ff8fb8' }] }; },
      ende(e) { const ok = Object.entries(e.a).filter(([, v]) => v === e.f[1]).map(([id]) => api.spieler(id)); ok.forEach(p => api.belohne(p, 20));
        return { text: `Das ist ${e.f[1] ? 'wahr' : 'falsch'}! ${ok.length ? anz(ok.length, 'richtige Antwort', 'richtige Antworten') + ' (+20 🪙)' : 'Diesmal lag keiner richtig.'}`, sag: `Das ist ${e.f[1] ? 'wahr' : 'falsch'}!`, gut: ok.length > 0 }; },
    },
    inselkoenig: {
      titel: 'Inselkönig', icon: '👑', dauer: 60,
      start(e) { e.l = {}; return 'Wer wird Inselkönig? Wer in einer Minute am meisten liked, bekommt die Krone und sechzig Muschel-Taler!'; },
      like(e, p, n) { e.l[p.id] = (e.l[p.id] || 0) + n; },
      anzeige: e => { const t = Object.entries(e.l).sort((a, b) => b[1] - a[1]).slice(0, 3), m = Math.max(1, ...t.map(x => x[1])); return { text: 'Am meisten Likes = Krone! 👑', balken: t.length ? t.map(([id, v], i) => ({ name: `${i + 1}. ${api.spieler(id)?.name || ''}`, wert: v, max: m, farbe: ['#ffd23f', '#d9d9d9', '#e0a070'][i] })) : [{ name: 'Noch keiner …', wert: 0, max: 1, farbe: '#ffd23f' }] }; },
      ende(e) { const t = Object.entries(e.l).sort((a, b) => b[1] - a[1])[0]; if (!t) return { text: 'Der Thron bleibt leer …' }; const k = api.spieler(t[0]); api.belohne(k, 60);
        return { text: `👑 ${k.name} ist Inselkönig! +60 🪙`, sag: `Neuer Inselkönig: ${api.name(k)}!`, gut: true, id: k.id }; },
    },
    inselfarbe: {
      titel: 'Inselfarbe', icon: '🎨', dauer: 50,
      start(e) { e.w = {}; return 'Welche Farbe bekommen die Fahnen? Schreibt rot, blau oder grün!'; },
      kommentar(e, p, t) { const f = ['rot', 'blau', 'grün', 'gruen'].find(x => t === x); if (f) { e.w[p.id] = f === 'gruen' ? 'grün' : f; return true; } },
      anzeige: e => { const z = ['rot', 'blau', 'grün'].map(f => Object.values(e.w).filter(x => x === f).length), m = Math.max(1, ...z); return { text: 'Schreib „rot“, „blau“ oder „grün“', balken: ['rot', 'blau', 'grün'].map((f, i) => ({ name: ['🔴', '🔵', '🟢'][i] + ' ' + f, wert: z[i], max: m, farbe: ['#e8433c', '#3fa0e8', '#57b85a'][i] })) }; },
      ende(e) { const z = ['rot', 'blau', 'grün'].map(f => Object.values(e.w).filter(x => x === f).length), i = z.indexOf(Math.max(...z)); if (!z[i]) return { text: 'Keine Farbe gewählt …' }; const f = ['rot', 'blau', 'grün'][i];
        Object.entries(e.w).filter(([, x]) => x === f).forEach(([id]) => api.belohne(api.spieler(id), 10)); return { text: `Die Fahnen werden ${f}! Je 10 🪙 für alle, die ${f} gewählt haben`, sag: `Die Fahnen werden ${f}!`, gut: true }; },
    },
    sonnencreme: {
      titel: 'Sonnencreme!', icon: '🧴', dauer: 40,
      start(e) { e.l = []; return 'Die Sonne brennt! Die ersten zehn, die creme schreiben, bekommen fünfzehn Muschel-Taler!'; },
      kommentar(e, p, t) { if (/crem/.test(t) && !e.l.includes(p) && e.l.length < 10) { e.l.push(p); api.belohne(p, 15); if (e.l.length >= 10) e.frueh = true; return true; } },
      anzeige: e => ({ text: `Schreib „creme“! (${e.l.length}/10 eingecremt)` }),
      ende: e => ({ text: e.l.length ? `${anz(e.l.length, 'Bewohner', 'Bewohner')} eingecremt! Je 15 🪙` : 'Keiner hat sich eingecremt …', sag: e.l.length ? 'Alle gut geschützt!' : 'Oh je, Sonnenbrand!', gut: e.l.length > 0 }),
    },
    eisbestellung: {
      titel: 'Eis-Bestellung', icon: '🍨', dauer: 50,
      start(e) { e.w = {}; return 'Der Eiswagen ist da! Schreibt 1 für Vanille, 2 für Schoko oder 3 für Erdbeere!'; },
      kommentar(e, p, t) { if (/^[123]$/.test(t)) { e.w[p.id] = +t - 1; return true; } },
      anzeige: e => { const z = [0, 0, 0]; Object.values(e.w).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: 'Welche Sorte? Schreib 1, 2 oder 3', balken: ['🍦 1 Vanille', '🍫 2 Schoko', '🍓 3 Erdbeere'].map((n, i) => ({ name: n, wert: z[i], max: m, farbe: ['#fff3c4', '#b07a45', '#ff8fb8'][i] })) }; },
      ende(e) { const z = [0, 0, 0]; Object.values(e.w).forEach(i => z[i]++); const i = z.indexOf(Math.max(...z)); if (!z[i]) return { text: 'Keiner wollte Eis …' }; const n = ['Vanille', 'Schoko', 'Erdbeere'][i];
        Object.entries(e.w).filter(([, x]) => x === i).forEach(([id]) => api.belohne(api.spieler(id), 15)); return { text: `${n} gewinnt! Je 15 🪙 für alle ${n}-Fans`, sag: `${n} gewinnt!`, gut: true }; },
    },
    piratenschatz: {
      titel: 'Piratenschatz', icon: '🏴‍☠️', dauer: 60,
      start(e) { e.ziel = likeZiel(api.likeRate(), 60, 100); e.stand = 0; e.dabei = new Set(); return `Eine Schatzkiste ist verschlossen! Liked zusammen ${zahl(e.ziel)} mal, dann springt sie auf!`; },
      like(e, p, n) { e.stand += n; e.dabei.add(p); if (e.stand >= e.ziel) e.frueh = true; },
      anzeige: e => ({ text: 'Liked gemeinsam – die Kiste geht auf!', balken: [{ name: '🔐 Schloss', wert: e.stand, max: e.ziel, farbe: '#ffd23f' }] }),
      ende(e) { if (e.stand >= e.ziel) { e.dabei.forEach(p => api.belohne(p, 25)); return { text: 'Die Kiste ist offen! 💰 Je 25 🪙 für alle Helfer', sag: 'Die Kiste ist offen! Gold für alle!', gut: true }; } return { text: 'Das Schloss hält noch …', sag: 'Fast! Das Schloss hält noch.' }; },
    },
    gluecksmuschel: {
      titel: 'Glücksmuschel', icon: '🐚', dauer: 45,
      start(e) { e.l = new Map(); return 'Glücksmuschel! Schreibt muschel, am Ende gewinnt einer achtzig Muschel-Taler!'; },
      kommentar(e, p, t) { if (/musch/.test(t) && !e.l.has(p.id)) { e.l.set(p.id, p); return true; } },
      anzeige: e => ({ text: `Schreib „muschel“ – einer gewinnt 80 🪙! (${e.l.size} im Topf)` }),
      ende(e) { const a = [...e.l.values()]; if (!a.length) return { text: 'Keiner im Lostopf …' }; const g = zufall(a); api.belohne(g, 80); return { text: `🐚 ${g.name} gewinnt 80 Muschel-Taler!`, sag: `Gewonnen hat ${api.name(g)}!`, gut: true, id: g.id }; },
    },
    happyhour: {
      titel: 'Happy Hour', icon: '🍹', dauer: 45, faktor: 2,
      start() { return 'Happy Hour! Jetzt zählt jedes Like doppelt für euer Haus!'; },
      anzeige: () => ({ text: 'Jedes Like zählt doppelt!' }),
      ende: () => ({ text: 'Die Happy Hour ist vorbei.' }),
    },
    reimzeit: {
      titel: 'Reim-Zeit', icon: '🎤', dauer: 50,
      start(e) { e.r = zufall([['Nacht', ['macht', 'lacht', 'wacht', 'acht', 'pracht', 'fracht', 'gedacht', 'gebracht', 'gemacht', 'verdacht', 'schlacht', 'sacht', 'tracht', 'gelacht', 'kracht', 'bedacht']], ['Welle', ['stelle', 'schnelle', 'quelle', 'delle', 'helle', 'kelle', 'elle', 'forelle', 'zelle', 'schelle', 'felle', 'frikadelle', 'libelle', 'tabelle', 'kapelle', 'gazelle', 'karamelle']], ['Traum', ['baum', 'raum', 'schaum', 'kaum', 'saum', 'flaum', 'weltraum', 'zeitraum', 'freiraum']], ['Meer', ['mehr', 'sehr', 'teer', 'leer', 'schwer', 'speer', 'heer', 'her', 'wer', 'verkehr', 'quer', 'gewehr']], ['Sonne', ['wonne', 'tonne', 'nonne', 'kolonne']]]); e.g = new Map();
        return `Reim-Zeit! Was reimt sich auf ${e.r[0]}? Die ersten zehn Reime bringen zehn Muschel-Taler!`; },
      kommentar(e, p, t) { const w = normal(t); if (!e.g.has(p.id) && e.g.size < 10 && w !== normal(e.r[0]) && e.r[1].some(r => w === normal(r) || (r.length >= 6 && fehler(t, r) === 1))) { e.g.set(p.id, p); api.belohne(p, 10); if (e.g.size >= 10) e.frueh = true; return true; } },
      anzeige: e => ({ text: `Was reimt sich auf „${e.r[0]}“? (${e.g.size}/10)` }),
      ende: e => ({ text: e.g.size ? `${anz(e.g.size, 'Reim', 'Reime')} gefunden! Je 10 🪙` : `Zum Beispiel: ${e.r[1].slice(0, 2).join(', ')}`, sag: e.g.size ? 'Tolle Reime!' : `Zum Beispiel ${e.r[1][0]}!`, gut: e.g.size > 0 }),
    },
    bootsrennen: {
      titel: 'Bootsrennen', icon: '⛵', dauer: 70,
      start(e) { e.t = { segel: 0, motor: 0 }; e.wahl = {}; return 'Bootsrennen! Schreibt segel oder motor und liked für euer Boot!'; },
      kommentar(e, p, t) { if (t === 'segel' || t === 'motor') { e.wahl[p.id] = t; return true; } },
      like(e, p, n) { const tm = e.wahl[p.id] || (e.wahl[p.id] = kleinstes(e.wahl, ['segel', 'motor'])); e.t[tm] += n; },
      anzeige: e => { const m = Math.max(10, e.t.segel + e.t.motor); return { text: '„segel“ oder „motor“ – dann liken!', balken: [{ name: '⛵ Segelboot', wert: e.t.segel, max: m, farbe: '#7fe0c8' }, { name: '🚤 Motorboot', wert: e.t.motor, max: m, farbe: '#3fa0e8' }] }; },
      ende(e) { if (e.t.segel === e.t.motor) return { text: 'Kopf an Kopf – unentschieden!', sag: 'Unentschieden!' }; const s = e.t.segel > e.t.motor ? 'segel' : 'motor';
        Object.entries(e.wahl).filter(([, t]) => t === s).forEach(([id]) => api.belohne(api.spieler(id), 25)); return { text: `Das ${s === 'segel' ? '⛵ Segelboot' : '🚤 Motorboot'} gewinnt! Je 25 🪙`, sag: `Das ${s === 'segel' ? 'Segelboot' : 'Motorboot'} gewinnt!`, gut: true }; },
    },
    urlaubsziel: {
      titel: 'Traumurlaub', icon: '✈️', dauer: 50,
      start(e) { e.w = {}; return 'Wohin geht der nächste Urlaub? Schreibt 1 für Strand, 2 für Berge oder 3 für Stadt!'; },
      kommentar(e, p, t) { if (/^[123]$/.test(t)) { e.w[p.id] = +t - 1; return true; } },
      anzeige: e => { const z = [0, 0, 0]; Object.values(e.w).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: 'Schreib 1, 2 oder 3', balken: ['🏖️ 1 Strand', '🏔️ 2 Berge', '🏙️ 3 Stadt'].map((n, i) => ({ name: n, wert: z[i], max: m, farbe: ['#ffd23f', '#7fe0c8', '#b58ad0'][i] })) }; },
      ende(e) { const z = [0, 0, 0]; Object.values(e.w).forEach(i => z[i]++); const i = z.indexOf(Math.max(...z)); if (!z[i]) return { text: 'Keiner will verreisen …' }; const n = ['Strand', 'Berge', 'Stadt'][i];
        Object.entries(e.w).filter(([, x]) => x === i).forEach(([id]) => api.belohne(api.spieler(id), 10)); return { text: `${n} gewinnt! Je 10 🪙`, sag: `Ab in ${['den Urlaub am Strand', 'die Berge', 'die Stadt'][i]}!`, gut: true }; },
    },
    kompliment: {
      titel: 'Komplimente', icon: '💖', dauer: 45,
      start(e) { e.g = new Set(); return 'Sagt der Insel was Nettes! Schreibt schön oder toll, jedes Kompliment bringt fünf Muschel-Taler!'; },
      kommentar(e, p, t) { if (/(schoen|schön|toll|super|cool|mega|süß|suess|lieb)/.test(t) && !e.g.has(p.id)) { e.g.add(p.id); api.belohne(p, 5); return true; } },
      anzeige: e => ({ text: `Schreib „schön“ oder „toll“! (${e.g.size} Komplimente)` }),
      ende(e) { const n = e.g.size; if (n >= 10) [...e.g].forEach(id => api.belohne(api.spieler(id), 10)); return { text: n ? `${anz(n, 'Kompliment', 'Komplimente')}!${n >= 10 ? ' Bonus: je 10 🪙' : ''}` : 'Keine Komplimente heute …', sag: n ? 'Danke, ihr seid so lieb!' : 'Na gut.', gut: n > 0 }; },
    },
    abstimmung: {
      titel: 'Bau-Abstimmung', icon: '🗳️', dauer: 90, moeglich: () => !api.hatProjekt() && api.offeneProjekte().length >= 2,
      start(e) { e.wahl = api.offeneProjekte().slice(0, 3).sort(() => Math.random() - .5); e.st = {};
        return 'Bau-Abstimmung! Was bauen wir als Nächstes? Auf der Tafel stehen drei Gebäude. Schreibt eins, zwei oder drei!'; },
      kommentar(e, p, t) { if (/^[123]$/.test(t) && +t <= e.wahl.length) { e.st[p.id] = +t - 1; return true; } },
      anzeige: e => { const z = e.wahl.map(() => 0); Object.values(e.st).forEach(i => z[i]++); const m = Math.max(1, ...z); return { text: 'Du bestimmst, was gebaut wird: Schreib 1, 2 oder 3!', balken: e.wahl.map((w, i) => ({ name: `${i + 1}  ${w.name}`, wert: z[i], max: m, farbe: ['#ffd23f', '#7fe0c8', '#ff8fb8'][i] })) }; },
      ende(e) { const z = e.wahl.map(() => 0); Object.values(e.st).forEach(i => z[i]++); const w = e.wahl[z.indexOf(Math.max(...z))]; api.projektStarten(w); return { text: `Entschieden: ${w.name}! Schreibt „Haus“ und spielt Events – jeder Taler baut mit!`, sag: 'Entschieden! Die Krabben fangen sofort an. Schreibt Haus und spielt bei den Events mit, dann wird es schneller fertig!', gut: true }; },
    },
    // ===== Leuchtturm-Events (jedes dritte Event, feste Reihenfolge) =====
    staedteneu: {
      titel: 'Neue Städte willkommen', icon: '🌍', dauer: 60,
      start(e) { e.b = new Set(); return 'Neue Städte willkommen! Schreibt eure Stadt in den Chat. Jede Stadt, die jetzt neu dazukommt, startet mit zwanzig Stockwerken!'; },
      kommentar(e, p, t) { const s = p.stadt && api.stadt(p.stadt); if (!s || !(s.seit >= e.t0) || e.b.has(s.name)) return; e.b.add(s.name); api.turmWachsen(s.name, 20); return true; },
      anzeige: e => ({ text: `Schreib deine Stadt! Neue Städte starten mit +20 Stockwerken  (${e.b.size} neu)` }),
      ende: e => e.b.size ? { text: `Neu dabei: ${[...e.b].join(', ')}`, sag: `Willkommen im Rennen, ${namenListeTxt([...e.b])}!`, gut: true } : { text: 'Diesmal kam keine neue Stadt dazu.', sag: 'Diesmal kam keine neue Stadt dazu.' },
    },
    baukolonne: {
      titel: 'Bau-Kolonne', icon: '🏗️', dauer: 60,
      start(e) { e.leute = new Set(); e.pro = {}; return 'Bau-Kolonne! Schreibt eure Stadt in den Chat. Jeder von euch bringt seiner Stadt einmal fünf Stockwerke!'; },
      kommentar(e, p, t) { if (!p.stadt || e.leute.has(p.id) || api.stadtAus(t) !== p.stadt) return; e.leute.add(p.id); e.pro[p.stadt] = (e.pro[p.stadt] || 0) + 5; api.turmWachsen(p.stadt, 5); return true; },
      anzeige: e => ({ text: `Schreib deine Stadt – jeder bringt einmal +5 Stockwerke!  (${e.leute.size} Bauarbeiter)` }),
      ende(e) { const top = Object.entries(e.pro).sort((a, b) => b[1] - a[1])[0]; return top ? { text: `${e.leute.size} Bauarbeiter! Am meisten gebaut: ${top[0]} (+${top[1]})`, sag: `Am fleißigsten gebaut hat ${top[0]}!`, gut: true } : { text: 'Die Bau-Kolonne hatte frei …', sag: 'Diesmal hat keiner mitgebaut.' }; },
    },
    staedteduell: {
      titel: 'Städte-Duell', icon: '⚔️', dauer: 60, moeglich: () => api.staedte().length >= 2,
      start(e) { const [a, b] = api.staedte(); e.a = a.name; e.b = b.name; e.w = { [e.a]: new Set(), [e.b]: new Set() }; return `Städte-Duell! ${e.a} gegen ${e.b}! Welche Stadt hat in einer Minute mehr Leute im Chat? Der Sieger bekommt fünfzig Stockwerke!`; },
      kommentar(e, p, t) { if (!p.stadt || !e.w[p.stadt]) return; e.w[p.stadt].add(p.id); return false; },
      anzeige: e => { const a = e.w[e.a].size, b = e.w[e.b].size, m = Math.max(1, a, b); return { text: `${e.a} gegen ${e.b} – wer hat mehr Leute im Chat?`, balken: [{ name: '🗼 ' + e.a, wert: a, max: m, farbe: '#3fa0e8' }, { name: '🗼 ' + e.b, wert: b, max: m, farbe: '#ff8fb8' }] }; },
      ende(e) { const a = e.w[e.a].size, b = e.w[e.b].size; if (a === b) return { text: `Unentschieden ${a}:${b}!`, sag: 'Unentschieden!' }; const s = a > b ? e.a : e.b; api.turmWachsen(s, 50); return { text: `${s} gewinnt das Duell (${Math.max(a, b)}:${Math.min(a, b)})! +50 Stockwerke`, sag: `${s} gewinnt das Städte-Duell!`, gut: true }; },
    },
    leuchtsignal: {
      titel: 'Leuchtfeuer-Signal', icon: '🔦', dauer: 50,
      start(e) { e.signal = Date.now() + 10000 + Math.random() * 18000; e.sieger = []; e.zufrueh = new Set(); e.gesagt = false;
        return 'Leuchtfeuer-Signal! Wartet, bis ich Licht an sage. Dann schreibt licht! Die ersten fünf bringen ihrer Stadt fünfzehn Stockwerke. Wer zu früh schreibt, ist raus!'; },
      tick(e) { if (!e.gesagt && Date.now() >= e.signal) { e.gesagt = true; api.sag('Licht an!', 0); api.zustand(); } },
      kommentar(e, p, t) { if (!/^licht/.test(t)) return; if (Date.now() < e.signal) { e.zufrueh.add(p.id); return true; } if (p.stadt && !e.zufrueh.has(p.id) && !e.sieger.includes(p) && e.sieger.length < 5) { e.sieger.push(p); api.turmWachsen(p.stadt, 15); if (e.sieger.length >= 5) e.frueh = true; } return true; },
      anzeige: e => ({ text: Date.now() < e.signal ? `Warte auf „Licht an!“ … nicht zu früh! (${e.zufrueh.size} zu früh)` : `🔦 LICHT AN! „licht“ schreiben!  (${e.sieger.length}/5)` }),
      ende: e => e.sieger.length ? { text: `Am schnellsten: ${e.sieger.map(p => `${p.name} (${p.stadt})`).join(', ')}`, sag: `Am schnellsten war ${api.name(e.sieger[0])} für ${e.sieger[0].stadt}!`, gut: true, id: e.sieger[0].id } : { text: 'Niemand hat das Signal erwischt …', sag: 'Diesmal war keiner schnell genug.' },
    },
    turmquiz: {
      titel: 'Städte-Quiz', icon: '🧠', dauer: 45,
      start(e) { e.f = zufall([['Wo steht der Kölner Dom?', 'köln'], ['Was ist die Hauptstadt von Deutschland?', 'berlin'], ['In welcher Stadt ist das Oktoberfest?', 'münchen'],
        ['Wo ist der Hamburger Hafen?', 'hamburg'], ['Wo steht der Eiffelturm?', 'paris'], ['Wo steht das Kolosseum?', 'rom'], ['In welcher Stadt steht Big Ben?', 'london'],
        ['Was ist die Hauptstadt von Österreich?', 'wien'], ['Woher kommen die Bremer Stadtmusikanten?', 'bremen'], ['Woher kommen Frankfurter Würstchen?', 'frankfurt'],
        ['Woher kommen Nürnberger Lebkuchen?', 'nürnberg'], ['Wo steht das Brandenburger Tor?', 'berlin']]); e.sieger = [];
        return `Städte-Quiz! ${e.f[0]} Die ersten fünf Richtigen bringen ihrer Stadt zehn Stockwerke!`; },
      kommentar(e, p, t) { if (!wortGleich(t, e.f[1]) || t.length > e.f[1].length + 4) return; if (!e.sieger.includes(p) && e.sieger.length < 5) { e.sieger.push(p); if (p.stadt) api.turmWachsen(p.stadt, 10); if (e.sieger.length >= 5) e.frueh = true; } return true; },
      anzeige: e => ({ text: `${e.f[0]}  (${e.sieger.length}/5 richtig)` }),
      ende: e => e.sieger.length ? { text: `Richtig: ${grossKlein(e.f[1])}! Am schnellsten: ${e.sieger.map(p => p.name).join(', ')}`, sag: `Richtig! Am schnellsten war ${api.name(e.sieger[0])}!`, gut: true, id: e.sieger[0].id } : { text: `Lösung: ${grossKlein(e.f[1])}`, sag: 'Diesmal hatte es niemand.' },
    },
    aufholjagd: {
      titel: 'Aufholjagd', icon: '🚀', dauer: 60, moeglich: () => api.staedte().length >= 4,
      start(e) { e.hinten = new Set(api.staedte().slice(3).map(s => s.name)); e.z = {}; e.plus = {}; return 'Aufholjagd! Eine Minute lang wachsen alle Städte ab Platz vier doppelt so schnell. Schreibt eure Stadt!'; },
      kommentar(e, p, t) { if (!p.stadt || !e.hinten.has(p.stadt) || Date.now() - (e.z[p.id] || 0) < 10000) return; e.z[p.id] = Date.now(); e.plus[p.stadt] = (e.plus[p.stadt] || 0) + 2; api.turmWachsen(p.stadt, 2); return false; },
      anzeige: e => ({ text: `Ab Platz 4 wächst jede Stadt doppelt! (${Object.values(e.plus).reduce((a, b) => a + b, 0)} Stockwerke extra)` }),
      ende(e) { const top = Object.entries(e.plus).sort((a, b) => b[1] - a[1])[0]; return top ? { text: `Aufholjagd vorbei! Am meisten aufgeholt: ${top[0]} (+${top[1]})`, sag: `${top[0]} hat am meisten aufgeholt!`, gut: true } : { text: 'Aufholjagd vorbei.' }; },
    },
    // ===== Neue Chat-Spiele (ohne Likes) =====
    rechnen: {
      titel: 'Kopfrechnen', icon: '➕', dauer: 45,
      start(e) { [e.aufg, e.z] = kopfAufgabe(); e.sieger = [];
        return 'Kopfrechnen! Die Aufgabe steht auf der Tafel. Die ersten drei Richtigen gewinnen!'; },
      kommentar(e, p, t) { if (!/^\d{1,4}$/.test(t)) return; if (+t === e.z && !e.sieger.includes(p) && e.sieger.length < 3) { e.sieger.push(p); api.belohne(p, [30, 20, 10][e.sieger.length - 1]); if (e.sieger.length >= 3) e.frueh = true; } return true; },
      anzeige: e => ({ text: `Wie viel ist ${e.aufg}?  (${e.sieger.length}/3 richtig)` }),
      ende: e => e.sieger.length ? { text: `${e.aufg} = ${e.z}! Am schnellsten: ${e.sieger.map(p => p.name).join(', ')}`, sag: `Richtig! Am schnellsten war ${api.name(e.sieger[0])}!`, gut: true, id: e.sieger[0].id } : { text: `${e.aufg} = ${e.z}`, sag: 'Diesmal hatte es niemand.' },
    },
    schaetzen: {
      titel: 'Schätzfrage', icon: '🤔', dauer: 55,
      start(e) { e.f = zufall([['Wie viele Minuten hat ein Tag?', 1440], ['Wie viele Knochen hat ein erwachsener Mensch?', 206], ['Wie hoch ist der Eiffelturm in Metern?', 330], ['Wie viele Sekunden hat ein Tag?', 86400], ['Wie viele Kilometer lang ist der Rhein ungefähr?', 1230], ['Wie viele Meter tief ist der Marianengraben ungefähr?', 11000], ['Wie viele Länder sind Mitglied der Vereinten Nationen?', 193], ['In welchem Jahr sank die Titanic?', 1912], ['Wie viele Stunden hat eine Woche?', 168], ['Wie viele Tasten hat ein normales Klavier?', 88]]); e.t = new Map();
        return `Schätzfrage! ${e.f[0]} Schreibt eine Zahl – wer am nächsten dran ist, gewinnt!`; },
      kommentar(e, p, t) { if (/^\d{1,6}$/.test(t)) { e.t.set(p.id, +t); return true; } },
      anzeige: e => ({ text: `${e.f[0]}  → Zahl schreiben! (${e.t.size} Tipps)` }),
      ende(e) { const r = [...e.t].sort((a, b) => Math.abs(a[1] - e.f[1]) - Math.abs(b[1] - e.f[1])).slice(0, 3).map(([id]) => api.spieler(id)).filter(Boolean);
        if (!r.length) return { text: `Lösung: ${e.f[1]}`, sag: 'Keiner hat geschätzt.' }; r.forEach((p, i) => api.belohne(p, [40, 20, 10][i]));
        return { text: `Lösung: ${e.f[1]} – am nächsten: ${r.map(p => p.name).join(', ')}`, sag: `Am nächsten dran war ${api.name(r[0])}!`, gut: true, id: r[0].id }; },
    },
    hoeherniedriger: {
      titel: 'Höher oder niedriger?', icon: '↕️', dauer: 45,
      start(e) { e.a = 2 + Math.floor(Math.random() * 8); do { e.b = 1 + Math.floor(Math.random() * 10); } while (e.b === e.a); e.w = {};
        return `Höher oder niedriger? Die Zahl ist ${e.a}. Ist die nächste Zahl zwischen 1 und 10 höher oder niedriger? Schreibt höher oder niedriger!`; },
      kommentar(e, p, t) { const w = /^(höher|hoeher|hoch|h)$/.test(t) ? 'h' : /^(niedriger|tiefer|runter|n)$/.test(t) ? 'n' : null; if (w) { e.w[p.id] = w; return true; } },
      anzeige: e => { const h = Object.values(e.w).filter(x => x === 'h').length, n = Object.values(e.w).length - h, m = Math.max(1, h, n); return { text: `Die Zahl ist ${e.a} – kommt jetzt eine höhere oder niedrigere? (1–10)`, balken: [{ name: '⬆️ höher', wert: h, max: m, farbe: '#7fe0c8' }, { name: '⬇️ niedriger', wert: n, max: m, farbe: '#ff8fb8' }] }; },
      ende(e) { const r = e.b > e.a ? 'h' : 'n', ok = Object.entries(e.w).filter(([, x]) => x === r).map(([id]) => api.spieler(id)).filter(Boolean); ok.forEach(p => api.belohne(p, 15));
        return { text: `Die nächste Zahl war ${e.b} – ${r === 'h' ? 'höher' : 'niedriger'}! ${anz(ok.length, 'Gewinner', 'Gewinner')} je 15 🪙`, sag: r === 'h' ? 'Es war höher!' : 'Es war niedriger!', gut: ok.length > 0 }; },
    },
    minderheit: {
      titel: 'Die Minderheit gewinnt', icon: '🙃', dauer: 50,
      start(e) { e.o = zufall([['sonne', 'schatten'], ['meer', 'pool'], ['eis', 'kuchen'], ['muschel', 'seestern'], ['surfen', 'segeln'], ['strand', 'berge']]); e.w = {};
        return `Achtung, Trick-Frage! Schreibt ${e.o[0]} oder ${e.o[1]}! Aber: Es gewinnt, wer zur kleineren Gruppe gehört!`; },
      kommentar(e, p, t) { const i = e.o.indexOf(t); if (i >= 0) { e.w[p.id] = i; return true; } },
      anzeige: e => ({ text: `Schreib „${e.o[0]}“ oder „${e.o[1]}“ – die KLEINERE Gruppe gewinnt! (${Object.keys(e.w).length} Stimmen)` }),
      ende(e) { const z = [0, 0]; Object.values(e.w).forEach(i => z[i]++); if (!z[0] && !z[1]) return { text: 'Niemand hat gewählt …' };
        const sieg = z[0] === z[1] ? -1 : z[0] < z[1] ? 0 : 1, ok = Object.entries(e.w).filter(([, i]) => sieg < 0 || i === sieg).map(([id]) => api.spieler(id)).filter(Boolean); ok.forEach(p => api.belohne(p, sieg < 0 ? 10 : 25));
        return { text: sieg < 0 ? `Gleichstand ${z[0]}:${z[1]} – alle bekommen 10 🪙` : `${grossKlein(e.o[sieg])} war die Minderheit (${z[0]}:${z[1]}) – je 25 🪙!`, sag: sieg < 0 ? 'Gleichstand! Alle gewinnen ein bisschen.' : `Die Minderheit war ${e.o[sieg]}!`, gut: true }; },
    },
    einzigezahl: {
      titel: 'Einzige Zahl', icon: '1️⃣', dauer: 55,
      start(e) { e.z = new Map(); return 'Einzige Zahl! Schreibt eine Zahl von 1 bis 20. Es gewinnt die kleinste Zahl, die nur einer geschrieben hat!'; },
      kommentar(e, p, t) { if (/^\d{1,2}$/.test(t) && +t >= 1 && +t <= 20) { e.z.set(p.id, +t); return true; } },
      anzeige: e => ({ text: `Zahl von 1–20 schreiben – die kleinste, die NUR EINER hat, gewinnt! (${e.z.size} Tipps)` }),
      ende(e) { const f = {}; e.z.forEach(z => f[z] = (f[z] || 0) + 1); const z = Object.keys(f).map(Number).filter(x => f[x] === 1).sort((a, b) => a - b)[0];
        if (z == null) return { text: 'Keine Zahl war einzigartig …', sag: 'Diesmal hatte keiner eine einzigartige Zahl.' };
        const p = api.spieler([...e.z].find(([, x]) => x === z)[0]); api.belohne(p, 50); return { text: `${p.name} gewinnt mit der ${z}! +50 🪙`, sag: `${api.name(p)} gewinnt!`, gut: true, id: p.id }; },
    },
    zaehlen: {
      titel: 'Zählt bis 15!', icon: '🔢', dauer: 60,
      start(e) { e.n = 0; e.letzter = null; e.dabei = new Set(); return 'Teamwork! Zählt zusammen bis fünfzehn. Jeder schreibt die nächste Zahl, aber niemand zweimal hintereinander!'; },
      kommentar(e, p, t) { if (!/^\d{1,2}$/.test(t)) return; if (+t === e.n + 1 && p.id !== e.letzter) { e.n++; e.letzter = p.id; e.dabei.add(p); if (e.n >= 15) e.frueh = true; } return true; },
      anzeige: e => ({ text: `Zählt gemeinsam bis 15 – nächste Zahl: ${e.n + 1}  (nicht zweimal hintereinander)`, rennen: [{ name: 'gezählt', wert: e.n, max: 15 }] }),
      ende(e) { if (e.n >= 15) { e.dabei.forEach(p => api.belohne(p, 20)); return { text: `Geschafft bis 15! ${anz(e.dabei.size, 'Zähler', 'Zähler')} je 20 🪙`, sag: 'Geschafft! Ihr habt bis fünfzehn gezählt!', gut: true }; }
        return { text: `Bis ${e.n} gezählt – knapp!`, sag: 'Knapp! Beim nächsten Mal schafft ihr es.' }; },
    },
    strandwoerter: {
      titel: 'Strandwörter', icon: '🏖️', dauer: 60,
      start(e) { e.liste = ['sand', 'welle', 'sonne', 'palme', 'muschel', 'möwe', 'krabbe', 'boot', 'eis', 'handtuch', 'liege', 'schirm', 'surfbrett', 'seestern', 'qualle', 'strandkorb', 'leuchtturm', 'düne', 'meer', 'insel']; e.gefunden = new Map(); e.pro = {};
        return 'Strandwörter! Schreibt Wörter, die man am Strand findet. Jedes neue Wort bringt Muschel-Taler!'; },
      kommentar(e, p, t) { const w = e.liste.find(x => wortGleich(t, x) && t.length <= x.length + 2); if (!w) return; if (!e.gefunden.has(w) && (e.pro[p.id] || 0) < 4) { e.gefunden.set(w, p); e.pro[p.id] = (e.pro[p.id] || 0) + 1; api.belohne(p, 5); } return true; },
      anzeige: e => ({ text: `Strandwörter gefunden: ${e.gefunden.size} / ${e.liste.length}${e.gefunden.size ? '  · ' + [...e.gefunden.keys()].slice(-4).join(', ') : ''}` }),
      ende(e) { if (!e.gefunden.size) return { text: 'Kein Strandwort gefunden …' }; const top = Object.entries(e.pro).sort((a, b) => b[1] - a[1])[0], p = api.spieler(top[0]);
        return { text: `${e.gefunden.size} Strandwörter gefunden! Die meisten: ${p.name}`, sag: `Ihr habt viele Strandwörter gefunden! Die meisten hatte ${api.name(p)}.`, gut: true, id: p.id }; },
    },
    losziehung: {
      titel: 'Losziehung', icon: '🎟️', dauer: 45,
      start(e) { e.lose = new Set(); return 'Losziehung! Schreibt los, und ihr landet im Lostopf. Am Ende ziehe ich drei Gewinner!'; },
      kommentar(e, p, t) { if (/^los+$/.test(t)) { e.lose.add(p); return true; } },
      anzeige: e => ({ text: `Schreib „los“ für den Lostopf! (${e.lose.size} Lose)` }),
      ende(e) { const l = [...e.lose].sort(() => Math.random() - .5).slice(0, 3); if (!l.length) return { text: 'Der Lostopf blieb leer …' }; l.forEach((p, i) => api.belohne(p, [40, 25, 15][i]));
        return { text: `Gezogen: ${l.map(p => p.name).join(', ')}`, sag: `Die Gewinner sind ${namenText(l)}!`, gut: true, id: l[0].id }; },
    },
    geheimwort: {
      titel: 'Geheimwort', icon: '🔐', dauer: 60,
      start(e) { e.wort = zufall(['SONNENBRILLE', 'KOKOSNUSS', 'STRANDKORB', 'WASSERBALL', 'SANDBURG', 'FLASCHENPOST', 'HAENGEMATTE', 'SCHATZKARTE']); e.t0 = Date.now(); e.sieger = null;
        return 'Geheimwort! Nach und nach decke ich Buchstaben auf. Wer das Wort zuerst errät, gewinnt. Je früher, desto mehr Muschel-Taler!'; },
      offen: e => Math.min(e.wort.length - 1, 1 + Math.floor((Date.now() - e.t0) / 7000)),
      kommentar(e, p, t) { if (e.sieger || !wortGleich(t, e.wort)) return; e.sieger = p; e.punkte = Math.max(15, 60 - 6 * DEFS.geheimwort.offen(e)); api.belohne(p, e.punkte); e.frueh = true; return true; },
      anzeige: e => { const n = DEFS.geheimwort.offen(e), idx = [...e.wort].map((_, i) => i).sort((a, b) => ((a * 7) % 11) - ((b * 7) % 11)).slice(0, n); return { text: `Welches Wort?  ${[...e.wort].map((c, i) => idx.includes(i) ? c : '_').join(' ')}` }; },
      ende: e => e.sieger ? { text: `${e.sieger.name} hat's: ${e.wort}! +${e.punkte} 🪙`, sag: `${api.name(e.sieger)} hat das Geheimwort erraten!`, gut: true, id: e.sieger.id } : { text: `Das Wort war: ${e.wort}`, sag: 'Das Geheimwort hat diesmal keiner erraten.' },
    },
    schatzkarte: {
      titel: 'Schatzkarte', icon: '🗺️', dauer: 50,
      start(e) { e.ziel = 'abc'[Math.floor(Math.random() * 3)] + (1 + Math.floor(Math.random() * 3)); e.w = {}; return 'Schatzkarte! Der Schatz liegt in einem von neun Feldern. Schreibt A1 bis C3!'; },
      kommentar(e, p, t) { const m = t.replace(/\s/g, '').match(/^([abc])([123])$|^([123])([abc])$/); if (m) { e.w[p.id] = m[1] ? m[1] + m[2] : m[4] + m[3]; return true; } },
      anzeige: e => ({ text: `Wo liegt der Schatz? Schreib A1, B2, C3 … (${Object.keys(e.w).length} Tipps)` }),
      ende(e) { const ok = Object.entries(e.w).filter(([, f]) => f === e.ziel).map(([id]) => api.spieler(id)).filter(Boolean); ok.forEach(p => api.belohne(p, 30));
        return { text: `Der Schatz lag in ${e.ziel.toUpperCase()}! ${anz(ok.length, 'Finder', 'Finder')} je 30 🪙`, sag: ok.length ? `Gefunden! ${anz(ok.length, 'Schatzsucher', 'Schatzsucher')} lagen richtig!` : 'Diesmal hat niemand den Schatz gefunden.', gut: ok.length > 0 }; },
    },
    reaktion: {
      titel: 'Reaktions-Test', icon: '⚡', dauer: 50,
      start(e) { e.signal = Date.now() + 12000 + Math.random() * 20000; e.sieger = []; e.zufrueh = new Set(); e.gesagt = false;
        return 'Reaktions-Test! Wartet auf mein Signal. Sobald ich jetzt sage, schreibt jetzt! Wer zu früh schreibt, ist raus!'; },
      tick(e) { if (!e.gesagt && Date.now() >= e.signal) { e.gesagt = true; api.sag('Jetzt!', 0); api.zustand(); } },
      kommentar(e, p, t) { if (!/^jetzt+!*$/.test(t)) return; if (Date.now() < e.signal) { e.zufrueh.add(p.id); return true; } if (!e.zufrueh.has(p.id) && !e.sieger.includes(p) && e.sieger.length < 3) { e.sieger.push(p); api.belohne(p, [35, 20, 10][e.sieger.length - 1]); if (e.sieger.length >= 3) e.frueh = true; } return true; },
      anzeige: e => ({ text: Date.now() < e.signal ? `Warte auf das Signal … nicht zu früh schreiben! (${e.zufrueh.size} zu früh)` : `⚡ JETZT! „jetzt“ schreiben!  (${e.sieger.length}/3)` }),
      ende: e => e.sieger.length ? { text: `Am schnellsten: ${e.sieger.map(p => p.name).join(', ')}`, sag: `Am schnellsten war ${api.name(e.sieger[0])}!`, gut: true, id: e.sieger[0].id } : { text: 'Niemand hat rechtzeitig reagiert …', sag: 'Diesmal war keiner schnell genug.' },
    },
    satzende: {
      titel: 'Satz-Ende', icon: '✍️', dauer: 50,
      start(e) { e.s = zufall(['Am Strand esse ich am liebsten …', 'Mein Traum-Urlaub geht nach …', 'Das Beste am Sommer ist …', 'Auf meiner Insel gäbe es immer …']); e.dabei = new Set();
        return `Satz-Ende! Vervollständigt: ${e.s} Unter allen Antworten verlose ich Muschel-Taler!`; },
      kommentar(e, p, t) { if (/^[a-zäöüß ]{2,30}$/.test(t) && t.split(' ').length <= 4 && !e.dabei.has(p)) { e.dabei.add(p); api.belohne(p, 3); return true; } },
      anzeige: e => ({ text: `${e.s}  → in den Chat! (${e.dabei.size} Antworten)` }),
      ende(e) { const l = [...e.dabei]; if (!l.length) return { text: 'Keine Antworten …' }; const p = zufall(l); api.belohne(p, 30); return { text: `${l.length} Antworten – ausgelost: ${p.name} (+30 🪙)`, sag: `Ausgelost wurde ${api.name(p)}!`, gut: true, id: p.id }; },
    },
    ...quizEvent('hauptstadt', 'Hauptstadt-Quiz', '🌍', 'Hauptstadt-Quiz! Wie heißt die Hauptstadt von', [['Portugal', 'lissabon'], ['Norwegen', 'oslo'], ['Polen', 'warschau'], ['Ungarn', 'budapest'], ['Australien', 'canberra'], ['Kanada', 'ottawa'], ['Brasilien', 'brasilia'], ['Ägypten', 'kairo'], ['Island', 'reykjavik'], ['Dänemark', 'kopenhagen'], ['Irland', 'dublin'], ['Finnland', 'helsinki']], (f) => `${f[0]}?`),
    ...quizEvent('wissen', 'Wissens-Quiz', '💡', 'Wissens-Quiz! Die Frage ist:', [['Welcher Planet ist der größte in unserem Sonnensystem?', 'jupiter'], ['Welches Metall hat das Zeichen Fe?', 'eisen'], ['Wer hat die Relativitätstheorie aufgestellt?', 'einstein'], ['Welches Organ ist das größte beim Menschen?', 'haut'], ['In welchem Land steht Machu Picchu?', 'peru'], ['Wer schrieb Faust?', 'goethe'], ['Wie heißt der längste Fluss Europas?', 'wolga'], ['Wie heißt die Währung in Japan?', 'yen'], ['Welcher Fluss fließt durch Köln?', 'rhein'], ['Welches Gas atmen wir zum Leben ein?', 'sauerstoff']], (f) => f[0], true),
    ...quizEvent('lueckenwort', 'Lückenwort', '🧩', 'Lückenwort! Welches Wort ist das:', SCHWER.map(w => [[...w].map(c => /[AEIOU]/.test(c) ? '_' : c).join(' '), w.toLowerCase()]), (f) => f[0], true),
    ...quizEvent('rueckwaerts', 'Rückwärts-Wort', '🔄', 'Rückwärts gelesen! Welches Wort steht hier rückwärts:', SCHWER.map(w => [[...w].reverse().join(''), w.toLowerCase()]), (f) => f[0], true),
    ...quizEvent('vokabel', 'Vokabel-Blitz', '📖', 'Vokabel-Blitz! Was heißt das auf Deutsch:', [['lighthouse', 'leuchtturm'], ['seahorse', 'seepferdchen'], ['jellyfish', 'qualle'], ['treasure', 'schatz'], ['shipwreck', 'schiffswrack'], ['compass', 'kompass'], ['turtle', 'schildkröte'], ['lifeguard', 'rettungsschwimmer'], ['thunderstorm', 'gewitter'], ['seagull', 'möwe']], (f) => `„${f[0]}“`, true),
    ...quizEvent('logik', 'Logik-Reihe', '🔍', 'Logik-Reihe! Welche Zahl kommt als Nächstes:', [['2, 4, 8, 16, ?', '32'], ['1, 1, 2, 3, 5, 8, ?', '13'], ['1, 4, 9, 16, 25, ?', '36'], ['3, 6, 12, 24, ?', '48'], ['2, 3, 5, 7, 11, ?', '13'], ['1, 3, 6, 10, 15, ?', '21'], ['81, 27, 9, ?', '3'], ['5, 11, 23, 47, ?', '95'], ['1, 2, 6, 24, ?', '120'], ['100, 91, 82, 73, ?', '64']], (f) => f[0], true),
  };

  const NEU = neueSpiele(api); Object.assign(DEFS, NEU.DEFS);   // Spiele mit eigener Mechanik (spiele.mjs)
  for (const d of Object.values(DEFS)) d.dauer = CFG.events?.dauerSek ?? 60;   // jedes Event dauert 1 Minute

  // Live-Kommentare während der Events (Anna kommentiert, solange nichts anderes ansteht)
  const TEAMNAME = { rot: 'Rot', blau: 'Blau', gelb: 'Gelb', gruen: 'Grün', muschel: 'Muschel', kokos: 'Kokos' };
  const rest = e => Math.max(0, Math.round((e.ende - Date.now()) / 1000));
  const LIVE = {
    sturmflut: e => { const f = e.ziel - e.stand; return f <= 0 ? null : zufall([`Noch ${zahl(f)} Likes … der Deich wackelt!`, `${rest(e)} Sekunden … noch ${zahl(f)} Likes! … Haltet den Deich!`, f < e.ziel * .25 ? 'Fast geschafft … nur noch ein bisschen!' : `Die Wellen werden höher … liked, liked, liked!`]); },
    krabbenrennen: e => { const r = Object.entries(e.teams).sort((a, b) => b[1] - a[1]); if (!r[0][1]) return 'Die Krabben stehen am Start … schreibt rot, blau, gelb oder grün!'; return zufall([`Team ${TEAMNAME[r[0][0]]} liegt vorne! … Aber ${TEAMNAME[r[1][0]]} holt auf!`, `Was für ein Rennen … ${TEAMNAME[r[0][0]]} vorne, … ${TEAMNAME[r[1][0]]} direkt dahinter!`, `Noch ${rest(e)} Sekunden … Team ${TEAMNAME[r[0][0]]} führt!`]); },
    teamduell: e => { const [a, b] = e.t.muschel >= e.t.kokos ? ['muschel', 'kokos'] : ['kokos', 'muschel']; return e.t[a] === e.t[b] ? 'Gleichstand! … Wer legt nach?' : zufall([`Team ${TEAMNAME[a]} liegt vorne … ${zahl(e.t[a])} zu ${zahl(e.t[b])}!`, `Kommt schon, Team ${TEAMNAME[b]} … ihr könnt das noch drehen!`]); },
    gluecksrad: () => ['Das Rad dreht sich … und dreht sich …', 'Wer wird es? … Spannung!', 'Langsamer … langsamer …'],
    zahlenraten: e => e.hinweis ? zufall([`${e.hinweis.replace(/ ⬆️| ⬇️/, '')} … weiter raten!`, `Heiß oder kalt? … ${e.hinweis.replace(/ ⬆️| ⬇️/, '')}!`]) : 'Eine Zahl zwischen eins und hundert … wer traut sich?',
    strandparty: e => e.boom ? 'Die Party kocht! … Weiter so!' : `Noch ${zahl(Math.max(0, e.ziel - e.stand))} Likes … bis zum Feuerwerk!`,
    moewenalarm: e => [`Noch ${5 - e.faenger.length} Plätze … schreibt fang!`, 'Die Möwe fliegt Kreise … fangt sie!', e.faenger.length ? `${e.faenger.length} haben schon zugegriffen … wer noch?` : 'Noch hat niemand die Möwe erwischt!'],
    muschelregen: e => [`Noch ${rest(e)} Sekunden … jedes Like zählt doppelt!`, 'Es regnet Muscheln … jetzt liken lohnt sich doppelt!', 'Die Häuser wachsen gerade doppelt so schnell!'],
    bauturbo: e => [`Noch ${rest(e)} Sekunden Bau-Turbo … dreifache Muschel-Taler!`, 'Die Krabben bauen im Turbo-Tempo!', 'Jetzt liken … dreifach für euer Haus!'],
    sternschnuppe: e => [`${e.wuensche.size} Wünsche … schnell, schreibt wunsch!`, 'Was wünscht ihr euch? … Schreibt wunsch!', 'Augen zu … und wünschen!'],
    wortjagd: e => [`Das Wort ist ${e.wort.toLowerCase()} … wer ist am schnellsten?`, `Noch ${3 - e.sieger.length} Plätze … schnell tippen!`],
    cocktail: () => ['Mango, Kokos oder Ananas … was kommt in den Cocktail?', 'Lecker … ich bin gespannt, was ihr mixt!'],
    ballons: e => [`Schon ${e.geplatzt} Ballons geplatzt … liked weiter!`, 'Peng! … Wer bringt den nächsten Ballon zum Platzen?'],
    blumen: e => [`Schon ${e.p.size} Blumen … schreibt blume!`, 'Die Wiese wird immer bunter!'],
    emojiraetsel: () => ['Schaut euch die Emojis an … welches Wort ist gemeint?', 'Kleiner Tipp … setzt die Bilder zu einem Wort zusammen!', 'Wer errät es zuerst?'],
    volleyball: e => { const [a, b] = e.t.links >= e.t.rechts ? ['Links', 'Rechts'] : ['Rechts', 'Links']; return [`Team ${a} liegt vorne … Team ${b}, gebt alles!`, 'Was für ein Ballwechsel!']; },
    eiswagen: e => [`Noch ${zahl(Math.max(0, e.ziel - e.stand))} Likes … bis zum Eiswagen!`, 'Ich höre schon die Eiswagen-Musik …'],
    glueckszahl: e => [`Schon ${Object.keys(e.tipps).length} Tipps … eins bis zehn!`, 'Welche Zahl bringt heute Glück?'],
    strandquiz: e => [`${e.f[0]} … A, B oder C?`, 'Wer weiß es?'],
    surfcontest: e => { const t = Object.entries(e.punkte).sort((a, b) => b[1] - a[1])[0]; return [t && t[1] ? `${api.name(api.spieler(t[0]))} reitet gerade ganz vorne!` : 'Schreibt surf, immer wieder!', 'Was für Wellen heute!']; },
    kokoswurf: e => { const t = Object.entries(e.w).sort((a, b) => b[1] - a[1])[0]; return [t ? `Bester Wurf bisher … ${t[1]} Meter!` : 'Schreibt wurf … und die Kokosnuss fliegt!', 'Wer wirft am weitesten?']; },
    inselfoto: e => [`Schon ${e.f.length} auf dem Foto … schreibt cheese!`, 'Alle lächeln … gleich mache ich das Foto!'],
    tauziehen: e => { const [a, b] = e.t.muschel >= e.t.seestern ? ['Muschel', 'Seestern'] : ['Seestern', 'Muschel']; return [`Team ${a} zieht gerade stärker … Team ${b}, haltet dagegen!`, 'Hau ruck! … Hau ruck!']; },
    buchstabensalat: () => ['Schaut euch die Buchstaben genau an …', 'Wer bringt die Buchstaben in die richtige Reihenfolge?'],
    wuerfeln: e => [`Schon ${Object.keys(e.w).length} Würfe … schreibt würfel!`, 'Wer würfelt eine Sechs?'],
    papagei: e => [`Noch ${5 - e.sieger.length} Plätze … sprecht dem Papagei nach!`, 'Der Papagei wartet …'],
    regenbogen: e => { const fehlt = ['rot', 'orange', 'gelb', 'grün', 'blau', 'lila'].filter(f => !e.f[f]); return fehlt.length ? [`Es fehlen noch … ${fehlt.join(', ')}!`] : null; },
    likerekord: e => [`Schon ${zahl(e.stand)} Likes … der Rekord liegt bei ${zahl(e.rekord)}!`, 'Schneller, schneller!'],
    motto: e => { const z = [0, 0, 0]; Object.values(e.st).forEach(i => z[i]++); const m = z.indexOf(Math.max(...z)); return z[m] ? [`${e.wahl[m]} liegt vorne!`] : ['Eins, zwei oder drei?']; },
    mysterybox: e => [`Schon ${Object.keys(e.b).length} Boxen offen … schreibt box!`, 'Was wohl in eurer Box ist?'],
    werbinich: e => { const n = Math.min(3, 1 + Math.floor((Date.now() - e.t0) / 20000)); return [`${['Erster', 'Zweiter', 'Dritter'][n - 1]} Hinweis: ${e.r[2][n - 1]}`]; },
    hausparty: e => [`Schon ${e.g.size} Gäste … schreibt party!`, `Bei ${api.name(e.p)} ist was los!`],
    leuchtturm: e => { const f = e.ziel - e.stand; return f <= 0 ? null : [`Noch ${zahl(f)} Likes … dann leuchtet er!`, 'Es flackert schon … weiter liken!']; },
    nachbarhilfe: e => [`Schon ${e.summe} Muschel-Taler für ${api.name(e.p)} … liked weiter!`, 'Gemeinsam baut es sich schneller!'],
    inselgruss: e => [e.g.size ? `Schon ${e.g.size} Grüße … schreibt moin!` : 'Sagt doch mal moin!', 'Jeder Gruß bringt zehn Muschel-Taler!'],
    schatzkiste: () => ['Eins, zwei oder drei … wo ist das Gold?', 'Nur eine Kiste ist die richtige!'],
    wahrfalsch: e => [`${e.f[0]} … wahr oder falsch?`, 'Was meint ihr?'],
    inselkoenig: e => { const t = Object.entries(e.l).sort((a, b) => b[1] - a[1])[0]; return [t ? `${api.name(api.spieler(t[0]))} sitzt gerade auf dem Thron!` : 'Der Thron ist noch frei … liked los!', 'Wer holt sich die Krone?']; },
    inselfarbe: () => ['Rot, blau oder grün?', 'Welche Farbe gewinnt?'],
    sonnencreme: e => [`Noch ${10 - e.l.length} Plätze! Schreibt creme!`],
    eisbestellung: () => ['Vanille, Schoko oder Erdbeere?', 'Was esst ihr am liebsten?'],
    piratenschatz: e => { const f = e.ziel - e.stand; return f <= 0 ? null : [`Noch ${zahl(f)} Likes!`, 'Das Schloss wackelt!']; },
    gluecksmuschel: e => [`Schon ${e.l.size} im Lostopf!`, 'Schreibt muschel!'],
    happyhour: () => ['Jedes Like zählt doppelt!', 'Jetzt liken lohnt sich!'],
    reimzeit: e => [`Was reimt sich auf ${e.r[0]}?`],
    bootsrennen: e => [e.t.segel === e.t.motor ? 'Kopf an Kopf!' : `${e.t.segel > e.t.motor ? 'Das Segelboot' : 'Das Motorboot'} liegt vorne!`],
    urlaubsziel: () => ['Strand, Berge oder Stadt?'],
    kompliment: e => [`Schon ${e.g.size} Komplimente!`, 'Schreibt schön oder toll!'],
    abstimmung: e => { const z = e.wahl.map(() => 0); Object.values(e.st).forEach(i => z[i]++); const m = z.indexOf(Math.max(...z)), sum = z.reduce((a, b) => a + b, 0);
      if (!sum) return ['Was sollen wir bauen? … 1, 2 oder 3!', `${e.wahl.map((w, i) => `${i + 1} … ${w.name}`).join(', ')}. … Ihr entscheidet!`];
      const zweit = z.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0])[1];
      return [`${e.wahl[m].name} liegt vorne … mit ${z[m] === 1 ? 'einer Stimme' : z[m] + ' Stimmen'}!`, sum === 1 ? `Die erste Stimme ist da … für ${e.wahl[m].name}!` : `Schon ${sum} Stimmen … ${e.wahl[m].name} führt!`, zweit && zweit[0] ? `${e.wahl[zweit[1]].name} ist dicht dran … noch ist alles offen!` : `Wer stimmt noch ab? … 1, 2 oder 3!`, `Noch ${rest(e)} Sekunden … stimmt ab!`]; },
  };

  const PREIS = {
    ahoiruf: 'Die ersten fünf bekommen je fünfzehn Muschel-Taler.', sandburg: 'Bei zwölf Baumeistern bekommt jeder zehn Muschel-Taler.',
    sturmflut: 'Hält der Deich, bekommen alle Helfer zwanzig Muschel-Taler.', gluecksrad: 'Der Gewinner bekommt bis zu fünfhundert Muschel-Taler, ein goldenes Dach oder einen Pool.',
    krabbenrennen: 'Das Siegerteam bekommt fünfundzwanzig Muschel-Taler.', teamduell: 'Jeder im Siegerteam bekommt dreißig Muschel-Taler.',     zahlenraten: 'Wer die Zahl errät, bekommt hundert Muschel-Taler.',
    strandparty: 'Ist die Stimmung voll, gibt es ein Feuerwerk und fünfzehn Muschel-Taler für alle.', moewenalarm: 'Jeder Fänger bekommt zwanzig Muschel-Taler.',
    sternschnuppe: 'Einer von euch bekommt einen Anbau geschenkt.', abstimmung: 'Das Gebäude mit den meisten Stimmen wird gebaut. Ist es fertig, verlose ich dort einen Job!',
    wortjagd: 'Die Schnellsten bekommen vierzig, fünfundzwanzig und fünfzehn Muschel-Taler.', cocktail: 'Wer die beliebteste Zutat wählt, bekommt fünfzehn Muschel-Taler.',
    emojiraetsel: 'Die richtige Lösung bringt fünfzig Muschel-Taler.',
    volleyball: 'Das Siegerteam bekommt fünfundzwanzig Muschel-Taler.', eiswagen: 'Kommt der Eiswagen, gibt es fünfzehn Muschel-Taler für jeden, der geliked hat.',
    glueckszahl: 'Alle mit der richtigen Zahl bekommen dreißig Muschel-Taler.', strandquiz: 'Jede richtige Antwort bringt zwanzig Muschel-Taler.',     surfcontest: 'Der beste Surfer bekommt sechzig Muschel-Taler.', kokoswurf: 'Der weiteste Wurf bringt vierzig Muschel-Taler.', inselfoto: 'Alle auf dem Foto bekommen acht Muschel-Taler.',
    tauziehen: 'Das stärkste Team bekommt fünfundzwanzig Muschel-Taler.', buchstabensalat: 'Die richtige Lösung bringt fünfzig Muschel-Taler.', wuerfeln: 'Jede Sechs bringt dreißig Muschel-Taler.',
    papagei: 'Die ersten fünf bekommen je zwanzig Muschel-Taler.',     likerekord: 'Brecht ihr den Rekord, bekommt jeder fünfundzwanzig Muschel-Taler.', motto: 'Wer das Gewinner-Motto wählt, bekommt zehn Muschel-Taler.', werbinich: 'Wer mich zuerst errät, bekommt fünfzig Muschel-Taler.',
    hausbesuch: 'Der Besuchte bekommt fünfundzwanzig Muschel-Taler.', muschelregen: 'Eine Minute lang wächst jedes Haus doppelt so schnell.', bauturbo: 'Eine Minute lang wächst jedes Haus dreimal so schnell.',
    ballons: 'Jeder geplatzte Ballon bringt zehn Muschel-Taler.', blumen: 'Bei fünfundzwanzig Blumen bekommen alle Gärtner fünfzehn Muschel-Taler.', regenbogen: 'Ist der Regenbogen komplett, bekommen alle Maler zwanzig Muschel-Taler.',
    hausparty: 'Jeder Gast bekommt zehn Muschel-Taler, der Gastgeber fünf pro Gast.', leuchtturm: 'Leuchtet er, bekommen alle Helfer zwanzig Muschel-Taler.',
    nachbarhilfe: 'Der fleißigste Helfer bekommt dreißig Muschel-Taler.', inselgruss: 'Jeder Gruß bringt zehn Muschel-Taler.', schatzkiste: 'Wer die richtige Kiste wählt, bekommt dreißig Muschel-Taler.',
    wahrfalsch: 'Jede richtige Antwort bringt zwanzig Muschel-Taler.', inselkoenig: 'Der Inselkönig bekommt sechzig Muschel-Taler.',
    inselfarbe: 'Wer die Gewinnerfarbe wählt, bekommt zehn Muschel-Taler.', sonnencreme: 'Die ersten zehn bekommen fünfzehn Muschel-Taler.', eisbestellung: 'Die Fans der Gewinnersorte bekommen fünfzehn Muschel-Taler.',
    piratenschatz: 'Geht die Kiste auf, bekommen alle Helfer fünfundzwanzig Muschel-Taler.', gluecksmuschel: 'Einer gewinnt achtzig Muschel-Taler.', happyhour: 'Jedes Like zählt doppelt.',
    reimzeit: 'Jeder der ersten zehn Reime bringt zehn Muschel-Taler.', bootsrennen: 'Das Siegerboot bekommt fünfundzwanzig Muschel-Taler.', urlaubsziel: 'Die Mehrheit bekommt zehn Muschel-Taler.',
    kompliment: 'Jedes Kompliment bringt fünf Muschel-Taler, ab zehn gibt es einen Bonus.',
    mysterybox: 'In jeder Box stecken zwischen drei und fünfzig Muschel-Taler.',
    staedteneu: 'Jede neue Stadt startet mit zwanzig Stockwerken.', baukolonne: 'Jeder bringt seiner Stadt fünf Stockwerke.', staedteduell: 'Die Siegerstadt bekommt fünfzig Stockwerke.',
    leuchtsignal: 'Die ersten fünf bringen ihrer Stadt je fünfzehn Stockwerke.', turmquiz: 'Jede richtige Antwort bringt der eigenen Stadt zehn Stockwerke.', aufholjagd: 'Ab Platz vier wächst jede Stadt doppelt.',
    rechnen: 'Die schnellsten drei bekommen dreißig, zwanzig und zehn Muschel-Taler.', schaetzen: 'Wer am nächsten dran ist, bekommt vierzig Muschel-Taler.',
    hoeherniedriger: 'Jeder richtige Tipp bringt fünfzehn Muschel-Taler.', minderheit: 'Die kleinere Gruppe bekommt je fünfundzwanzig Muschel-Taler.',
    einzigezahl: 'Der Gewinner bekommt fünfzig Muschel-Taler.', zaehlen: 'Schafft ihr es bis fünfzehn, bekommt jeder Zähler zwanzig Muschel-Taler.',
    strandwoerter: 'Jedes neue Strandwort bringt fünf Muschel-Taler.', losziehung: 'Drei Gewinner bekommen bis zu vierzig Muschel-Taler.',
    geheimwort: 'Je früher du es errätst, desto mehr Muschel-Taler, bis zu sechzig.', schatzkarte: 'Jeder Finder bekommt dreißig Muschel-Taler.',
    reaktion: 'Die schnellsten drei bekommen bis zu fünfunddreißig Muschel-Taler.', satzende: 'Jede Antwort bringt drei Muschel-Taler, einer gewinnt dreißig.',
    hauptstadt: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.', wissen: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.',
    lueckenwort: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.', rueckwaerts: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.',
    vokabel: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.', logik: 'Die schnellsten drei bekommen bis zu vierzig Muschel-Taler.',
  };
  for (const [id, f] of Object.entries(NEU.LIVE)) LIVE[id] = f;
  // Wer während eines Events Muschel-Taler bekommt, zählt als Gewinner (für die Ansage am Ende)
  const belohneEcht = api.belohne;
  api.belohne = (p, n, x) => { if (ev && p && !x?.trost) (ev._belohnt ||= new Map()).set(p.id, p); belohneEcht(p, n, x); };
  const namenText = ps => { const n = ps.slice(0, 2).map(p => api.name(p)); return n.join(' und ') + (ps.length > 2 ? ' … und noch mehr von euch' : ''); };   // höchstens zwei Namen sprechen (spart Sprach-Kontingent), alle stehen auf der Tafel

  Object.assign(PREIS, NEU.PREIS);
  function starte(id) {
    const d = DEFS[id]; ev = { id, d, t0: Date.now(), ende: Date.now() + d.dauer * 1000 }; ergebnis = null;
    naechstes = Date.now() + MIN;                           // fester Takt: alle 2 Minuten ein Event (von Start zu Start)
    const ansage = d.start(ev); verlauf = [id, ...verlauf].slice(0, 12); api.eventMerken?.(id);
    api.sende({ typ: 'eventStart', id });
    api.sag(ansage, 0, api.ersatzSatz?.()); if (PREIS[id] && !/bekomm|gewinn|Muschel-Taler/.test(ansage) && api.gratis(PREIS[id])) api.sag(PREIS[id], 0); api.zustand();   // zwei kurze Sätze statt einem langen
  }
  function beende() {
    const r = ev.d.ende(ev) || {}, gew = [...(ev._belohnt?.values() || [])];
    // Gewinner immer nennen (gesprochen und im Ergebnis), falls der Satz sie noch nicht enthält
    if (gew.length && ev.id !== 'hausbesuch') {
      const erster = api.name(gew[0]);
      if (!r.sag || !r.sag.includes(erster)) r.sag = (r.sag ? r.sag + ' … ' : '') + (gew.length === 1 ? api.spruch('gewinnerEins', { name: erster }) : api.spruch('gewinnerMehrere', { name: namenText(gew) }));
      r.gewinnerText = '🏆 ' + gew.slice(0, 4).map(p => p.name).join(', ') + (gew.length > 4 ? ` +${gew.length - 4}` : '');
    }
    ergebnis = { ...r, titel: ev.titel || ev.d.titel, icon: ev.icon || ev.d.icon, id: ev.id, bis: Date.now() + 10000 };
    api.sende({ typ: 'eventEnde', id: ev.id, gut: !!r.gut, spielerId: r.id });
    if (r.sag) api.sag(r.sag, 0);
    ev = null; naechstes = Math.max(naechstes, Date.now() + 20000); api.zustand();
  }
  // Jedes zweite Event ist ein Leuchtturm-Event (halb Häuser, halb Leuchttürme) – das erste als 2. Event nach dem Start
  // Pro Stream (Programmstart) neu gemischt: „Neue Städte willkommen“ immer zuerst, die anderen fünf in zufälliger Reihenfolge –
  // innerhalb des Streams wiederholt sich diese Reihenfolge dann immer gleich
  const TURM_FOLGE = ['staedteneu', ...['baukolonne', 'staedteduell', 'leuchtsignal', 'turmquiz', 'aufholjagd'].sort(() => Math.random() - .5)];
  let eventZahl = 0, turmNr = 0; const ersteWahl = 1 + Math.floor(Math.random() * 4);   // erste Bau-Abstimmung irgendwo unter den ersten vier Events
  const mischen = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function waehle() {
    eventZahl++;
    if (CFG.leuchtturm?.an !== false && eventZahl % 2 === 0) for (let k = 0; k < TURM_FOLGE.length; k++) { const id = TURM_FOLGE[turmNr++ % TURM_FOLGE.length]; if (!DEFS[id].moeglich || DEFS[id].moeglich()) return id; }
    if (!verlauf.slice(0, 3).includes('abstimmung') && (eventZahl === ersteWahl || (eventZahl > ersteWahl && Math.random() < .3)) && (!DEFS.abstimmung.moeglich || DEFS.abstimmung.moeglich())) return 'abstimmung';
    // Zwei zufällige Stapel im Wechsel: Spiele mit eigener Mechanik (spiele.mjs) und die übrigen. Jedes kommt einmal dran, bevor sich eins wiederholt,
    // und nie zwei ähnliche (Rätsel, Glück, Team, Tempo, Auswahl) hintereinander.
    const zuerst = neuDran; neuDran = !neuDran;
    for (const neu of [zuerst, !zuerst]) for (let versuch = 0; versuch < 2; versuch++) {
      const k = neu ? 'neu' : 'alt';
      if (!stapel[k].length) { const l = stapel[k] = mischen(Object.keys(DEFS).filter(id => !!NEU.DEFS[id] === neu && !LIKE_EVENTS.has(id) && !TURM_FOLGE.includes(id) && id !== 'abstimmung'));
        // Was gerade erst lief (auch am Ende oder Anfang des letzten Streams), kommt frühestens in der zweiten Hälfte wieder
        const neulich = new Set(api.eventVerlauf || []), halb = l.length >> 1; for (let i = 0; i < halb; i++) if (neulich.has(l[i])) { const j = l.findIndex((id, q) => q >= halb && !neulich.has(id)); if (j < 0) break; [l[i], l[j]] = [l[j], l[i]]; } }
      const geht = id => !DEFS[id].moeglich || DEFS[id].moeglich(), kuerzlich = verlauf.slice(0, 2).map(artVon);
      let i = stapel[k].findIndex(id => geht(id) && !kuerzlich.includes(artVon(id))); if (i < 0) i = stapel[k].findIndex(id => geht(id) && artVon(id) !== kuerzlich[0]); if (i < 0) i = stapel[k].findIndex(geht);
      if (i >= 0) return stapel[k].splice(i, 1)[0];
      stapel[k] = [];
    }
    return 'wortjagd';
  }
  const ARTEN = {
    raetsel: 'wortjagd emojiraetsel strandquiz buchstabensalat werbinich wahrfalsch reimzeit hauptstadt wissen lueckenwort rueckwaerts vokabel logik rechnen schaetzen geheimwort merkspiel wortrettung satzende strandwoerter wortkette',
    glueck: 'gluecksrad glueckszahl zahlenraten mysterybox schatzkiste gluecksmuschel losziehung schatzkarte wuerfeln einzigezahl hoeherniedriger letztezahl tresorcode krabbenversteck sternschnuppe',
    team: 'krabbenrennen teamduell tauziehen blumen regenbogen zaehlen krake sandburg hausparty volleyball',
    tempo: 'moewenalarm reaktion ampelrennen heissekokos sonnencreme bilderjagd wettangeln surfcontest kokoswurf ahoiruf papagei scheresteinpapier glasbruecke',
    auswahl: 'cocktail motto inselfarbe eisbestellung urlaubsziel kompliment inselgruss minderheit inselfoto hausbesuch teilenklauen abstimmung',
  };
  const artVon = id => Object.keys(ARTEN).find(a => ARTEN[a].split(' ').includes(id)) || id;
  let neuDran = Math.random() < .5; const stapel = { neu: [], alt: [] };
  setInterval(() => {
    if (ev?.d.tick) ev.d.tick(ev);
    if (ev && (Date.now() >= ev.ende || ev.frueh)) beende();
    if (!ev && Date.now() >= naechstes) starte(waehle());
    if (ergebnis && Date.now() > ergebnis.bis) ergebnis = null;
  }, 500);

  // ---------- Geschenk-Shows: nach Wert gestaffelt, mit Namen des Spenders ----------
  function geschenkShow(p, gift, anzahl, coins) {
    const art = coins >= 1000 ? 'megashow' : coins >= 100 ? zufall(['feuerwerk', 'yacht', 'goldregen']) : coins >= 10 ? zufall(['delfin', 'ballon', 'flugzeug']) : zufall(['herzregen', 'muschelkonfetti', 'seifenblasen']);
    api.sende({ typ: 'show', art, id: p.id, name: p.name, gift: gift.name, anzeige: gift.anzeige, fuer: gift.fuer, anzahl, coins });
  }

  return {
    like(p, n) { if (ev?.d.like) ev.d.like(ev, p, n); return ev?.d.faktor || 1; },
    korrigiert: t => ev?.d.kommentar ? korrigiert(ev, t) : null,        // ähnlich geschrieben → das gemeinte Antwortwort
    kommentar(p, t) { return !!(ev?.d.kommentar && ev.d.kommentar(ev, p, t)); },
    // Probelauf: wäre dieser Kommentar eine Event-Antwort? (an einer Kopie, ohne Belohnung oder Ansage)
    waereAntwort(t) {
      if (!ev?.d.kommentar) return false;
      const probe = { id: '__probe__', name: '', muscheln: 0, stufe: 0, anbauten: [] }, merk = [api.belohne, api.sende, api.sag];
      api.belohne = () => {}; api.sende = () => {}; api.sag = () => {};
      try { const kopie = structuredClone({ ...ev, d: null }); kopie.d = ev.d; return !!ev.d.kommentar(kopie, probe, t); }
      catch { return false; }
      finally { [api.belohne, api.sende, api.sag] = merk; }
    },
    geschenkShow,
    naechstesIn: () => ev ? 0 : Math.max(0, Math.round((naechstes - Date.now()) / 1000)),
    oeffentlich() {
      const a = ev ? { id: ev.id, titel: ev.titel || ev.d.titel, icon: ev.icon || ev.d.icon, rest: Math.max(0, Math.round((ev.ende - Date.now()) / 1000)), dauer: ev.d.dauer, faktor: ev.d.faktor || 1, ...ev.d.anzeige(ev) } : null;
      if (a) a.preis = PREIS[ev.id] || '';
      return { event: a, ergebnis: ergebnis && { titel: ergebnis.titel, icon: ergebnis.icon, text: ergebnis.text, id: ergebnis.id, gut: !!ergebnis.gut, extra: ergebnis.extra, gewinner: ergebnis.gewinnerText }, eventIn: ev ? 0 : Math.max(0, Math.round((naechstes - Date.now()) / 1000)) };
    },
    laeuft: () => !!ev,
    preise: () => PREIS,
    id: () => ev?.id || null,
    turmEvent: () => !!ev && TURM_FOLGE.includes(ev.id),
    liveSatz(erlaubt = () => true) {                      // nie derselbe Satz wie zuletzt; „erlaubt“ lässt nur sparsame Sätze durch
      if (!ev || ev.frueh || rest(ev) <= 3 || !LIVE[ev.id]) return null;
      const opts = [].concat(LIVE[ev.id](ev)).filter(x => x && x !== ev.letzterLive && erlaubt(x));
      if (!opts.length) return null; ev.letzterLive = zufall(opts); return ev.letzterLive;
    },
    restSek: () => ev ? rest(ev) : null,
    starte(id) { if (ev) beende(); ergebnis = null; starte(id); },   // nur für den Test-Modus
    beendeJetzt() { if (ev) beende(); },                             // nur für den Test-Modus
  };
}
