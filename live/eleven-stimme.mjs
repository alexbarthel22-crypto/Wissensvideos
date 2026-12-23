// Muschel-Tal LIVE – Cappys Stimme über ElevenLabs.
// Alle festen Sätze liegen fertig im Ordner „stimme“ (mitgeliefert, kosten nichts). Neu erzeugt werden live nur fehlende Bausteine,
// vor allem Namen – jeder genau einmal, danach liegt er in werkzeug/stimme.
// Eine andere Stimme springt NIE ein: Fehlt ein Baustein und ElevenLabs liefert nicht, spricht Cappy den Satz ohne ihn oder lässt ihn weg.
import { sprechText, zahlWort } from './sprechtext.mjs';
import { aussprache } from './vornamen.mjs';
// Namen, die sonst englisch oder undeutlich klingen: so geschrieben, wie man sie auf Deutsch spricht (nur für die Stimme)
const DEUTSCH = { Taler: 'Tahler', Jasmina: 'Jasmiena', Joanna: 'Jo-anna', Josie: 'Josi', Jonah: 'Jona', Lion: 'Li-on', Seyma: 'Schäima', Theo: 'Teo', Julius: 'Juhlius', Pauline: 'Paulihne', Paul: 'Paul', Jayden: 'Jaiden', Angelina: 'Angelihna' };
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
  async function abgelehnt(r) {
    const x = (await r.text().catch(() => '')).slice(0, 300);
    if (/quota/i.test(x)) { gesperrtBis = Date.now() + 3600000; melde('⚠️  ElevenLabs: Guthaben aufgebraucht – Cappy spricht weiter mit den gespeicherten Sätzen, nur ohne neue Namen.'); }
    else if (r.status === 401 || r.status === 403) { gesperrtBis = Date.now() + 600000; melde('⚠️  ElevenLabs-Schlüssel wird abgelehnt – Schlüssel prüfen (elevenlabs-schluessel.txt, Berechtigung „Text to Speech“). Gespeicherte Sätze laufen weiter.'); }
    else melde(`⚠️  ElevenLabs antwortet mit Fehler ${r.status}: ${x.slice(0, 120)}`);
    throw new Error('ElevenLabs ' + r.status);
  }
  let gleichzeitig = 0; const silben = t => (String(t).toLowerCase().match(/[aeiouyäöü]+/g) || []).length || 1;
  const zuLang = (p, t) => p.length / RATE > silben(t) / 2.4 + (t.match(/[.,!?:;…]/g) || []).length * .5 + 1.2;
  function leise(p, von, bis) { const w = RATE * .015 | 0; let best = 1e18, o = Math.max(0, von * RATE | 0); for (let i = o; i + w < Math.min(p.length, bis * RATE); i += 48) { let e = 0; for (let k = 0; k < w; k += 3) e += p[i + k] ** 2; if (e < best) { best = e; o = i + (w >> 1); } } return o; }
  function tonhoehe(p) {                                       // mittlere Tonhöhe in Hz (Cappy: um 205)
    const f = [], n = 960; for (let i = 0; i + n + 400 < p.length; i += 480) {
      let e = 0; for (let k = 0; k < n; k += 2) e += p[i + k] ** 2; if (e / n * 2 < 600 * 600) continue;
      let bk = 0, bw = 0; for (let k = 60; k < 300; k += 2) { let r = 0, q = 0; for (let j = 0; j < n; j += 2) { r += p[i + j] * p[i + j + k]; q += p[i + j + k] ** 2; } const w = r / Math.sqrt(e * q + 1); if (w > bw * 1.05) { bw = w; bk = k; } } if (bw > .5) f.push(RATE / bk);
    }
    f.sort((a, b) => a - b); return f[f.length >> 1] || 0;
  }
  function nameAus(d, gelesen) {
    const b = Buffer.from(d.audio_base64, 'base64'), pcm = pegeln(alsPcm(b)), a = d.alignment; if (!a || a.characters.join('') !== VOR + gelesen + NACH) return null;
    const von = VOR.length, bis = von + gelesen.length, s = a.character_start_times_seconds, e = a.character_end_times_seconds;
    const p = trimmen(pcm.slice(leise(pcm, e[von - 3], s[von] + .02), leise(pcm, e[bis - 1] - .02, s[bis + 2] + .01))), f = Math.min(150, p.length >> 2);
    for (let i = 0; i < f; i++) { p[i] = p[i] * i / f; p[p.length - 1 - i] = p[p.length - 1 - i] * i / f; } return p;
  }
  // name: wird aus „Danke, …, danke dir!“ geschnitten. Ein einzelnes Wort klingt sonst wie eine andere Person.
  const VOR = 'Danke, ', NACH = ', danke dir!';
  const neu = (t, name = false) => einmal('n' + t, async () => {
    const gelesen = lautschrift(name ? aussprache(t, zahlWort) : t), text = name ? VOR + gelesen + NACH : /[.!?…,:]$/.test(t) ? gelesen : gelesen + '!';
    while (gleichzeitig >= (cfg.elevenGleichzeitig || 2)) await new Promise(r => setTimeout(r, 60));
    gleichzeitig++;
    try {
      let p = null, beste = null, fest = false;
      for (let v = 0; v < 3; v++) {
        if (!kann()) throw new Error('nicht verfügbar');
        const c = new AbortController(), uhr = setTimeout(() => c.abort(), (cfg.elevenMaxSek || 12) * 1000); let r;
        try {
          r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${stimme}${name ? '/with-timestamps' : ''}?output_format=pcm_24000`, { method: 'POST', signal: c.signal, headers: { 'content-type': 'application/json', 'xi-api-key': schluessel }, body: JSON.stringify({ text, model_id: modell, language_code: 'de', voice_settings: fest ? RUHIG : WERTE }) });   // Sprache fest Deutsch – sonst wird aus Julian „Dschulian“
          if (r.ok) p = name ? nameAus(await r.json(), gelesen) : pegeln(trimmen(alsPcm(Buffer.from(await r.arrayBuffer()))));
        } finally { clearTimeout(uhr); }
        if (!r.ok) {
          if (r.status === 429) { await new Promise(w => setTimeout(w, 1200 * (v + 1))); continue; }
          await abgelehnt(r);
        }
        Z.n += text.length; try { fs.writeFileSync(ZAEHLER, JSON.stringify(Z)); } catch {}
        if (!p || p.length < RATE * .12 || zuLang(p, gelesen)) { p = null; if (v) break; continue; }   // verhunzte Aufnahme: einmal neu
        if (!name) { const h = tonhoehe(p), ab = h ? Math.abs(Math.log2(h / 208)) : 0; if (ab > .3 && v < 2) { if (!beste || ab < beste[0]) beste = [ab, p]; if (kann()) { fest = true; continue; } } if (beste && beste[0] < ab) p = beste[1]; }   // fester Satz in fremder Tonlage: ruhiger noch einmal
        if (name) { const ab = Math.abs(Math.log2((tonhoehe(p) || 1) / 208)); if (ab > .36 && !v) { beste = [ab, p]; continue; } if (beste && beste[0] < ab) p = beste[1]; }   // klingt nicht nach Cappy (zu hoch/tief): zweiter Versuch, der bessere zählt
        speichere(t, p); return p;
      }
      throw new Error('Aufnahme unbrauchbar');
    } finally { gleichzeitig--; }
  });

  // Satz mit einem Namen, der nicht fertig mitgeliefert ist: diesen Satzteil in EINEM Zug sprechen, der Rest kommt aus den fertigen Aufnahmen. Ein einzeln eingesetzter Name trifft oft
  // eine andere Tonlage und klingt dann wie eine andere Person (gemessen: Ähnlichkeit 0,5–0,8 statt 0,9 und mehr).
  const RUHIG = { stability: .75, similarity_boost: .95, style: 0, use_speaker_boost: true };
  const fremd = st => st.some(s => s.name && !fs.existsSync(mp3Datei(s.t)));
  function ganzText(text, namen) {
    const liste = [...new Set(namen.filter(n => n && n.length >= 2))].sort((a, b) => b.length - a.length); if (!liste.length) return sprechText(text);
    const re = new RegExp(`@?(${liste.map(s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'g');
    return text.replace(/\s*…\s*/g, ' ').trim().split(re).map((t, i) => i % 2 ? lautschrift(aussprache(t, zahlWort)) : t && (/^\s/.test(t) ? ' ' : '') + sprechText(t).trim() + (/\s$/.test(t) ? ' ' : '')).join('').replace(/\s+/g, ' ').trim();
  }
  const neuGanz = (text, namen) => einmal('g' + text, async () => {
    const t = ganzText(text, namen); while (gleichzeitig >= (cfg.elevenGleichzeitig || 2)) await new Promise(r => setTimeout(r, 60));
    gleichzeitig++;
    try {
      let beste = null;
      for (let v = 0; v < 2; v++) {
        if (!kann()) break; const c = new AbortController(), uhr = setTimeout(() => c.abort(), (cfg.elevenMaxSek || 12) * 1000); let r, p;
        try {
          r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${stimme}?output_format=pcm_24000`, { method: 'POST', signal: c.signal, headers: { 'content-type': 'application/json', 'xi-api-key': schluessel }, body: JSON.stringify({ text: t, model_id: modell, language_code: 'de', voice_settings: RUHIG, previous_text: 'Schön, dass ihr alle hier seid!', next_text: 'Schreib Haus, dann spielst du mit!' }) });
          if (r.ok) p = pegeln(trimmen(alsPcm(Buffer.from(await r.arrayBuffer()))));
        } finally { clearTimeout(uhr); }
        if (!r.ok) { if (r.status === 429) { await new Promise(w => setTimeout(w, 1200)); continue; } await abgelehnt(r); }
        Z.n += t.length; try { fs.writeFileSync(ZAEHLER, JSON.stringify(Z)); } catch {}
        if (p.length < RATE * .3 || zuLang(p, t)) continue;
        const ab = Math.abs(Math.log2((tonhoehe(p) || 1) / 208)); if (!beste || ab < beste[0]) beste = [ab, p]; if (ab < .32) break;   // Tonlage weit daneben: noch einmal, die bessere zählt
      }
      if (!beste) throw new Error('Aufnahme unbrauchbar'); speichere(text, beste[1]); return beste[1];
    } finally { gleichzeitig--; }
  });

  // Satz in Bausteine teilen: feste Sätze ganz, Sätze mit Namen/Zahlen an „…“, Satzende und Namen („Guten Abend,“ · Name · „Schreib Haus …“)
  function stuecke(text, namen = []) {
    const liste = [...new Set(namen.filter(n => n && n.length >= 2))].sort((a, b) => b.length - a.length), out = [];
    const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), re = liste.length ? new RegExp(`@?(${liste.map(esc).join('|')})`, 'g') : null;
    if (!re && !/\d/.test(text)) return [{ t: sprechText(text), block: 0 }].filter(x => x.t);
    text.split(/\s*…\s*|(?<=[.!?])\s+(?=[A-ZÄÖÜ0-9])/).forEach((teil, block) => {
      let erstes = true;
      (re ? teil.split(re) : [teil]).forEach((s, i) => { const t = i % 2 ? s : sprechText(s); if (!t || /^[\s,.!?…:;–-]*$/.test(t)) return; out.push({ t: t.trim(), name: i % 2 === 1, block, roh: teil.trim(), pause: erstes && out.length > 0 }); erstes = false; });
    });
    return out;
  }
  // Satzteile mit fremdem Namen zu einem Baustein zusammenfassen
  function buendeln(st) { const out = []; for (const b of new Set(st.map(s => s.block))) { const x = st.filter(s => s.block === b); if (fremd(x)) out.push({ t: x[0].roh, ganz: true, block: b, pause: x[0].pause, einzeln: x }); else out.push(...x); } return out; }
  const kosten = (text, namen = []) => buendeln(stuecke(text, namen)).filter(s => !da(s.t)).length;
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
    let st = buendeln(stuecke(text, namen));
    await Promise.all(st.map(async (s, i) => {
      try { if (da(s.t)) { s.pcm = await holen(s.t); return; } } catch (e) { melde('⚠️  Gespeicherte Aufnahme nicht lesbar: ' + e.message); }
      if (s.name || (s.ganz && test) || !kann() || (prio >= 3 && rest() < PRO_TAG * .25)) return;   // Probelauf: für erfundene Namen kein Guthaben ausgeben
      try { s.pcm = s.ganz ? await neuGanz(s.t, namen) : await neu(s.t, false); } catch (e) { if (e.name === 'AbortError' || /fetch/.test(e.message)) melde('⚠️  ElevenLabs gerade nicht erreichbar – Cappy spricht mit gespeicherten Sätzen weiter.'); }
    }));
    // Name ging nicht (Guthaben, Netz): Satzteil aus den fertigen Bausteinen ohne den Namen
    if (st.some(s => s.ganz && !s.pcm)) { st = st.flatMap(s => s.ganz && !s.pcm ? s.einzeln : [s]); await Promise.all(st.map(async s => { if (!s.pcm && da(s.t)) try { s.pcm = await holen(s.t); } catch {} })); }
    const teile = st.every(s => s.pcm) ? st : await gekuerzt(st); if (!teile.length) return false;
    if (ziel) fs.writeFileSync(ziel, wav(zusammen(teile))); return true;
  }
  // Einmalig: früher einzeln erzeugte Namen (falsche Aussprache, fremder Klang) wegwerfen – sie werden beim nächsten Mal neu und richtig erzeugt
  const FRISCH = path.join(cacheDir, 'namen-neu-4.txt');
  if (!fs.existsSync(FRISCH)) { try { for (const f of fs.readdirSync(cacheDir)) if (/^d_[0-9a-f]+\.pcm$/.test(f)) fs.unlinkSync(path.join(cacheDir, f)); fs.writeFileSync(FRISCH, 'ok'); } catch {} }
  const vorab = (text, gefuehl, namen, prio = 2) => { if (kosten(text, namen) && kann()) satz(text, gefuehl, null, namen, { prio }).catch(() => {}); };
  const mitgeliefert = () => { try { return fs.readdirSync(FERTIG).filter(f => f.endsWith('.mp3')).length; } catch { return 0; } };
  const info = () => `${mitgeliefert()} fertige Aufnahmen, ${schluessel ? `heute noch etwa ${restGesamt()} neue Sätze` : 'KEIN ElevenLabs-Schlüssel: neue Namen werden nicht ausgesprochen'}`;
  return { an: aktiv, aktiv, frei: () => kann() ? 6 : 0, satz, vorab, kosten, stuecke, info, restGesamt, stimme, hatSchluessel: !!schluessel, bereitstellen: { mp3Datei, neu, pegeln, trimmen, sprechText, tonhoehe } };
}
