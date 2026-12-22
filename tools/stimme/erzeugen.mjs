// Erzeugt fehlende Bausteine einmalig bei ElevenLabs und legt sie als mp3 in live/stimme ab.
// Satzteile neben Namen werden aus einem GANZEN Satz geschnitten („Danke, Birgit! Das ist so lieb von dir!“), damit die Betonung stimmt.
// Aufruf: ELEVENLABS_API_KEY=… CACHE=<ordner> [GEHOERT=<liste>] node tools/stimme/erzeugen.mjs [höchstens Zeichen]
import fs from 'node:fs'; import path from 'node:path'; import { execFile } from 'node:child_process';
import T, { texte } from './texte.mjs'; import { elevenStimme } from '../../live/eleven-stimme.mjs';
const L = path.resolve(import.meta.dirname, '../../live'), C = process.env.CACHE, MAX = +process.argv[2] || 30000; fs.mkdirSync(L + '/stimme', { recursive: true }); fs.mkdirSync(C, { recursive: true });
const S = elevenStimme({ dir: L, cacheDir: C, cfg: { ...T.CFG.stimme, elevenZeichenProTag: 1e9, elevenGleichzeitig: 4, elevenMaxSek: 40 } }), V = S.bereitstellen, TRAEGER = 'Birgit', RATE = 24000;   // beginnt und endet mit einem Verschlusslaut: sauberer Schnitt
const wichtig = ([t, x]) => (x.art !== 'event' && x.art !== 'live' || x.n >= 2 || x.satz) && !fs.existsSync(V.mp3Datei(t)), offen = [...texte].filter(wichtig);
const jobs = [...new Set(offen.filter(([, x]) => x.satz).map(([, x]) => x.satz))].map(satz => ({ satz, n: satz.length })).concat(offen.filter(([, x]) => !x.satz).map(([t]) => ({ t, n: t.length })));
console.log('Fehlen:', offen.length, 'Anfragen:', jobs.length, 'Zeichen:', jobs.reduce((a, j) => a + j.n, 0)); if (process.env.NUR_ZAEHLEN) process.exit(0);
const lege = (t, p) => new Promise((r, n) => { const roh = path.join(C, 'r' + Math.random().toString(36).slice(2) + '.raw'); fs.writeFileSync(roh, Buffer.from(p.buffer, p.byteOffset, p.byteLength)); execFile('ffmpeg', ['-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', roh, '-b:a', '80k', V.mp3Datei(t)], e => { fs.unlinkSync(roh); e ? n(e) : r(); }); });
// Leiseste Stelle (15 ms) in einem Zeitfenster – dort wird geschnitten
function leise(p, von, bis) { const w = RATE * .015 | 0; let best = 1e18, o = 0; for (let i = Math.max(0, von * RATE | 0); i + w < Math.min(p.length, bis * RATE); i += 48) { let e = 0; for (let k = 0; k < w; k += 3) e += p[i + k] ** 2; if (e < best) { best = e; o = i + (w >> 1); } } return o; }
async function geschnitten(satz) {
  const mitName = satz.replaceAll(T.N, TRAEGER), st = S.stuecke(mitName, mitName.includes(TRAEGER) ? [TRAEGER] : []);
  // Ganzer Satz genau so, wie die Bausteine lauten
  let ganz = ''; for (const s of st) { s.von = ganz.length + (ganz ? 1 : 0); ganz += (ganz ? ' ' : '') + s.t; const nach = st[st.indexOf(s) + 1]; if (s.name && !(nach && nach.block === s.block)) ganz += '!'; s.bis = ganz.length; }
  const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${S.stimme}/with-timestamps?output_format=pcm_24000`, { method: 'POST', headers: { 'content-type': 'application/json', 'xi-api-key': process.env.ELEVENLABS_API_KEY }, body: JSON.stringify({ text: ganz, model_id: T.CFG.stimme.elevenModell, language_code: 'de', voice_settings: { stability: .4, similarity_boost: .8, style: .35, use_speaker_boost: true } }) });
  if (!r.ok) throw new Error('ElevenLabs ' + r.status + ' ' + (await r.text()).slice(0, 120));
  const d = await r.json(), b = Buffer.from(d.audio_base64, 'base64'), pcm = V.pegeln(new Int16Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~1)))), a = d.alignment;
  if (a.characters.join('') !== ganz) throw new Error('Zeitmarken passen nicht: ' + ganz);
  for (const s of st) { if (s.name || fs.existsSync(V.mp3Datei(s.t))) continue; const z0 = s.von ? a.character_start_times_seconds[s.von] : 0, z1 = s.bis < ganz.length ? a.character_start_times_seconds[Math.min(s.bis + 1, ganz.length - 1)] : pcm.length / RATE;
    const p = V.trimmen(pcm.slice(s.von ? leise(pcm, z0 - .09, z0 + .03) : 0, s.bis < ganz.length ? leise(pcm, z1 - .13, z1 + .01) : pcm.length)); const f = Math.min(150, p.length >> 2); for (let i = 0; i < f; i++) { p[i] = p[i] * i / f; p[p.length - 1 - i] = p[p.length - 1 - i] * i / f; } if (p.length < RATE * .08) throw new Error('zu kurz: ' + s.t); await lege(s.t, p); ok++; }
}
let z = 0, ok = 0, aus = false; const schlecht = [];
await Promise.all([1, 2, 3, 4].map(async () => { while (jobs.length && !aus && z < MAX) { const j = jobs.shift(); z += j.n;
  try { if (j.satz) await geschnitten(j.satz); else { await lege(j.t, await V.neu(j.t, texte.get(j.t)?.art === 'name')); ok++; } }
  catch (e) { schlecht.push((j.satz || j.t) + ' → ' + e.message); if (/ElevenLabs 4(?!29)|nicht verf/.test(e.message)) aus = true; } } }));
console.log('Erzeugt:', ok, 'Zeichen:', z, 'Abbruch:', aus, schlecht); process.exit(0);
