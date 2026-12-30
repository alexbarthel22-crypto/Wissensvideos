// Aufruf mit --auto <Ordner> (macht das Startprogramm): holt den größten Stand seit dem letzten gewollten Neustart (AB) von selbst zurück und zählt den jetzigen dazu.
// Ohne --auto: Sucht alle Spielstände auf dem Mac, zeigt sie an und holt den gewählten zurück. Es wird nie etwas gelöscht: Der jetzige Stand wird vorher gesichert.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import readline from 'node:readline/promises';
const AUTO = process.argv[2] === '--auto', AB = new Date('2026-12-23T00:00:00');   // AB: ältere Stände gehören zum Spiel vor dem gewollten Neustart vom 22.12. (bei einem neuen gewollten Neustart anpassen)
const H = os.homedir(), SICHER = path.join(H, '.muscheltal', 'spielstand'), ordner = [], funde = [], gesperrt = [];
const AUS = /^(node_modules|bilder|bilder-winter|bilder-silvester|stimme|seite)$/;
function suche(d, tiefe) {
  let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { if (/EPERM|EACCES/.test(e.code)) gesperrt.push(d); return; }
  if (l.some(e => e.name === 'Muschel-Tal LIVE starten.command') && !ordner.includes(d)) ordner.push(d);
  for (const e of l) {
    const p = path.join(d, e.name);
    if (e.isFile() && /^(stand|vor-rettung).*\.json$/i.test(e.name)) pruefe(p);
    else if (e.isDirectory() && tiefe > 0 && !AUS.test(e.name) && !(d === H && (e.name === 'Library' || (e.name[0] === '.' && !['.Trash', '.muscheltal'].includes(e.name))))) suche(p, tiefe - 1);
  }
  if (d === H) suche(path.join(H, 'Library', 'Mobile Documents', 'com~apple~CloudDocs'), 4);   // iCloud Drive
}
function pruefe(p) {
  if (funde.some(f => f.p === p)) return;
  try {
    const st = fs.statSync(p); let s; try { s = JSON.parse(fs.readFileSync(p, 'utf8')); } catch { funde.push({ p, kaputt: true, zeit: st.mtime, n: 0, taler: 0, bytes: st.size }); return; }
    if (!Array.isArray(s.reihenfolge) || !s.spieler) return;                 // anderes Spiel (z. B. Leuchtturm-Rennen)
    const a = Object.values(s.spieler), top = [...a].sort((x, y) => (y.stufe || 0) - (x.stufe || 0) || (y.muscheln || 0) - (x.muscheln || 0))[0];
    funde.push({ p, zeit: st.mtime, n: a.length, taler: a.reduce((q, x) => q + (x.muscheln || 0), 0), top: top && `${top.name} (Stufe ${top.stufe})`, gebaeude: (s.fertig || []).length });
  } catch {}
}
/** Der gerettete Stand ist die Grundlage; wer inzwischen gespielt hat, behält seine Taler zusätzlich. */
function zusammen(alt, neu) {
  for (const id of neu?.reihenfolge || []) {
    const n = neu.spieler[id], a = alt.spieler[id]; if (!n) continue;
    if (a) { a.muscheln = (a.muscheln || 0) + (n.muscheln || 0); a.eventMuscheln = (a.eventMuscheln || 0) + (n.eventMuscheln || 0); a.stufe = Math.max(a.stufe || 0, n.stufe || 0); a.zuletzt = Math.max(a.zuletzt || 0, n.zuletzt || 0); if (n.farbe) a.farbe = n.farbe; }
    else { alt.spieler[id] = { ...n, platz: alt.reihenfolge.length }; alt.reihenfolge.push(id); }
  }
  alt.likesGesamt = (alt.likesGesamt || 0) + (neu?.likesGesamt || 0); alt.kasse = (alt.kasse || 0) + (neu?.kasse || 0); return alt;
}
const lesen = p => { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return null; } };
function einsetzen(inhalt, jetzt) {                                           // erst sichern, dann in einem Schritt austauschen
  if (fs.existsSync(jetzt)) { fs.mkdirSync(SICHER, { recursive: true }); const s = path.join(SICHER, `vor-rettung-${Date.now()}.json`); fs.copyFileSync(jetzt, s); console.log(`💾 Bisheriger Stand gesichert: ${kurz(s)}`); }
  fs.writeFileSync(jetzt + '.neu', inhalt); fs.renameSync(jetzt + '.neu', jetzt);
}
console.log('🔎 Suche Spielstände auf diesem Mac …'); if (AUTO) {                                                                  // beim Start zählt jede Sekunde: erst der eigene Ordner, nur wenn dort nichts liegt die üblichen Orte
  const da = () => funde.some(f => f.p !== path.join(process.argv[3], 'stand.json') && !f.kaputt && f.n && f.zeit >= AB && !/^vor-rettung/.test(path.basename(f.p)));
  suche(process.argv[3], 0); if (!da()) { suche(SICHER, 0); for (const o of ['Desktop', 'Downloads', 'Documents', '.Trash']) suche(path.join(H, o), 3); }
} else suche(H, 6);
const kurz = p => p.replace(H, '~'), zeit = p => { try { return +fs.statSync(path.join(p, 'stand.json')).mtime; } catch { return 0; } };
const nichtMuell = ordner.filter(d => !d.includes('/.Trash/')), tisch = path.join(H, 'Desktop', 'Muschel-Tal LIVE');
const ziel = nichtMuell.includes(tisch) ? tisch : nichtMuell.sort((a, b) => zeit(b) - zeit(a))[0];
if (AUTO) {
  const jetzt = path.join(process.argv[3], 'stand.json'), hier = funde.find(f => f.p === jetzt), taler = hier?.taler || 0;
  const w = funde.filter(f => f.p !== jetzt && !f.kaputt && f.n && f.zeit >= AB && !/^vor-rettung/.test(path.basename(f.p))).sort((a, b) => b.taler - a.taler)[0];
  if (w && w.taler > taler) {
    const s = zusammen(lesen(w.p), hier && !hier.kaputt ? lesen(jetzt) : null); einsetzen(JSON.stringify(s), jetzt);
    console.log(`✅ Spielstand zurückgeholt: ${Object.keys(s.spieler).length} Spieler, Stand vom ${w.zeit.toLocaleString('de-DE', { dateStyle: 'short', timeStyle: 'short' })} Uhr (${kurz(w.p)})`);
  } else if (hier?.n > 20) console.log(`💾 Dein Spielstand ist schon der größte: ${hier.n} Spieler.`);
  else console.log(`❌ Keinen größeren Spielstand gefunden (jetzt: ${hier?.n || 0} Spieler, durchsucht: ${ordner.length} Muschel-Tal-Ordner, ${funde.length} Spielstände).${gesperrt.some(d => /Trash/.test(d)) ? '\n   In den Papierkorb darf ich nicht schauen: Liegt dort ein Ordner „Muschel-Tal LIVE“? Rechtsklick → Zurücklegen, dann neu starten.' : ''}\n   Bitte schick Claude ein Foto von diesem Fenster.`);
  process.exit((w && w.taler > taler) || hier?.n > 20 ? 0 : 3);
}
console.log('\n📁 Gefundene Muschel-Tal-Ordner:'); for (const d of ordner) { let v = '?'; try { v = fs.readFileSync(path.join(d, 'server.mjs'), 'utf8').match(/const VERSION = '([^']*)'/)[1]; } catch {} console.log(`   ${kurz(d)}  (Version ${v}, ${zeit(d) ? 'mit' : 'ohne'} Spielstand)${d === ziel ? '  ← wird benutzt' : ''}`); }
if (gesperrt.length) console.log(`ℹ️  Hier durfte ich nicht suchen: ${gesperrt.slice(0, 5).map(kurz).join(', ')}`);
if (!ziel) { console.log('\n❌ Keinen Ordner „Muschel-Tal LIVE“ gefunden. Bitte schick Claude ein Foto von diesem Fenster.'); process.exit(1); }
const jetzt = path.join(ziel, 'stand.json'), liste = funde.filter(f => f.n > 0).sort((a, b) => (b.zeit >= AB) - (a.zeit >= AB) || b.taler - a.taler).slice(0, 12), jetziger = funde.find(f => f.p === jetzt);
console.log('\n💾 Gefundene Spielstände (der wahrscheinlich richtige zuerst):\n');
liste.forEach((f, i) => console.log(` ${i + 1}) ${f.zeit.toLocaleString('de-DE', { dateStyle: 'short', timeStyle: 'short' })} Uhr · ${f.n} Spieler · ${f.taler.toLocaleString('de-DE')} Taler · ${f.gebaeude} Gebäude · vorn: ${f.top}${f.p === jetzt ? '  ← läuft gerade' : f.zeit < AB ? '  (altes Spiel vor dem Neustart vom 22.12.)' : ''}\n    ${kurz(f.p)}`));
for (const f of funde.filter(f => f.kaputt)) console.log(` ⚠️  beschädigt: ${kurz(f.p)} (${f.bytes} Bytes)`);
if (!liste.some(f => f.p !== jetzt)) { console.log('\n❌ Außer dem jetzigen Stand wurde keiner gefunden. Es wurde nichts verändert. Bitte schick Claude ein Foto von diesem Fenster.'); process.exit(1); }
const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
const w = liste[+(await rl.question('\nWelchen Spielstand möchtest du zurück? Nummer eingeben und Enter (nur Enter = nichts ändern): ')).trim() - 1]; rl.close();
if (!w) { console.log('Nichts geändert.'); process.exit(0); }
if (w.p === jetzt) { console.log('Dieser Stand läuft schon. Nichts geändert.'); process.exit(0); }
const { execFileSync } = await import('node:child_process');
for (const m of ['Muschel-Tal LIVE starten.command', 'node server.mjs']) try { execFileSync('pkill', ['-f', m]); console.log('⏹  Laufendes Programm beendet.'); } catch {}
await new Promise(r => setTimeout(r, 1500));
const inhalt = fs.readFileSync(w.p);                                          // erst lesen, dann sichern, dann austauschen
einsetzen(inhalt, jetzt);
const ok = Object.keys(JSON.parse(fs.readFileSync(jetzt, 'utf8')).spieler).length === w.n;
console.log(ok ? `\n✅ Zurückgeholt: ${w.n} Spieler, ${w.taler.toLocaleString('de-DE')} Taler.\n   Starte jetzt „Muschel-Tal LIVE starten.command“ in: ${kurz(ziel)}` : '\n❌ Hat nicht geklappt. Bitte schick Claude ein Foto von diesem Fenster.');
