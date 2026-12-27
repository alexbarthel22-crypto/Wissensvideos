// Ton-Ausgabe des Macs überwachen: Nur über „Gerät mit mehreren Ausgängen“ (mit BlackHole) hört man Cappy und Musik im Stream.
// Steht sie woanders (macOS springt z. B. nach Neustart oder Kopfhörern gern auf die Lautsprecher zurück), stellt das Programm sie selbst um.
import { execFile, execFileSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const SKRIPT = path.join(path.dirname(fileURLToPath(import.meta.url)), 'ton-ausgabe.js');
const lauf = (cmd, args) => new Promise(r => execFile(cmd, args, { timeout: 15000, maxBuffer: 4e6 }, (f, out) => r(f ? '' : String(out))));
const GUT = /mehrere|multi|blackhole|aggregat/i;
export function tonWaechter({ automatik = true, melde = console.log, exec = lauf } = {}) {
  const Z = { name: '', ok: null, blackhole: null, versuche: 0, vorher: 0 }; let laeuft = false, gemeldet = '';
  const lies = async () => {
    try {
      const g = JSON.parse(await exec('system_profiler', ['SPAudioDataType', '-json'])).SPAudioDataType.flatMap(x => x._items || []);
      const aus = g.find(x => x.coreaudio_default_audio_output_device === 'spaudio_yes'); if (!aus) return false;
      Z.name = aus._name || ''; Z.ok = GUT.test(Z.name); Z.blackhole = g.some(x => /blackhole/i.test(x._name || '')); return true;
    } catch { return false; }
  };
  const skript = async (...a) => { try { return JSON.parse(await exec('osascript', ['-l', 'JavaScript', SKRIPT, ...a.map(String)])); } catch { return null; } };
  async function umstellen() {
    Z.versuche++; const l = await skript('liste'); if (!l?.mehrfach?.length) return;
    for (const id of l.mehrfach) { await skript('setze', id); if (await lies() && Z.ok) { Z.vorher ||= l.aktuell; return; } }
    if (l.aktuell) { await skript('setze', l.aktuell); await lies(); }      // keins passt: alles wie vorher
  }
  async function pruefe() {
    if (laeuft) return Z; laeuft = true;
    try {
      if (!await lies()) return Z;
      const vorher = Z.name; if (!Z.ok && automatik && Z.versuche < 4) { await umstellen(); if (Z.ok) { Z.versuche = 0; melde(`🔧 Ton-Ausgabe des Macs von „${vorher}“ auf „${Z.name}“ umgestellt.`); } }
      const s = Z.ok + Z.name; if (s !== gemeldet) { gemeldet = s;
        if (Z.ok) melde(`✅ Ton-Ausgabe des Macs: „${Z.name}“ – Cappy und Musik gehen an LIVE Studio (dort Mikrofon: BlackHole 2ch).\n🔉 Lautstärke am MacBook: mit dem Regler im Ton-Tab (die Tasten sperrt macOS bei dieser Ausgabe).`);
        else melde(`\n🔴🔴🔴  KEIN TON IM STREAM: Der Mac spielt auf „${Z.name}“.\n   Systemeinstellungen → Ton → Ausgabe → „Gerät mit mehreren Ausgängen“ wählen.${Z.blackhole ? '' : '\n   Außerdem finde ich „BlackHole“ auf diesem Mac nicht – es muss installiert sein.'}\n`); }
    } finally { laeuft = false; }
    return Z;
  }
  // Lautstärke der MacBook-Lautsprecher: Die Tasten sind bei „mehreren Ausgängen“ von macOS gesperrt, deshalb regelt sie das Programm selbst.
  // Immer nur ein Aufruf gleichzeitig; kommen beim Schieben neue Werte, zählt nur der letzte.
  let kette = null, naechster;
  async function laut(wunsch) {
    if (kette) { if (wunsch != null) naechster = wunsch; return kette; }
    kette = (async () => { let r = await skript('laut', ...(wunsch == null ? [] : [wunsch])); while (naechster != null) { const w = naechster; naechster = null; r = await skript('laut', w); } return r; })();
    try { return await kette; } finally { kette = null; }
  }
  // Beim Beenden zurück auf die vorige Ausgabe, damit die Lautstärketasten wieder gehen (nur, wenn das Programm selbst umgestellt hat)
  const zurueck = () => { if (!Z.vorher) return; const id = Z.vorher; Z.vorher = 0; try { execFileSync('osascript', ['-l', 'JavaScript', SKRIPT, 'setze', String(id)], { timeout: 4000, stdio: 'ignore' }); } catch {} };
  return { laut, zurueck, pruefe, stand: () => ({ name: Z.name, ok: Z.ok, blackhole: Z.blackhole }) };
}
