// Erzeugt fehlende Bausteine einmalig bei ElevenLabs und legt sie als mp3 in live/stimme ab (Wichtigstes zuerst).
// Aufruf: ELEVENLABS_API_KEY=… CACHE=<ordner> [GEHOERT=<liste>] node tools/stimme/erzeugen.mjs [höchstens Zeichen]
import fs from 'node:fs'; import path from 'node:path'; import { execFile } from 'node:child_process';
import T, { texte } from './texte.mjs'; import { elevenStimme } from '../../live/eleven-stimme.mjs';
const L = path.resolve(import.meta.dirname, '../../live'), C = process.env.CACHE, MAX = +process.argv[2] || 30000; fs.mkdirSync(L + '/stimme', { recursive: true }); fs.mkdirSync(C, { recursive: true });
const V = elevenStimme({ dir: L, cacheDir: C, cfg: { ...T.CFG.stimme, elevenZeichenProTag: 1e9, elevenGleichzeitig: 3, elevenMaxSek: 40 } }).bereitstellen;
const rang = { fest: 0, vorlage: 0, name: 1, gehoert: 1, event: 2, live: 3 }, plan = [...texte].filter(([t, x]) => (x.art !== 'event' && x.art !== 'live' || x.n >= 2) && !fs.existsSync(V.mp3Datei(t))).sort((a, b) => rang[a[1].art] - rang[b[1].art] || b[1].n - a[1].n).map(x => x[0]);
console.log('Fehlen:', plan.length, 'Zeichen:', plan.join('').length); if (process.env.NUR_ZAEHLEN) process.exit(0);
let z = 0, ok = 0, aus = false; const schlecht = [];
await Promise.all([1, 2, 3].map(async () => { while (plan.length && !aus && z < MAX) { const t = plan.shift(); z += t.length;
  try { const p = await V.neu(t), roh = path.join(C, 'r' + Math.random().toString(36).slice(2) + '.raw'); fs.writeFileSync(roh, Buffer.from(p.buffer, p.byteOffset, p.byteLength));
    await new Promise((r, n) => execFile('ffmpeg', ['-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', roh, '-b:a', '80k', V.mp3Datei(t)], e => e ? n(e) : r())); fs.unlinkSync(roh); if (++ok % 50 === 0) console.log(ok, 'fertig'); }
  catch (e) { schlecht.push(t + ' → ' + e.message); if (/ElevenLabs 4|nicht verf/.test(e.message)) aus = true; } } }));
console.log('Erzeugt:', ok, 'Zeichen:', z, 'Abbruch:', aus, schlecht); process.exit(0);
