// Muschel-Tal LIVE – verbindet TikTok LIVE (Likes, Kommentare, Geschenke) mit der Live-Insel.
// Start:  node server.mjs          (echter Stream, TikTok-Name aus einstellungen.json)
//         node server.mjs --test   (Simulator mit Test-Zuschauern, ohne TikTok)
//         node server.mjs --still  (ohne Stimme)
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn, fork } from 'node:child_process';
import os from 'node:os';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { tonWaechter } from './ton-ausgabe.mjs';
import { fehler, alsZiffer } from './aehnlich.mjs';
import { macheEvents, kopfAufgabe } from './events.mjs';
import { STUFEN, stufeVon, info as stufenInfo, DORF } from './stufen.mjs';
import { satz, rotiere, merkeIn, zuletztGesagt, namenListe, festeSaetze, festeSaetzeAus, gruppenNamen } from './saetze.mjs';
import { klarname, kurzname, vornamen } from './vornamen.mjs';
import { stadtAus } from './staedte.mjs';
import { geschenkFormen } from './geschenke.mjs';
import { elevenStimme } from './eleven-stimme.mjs';
import { sprechText } from './sprechtext.mjs';
import { anstoessig, satzAnstoessig, ladeSperrliste, gesperrt, normal } from './filter.mjs';

const DIR = path.dirname(fileURLToPath(import.meta.url));
const CFG = JSON.parse(fs.readFileSync(path.join(DIR, 'einstellungen.json'), 'utf8'));
const STAND = path.join(DIR, 'stand.json');
const VERSION = '2026-12-30 c';                          // bei jeder Änderung hochzählen – steht beim Start im Terminal
const TEST = process.argv.includes('--test');
const STILL = process.argv.includes('--still') || !CFG.stimme.an;
const RUHIG = process.argv.includes('--ruhig');      // Test: wenig Betrieb, kaum Geschenke

// ---------- Erfolg „Live dabei“ auf muscheltal.de ----------
// Alle Zuschauer, die im echten LIVE etwas tun (beitreten, kommentieren, liken, folgen, teilen, schenken), werden
// gesammelt alle 15 s an muscheltal.de gemeldet. Schlüssel liegt nur lokal in live-schluessel.txt (nicht im Repo).
const LIVE_KEY = (() => { for (const d of [DIR, path.join(os.homedir(), '.muscheltal')]) { try { return fs.readFileSync(path.join(d, 'live-schluessel.txt'), 'utf8').trim(); } catch {} } return process.env.MUSCHELTAL_LIVE_SCHLUESSEL || ''; })();
const liveOffen = new Set(), liveFertig = new Set();
function liveDabei(id) { id = String(id || '').toLowerCase().replace(/^@/, ''); if (TEST || !LIVE_KEY || !id || liveFertig.has(id)) return; liveOffen.add(id); }
if (!TEST && LIVE_KEY) setInterval(async () => {
  if (!liveOffen.size) return;
  const namen = [...liveOffen].slice(0, 300);
  try {
    const r = await fetch('https://muscheltal.de/api/live', { method: 'POST', headers: { 'content-type': 'application/json', 'x-live-schluessel': LIVE_KEY }, body: JSON.stringify({ namen }) });
    if (r.ok) { for (const n of namen) { liveOffen.delete(n); liveFertig.add(n); } const d = await r.json().catch(() => ({})); if (d.neu) console.log(`📺 muscheltal.de: ${d.neu} neue Zuschauer für „Live dabei“ gemeldet${d.sofort ? ` (${d.sofort} sofort freigeschaltet)` : ''}`); }
    else if (r.status === 403) console.log('⚠️  muscheltal.de: Live-Schlüssel stimmt nicht (live-schluessel.txt prüfen)');
  } catch {}
}, 15000);
// LIVE-Rangliste auf muscheltal.de: Top 10 insgesamt + Top 10 im aktuellen/letzten Stream, alle 2 Min. und am Stream-Ende
let rangLetzt = '';
async function rangMelden(sofort) {
  if (TEST || !LIVE_KEY) return;
  const eintrag = (p, m) => ({ n: p.name, id: String(p.name || '').startsWith('@') ? p.id : null, m, s: CFG.stufen[p.stufe]?.name || '' });
  const alle = Object.values(S.spieler).filter(p => !p.gesperrt && !gesperrt(p.id));
  const gesamt = alle.sort(rangFolge).slice(0, 50).map(p => eintrag(p, p.muscheln));
  const st = S.stream ? { start: S.stream.start, ende: S.stream.ende || 0, top: Object.entries(S.stream.m).map(([id, m]) => [S.spieler[id], m]).filter(([p]) => p && !p.gesperrt && !gesperrt(p.id)).sort((a, b) => b[1] - a[1]).slice(0, 50).map(([p, m]) => eintrag(p, m)) } : null;
  const rang = { gesamt, stream: st, live: tiktokStatus === 'verbunden' && !(S.stream && S.stream.ende) };
  const k = JSON.stringify(rang); if (!sofort && k === rangLetzt) return;
  try { const r = await fetch('https://muscheltal.de/api/live', { method: 'POST', headers: { 'content-type': 'application/json', 'x-live-schluessel': LIVE_KEY }, body: JSON.stringify({ rang }) }); if (r.ok) rangLetzt = k; } catch {}
}
if (!TEST && LIVE_KEY) setInterval(() => rangMelden(false), 120000);
if (!TEST && LIVE_KEY) setTimeout(() => rangMelden(true), 15000);   // gleich beim Start: Gesamt-Rangliste (auch aus früheren Streams) übertragen
if (!TEST) console.log(LIVE_KEY ? '📺 Erfolg „Live dabei“: Zuschauer werden an muscheltal.de gemeldet' : 'ℹ️  Erfolg „Live dabei“ aus (keine live-schluessel.txt)');

// ---------- Spielstand ----------
const leer = () => ({ spieler: {}, reihenfolge: [], projekt: null, fertig: [], likesGesamt: 0, kasse: 0, staedte: {} });
let S = leer();
// Sicherungen liegen außerhalb des Programmordners (~/.muscheltal/spielstand): pro Programmstart eine Datei, alle 5 Minuten aufgefrischt, die letzten 40 bleiben.
// Fehlt der Spielstand oder ist er beschädigt, wird die neueste Sicherung geladen – so geht beim Ordnerwechsel oder Update nichts verloren.
const SICHER = process.env.MUSCHELTAL_SICHERUNG || path.join(os.homedir(), '.muscheltal', 'spielstand'), SICHER_DATEI = path.join(SICHER, `stand-${new Date().toISOString().slice(0, 19).replace(/[:T]/g, '-')}.json`);
const sicherungen = () => { try { return fs.readdirSync(SICHER).filter(f => /^stand-\d.*\.json$/.test(f)).sort(); } catch { return []; } };
const standLesen = f => { const s = JSON.parse(fs.readFileSync(f, 'utf8')); if (!s || typeof s.spieler !== 'object' || !Array.isArray(s.reihenfolge)) throw new Error('kein Spielstand'); return { ...leer(), ...s }; };
let standWarSchon = false;
try { S = standLesen(STAND); standWarSchon = true; } catch (e) {
  if (fs.existsSync(STAND)) { console.log(`⚠️  Der Spielstand ließ sich nicht lesen (${e.message}). Die Datei bleibt als stand-beschaedigt-….json liegen.`); if (!TEST) try { fs.copyFileSync(STAND, path.join(DIR, `stand-beschaedigt-${Date.now()}.json`)); } catch {} }
  if (!TEST) for (const f of sicherungen().reverse()) try { S = standLesen(path.join(SICHER, f)); standWarSchon = true; console.log(`💾 Spielstand aus der Sicherung geladen: ${f}`); break; } catch {}
}
if (!TEST) console.log(standWarSchon ? `💾 Spielstand geladen: ${Object.keys(S.spieler).length} Spieler.` : '🌱 Kein früherer Spielstand gefunden – alle fangen neu an. Falls das falsch ist: „Spielstand retten.command“ doppelklicken.');
if (TEST && process.argv.includes('--neu')) S = leer();
merkeIn(S.gesagt = S.gesagt && typeof S.gesagt === 'object' ? S.gesagt : {});   // Rotation der Sätze
let geaendert = false, sicherZeit = 0;
const speichern = () => { if (!geaendert || TEST) return; const j = JSON.stringify(S);
  try { fs.writeFileSync(STAND + '.neu', j); fs.renameSync(STAND + '.neu', STAND); geaendert = false; } catch (e) { console.log(`⚠️  Spielstand konnte nicht gespeichert werden (${e.code || e.message}) – ist die Festplatte voll? Der letzte gespeicherte Stand bleibt erhalten.`); return; }   // erst fertig schreiben, dann austauschen: nie eine halbe Datei
  if (Date.now() - sicherZeit > 300000 && S.reihenfolge.length) { sicherZeit = Date.now(); try { fs.mkdirSync(SICHER, { recursive: true }); fs.writeFileSync(SICHER_DATEI + '.neu', j); fs.renameSync(SICHER_DATEI + '.neu', SICHER_DATEI); for (const f of sicherungen().slice(0, -40)) fs.unlinkSync(path.join(SICHER, f)); } catch {} }
};
setInterval(speichern, 10000);

// ---------- Schutz vor anstößigen Namen (filter.mjs, sperrliste.txt) ----------
const anzeigeName = (u, platz) => anstoessig(u.uniqueId) || anstoessig(u.nickname) ? `Bewohner ${platz + 1}` : '@' + u.uniqueId;
function namenPruefen() {                                  // auch für Bewohner aus früheren Streams
  ladeSperrliste(DIR);
  for (const p of Object.values(S.spieler)) {
    p.gesperrt = gesperrt(p.id) || undefined;
    if (p.name.startsWith('@') && anstoessig(p.name)) { p.name = `Bewohner ${p.platz + 1}`; geaendert = true; }
  }
}
S.fertig = (S.fertig || []).filter(id => CFG.abstimmung.projekte.some(x => x.id === id));
S.villen ||= {};                                           // Spieler-ID -> Nr. des großen Grundstücks (Doppelplatz, wie Gebäudeplätze)
S.jobs = {};                                               // Jobs gelten nur für diesen Stream: bei jedem Start neu verlost (Gebäude-Nr. -> { id, seit })
if (S.projekt && !CFG.abstimmung.projekte.some(x => x.id === S.projekt.id)) S.projekt = null;
if (S.projekt) S.projekt.ziel = CFG.abstimmung.projekte.find(x => x.id === S.projekt.id).ziel;   // Kosten aus den Einstellungen
namenPruefen(); setInterval(namenPruefen, 30000);

CFG.stufen = STUFEN;                                    // 500 Gebäude, danach endlose Insel-Stufen (stufen.mjs)
// Neue Stufen-Grenzen gelten auch für gespeicherte Häuser (nur nach oben)
for (const q of Object.values(S.spieler || {})) { const st = stufeVon(q.muscheln || 0); if (st > (q.stufe || 0)) q.stufe = st; }
for (const p of Object.values(S.spieler)) p.stufe = stufeVon(p.muscheln);   // nach Änderung der Stufen
// Eigene Insel vor der Küste: feste Nummer je Person, damit niemand umziehen muss
S.inseln ||= {};
function inselVergeben(p) { if (p.stufe < DORF || S.inseln[p.id] != null) return false; const n = new Set(Object.values(S.inseln)); let i = 0; while (n.has(i)) i++; S.inseln[p.id] = i; geaendert = true; return true; }
// Hinweis an den Betreiber: Wer kommt bald ans Ende der gezeichneten Gebäude? Dann Nachschub bauen lassen.
setImmediate(() => {
  const s = Object.values(S.spieler).sort((a, b) => b.stufe - a.stufe)[0]; for (const p of Object.values(S.spieler)) inselVergeben(p);
  if (!s) return;
  if (s.stufe >= DORF + 60) console.log(`📣 ${s.name} hat fast alle gezeichneten Insel-Ausbauten (Insel-Stufe ${s.stufe - DORF + 1}). Zeit für neue – einfach Claude Bescheid sagen.`);
  else if (s.stufe >= DORF) console.log(`🏝️ ${s.name} wohnt auf der eigenen Insel (Insel-Stufe ${s.stufe - DORF + 1}).`);
  else if (s.stufe >= DORF - 40) console.log(`📣 ${s.name} ist auf Stufe ${s.stufe} und erreicht bald die eigene Insel (ab Stufe ${DORF}).`);
  else console.log(`🏆 Höchste Stufe: ${s.name} mit Stufe ${s.stufe} von ${DORF} (${stufenInfo(s.stufe).name}). Danach kommen die Inseln.`);
});

function spieler(u) {
  const id = String(u.uniqueId || '').toLowerCase();
  if (!id || gesperrt(id)) return null;                   // Sperrliste: komplett ignorieren
  let p = S.spieler[id];
  if (p) p.zuletzt = Date.now();
  if (!p) {
    p = S.spieler[id] = { id, name: anzeigeName(u, S.reihenfolge.length), muscheln: 0, stufe: 0, anbauten: [], farbe: null, platz: S.reihenfolge.length, zuletzt: Date.now() };
    S.reihenfolge.push(id);
    sende({ typ: 'neu', id, name: p.name });
    sag(satz('neu', { name: sprechName(p) }), 1, satz('neuOhne'));   // Einzug wird immer angesagt
    // Erstes Like/Kommentar: Zelt steht sofort, Kamera zeigt es kurz (startMuscheln optional, Standard 0)
    const start = CFG.startMuscheln ?? 0;
    if (start > 0) setImmediate(() => gibMuscheln(p, start, 'start'));
    if (!hausWunsch.includes(id)) hausWunsch.unshift(id);
  }
  return p;
}

function gibMuscheln(p, n, grund) {
  if (!p || n <= 0) return;
  const vorher = p.stufe;
  p.muscheln += n;
  if (!TEST && S.stream && !S.stream.ende) S.stream.m[p.id] = (S.stream.m[p.id] || 0) + n;   // Muscheln in diesem Stream (LIVE-Rangliste)
  p.stufe = stufeVon(p.muscheln);
  geaendert = true;
  if (p.stufe > vorher) {
    // Aufstiege sind häufig: Kamera und Stimme nur bei einem neuen Haustyp, sonst kleine Feier am Haus
    const neu = stufenInfo(p.stufe), gross = neu.art !== stufenInfo(vorher).art || Math.floor(p.stufe / 25) > Math.floor(vorher / 25);
    const insel = inselVergeben(p);
    sende({ typ: 'stufe', id: p.id, stufe: p.stufe, vorher, gross: gross && grund !== 'start' && (insel || (selten(p.id, 'stufeBild', 60000) && selten('alle', 'stufeBild', 12000))), insel, name: neu.name });
    if (p.stufe >= (CFG.grossesGrundstueckAbStufe ?? 150) && p.stufe < DORF && S.villen[p.id] == null) setTimeout(() => villaVergeben(p), 5500);
    if (insel) sag(satz('inselUmzug', { name: sprechName(p) }), 1);
    else if (gross && grund !== 'start' && selten(p.id, 'stufe', 90000)) sag(satz('stufe', { name: sprechName(p), stufe: artikel(neu.name), stufeDativ: dativ(neu.name), stufeName: neu.name }), 2);
  }
  zustand();
}

const WEIBLICH = /(hütte|villa|burg|festung|residenz|pagode|mühle|insel( Stufe \d+)?)$/i, MAENNLICH = /(^Bungalow|palast)$/i;   // die Burg, die Residenz · der Palast · das Schloss/Imperium/Königreich
const dativ = n => (WEIBLICH.test(n) ? 'einer ' : 'einem ') + n;
const artikel = n => (WEIBLICH.test(n) ? 'eine ' : MAENNLICH.test(n) ? 'einen ' : 'ein ') + n;
// Namen für die Stimme lesbar machen: "lena_xx.22" -> "lena xx"
const GESPROCHENE_NAMEN = new Set();                        // für Cappys Stimme: Namen werden als eigenes Stück erzeugt und gespeichert
const sprechName = p => { const n = klarname(p.name) || kurzname(p.name) || 'Neuer Bewohner'; if (GESPROCHENE_NAMEN.size > 3000) GESPROCHENE_NAMEN.clear(); GESPROCHENE_NAMEN.add(n); return n; };
const namenIn = t => [...GESPROCHENE_NAMEN].filter(n => t.includes(n));

// ---------- „haus“ im Chat = eigenes Haus im Stream zeigen (auch Haus!, hauus, house, huas, mein haus …) ----------
const HAUS_WORTE = ['haus', 'hause', 'haeus', 'hous', 'house', 'huas', 'hasu', 'hus', 'haeuschen', 'zuhause', 'home', 'hutte', 'huete', 'huette', 'hütte', 'hütten', 'huetten', 'zelt', 'zeld', 'zellt', 'villa', 'bude', 'hauz', 'hauß', 'hauis', 'hayus', 'hsus', 'hais', 'haua', 'jaus', 'haud'];
const abstand = (a, b) => { const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return d[a.length][b.length]; };
// Fragen nach dem eigenen Haus („wo ist mein Haus?“, „wo wohne ich“, „zeig mein Zelt“, „wo bin ich?“ …) → Haus wird sofort gezeigt
const istTalerFrage = text => { const n = String(text || '').toLowerCase().replace(/[^a-zäöüß ]+/g, ' ').replace(/\s+/g, ' ').trim(); return /^(muschel ?)?taler$|^konto(stand)?$|^guthaben$/.test(n) || (/\b(muschel ?)?taler\b|\bmuscheln\b|\bkontostand\b|\bguthaben\b/.test(n) && /\b(ich|mein|meine)\b/.test(n)); };
function istHausFrage(text) {
  const n = String(text || '').toLowerCase().replace(/[^a-zäöüß ]+/g, ' ').replace(/\s+/g, ' ').trim();
  return /\bwo\b.*\b(haus|hause|zelt|zuhause|hütte|huette|wohnung|heim|grundstück)\b/.test(n) || /\bwo (wohn|leb|bin) ich\b|\bwo wohne\b|\bwohne ich\b/.test(n)
    || /\b(zeig|zeige|zeigt|finde|find|such|suche|sehe|seh)\b.*\b(mein|meine|mich)\b/.test(n) || /\bmein (haus|zelt|zuhause|heim)\b.*\b(wo|zeig|sehen|finden)\b/.test(n)
    || /\b(hab|habe) ich (ein|schon ein) (haus|zelt)\b/.test(n);
}
function istHausWunsch(text) {
  if (/[🏠🏡🏘🏚⛺🛖]/u.test(String(text || '')) || /^\W*h[\s.\-_]*a+[\s.\-_]*u+[\s.\-_]*s+\W*$/i.test(String(text || ''))) return true;   // 🏠 oder „H A U S“
  for (const w of String(text || '').split(/\s+/)) {
    const n = normal(w); if (!n) continue;
    if (n.includes('haus') || n.includes('hous') || /^h(ä|ae|a)u?e?user/.test(n) || /^(ein|mein|dein)?h(ä|ae)us/.test(n) || HAUS_WORTE.includes(n)) return true;
    if (n[0] === 'h' && n.length >= 3 && n.length <= 6 && abstand(n, 'haus') <= 1) return true;
  }
  return false;
}
const hausWunsch = [], hausFragen = new Set(), hausGezeigt = {}, likeSerie = {}, likeDank = [];
let letzterLikeDank = 0;                                    // Like-Dank (einzeln oder für alle) höchstens 1× pro Minute
let letztesHausZeigen = 0;

// ---------- Ereignisse ----------
// Likes: 1 Like = 1 Muschel für die gemeinsame Muschelkasse (keine persönliche Belohnung, kein Haus),
// dazu gemeinsame Effekte für alle (Herzen, Feuerwerk über der Muschel).
const herzKonto = {}, herzVon = {}, herzBedankt = {};       // wer hat seit dem letzten Dank Herzen geschickt?
let letzterHerzDank = 0;
function herzDank() {                                       // Name der Person, die gerade am meisten schickt – jede höchstens alle 5 Minuten
  const jetzt = Date.now(); let best = null;
  for (const [id, h] of Object.entries(herzVon)) { if (jetzt - h.t > 60000) { delete herzVon[id]; continue; } if (h.n >= 5 && jetzt - (herzBedankt[id] || 0) > 300000 && (!best || h.n > herzVon[best].n)) best = id; }
  if (!best) return null; const h = herzVon[best]; delete herzVon[best]; herzBedankt[best] = letzterHerzDank = jetzt; return sprechName({ name: h.name });
}
function like(u, anzahl) {
  S.likesGesamt += anzahl; likeLog.push([Date.now(), anzahl]);
  inKasse(anzahl * (CFG.kasse.proLike ?? 1)); geaendert = true;
  // Wer schon ein Haus hat, dessen Haus wächst mit (wird bewusst nirgends angezeigt oder angesagt)
  const hid = String(u?.uniqueId || '').toLowerCase();
  if (hid && !gesperrt(hid) && !anstoessig(u.uniqueId)) { const h = herzVon[hid] ||= { n: 0, name: '@' + u.uniqueId }; h.n += anzahl; h.t = Date.now(); }
  const p = S.spieler[hid];
  if (p && !p.gesperrt) {
    p.zuletzt = Date.now();
    // Dauer-Tippen oder Auto-Klicker sollen das Spiel nicht in einem Abend durchspielen: höchstens herzenProMinute zählen fürs Haus
    const min = Math.floor(Date.now() / 60000), k = herzKonto[p.id]?.min === min ? herzKonto[p.id] : (herzKonto[p.id] = { min, n: 0 }), frei = Math.max(0, Math.min(anzahl, (CFG.herzenProMinute ?? 150) - k.n));
    k.n += frei; gibMuscheln(p, frei * (CFG.muschelnProLike ?? 1), 'like');
  }
}

// Wer noch kein Haus hat und „haus“ oder eine Farbe schreibt, bekommt den Hinweis: erst liken (höchstens 1× pro Minute)
const likeHinweis = {};
function erstLiken(u, art) {
  const id = String(u.uniqueId || '').toLowerCase();
  if (Date.now() - (likeHinweis[id] || 0) < 60000 || anstoessig(u.uniqueId) || anstoessig(u.nickname)) return;
  likeHinweis[id] = Date.now();
  const name = sprechName({ name: '@' + u.uniqueId });
  sende({ typ: 'erstLiken', name: '@' + u.uniqueId, art });
  sag(art === 'farbe' ? `${name}, schreib Haus! Dann bekommst du eins zum Streichen.` : `${name}, du hast noch kein Haus. Schreib Haus, dann wird es gebaut!`, 1);
}
// Läuft ein Event (oder ist es gerade erst vorbei), sind Farben im Chat Spiel-Antworten
var spielBis = 0; setInterval(() => { if (EV.laeuft()) spielBis = Date.now() + 20000; }, 1000);
const spielZeit = () => EV.laeuft() || Date.now() < spielBis || !!CFG.farben[aufgabe?.wort];
function farbeAus(p, t) {                                 // „blau“ → Haus wird animiert blau gestrichen
  const wort = t.split(/[^a-zäöüß]+/).find(w => CFG.farben[w]); if (!wort) return;
  const f = CFG.farben[wort]; if (p.farbe === f) return;
  const anzeige = { gruen: 'grün', tuerkis: 'türkis', weiss: 'weiß' }[wort] || wort;
  sende({ typ: 'farbe', id: p.id, name: p.name, alt: p.farbe, neu: f, wort: anzeige });
  p.farbe = f; geaendert = true;
  if (einmal(p.id, 'farbe', 60000)) { const n = sprechName(p); if (nameBekannt(n)) sag(satz('farbe', { name: n }), 2); }
}
// Chat-Antworten großzügig erkennen: „Rot!“, „rot 🔥“, „ich nehme rot“, „FANG!!“ zählen wie „rot“ / „fang“
const sauber = t => String(t || '').toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, ' ').replace(/\s+/g, ' ').trim();
function eventAntwort(p, t, probe) {
  const versuch = x => probe ? EV.waereAntwort(x) : EV.kommentar(p, x);
  if (versuch(t)) return true;                             // auch reine Emojis („🐚“)
  const s = sauber(t); if (!s) return false;
  if (s !== t && versuch(s)) return true;
  const w = s.split(' ');
  if (w.length > 1 && w.length <= 6) for (const x of w) if (x.length >= 1 && versuch(x)) return true;
  const k = EV.korrigiert(s); return !!k && k !== s && versuch(k);   // ähnlich geschrieben zählt auch
}
// ---------- Leuchtturm-Rennen: Wer seine Stadt schreibt, baut am Leuchtturm seiner Stadt mit ----------
// Stadt einmal wählen (Name in den Chat). Danach macht jeder Kommentar den Turm 1 Stockwerk höher – pro Person höchstens alle 30 s.
const TURM_AN = CFG.leuchtturm?.an !== false;             // aus: nichts davon im Stream, gespeicherte Städte bleiben
let turmErster = null, turmAnsage = 0, turmNeuAnsage = 0, turmUpAnsage = 0;
// Je höher, desto mehr Neues am Turm (dieselbe Liste zeichnet die Seite)
const TURM_UPGRADES = [[10, 'eine Fahne'], [25, 'leuchtende Fenster'], [50, 'eine goldene Galerie'], [100, 'den ersten Farbring'], [150, 'einen Möwenschwarm'],
  [250, 'ein buntes Leuchtfeuer'], [400, 'Funkelsterne'], [500, 'die Wolken'], [750, 'einen Regenbogen'], [1000, 'eine goldene Krone'], [1500, 'einen Hubschrauber'],
  [2000, 'eine Diamant-Spitze'], [3000, 'Mond und Sterne'], [5000, 'eine Rakete'], [7500, 'ein Nordlicht'], [10000, 'Planetenringe']];
function turmWachsen(s, um) {
  const vorher = s.stock; s.stock += um;
  const up = TURM_UPGRADES.filter(([n]) => vorher < n && s.stock >= n).pop();
  if (!up) return;
  sende({ typ: 'turmUpgrade', stadt: s.name, stock: up[0], was: up[1] });
  if (Date.now() - turmUpAnsage > 30000) { turmUpAnsage = Date.now(); sag(`${s.name} hat jetzt ${up[1]} am Leuchtturm!`, 3); }
}
function turmKommentar(p, text) {
  S.staedte ||= {};
  // Ist der Kommentar gerade eine Event- oder Aufgaben-Antwort („welle“, „sand“ …)? Dann zählen kleine Orte nur mit „aus …“
  const antwort = (EV.laeuft() && !EV.turmEvent?.() && eventAntwort(null, text, true)) || (aufgabe?.art === 'wort' && aufgabeGeloest(text));
  const st = stadtAus(text, antwort), jetzt = Date.now();
  if (st && !p.stadt && EV.id() !== 'turmquiz') {             // im Städte-Quiz ist der Stadtname eine Antwort, keine Wahl
    p.stadt = st; p.stadtZeit = jetzt;
    const s = S.staedte[st] ||= { name: st, stock: 0, leute: 0, seit: jetzt }; s.leute++; turmWachsen(s, 1);
    sende({ typ: 'turmNeu', stadt: st, name: p.name, neu: s.leute === 1 });
    if (s.leute === 1 && jetzt - turmNeuAnsage > 30000) { turmNeuAnsage = jetzt; sag(`Ein neuer Leuchtturm für ${st}!`, 3); }
    geaendert = true; turmFuehrung(); return;
  }
  if (!p.stadt || jetzt - (p.stadtZeit || 0) < (CFG.turmSek ?? 30) * 1000) return;
  p.stadtZeit = jetzt; turmWachsen(S.staedte[p.stadt] ||= { name: p.stadt, stock: 0, leute: 1 }, 1);
  geaendert = true; turmFuehrung();
}
function turmFuehrung() {
  const top = Object.values(S.staedte || {}).sort((a, b) => b.stock - a.stock)[0]; if (!top) return;
  if (turmErster && top.name !== turmErster && Date.now() - turmAnsage > 90000) {
    turmAnsage = Date.now(); sende({ typ: 'turmFuehrung', stadt: top.name }); sag(`${top.name} führt jetzt im Leuchtturm-Rennen!`, 2);
  }
  turmErster = top.name;
}
setTimeout(() => { turmErster = Object.values(S.staedte || {}).sort((a, b) => b.stock - a.stock)[0]?.name || null; }, 0);
// Leuchtturm-Besuch: 1 Minute nach dem Start, danach alle 2 Minuten – läuft gerade ein Event, kommt er direkt danach
let turmErklaert = 0, turmBesuchFaellig = Date.now() + 60000;
let turmEventBlick = 0;
setInterval(() => {
  if (!TURM_AN) return;
  // Während eines Leuchtturm-Events bleibt die Kamera bei den Türmen (alle 20 s neu ausgerichtet)
  if (EV.turmEvent?.() && Date.now() - turmEventBlick > 20000) { turmEventBlick = Date.now(); sende({ typ: 'kameraTurm', still: true }); return; }
  if (Date.now() < turmBesuchFaellig || EV.laeuft()) return;
  turmBesuchFaellig = Date.now() + 120000;
  sende({ typ: 'kameraTurm' });
  if (Date.now() - turmErklaert > 6 * 60000) { turmErklaert = Date.now(); sag('Leuchtturm-Rennen! … Schreibt eure Stadt in den Chat, dann wächst ihr Leuchtturm. … Welche Stadt gewinnt?', 3); }
}, 5000);

// Cappy reagiert auf das, was wirklich im Chat steht. Pro Person höchstens alle 2 Minuten, pro Thema und insgesamt mit Abstand, damit es ein Gespräch bleibt.
const CHAT = [
  ['chatMeloneFrage', /(magst|liebst|isst|willst|m(ö|oe)chtest|hast|warum|wieso|welche|was ist|wie viele?|lieblings).{0,40}(melone|🍉)|(melone|🍉).{0,30}\?/, 40],
  ['chatGruss', /gr(ü|ue)(ß|ss)(e|t|en)?.{0,12}(mich|mal|uns|bitte|an|meine)|kannst du.{0,25}gr(ü|ue)(ß|ss)en/, 40],
  ['chatAlter', /wie alt (bist|b?ist) (du|cappy)|dein alter/, 60], ['chatEssen', /was (isst|frisst|magst) du\b|lieblingsessen|hast du hunger|dein essen/, 60],
  ['chatFarbeHaus', /(wie|kann|wo).{0,30}(haus|h(ü|ue)tte).{0,20}(farbe|streichen|bunt|f(ä|ae)rben)|(wie|kann).{0,20}farbe.{0,12}(ändern|wechseln|aendern)/, 60], ['chatFarbe', /lieblingsfarbe/, 60],
  ['chatLiebe', /hast du.{0,8}(freund|crush|mann|frau)|bist du.{0,10}(single|verliebt|vergeben)|heirate(st)? mich|willst du mich heiraten/, 90],
  ['chatTier', /was (f(ü|ue)r ein|ist das f(ü|ue)r ein) tier|welches tier|was (f(ü|ue)r|ist) .{0,6}capy|bist du ein.{0,4} (hamster|biber|b(ä|ae)r|hund|otter|meerschwein|ratte|maus|capy|tier)/, 60],
  ['chatMuede', /bist du m(ü|ue)de|wann schl(ä|ae)fst|schl(ä|ae)fst du/, 60], ['chatMusik', /(welche|was f(ü|ue)r|wie hei(ß|ss)t).{0,14}(musik|lied|song)/, 90],
  ['chatWachsen', /wie.{0,30}(haus|h(ü|ue)tte).{0,20}(gr(ö|oe)(ß|ss)er|w(ä|ae)chst|bauen|bekomm|krieg|verbesser|upgrade)|wie.{0,20}(bekomm|krieg|bau).{0,12}(haus|h(ü|ue)tte)/, 45],
  ['chatJob', /(wie|wo|kann|wann).{0,25}\b(job|arbeit)/, 60], ['chatTaler', /(wie|wo|wof(ü|ue)r|was).{0,25}(bekomm|krieg|verdien|sind|bring|braucht).{0,20}(taler|muscheln|geld|m(ü|ue)nzen)|(wie|wo).{0,25}(taler|geld|m(ü|ue)nzen).{0,14}(bekomm|krieg|verdien)/, 60],
  ['chatLive', /wie lange.{0,20}(live|noch|stream)|wann.{0,20}(wieder|n(ä|ae)chste).{0,12}(live|stream|da|on)|bist du (jeden tag|morgen|immer).{0,8}(live|da|on)/, 90],
  ['chatBesitzer', /wer ist alex|dein.{0,4} besitzer|wem geh(ö|oe)rst/, 90], ['chatWunsch', /was w(ü|ue)nsch(s)?t du|dein.{0,4} wunsch|was willst du (zu|an) weihnachten/, 60],
  ['chatWer', /wer bist du|wie hei(ß|ss)t du|was bist du|wie ist dein name/, 60], ['chatWoher', /wo wohnst du|woher (kommst|bist) du|wo bist du/, 90],
  ['chatWieGehts', /wie geht'?s( dir)?\b|wie geht es dir|alles gut bei dir/, 60], ['chatHilfe', /wie (geht|funktioniert|spielt|macht) (das|man|das hier)|was muss (ich|man)|versteh.{0,12} nicht|was ist das hier/, 60],
  ['chatNacht', /gute nacht|schlaft? gut|gn8|geh.{0,10} schlafen/, 40], ['chatTschuess', /\b(tsch(ü|ue)(ss|ß)|ciao\b|bye\b|bis (bald|morgen|dann)\b|muss (los|gehen|weg)\b)/, 40],
  ['chatLieb', /(du bist|cappy|capy|capybara).{0,18}(s(ü|ue)(ß|ss)|cute|toll|lieb|cool|beste)|(liebe|mag) dich/, 60], ['chatSchoen', /(sch(ö|oe)n|cool|toll|krass|geil|nice|mega).{0,14}(spiel|insel|stream|live|gemacht|aus)\b|(spiel|insel|stream|live).{0,14}(sch(ö|oe)n|cool|toll|krass|nice|mega)/, 90],
  ['chatLachen', /\b(ha(ha)+h?|hihi+|lol|lmao)\b|😂|🤣/, 90], ['chatHallo', /^(hallo|hey+|hi+|moin|servus|huhu|hallöchen|na)\b.{0,14}$/, 40],
  ['chatMachst', /was machst du|was tust du|wmds?\b/, 60], ['meloneAntwort', /melone|🍉/, 30],
];
// Eine Frage, zu der es kein Thema gibt: kurze, ehrliche Antwort. Nicht bei Fragen an andere (@…), ernsten Themen oder „Bist du echt/KI?“ (das Schild „KI-Stimme“ ist immer zu sehen).
const KEINE_ANTWORT = /@|\b(ki|ai|bot|roboter|echt|real|mensch|computer|programm)\b|fake|suizid|umbring|selbstmord|sterben|tot\b|gestorben|traurig|depress|ritz|krank|krieg\b|sex|nackt|porn|nazi|hitler|afd|politik|gott\b|allah|jesus|drogen|adresse|telefon|nummer|wo wohnt|instagram|snap|whatsapp/;
const istFrage = t => t.length > 7 && t.split(/\s+/).length > 1 && (/\?/.test(t) || /^(cappy[ ,]+)?(warum|wieso|weshalb|wann|wer|wie|was|wo|woher|wohin|welche[rs]?|kannst du|hast du|bist du|magst du|willst du)\b/.test(t));
const chatThema = t => { if (t.length > 90) return null; const c = CHAT.find(x => x[1].test(t)); if (c) return c; return istFrage(t) && !KEINE_ANTWORT.test(t) && !satzAnstoessig(t) && !istHausFrage(t) && !istTalerFrage(t) ? ['chatFrage', null, 25] : null; };
// Passt es gerade nicht (Cappy redet, viel los), merkt sie sich die Frage bis zu 75 s und antwortet dann
const FRAGEN = [];
function chatAntwort(p, t) {
  const x = chatThema(t); if (!x) return; const c = Object.assign([...x], { frage: istFrage(t) }); if (chatSagen(p, c)) return;
  if ((istFrage(t) || c[0] === 'meloneAntwort') && !FRAGEN.some(f => f.p.id === p.id || f.c[0] === c[0])) { FRAGEN.push({ p, c, t: Date.now() }); if (FRAGEN.length > 4) FRAGEN.shift(); }
}
function chatSagen(p, c) {
  if (EV.laeuft() && EV.restSek() < 12) return false;
  if (warte.filter(w => w.prio < 3).length > (c.frage ? 4 : 2) || Date.now() - letzteChatAntwort < 9000 || !gutFuer(p.id, c)) return false;
  letzteChatAntwort = Date.now(); const i = begruessen.findIndex(b => b.id === p.id); if (i >= 0) begruessen.splice(i, 1);   // persönlich angesprochen: keine zweite Begrüßung
  sag(satz(c[0], { name: sprechName(p) }), c.frage ? 0 : 1); return true;   // Fragen zuerst
}
setInterval(() => { while (FRAGEN.length && Date.now() - FRAGEN[0].t > 75000) FRAGEN.shift(); const i = FRAGEN.findIndex(f => chatSagen(f.p, f.c)); if (i >= 0) FRAGEN.splice(i, 1); }, 3000);
var letzteChatAntwort = 0;
const gutFuer = (id, c) => seltenFrei(id, 'chat', 60000) && selten('alle', c[0], c[2] * 1000) && selten(id, 'chat', 60000);
function kommentar(u, text) {
  const id0 = String(u.uniqueId || '').toLowerCase(), t = String(text || '').toLowerCase().trim();
  if (!id0 || gesperrt(id0)) return;
  // Kein Haus: nur bei Event-Antworten wird eins gebaut (Mitmachen zählt). „haus“ und Farben → Hinweis „erst liken“
  // Wer zum ersten Mal im Chat mitmacht, bekommt sein Zelt (einmalig – kein Tausch, keine Wiederholung nötig)
  const p = spieler(u); if (!p) return;
  if (Date.now() < gesundheitBis && /ges?undh|bless|gute besserung/.test(t)) { gesundheitBis = 0; sag(satz('gesundheit', { name: sprechName(p) }), 1); }   // einmal bedanken
  if (TURM_AN) turmKommentar(p, t);
  // Farbe streicht das Haus – aber nicht, wenn sie gerade eine Spiel-Antwort sein kann. „haus blau“ oder „streich blau“ geht immer.
  if (/haus|h(ü|ue)tte|zelt|streich/.test(t) || (!istFrage(t) && !spielZeit())) farbeAus(p, t);
  if (aufgabeKommentar(p, t)) return;
  if (eventAntwort(p, t)) { geaendert = true; zustand(); return; }   // Event-Antworten (rot, flasche, A, 42 …) – auch mit Satzzeichen/Emoji/im Satz
  if (istHausWunsch(t)) {
    // „Haus“ schreiben: das eigene Haus wächst jedes Mal (pro Person höchstens alle hausSek Sekunden)
    if (Date.now() - (p.hausZeit || 0) >= (CFG.hausSek ?? 3) * 1000) { p.hausZeit = Date.now(); gibMuscheln(p, CFG.hausMuscheln ?? 2, 'haus'); inKasse(CFG.hausKasse ?? 1); sende({ typ: 'hausPlus', id: p.id }); }
    if (!hausWunsch.includes(p.id) && Date.now() - (hausGezeigt[p.id] || 0) > (hausWunsch.length > 4 ? 300000 : 100000)) { hausWunsch.push(p.id); if (hausWunsch.length > 25) hausWunsch.shift(); }
  }
  // „Wie viele Taler habe ich?“ → Kontostand groß einblenden und das Haus zeigen
  const talerFrage = istTalerFrage(t);
  if (talerFrage && Date.now() - (p.talerZeit || 0) > 20000) { p.talerZeit = Date.now(); sende({ typ: 'talerStand', id: p.id, name: p.name, n: p.muscheln }); }
  if ((talerFrage || istHausFrage(t)) && Date.now() - (hausGezeigt[p.id] || 0) > 60000) {   // ausdrückliche Frage: vorne anstellen, bald zeigen
    const i = hausWunsch.indexOf(p.id); if (i >= 0) hausWunsch.splice(i, 1);
    hausWunsch.unshift(p.id); hausFragen.add(p.id); if (hausWunsch.length > 20) hausWunsch.pop();
  }
  chatAntwort(p, t);
  for (const wort of t.split(/[^a-zäöüß]+/)) {
    const ab = CFG.anbauten[wort];
    if (ab) {
      if (p.anbauten.includes(wort)) continue;
      if (p.stufe < ab.abStufe) { sende({ typ: 'info', id: p.id, text: `${ab.name} ab ${CFG.stufen[ab.abStufe].name}` }); continue; }
      if (p.muscheln < ab.kosten) { sende({ typ: 'info', id: p.id, text: `${ab.name}: ${ab.kosten} 🪙` }); continue; }
      p.anbauten.push(wort); geaendert = true;
      sende({ typ: 'anbau', id: p.id, was: wort });
      if (einmal(p.id, 'anbau', 60000)) { const n = sprechName(p); if (nameBekannt(n)) sag(satz('anbau', { name: sprechName(p), anbau: { Boot: 'ein Boot', Palme: 'eine Palme', Laterne: 'eine Laterne', Flagge: 'eine Flagge' }[ab.name] || 'einen ' + ab.name }), 3); }
    }
  }
  zustand();
}

// Geschenke: nur ein schlichtes „Danke, Name!“ mit Herz-Animation – für jedes Geschenk gleich (kein Geschenk-Name,
// keine Abstufung nach Wert, keine Muscheln, nichts für die Kasse) und pro Person höchstens alle 10 Minuten.
function geschenk(u, name, diamanten, anzahl) {
  const id = String(u?.uniqueId || '').toLowerCase(); if (!id || gesperrt(id)) return;
  const p = S.spieler[id]; if (p) p.zuletzt = Date.now();
  // Geschenke bringen KEINEN Vorteil im Spiel (keine Muscheln, keine Stufe, keine Kasse) – nur einen besonders auffälligen Dank
  if (!selten(id, 'geschenkDanke', 20000)) return;
  const nameAnzeige = p?.name || '@' + u.uniqueId;
  sende({ typ: 'danke', id: p?.id || null, name: nameAnzeige });
  if (selten(id, 'geschenkStimme', 60000)) sag(satz('geschenkDanke', { name: sprechName({ name: nameAnzeige }) }), 1, satz('geschenkDankeOhne'));
}

// ---------- Muschelkasse der Live-Insel (getrennt von der Inselkasse der Haupt-Insel) ----------
if (S.kasse == null) S.kasse = S.likesGesamt || 0;
function inKasse(n) {
  S.kasse += n; geaendert = true;
  finanziere(n * (CFG.kasse.bauAnteil ?? .7));
}
// Gebäude werden aus der Muschelkasse bezahlt: läuft ein Bau, fließen die Muscheln aus der Kasse in die Baustelle
// Damit die Kasse nie leer ist: beim Baustart fließt die Hälfte des Ersparten, danach 70 % jeder neuen Muschel (einstellbar).
function finanziere(anteil) {
  if (!S.projekt || S.kasse <= 0) return 0;
  const roh = anteil * 1 + (S.bauBruch || 0), ganz = Math.floor(roh); S.bauBruch = roh - ganz;
  const t = Math.min(ganz, S.kasse - 1, S.projekt.ziel - S.projekt.stand);   // mindestens 1 Muschel bleibt immer
  if (t <= 0) return 0;
  S.kasse -= t; S.projekt.stand += t; geaendert = true;
  if (S.projekt.stand >= S.projekt.ziel) projektFertig();
  return t;
}

// ---------- Bauprojekte + Bewohnerzahl der Homepage ----------
// Holt muscheltal/daten/insel.json und einwohner.csv direkt aus dem öffentlichen GitHub-Repo (immer aktuell),
// sonst aus dem Nachbarordner ../muscheltal/daten, sonst aus einstellungen.json. Der Ordner live/ reicht also allein.
const ROH = CFG.homepageDaten || 'https://raw.githubusercontent.com/alexbarthel22-crypto/Wissensvideos/claude/sweet-hamilton-2bxep9/muscheltal/daten/';
const LOKAL = path.join(DIR, '..', 'muscheltal', 'daten');
let BAUPROJEKTE = CFG.bewohner.ziele, bewohnerVonTikTok = false;
async function holeDatei(name) {
  try { const r = await fetch(ROH + name, { signal: AbortSignal.timeout(8000) }); if (r.ok) return await r.text(); } catch {}
  try { return fs.readFileSync(path.join(LOKAL, name), 'utf8'); } catch { return null; }
}
async function ladeHomepage() {
  const j = await holeDatei('insel.json');
  try {
    const d = JSON.parse(j);
    if (Array.isArray(d.baustellen) && d.baustellen.length)
      BAUPROJEKTE = d.baustellen.map(b => ({ name: b.name, icon: b.emoji || '🏗️', ziel: b.ziel, ort: 'Haupt-Insel' }));
  } catch {}
  const csv = await holeDatei('einwohner.csv');
  const n = csv ? csv.trim().split('\n').length - 1 : 0;
  if (n > 0 && !bewohnerVonTikTok && n > bewohner) { bewohner = n; S.bewohner = n; }   // still, ohne Ansage
  zustand();
}
setTimeout(ladeHomepage, 0); setInterval(ladeHomepage, 600000);

// ---------- Bewohner (= Follower) ----------
let bewohner = Math.max(S.bewohner || 0, CFG.bewohner.start || 0);
const zielJetzt = () => BAUPROJEKTE.filter(z => z.ziel > bewohner).sort((a, b) => a.ziel - b.ziel)[0] || null;
function setzeBewohner(n, quelle) {
  if (!n || n < 1) return;
  const vorher = zielJetzt();
  bewohner = n; S.bewohner = n; geaendert = true;
  if (vorher && bewohner >= vorher.ziel) {
    sende({ typ: 'ziel', name: vorher.name });
    sag(satz('zielErreicht', { zahl: bewohner, projekt: vorher.name }), 0);
  }
  zustand();
}
// TikTok-Regeln: Für Folgen/Teilen gibt es KEINE Belohnung (keine Muscheln, kein Haus, nichts für die Kasse) – nur ein Danke
// Profilbild aus den TikTok-Daten (wird über /bild vom Programm geholt – klappt auch durch den Tunnel)
const profilBild = u => u?.avatarThumb?.urlList?.[0] || u?.avatarMedium?.urlList?.[0] || u?.avatarLarge?.urlList?.[0] || u?.profilePictureUrl || u?.profilePicture?.url?.[0] || u?.profilePicture?.urls?.[0] || null;
const BILDER = new Map();
function follow(u) {
  const id = String(u.uniqueId || '').toLowerCase(), p = S.spieler[id];
  setzeBewohner(bewohner + 1, 'follow');
  if (!id || gesperrt(id)) return;
  const bildUrl = profilBild(u);
  sende({ typ: 'follow', id: p?.id || id, name: p?.name || '@' + u.uniqueId, nr: bewohner, bild: bildUrl ? '/bild?u=' + encodeURIComponent(bildUrl) : null });
  if (!followDank.some(x => x.id === id) && einmal(id, 'follow', 10 * 60000)) followDank.push({ id, name: p?.name || '@' + u.uniqueId });
}

// Nur einmal danken/ansagen pro Person und Art, auch wenn es oft hintereinander passiert (Muscheln zählen trotzdem jedes Mal)
const zuletztGedankt = new Map(), geschenkStufe = new Map();
const seltenZeit = new Map();                             // fester Mindestabstand (verlängert sich nicht, anders als einmal)
const seltenFrei = (id, art, ms) => Date.now() - (seltenZeit.get(id + '|' + art) || 0) >= ms;   // nur nachsehen, nichts merken
function selten(id, art, ms) { const k = id + '|' + art; if (Date.now() - (seltenZeit.get(k) || 0) < ms) return false; seltenZeit.set(k, Date.now()); return true; }
function einmal(id, art, ms) {
  const k = id + '|' + art, t = zuletztGedankt.get(k) || 0;
  if (Date.now() - t < ms) { zuletztGedankt.set(k, Date.now()); return false; }   // weiter hintereinander → Fenster verlängern
  zuletztGedankt.set(k, Date.now()); return true;
}
setInterval(() => { for (const [k, t] of zuletztGedankt) if (Date.now() - t > 3600000) zuletztGedankt.delete(k); }, 600000);
function teilen(u) {
  const p = S.spieler[String(u.uniqueId || '').toLowerCase()]; if (!p || p.gesperrt) return;
  if (einmal(p.id, 'teilen', 10 * 60000)) { sende({ typ: 'teilen', id: p.id }); sag(satz('teilen', { name: sprechName(p) }), 1); }   // nur Danke, keine Belohnung
  zustand();
}

// ---------- Mehr Abwechslung: Like-Feuerwerk, Meilensteine, kleine Überraschungen ----------
let letztesLikeFeuer = 0, letzterMeilenstein = null, letzterMoment = Date.now();
setInterval(() => {
  const jetzt = Date.now(), l20 = likeLog.filter(([t]) => jetzt - t < 20000).reduce((a, [, n]) => a + n, 0);
  const normal = Math.max(1, likeRateMin()) / 3;           // übliche Likes pro 20 s
  // Alle zusammen liken gerade sehr viel → Feuerwerk über der großen Muschel
  if (l20 >= Math.max(60, normal * 2) && jetzt - letztesLikeFeuer > 60000) {
    letztesLikeFeuer = jetzt; sende({ typ: 'likeFeuer', n: l20 });
    if (jetzt - letzterLikeDank >= 60000) letzterLikeDank = jetzt, sag(satz('herzenDank'), 1);
  }
  // Meilensteine: alle 1.000 Likes ein großes Fest
  const ms = Math.floor((S.likesGesamt || 0) / (CFG.likeMeilenstein || 1000));
  if (letzterMeilenstein == null) letzterMeilenstein = ms;
  else if (ms > letzterMeilenstein) {
    letzterMeilenstein = ms; const zahl = ms * (CFG.likeMeilenstein || 1000);
    sende({ typ: 'meilenstein', zahl }); if (jetzt - letzterLikeDank > 30000) { letzterLikeDank = jetzt; herzenStand = S.likesGesamt; sag(satz('herzenDank'), 1); }
  }
  // Kleine Überraschung zwischendurch (nicht während Events), etwa jede Minute
  if (!EV.laeuft() && jetzt - letzterMoment > 20000 + Math.random() * 15000) {
    letzterMoment = jetzt;
    const arten = ['ballon', 'moewen', 'konfetti', 'muschelShow', 'hausParty', 'delfine', 'krabben', 'blasen', 'drachen'];
    const art = arten[Math.floor(Math.random() * arten.length)], aktive = Object.values(S.spieler).filter(p => !p.gesperrt && jetzt - (p.zuletzt || 0) < 900000);
    const p = aktive[Math.floor(Math.random() * aktive.length)];
    if (art === 'hausParty' && !p) return;
    sende({ typ: 'moment', art, id: p?.id, name: p?.name }); momentNeu = { art, t: jetzt };
    const satzMoment = { ballon: 'Schaut mal … ein Heißluftballon über der Insel!', moewen: 'Da fliegt ein Möwenschwarm vorbei!', konfetti: 'Einfach so … Konfetti für alle!', muschelShow: 'Die große Muschel leuchtet … Lichtershow!', hausParty: p ? `Kleine Party bei ${sprechName(p)}!` : '', delfine: 'Delfine! … Seht ihr sie springen?', krabben: 'Die Krabben machen eine Parade!', blasen: 'Seifenblasen über der Insel!', drachen: 'Da fliegt ein Drachen!' }[art];
    // Überraschungsmomente nur sichtbar, ohne Ansage (spart Stimm-Guthaben)
  }
}, 2000);
const zufallText = a => a[Math.floor(Math.random() * a.length)];

// ---------- Mini-Aufgaben zwischen den Events: es gibt immer etwas zu tun ----------
var aufgabe = null, naechsteAufgabe = Date.now() + 30000;
const AUFGABE_WORTE = ['sonne', 'palme', 'welle', 'strand', 'krabbe', 'insel', 'urlaub', 'möwe'];
// Sechs Arten im Wechsel. Was zu tun ist, steht genau auf der Tafel; gesprochen wird ein fester Satz (spart Sprach-Guthaben).
let miniFolge = [];
function miniAufgabe() {
  const ART = {
    wort() { const w = zufallText(AUFGABE_WORTE); return { wort: w, text: `Schreib „${w}“!`, sag: `Mini-Aufgabe! Schreibt ${w}! Die ersten fünf bekommen Muschel-Taler.` }; },
    rechnen() { const [auf, z] = kopfAufgabe(); return { zahl: true, wort: String(z), text: `Wie viel ist ${auf}? Schreib die Zahl!`, sag: 'Kopfrechnen! Die Aufgabe steht auf der Tafel. Schreibt das Ergebnis in den Chat!' }; },
    rueckwaerts() { const w = zufallText(['palme', 'krabbe', 'sonne', 'insel', 'melone', 'strand', 'anker', 'urlaub', 'hafen', 'vulkan']); return { wort: w, raetsel: [...w].reverse().join(''), text: `Rückwärts: „${[...w].reverse().join('').toUpperCase()}“. Schreib es richtig herum!`, sag: 'Alles rückwärts! Schreibt das Wort von der Tafel richtig herum in den Chat!' }; },
    luecke() { const w = zufallText(['palme', 'krabbe', 'melone', 'strand', 'muschel', 'vulkan', 'kompass', 'gewitter', 'delfin', 'lagune']); return { wort: w, text: `Lückenwort: ${[...w.toUpperCase()].map(c => /[AEIOU]/.test(c) ? '_' : c).join(' ')}. Schreib das ganze Wort!`, sag: 'Lückenwort! Auf der Tafel fehlen Buchstaben. Schreibt das ganze Wort in den Chat!' }; },
    salat() { const w = zufallText(['strand', 'hafen', 'wolke', 'palme', 'sonne', 'insel', 'anker', 'melone', 'krabbe']); let m; do m = [...w].sort(() => Math.random() - .5).join(''); while (m === w); return { wort: w, raetsel: m, text: `Buchstabensalat: ${[...m.toUpperCase()].join(' ')}. Schreib das richtige Wort!`, sag: 'Buchstabensalat! Bringt die Buchstaben auf der Tafel in die richtige Reihenfolge und schreibt das Wort!' }; },
    reihe() { const a = 1 + Math.floor(Math.random() * 5), s = 2 + Math.floor(Math.random() * 5), l = zufallText([[0, 1, 2, 3, 4].map(k => a + k * s), [0, 1, 2, 3, 4].map(k => (k + 1) * s), [0, 1, 2, 3, 4].map(k => a * 2 ** k)]); return { zahl: true, wort: String(l[4]), text: `Wie geht es weiter?  ${l.slice(0, 4).join(', ')}, ?`, sag: 'Zahlenreihe! Welche Zahl kommt als Nächstes? Schreibt sie in den Chat!' }; },
  };
  if (!miniFolge.length) miniFolge = Object.keys(ART).sort(() => Math.random() - .5);
  return ART[miniFolge.pop()]();
}
setInterval(() => {
  const jetzt = Date.now();
  if (aufgabe) {
    const fertigA = jetzt > aufgabe.bis || (aufgabe.art === 'wort' && aufgabe.gewinner.length >= 5) || (aufgabe.art === 'likes' && aufgabe.stand >= aufgabe.ziel);
    if (!fertigA) return;
    if (aufgabe.art === 'likes' && aufgabe.stand >= aufgabe.ziel) for (const id of aufgabe.dabei) { const q = S.spieler[id]; if (q) gibMuscheln(q, 3, 'aufgabe'); }
    const geschafft = aufgabe.art === 'wort' ? aufgabe.gewinner.length > 0 : aufgabe.stand >= aufgabe.ziel;
    sende({ typ: 'aufgabeEnde', gut: geschafft, text: aufgabe.art === 'wort' ? (geschafft ? aufgabe.gewinner.map(id => S.spieler[id]?.name).filter(Boolean).slice(0, 5).join(', ') + ' · je 5 🪙' : 'Diesmal war keiner schnell genug') : (geschafft ? `${aufgabe.dabei.size} Liker · je 3 🪙` : 'Knapp verpasst!') });
    if (geschafft) sag(satz('miniFertig'), 3);
    aufgabe = null; naechsteAufgabe = jetzt + 30000 + Math.random() * 20000; zustand(); return;
  }
  if (EV.laeuft() || jetzt < naechsteAufgabe || EV.naechstesIn() < 40) return;
  if (true) {                                              // nur Wort-Aufgaben (keine Like-Aufgaben – TikTok-Regeln)
    const neu = miniAufgabe();
    aufgabe = { art: 'wort', gewinner: [], bis: jetzt + 28000, ...neu };
    sag(neu.sag, 2);
  } else {
    const ziel = Math.max(30, Math.round(likeRateMin() * .35 / 10) * 10);
    aufgabe = { art: 'likes', ziel, stand: 0, dabei: new Set(), text: `Liked zusammen ${ziel}-mal – alle Liker bekommen 3 🪙`, bis: jetzt + 25000 };
    sag(`Mini-Aufgabe! … Liked zusammen ${ziel} mal!`, 2);
  }
  sende({ typ: 'aufgabe' }); zustand();
}, 1000);
// Mini-Aufgabe gelöst? Ähnlich geschriebene Wörter zählen, bei Zahlen auch „= 42“ oder „42!“ – nur das bloße Abschreiben der Aufgabe nicht
function aufgabeGeloest(t) {
  if (aufgabe.zahl) { const z = String(t).match(/-?\d+/g); return (z?.length === 1 && z[0] === aufgabe.wort) || alsZiffer(t) === aufgabe.wort; }
  if (normal(t).includes(normal(aufgabe.wort))) return true;
  if (aufgabe.raetsel && normal(t) === normal(aufgabe.raetsel)) return false;
  const w = sauber(t).split(' '); return w.length <= 6 && (w.length <= 2 && fehler(t, aufgabe.wort) < 9 || w.some(x => fehler(x, aufgabe.wort) < 9));
}
function aufgabeKommentar(p, t) {                        // gibt true zurück, wenn der Kommentar die Aufgabe löst
  if (aufgabe?.art !== 'wort' || aufgabe.gewinner.includes(p.id) || aufgabe.gewinner.length >= 5) return false;
  if (!aufgabeGeloest(t)) return false;
  aufgabe.gewinner.push(p.id); gibMuscheln(p, 5, 'aufgabe'); zustand(); return true;
}
const likeRateMin = () => { const t = Date.now() - 300000; return likeLog.filter(([z]) => z > t).reduce((a, [, n]) => a + n, 0) / 5; };

// ---------- Gemeinschaftsprojekt (wird per Abstimmungs-Event gewählt) ----------
function projektStarten(pr) {
  S.projekt = { id: pr.id, name: pr.name, ziel: pr.ziel, stand: 0 }; geaendert = true;
  sende({ typ: 'projekt', id: pr.id });
  const aus = finanziere(S.kasse * (CFG.kasse.startAnteil ?? .5));   // die Hälfte des Ersparten fließt sofort in den Bau

  zustand();
}
function projektFertig() {
  const pr = S.projekt; S.fertig.push(pr.id); S.projekt = null; geaendert = true;
  sende({ typ: 'fertig', id: pr.id });
  const def = CFG.abstimmung.projekte.find(x => x.id === pr.id) || {};
  sag(satz('projektFertig', { Projekt: grossKlein(def.der || pr.name) }), 0);
  sag(satz('jobErklaert'), 1);
  const nr = S.fertig.length - 1; setTimeout(() => jobVerlosen(nr), 8000);   // nach der Bau-Animation: Job verlosen
}

// ---------- Große Grundstücke: ab einer Stufe zieht das Haus auf einen Doppelplatz ----------
// Große Grundstücke nutzen dieselben Bauplätze wie die Stadtgebäude – mit Abstand dahinter, Gebäude überspringen sie.
function villaVergeben(p) {
  if (!p || S.villen[p.id] != null) return;
  const belegt = new Set(Object.values(S.villen));
  let nr = S.fertig.length + 4 + Object.keys(S.villen).length;
  while (belegt.has(nr)) nr++;
  S.villen[p.id] = nr; geaendert = true;
  sende({ typ: 'umzug', id: p.id, name: p.name, nr });
  sag(`${sprechName(p)} zieht aufs große Grundstück! … Doppelt so viel Platz!`, 1);
  zustand();
}

// ---------- Jobs: Jedes fertige Gebäude bekommt einen Job, verlost unter den Zuschauern (Gehalt: Muscheln) ----------
const imGebaeude = def => (def.der || '').startsWith('die ') ? 'in der ' + def.name : 'im ' + def.name;
function jobVerlosen(nr) {
  const gid = S.fertig[nr]; if (!gid || S.jobs[nr]) return false;
  if (!TEST && tiktokStatus !== 'verbunden') return false; // Jobs nur im laufenden LIVE verlosen
  const vergeben = new Set(Object.values(S.jobs).map(j => j.id));
  const kand = Object.values(S.spieler).filter(p => !p.gesperrt && !vergeben.has(p.id) && Date.now() - (p.zuletzt || 0) < 15 * 60000);
  if (!kand.length) return false;                          // gerade niemand da – wird später nachgeholt
  const p = kand[Math.floor(Math.random() * kand.length)], def = CFG.abstimmung.projekte.find(x => x.id === gid) || { name: gid };
  S.jobs[nr] = { id: p.id, seit: Date.now() }; geaendert = true;
  const geh = CFG.jobs?.gehalt ?? 5;
  sende({ typ: 'job', nr, id: p.id, name: p.name, wo: imGebaeude(def), gehalt: geh });
  sag(`${sprechName(p)} gewinnt den Job ${imGebaeude(def)}! … ${geh === 1 ? 'Ein' : geh} Muschel-Taler Gehalt!`, 1);
  zustand(); return true;
}
setInterval(() => { for (let i = 0; i < S.fertig.length; i++) if (!S.jobs[i] && jobVerlosen(i)) break; }, 30000);   // offene Jobs verlosen (nach dem Start nacheinander, alle 30 s einer)
setInterval(() => {                                        // Zahltag: Gehalt für alle mit Job
  if (!TEST && tiktokStatus !== 'verbunden') return;       // kein Gehalt, solange kein LIVE läuft
  const geh = CFG.jobs?.gehalt ?? 5; let n = 0;
  for (const j of Object.values(S.jobs)) { const p = S.spieler[j.id]; if (p && !p.gesperrt) { gibMuscheln(p, geh, 'gehalt'); n++; } }
  if (n) { sende({ typ: 'zahltag', n, gehalt: geh }); sag(`Zahltag! … Alle mit Job bekommen ${geh} Muschel-Taler Gehalt.`, 2); }
}, (CFG.jobs?.gehaltMinuten ?? 5) * 60000);

// ---------- Überraschungs-Events (events.mjs) ----------
const likeLog = [];
function belohne(p, n, extra) {
  if (!p) return;
  if (extra?.farbe) { p.farbe = extra.farbe; sende({ typ: 'farbe', id: p.id }); }
  if (extra?.anbau && !p.anbauten.includes(extra.anbau)) { p.anbauten.push(extra.anbau); sende({ typ: 'anbau', id: p.id, was: extra.anbau }); }
  p.eventMuscheln = (p.eventMuscheln || 0) + n;
  gibMuscheln(p, n, 'event'); inKasse(n);                 // Mitspielen füllt die gemeinsame Kasse
}
const EV = macheEvents({
  CFG, test: TEST, sende: e => { if (e.typ === 'eventEnde') danachBis = Date.now() + 17000; sende(e); }, zustand: () => zustand(), sag: (t, pr, ersatz) => sag(t, pr, ersatz), ersatzSatz: () => satz('eventErsatz'), get eventVerlauf() { return S.eventVerlauf || []; }, eventMerken: id => { S.eventVerlauf = [id, ...(S.eventVerlauf || []).filter(x => x !== id)].slice(0, 24); geaendert = true; }, spruch: (a, w) => satz(a, w), gratis: t => !kosten(t), belohne, name: p => sprechName(p), artikel: n => artikel(n),
  spieler: id => S.spieler[id],
  stadt: n => S.staedte?.[n], staedte: () => Object.values(S.staedte || {}).sort((a, b) => b.stock - a.stock), stadtAus: t => stadtAus(t),
  turmWachsen: (n, um) => { const s = S.staedte?.[n]; if (s) { turmWachsen(s, um); turmFuehrung(); geaendert = true; } },
  aktive: min => Object.values(S.spieler).filter(p => !p.gesperrt && Date.now() - (p.zuletzt || 0) < min * 60000),
  likeRate: () => { const t = Date.now() - 300000; while (likeLog.length && likeLog[0][0] < t) likeLog.shift(); return likeLog.reduce((a, [, n]) => a + n, 0) / 5; },
  rekord: v => { if (v != null) { S.likeRekord = v; geaendert = true; } return S.likeRekord || 150; },
  hatProjekt: () => !!S.projekt,
  // kein Limit: noch nicht gebaute zuerst (gemischt), danach schon gebaute (gemischt)
  offeneProjekte: () => { const m = a => a.sort(() => Math.random() - .5), neu = CFG.abstimmung.projekte.filter(x => !S.fertig.includes(x.id)).sort((a, b) => a.ziel - b.ziel); return [...m(S.fertig.length < 6 ? neu.slice(0, 6) : neu), ...m(CFG.abstimmung.projekte.filter(x => S.fertig.includes(x.id)))]; },
  projektStarten,
});
setInterval(zustand, 1000);

// ---------- Stimme (macOS „say“, unbegrenzt, offline) ----------
// Prio 0: Geschenk-Dank, Event-Ansagen · 1: Follow-Dank, Countdown · 2: Haus-Ausbau · 3: Kleinkram · 4: Dauer-Moderation
// Untertitel erscheinen genau dann, wenn Kerstin den Satz spricht. „…“ im Text = Sprechpause.
const warte = []; let spricht = false; const gesprochen = [], kleinkram = [];   // kleinkram: nur Prio-2/3-Ansagen fürs Limit
const TON_DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'muscheltal-ton-')); let tonNr = 0;
let stimme = CFG.stimme.mac, stilleSeit = Date.now();
const ECHT = !STILL && process.platform === 'darwin';
const dauerMs = t => t.length * 62 + (t.match(/…/g) || []).length * 450 + 300;   // Schätzung ohne echte Stimme
let ohnePausen = false;                                    // manche Premium-Stimmen hängen an [[slnc]]-Befehlen
const fuerStimme = t => ohnePausen ? t.replace(/\s*…\s*/g, ', ') : t.replace(/\s*…\s*/g, ' [[slnc 250]] ').replace(/([!?])\s+/g, '$1 [[slnc 150]] ');
const ohneLike = t => String(t)
  .replace(/\bgeliked\b/gi, 'Herzen geschickt').replace(/\bliked\b/gi, 'schickt Herzen').replace(/\bliken\b/gi, 'Herzen schicken')
  .replace(/\bLike-/gi, 'Herzen-').replace(/\bLikes\b/gi, 'Herzen').replace(/\bLike\b/gi, 'Herz');
function sag(text, prio = 2, ersatz = '') {
  if (!text) return;
  text = ohneLike(text);                                    // Das Wort „Like“ wird nie ausgesprochen
  if (satzAnstoessig(text)) { console.log('🚫 Satz nicht gesprochen (Filter):', text); return; }
  const jetzt = Date.now();
  while (gesprochen.length && jetzt - gesprochen[0] > 60000) gesprochen.shift();
  while (kleinkram.length && jetzt - kleinkram[0] > 60000) kleinkram.shift();
  if (prio >= 2 && prio <= 3) { if (kleinkram.length >= CFG.stimme.maxProMinute) return; kleinkram.push(jetzt); }   // Kleinkram nicht stapeln
  warte.push({ text, prio, t: jetzt, ersatz });
  warte.sort((a, b) => a.prio - b.prio || a.t - b.t);
  // Geschenk-Dank und Event-Ansagen (Prio 0/1) werden nie verworfen, nur Kleinkram
  while (warte.length > CFG.stimme.maxWarteschlange) { const i = warte.findLastIndex(w => w.prio >= 2); if (i < 0) break; warte.splice(i, 1); }
  // Veraltete Kleinigkeiten (älter als 20 s) fallen weg
  for (let i = warte.length - 1; i >= 0; i--) if (warte[i].prio >= 2 && jetzt - warte[i].t > 20000) warte.splice(i, 1);
  weiter();
}
let sprichtSeit = 0, ansageNr = 0;
// Sicherung: Sprache erzeugen darf max. 10 s dauern, Abspielen max. 20 s. Hängt das Erzeugen öfter, hilft sich das Programm selbst.
let schritt = '', haenger = 0;
setInterval(() => {
  const grenze = schritt === 'piper' ? 8000 : schritt === 'gemini' ? 35000 : schritt === 'erzeugen' ? 25000 : 20000;
  if (schritt === 'piper' && spricht && Date.now() - sprichtSeit >= grenze) { console.log('⚠️  Piper hing – starte die Stimme neu.'); sprichtSeit = Date.now(); PIPER.neustart(); return; }
  if (!spricht || Date.now() - sprichtSeit < grenze) return;
  console.log(`⚠️  Ansage hing beim ${schritt === 'erzeugen' ? 'Erzeugen der Sprache (say, Stimme „' + stimme + '“)' : schritt === 'abspielen' ? 'Abspielen (afplay)' : 'Warten (' + schritt + ')'} – weiter geht’s.`);
  if (schritt === 'erzeugen' && ++haenger >= 2) {
    haenger = 0;
    if (!ohnePausen) { ohnePausen = true; console.log('   → Versuche es ab jetzt ohne Sprechpausen-Befehle.'); }
    else { const e = CFG.stimme.macErsatz.shift(); if (e) { stimme = e; console.log(`   → Wechsle auf die Stimme „${e}“.`); } }
  }
  sprichtSeit = Date.now();
  if (sayProzess && sayProzess.exitCode === null) { try { sayProzess.kill(); } catch { fertig(); } } else fertig();
}, 1000);
// Lautstärke-Verlauf einer WAV-Datei (alle 50 ms ein Wert 0–9) – damit bewegt Shelly den Mund genau im Rhythmus der Stimme
function huelle(datei) {
  try {
    const b = fs.readFileSync(datei); if (b.toString('ascii', 0, 4) !== 'RIFF') return null;
    let o = 12, rate = 24000, kan = 1, bits = 16, start = -1, len = 0;
    while (o + 8 <= b.length) { const id = b.toString('ascii', o, o + 4), gr = b.readUInt32LE(o + 4); if (id === 'fmt ') { kan = b.readUInt16LE(o + 10); rate = b.readUInt32LE(o + 12); bits = b.readUInt16LE(o + 22); } if (id === 'data') { start = o + 8; len = Math.min(gr, b.length - start); break; } o += 8 + gr + (gr & 1); }
    if (start < 0 || bits !== 16) return null;
    const schritt = Math.round(rate * .05) * kan, n = Math.floor(len / 2), rms = [];
    for (let i = 0; i < n; i += schritt) { let q = 0, c = 0; for (let j = i; j < Math.min(n, i + schritt); j += kan * 2) { const v = b.readInt16LE(start + j * 2) / 32768; q += v * v; c++; } rms.push(Math.sqrt(q / Math.max(1, c))); }
    const max = Math.max(.02, ...rms);
    return { ms: Math.round(n / kan / rate * 1000), werte: rms.map(v => Math.min(9, Math.round(v / max * 9))).join('') };
  } catch { return null; }
}
function fertig() { ansageNr++; spricht = false; stilleSeit = Date.now(); setTimeout(weiter, 50); }
// Cappys Erkennungsgeräusch: feste Aufnahme, kostet keine Stimme. Vor Begrüßungen, neuen Followern und Gewinnern.
let mjuepZeit = 0; const MJUEP = path.join(DIR, 'seite', 'mjuep.wav');
function mjuep(prio = 1, abstand = 50) { if (CFG.shelly === false || Date.now() - mjuepZeit < abstand * 1000) return; mjuepZeit = Date.now(); warte.push({ text: 'Mjüp-mjüp!', prio, t: Date.now() - 1, geraeusch: true }); warte.sort((a, b) => a.prio - b.prio || a.t - b.t); }
function geraeusch(text) {
  const h = huelle(MJUEP); if (!h) return fertig(); schritt = 'seite'; sende({ typ: 'ansage', text, ms: h.ms, mund: h.werte }); sende({ typ: 'mjuep' });
  if (ECHT) {
    if (CFG.stimme.wiedergabe !== 'mac' && seiteHatTon() && Date.now() > stimmeFehlerBis) { const z = path.join(TON_DIR, 'mjuep.wav'); try { fs.copyFileSync(MJUEP, z); } catch {} sende({ typ: 'stimme', id: tonSeite, url: '/ton/mjuep.wav?' + Date.now() }); }
    else { const ap = spawn('afplay', ['-v', String(CFG.ton.stimmeAufMac ?? 1), MJUEP]); ap.on('error', () => {}); }
  }
  setTimeout(fertig, h.ms + 120);
}
// Fest eingeplant: Follower feiern (sofort), Melone, muscheltal.de und Folgen-Aufruf. Schiebt sich VOR den Kleinkram,
// sonst kommt es bei vollem Chat nie dran. Nur Event-Ansagen (Prio 0) gehen vor.
let letzteEinlage = 0, letztesAnfeuern = 0, letzterMomentSatz = 0, danachBis = 0, herzenStand = S.likesGesamt || 0;
var momentNeu = null;
let schnellFolge = 0;
// Wartet gerade echte Interaktion? Dann haben Fakten, Witze und Plaudern Pause.
// Aufforderung „schreib Haus“: gezählt wird jeder Satz, egal aus welcher Gruppe. Dazwischen liegen mindestens hausRufSek Sekunden (Begrüßungen: hausGrussSek)
const HAUS_RUF = /schreib[^.!?]*\bHaus\b|\bHaus\b[^.!?]*schreib|\bHaus in den Chat|(ein|einem|nur ein) Wort[^.!?]*\bHaus\b/i;
var letzterHausRuf = Date.now() - 135000;
const hausFrei = (sek = CFG.hausRufSek ?? 150) => Date.now() - letzterHausRuf > sek * 1000;
const satzRuhig = (art, w) => { let t = ''; for (let i = 0; i < 12; i++) if (!HAUS_RUF.test(t = satz(art, w)) || hausFrei()) break; return t; };
const jemandWartet = () => followDank.length > 0 || begruessen.some(b => !b.zurueck && !S.spieler[b.id]);
// Hinweise auf muscheltal.de: etwa alle 10 Min. der geheime Erfolg fürs Zuschauen (nur, wenn Zuschauer auch wirklich gemeldet werden), etwa alle 5 Min. „spiel selbst mit“
function hinweisSeite(jetzt, spaet) {
  if (!CFG.hinweisSeite) return;                            // aus: keine Verweise auf andere Seiten, keine Belohnung fürs Zuschauen (TikTok-Einschränkung vom 22.12.)
  if ((LIVE_KEY || TEST) && jetzt > naechsterErfolg + spaet) { naechsterErfolg = jetzt + (570 + Math.random() * 60) * 1000; naechsteWerbung = Math.max(naechsteWerbung, jetzt + 150000); letzteEinlage = jetzt; sende({ typ: 'erfolgLive' }); return satz('erfolgLive'); }
  if (jetzt > naechsteWerbung + spaet) { naechsteWerbung = jetzt + (285 + Math.random() * 30) * 1000; letzteEinlage = jetzt; sende({ typ: 'werbung' }); return satz('werbung'); }
}
function einschieben() {
  const jetzt = Date.now(), vor = (text, ersatz = '') => warte.unshift({ text, prio: .5, t: jetzt, ersatz });
  if (warte[0]?.prio < 1) return;
  // Auch bei Dauerandrang: nach 75 Sekunden Verspätung kommt der kurze Hinweis dazwischen (nie im Event oder kurz davor)
  if (!EV.laeuft() && EV.naechstesIn() > 14) { const h = hinweisSeite(jetzt, 75000); if (h) return vor(h); }
  if (jetzt > naechsterBesitzer + 180000 && !EV.laeuft() && EV.naechstesIn() > 14) { naechsterBesitzer = jetzt + 3600000; letzteEinlage = jetzt; return vor(satz('besitzer')); }
  if (followDank.length) {
    const f = followDank.shift(), voll = sprechName({ name: f.name });
    vor(satz('followEins', { name: voll }), satz('followOhne'));
    if (CFG.shelly !== false && jetzt - mjuepZeit > 20000) { mjuepZeit = jetzt; warte.unshift({ text: 'Mjüp-mjüp!', prio: .5, t: jetzt - 1, geraeusch: true }); }
    return;
  }
  const rest = EV.laeuft() ? EV.restSek() : null, luft = rest == null ? EV.naechstesIn() > 7 : rest > 14;   // kurz vor einer festen Ansage nichts Langes mehr anfangen
  for (let i = begruessen.length - 1; i >= 0; i--) { const b = begruessen[i]; if ((!b.zurueck && S.spieler[b.id]) || jetzt - b.t > 240000) begruessen.splice(i, 1); }   // spielt schon mit oder ist wohl längst weg
  const neue = begruessen.filter(b => !b.zurueck);
  // Danke an einzelne Zuschauer für ihre Herzen (zwischen den Begrüßungen, jede Person höchstens alle 5 Minuten)
  if (luft && jetzt - letzterHerzDank > (rest == null ? 25000 : 40000)) { const n = herzDank(); if (n) { letzterLikeDank = jetzt; return vor(satz('danke', { name: n }), satz('dankeOhne')); } }
  // Neue Zuschauer begrüßen: sofort, bei vielen in Vierergruppen direkt hintereinander, bis alle dran waren. Im Event bleibt dazwischen Platz fürs Spiel.
  const abstand = rest == null || !warte.length ? 0 : neue.length >= 4 ? (CFG.begruessungEventAndrangSek ?? 9) : (CFG.begruessungEventSek ?? 20);
  if (neue.length && luft && jetzt - letzteNeuBegruessung > abstand * 1000) {
    letzteNeuBegruessung = jetzt; const gruppe = neue.slice(0, neue.length === 5 ? 3 : 4); for (const b of gruppe) begruessen.splice(begruessen.indexOf(b), 1);
    const h = new Date().getHours(), gruss = h >= 5 && h < 11 ? 'Guten Morgen' : h >= 11 && h < 17 ? 'Guten Tag' : h >= 17 && h < 23 ? 'Guten Abend' : 'Hallo';
    sende({ typ: 'neuHallo', name: gruppe.map(b => b.anzeige).join(', '), gruss });
    const klar = gruppe.map(b => b.name), schnell = neue.length > 4 && ++schnellFolge % 3; if (neue.length <= 4) schnellFolge = 0;   // Andrang: „Schreibt Haus“ nur bei jeder dritten Gruppe, dafür mehr Namen
    if (!hausFrei(CFG.hausGrussSek ?? 90)) return vor(klar.length === 1 ? satz('begruessungNett', { gruss, name: klar[0] }) : satz('begruessungNettMehrere', { gruss, namen: namenListe(klar) }), satz('begruessungNettOhne'));
    if (klar.length === 1) return vor(satz('begruessungHaus', { gruss, name: klar[0] }), satz('begruessungHausOhne', { gruss }));
    return vor(satz(schnell ? 'begruessungSchnell' : 'begruessungHausMehrere', { gruss, namen: namenListe(klar) }), satz('begruessungHausOhneMehrere', { gruss }));
  }
  // Bekannte Gesichter
  if (rest == null && luft) { const i = begruessen.findIndex(b => b.zurueck); if (i >= 0) { const b = begruessen.splice(i, 1)[0]; return vor(b.besuche >= 3 && Math.random() < .5 ? satzRuhig('begruessungTreu', { name: b.name, besuche: b.besuche }) : satzRuhig('begruessungZurueck', { name: b.name })); } }
  // Mitten im Event einmal kräftig anfeuern
  if (rest != null) { if (!jemandWartet() && rest <= 26 && rest >= 15 && jetzt - letztesAnfeuern > 60000) { letztesAnfeuern = jetzt; const t = fuellsatz(true); if (t) return vor(t); } return; }
  // Ab hier nur noch Lückenfüller. Aufrufe (Folgen, muscheltal.de) dürfen bei Dauerandrang nach 2 Minuten Verspätung trotzdem kurz dazwischen.
  if (jemandWartet() && !(EV.naechstesIn() > 14 && jetzt > naechsterFolgeAufruf + 120000)) return;
  // Kommentieren, was gerade zu sehen ist (Ballon, Delfine …) und was eben los war
  if (spassFrei() && EV.naechstesIn() > 12 && momentNeu && jetzt - momentNeu.t < 3500 && jetzt - letzterMomentSatz > 45000) { const t = satz('moment_' + momentNeu.art); momentNeu = null; if (t) { letzterMomentSatz = letzteEinlage = jetzt; return vor(t); } }
  if (danachBis && jetzt > danachBis - 14000) { const ok = jetzt < danachBis; danachBis = 0; if (ok && spassFrei()) { letzteEinlage = jetzt; return vor(satz('eventDanach')); } }
  if (EV.naechstesIn() <= 14 || jetzt - letzteEinlage < 9000) return;
  // Herzen: spätestens alle 3 Minuten bedanken, wenn seitdem welche kamen (immer erst danach, nie als Aufruf)
  if (jetzt - letzterLikeDank > 180000 && (S.likesGesamt || 0) - herzenStand >= 25) { letzterLikeDank = letzteEinlage = jetzt; herzenStand = S.likesGesamt; return vor(satz('herzenDank')); }
  if (letzteFuellArt !== 'spass' && CFG.shelly !== false && jetzt > naechsteMelone) {
    naechsteMelone = jetzt + (300 + Math.random() * 120) * 1000; letzteEinlage = jetzt; sende({ typ: 'melone' });
    const q = Object.values(S.spieler).filter(p => !p.gesperrt && jetzt - (p.zuletzt || 0) < 240000 && klarname(p.name)), p = q[Math.floor(Math.random() * q.length)];
    return vor(p && Math.random() < .35 ? satz('meloneName', { name: sprechName(p) }) : satz('melone'), satz('melone'));
  }
  // Aktivität: höchstens alle hausRufSek Sekunden „Haus schreiben = mitspielen“, dazwischen erklärt Cappy, was man schreiben kann (keine Umfragen)
  // Einmal pro Stunde: Cappys Besitzer Alex (erstes Mal nach etwa 12 Minuten)
  if (jetzt > naechsterBesitzer) { naechsterBesitzer = jetzt + 3600000; letzteEinlage = jetzt; return vor(satz('besitzer')); }
  if (letzteFuellArt !== 'haus' && hausFrei()) { letzteEinlage = jetzt; return vor(satz('hausAufruf')); }
  { const h = hinweisSeite(jetzt, 0); if (h) return vor(h); }
  if (jetzt > naechsterFolgeAufruf) { naechsterFolgeAufruf = jetzt + (570 + Math.random() * 120) * 1000; letzteEinlage = jetzt; sende({ typ: 'folgeAufruf' }); return vor(satz('folgeAufruf')); }
}
// Füllsätze: „spass“ (Cappy labert) und „info“ (so spielst du mit) wechseln sich immer ab – nie zwei gleiche Arten hintereinander
// (Neu gewichtet: überwiegend Anweisungen, was man schreiben kann. Lustiges höchstens alle spassPauseSek Sekunden, Melone hat ihren eigenen Takt.)
const INFO_ARTEN = { haus: 'hausAufruf', bau: 'plauschBau', taler: 'plauschTaler', info: 'plauschInfo', insel: 'plauschInsel' }, artZeit = {};
let letzterSpass = Date.now();
const spassFrei = () => letzteFuellArt !== 'spass' && Date.now() - letzterSpass > (CFG.spassPauseSek ?? 170) * 1000;
const alsArt = (g, art) => festeSaetzeAus(g).map(t => [ohneLike(t), art]);
const FUELL = new Map([...alsArt(['plauschKurz'], 'kurz'), ...Object.entries(INFO_ARTEN).flatMap(([art, g]) => alsArt([g], art)), ...alsArt(['plauschEventInfo'], 'event'), ...alsArt(['laber', 'sarkasmus', 'sarkasmusEvent', 'melone', 'plausch', 'plauschEvent', 'eventDanach', ...gruppenNamen().filter(k => k.startsWith('moment_'))], 'spass')]);
var letzteFuellArt = '';
function weiter() {
  if (spricht) return;
  einschieben();
  // Letzte Kontrolle direkt vor dem Sprechen: Wurde inzwischen ein Füllsatz dazwischengeschoben, fällt der wartende weg
  while (warte.length && FUELL.has(warte[0].text) && (FUELL.get(warte[0].text) === letzteFuellArt || (warte[0].prio >= 4 && jemandWartet()))) warte.shift();
  if (!warte.length) return;
  if (warte[0].geraeusch) { const w = warte.shift(); spricht = true; sprichtSeit = Date.now(); letzteAnsageZeit = Date.now(); return geraeusch(w.text); }
  if (ECHT && !LEDA.aktiv() && !PIPER.bereit && piperErwartet()) { clearTimeout(weiter.t); weiter.t = setTimeout(weiter, 400); return; }   // Stimme startet gerade – kurz warten, nie die Mac-Stimme
  const { text, prio, ersatz } = warte.shift(); spricht = true; { const art = FUELL.get(text) || (/melone/i.test(text) ? 'spass' : ''); if (art === 'spass') letzterSpass = Date.now(); if (art) artZeit[art] = Date.now(); letzteFuellArt = art || (letzteFuellArt === 'spass' && prio < 1 ? 'spass' : ''); } if (HAUS_RUF.test(text)) letzterHausRuf = Date.now(); sprichtSeit = Date.now(); gesprochen.push(Date.now()); letzteAnsageZeit = Date.now();
  let untertitelDa = false;
  const untertitel = wav => { if (!untertitelDa) { untertitelDa = true; const h = wav ? huelle(wav) : null; sende({ typ: 'ansage', text, ms: h ? h.ms : dauerMs(text), mund: h ? h.werte : null }); } };
  if (!(ECHT && LEDA.aktiv())) untertitel();                // bei Cappy erst, wenn die Stimme bereit ist (fällt ein Satz weg, kein stummer Untertitel)
  if (!ECHT) { setTimeout(fertig, dauerMs(text)); return; }
  const aufSeite = CFG.stimme.wiedergabe !== 'mac' && seiteHatTon() && Date.now() > stimmeFehlerBis;
  // Sprach-Speicher: schon einmal erzeugte Sätze werden sofort wieder abgespielt (spart die lange Erzeugung)
  const key = crypto.createHash('md5').update(`${LEDA.aktiv() ? 'gemini:' + LEDA.stimme : PIPER.bereit ? 'piper2:' + PIPER.name : stimme}|${CFG.stimme.tempo}|${ohnePausen}|${text}`).digest('hex');
  const fertigDatei = path.join(CACHE_DIR, key + '.wav'), datei = path.join(TON_DIR, `s${++tonNr % 20}.wav`);
  const args = ['-v', stimme, '-r', String(CFG.stimme.tempo)];
  // Immer erst eine Sprachdatei erzeugen (say hängt sonst manchmal an Mehrfach-Ausgabe/BlackHole), dann abspielen
  args.push('-o', datei, '--file-format=WAVE', '--data-format=LEI16@22050');
  schritt = 'erzeugen'; const t0say = Date.now();
  let fehler = '', ersatzGesprochen = false;
  const nachErzeugen = code => {
    if (aufSeite && code === 0) {
      schritt = 'seite';                      // Seite spielt ab; warten, bis die Ansage vorbei ist
      let ms = 2000;
      try {                                            // Dauer aus dem WAV-Kopf (Bytes pro Sekunde), nicht geschätzt
        const b = fs.readFileSync(datei), rate = b.readUInt32LE(28) || 44100;
        let o = 12, daten = b.length - 44;
        while (o + 8 <= b.length) { const id = b.toString('ascii', o, o + 4), gr = b.readUInt32LE(o + 4); if (id === 'data') { daten = Math.min(gr, b.length - o - 8); break; } o += 8 + gr + (gr & 1); }
        ms = Math.min(15000, daten / rate * 1000 + 300);
      } catch {}
      sende({ typ: 'stimme', id: tonSeite, url: '/ton/' + path.basename(datei) + '?' + Date.now() });
      if (++unbestaetigt >= 3) { unbestaetigt = 0; stimmeFehlerBis = Date.now() + 60000; console.log('🔈 Live-Seite bestätigt die Stimme nicht – spreche 1 Minute über die Mac-Lautsprecher.'); }
      setTimeout(fertig, ms);
      return;
    }
    if (code === 0 && !ausSpeicher && !ersatzGesprochen && !LEDA.aktiv()) {
      haenger = 0; const d = Date.now() - t0say;
      try { fs.copyFileSync(datei, fertigDatei); } catch {}
      if (d > 4000) console.log(`🐢 Sprache erzeugen dauerte ${(d / 1000).toFixed(1)} s`);
      // Zu langsam (Premium-Stimmen brauchen auf manchen Macs ~10 s): automatisch auf die schnellere Stimme wechseln
      langsam = d > (CFG.stimme.maxErzeugenSek ?? 4) * 1000 ? langsam + 1 : 0;
      if (langsam >= 2) { const e = CFG.stimme.macErsatz.shift(); if (e) { console.log(`   → „${stimme}“ ist auf diesem Mac zu langsam – wechsle auf „${e}“.`); stimme = e; } langsam = 0; }
    }
    if (!aufSeite && code === 0) {                     // Mac-Ton: Datei mit afplay abspielen (wie die Musik)
      schritt = 'abspielen';
      const ap = sayProzess = spawn('afplay', ['-v', String(CFG.ton.stimmeAufMac ?? 1), ausSpeicher ? fertigDatei : datei]);
      ap.on('error', e => { console.log('⚠️  afplay-Fehler:', e.message); fertig(); });
      ap.on('close', () => fertig());
      return;
    }
    if (code !== 0 && fehler) console.log('⚠️  say meldet:', fehler.trim().slice(0, 200));
    if (code !== 0 && /voice|stimme/i.test(fehler)) {
      const ersatz = CFG.stimme.macErsatz.shift();
      if (ersatz) { console.log(`Stimme „${stimme}“ nicht gefunden, nehme „${ersatz}“.`); stimme = ersatz; warte.unshift({ text, prio: 0, t: Date.now() }); }
    }
    fertig();
  };
  const ausSpeicher = !LEDA.aktiv() && fs.existsSync(fertigDatei);   // Cappy setzt Sätze aus eigenen Bausteinen zusammen
  if (ausSpeicher) { untertitel(fertigDatei); if (aufSeite) try { fs.copyFileSync(fertigDatei, datei); } catch {} return nachErzeugen(0); }
  // Nächsten Satz schon vorab erzeugen, damit er ohne Wartezeit kommt
  if (warte[0]) LEDA.vorab(warte[0].text, gefuehlVon(warte[0].text), namenIn(warte[0].text), warte[0].prio);
  if (LEDA.aktiv()) {                                      // Cappy über ElevenLabs – nur diese Stimme spricht
    schritt = 'gemini';
    const nr = ++ansageNr;
    return LEDA.satz(text, gefuehlVon(text), datei, namenIn(text), { prio }).then(ok => {
      if (nr !== ansageNr || !spricht) return;             // inzwischen abgebrochen (Sicherung hat übernommen)
      if (ok) { untertitel(datei); return nachErzeugen(0); }
      ersatzGesprochen = true;
      if (ersatz) { spricht = false; warte.unshift({ text: ersatz, prio, t: Date.now() }); return weiter(); }   // Event-Text nicht verfügbar: allgemeine Ansage, Details stehen auf der Tafel
      // Ersatzstimme nur, wenn in den Einstellungen gewünscht (Standard: keine – dann fällt der Satz weg)
      if (CFG.stimme.ersatz === 'kerstin' && PIPER.bereit) { if (Date.now() - (weiter.kerstinMeldung || 0) > 60000) { weiter.kerstinMeldung = Date.now(); console.log('ℹ️  Gemini und Chirp liefern gerade nichts – Kerstin springt ein (letzter Ersatz).'); } untertitel(); schritt = 'piper'; return PIPER.sprich(sprechText(text), datei, ok2 => nachErzeugen(ok2 ? 0 : 1)); }
      fertig();
    });
  }
  if (PIPER.bereit) {                                      // Piper: eigene Offline-Stimme, unabhängig vom macOS-Sprachdienst
    schritt = 'piper';
    return PIPER.sprich(text, datei, ok => { if (!ok) fehler = 'Piper konnte den Satz nicht erzeugen'; nachErzeugen(ok ? 0 : 1); });
  }
  const pr = sayProzess = spawn('say', [...args, fuerStimme(sprechText(text))], { stdio: ['ignore', 'pipe', 'pipe'] });
  pr.on('error', e => { console.log('⚠️  say-Fehler:', e.message); fertig(); });
  pr.stderr.on('data', d => fehler += d);
  pr.on('close', nachErzeugen);
}

// ---------- Piper: Kerstins Stimme offline im eigenen Prozess (werkzeug/stimme-…/…onnx) ----------
// Wird beim Start geladen. Hängt der Prozess, startet er neu. Fehlt das Modell, spricht wie bisher der Mac (say).
var PIPER = { bereit: false, name: '', w: null, auftraege: new Map(), nr: 0 };
// Mac-Stimme (say) nur, wenn es gar kein Piper-Modell gibt oder in den Einstellungen engine 'mac' steht
var piperDa = null, piperDaZeit = 0;
var piperErwartet = () => { if (CFG.stimme.engine === 'mac' || LEDA.aktiv()) return false; if (Date.now() - piperDaZeit > 10000) { piperDaZeit = Date.now(); try { piperDa = fs.readdirSync(path.join(DIR, 'werkzeug', CFG.stimme.piperModell || 'stimme-kerstin')).some(f => f.endsWith('.onnx')); } catch { piperDa = false; } } return piperDa; };
function piperStarten() {
  if (LEDA.aktiv() && CFG.stimme.ersatz !== 'kerstin') return;   // nur Cappy: Kerstin wird gar nicht geladen (spart Rechenleistung)
  const ordner = path.join(DIR, 'werkzeug', CFG.stimme.piperModell || 'stimme-kerstin');
  let modell = null; try { modell = fs.readdirSync(ordner).find(f => f.endsWith('.onnx')); } catch {}
  if (!modell || CFG.stimme.engine === 'mac') { if (!modell && ECHT) console.log('ℹ️  Kerstin-Stimme nicht gefunden – ersatzweise spricht die Mac-Stimme.'); return; }
  PIPER.name = modell.replace('.onnx', '');
  const w = PIPER.w = fork(path.join(DIR, 'tts-worker.mjs'), [path.join(ordner, modell), String(CFG.stimme.piperTempo ?? 1.08), String(CFG.stimme.piperLebhaft ?? 0)], { stdio: ['ignore', 'ignore', 'pipe', 'ipc'] });
  let fehlerText = ''; w.stderr.on('data', d => { fehlerText = (fehlerText + d).slice(-400); });
  w.on('message', m => {
    if (m.bereit) { PIPER.bereit = true; console.log(`🗣️  Kerstin spricht mit der Offline-Stimme „${PIPER.name}“ (Piper) – unabhängig vom macOS-Sprachdienst.`); return; }
    const cb = PIPER.auftraege.get(m.id); PIPER.auftraege.delete(m.id);
    if (!m.ok) console.log('⚠️  Piper:', m.fehler);
    cb?.(m.ok);
  });
  w.on('exit', code => {
    if (PIPER.w !== w) return;
    PIPER.bereit = false; PIPER.w = null;
    for (const cb of PIPER.auftraege.values()) cb(false); PIPER.auftraege.clear();
    console.log(`⚠️  Piper-Prozess beendet (${code ?? 'gestoppt'})${fehlerText ? ': ' + fehlerText.trim().split('\n').pop() : ''} – starte neu …`);
    setTimeout(piperStarten, 2000);
  });
}
PIPER.sprich = (text, datei, cb) => { const id = ++PIPER.nr; PIPER.auftraege.set(id, cb); PIPER.w.send({ id, text, datei, gefuehl: gefuehlVon(text) }); };
// Welches Gefühl passt zum Satz? (Jubel bei großen Momenten, freundlich bei Begrüßung/Dank, spannend bei Events)
function gefuehlVon(t) {
  if (/Wahnsinn|Wow|Unglaublich|sprachlos|Legende|Riesigen Dank|Feuerwerk|Glückwunsch|Platz eins|Aufgestiegen|großen Grundstück|gewinnt|Gewonnen|Geschafft|geschafft|Rekord|Likes!|Party/.test(t)) return 'jubel';
  if (/^(Hallo|Hi|Hey|Willkommen|Danke|Lieben Dank|Vielen Dank|Schön|Neuer Bewohner|Da ist ja)/.test(t) || /Danke|Willkommen|Hallo/.test(t)) return 'froh';
  if (/Achtung|Sekunden|Event|Abstimmung|Mini-Aufgabe|Schnell|Los, los|Wer |Was |Gleich|!$/.test(t)) return 'spannend';
  return 'normal';
}
PIPER.neustart = () => { const w = PIPER.w; PIPER.bereit = false; PIPER.w = null; for (const cb of PIPER.auftraege.values()) cb(false); PIPER.auftraege.clear(); try { w?.kill(); } catch {} setTimeout(piperStarten, 500); };
setTimeout(piperStarten, 200);
let langsam = 0;
// Beim Start alle festen Sätze leise im Hintergrund vorab erzeugen (niedrige Priorität), damit sie im LIVE sofort kommen
function vorwaermen() {
  if (!ECHT) return;
  if (LEDA.aktiv()) {                                       // fehlt ein fester Satz (sonst mitgeliefert), im Leerlauf erzeugen
    const offen = [...new Set(festeSaetzeAus(['countdown30', 'countdown10', 'eventNoch10', 'start', 'folgeAufruf', 'werbung']))];   // nur Sätze, die wirklich vorkommen
    let i = 0;
    const naechster = () => {
      if (!LEDA.aktiv() || i >= offen.length) return;
      if (warte.length) return setTimeout(naechster, 2000);
      if (!LEDA.kosten(offen[i], [], gefuehlVon(offen[i]))) { i++; return setTimeout(naechster, 50); }   // schon gespeichert
      if (LEDA.frei() < 4 || LEDA.restGesamt() < 40) return setTimeout(naechster, 15000);   // Kontingent gehört den echten Ansagen
      const t = offen[i++]; LEDA.satz(t, gefuehlVon(t), null, [], { prio: 3 }).finally(() => setTimeout(naechster, 8000));
    };
    return setTimeout(naechster, 8000);
  }
  if (PIPER.bereit || PIPER.w || piperErwartet()) return;  // Piper braucht kein Vorab-Erzeugen (und keine Mac-Stimme)
  const offen = [...festeSaetze(), ...Object.values(require_preis())].filter(Boolean);
  let i = 0, fertigN = 0;
  const naechster = () => {
    if (spricht || warte.length) return setTimeout(naechster, 1500);
    while (i < offen.length) {
      const text = offen[i++], key = crypto.createHash('md5').update(`${PIPER.bereit ? 'piper2:' + PIPER.name : stimme}|${CFG.stimme.tempo}|${ohnePausen}|${text}`).digest('hex'), ziel = path.join(CACHE_DIR, key + '.wav');
      if (fs.existsSync(ziel)) continue;
      const tmp = ziel + '.tmp.wav';
      const pr = spawn('nice', ['-n', '15', 'say', '-v', stimme, '-r', String(CFG.stimme.tempo), '-o', tmp, '--file-format=WAVE', '--data-format=LEI16@22050', fuerStimme(text)]);
      pr.on('error', () => setTimeout(naechster, 1000));
      pr.on('close', c => { if (c === 0) { try { fs.renameSync(tmp, ziel); fertigN++; } catch {} } setTimeout(naechster, 200); });
      return;
    }
    if (fertigN) console.log(`🗣️  ${fertigN} feste Sätze vorab erzeugt – kommen im LIVE sofort.`);
  };
  setTimeout(naechster, 5000);
}
const require_preis = () => EV.preise ? EV.preise() : {};
setTimeout(vorwaermen, 3000);
// Sprach-Speicher in werkzeug/stimme (bleibt zwischen den Streams erhalten, höchstens 2.000 Sätze)
const CACHE_DIR = path.join(DIR, 'werkzeug', 'stimme'); fs.mkdirSync(CACHE_DIR, { recursive: true });
var LEDA = elevenStimme({ dir: DIR, cacheDir: CACHE_DIR, cfg: CFG.stimme, test: TEST });   // LEDA = Cappys Stimme (ElevenLabs)
if (ECHT && LEDA.an()) console.log(`🎙️  Cappys Stimme: ElevenLabs – ${LEDA.info()}.`);
try { const f = fs.readdirSync(CACHE_DIR).filter(n => n.endsWith('.wav')).map(n => ({ n, t: fs.statSync(path.join(CACHE_DIR, n)).mtimeMs })).sort((a, b) => b.t - a.t); f.slice(2000).forEach(x => fs.unlinkSync(path.join(CACHE_DIR, x.n))); } catch {}

// ---------- Ton-Absicherung ----------
// Läuft auf keiner Live-Seite Ton (Browser blockiert ihn), spielen Stimme und Musik direkt über die Mac-Lautsprecher.
var sayProzess = null, lokalMusik = null, lokalNr = 0, tonSeite = null, stimmeFehlerBis = 0, unbestaetigt = 0;
const tonStatus = new Map();                               // Seiten-Nr. -> { an, zeit, vorschau, seit }
const seiteHatTon = () => { const st = tonStatus.get(tonSeite); return !!st && st.an && Date.now() - st.zeit < 15000; };
// Genau EINE Seite spielt Ton: bevorzugt eine, auf der Ton schon läuft, sonst die zuerst geöffnete (keine Vorschau)
// Spielt die gewählte Seite nach 8 s noch keinen Ton, kommt die nächste dran (LIVE Studio lädt die Seite manchmal doppelt).
let rolleSeit = 0; const tonFehl = new Map();             // Seiten-Nr. -> wann zuletzt ohne Ton
function waehleTonSeite() {
  if (CFG.stimme.wiedergabe === 'mac') { if (tonSeite !== null) { tonSeite = null; sende({ typ: 'tonRolle', id: null }); } return; }
  if (CFG.stimme.wiedergabe === 'browser') {               // nur der Ton-Tab (?ton) spielt Ton – nie die Seite in LIVE Studio
    const tabs = [...kunden.keys()].filter(id => tonStatus.get(id)?.tonseite);
    const neu = tabs.includes(tonSeite) ? tonSeite : (tabs.find(id => tonStatus.get(id)?.an) ?? tabs[0] ?? null);
    if (neu !== tonSeite) { tonSeite = neu; sende({ typ: 'tonRolle', id: tonSeite }); if (tonSeite != null) console.log(`🔊 Ton-Tab verbunden (#${tonSeite}).`); }
    return;
  }
  const offen = [...kunden.keys()].filter(id => !tonStatus.get(id)?.vorschau);
  const mitTon = offen.filter(id => tonStatus.get(id)?.an);
  let neu = tonSeite;
  if (!offen.includes(tonSeite)) neu = null;
  else if (!tonStatus.get(tonSeite)?.an && Date.now() - rolleSeit > 8000) {   // hängt – weiterreichen
    tonFehl.set(tonSeite, Date.now());
    const andere = offen.filter(id => id !== tonSeite).sort((a, b) => (tonFehl.get(a) || 0) - (tonFehl.get(b) || 0));
    if (andere.length) neu = mitTon[0] ?? andere[0];
  }
  if (neu == null) neu = mitTon[0] ?? [...offen].sort((a, b) => (tonFehl.get(a) || 0) - (tonFehl.get(b) || 0))[0] ?? null;
  if (neu !== tonSeite) { tonSeite = neu; rolleSeit = Date.now(); sende({ typ: 'tonRolle', id: tonSeite }); if (tonSeite != null) console.log(`🔊 Ton-Aufgabe → Live-Seite #${tonSeite}`); }
}
// Musik: jede MP3 im Ordner seite/musik (außer dem Meeresrauschen) – neue und alte Stücke
// Musik liegt in werkzeug/musik (wird von Updates nie überschrieben). Stücke aus seite/musik werden einmalig dorthin kopiert.
const MUSIK_ORDNER = path.join(DIR, 'werkzeug', 'musik');
try {
  fs.mkdirSync(MUSIK_ORDNER, { recursive: true });
  for (const f of fs.readdirSync(path.join(DIR, 'seite', 'musik'))) if (f.toLowerCase().endsWith('.mp3') && !fs.existsSync(path.join(MUSIK_ORDNER, f))) fs.copyFileSync(path.join(DIR, 'seite', 'musik', f), path.join(MUSIK_ORDNER, f));
} catch {}
const musikListe = () => {
  let l = []; try { l = fs.readdirSync(MUSIK_ORDNER).filter(f => f.toLowerCase().endsWith('.mp3') && !/^(atmo|meer)/.test(f)).sort(); } catch {}
  // die ruhige Strand-Musik hat Vorrang (kein Klingklang, keine hohen Töne), dann „cozy“, dann ältere Stücke
  for (const pre of [(CFG.ton.musikArt ?? 'xmas') + '_', 'strand_', 'cozy_']) { const t = l.filter(f => f.startsWith(pre)); if (t.length) return t; }
  return l;
};
const MUSIK_DATEIEN = musikListe().map(f => path.join(MUSIK_ORDNER, f));
if (!MUSIK_DATEIEN.length) console.log('⚠️  Keine Musik gefunden – bitte die MP3-Dateien in den Ordner „werkzeug/musik“ legen (im Programmordner).');
else console.log(`🎵 ${MUSIK_DATEIEN.length} ${MUSIK_DATEIEN.length === 1 ? "Musikstück" : "Musikstücke"} gefunden.`);
function musikLokal() {
  const macModus = CFG.stimme.wiedergabe === 'mac';
  const brauche = process.platform === 'darwin' && CFG.ton.musikAufMac !== false && (macModus || (!seiteHatTon() && Date.now() - START > 15000));
  if (brauche && !lokalMusik) {
    const f = MUSIK_DATEIEN[lokalNr++ % MUSIK_DATEIEN.length];
    lokalMusik = spawn('afplay', ['-v', String(CFG.ton.musikAufMacLautstaerke ?? .18), f]);
    lokalMusik.on('close', () => { lokalMusik = null; });
    if (!macModus) console.log('🎵 Kein Ton auf der Live-Seite – Musik und Stimme laufen über die Mac-Lautsprecher.');
  }
  if (!brauche && lokalMusik) { lokalMusik.kill(); lokalMusik = null; }
}
const START = Date.now();
// Ton-Ausgabe des Macs: überwachen und bei Bedarf selbst auf „Gerät mit mehreren Ausgängen“ stellen (siehe ton-ausgabe.mjs)
var tonAusgabe = '';
const TONWACHE = tonWaechter({ automatik: CFG.ton.ausgabeAutomatisch !== false });
const tonAusgabePruefen = async () => { if (process.platform !== 'darwin' || CFG.stimme.wiedergabe === 'seite') return; tonAusgabe = (await TONWACHE.pruefe()).name; };
setTimeout(tonAusgabePruefen, 1500); setInterval(tonAusgabePruefen, 20000);
// Alle 30 s eine kurze Statuszeile im Terminal – hilft bei der Fehlersuche während des LIVEs
var letzteAnsageZeit = 0;
setInterval(() => {
  const seiten = [...kunden.keys()].map(id => { const t = tonStatus.get(id) || {}; return `#${id}${t.vorschau ? '(Vorschau)' : ''}${id === tonSeite ? '★' : ''} Ton ${t.an ? 'an' : 'aus'}/${t.ac || '?'}`; });
  const weg = ECHT ? (CFG.stimme.wiedergabe !== 'mac' && seiteHatTon() && Date.now() > stimmeFehlerBis ? 'Seite (Stream)' : 'Mac-Lautsprecher') : 'aus (Test)';
  console.log(`ℹ️  ${new Date().toLocaleTimeString('de-DE')} · TikTok: ${tiktokStatus} (${tiktokEreignisse} Ereignisse${tiktokLetztes ? ', letztes vor ' + Math.round((Date.now() - tiktokLetztes) / 1000) + ' s' : ''}) · Seiten: ${seiten.join(', ') || 'keine!'} · Stimme: ${LEDA.aktiv() ? 'Cappy (' + LEDA.info() + ')' : 'Kerstin'} über ${weg}${tonAusgabe ? ` (Mac-Ausgabe: ${tonAusgabe})` : ''} · letzte Ansage vor ${letzteAnsageZeit ? Math.round((Date.now() - letzteAnsageZeit) / 1000) + ' s' : '–'}`);
}, 30000);
setInterval(musikLokal, 3000);
process.on('exit', () => lokalMusik?.kill());

// ---------- Dauer-Moderation: Kerstin redet immer, mit kurzen Pausen dazwischen ----------
const followDank = [], begruessen = [], begruesst = new Set();
let letzteBegruessung = 0, letzteNeuBegruessung = 0, letzterAufruf = 0, naechsterFolgeAufruf = Date.now() + 90000;
let letzterLive = 0, letzterRundgang = 0, modNr = 0, eventModNr = 0, countdownGesagt = '', eventZehnGesagt = '';
// Rangliste: beste Haus-Stufe zuerst, bei Gleichstand entscheiden die Muscheln aus Events
const rangFolge = (a, b) => b.stufe - a.stufe || b.muscheln - a.muscheln || (b.eventMuscheln || 0) - (a.eventMuscheln || 0);   // Stufe, dann die angezeigten Muscheln
const zufallAus = fs => fs[Math.floor(Math.random() * fs.length)]();
const grossKlein = t => t.charAt(0).toUpperCase() + t.slice(1);
const H = () => satz('hinweis');                              // die wichtigsten Hinweise kommen oft
const MODERATION = [
  H,
  () => satz('tipp'),
  () => { const s = EV.naechstesIn(); return s > 45 ? satz('teaser', { zeit: s >= 100 ? `${Math.round(s / 60)} Minuten` : 'gut einer Minute' }) : null; },
  () => rundgang(),
  () => satz('fakt'),
  () => { const z = zielJetzt(); return z ? satz('ziel', { rest: z.ziel - bewohner, projekt: z.name, bewohner, zielzahl: z.ziel }) : null; },
  H,
  () => satz('frage'),
  () => { const t = Object.values(S.spieler).filter(p => !p.gesperrt).sort(rangFolge); return t.length > 1 ? satz('rangliste', { erster: sprechName(t[0]), zweiter: sprechName(t[1]) }) : null; },
  () => rundgang(),
  () => S.kasse > 0 ? satz('kasse', { kasse: S.kasse.toLocaleString('de-DE') }) : null,
  () => S.projekt ? satz('projekt', { projekt: S.projekt.name, prozent: Math.floor(S.projekt.stand / S.projekt.ziel * 100) }) : null,
  () => baustelleZeigen(),
  () => { const h = new Date().getHours(); return h >= 17 || h < 7 ? satz('abend') : satz('stimmung', { aktive: aktiveAnzahl() }); },
  () => satz('stimmung', { aktive: aktiveAnzahl() }),
];
const aktiveAnzahl = () => Object.values(S.spieler).filter(p => Date.now() - (p.zuletzt || 0) < 600000).length;
function baustelleZeigen() {                                // Kamera fliegt zur Baustelle, Kerstin berichtet
  if (!S.projekt || hausWunsch.length || Date.now() - letzterRundgang < 60000) return null;
  letzterRundgang = Date.now(); sende({ typ: 'kameraBau', ms: 8000 });
  const def = CFG.abstimmung.projekte.find(x => x.id === S.projekt.id) || {};
  return satz('baustelleZeigen', { Projekt: grossKlein(def.der || S.projekt.name), ein: def.ein || S.projekt.name, prozent: Math.floor(S.projekt.stand / S.projekt.ziel * 100), rest: Math.max(0, Math.ceil(S.projekt.ziel - S.projekt.stand)).toLocaleString('de-DE') });
}
function rundgang() {                                      // Kamera fliegt zu einem Haus, Kerstin stellt es vor
  if (hausWunsch.length || Date.now() - letzterRundgang < 60000 || EV.naechstesIn() < 16) return null;
  const kand = Object.values(S.spieler).filter(p => !p.gesperrt && Date.now() - (p.zuletzt || 0) < 900000 && p.stufe > 0);
  if (!kand.length) return null;
  const p = kand[Math.floor(Math.random() * kand.length)], st = CFG.stufen[p.stufe].name;
  const an = p.anbauten.map(a => CFG.anbauten[a]?.name).filter(Boolean);
  letzterRundgang = Date.now(); sende({ typ: 'kamera', id: p.id, ms: 9000 });
  return satz('rundgang', { name: sprechName(p), stufeCap: grossKlein(artikel(st)), stufeDativ: dativ(st), anbauText: an.length ? ' mit ' + namenListe(an) : '' });
}
// Wer „Haus“ schreibt, sieht sein Haus: Die Kamera gleitet hin, sobald es passt – auch wenn Cappy gerade redet.
// Fragen („Wo ist mein Haus?“) zuerst, sonst das nächstgelegene aus der Warteschlange (kurze, ruhige Wege).
let hausPlatz = 0;
function hausTour() {
  if (!hausWunsch.length || ['schatzsuche', 'meeresbesuch', 'flaschenpost', 'moewenalarm', 'hausbesuch'].includes(EV.id())) return;
  const jetzt = Date.now(), frage = hausWunsch.find(id => hausFragen.has(id));
  if (jetzt - letztesHausZeigen < (frage ? 11000 : (CFG.hausZeigenSek ?? 16) * 1000)) return;
  const vorn = hausWunsch.slice(0, 5).filter(id => S.spieler[id]), weit = id => Math.abs((S.spieler[id].platz ?? 0) - hausPlatz);
  const hid = frage || vorn.sort((a, b) => weit(a) - weit(b))[0] || hausWunsch[0]; hausWunsch.splice(hausWunsch.indexOf(hid), 1); hausFragen.delete(hid);
  const p = S.spieler[hid]; if (!p || p.gesperrt) return;
  letztesHausZeigen = letzterRundgang = hausGezeigt[p.id] = jetzt; hausPlatz = p.platz ?? 0;
  sende({ typ: 'kamera', id: p.id, ms: 5500, haus: true });   // Das Schild „hier ist dein Haus!“ kommt bei der Ankunft
  if (!frage && (spricht || warte.length || jemandWartet() || (EV.laeuft() ? EV.restSek() < 14 : EV.naechstesIn() < 12))) return;   // Ansage nur, wenn Cappy gerade Luft hat
  const st = CFG.stufen[p.stufe].name, an = p.anbauten.map(a => CFG.anbauten[a]?.name).filter(Boolean);
  setTimeout(() => sag(satz('hausZeigen', { name: sprechName(p), stufeCap: grossKlein(artikel(st)), anbauText: an.length ? ' mit ' + namenListe(an) : '' }), 1), 3000);
}
setInterval(hausTour, 1000);
let naechsteMelone = Date.now() + (240 + Math.random() * 120) * 1000, naechstesNiesen = Date.now() + (600 + Math.random() * 500) * 1000, gesundheitBis = 0;
function moderiere() {
  const dringend = followDank.length || likeDank.length;     // Dank kommt sofort, Moderation erst nach der Pause
  if (spricht || warte.length || Date.now() - stilleSeit < (dringend ? .8 : (CFG.stimme.pauseSek ?? 1)) * 1000) return;
  // 1. Follower, Melone, muscheltal.de, Folgen-Aufruf: siehe einschieben()
  weiter(); if (spricht) return;
  // 1a. Viele Likes von einer Person: bedanken
  likeDank.length = 0; if (false) { const p = null; if (Date.now() - letzterLikeDank >= 60000) { letzterLikeDank = Date.now(); return sag(satz('likeDank', { name: sprechName(p) }), 1); } }
  // 1b. Wer „haus“ geschrieben hat: siehe hausTour()
  // 1c. Neue Zuschauer ohne Zelt schnell begrüßen – auch während Events (dann seltener), mehrere zusammen
  for (let i = begruessen.length - 1; i >= 0; i--) if (!begruessen[i].zurueck && S.spieler[begruessen[i].id]) begruessen.splice(i, 1);   // hat inzwischen ein Zelt
  // Neue Zuschauer: siehe einschieben()
  // 2. Laufendes Event: abwechselnd Spielstand, Anfeuern und ab und zu ein normaler Satz
  if (EV.laeuft()) {
    // nur Spielstand mit den Namen der Mitspieler (Interaktion), kein Füll-Gerede – spart Stimm-Guthaben
    if (Date.now() - letzterLive > 12000) { const t = EV.liveSatz(sparsam); if (t) { letzterLive = Date.now(); return sag(t, 4); } }
    plaudern(true);          // dazwischen anfeuern – kurz vor Schluss Platz für „Noch zehn Sekunden“
    return;
  }
  // 3. Begrüßungen: siehe einschieben()
  if (EV.laeuft()) return;
  // 3a. Cappys Macken – nur in Sprechpausen, nie im Event oder kurz davor: Melone alle 5–7 Minuten, Niesen selten
  if (CFG.shelly !== false && EV.naechstesIn() > 14) {
    if (Date.now() > naechstesNiesen) { naechstesNiesen = Date.now() + (900 + Math.random() * 300) * 1000; gesundheitBis = Date.now() + 45000; sende({ typ: 'niesen' }); return sag('Hatschi!', 1); }
  }
  // 4. Ohne Anlass nur: Aufruf zum Liken, Folgen, Teilen (feste Sätze → einmal erzeugt, danach kostenlos aus dem Speicher)
  // Keine wiederkehrenden Aufrufe zum Liken/Folgen/Teilen (TikTok-Regeln: keine repetitiven Aufforderungen)
  // Kamera bleibt lebendig: fliegt ab und zu zu einem Haus oder zur Baustelle – ohne Ansage
  if (Math.random() < .5) { const t = rundgang(); if (t && !EV.laeuft() && kosten(t) <= 1 && sparsam(t)) return sag(t, 4); } else baustelleZeigen();
  plaudern(false);                                      // nie still: Cappy erzählt etwas
}
// ---------- Nie still – und trotzdem sparsam ----------
// Jeder Satz wird genau einmal erzeugt (die festen liegen fertig bei) und bleibt gespeichert. Pro Tag kommen höchstens plauschNeuProTag neue Plauder-Sätze dazu,
// danach (oder wenn das Tageskontingent knapp wird) spricht Cappy nur noch gespeicherte.
var naechsterBesitzer = Date.now() + 720000, naechsteWerbung = Date.now() + 150000, naechsterErfolg = Date.now() + 300000;
const kosten = t => ECHT && LEDA.aktiv() ? LEDA.kosten(ohneLike(t), namenIn(t), gefuehlVon(ohneLike(t))) : 0;
const nameBekannt = t => !namenIn(t).some(n => kosten(n));   // Name schon gespeichert? (Kleinigkeiten sprechen wir nur dann aus, das Banner kommt immer)
const sparsam = t => { const k = kosten(t); return !k || (!/\d/.test(t) && k <= 1 && LEDA.restGesamt() > 60); };   // Zahlen ändern sich ständig: nur, wenn schon gespeichert
const FUELL_PAUSE = 15 * 60000;                            // so lange kommt derselbe Füllsatz garantiert nicht wieder
function fuellsatz(event) {
  const r = EV.restSek(), s = EV.laeuft() ? (r > 12 ? r - 11 : r < 9 ? r : 0) : [30, 10].map(x => EV.naechstesIn() - x - 1).filter(x => x > 0).sort((a, b) => a - b)[0] ?? EV.naechstesIn() - 1;   // Sekunden bis zur nächsten festen Ansage
  const frei = (g, pause = 10 * 60000) => festeSaetzeAus(g).filter(t => dauerMs(t) < s * 1000 && Date.now() - zuletztGesagt(t) > pause && !kosten(t) && (hausFrei() || !HAUS_RUF.test(t)));
  if (spassFrei()) { if (Math.random() < (CFG.sarkasmus ?? .65)) { const s = rotiere(frei(event ? ['sarkasmusEvent'] : ['sarkasmus'], 30 * 60000)); if (s) return s; } const t = rotiere(frei(event ? ['plauschEvent'] : ['plausch', 'laber'], FUELL_PAUSE)); if (t) return t; }
  const arten = event ? [['event', 'plauschEventInfo']] : Object.entries(INFO_ARTEN).sort((a, b) => (artZeit[a[0]] || 0) - (artZeit[b[0]] || 0));   // am längsten nicht dran gewesen zuerst
  for (const [art, g] of arten) if (art !== letzteFuellArt) { const t = rotiere(event ? frei([g], 30 * 60000) : frei([g])); if (t) return t; }   // im Event: derselbe Satz frühestens nach 30 Minuten wieder
  return letzteFuellArt === 'kurz' ? '' : rotiere(frei(['plauschKurz']));
}
function plaudern(event) { if (!jemandWartet()) sag(fuellsatz(event), 4); }   // nur wenn wirklich nichts los ist
// Rangliste beobachten: jede Änderung in den Top 5 ansagen (Neueinsteiger und Überholer; höchstens alle 12 s, wichtigste zuerst)
let topVorher = null, topAnsage = 0;
const PLATZ_WORT = ['eins', 'zwei', 'drei', 'vier', 'fünf'];
setInterval(() => {
  const top = Object.values(S.spieler).filter(p => !p.gesperrt).sort(rangFolge).slice(0, 5).map(p => p.id);
  if (!topVorher) { topVorher = top; return; }
  if (Date.now() - topAnsage < (CFG.rangAnsageSek ?? 12) * 1000) return;
  for (let i = 0; i < top.length; i++) {
    if (top[i] === topVorher[i]) continue;
    const p = S.spieler[top[i]], vorher = topVorher.indexOf(top[i]);
    if (vorher >= 0 && vorher <= i) continue;               // nur wer aufgestiegen oder neu dabei ist
    const ueberholt = vorher > i ? S.spieler[topVorher[i]] : null;
    topAnsage = Date.now();
    sende({ typ: 'rangliste', id: p.id, platz: i + 1, neu: vorher < 0 });
    if (i === 0) sag(satz('topEins', { name: sprechName(p) }), 1);
    else if (ueberholt) sag(satz('topUeberholt', { name: sprechName(p), zweite: sprechName(ueberholt), platz: PLATZ_WORT[i] }), 1);
    else sag(satz('topNeu', { name: sprechName(p), platz: PLATZ_WORT[i] }), 1);
    break;
  }
  topVorher = top;
}, 3000);

// Alle 3 Minuten: Aufruf zum Folgen (mit Banner)
// (kein Folge-Aufruf mehr – TikTok-Regeln)
setInterval(() => {
  // Countdown-Ansagen (verraten nie, welches Event kommt)
  const s = EV.naechstesIn(), runde = String(Math.floor(Date.now() / 120000));
  if (s <= 31 && s >= 29 && countdownGesagt !== runde + 30) { countdownGesagt = runde + 30; sag(satz('countdown30'), 1); }
  if (s <= 11 && s >= 9 && countdownGesagt !== runde + 10) { countdownGesagt = runde + 10; sag(satz('countdown10'), 1); }
  const r = EV.restSek();
  if (r != null && r <= 11 && r >= 9 && eventZehnGesagt !== runde) { eventZehnGesagt = runde; sag(satz('eventNoch10'), 1); }
  moderiere();
}, 400);
function beitritt(u) {                                     // jemand kommt neu in den Stream
  const id = String(u.uniqueId || '').toLowerCase();
  if (!id || begruesst.has(id) || gesperrt(id) || anstoessig(u.uniqueId) || anstoessig(u.nickname)) return;
  begruesst.add(id);
  const p = S.spieler[id];
  if (p && !p.gesperrt) {                                  // kennt die Insel schon: „Willkommen zurück“
    p.besuche = (p.besuche || 1) + 1; geaendert = true;
    begruessen.push({ name: sprechName(p), klar: !!klarname(p.name), zurueck: true, besuche: p.besuche, stufe: CFG.stufen[p.stufe].name });
  } else begruessen.push({ id, anzeige: '@' + u.uniqueId, name: sprechName({ name: '@' + u.uniqueId }), klar: !!klarname(u.uniqueId), zurueck: false });
  LEDA.vorab(begruessen.at(-1).name, '', [begruessen.at(-1).name], 3);   // Name gleich vorbereiten, damit die Begrüßung ohne Pause kommt
  begruessen.at(-1).t = Date.now(); if (begruessen.length > 60) begruessen.splice(0, begruessen.length - 60);   // auch bei einem Ansturm kommen möglichst alle dran
}

// ---------- Seite + Live-Daten (Server-Sent Events) ----------
// ---------- Live-Daten an die Seite: einfache Abfragen (/poll), funktionieren auch durch den Cloudflare-Tunnel ----------
// Jede Seite fragt ca. 3× pro Sekunde nach. Ereignisse liegen nummeriert in einer Liste; die große Bewohnerliste
// wird nur mitgeschickt, wenn sie sich geändert hat, und die Antwort wird gepackt (gzip).
const kunden = new Map(); let letzteSeitenAnsage = 0, seitenNr = 0;      // Seiten-Nr. -> zuletzt gesehen
const LOG = [], listeZeit = new Map(); let seq = 0, letzterZustand = null, spielerJSON = '[]', spielerVer = 0;
const wartende = new Set();                                  // offene Abfragen der Live-Seiten (Long-Poll)
function sende(ev) {
  LOG.push({ n: ++seq, ev }); if (LOG.length > 400) LOG.splice(0, LOG.length - 400);
  if (wartende.size) setImmediate(() => { for (const f of wartende) f(); wartende.clear(); });
}
let zLetzt = 0, zOffen = false;
function zustand() {
  if (Date.now() - zLetzt < 250) { if (!zOffen) { zOffen = true; setTimeout(() => { zOffen = false; zustand(); }, 260); } return; }
  zLetzt = Date.now();
  const o = oeffentlich(), sj = JSON.stringify(o.spieler); delete o.spieler;
  if (sj !== spielerJSON) { spielerJSON = sj; spielerVer++; }
  letzterZustand = { typ: 'zustand', s: o }; sende(letzterZustand);
}
setInterval(() => {                                         // Seiten, die nicht mehr fragen, gelten als geschlossen
  let weg = false; for (const [id, z] of kunden) if (Date.now() - z > 8000) { kunden.delete(id); tonStatus.delete(id); weg = true; }
  if (weg) waehleTonSeite();
}, 3000);
function oeffentlich() {
  return {
    ...EV.oeffentlich(),
    spieler: S.reihenfolge.map(id => S.spieler[id]).filter(p => p && !p.gesperrt).map(p => ({ id: p.id, name: p.name, muscheln: p.muscheln, stufe: p.stufe, anbauten: p.anbauten, farbe: p.farbe, platz: p.platz, eventMuscheln: p.eventMuscheln })),
    inseln: S.inseln, dorf: DORF,
    projekt: S.projekt, fertig: S.fertig, kasse: S.kasse,
    villen: S.villen, aufgabe: aufgabe && { text: aufgabe.text, rest: Math.max(0, Math.round((aufgabe.bis - Date.now()) / 1000)), stand: aufgabe.art === 'wort' ? aufgabe.gewinner.length : aufgabe.stand, ziel: aufgabe.art === 'wort' ? 5 : aufgabe.ziel, art: aufgabe.art }, musik: MUSIK_DATEIEN.map(f => path.basename(f)),
    jobs: Object.fromEntries(Object.entries(S.jobs).map(([nr, j]) => [nr, S.spieler[j.id]?.name || ''])),
    bewohner, ziel: zielJetzt(), strassen: CFG.strassen,
    staedte: TURM_AN ? Object.values(S.staedte || {}).sort((a, b) => b.stock - a.stock).slice(0, 60) : [], turmAn: TURM_AN, shelly: CFG.shelly !== false, look: CFG.look || 'neu', tiktokName: CFG.tiktokName, test: TEST, ton: CFG.ton, ort: CFG.ort, bildrate: CFG.bildrate || 30,
  };
}

const TYPEN = { '.mp3': 'audio/mpeg', '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.json': 'application/json; charset=utf-8' };
// Kommt eine Anfrage über den Internet-Link (Tunnel), schicken wir nur diese winzige Seite. Sie holt die Insel direkt von diesem Mac
// (127.0.0.1) – so laden die rund 400 Bilder sofort und nicht über die gedrosselte Leitung des Tunnel-Anbieters.
// Reihenfolge: 1. eingebettet  2. direkt hinspringen  3. notfalls doch alles über den Tunnel (?tunnel=1)
const vomTunnel = req => !!(req.headers['cf-ray'] || req.headers['x-forwarded-for'] || req.headers['x-forwarded-proto'] || /\.(lhr\.\w+|trycloudflare\.com)(:\d+)?$/.test(req.headers.host || ''));
const TUER = () => `<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Muschel-Tal LIVE</title><style>html,body{margin:0;height:100%;background:#1f8f86;overflow:hidden}p{position:fixed;inset:45% 0 auto;margin:0;text-align:center;font:700 5vw system-ui;color:#fff}iframe{position:fixed;inset:0;width:100%;height:100%;border:0}</style></head><body><p>🐚 Die Insel lädt …</p><script>
var Z='http://127.0.0.1:${CFG.port}/',da=false,f=document.createElement('iframe');
addEventListener('message',function(e){if(e.data==='muscheltal-da')da=true});
f.allow='autoplay; local-network-access; local-network; loopback-network';f.src=Z;document.body.appendChild(f);
setTimeout(function(){if(da)return;f.remove();
if(/Macintosh/.test(navigator.userAgent))location.replace(Z);
setTimeout(function(){location.replace('/?tunnel=1')},/Macintosh/.test(navigator.userAgent)?6000:0)},3500);
</script></body></html>`;
const server = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname === '/' && !url.searchParams.has('tunnel') && vomTunnel(req)) { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' }); return res.end(TUER()); }
  if (url.pathname === '/wachsen') {                         // Seite meldet: Insel ist gewachsen (nur Zahl, kein freier Text)
    const n = Math.min(5000, Math.max(0, parseInt(url.searchParams.get('n'), 10) || 0));
    if (n && Date.now() - letzteSeitenAnsage > 15000) { letzteSeitenAnsage = Date.now(); sag('Die Insel wächst! … Es gibt neue Grundstücke.', 0); }
    res.writeHead(204); return res.end();
  }
  // Test-Zugänge nur direkt am Mac – nie über den öffentlichen Link (Cloudflare setzt cf-ray / cf-connecting-ip)
  if (TEST && url.pathname === '/test' && /^(localhost|127\.0\.0\.1)(:\d+)?$/.test(req.headers.host || '') && !req.headers['cf-ray'] && !req.headers['cf-connecting-ip'] && !req.headers['x-forwarded-for']) {                 // nur Test-Modus: Event / Geschenk-Show auslösen
    const id = url.searchParams.get('event'), art = url.searchParams.get('geschenk');
    if (url.searchParams.has('stadt')) { const n = +url.searchParams.get('stadt'), ids = CFG.abstimmung.projekte.map(x => x.id); S.fertig = Array.from({ length: n }, (_, i) => ids[i % ids.length]); const pr = CFG.abstimmung.projekte[n % ids.length]; S.projekt = pr ? { id: pr.id, name: pr.name, ziel: pr.ziel, stand: Math.round(pr.ziel * .45) } : null; zustand(); }
    if (url.searchParams.has('fertigbauen') && S.projekt) { S.projekt.stand = S.projekt.ziel - 1; S.kasse += 10; inKasse(5); }
    if (id) EV.starte(id);
    const nutzer = url.searchParams.get('user');               // gezielt als Test-Zuschauer handeln
    if (nutzer) {
      const u = { uniqueId: nutzer }, q = url.searchParams;
      if (q.has('kommentar')) kommentar(u, q.get('kommentar'));
      if (q.has('like')) like(u, +q.get('like'));
      if (q.has('follow')) follow(u);
      if (q.has('teilen')) teilen(u);
      if (q.has('gift')) geschenk(u, q.get('gift'), +q.get('coins') || 1, +q.get('anzahl') || 1);
      if (q.has('beitritt')) beitritt(u);
    }
    if (url.searchParams.has('ende')) EV.beendeJetzt();
    if (url.searchParams.has('zustand')) { res.writeHead(200, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ ...oeffentlich(), bewohner, hausWunsch, begruessen, followDank: followDank.map(p => p.id) })); }
    if (art) { const p = Object.values(S.spieler)[3]; geschenk({ uniqueId: p.name.slice(1) }, url.searchParams.get('name') || 'Rose', +url.searchParams.get('coins') || 1, 1); }
    res.writeHead(204); return res.end();
  }
  if (url.pathname === '/tonstatus') {                       // Live-Seite meldet, ob ihr Ton läuft
    const id = +url.searchParams.get('id'), alt = tonStatus.get(id) || {};
    if (url.searchParams.has('an')) tonStatus.set(id, { ...alt, an: url.searchParams.get('an') === '1', ac: url.searchParams.get('ac'), vorschau: url.searchParams.get('vorschau') === '1', zeit: Date.now() });
    if (url.searchParams.get('stimme') === '1' && alt.stimmeOk !== true) { tonStatus.set(id, { ...tonStatus.get(id), stimmeOk: true }); console.log(`🔊 Kerstin spricht über die Live-Seite #${id} (Stream-Ton).`); }
    if (url.searchParams.get('stimme') === '0') console.log(`   Grund (Seite #${id}): ${url.searchParams.get('grund') || '?'}`);
    if (url.searchParams.get('stimme') === '0') { stimmeFehlerBis = Date.now() + 60000; console.log('🔈 Stimme auf der Seite blockiert – spreche über die Mac-Lautsprecher.'); }
    if (url.searchParams.get('stimme') === '1') { stimmeFehlerBis = 0; unbestaetigt = 0; }
    waehleTonSeite();
    res.writeHead(204); return res.end();
  }
  if (url.pathname === '/poll') {
    // Nichts Neues? Kurz offen halten und sofort antworten, wenn etwas passiert (max. 8 s)
    const nAlt = +url.searchParams.get('n') || 0;
    if (url.searchParams.get('w') === '1' && nAlt && nAlt >= seq && !req._gewartet) {
      req._gewartet = true; const id0 = +url.searchParams.get('id') || 0; if (id0) kunden.set(id0, Date.now());
      let fertigF; const t = setTimeout(() => { wartende.delete(fertigF); fertigF(); }, 8000);
      fertigF = () => { clearTimeout(t); server.emit('request', req, res); };
      wartende.add(fertigF); req.on('close', () => { clearTimeout(t); wartende.delete(fertigF); });
      return;
    }
    let id = +url.searchParams.get('id') || 0;
    const neu = !id || !kunden.has(id);
    if (neu && !id) id = ++seitenNr;
    kunden.set(id, Date.now());
    if (url.searchParams.has('an')) { const alt = tonStatus.get(id) || {}; tonStatus.set(id, { ...alt, an: url.searchParams.get('an') === '1', ac: url.searchParams.get('ac'), vorschau: url.searchParams.get('vorschau') === '1', tonseite: url.searchParams.get('tonseite') === '1', zeit: Date.now() }); }
    waehleTonSeite();
    const n = +url.searchParams.get('n') || 0, sv = +url.searchParams.get('sv');
    if (!letzterZustand) zustand();
    // Erste Abfrage oder zu weit zurück: nur den aktuellen Zustand (keine alten Shows/Banner nachspielen)
    let ev = (!n || (LOG[0] && n < LOG[0].n - 1)) ? [letzterZustand] : LOG.filter(x => x.n > n).map(x => x.ev);
    const z = ev.filter(e => e.typ === 'zustand').pop(); ev = ev.filter(e => e.typ !== 'zustand'); if (z) ev.push(z);   // nur der neueste Zustand
    const mitListe = sv !== spielerVer && (Date.now() - (listeZeit.get(id) || 0) > 900);      // Bewohnerliste höchstens 1×/s
    if (mitListe) listeZeit.set(id, Date.now());
    const antwort = { id, n: seq, ev, tonSeite, sv: mitListe ? spielerVer : sv, spieler: mitListe ? JSON.parse(spielerJSON) : undefined };
    let body = Buffer.from(JSON.stringify(antwort)); const kopf = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' };
    if (/gzip/.test(req.headers['accept-encoding'] || '') && body.length > 1024) { body = zlib.gzipSync(body); kopf['Content-Encoding'] = 'gzip'; }
    res.writeHead(200, kopf); return res.end(body);
  }
  if (url.pathname === '/bild') {                            // Profilbilder neuer Follower (nur von TikTok-Servern, kurz zwischengespeichert)
    const q = url.searchParams.get('u') || ''; let h = ''; try { h = new URL(q).hostname; } catch {}
    if (!/(^|\.)(tiktokcdn(-[a-z]+)?\.com|ibyteimg\.com|byteimg\.com|muscdn\.com|tiktok\.com)$/.test(h)) { res.writeHead(404); return res.end(); }
    const fertig = b => { if (!b) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': b.typ, 'Cache-Control': 'max-age=3600' }); res.end(b.daten); };
    if (BILDER.has(q)) return fertig(BILDER.get(q));
    fetch(q, { signal: AbortSignal.timeout(5000) }).then(async r => { if (!r.ok) throw 0; const b = { typ: r.headers.get('content-type') || 'image/jpeg', daten: Buffer.from(await r.arrayBuffer()) };
      BILDER.set(q, b); if (BILDER.size > 100) BILDER.delete(BILDER.keys().next().value); fertig(b); }).catch(() => fertig(null));
    return;
  }
  if (url.pathname === '/lautstaerke') {                     // Regler im Ton-Tab – nur direkt am Mac, nie über den öffentlichen Link
    if (vomTunnel(req) || !/^(localhost|127\.0\.0\.1)(:\d+)?$/.test(req.headers.host || '')) { res.writeHead(403); return res.end(); }
    const w = url.searchParams.get('wert'), ok = w != null && req.method === 'POST' && (/^(stumm|an)$/.test(w) || (/^\d{1,3}$/.test(w) && +w <= 100));
    const senden = r => { res.writeHead(200, { 'content-type': 'application/json', 'cache-control': 'no-store' }); res.end(JSON.stringify(r || { laut: null, stumm: false })); };
    if (process.platform !== 'darwin') return senden(null); TONWACHE.laut(ok ? w : null).then(senden, () => senden(null)); return;
  }
  if (url.pathname === '/tonausgabe') { res.writeHead(200, { 'content-type': 'application/json', 'cache-control': 'no-store' }); return res.end(JSON.stringify(TONWACHE.stand())); }
  if (url.pathname.startsWith('/ton/')) {
    const f = path.join(TON_DIR, path.basename(url.pathname));
    return fs.readFile(f, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': 'audio/wav' }); res.end(d); });
  }
  if (url.pathname.startsWith('/musik/')) { const m = path.join(MUSIK_ORDNER, path.basename(decodeURIComponent(url.pathname))); if (fs.existsSync(m)) return fs.readFile(m, (e, d) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'Content-Type': 'audio/mpeg' }); res.end(d); }); }
  if (url.pathname === '/leistung') {                        // Seite meldet, wenn sie den Mac entlastet
    const f = Math.min(60, +url.searchParams.get('fps') || 0), h = Math.min(1080, +url.searchParams.get('hoehe') || 0); if (f && h) console.log(`⚙️  Bild angepasst, damit es flüssig bleibt: ${f} Bilder pro Sekunde, ${h}er-Auflösung`);
    res.writeHead(204); return res.end();
  }
  if (url.pathname === '/bilder/masse.js' && CFG.look === 'alt') { res.writeHead(200, { 'Content-Type': 'text/javascript' }); return res.end(''); }   // Notansicht: alte Zeichnungen
  let datei = path.join(DIR, 'seite', path.normalize(url.pathname === '/' ? '/index.html' : url.pathname).replace(/^(\.\.[/\\])+/, ''));
  if (!datei.startsWith(path.join(DIR, 'seite'))) { res.writeHead(403); return res.end(); }
  if (/^(winter|silvester)$/.test(CFG.jahreszeit) && url.pathname.startsWith('/bilder/')) for (const o of CFG.jahreszeit === 'silvester' ? ['bilder-silvester', 'bilder-winter'] : ['bilder-winter']) { const w = datei.replace(path.join(DIR, 'seite', 'bilder'), path.join(DIR, 'seite', o)); if (fs.existsSync(w)) { datei = w; break; } }   // verschneite Fassung, sonst das normale Bild
  fs.readFile(datei, (e, d) => {
    if (e) { res.writeHead(404); return res.end('nicht gefunden'); }
    res.writeHead(200, { 'Content-Type': TYPEN[path.extname(datei)] || 'application/octet-stream' }); res.end(d);
  });
}).on('error', e => {
  if (e.code === 'EADDRINUSE') {                            // Programm läuft schon in einem anderen Fenster
    console.log(`\n⚠️  Muschel-Tal LIVE läuft schon (in einem anderen Terminalfenster). Dieses Fenster kannst du schließen.\n`);
    process.exit(2);
  }
  throw e;
}).listen(CFG.port, () => {
  console.log(`\n🐚 Muschel-Tal LIVE läuft:  http://localhost:${CFG.port}   (Version ${VERSION})`);
  console.log('   (Das ist nur der Ton-Tab hier auf dem Mac. Der Link für LIVE Studio kommt gleich in einem kleinen Fenster.)\n');
});

// ---------- TikTok-Verbindung ----------
var geschenkGesehen = new Map();
var tiktokStatus = TEST ? 'Test-Modus' : 'noch nicht verbunden', tiktokEreignisse = 0, tiktokLetztes = 0, likeLogZeit = 0;
function tt(art, text) {                                     // jedes echte TikTok-Ereignis kurz im Terminal zeigen
  tiktokEreignisse++; tiktokLetztes = Date.now();
  if (art === '❤️' && Date.now() - likeLogZeit < 5000) return; if (art === '❤️') likeLogZeit = Date.now();
  console.log(`${art} ${text}`);
}
async function verbinde() {
  const { TikTokLiveConnection, WebcastEvent } = await import('tiktok-live-connector');
  // Keine Geschenkliste abfragen: die braucht bei Eulerstream einen Bezahl-Plan. Name + Coins kommen mit jedem Geschenk.
  const opt = { enableExtendedGiftInfo: false, processInitialData: false };
  if (CFG.eulerApiKey) opt.signApiKey = CFG.eulerApiKey;   // optional: eigener Schlüssel von eulerstream.com (stabiler)
  const c = new TikTokLiveConnection(CFG.tiktokName, opt);
  // Neue TikTok-Schnittstelle: Benutzername steht in displayId (früher uniqueId), Kommentar in content, Likes in count
  const U = u => { const r = u && { ...u, uniqueId: u.uniqueId || u.displayId || u.username || '', nickname: u.nickname || '' }; if (r?.uniqueId) liveDabei(r.uniqueId); return r; };
  const nm = d => '@' + (U(d.user)?.uniqueId || '?');
  const txt = d => d.content ?? d.comment ?? '';
  c.on(WebcastEvent.CHAT, d => { const u = U(d.user); if (!u?.uniqueId) return; tt('💬', `${nm(d)}: ${txt(d)}`); kommentar(u, txt(d)); });
  // TikTok schickt nicht jedes Like einzeln, aber immer die Gesamtzahl (total). Was fehlt, kommt trotzdem in die Kasse.
  let likeTotal = 0; const aktiveLiker = new Map();
  c.on(WebcastEvent.LIKE, d => {
    const u = U(d.user), n = +(d.count ?? d.likeCount) || 1, total = +(d.total ?? d.totalLikeCount) || 0;
    if (u?.uniqueId) { tt('❤️', `${nm(d)} +${n} Likes`); like(u, n); const id = String(u.uniqueId).toLowerCase(), alt = aktiveLiker.get(id); aktiveLiker.set(id, { n: (alt && Date.now() - alt.t < 30000 ? alt.n : 0) + n, t: Date.now() }); } else { S.likesGesamt += n; inKasse(n * CFG.kasse.proLike); }
    if (total) {
      const fehlt = likeTotal ? total - likeTotal - n : 0;   // TikTok meldet nicht jedes Like einzeln – die fehlenden zählen trotzdem
      if (fehlt > 0 && fehlt < 100000) { S.likesGesamt += fehlt; inKasse(fehlt * (CFG.kasse.proLike ?? 1)); geaendert = true; zustand(); }
      likeTotal = Math.max(likeTotal, total);
    }
  });
  c.on(WebcastEvent.FOLLOW, d => { const u = U(d.user); if (!u?.uniqueId) return; tt('➕', `${nm(d)} folgt`); follow(u); });
  c.on(WebcastEvent.SHARE, d => { const u = U(d.user); if (!u?.uniqueId) return; tt('🔁', `${nm(d)} teilt`); teilen(u); });
  c.on(WebcastEvent.MEMBER, d => { const u = U(d.user); if (!u?.uniqueId) return; tt('👋', `${nm(d)} ist da`); beitritt(u); });
  c.on(WebcastEvent.GIFT, d => {
    d.user = U(d.user);
    // Neue Schnittstelle: Geschenk steht in d.gift (name, diamondCount, type), früher in d.giftDetails (giftName, giftType)
    const g = d.gift || d.giftDetails || {}, ex = d.extendedGiftInfo || {};
    const serie = g.type === 1 || g.giftType === 1 || g.combo;
    if (serie && !d.repeatEnd) return;                     // Serie (z. B. 5 Rosen) läuft noch – nur einmal am Ende danken
    const schluessel = `${nm(d)}|${d.giftId || g.id}|${d.groupId || ''}|${d.repeatCount || 1}`;
    if (geschenkGesehen.has(schluessel)) return;            // dieselbe Meldung kommt manchmal doppelt
    geschenkGesehen.set(schluessel, Date.now()); for (const [k, t] of geschenkGesehen) if (Date.now() - t > 30000) geschenkGesehen.delete(k);
    const name = g.name || g.giftName || ex.name || '', coins = g.diamondCount || ex.diamond_count || 1, anzahl = d.repeatCount || d.comboCount || 1;
    tt('🎁', `${nm(d)}: ${name || 'Geschenk'} ×${anzahl} (${coins * anzahl} Coins)`);
    geschenk(d.user || {}, name, coins, anzahl);
  });
  c.on(WebcastEvent.STREAM_END, () => { console.log('Stream beendet.'); if (S.stream) { S.stream.ende = Date.now(); geaendert = true; } rangMelden(true); if (c.seit && Date.now() - c.seit > 60000) S.jobs = {}; tiktokStatus = 'LIVE beendet'; zustand(); speichern(); });   // Jobs enden mit dem Stream – nicht, wenn TikTok beim Verbinden nur das Ende des ALTEN LIVEs meldet (sonst Dauer-Verlosung)
  c.on('disconnected', () => { if (c.absichtlich) return; tiktokStatus = 'getrennt'; console.log('⚠️  Verbindung zu TikTok weg – neuer Versuch in 15 s'); setTimeout(versuche, 15000); });
  const st = await c.connect();
  tiktokStatus = 'verbunden'; const seit = c.seit = Date.now(), raum = st?.roomId || c.roomId || '?';
  // Programm läuft schon, bevor in Studio „LIVE gehen“ gedrückt wurde: alter/vorbereiteter Raum ist noch nicht live → warten
  const status = st?.roomInfo?.data?.status ?? st?.roomInfo?.status;
  if (Number(status) === 4) {                                // 4 = Raum beendet (alter LIVE)
    c.absichtlich = true; try { Promise.resolve(c.disconnect()).catch(() => {}); } catch {}
    tiktokStatus = 'wartet auf LIVE';
    if (Date.now() - (verbinde.warteMeldung || 0) > 60000) { verbinde.warteMeldung = Date.now(); console.log('⏳ Dein LIVE läuft noch nicht – sobald du in Studio „LIVE gehen“ drückst, verbindet sich das Programm automatisch.'); }
    return setTimeout(versuche, 10000);
  }
  console.log(`🔗 TikTok-Raum ${raum}`);
  // Wächter: Kommen 90 s lang keine Ereignisse an, hängt die Verbindung oft an einem alten Raum (z. B. Programm vor „LIVE gehen“
  // gestartet oder LIVE neu gestartet) → neu verbinden, dann wird der aktuelle Raum genommen.
  clearInterval(verbinde.w);
  verbinde.w = setInterval(() => {
    if (tiktokStatus !== 'verbunden' || Date.now() - Math.max(tiktokLetztes, seit) < (CFG.tiktokStilleSek ?? 60) * 1000) return;
    clearInterval(verbinde.w); c.absichtlich = true;
    console.log(`🔄 Seit ${CFG.tiktokStilleSek ?? 60} s kommt nichts von TikTok an – verbinde neu (aktueller LIVE-Raum) …`);
    tiktokStatus = 'verbinde neu'; try { Promise.resolve(c.disconnect()).catch(() => {}); } catch {}
    setTimeout(versuche, 3000);
  }, 15000);
  // neuer Stream (für die Stream-Rangliste): wenn noch keiner läuft oder der letzte vor über 30 Min. endete
  if (!S.stream || (S.stream.ende && Date.now() - S.stream.ende > 30 * 60000)) { S.stream = { start: Date.now(), m: {} }; geaendert = true; } else if (S.stream.ende) { delete S.stream.ende; }
  setTimeout(() => rangMelden(true), 5000);
  console.log(`\n✅✅✅ Mit deinem TikTok-LIVE (@${CFG.tiktokName}) verbunden – Likes, Kommentare und Geschenke kommen jetzt an.\n`);
  // Echte Follower-Zahl = Bewohner (beim Start und alle 5 Minuten)
  const fol = info => { const f = suche(info, 'follower_count'); if (f) { bewohnerVonTikTok = true; setzeBewohner(Number(f), 'tiktok'); } };
  fol(st.roomInfo || c.roomInfo);
  clearInterval(verbinde.t); verbinde.t = setInterval(() => c.fetchRoomInfo().then(fol).catch(() => {}), 300000);
  sag(satz('start'), 0);
}
function suche(o, key, tiefe = 0) {
  if (!o || typeof o !== 'object' || tiefe > 6) return null;
  if (o[key] != null) return o[key];
  for (const v of Object.values(o)) { const r = suche(v, key, tiefe + 1); if (r != null) return r; }
  return null;
}
async function versuche() {
  try { await verbinde(); }
  catch (e) {
    tiktokStatus = 'nicht verbunden';
    console.log(`⏳ TikTok: noch nicht verbunden (${e.constructor?.name || ''}: ${e.message || e}${e.errors ? ' – ' + e.errors.map(x => x.message).join(' | ') : ''}). Neuer Versuch in 15 s …`);
    setTimeout(versuche, 15000);
  }
}

// ---------- Simulator ----------
function simulator() {
  const namen = ['lena.sun', 'muschel_max', 'koko.nuss22', 'sandy_beach', 'tim.wave', 'perle.88', 'jonas_insel', 'mia.meer', 'surfer.ben', 'krabbe.kalle',
    'lotta.fsthff', 'paulepfpgfn', 'vidafilipa', 'nina_palme', 'ole.anker', 'emma.sonne', 'leo.leuchtturm', 'hanna.hai', 'finn.flut', 'ella.ebbe'];
  const worte = ['haus', 'Haus!', 'hauus', 'mein haus', 'house', 'pool', 'garten', 'boot', 'palme', 'rot', 'blau', 'lila', 'gelb', 'laterne', 'flagge', 'hallo!', 'wie geht das?', 'türkis'];
  const gifts = [['Rose', 1], ['Rose', 1], ['TikTok', 1], ['Finger Heart', 5], ['Donut', 30], ['Perfume', 20], ['Galaxy', 1000]];
  // Volle Insel zum Ansehen: viele Bewohner mit allen Haus-Stufen
  const echte = vornamen();
  const silben = ['sun', 'meer', 'koko', 'palm', 'surf', 'wave', 'sand', 'perl', 'hai', 'lagu', 'mango', 'ebbe', 'flut', 'riff', 'kiki', 'lia', 'max', 'ben'];
  for (let i = 0; i < 230; i++) namen.push(i % 8 ? echte[(i * 37) % echte.length].toLowerCase() + (i % 3 ? '.' : '_') + silben[(i * 7) % 18] + (10 + i) : silben[i % 18] + '.' + silben[(i * 7) % 18] + (10 + i));   // meist echte Vornamen, damit der Probelauf wie ein echter Stream klingt
  namen.slice(0, 195).forEach((nm, i) => {
    const p = spieler({ uniqueId: nm }); if (!p) return; const st = CFG.stufen[(i * 23) % 503];
    p.muscheln = i % 3 ? CFG.stufen[(i * 7) % 45].ab : st.ab + 5; p.stufe = stufeVon(p.muscheln);   // die meisten fangen klein an: man sieht ständig, wie Hütten wachsen
    p.anbauten = Object.keys(CFG.anbauten).filter((k, j) => (i + j) % 4 === 0 && CFG.anbauten[k].abStufe <= p.stufe);
  });
  warte.length = 0;
  let n = namen.length;
  console.log('🧪 Test-Modus: simulierte Zuschauer.');
  setInterval(() => {
    
    if (Math.random() < .06) { const g = Math.random() < .15 ? 'gast' : echte[Math.floor(Math.random() * echte.length)].toLowerCase(); namen.push(g + '.' + Math.random().toString(36).slice(2, 5)); n = namen.length; kommentar({ uniqueId: namen[n - 1] }, 'haus'); }
    const u = { uniqueId: namen[Math.floor(Math.random() * n)] };
    const r = Math.random();
    const evAntwort = ['1', '2', '3', 'rot', 'blau', 'gelb', 'grün', 'muschel', 'kokos', 'flasche', 'hallo', 'a', 'b', 'c', 'd', String(1 + Math.floor(Math.random() * 100)), 'fang', 'wunsch'];
    if (EV.laeuft() && r < .3) kommentar(u, evAntwort[Math.floor(Math.random() * evAntwort.length)]);
    else if (r < .7) like(u, 1 + Math.floor(Math.random() * 15));
    else if (r < .9) kommentar(u, worte[Math.floor(Math.random() * worte.length)]);
    else if (r < .97) { if (RUHIG && Math.random() < .9) return; const g = gifts[Math.floor(Math.random() * (Math.random() < .9 ? 4 : gifts.length))]; geschenk(u, g[0], g[1], 1 + Math.floor(Math.random() * 3)); }
    else if (Math.random() < .5) teilen(u); else follow(u);
    if (Math.random() < .15) beitritt(Math.random() < .5 ? { uniqueId: echte[Math.floor(Math.random() * echte.length)].toLowerCase() + '.' + Math.random().toString(36).slice(2, 6) } : { uniqueId: namen[Math.floor(Math.random() * n)] });
  }, RUHIG ? 2500 : 700);
}

if (TEST && !process.argv.includes('--leer')) simulator(); else if (!TEST) versuche();
// Spielstand sichern beim Beenden – egal wie: ctrl+C, Terminalfenster schließen, Mac fährt herunter
// Sicherheitsnetz: ein unerwarteter Fehler darf nie den LIVE beenden – melden und weiterlaufen
for (const art of ['uncaughtException', 'unhandledRejection']) process.on(art, e => {
  if (e?.code === 'EADDRINUSE') return;
  console.log('⚠️  Interner Fehler (Programm läuft weiter):', e?.stack?.split('\n').slice(0, 3).join(' | ') || e);
  if (spricht && Date.now() - sprichtSeit > 3000) fertig();
});
for (const sig of ['SIGINT', 'SIGHUP', 'SIGTERM']) process.on(sig, () => { geaendert = true; sicherZeit = 0; speichern(); TONWACHE.zurueck(); process.exit(0); });
