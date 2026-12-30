// Findet alle Spielstände auf dem Mac und holt den zurück, der als letzter VOR dem Silvester-Update gespielt wurde.
// Maßgeblich ist, wann im Spielstand zuletzt jemand gespielt hat (steht in der Datei selbst), nicht das Datum der Datei. Es wird nie etwas gelöscht.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import readline from 'node:readline/promises'; import { execFileSync } from 'node:child_process';
const H = os.homedir(), SICHER = path.join(H, '.muscheltal', 'spielstand'), NAME = /^(stand|vor-rettung).*\.json(\.neu)?$/i, M = 'Muschel-Tal LIVE starten.command';
const ordner = new Set(), dateien = new Set(), gesperrt = [], bericht = [];
const zeig = (t = '') => { bericht.push(t); console.log(t); }, kurz = p => p.replace(H, '~'), datum = t => t ? new Date(t).toLocaleString('de-DE', { dateStyle: 'short', timeStyle: 'short' }) : 'unbekannt';
const cmd = (c, a, ms = 20000) => { try { return execFileSync(c, a, { timeout: ms, maxBuffer: 1e8, stdio: ['ignore', 'pipe', 'ignore'] }).toString(); } catch { return ''; } };
const AUS = /^(node_modules|bilder.*|stimme|musik|fonts|\.git|Caches|.*\.(app|photoslibrary|musiclibrary|tvlibrary))$/;
function suche(d, tiefe) {
  let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { if (/EPERM|EACCES/.test(e.code)) gesperrt.push(d); return; }
  for (const e of l) { const p = path.join(d, e.name); if (e.name === M) ordner.add(d); if (e.isFile() && NAME.test(e.name)) dateien.add(p); else if (e.isDirectory() && tiefe > 0 && !AUS.test(e.name) && !(d === H && e.name === 'Library')) suche(p, tiefe - 1); }
}
console.log('🔎 Durchsuche den ganzen Mac nach Spielständen (kann eine Minute dauern) …');
suche(H, 9); suche(path.join(H, 'Library', 'Mobile Documents', 'com~apple~CloudDocs'), 6); suche('/Users/Shared', 5);
for (const p of cmd('mdfind', ['kMDItemFSName == "stand*.json"c || kMDItemFSName == "vor-rettung*.json"c || kMDItemFSName == "Muschel-Tal LIVE starten.command"']).split('\n').filter(Boolean)) { if (path.basename(p) === M) { ordner.add(path.dirname(p)); suche(path.dirname(p), 0); } else if (NAME.test(path.basename(p))) dateien.add(p); }

// Wann kam das Silvester-Update auf diesen Mac? = Anlegezeit des Ordners mit den Silvester-Bildern (verschickt wurde es am 30.12. um 12:01 UTC)
const VERSCHICKT = Date.UTC(2026, 11, 30, 12, 1), DESK = path.join(H, 'Desktop', 'Muschel-Tal LIVE');
const muell = p => p.includes('/.Trash/');
const ziel = ordner.has(DESK) ? DESK : [...ordner].filter(d => !muell(d) && fs.existsSync(path.join(d, 'node_modules'))).sort((a, b) => alter(b) - alter(a))[0] || [...ordner].filter(d => !muell(d))[0];
function alter(d) { try { return fs.statSync(path.join(d, 'stand.json')).mtimeMs; } catch { return 0; } }
let UPDATE = VERSCHICKT; try { UPDATE = Math.max(VERSCHICKT, fs.statSync(path.join(ziel, 'seite', 'bilder-silvester')).birthtimeMs || 0); } catch {}
if (UPDATE > Date.UTC(2026, 11, 30, 15, 37)) UPDATE = Date.UTC(2026, 11, 30, 15, 36);   // da lief schon der leere Stand

const lesen = p => { const s = fs.statSync(p); const t = s.size && s.blocks === 0 ? cmd('cat', [p], 60000) : fs.readFileSync(p, 'utf8'); return JSON.parse(t); };   // „blocks 0“ = liegt nur in iCloud und wird erst geladen
const funde = [], defekt = [];
for (const p of dateien) try {
  const s = lesen(p); if (!Array.isArray(s.reihenfolge) || !s.spieler || typeof s.spieler !== 'object') continue;       // anderes Spiel
  const a = Object.values(s.spieler); if (!a.length) continue;
  const gespielt = Math.max(0, ...a.map(x => x.zuletzt || 0)), top = [...a].sort((x, y) => (y.muscheln || 0) - (x.muscheln || 0)).slice(0, 3);
  funde.push({ p, s, gespielt, n: a.length, taler: a.reduce((q, x) => q + (x.muscheln || 0), 0), geb: (s.fertig || []).length, top: top.map(x => `${x.name} ${(x.muscheln || 0).toLocaleString('de-DE')}`).join(' · ') });
} catch (e) { defekt.push(`${kurz(p)} (${e.message.slice(0, 60)})`); }
const jetzt = ziel && path.join(ziel, 'stand.json');
// gleiche Kopien nur einmal zeigen
const gesehen = new Set(), liste = [];
for (const f of funde.sort((a, b) => (b.p === jetzt) - (a.p === jetzt))) { const k = `${f.gespielt}|${f.n}|${f.taler}`; if (gesehen.has(k)) continue; gesehen.add(k); liste.push(f); }
const vor = liste.filter(f => f.p !== jetzt && f.gespielt <= UPDATE).sort((a, b) => b.gespielt - a.gespielt || b.taler - a.taler), nach = liste.filter(f => f.p !== jetzt && f.gespielt > UPDATE).sort((a, b) => a.gespielt - b.gespielt), wahl = [...vor, ...nach].slice(0, 15), lauf = liste.find(f => f.p === jetzt);
zeig(`\n🎆 Silvester-Update auf diesem Mac: ${datum(UPDATE)} Uhr`);
if (lauf) zeig(`▶️  Läuft jetzt: ${lauf.n} Spieler · ${lauf.taler.toLocaleString('de-DE')} Taler · ${lauf.top}`);
zeig('\n💾 Gefundene Spielstände:\n');
wahl.forEach((f, i) => zeig(`${i === 0 && vor.length ? '⭐' : '  '} ${i + 1}) zuletzt gespielt ${datum(f.gespielt)} Uhr${f.gespielt > UPDATE ? ' (NACH dem Silvester-Update)' : ''}\n      ${f.n} Spieler · ${f.taler.toLocaleString('de-DE')} Taler · ${f.geb} Gebäude\n      vorn: ${f.top}\n      ${kurz(f.p)}`));
if (!wahl.length) zeig('   (keine außer dem laufenden)');
zeig(`\nOrdner: ${[...ordner].map(kurz).join(' | ') || 'keine'}`);
if (defekt.length) zeig(`Beschädigt: ${defekt.join(' | ')}`);
if (gesperrt.length) zeig(`Kein Zugriff: ${gesperrt.slice(0, 12).map(kurz).join(' | ')}`);
const tm = cmd('tmutil', ['listlocalsnapshots', '/']).split('\n').filter(x => /\d{4}-\d\d-\d\d/.test(x)); if (tm.length) zeig(`Time-Machine-Schnappschüsse: ${tm.map(x => x.match(/\d{4}-\d\d-\d\d-?\d*/)[0]).join(', ')}`);
try { execFileSync('pbcopy', [], { input: bericht.join('\n') }); console.log('\n📋 Diese Übersicht ist kopiert. Bist du unsicher, füge sie mit ⌘V bei Claude in den Chat ein.'); } catch {}
if (!ziel) { console.log('\n❌ Ordner „Muschel-Tal LIVE“ nicht gefunden.'); process.exit(1); }
if (!wahl.length) { console.log('\n❌ Kein anderer Spielstand gefunden. Es wurde nichts verändert. Bitte füge die Übersicht bei Claude in den Chat ein.'); process.exit(1); }
const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
console.log(`\n${vor.length ? '⭐ = der letzte Stand vor dem Silvester-Update.' : '⚠️  Kein Stand von vor dem Silvester-Update gefunden.'}\nDas Spiel wird dabei beendet. Bist du gerade live, mach das erst nach dem Stream.`);
const ein = (await rl.question('Nummer eingeben und Enter (nur Enter = nichts ändern): ')).trim(); rl.close();
const w = wahl[+ein - 1]; if (!w) { console.log('Nichts geändert.'); process.exit(0); }
for (const m of [M, 'node server.mjs']) cmd('pkill', ['-f', m]);
await new Promise(r => setTimeout(r, 2500));                                   // das Spiel speichert beim Beenden noch einmal
fs.mkdirSync(SICHER, { recursive: true });
if (fs.existsSync(jetzt)) { const s = path.join(SICHER, `vor-rettung-${Date.now()}.json`); fs.copyFileSync(jetzt, s); console.log(`💾 Der bisherige Stand ist gesichert: ${kurz(s)}`); }
fs.writeFileSync(jetzt + '.neu', JSON.stringify(w.s)); fs.renameSync(jetzt + '.neu', jetzt);
fs.writeFileSync(path.join(H, '.muscheltal', 'rettung-2026-12-30.txt'), `von Hand gewählt: ${w.p}\n`);   // die alte Automatik soll nicht mehr dazwischenfunken
const ok = Object.keys(lesen(jetzt).spieler).length === w.n;
console.log(ok ? `\n✅ Zurückgeholt: Stand von ${datum(w.gespielt)} Uhr mit ${w.n} Spielern.\n   Starte jetzt „Muschel-Tal LIVE starten.command“ in: ${kurz(ziel)}` : '\n❌ Hat nicht geklappt. Bitte füge die Übersicht bei Claude in den Chat ein.');
