// Sammelt alle Bausteine, die Cappy live braucht: feste Sätze, Vorlagen ohne Namen, Event-Texte (viele Zufalls-Durchläufe) und im Zeitraffer gehörte.
import fs from 'node:fs'; import path from 'node:path';
const L = path.resolve(import.meta.dirname, '../../live'), N = 'Zzname', imp = f => import(path.join(L, f));
const [{ elevenStimme }, S, E] = await Promise.all([imp('eleven-stimme.mjs'), imp('saetze.mjs'), imp('events.mjs')]), CFG = JSON.parse(fs.readFileSync(L + '/einstellungen.json', 'utf8'));
export const LEDA = elevenStimme({ dir: L, cacheDir: process.env.CACHE || '/tmp', cfg: CFG.stimme });
const log = console.log; console.log = () => {}; const si = globalThis.setInterval; globalThis.setInterval = () => 0;   // Spiel-Uhr anhalten
const alle = new Map(), rein = (t, art) => { t = String(t).replace(/\bliken\b/gi, 'Herzen schicken').replace(/\bLikes\b/gi, 'Herzen').replace(/\bLike-/gi, 'Herzen-'); const st = LEDA.stuecke(String(t), String(t).includes(N) ? [N] : []); for (const s of st) if (!s.name && !/[{}]|undefined|Zzname|\bnull\b|NaN|^Die Zahl war |Leuchtt[uü]rm.*Stadt|^Wie viel ist /.test(s.t)) { const x = alle.get(s.t) || { art, n: 0 }; x.n++; if (st.length > 1 && !(x.satz?.length < String(t).length)) x.satz = String(t); alle.set(s.t, x); } };
const server = fs.readFileSync(L + '/server.mjs', 'utf8') + fs.readFileSync(L + '/events.mjs', 'utf8'), src = fs.readFileSync(L + '/saetze.mjs', 'utf8').replace(/^  (\w+): \[\n([\s\S]*?)^  \],/gm, (g, n) => new RegExp(`['"]${n}['"]`).test(server) || n.startsWith('moment_') ? g : '');
const gruppen = [...src.matchAll(/^  (\w+): \[/gm)].map(m => m[1]); S.festeSaetzeAus(gruppen).forEach(t => rein(t, 'fest'));
for (const [, t] of src.matchAll(/^    '((?:[^'\\]|\\.)*\{(?:[^'\\]|\\.)*)',?$/gm)) for (const g of /\{gruss\}/.test(t) ? ['Guten Morgen', 'Guten Tag', 'Guten Abend', 'Hallo'] : ['']) { const x = t.replace(/\\'/g, "'").replace('{gruss}', g).replace(/\{(name|namen|erster|zweiter|besitzer)\}/g, N); for (const ab of /\{anbau\}/.test(x) ? ['ein Boot', 'eine Palme', 'eine Laterne', 'eine Flagge', 'einen Pool', 'einen Garten'] : ['']) for (const pl of /\{platz\}/.test(x) ? ['zwei', 'drei', 'vier', 'fünf'] : ['']) rein(x.replace('{anbau}', ab).replace('{platz}', pl), 'vorlage'); }
for (const t of [...alle.keys()]) if (/^(Danke|Vielen|Tausend|Willkommen|Guten|Hey|Hi|Hallo|Hallöchen|Moin|Glückwunsch|Da bist)[^.!?]*,$/.test(t)) alle.set(t.replace(/,$/, '!'), { art: 'vorlage', n: 1 });   // Fassung ohne Namen
// Events: jedes viele Male mit Zufall starten, Zwischenrufe holen, beenden
const spieler = [1, 2, 3].map(i => ({ id: 'z' + i, name: '@z' + i, muscheln: 50, stufe: 2, anbauten: [], platz: i, stadt: 'Wien' })), esrc = fs.readFileSync(L + '/events.mjs', 'utf8') + fs.readFileSync(L + '/spiele.mjs', 'utf8');
const S0 = { spieler: Object.fromEntries(spieler.map(p => [p.id, p])), reihenfolge: spieler.map(p => p.id), fertig: [], jobs: {}, staedte: {}, kasse: 10, projekt: null, likesGesamt: 0 };
const eigen = { CFG, S: S0, test: false, sag: t => rein(t, 'event'), name: () => N, gratis: () => true, artikel: n => 'ein ' + n, zufallSpieler: () => spieler[0], aktive: () => spieler, spieler: () => spieler };
const api = new Proxy(eigen, { get: (o, k) => k in o ? o[k] : () => undefined, set: (o, k, v) => (o[k] = v, true) });
let EV; try { EV = E.macheEvents(api); } catch (e) { log('Motor:', e.message); }
const ids = [...new Set([...esrc.matchAll(/^    (\w+): (?:\{|quizEvent|schnell|\w+\()/gm)].map(m => m[1]))], pannen = {};
if (EV) {
  for (const id of ids.filter(x => !/^(staedte|baukolonne|leucht|turmquiz|aufholjagd)/.test(x))) for (let i = 0; i < 40; i++) { try { EV.starte(id); for (let k = 0; k < 3; k++) { const t = EV.liveSatz(); if (t) rein(t, 'live'); } EV.beendeJetzt(); } catch (e) { pannen[id] = e.message; EV = E.macheEvents(api); if (i > 5) break; } } }
// Neue Spiele: alle gesprochenen festen Sätze direkt aus der Datei (auch Zwischenrufe, die erst mitten im Spiel kommen), dazu die Mini-Aufgaben
{ const fest = t => { rein(t, 'fest'); for (const x of LEDA.stuecke(t, [])) if (alle.has(x.t)) alle.get(x.t).art = 'fest'; };
  const sp = fs.readFileSync(L + '/spiele.mjs', 'utf8'), sv = fs.readFileSync(L + '/server.mjs', 'utf8');
  for (const m of sp.matchAll(/(\btext: |\? )?'([^'\n]{4,}[.!?])'/g)) if (m[1] !== 'text: ' && !/[„“…]/.test(m[2])) fest(m[2]);
  for (const m of sv.matchAll(/\bsag: '([^'\n]+)'/g)) fest(m[1]);
  for (const w of JSON.parse(/const AUFGABE_WORTE = (\[.*?\])/.exec(sv)[1].replace(/'/g, '"'))) fest(`Mini-Aufgabe! Schreibt ${w}! Die ersten fünf bekommen Muschel-Taler.`);
  for (const p of Object.values(EV?.preise() || {})) if (alle.has(p)) fest(p);
  for (const m of esrc.matchAll(/return '(Bau-Abstimmung![^'\n]+)'|sag: '(Entschieden![^'\n]+)'/g)) fest(m[1] || m[2]); }
if (process.env.GEHOERT) for (const t of fs.readFileSync(process.env.GEHOERT, 'utf8').split('\n')) { const x = t.replace(/^\s*\d+ /, '').trim(); if (x && x.length < 400) { const y = alle.get(x) || { art: 'gehoert', n: 0 }; y.n += 5; alle.set(x, y); } }
for (const n of (await imp('vornamen.mjs')).vornamen()) alle.set(n, { art: 'name', n: 1 });
console.log = log; globalThis.setInterval = si;
export const texte = alle; export default { CFG, N };
if (process.argv[1].endsWith('texte.mjs')) { const z = {}; for (const [t, x] of alle) { (z[x.art] ||= [0, 0])[0]++; z[x.art][1] += t.length; } console.log(z, pannen); fs.writeFileSync(process.env.AUS || '/dev/null', [...alle].map(([t, x]) => `${x.art}\t${x.n}\t${t}`).join('\n')); process.exit(0); }
