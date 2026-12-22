// Muschel-Tal LIVE – Cappys Stimme über ElevenLabs.
// Alle festen Sätze liegen fertig im Ordner „stimme“ (mitgeliefert, kosten nichts). Neu erzeugt werden live nur fehlende Bausteine,
// vor allem Namen – jeder genau einmal, danach liegt er in werkzeug/stimme.
// Eine andere Stimme springt NIE ein: Fehlt ein Baustein und ElevenLabs liefert nicht, spricht Cappy den Satz ohne ihn oder lässt ihn weg.
import { sprechText } from './sprechtext.mjs';
// Namen, die sonst englisch oder undeutlich klingen: so geschrieben, wie man sie auf Deutsch spricht (nur für die Stimme)
const DEUTSCH = { Jasmina: 'Jasmiena', Joanna: 'Jo-anna', Josie: 'Josi', Jonah: 'Jona', Lion: 'Li-on', Seyma: 'Schäima', Theo: 'Teo', Julius: 'Juhlius', Pauline: 'Paulihne', Paul: 'Paul', Jayden: 'Jaiden', Angelina: 'Angelihna' };
const lautschrift = t => t.replace(/[A-ZÄÖÜa-zäöüß]+/g, w => Object.hasOwn(DEUTSCH, w) ? DEUTSCH[w] : w);
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFile } from 'node:child_process';

export function elevenStimme({ dir, cacheDir, cfg, test = false }) {
  const lies = datei => { for (const d of [dir, path.join(process.env.HOME || '', '.muscheltal')]) { try { const s = fs.readFileSync(path.join(d, datei), 'utf8').trim(); if (s) return s; } catch {} } return process.env.ELEVENLABS_API_KEY || ''; };
  const schluessel = lies('elevenlabs-schluessel.txt');
  const stimme = cfg.elevenStimme || 'CoFoB7a7PXA8RBsMHbua', modell = cfg.elevenModell || 'eleven_flash_v2_5', RATE = 24000;
  const WERTE = { stability: .4, similarity_boost: .8, style: .35, use_speaker_boost: true, ...cfg.elevenWerte };
  const FERTIG = path.join(dir, 'stimme'), md5 = s => crypto.createHash('md5').update(s).digest('hex');
  const kennung = text => 'd_' + md5(`${stimme}|de|${text}`), pcmDatei = t => path.join(cacheDir, kennung(t) + '.pcm'), mp3Datei = t => path.join(FERTIG, kennung(t) + '.mp3');
  const da = t => fs.existsSync(pcmDatei(t)) || fs.existsSync(mp3Datei(t));
  const aktiv = () => cfg.engine === 'eleven';

  // ---------- Verbrauch: Zeichen pro Tag begrenzen, damit das Monatsguthaben reicht ----------
  const ZAEHLER = path.join(cacheDir, 'eleven-zaehler.json'), PRO_TAG = cfg.elevenZeichenProTag || 6000, heute = () => new Date().toDateString();
  let Z = { tag: heute(), n: 0 }; try { const z = JSON.parse(fs.readFileSync(ZAEHLER, 'utf8')); if (z.tag === Z.tag) Z = z; } catch {}
  const rest = () => { if (Z.tag !== heute()) Z = { tag: heute(), n: 0 }; return Math.max(0, PRO_TAG - Z.n); };
  let gesperrtBis = 0, meldung = 0;
  const kann = () => !!schluessel && Date.now() > gesperrtBis && rest() > 0;
  const melde = t => { if (Date.now() - meldung > 60000) { meldung = Date.now(); console.log(t); } };
  const restGesamt = () => kann() ? Math.floor(rest() / 40) : 0;   // ungefähr so viele neue Sätze gehen heute noch

  // ---------- Ton-Helfer ----------
  const alsPcm = b => new Int16Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~1)));
  function trimmen(p) { const s = 400; let a = 0, b = p.length - 1; while (a < p.length && Math.abs(p[a]) < s) a++; while (b > a && Math.abs(p[b]) < s) b--; return p.slice(Math.max(0, a - RATE * .03), Math.min(p.length, b + RATE * .07)); }
  function pegeln(p) {                                          // alle Bausteine gleich laut, sonst springt der Name heraus
    let q = 0, n = 0, max = 1; for (const v of p) { const a = Math.abs(v); if (a > max) max = a; if (a > 500) { q += v * v; n++; } } if (!n) return p;
    const f = Math.min(5200 / Math.sqrt(q / n), 30000 / max); return p.map(v => Math.round(v * f));
  }
  function wav(pcm) { const k = Buffer.alloc(44); k.write('RIFF', 0); k.writeUInt32LE(36 + pcm.byteLength, 4); k.write('WAVE', 8); k.write('fmt ', 12); k.writeUInt32LE(16, 16); k.writeUInt16LE(1, 20); k.writeUInt16LE(1, 22); k.writeUInt32LE(RATE, 24); k.writeUInt32LE(RATE * 2, 28); k.writeUInt16LE(2, 32); k.writeUInt16LE(16, 34); k.write('data', 36); k.writeUInt32LE(pcm.byteLength, 40); return Buffer.concat([k, Buffer.from(pcm.buffer, pcm.byteOffset, pcm.byteLength)]); }
  function wavLesen(b) { let o = 12; while (o + 8 <= b.length) { const id = b.toString('ascii', o, o + 4), gr = b.readUInt32LE(o + 4); if (id === 'data') return alsPcm(b.subarray(o + 8, Math.min(b.length, o + 8 + gr))); o += 8 + gr + (gr & 1); } throw new Error('keine Tonspur'); }
  const speichere = (t, pcm) => { try { fs.writeFileSync(pcmDatei(t), Buffer.from(pcm.buffer, pcm.byteOffset, pcm.byteLength)); } catch {} };
  const laufend = new Map(), einmal = (k, f) => { if (!laufend.has(k)) laufend.set(k, f().finally(() => laufend.delete(k))); return laufend.get(k); };
  // Mitgelieferte Aufnahme auspacken (afconvert gehört zu macOS) und merken
  const auspacken = t => einmal('m' + t, async () => {
    const z = path.join(cacheDir, kennung(t) + '.tmp.wav'), [prog, args] = process.platform === 'darwin' ? ['afconvert', ['-f', 'WAVE', '-d', `LEI16@${RATE}`, '-c', '1', mp3Datei(t), z]] : ['ffmpeg', ['-v', 'error', '-y', '-i', mp3Datei(t), '-ar', String(RATE), '-ac', '1', z]];
    await new Promise((ok, nein) => execFile(prog, args, { timeout: 8000 }, e => e ? nein(e) : ok())); const p = trimmen(wavLesen(fs.readFileSync(z))); fs.unlink(z, () => {}); speichere(t, p); return p;
  });
  async function holen(t) { try { return alsPcm(fs.readFileSync(pcmDatei(t))); } catch {} return auspacken(t); }

  // ---------- ElevenLabs ----------
  let gleichzeitig = 0; const silben = t => (String(t).toLowerCase().match(/[aeiouyäöü]+/g) || []).length || 1;
  const zuLang = (p, t) => p.length / RATE > silben(t) / 2.4 + (t.match(/[.,!?:;…]/g) || []).length * .5 + 1.2;
  const neu = (t, davor) => einmal('n' + t, async () => {
    while (gleichzeitig >= (cfg.elevenGleichzeitig || 2)) await new Promise(r => setTimeout(r, 60));
    gleichzeitig++;
    try {
      let p = null;
      for (let v = 0; v < 3; v++) {
        if (!kann()) throw new Error('nicht verfügbar');
        const c = new AbortController(), uhr = setTimeout(() => c.abort(), (cfg.elevenMaxSek || 12) * 1000); let r;
        try {
          r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${stimme}?output_format=pcm_24000`, { method: 'POST', signal: c.signal, headers: { 'content-type': 'application/json', 'xi-api-key': schluessel }, body: JSON.stringify({ text: lautschrift(/[.!?…,:]$/.test(t) ? t : t + '!'), model_id: modell, language_code: 'de', voice_settings: WERTE }) });   // Sprache fest Deutsch – sonst wird aus Julian „Dschulien“
          if (r.ok) p = pegeln(trimmen(alsPcm(Buffer.from(await r.arrayBuffer()))));
        } finally { clearTimeout(uhr); }
        if (!r.ok) {
          const x = (await r.text().catch(() => '')).slice(0, 300);
          if (r.status === 429) { await new Promise(w => setTimeout(w, 1200 * (v + 1))); continue; }
          if (/quota/i.test(x)) { gesperrtBis = Date.now() + 3600000; melde('⚠️  ElevenLabs: Guthaben aufgebraucht – Cappy spricht weiter mit den gespeicherten Sätzen, nur ohne neue Namen.'); }
          else if (r.status === 401 || r.status === 403) { gesperrtBis = Date.now() + 600000; melde('⚠️  ElevenLabs-Schlüssel wird abgelehnt – Schlüssel prüfen (elevenlabs-schluessel.txt, Berechtigung „Text to Speech“). Gespeicherte Sätze laufen weiter.'); }
          else melde(`⚠️  ElevenLabs antwortet mit Fehler ${r.status}: ${x.slice(0, 120)}`);
          throw new Error('ElevenLabs ' + r.status);
        }
        Z.n += t.length; try { fs.writeFileSync(ZAEHLER, JSON.stringify(Z)); } catch {}
        if (p.length < RATE * .12 || zuLang(p, t)) { p = null; if (v) break; continue; }   // verhunzte Aufnahme: einmal neu
        speichere(t, p); return p;
      }
      throw new Error('Aufnahme unbrauchbar');
    } finally { gleichzeitig--; }
  });

  // Satz in Bausteine teilen: feste Sätze ganz, Sätze mit Namen/Zahlen an „…“, Satzende und Namen („Guten Abend,“ · Name · „Schreib Haus …“)
  function stuecke(text, namen = []) {
    const liste = [...new Set(namen.filter(n => n && n.length >= 2))].sort((a, b) => b.length - a.length), out = [];
    const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), re = liste.length ? new RegExp(`@?(${liste.map(esc).join('|')})`, 'g') : null;
    if (!re && !/\d/.test(text)) return [{ t: sprechText(text), block: 0 }].filter(x => x.t);
    text.split(/\s*…\s*|(?<=[.!?])\s+(?=[A-ZÄÖÜ0-9])/).forEach((teil, block) => {
      let erstes = true;
      (re ? teil.split(re) : [teil]).forEach((s, i) => { const t = i % 2 ? s : sprechText(s); if (!t || /^[\s,.!?…:;–-]*$/.test(t)) return; out.push({ t: t.trim(), name: i % 2 === 1, block, pause: erstes && out.length > 0 }); erstes = false; });
    });
    return out;
  }
  const kosten = (text, namen = []) => stuecke(text, namen).filter(s => !da(s.t)).length;
  function zusammen(teile) {
    const alle = []; teile.forEach((s, i) => { if (i) alle.push(new Int16Array(Math.round(RATE * (s.pause ? .28 : .05)))); alle.push(s.pcm); });
    const out = new Int16Array(alle.reduce((a, p) => a + p.length, 0)); let o = 0; for (const p of alle) { out.set(p, o); o += p.length; } return out;
  }
  // Was sich ohne die fehlenden Bausteine noch sauber sagen lässt: „Danke, [Name]!“ → „Danke!“. Fällt ein Satzteil mit Inhalt ganz weg,
  // entfällt auch der Rest danach („… Das wird schön hier.“ allein ergibt keinen Sinn) – dann greift der Ersatzsatz.
  async function gekuerzt(st) {
    const out = []; for (const b of new Set(st.map(s => s.block))) {
      const teile = st.filter(s => s.block === b), fehlt = teile.filter(s => !s.pcm); if (!fehlt.length) { out.push(...teile); continue; }
      const letzte = teile.at(-1), vor = teile[0];
      if (fehlt.length === 1 && fehlt[0] === letzte && letzte.name && teile.length === 2 && /,$/.test(vor.t)) { const voll = vor.t.replace(/,$/, '!'); let p = vor; if (da(voll)) try { p = { ...vor, t: voll, pcm: await holen(voll) }; } catch {} out.push(p); }
      else if (teile.some(s => !s.name)) { if (out.reduce((n, x) => n + x.t.length, 0) < 32) return []; break; }   // „Alle mal herschauen!“ allein bringt nichts
    }
    return out;
  }
  async function satz(text, gefuehl, ziel, namen = [], { prio = 2 } = {}) {   // Satz → WAV. true = geklappt
    if (!aktiv()) return false;
    const st = stuecke(text, namen);
    await Promise.all(st.map(async (s, i) => {
      try { if (da(s.t)) { s.pcm = await holen(s.t); return; } } catch (e) { melde('⚠️  Gespeicherte Aufnahme nicht lesbar: ' + e.message); }
      if ((test && s.name) || !kann() || (prio >= 3 && rest() < PRO_TAG * .25)) return;   // Probelauf: für erfundene Namen kein Guthaben ausgeben
      try { s.pcm = await neu(s.t, st[i - 1]?.block === s.block ? st[i - 1].t : ''); } catch (e) { if (e.name === 'AbortError' || /fetch/.test(e.message)) melde('⚠️  ElevenLabs gerade nicht erreichbar – Cappy spricht mit gespeicherten Sätzen weiter.'); }
    }));
    const teile = st.every(s => s.pcm) ? st : await gekuerzt(st); if (!teile.length) return false;
    if (ziel) fs.writeFileSync(ziel, wav(zusammen(teile))); return true;
  }
  const vorab = (text, gefuehl, namen, prio = 2) => { if (kosten(text, namen) && kann()) satz(text, gefuehl, null, namen, { prio }).catch(() => {}); };
  const mitgeliefert = () => { try { return fs.readdirSync(FERTIG).filter(f => f.endsWith('.mp3')).length; } catch { return 0; } };
  const info = () => `${mitgeliefert()} fertige Aufnahmen, ${schluessel ? `heute noch etwa ${restGesamt()} neue Sätze` : 'KEIN ElevenLabs-Schlüssel: neue Namen werden nicht ausgesprochen'}`;
  return { an: aktiv, aktiv, frei: () => kann() ? 6 : 0, satz, vorab, kosten, stuecke, info, restGesamt, stimme, hatSchluessel: !!schluessel, bereitstellen: { mp3Datei, neu, pegeln, trimmen, sprechText } };
}
