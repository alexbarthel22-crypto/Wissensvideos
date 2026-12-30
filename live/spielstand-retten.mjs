// Sucht alle Spielstände auf dem Mac, zeigt sie an und holt den gewählten zurück. Es wird nie etwas gelöscht: Der jetzige Stand wird vorher gesichert.
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import readline from 'node:readline/promises';
const H = os.homedir(), SICHER = path.join(H, '.muscheltal', 'spielstand'), ordner = [], funde = [], gesperrt = [];
const AUS = /^(node_modules|bilder|bilder-winter|bilder-silvester|stimme|seite)$/;
function suche(d, tiefe) {
  let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { if (/EPERM|EACCES/.test(e.code)) gesperrt.push(d); return; }
  if (l.some(e => e.name === 'Muschel-Tal LIVE starten.command')) ordner.push(d);
  for (const e of l) {
    const p = path.join(d, e.name);
    if (e.isFile() && /^stand.*\.json$/i.test(e.name)) pruefe(p);
    else if (e.isDirectory() && tiefe > 0 && !AUS.test(e.name) && !(d === H && (e.name === 'Library' || (e.name[0] === '.' && !['.Trash', '.muscheltal'].includes(e.name))))) suche(p, tiefe - 1);
  }
}
function pruefe(p) {
  try {
    const st = fs.statSync(p); let s; try { s = JSON.parse(fs.readFileSync(p, 'utf8')); } catch { funde.push({ p, kaputt: true, zeit: st.mtime, n: 0, taler: 0, bytes: st.size }); return; }
    if (!Array.isArray(s.reihenfolge) || !s.spieler) return;                 // anderes Spiel (z. B. Leuchtturm-Rennen)
    const a = Object.values(s.spieler), top = [...a].sort((x, y) => (y.stufe || 0) - (x.stufe || 0) || (y.muscheln || 0) - (x.muscheln || 0))[0];
    funde.push({ p, zeit: st.mtime, n: a.length, taler: a.reduce((q, x) => q + (x.muscheln || 0), 0), top: top && `${top.name} (Stufe ${top.stufe})`, gebaeude: (s.fertig || []).length });
  } catch {}
}
console.log('🔎 Suche Spielstände auf diesem Mac …'); suche(H, 6);
const kurz = p => p.replace(H, '~'), zeit = p => { try { return +fs.statSync(path.join(p, 'stand.json')).mtime; } catch { return 0; } };
const nichtMuell = ordner.filter(d => !d.includes('/.Trash/')), tisch = path.join(H, 'Desktop', 'Muschel-Tal LIVE');
const ziel = nichtMuell.includes(tisch) ? tisch : nichtMuell.sort((a, b) => zeit(b) - zeit(a))[0];
console.log('\n📁 Gefundene Muschel-Tal-Ordner:'); for (const d of ordner) { let v = '?'; try { v = fs.readFileSync(path.join(d, 'server.mjs'), 'utf8').match(/const VERSION = '([^']*)'/)[1]; } catch {} console.log(`   ${kurz(d)}  (Version ${v}, ${zeit(d) ? 'mit' : 'ohne'} Spielstand)${d === ziel ? '  ← wird benutzt' : ''}`); }
if (gesperrt.length) console.log(`ℹ️  Hier durfte ich nicht suchen: ${gesperrt.slice(0, 5).map(kurz).join(', ')}`);
if (!ziel) { console.log('\n❌ Keinen Ordner „Muschel-Tal LIVE“ gefunden. Bitte schick Claude ein Foto von diesem Fenster.'); process.exit(1); }
const jetzt = path.join(ziel, 'stand.json'), liste = funde.filter(f => f.n > 0).sort((a, b) => b.taler - a.taler).slice(0, 12), jetziger = funde.find(f => f.p === jetzt);
console.log('\n💾 Gefundene Spielstände (der größte zuerst):\n');
liste.forEach((f, i) => console.log(` ${i + 1}) ${f.zeit.toLocaleString('de-DE', { dateStyle: 'short', timeStyle: 'short' })} Uhr · ${f.n} Spieler · ${f.taler.toLocaleString('de-DE')} Taler · ${f.gebaeude} Gebäude · vorn: ${f.top}${f.p === jetzt ? '  ← läuft gerade' : ''}\n    ${kurz(f.p)}`));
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
if (fs.existsSync(jetzt)) { fs.mkdirSync(SICHER, { recursive: true }); const s = path.join(SICHER, `stand-vor-rettung-${Date.now()}.json`); fs.copyFileSync(jetzt, s); console.log(`💾 Jetziger Stand gesichert: ${kurz(s)}`); }
fs.writeFileSync(jetzt + '.neu', inhalt); fs.renameSync(jetzt + '.neu', jetzt);
const ok = Object.keys(JSON.parse(fs.readFileSync(jetzt, 'utf8')).spieler).length === w.n;
console.log(ok ? `\n✅ Zurückgeholt: ${w.n} Spieler, ${w.taler.toLocaleString('de-DE')} Taler.\n   Starte jetzt „Muschel-Tal LIVE starten.command“ in: ${kurz(ziel)}` : '\n❌ Hat nicht geklappt. Bitte schick Claude ein Foto von diesem Fenster.');
