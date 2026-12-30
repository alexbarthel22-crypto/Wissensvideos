// ================= Neuer 3D-Look (Cappy, Insel, 500 Gebäude, Tiere, Events) =================
// Alles sind fertig gerenderte Bilder aus seite/bilder (Werkzeuge: tools/insel, tools/cappy). Die Seite setzt sie nur ein –
// das kostet den Mac fast nichts. Abschalten: einstellungen.json → "look": "alt" oder ?look=alt.
var cappyHops = () => {}, cappyNiest = () => {}, cappySucht = () => {}, cappyLauf = () => {};
var NEU = new URLSearchParams(location.search).get('look') !== 'alt' && !!window.MASSE;
var BILDER = new Map();
var SILVESTER = NEU && !!window.SILVESTER, WINTER = NEU && !!window.WINTER;                                // verschneite Bilder aus bilder-winter (einstellungen.json → "jahreszeit")
function bildVon(n) {                                             // lädt bei Bedarf, null solange es fehlt
  let b = BILDER.get(n);
  if (!b) { b = new Image(); b.decoding = 'async'; b.src = 'bilder/' + n + '.webp'; BILDER.set(n, b); b.addEventListener('error', () => setTimeout(() => { if (BILDER.get(n) === b) BILDER.delete(n); }, 4000)); }
  b.zuletzt = kachelBild; return b.complete && b.naturalWidth ? b : null;
}
// Setzt Bild n so, dass sein Fußpunkt auf (x, y) steht; u = Welt-Einheiten je Modell-Einheit
function setze(c, n, x, y, u, spiegel, a) {
  const m = MASSE[n], b = m && bildVon(n); if (!b) return false;
  const k = u / m[4], alt = c.globalAlpha; if (a != null) c.globalAlpha = alt * a;
  if (spiegel) { c.save(); c.translate(x, y); c.scale(-1, 1); c.drawImage(b, -m[2] * k, -m[3] * k, m[0] * k, m[1] * k); c.restore(); }
  else c.drawImage(b, x - m[2] * k, y - m[3] * k, m[0] * k, m[1] * k);
  if (a != null) c.globalAlpha = alt; return true;
}
function mittig(c, n, x, y, h, dreh) {                            // Symbol mit Höhe h mittig auf (x, y)
  const m = MASSE[n], b = m && bildVon(n); if (!b) return false; const k = h / Math.max(m[1], m[0] * .8), w = m[0] * k, hh = m[1] * k;
  if (dreh) { c.save(); c.translate(x, y); c.rotate(dreh); c.drawImage(b, -w / 2, -hh / 2, w, hh); c.restore(); } else c.drawImage(b, x - w / 2, y - hh / 2, w, hh);
  return true;
}
// Diese Bilder müssen da sein, bevor die Insel vorgezeichnet wird
var GRUND = ['gras', 'sand', 'weg', 'wasser', 'marmor', 'netz1', 'netz2', 'c/raum', ...Object.keys(window.TAFELN || {}).map(n => 'u/' + n), 'c/q0', 'c/q1', 'c/q2', 'c/q3', 'c/q4', 'c/q5', 'c/z0', 'c/h0', 'c/gang', 'd/palme0', ...(WINTER ? ['c/muetze', 'd/tanne', 'd/schneemann', 'd/baum'] : []), ...(SILVESTER ? ['d/zahl', 'd/raketen', 'd/schwein'] : []), 'd/busch', 'd/laterne', 'd/schirm_rot', 'd/schirm_blau', 'd/schirm_gelb', 'd/schirm_rosa', 'd/handtuch_rosa', 'd/handtuch_blau', 'd/handtuch_gelb', 'd/handtuch_tuerkis', 'd/sandburg', 'd/seestern', 'd/muschel', 'd/ball', 'd/rettung', 'd/steg', 'd/segel_rot', 'd/segel_blau', 'd/baum', 'd/bank', 'd/blumen', 'd/palme1', 'd/palme2', 'd/palme3', 'd/palme4', 'd/palme5', 'd/palme6', 'd/palme7', 'd/brunnen0', 'h/000'];
var grundDa = !NEU;
if (NEU) { PLATZ_CV = null; BASIS = null; KACHELN.clear(); STR_BILD = {}; LEUTE.length = 0; }   // evtl. schon in alter Zeichnung Vorgemaltes verwerfen
if (NEU) {
  GRUND = [...new Set(GRUND)];                                    // jedes Bild nur einmal zählen, sonst wartet der Start unnötig
  let offen = GRUND.length; const fertig = () => { if (--offen <= 0 && !grundDa) { grundDa = true; MUSTER = null; if (S.spieler.length || S.strassen.length) { basisZeichnen(K); ANZAHL = plaetzeBei(K); spaziergaenger(); } } };
  for (const n of GRUND) { bildVon(n); const b = BILDER.get(n); if (b.complete && b.naturalWidth) fertig(); else { b.onload = fertig; b.onerror = fertig; } }
  setTimeout(() => { offen = 0; fertig(); }, 12000);
  // Restliche Bilder nach und nach im Leerlauf laden, damit im Stream nichts nachlädt
  const rest = Object.keys(MASSE).filter(n => /^(d|s|i)\//.test(n)); (function lade() { for (let k = 0; k < 4 && rest.length; k++) bildVon(rest.shift()); if (rest.length) setTimeout(lade, 120); })();
  // Bilder von Häusern, die lange niemand sieht, wieder freigeben (Speicher)
  setInterval(() => { const h = [...BILDER].filter(([n]) => n[0] === 'h'); if (h.length > 260) h.sort((a, b) => a[1].zuletzt - b[1].zuletzt).slice(0, h.length - 260).forEach(([n]) => BILDER.delete(n)); }, 60000);
}
var STUFEN = []; fetch('stufen.json').then(r => r.json()).then(j => STUFEN = j).catch(() => {});
var DORF = 500;
const INSEL_RANG = ['Insel', 'Hafeninsel', 'Garteninsel', 'Brückeninsel', 'Leuchtturm-Insel', 'Palastinsel', 'Perleninsel', 'Sterneninsel', 'Königsinsel'];
function stufenName(n) { if (n < DORF) return STUFEN[n] || ''; const l = n - DORF; return `${INSEL_RANG[Math.min(8, l / 10 | 0)]} ${l + 1}`; }

if (NEU) {
// ---------- Böden ----------
var MUSTER = null;
const muster = (c, n, z, dx = 0, dy = 0) => { MUSTER ||= {}; const p = MUSTER[n] ||= c.createPattern(BILDER.get(n), 'repeat'); p.setTransform(new DOMMatrix([z, 0, 0, z, dx, dy])); return p; };
const MEER = {};
const basisAlt = basisZeichnen;
basisZeichnen = k => { if (grundDa) basisAlt(k); };
meer = t => {
  X.setTransform(1, 0, 0, 1, 0, 0);
  if (!grundDa) { X.fillStyle = '#17a9bd'; X.fillRect(0, 0, C.width, C.height); return; }
  // Liegt die Insel überall im Bild, muss das Meer gar nicht gemalt werden
  const z = cam.z, ecken = [[-540, 480 - MITTE_Y], [540, 480 - MITTE_Y], [-540, H - MITTE_Y], [540, H - MITTE_Y]];
  if (BASIS && !WACHS && ecken.every(([x, y]) => innen(cam.x + x / z, cam.y + y / z, K * .97))) return;
  // Wasser und Lichtnetz einmal in Bildschirmgröße zusammensetzen, danach nur noch verschoben kacheln (kein Vergrößern pro Bild)
  const st = z < 1.6 ? 1.2 : kachelStufe(z), nr = st + '|' + Q0; let m = MEER[nr];
  if (!m) { const n = Math.round(512 * .36 * st * Q0 * 1.25), cv = document.createElement('canvas'); cv.width = cv.height = n; const c = cv.getContext('2d'); c.drawImage(BILDER.get('wasser'), 0, 0, n, n); c.drawImage(BILDER.get('netz1'), 0, 0, n, n); m = MEER[nr] = { p: X.createPattern(cv, 'repeat'), n }; }
  const k = Math.abs(z - st) < .004 ? 1 : z / st, w = v => { const e = m.n * k; return ((v % e) + e) % e; }, f = z * Q0;
  let ox = w(540 * Q0 - cam.x * f + t * .009 * Q0), oy = w(MITTE_Y * Q0 - cam.y * f + Math.sin(t * .0004) * 14 * Q0); if (k === 1) { ox = Math.round(ox); oy = Math.round(oy); }
  m.p.setTransform(new DOMMatrix([k, 0, 0, k, ox, oy])); X.fillStyle = m.p; X.fillRect(0, OBENZU() * Q0, C.width, C.height);
};
const formVon = (c, s, zack = 0) => { c.beginPath(); const n = zack ? 1500 : 300; for (let i = 0; i <= n; i++) { const a = i / n * 6.283185, r = rand(a) * s + (zack ? zack * (Math.sin(a * 211) * .5 + Math.sin(a * 487 + 1) * .3 + Math.sin(a * 73) * .35) : 0); const x = IX + Math.cos(a) * RX * r, y = IY + Math.sin(a) * RY * r; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.closePath(); };
inselMalen = (b, k) => {
  const R = zufall(7); LICHTER = [];
  const amRand = (a, s) => { const r = rand(a) * s; return [IX + Math.cos(a) * RX * r, IY + Math.sin(a) * RY * r]; }, m = .33;
  // Flachwasser läuft weich ins Meer aus, dann Schaum, nasser und trockener Strand
  for (let i = 0; i < 9; i++) { b.fillStyle = `rgba(150,240,226,${.05 + i * .008})`; formVon(b, k * (1.036 + .1 * (1 - i / 9))); b.fill(); }
  b.lineJoin = 'round'; b.strokeStyle = 'rgba(255,255,255,.55)'; b.lineWidth = 2.2; b.setLineDash([26, 9, 14, 12]); formVon(b, k * 1.062); b.stroke(); b.setLineDash([]);
  b.strokeStyle = 'rgba(255,255,255,.92)'; b.lineWidth = 7; formVon(b, k * 1.036, .0016); b.stroke();
  b.fillStyle = muster(b, 'sand', m); formVon(b, k * 1.035, .0012); b.fill();
  b.save(); b.clip(); for (let i = 0; i < 4; i++) { b.strokeStyle = `rgba(150,105,55,${.10 + i * .03})`; b.lineWidth = 26 - i * 6; formVon(b, k * 1.035); b.stroke(); } b.restore();
  // Wiese mit ausgefranstem Rand und Schattenkante
  b.fillStyle = WINTER ? 'rgba(70,95,150,.30)' : 'rgba(95,70,30,.28)'; b.save(); b.translate(1.5, 4); formVon(b, k * RAND_GRAS, .0035); b.fill(); b.restore();
  b.fillStyle = WINTER ? '#b4c8e6' : '#3f8a2c'; formVon(b, k * RAND_GRAS + .002, .0042); b.fill();
  b.fillStyle = muster(b, 'gras', m); formVon(b, k * RAND_GRAS, .0042); b.fill();
  b.save(); b.clip();
  const n = plaetzeBei(k);
  for (let i = 0; i < n; i++) { const p = ALLE[i]; if (!drin(p.cx, p.cy, Math.max(p.w, p.h))) continue; b.fillStyle = WINTER ? (i % 2 ? 'rgba(255,255,255,.35)' : 'rgba(110,145,205,.13)') : i % 2 ? 'rgba(235,255,190,.13)' : 'rgba(20,90,20,.07)'; b.beginPath(); b.roundRect(p.x0 + 2, p.y0 + 2, p.w - 4, p.h - 4, 7); b.fill(); }
  for (let i = n; i < ALLE.length; i++) { const p = ALLE[i]; if (p.mitte <= k * .9 && drin(p.cx, p.cy, 130)) park(b, p, i); }
  SEG = strassenBei(k, S.strassen.length ? S.strassen : ['Sonnenallee']); STR_SCHILDER = [];
  const weg = (w, stil, dy = 0) => { b.strokeStyle = stil; b.lineWidth = w; b.lineCap = 'round'; b.beginPath(); SEG.forEach(s => { if (s.senkrecht) { b.moveTo(s.fest, s.von + dy); b.lineTo(s.fest, s.bis + dy); } else { b.moveTo(s.von, s.fest + dy); b.lineTo(s.bis, s.fest + dy); } }); b.stroke(); };
  if (WINTER) { weg(STR + 11, 'rgba(85,115,175,.38)', 2); weg(STR + 8, '#ffffff', -.5); weg(STR + 3, '#a9b8d2'); } else { weg(STR + 9, 'rgba(40,70,15,.30)', 1.5); weg(STR + 6, '#b98d55'); weg(STR + 3.5, '#e9cf9c'); } weg(STR, muster(b, 'weg', .17));
  XS.forEach(x => YS.forEach(y => { if (!innen(x, y, k * .9) || Math.hypot(x - IX, y - IY) < PLATZ_R + 30 || !drin(x, y, 60)) return; setze(b, 'd/blumen', x - STR / 2 - 7, y - STR / 2 - 3, 13); laterne(b, x + STR / 2 + 6, y - STR / 2 - 1); }));
  SEG.forEach(s => { const raster = s.senkrecht ? YS : XS, d = s.senkrecht ? PY : PX; raster.forEach((r0, idx) => { if (s.senkrecht ? (idx % 3 !== 1) : (idx % 2 !== 0)) return; const v = r0 + d / 2; if (v < s.von + 50 || v > s.bis - 50) return; STR_SCHILDER.push(s.senkrecht ? { x: s.fest, y: v, name: s.name, senk: true } : { x: v, y: s.fest, name: s.name, senk: false }); }); });
  b.restore();
  if (WINTER) {                                                    // Eisschollen im flachen Wasser
    const E = zufall(23); for (let i = 0; i < 70 * k; i++) {
      const [x, y] = amRand(E() * 6.283, k * (1.055 + E() * .075)), g = 6 + E() * 15, d = E() * 6.283, n = 5 + (E() * 3 | 0), e = Array.from({ length: n }, () => .72 + E() * .4); if (!drin(x, y, 40)) continue;
      const eck = (dy, z) => { b.beginPath(); e.forEach((r, j) => { const a = d + j / n * 6.283; b[j ? 'lineTo' : 'moveTo'](x + Math.cos(a) * g * r * z, y + dy + Math.sin(a) * g * r * z * .6); }); b.closePath(); b.fill(); };
      b.lineJoin = 'round'; b.fillStyle = 'rgba(10,70,110,.25)'; eck(4, 1.05); b.fillStyle = '#9cc6e4'; eck(2, 1); b.fillStyle = '#f4faff'; eck(0, .97);
    }
  }
  // Strand
  const D = [], umfang = Math.round(34 * k);
  for (let i = 0; i < umfang; i++) { const a = i / umfang * 6.283 + .07, [x, y] = amRand(a, k * .985); if (Math.abs(a - Math.PI / 2) > .12 && drin(x, y, 90)) D.push([y, () => palme(b, x, y, .72 + (i * 7 % 5) * .05, i * 300)]); }
  for (let i = 0; i < 26 * k; i++) {
    const a = R() * 6.283, r = R(), w = R(); if (Math.abs(a - Math.PI / 2) < .14) continue; const [x, y] = amRand(a, k * (.995 + r * .022)); if (!drin(x, y, 60)) continue;
    D.push([y, () => WINTER && w < .56 ? setze(b, w < .24 ? 'd/schneemann' : SILVESTER && i % 2 ? 'd/raketen' : 'd/tanne', x, y, w < .24 ? 19 : 19 + i % 4 * 2) : w < .3 ? schirm(b, x, y, i % 4) : w < .5 ? handtuch(b, x, y, a, i % 4) : w < .64 ? setze(b, 'd/sandburg', x, y, 17) : w < .8 ? setze(b, 'd/seestern', x, y, 13) : w < .9 ? mittig(b, 'd/muschel', x, y, 11) : setze(b, 'd/ball', x, y, 11)]);
  }
  { const [x, y] = amRand(2.6, k * 1.0); if (drin(x, y, 90)) D.push([y, () => setze(b, 'd/rettung', x, y, 26)]); }
  const [sx, sy] = amRand(Math.PI / 2, k * 1.0);
  if (drin(sx, sy + 60, 170)) {                                    // Steg mit Booten im Süden
    b.fillStyle = 'rgba(10,60,70,.28)'; b.fillRect(sx - 14, sy + 5, 40, 178);
    for (let v = 0; v < 178; v += 6) { b.fillStyle = ['#c08a52', '#b27b45', '#ca9860'][v / 6 % 3 | 0]; b.fillRect(sx - 18, sy + v, 36, 5.4); b.fillStyle = WINTER ? 'rgba(250,253,255,.86)' : 'rgba(255,240,210,.35)'; b.fillRect(sx - 18, sy + v, 36, WINTER ? 3.6 : 1); }
    b.fillStyle = '#7a4e28'; for (let v = 14; v < 180; v += 40) for (const d of [-19, 19]) { b.beginPath(); b.arc(sx + d, sy + v, 3.8, 0, 7); b.fill(); b.fillStyle = '#d8a86c'; b.beginPath(); b.arc(sx + d - .8, sy + v - 1.6, 2.6, 0, 7); b.fill(); b.fillStyle = '#7a4e28'; }
    laterne(b, sx - 20, sy + 70); laterne(b, sx + 21, sy + 150); setze(b, 'd/segel_rot', sx + 58, sy + 112, 30); setze(b, 'd/segel_blau', sx - 62, sy + 158, 30, true);
  }
  D.sort((a, c) => a[0] - c[0]).forEach(d => d[1]());
};
park = (b, p, i) => {
  const x = p.cx, y = p.cy, art = i % 5;
  if (art === 0) { baum(b, x - 15, y + 2, 1); baum(b, x + 14, y + 12, .85); }
  else if (art === 1) { baum(b, x + 16, y, .8); bank(b, x - 8, y + 12); busch(b, x + 20, y + 16); }
  else if (art === 2) { setze(b, 'd/blumen', x - 12, y, 20); setze(b, 'd/blumen', x + 12, y + 10, 18); busch(b, x + 16, y - 8); }
  else if (art === 3) { palme(b, x - 14, y + 8, .5, i); palme(b, x + 15, y + 12, .45, i); busch(b, x, y + 16); }
  else { busch(b, x - 14, y); busch(b, x + 6, y + 8); setze(b, 'd/blumen', x + 14, y - 6, 15); }
};
baum = (c, x, y, s) => { if (WINTER) LICHTER.push({ x, y: y - 14 * s }); setze(c, 'd/baum', x, y, 18 * s); };
busch = (c, x, y) => setze(c, 'd/busch', x, y, 30);
bank = (c, x, y) => setze(c, 'd/bank', x, y, 21);
laterne = (c, x, y) => { LICHTER.push({ x, y: y - 20 }); setze(c, 'd/laterne', x, y, 19); };
blumenTopf = (c, x, y) => setze(c, 'd/blumen', x, y, 12);
handtuch = (c, x, y, a, col) => setze(c, 'd/handtuch_' + ['rosa', 'blau', 'gelb', 'tuerkis'][typeof col === 'number' ? col : 0], x, y, 22);
schirm = (c, x, y, col) => setze(c, 'd/schirm_' + ['rot', 'blau', 'gelb', 'rosa'][typeof col === 'number' ? col : 0], x, y, 25);
palme = (c, x, y, s, t) => setze(c, 'd/palme' + (c === X ? (t / 380 | 0) % 8 : (t / 300 | 0) % 8) in MASSE ? 'd/palme' + (c === X ? (t / 380 | 0) % 8 : 0) : 'd/palme0', x, y, 38 * s);
krabbe = (c, x, y, t) => setze(c, 'd/krabbe' + (t / 130 | 0) % 4, x, y + 6, 17);
boot = (c, x, y) => setze(c, 'd/segel_rot', x, y, 28);

// ---------- Muschelplatz ----------
const platzBild = () => {
  if (!PLATZ_CV) {
    const n = Math.ceil(PLATZ_RAND * 2 * PLATZ_Q); PLATZ_CV = document.createElement('canvas'); PLATZ_CV.width = PLATZ_CV.height = n;
    const c = PLATZ_CV.getContext('2d'); c.setTransform(PLATZ_Q, 0, 0, PLATZ_Q, (PLATZ_RAND - IX) * PLATZ_Q, (PLATZ_RAND - IY) * PLATZ_Q);
    const R = PLATZ_R, kreis = (r, dy = 0) => { c.beginPath(); c.arc(IX, IY + dy, r, 0, 7); };
    c.fillStyle = WINTER ? 'rgba(80,110,170,.4)' : 'rgba(30,60,10,.35)'; kreis(R + 3, 5); c.fill(); c.fillStyle = '#b9925c'; kreis(R + 1, 1.5); c.fill();
    c.fillStyle = c.createPattern(BILDER.get('marmor'), 'repeat'); c.fillStyle.setTransform?.(new DOMMatrix([.33, 0, 0, .33, 0, 0])); kreis(R); c.fill();
    for (let i = 0; i < 24; i++) { if (i % 2) continue; c.fillStyle = 'rgba(214,176,120,.30)'; c.beginPath(); c.moveTo(IX, IY); c.arc(IX, IY, R - 14, i / 24 * 6.283, (i + 1) / 24 * 6.283); c.fill(); }
    for (const [r, w, f] of [[R - 6, 9, 'rgba(236,150,160,.75)'], [R - 12, 1.6, '#d9a23a'], [R - 1, 1.8, '#d9a23a'], [106, 2, '#d9a23a'], [101, 6, 'rgba(120,205,200,.6)']]) { c.strokeStyle = f; c.lineWidth = w; kreis(r); c.stroke(); }
    c.strokeStyle = 'rgba(120,90,50,.16)'; c.lineWidth = .8; for (let r = 60; r < R - 14; r += 21) { kreis(r); c.stroke(); } for (let i = 0; i < 48; i++) { const a = i / 48 * 6.283; c.beginPath(); c.moveTo(IX + Math.cos(a) * 60, IY + Math.sin(a) * 60); c.lineTo(IX + Math.cos(a) * (R - 14), IY + Math.sin(a) * (R - 14)); c.stroke(); }
    const D = []; for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283 + Math.PI / 8, x = IX + Math.cos(a) * (R - 26), y = IY + Math.sin(a) * (R - 26); D.push([y, () => { setze(c, 'd/busch', x, y + 4, 40); setze(c, 'd/blumen', x + 2, y + 9, 17); }]); const a2 = i / 8 * 6.283, lx = IX + Math.cos(a2) * (R - 22), ly = IY + Math.sin(a2) * (R - 22); D.push([ly, () => setze(c, 'd/laterne', lx, ly, 22)]); if (i % 2 && !(SILVESTER && i === 1)) D.push([y + 1, () => setze(c, 'd/bank', IX + Math.cos(a) * (R - 58), IY + Math.sin(a) * (R - 58), 22)]); }
    if (WINTER) for (const [dx, dy, n, u] of SILVESTER ? [[-84, 6, 'd/raketen', 50], [84, 6, 'd/raketen', 50], [0, 122, 'd/zahl', 36], [-98, 62, 'd/schwein', 36], [98, 62, 'd/blumen', 36]] : [[-84, 6, 'd/tanne', 58], [84, 6, 'd/tanne', 58], [-56, 62, 'd/schneemann', 30], [58, 62, 'd/blumen', 34]]) D.push([IY + dy, () => setze(c, n, IX + dx, IY + dy, u)]);
    D.sort((a, b) => a[0] - b[0]).forEach(d => d[1]());
  }
  return PLATZ_CV;
};
platzZeichnen = t => {
  if (!grundDa || !sichtbar(IX, IY, PLATZ_R + 30)) return;
  const da = PLATZ_CV; platzBild(); if (!da) KACHELN.clear();
  if (!bodenFertig || !da) ausschnitt(PLATZ_CV, { x: IX - PLATZ_RAND, y: IY - PLATZ_RAND, w: PLATZ_RAND * 2, h: PLATZ_RAND * 2 });   // sonst steckt der Platz schon in den Bodenkacheln
  setze(X, 'd/brunnen' + (t / 110 | 0) % 8, IX, IY + 16, 54) || setze(X, 'd/brunnen0', IX, IY + 16, 54);
};

// Freie Grundstücke: kleine Gärten, bis jemand einzieht (einmal vorgezeichnet, pro Bild nur ein Bild je Grundstück)
const GARTEN = {};
function gartenBild(art, gross) {
  const key = art + (gross ? 'g' : ''); if (GARTEN[key]) return GARTEN[key]; const w = gross ? 200 : 90, h = gross ? 130 : 88, cv = document.createElement('canvas'); cv.width = w * NAH; cv.height = h * NAH; const c = cv.getContext('2d'); c.setTransform(NAH, 0, 0, NAH, w / 2 * NAH, (h - 14) * NAH);
  const R = zufall(art * 77 + (gross ? 5 : 1)), D = [], dazu = (y, f) => D.push([y, f]), n = gross ? 9 : 3;
  for (let i = 0; i < n; i++) { const x = (R() - .5) * (w - 44), y = -R() * (h - 62), k = (i + art) % 6; dazu(y, () => k === 0 ? setze(c, 'd/baum', x, y, 17) : k === 1 ? setze(c, 'd/palme' + (art * 3 + i) % 8, x, y, 17) : k === 2 ? setze(c, 'd/blumen', x, y, 21) : k === 3 ? setze(c, 'd/busch', x, y, 27) : k === 4 ? setze(c, 'd/bank', x, y, 20) : setze(c, 'd/blumen', x, y, 16)); }
  if (gross && art % 2) dazu(-h * .3, () => WINTER ? setze(c, SILVESTER && art % 4 === 1 ? 'd/schwein' : 'd/schneemann', 0, -h * .3, 25) : setze(c, 'd/schirm_' + ['rosa', 'gelb', 'blau', 'rot'][art % 4], 0, -h * .3, 24));
  D.sort((a, b) => a[0] - b[0]).forEach(d => d[1]()); return GARTEN[key] = { cv, w, h };
}
let BELEGT = { n: 0, s: new Set(), g: new Set() };
function belegtPruefen() {
  if (kachelBild - BELEGT.n > 25 || !BELEGT.n) { const g = new Set(Object.values(S.villen || {})); for (let i = 0; i <= (S.fertig || []).length; i++) g.add(gebNr(i)); BELEGT = { n: kachelBild || 1, s: new Set(S.spieler.filter(p => S.villen?.[p.id] == null).map(p => p.platz)), g }; }
}
function gaertenZeichnen() {
  const mal = (pl, i, gross) => { if (!sichtbar(pl.x, pl.y - 20, gross ? 105 : 50)) return; const b = gartenBild(i * 7 % 8, gross); X.drawImage(b.cv, pl.x - b.w / 2, pl.y - b.h + 4, b.w, b.h); };
  for (let i = 0; i < ANZAHL; i++) if (!BELEGT.s.has(i)) mal(PLAETZE[i], i, false);
  GEB_PLAETZE.forEach((pl, i) => { if (pl.m <= K && !BELEGT.g.has(i)) mal(pl, i, true); });
}
const platzNur = platzZeichnen; platzZeichnen = t => { platzNur(t); if (grundDa && BASIS && bildVon('d/baum') && cam.z > .9) { belegtPruefen(); if (!bodenFertig) gaertenZeichnen(); } };
// Brunnenplatz und Gärten der freien Grundstücke werden gleich in die Bodenkacheln gemalt – kostet pro Bild nichts mehr.
// bodenSig: welche Grundstücke auf der Kachel frei sind. Ändert sich das, wird nur diese Kachel im Leerlauf erneuert.
const kachelGaerten = (x0, y0) => { const x1 = x0 + KACHEL_W, y1 = y0 + KACHEL_W, o = [], nimm = (pl, i, gross) => { const w = gross ? 100 : 45, h = gross ? 130 : 88; if (pl.x + w > x0 && pl.x - w < x1 && pl.y + 4 > y0 && pl.y - h + 4 < y1) o.push([pl, i, gross]); };
  for (let i = 0; i < ANZAHL; i++) if (!BELEGT.s.has(i)) nimm(PLAETZE[i], i, false); GEB_PLAETZE.forEach((pl, i) => { if (pl.m <= K && !BELEGT.g.has(i)) nimm(pl, i, true); }); return o; };
let SIGS = { n: -1, m: new Map() };
window.bodenSig = (x0, y0) => { if (!grundDa || !bildVon('d/baum')) return ''; if (!BELEGT.n) belegtPruefen(); if (SIGS.n !== BELEGT.n) SIGS = { n: BELEGT.n, m: new Map() }; const k = x0 + ',' + y0; let s = SIGS.m.get(k); if (s == null) SIGS.m.set(k, s = 'g' + kachelGaerten(x0, y0).map(g => (g[2] ? 'b' : '') + g[1]).join()); return s; };
window.bodenDazu = (b, x0, y0) => {
  if (!grundDa || !bildVon('d/baum')) return; if (!BELEGT.n) belegtPruefen();
  if (x0 < IX + PLATZ_RAND && x0 + KACHEL_W > IX - PLATZ_RAND && y0 < IY + PLATZ_RAND && y0 + KACHEL_W > IY - PLATZ_RAND) b.drawImage(platzBild(), IX - PLATZ_RAND, IY - PLATZ_RAND, PLATZ_RAND * 2, PLATZ_RAND * 2);
  kachelGaerten(x0, y0).forEach(([pl, i, gross]) => { const g = gartenBild(i * 7 % 8, gross); b.drawImage(g.cv, pl.x - g.w / 2, pl.y - g.h + 4, g.w, g.h); });
};

// ---------- Häuser ----------
const GEFAERBT = new Map();                                       // fertig gestrichene Häuser (Stufe + Farbe), höchstens 130
const hell = h => { const n = parseInt(h.slice(1), 16), f = v => Math.round(v + (255 - v) * .34); return `rgb(${f(n >> 16 & 255)},${f(n >> 8 & 255)},${f(n & 255)})`; };
function hausBild(st, farbe) {
  const key = st + farbe, da = GEFAERBT.get(key); if (da) { da.z = kachelBild; return da.cv; }
  const n = 'h/' + String(st).padStart(3, '0'), m = MASSE[n], b = m && bildVon(n); if (!b) return null;
  const w = m[0], h = m[1], cv = document.createElement('canvas'), f = document.createElement('canvas'); cv.width = f.width = w; cv.height = f.height = h;
  if (farbe.endsWith('!')) { streichen(cv, b, w, h, farbe.slice(0, -1)); return merken(key, cv); }
  const g = f.getContext('2d'); g.drawImage(b, w, 0, w, h, 0, 0, w, h); g.globalCompositeOperation = 'source-in'; g.fillStyle = hell(farbe); g.fillRect(0, 0, w, h);
  const c = cv.getContext('2d'); c.drawImage(b, 0, 0, w, h, 0, 0, w, h); c.globalCompositeOperation = 'multiply'; c.drawImage(f, 0, 0);
  return merken(key, cv);
}
function merken(key, cv) { GEFAERBT.set(key, { cv, z: kachelBild }); if (GEFAERBT.size > 130) { let alt = null; for (const [k, v] of GEFAERBT) if (!alt || v.z < alt[1]) alt = [k, v.z]; GEFAERBT.delete(alt[0]); } return cv; }
// Selbst gewählte Farbe („blau“ im Chat): Wände hell, Dach und Stoffe kräftig in der Farbe – man sieht sofort, was sich geändert hat. Einmal je Haus gerechnet.
function streichen(cv, b, w, h, farbe) {
  cv.width = w; cv.height = h; const c = cv.getContext('2d', { willReadFrequently: true }); c.drawImage(b, 0, 0, w, h, 0, 0, w, h);
  const d = c.getImageData(0, 0, w, h), q = d.data, n = parseInt(farbe.slice(1), 16), F = [n >> 16 & 255, n >> 8 & 255, n & 255], H = F.map(v => v + (255 - v) * .42), hist = new Float32Array(36);
  const farbton = (r, g, b, mx, mn) => { const s = mx - mn; return ((mx === r ? (g - b) / s : mx === g ? 2 + (b - r) / s : 4 + (r - g) / s) * 60 + 360) % 360; };
  c.clearRect(0, 0, w, h); c.drawImage(b, w, 0, w, h, 0, 0, w, h); const M = c.getImageData(0, 0, w, h).data;
  const frei = (t, s) => !(t > 65 && t < 196) && !(t > 18 && t < 58 && s < .8);          // Pflanzen, Wasser, Holz und Stroh bleiben, wie sie sind
  for (let i = 0; i < q.length; i += 16) { if (q[i + 3] < 200) continue; const mx = Math.max(q[i], q[i + 1], q[i + 2]), mn = Math.min(q[i], q[i + 1], q[i + 2]), s = (mx - mn) / (mx || 1); if (s < .4 || mx < 60) continue; const t = farbton(q[i], q[i + 1], q[i + 2], mx, mn); if (frei(t, s)) hist[t / 10 | 0] += s; }
  let top = 0, wert = 0; for (let k = 0; k < 36; k++) { const v = hist[(k + 35) % 36] + hist[k] + hist[(k + 1) % 36]; if (v > wert) { wert = v; top = k * 10 + 5; } }
  for (let i = 0; i < q.length; i += 4) {
    if (q[i + 3] < 120) continue; const mx = Math.max(q[i], q[i + 1], q[i + 2]), mn = Math.min(q[i], q[i + 1], q[i + 2]), s = (mx - mn) / (mx || 1);
    if (M[i + 3] > 128 && s >= .16) { const l = Math.min(1.2, mx / 190); for (let k = 0; k < 3; k++) q[i + k] = F[k] * l; }
    else if (WINTER && M[i + 3] < 90 && q[i + 2] === mx && mx > 125 && s < .42 && q[i + 1] >= q[i]) continue;   // Schnee bleibt weiß
    else if (s < .16 && mx > 120) { for (let k = 0; k < 3; k++) q[i + k] = q[i + k] * H[k] / 255; }
    else if (s > .32 && mx > 40) { const t = farbton(q[i], q[i + 1], q[i + 2], mx, mn), ab = Math.abs((t - top + 540) % 360 - 180); if (ab < 30 && frei(t, s)) { const l = Math.min(1.25, mx / 205), glanz = Math.max(0, .5 - s) * 160; for (let k = 0; k < 3; k++) q[i + k] = F[k] * l + glanz; } }
  }
  c.putImageData(d, 0, 0);
}
// Größe so, dass das Haus auf sein Grundstück passt
const HAUS_U = (pl, st = 0) => { const m = MASSE['h/' + String(bauStufe(st)).padStart(3, '0')], u = pl.insel ? 45 : pl.gross ? 45 : 34; if (!m) return u; const b = pl.insel ? 130 : pl.gross ? 150 : 84, h = pl.insel ? 150 : pl.gross ? 160 : 98; return Math.min(u, b * m[4] / m[0], h * m[4] / m[3]); };
const KLEIN = new Map();                                          // Häuser fertig verkleinert auf Bildschirmgröße, höchstens 160
function hausKlein(st, f, m, k) {
  const fk = k * NAH * Q0, w = Math.max(1, Math.round(m[0] * fk)), key = st + f + '|' + w, da = KLEIN.get(key); if (da) { da.z = kachelBild; return da.cv; }
  const roh = hausBild(st, f); if (!roh || fk >= 1) return roh;
  const cv = document.createElement('canvas'); cv.width = w; cv.height = Math.max(1, Math.round(m[1] * fk)); const g = cv.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(roh, 0, 0, cv.width, cv.height);
  KLEIN.set(key, { cv, z: kachelBild }); GEFAERBT.delete(st + f); if (KLEIN.size > 160) { let alt = null; for (const [q, v] of KLEIN) if (!alt || v.z < alt[1]) alt = [q, v.z]; KLEIN.delete(alt[0]); }
  return cv;
}
function hausSetzen(c, st, f, u) {                                // zeichnet Stufe st mit Fußpunkt (0,0); liefert die Höhe in Welt-Einheiten
  const m = MASSE['h/' + String(st).padStart(3, '0')]; if (!m) return 0; const k = u / m[4], cv = hausKlein(st, f, m, k); if (!cv) return -1;
  if (c === X && Math.abs(cam.z - NAH) < .004) {                    // Nah-Kamera: Bildpunkt auf Bildpunkt (scharf und schnell)
    const T = c.getTransform(); if (Math.abs(T.a - NAH * Q0) < .02 && Math.abs(T.d - T.a) < .001) { const x = Math.round(T.e - m[2] * k * T.a), y = Math.round(T.f - m[3] * k * T.d); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(cv, x, y); c.setTransform(T); return m[3] * k; }
  }
  c.drawImage(cv, -m[2] * k, -m[3] * k, m[0] * k, m[1] * k); return m[3] * k;
}
const hausHoehe = (st, u) => { const m = MASSE['h/' + String(Math.min(DORF - 1, st)).padStart(3, '0')]; return m ? m[3] * u / m[4] : 60; };
// Auf der eigenen Insel wechselt mit jeder Stufe auch das Schloss
const bauStufe = st => st < DORF ? st : DORF - 100 + (st - DORF) * 37 % 100;
haus = (p, pl, t, roh) => {
  if (pl.insel && pl.s !== 1 && !pl.fertig) { X.save(); X.translate(pl.x, pl.y); X.scale(pl.s, pl.s); X.translate(-pl.x, -pl.y); haus(p, { ...pl, fertig: true }, t, roh); X.restore(); return; }
  const sa = roh ? null : streich[p.id], sq = sa ? (t - sa.t) / STREICH_MS : 2;
  if (sa && sq >= 0 && sq < 1) return hausGestrichen(p, pl, t, sa, sq);
  if (sa && sq >= 1.3) delete streich[p.id];
  const c = X, fw = sa && sq < 0 ? sa.alt : p.farbe, f = fw ? fw + '!' : FARBEN[p.platz % FARBEN.length], u = HAUS_U(pl, p.stufe), a = p.anbauten || [], st = bauStufe(p.stufe);
  if (pl.insel) inselGrund(p, pl, t);
  const seit = pop[p.id] ? t - pop[p.id] : 9999, hops = seit < 700 ? 1 + Math.sin(seit / 700 * Math.PI) * .16 : 1, fy = pl.y - (pl.gross ? 24 : 9);
  if (a.includes('palme') && !pl.insel) palme(X, pl.x - pl.w * .40, fy - 6, pl.gross ? .62 : .44, t + p.platz * 500);
  c.save(); c.translate(pl.x, fy); c.scale(hops, hops);
  if (!(bau[p.id] && bauZeichnen(c, p, f, t, bau[p.id], u))) { if (hausSetzen(c, st, f, u) < 0 && st > 0) hausSetzen(c, st - 1, f, u); }
  c.restore();
  if (!pl.insel) {
    if (a.includes('garten')) setze(X, 'd/blumen', pl.x - pl.w * .30, pl.y + 8, 15);
    if (a.includes('laterne')) setze(X, 'd/laterne', pl.x + pl.w * .42, pl.y + 4, 18);
    if (a.includes('boot')) setze(X, 'd/surfbrett', pl.x + pl.w * .36, pl.y - 2, 13);
    if (a.includes('flagge')) setze(X, 'd/fahne', pl.x - pl.w * .43, pl.y + 2, 15);
  } else inselVorn(p, pl, t);
  if (cam.z >= 1.15 && !roh) SCHILDER.push({ p, pl });
};
bauZeichnen = (c, p, f, t, b, u = 34) => {
  const age = (t - b.t) / 1000, D = b.D, alt = b.alt < 0 ? -1 : bauStufe(b.alt), neu = bauStufe(b.neu);
  if (age < 0) { if (alt >= 0) hausSetzen(c, alt, f, u); return true; }
  if (age > D) { delete bau[p.id]; pop[p.id] = t; const pl = platzVon(p); if (pl) funken(pl, b.alt < 0 ? '✨' : '⭐', D > 3 ? 18 : 6); return false; }
  const hoch = hausHoehe(neu, u) + 6, start = .3, prog = Math.max(0, Math.min(1, (age - start) / (D - start - .5))), oben = 26 - prog * (hoch + 26);
  if (alt >= 0 && age < .5) { c.save(); c.globalAlpha = 1 - age / .5; c.scale(1, 1 - age * .5); hausSetzen(c, alt, f, u); c.restore(); }
  c.save(); c.beginPath(); c.rect(-140, oben, 280, hoch + 80); c.clip(); hausSetzen(c, neu, f, u); c.restore();
  const g = Math.min(1, age * 4, (D - age) * 3);
  if (g > 0) {                                                    // Bambusgerüst, Krabben-Bauarbeiter, Mischer
    c.save(); c.globalAlpha *= g; const br = Math.min(70, u * 1.15);
    if (D > 3) {
      for (const x of [-br, -br / 3, br / 3, br]) { const v = c.createLinearGradient(x - 1.7, 0, x + 1.7, 0); v.addColorStop(0, '#f0d58c'); v.addColorStop(1, '#a8803e'); c.fillStyle = v; c.fillRect(x - 1.7, -hoch, 3.4, hoch + 16); }
      for (let y = -4; y > -hoch; y -= 19) { c.fillStyle = '#d2ad63'; c.fillRect(-br - 4, y, br * 2 + 8, 2.6); c.fillStyle = 'rgba(80,50,15,.3)'; c.fillRect(-br - 4, y + 2.6, br * 2 + 8, 1); }
      setze(c, 'd/mischer' + (t / 140 & 1), br + 12, 14, 19); krabbe(c, -br / 3 + Math.sin(t * .002) * br * .5, Math.max(oben, -hoch) - 2, t);
    }
    krabbe(c, -br - 10, 8, t + 200); krabbe(c, br - 6, 16, t); c.restore();
  }
  for (let k = 0; k < 6; k++) { const ph = (age * 1.2 + k / 6) % 1; c.fillStyle = `rgba(250,235,195,${(1 - ph) * .6 * g})`; c.beginPath(); c.arc((k - 2.5) * u * .5, 14 - ph * 14, 5 + ph * 9, 0, 7); c.fill(); }
  return true;
};

// ---------- Eigene Insel vor der Küste ----------
// Grenze ist der Umriss der verhüllten LIVE-Insel auf muscheltal.de (vorlage.html: LV/lvCover, Verhältnis 1 : 0,82).
// Er umschließt die Haupt-Insel genau in der Höhe – Platz für eigene Inseln ist deshalb nur links und rechts, nie nach oben oder unten.
const huelleR = () => 2.16 * RY * K / (.82 * 2);
const inHuelle = (x, y) => { const r = huelleR(), dx = x - IX, dy = (y - (IY - .092 * r)) / .82, a = Math.atan2(dy, dx); return Math.hypot(dx, dy) < r * (1 + .1 * Math.sin(3 * a + 2.2) + .07 * Math.sin(5 * a + .7)); };
let INSEL_PLAETZE = { key: '', l: [] };
function inselPlaetze() {
  const n = Math.max(0, ...Object.values(S.inseln || {})) + 1, key = K + ':' + n; if (INSEL_PLAETZE.key === key) return INSEL_PLAETZE;
  let l = [], s = 1;
  for (s of [1, .88, .76, .66, .56, .48, .4, .33]) {                // werden es viele Inseln, rücken sie enger zusammen
    l = []; const hw = 178 * s, hh = 132 * s, r = huelleR(), rand8 = (x, y) => [[-hw, -hh], [0, -hh], [hw, -hh], [-hw, 0], [hw, 0], [-hw, hh], [0, hh], [hw, hh]].map(([a, b]) => [x + a, y + b]);
    for (const seite of [-1, 1]) for (let y = IY - r; y < IY + r; y += hh * 2) for (let x = 0; x < r * 1.2; x += 12) {
      const wx = IX + seite * x, ok = rand8(wx, y).every(([a, b]) => inHuelle(a, b) && !innen(a, b, K * 1.09)) && !innen(wx, y, K * 1.12); if (!ok) continue;
      l.push({ x: wx, y, s }); x += hw * 2 - 12;
    }
    if (l.length >= n) break;
  }
  l.sort((a, b) => Math.abs(a.y - IY) - Math.abs(b.y - IY) || a.x - b.x); return INSEL_PLAETZE = { key, l };
}
eigenInsel = p => {
  const nr = S.inseln?.[p.id]; if (nr == null || p.stufe < DORF) return null; const q = inselPlaetze().l[nr]; if (!q) return null;
  return { x: q.x, y: q.y, s: q.s, cx: q.x, cy: q.y, x0: q.x - 70 * q.s, y0: q.y - 50 * q.s, w: 140 * q.s, h: 100 * q.s, gross: true, insel: true };
};
// Ausbau: jede Stufe bringt etwas Neues, jede zehnte eine weitere Insel mit Gebäude (danach wechseln die Gebäude weiter)
const AUSBAU = [['steg', 62, 40, 24], ['palme', -62, 6, .62], ['blumen', -34, 30, 20], ['laterne', 30, 34, 20], ['schirm_rosa', -62, 34, 24], ['palme', 68, 2, .58], ['busch', 44, 16, 32], ['bank', -10, 40, 22], ['seestern', 6, 50, 13], ['fahne', -48, -12, 22], ['surfbrett', 74, 22, 14], ['blumen', 52, 28, 18], ['sandburg', -36, 48, 16], ['palme', -80, 18, .5], ['flamingo', 24, 46, 11], ['laterne', -28, 36, 20], ['handtuch_blau', -52, 44, 20], ['busch', -48, 12, 30], ['ball', 40, 44, 10], ['palme', 84, 16, .5]];
const NEBEN = [[-126, 58], [128, 62], [-134, -34], [134, -40], [-42, 98], [52, 100]];
const NEBENHAUS = [['d/turm', 26], ['h', 84], ['s/cafe', 28], ['h', 260], ['s/museum', 26], ['h', 310]];
function inselGrund(p, pl, t) {
  const l = p.stufe - DORF, z = Math.min(NEBEN.length, l / 10 | 0), g = l < 5 ? 1 : 2, m = MASSE['i/i' + g], b = bildVon('i/i' + g), s = 1 / NAH * (g === 1 ? 1.12 : 1.02);
  for (let k = 0; k < z; k++) {
    const [dx, dy] = NEBEN[k], n = 'i/i' + (3 + k % 2), nm = MASSE[n], nb = bildVon(n); if (nb) X.drawImage(nb, pl.x + dx - nm[0] * s / 2, pl.y + dy - nm[1] * s / 2, nm[0] * s, nm[1] * s);
  }
  if (b) X.drawImage(b, pl.x - m[0] * s / 2, pl.y - m[1] * s / 2, m[0] * s, m[1] * s);
  for (let k = 0; k < z; k++) {
    const [dx, dy] = NEBEN[k], runde = Math.max(0, (l - 60) / 10 | 0), [n, u] = NEBENHAUS[(k + runde) % NEBENHAUS.length]; if (dy > 90) continue; nebenhaus(p, pl, dx, dy, n, u, k + runde);
  }
}
function nebenhaus(p, pl, dx, dy, n, u, k) {
  if (n === 'h') { X.save(); X.translate(pl.x + dx, pl.y + dy); hausSetzen(X, (u + k * 41) % 400, p.farbe || FARBEN[(p.platz + k) % FARBEN.length], 22); X.restore(); } else setze(X, n, pl.x + dx, pl.y + dy, u * .82);
  setze(X, 'd/palme0', pl.x + dx - 24, pl.y + dy + 6, 14);
}
function inselVorn(p, pl, t) {
  const l = p.stufe - DORF;
  AUSBAU.slice(0, l).filter(a => a[2] > -20).sort((a, b) => a[2] - b[2]).forEach(([n, dx, dy, u], i) => n === 'palme' ? palme(X, pl.x + dx, pl.y + dy, u, t + i * 700) : setze(X, 'd/' + n, pl.x + dx, pl.y + dy, u));
  const z = Math.min(NEBEN.length, l / 10 | 0), runde = Math.max(0, (l - 60) / 10 | 0);
  for (let k = 0; k < z; k++) if (NEBEN[k][1] > 90) { const [n, u] = NEBENHAUS[(k + runde) % NEBENHAUS.length]; nebenhaus(p, pl, ...NEBEN[k], n, u, k + runde); }
  if (z > 0) setze(X, 'd/bruecke_b1', pl.x - 92, pl.y + 46, 17); if (z > 1) setze(X, 'd/bruecke_b2', pl.x + 95, pl.y + 50, 17);
  setze(X, 'd/segel_' + ['rot', 'blau', 'gelb', 'tuerkis'][p.platz % 4], pl.x + 118 + Math.sin(t * .0004 + p.platz) * 10, pl.y + 18 + Math.sin(t * .002) * 1.5, 22);
}

// ---------- Stadtgebäude und Baustelle ----------
gebaeude = (c, id, t) => {
  const n = 's/' + (MASSE['s/' + id] ? id : 'rathaus'), m = MASSE[n], g = GEB[id] || GEB.rathaus;
  c.fillStyle = 'rgba(214,190,140,.55)'; c.beginPath(); c.roundRect(-70, -44, 140, 62, 9); c.fill();
  palme(c, -64, -22, .5, t); setze(c, n, 0, -8, 47); palme(c, 66, 2, .48, t + 700); setze(c, 'd/blumen', -54, 14, 17);
  c.font = schrift(900, 11); const w = c.measureText(g.schild).width + 18;
  neun(c, 'k_' + lack(g.akzent), -w / 2 - 2, 9.5, w + 4, 19);
  c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.fillText(g.schild, 0, 22.6);
};
baustelle = (c, prozent, name, t) => {
  c.fillStyle = 'rgba(214,180,120,.75)'; c.beginPath(); c.roundRect(-72, -48, 144, 66, 9); c.fill();
  const id = S.projekt?.id, n = MASSE['s/' + id] ? 's/' + id : 's/rathaus', m = MASSE[n], hoch = m ? m[3] * 47 / m[4] : 90, oben = 22 - prozent * (hoch + 24);
  setze(c, n, 0, -8, 47, false, .22); c.save(); c.beginPath(); c.rect(-120, oben - 8, 240, 200); c.clip(); setze(c, n, 0, -8, 47); c.restore();
  c.fillStyle = '#d2ad63'; for (const x of [-56, -20, 20, 56]) c.fillRect(x - 1.6, -hoch * .9, 3.2, hoch * .9 + 12); for (let y = -6; y > -hoch * .9; y -= 20) c.fillRect(-60, y, 120, 2.6);
  setze(c, 'd/kran' + (Math.sin(t * .0006) * 2 + 2 | 0) % 4, 62, -6, 38); setze(c, 'd/mischer' + (t / 160 & 1), -64, 12, 24);
  krabbe(c, -20 + Math.sin(t * .0025) * 30, oben - 8, t); krabbe(c, ((t * .02) % 130) - 65, 12, t + 400); krabbe(c, 40, 8, t + 200);
  for (let k = 0; k < 3; k++) { const ph = (t * .0008 + k / 3) % 1; c.fillStyle = `rgba(250,235,195,${(1 - ph) * .5})`; c.beginPath(); c.arc(-30 + k * 30, 4 - ph * 18, 5 + ph * 8, 0, 7); c.fill(); }
  c.font = schrift(900, 11); const st = `${name} · ${Math.floor(prozent * 100)} %`, w = c.measureText(st).width + 20;
  neun(c, 'n_gold', -w / 2 - 2, 10.5, w + 4, 20); c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.fillText(st, 0, 24.5);
};

// ---------- Leben ----------
figur = (x, y, f, t, laufen, jogger) => {
  const k = f.bildNr ??= Math.abs(Math.round((f.spur ?? f.a) * 97)) % 6, r = (f.dir ?? (f.tempo > 0 ? 1 : -1)) < 0 ? 0 : 1;
  setze(X, `d/p${k}${r}${laufen ? (t / (jogger ? 90 : 150) | 0) % 4 : 0}`, x, y, jogger ? 21 : 22);
};
meerLeben = t => {
  for (let i = 0; i < 5; i++) {
    const s = i % 2 ? 1 : -1, a = i * 1.26 + t * .000025 * s, r = rand(a) * K * (1.085 + (i % 3) * .008), x = IX + Math.cos(a) * RX * r, y = IY + Math.sin(a) * RY * r;
    if (!sichtbar(x, y, 70)) continue; setze(X, 'd/segel_' + ['rot', 'blau', 'gelb', 'tuerkis', 'rot'][i], x, y + Math.sin(t * .002 + i) * 1.5, 30, -Math.sin(a) * s < 0);
  }
};
function moeweSetzen(x, y, u, t, i, links) { setze(X, 'd/moewe' + ((t / 85 | 0) + i * 2) % 6, x, y, u, links); }
moewen = t => { for (let i = 0; i < 4; i++) { const p = (t * .00003 + i * .27) % 1, x = IX - RX * K * 1.3 + p * RX * K * 2.6, y = IY - RY * K * .9 + i * 160 + Math.sin(t * .001 + i) * 30; if (sichtbar(x, y, 40)) moeweSetzen(x, y, 24, t, i); } };

// ---------- Symbole statt Emojis (überall, auch in Texten) ----------
var SYMBOL = { '🪙': 'taler', '🐚': 'muschel', '❤': 'herz', '💖': 'herz', '💗': 'herz', '⭐': 'stern', '🌟': 'stern', '✨': 'funke', '⚡': 'blitz', '🏆': 'pokal', '💰': 'truhe', '🧰': 'truhe', '🎁': 'geschenk', '🎈': 'ballon_rot', '🔨': 'hammer', '🥥': 'kokos', '🍦': 'eis', '🍨': 'eis', '🦀': 'krabbe0', '🐢': 'schildkroete0', '🐠': 'fisch0', '🐟': 'fischb0', '🌺': 'blume1', '🌸': 'blume2', '🌼': 'blume3', '🌷': 'blume4', '👑': 'krone', '⏱': 'uhr', '⏳': 'uhr', '🎨': 'farbrolle', '🗳': 'wahlurne', '🫧': 'blase', '🍹': 'cocktail', '⛵': 'segel_rot', '🏄': 'surfbrett', '🌴': 'palme0', '☀': 'sonne', '🌙': 'mond', '🌈': 'regenbogen', '⚓': 'anker', '🍍': 'ananas', '🥭': 'mango', '🏰': 'h/420', '🏐': 'ball', '💎': 'diamant', '🎲': 'wuerfel', '🍉': 'melone', '🐦': 'moewe1', '🦜': 'moewe1', '🏖': 'schirm_rosa', '🏝': 'inselchen', '🚤': 'yacht', '🛥': 'yacht', '✈': 'flugzeug0', '🏠': 'h/126', '🏡': 'h/205', '⛺': 'h/000', '🏕': 'h/012', '🗼': 'turm', '🏗': 'helm', '🚧': 'helm', '🌊': 'welle', '🎡': 'sonne', '🏴': 'piraten', '🔴': 'ballon_rot', '🔵': 'ballon_blau', '🟢': 'ballon_gruen', '⛲': 'brunnen0', '📖': 'buch', '✉': 'brief', '🌠': 'stern' };
for (const k in SYMBOL) { if (!SYMBOL[k].includes('/')) SYMBOL[k] = 'd/' + SYMBOL[k]; if (!MASSE[SYMBOL[k]]) delete SYMBOL[k]; }
const SYM_RE = new RegExp('(' + Object.keys(SYMBOL).join('|') + ')\\uFE0F?', 'u'), SYM_RG = new RegExp(SYM_RE.source, 'gu');
{
  const P = CanvasRenderingContext2D.prototype, fill = P.fillText, stroke = P.strokeText;
  const teile = (c, t, x) => {                                    // Text in Wörter und Symbole zerlegen, Positionen wie im Original
    const al = c.textAlign, out = []; let ges = 0, i = 0; SYM_RG.lastIndex = 0; let m;
    const gr = parseFloat((/([\d.]+)px/.exec(c.font) || [0, 20])[1]);
    const dazu = (s, sym) => { const w = sym ? gr * 1.22 : c.measureText(s).width; out.push([s, ges, w, sym]); ges += w; };
    while ((m = SYM_RG.exec(t))) { if (m.index > i) dazu(t.slice(i, m.index)); dazu(m[0], SYMBOL[m[1]]); i = m.index + m[0].length; }
    if (i < t.length) dazu(t.slice(i).replace(/^\uFE0F/, '')); const x0 = al === 'center' ? x - ges / 2 : al === 'right' ? x - ges : x; return { out, x0, gr };
  };
  const mach = (alt, malt) => function (t, x, y, w) {
    t = String(t); if (!SYM_RE.test(t)) return w == null ? alt.call(this, t, x, y) : alt.call(this, t, x, y, w);
    const { out, x0, gr } = teile(this, t, x), al = this.textAlign, bl = this.textBaseline, my = bl === 'middle' ? y : bl === 'top' ? y + gr * .5 : y - gr * .36; this.textAlign = 'left';
    for (const [s, p, b, sym] of out) if (!sym) alt.call(this, s, x0 + p, y); else if (malt) { if (!mittigBreit(this, sym, x0 + p + b / 2, my, gr * 1.16)) alt.call(this, s, x0 + p, y); }
    this.textAlign = al;
  };
  P.fillText = mach(fill, true); P.strokeText = mach(stroke, false);
}
function mittigBreit(c, n, x, y, g) {
  const m = MASSE[n], b = bildVon(n); if (!b) return false; const haus = n[0] === 'h', w = m[0], h = m[1], k = g / Math.max(w, h);
  if (haus) c.drawImage(b, 0, 0, w, h, x - w * k / 2, y - h * k / 2, w * k, h * k); else c.drawImage(b, x - w * k / 2, y - h * k / 2, w * k, h * k); return true;
}

// ---------- Karten und Schrift im weichen 3D-Stil ----------
// Tafeln, Knöpfe und Schilder sind fertig beleuchtete Bilder (tools/bau/tafeln.py), neunteilig gedehnt und je Größe einmal zusammengesetzt.
const TB = window.TAFELN || {}, SATZ = new Map();
function neun(c, n, x, y, w, h) {                                  // n in Größe w×h; Schatten ragt über den Rand hinaus
  const b = bildVon('u/' + n), m = TB[n]; if (!b || !m) return false; const [W0, H0, e0, r] = m, k = Math.min(1, (h / 2 + r) / e0, (w / 2 + r) / e0), e = e0 * k; x -= r * k; y -= r * k; w += 2 * r * k; h += 2 * r * k;
  const sx = [0, e0, W0 - e0, W0], sy = [0, e0, H0 - e0, H0], dx = [x, x + e, x + w - e, x + w], dy = [y, y + e, y + h - e, y + h];
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const dw = dx[i + 1] - dx[i], dh = dy[j + 1] - dy[j]; if (dw > .2 && dh > .2) c.drawImage(b, sx[i], sy[j], sx[i + 1] - sx[i], sy[j + 1] - sy[j], dx[i], dy[j], dw + (i < 2 ? .4 : 0), dh + (j < 2 ? .4 : 0)); } return true;
}
function teil(n, x, y, w, h) {                                     // zusammengesetzt merken: danach nur noch ein Bild pro Einblendung
  w = Math.round(w); h = Math.round(h); const key = n + '|' + w + '|' + h; let s = SATZ.get(key);
  if (!s) { if (!bildVon('u/' + n)) return false; const R0 = 34, cv = document.createElement('canvas'); cv.width = Math.ceil((w + 2 * R0) * Q0); cv.height = Math.ceil((h + 2 * R0) * Q0); const c = cv.getContext('2d'); c.setTransform(Q0, 0, 0, Q0, 0, 0); neun(c, n, R0, R0, w, h); s = { cv, w: cv.width / Q0, h: cv.height / Q0 }; }
  else SATZ.delete(key); SATZ.set(key, s); if (SATZ.size > 90) SATZ.delete(SATZ.keys().next().value); X.drawImage(s.cv, x - 34, y - 34, s.w, s.h); return true;
}
const LACK = { weiss: [255, 244, 222], pink: [255, 92, 152], orange: [255, 145, 48], tuerkis: [47, 179, 160], gruen: [84, 180, 87], lila: [154, 98, 224], gold: [255, 206, 58], blau: [61, 147, 234], braun: [138, 90, 43], rot: [232, 67, 60], gelb: [255, 227, 110], rosa: [255, 160, 196], mint: [127, 224, 200], silber: [174, 188, 205], dunkel: [42, 27, 38] }, LACKN = {};
function lack(f) {                                                 // beliebige Farbe → nächster Lack
  if (LACKN[f]) return LACKN[f]; let r = [255, 255, 255]; const h = /^#(..)(..)(..)$/.exec(f), g = /rgba?\((\d+)\D+(\d+)\D+(\d+)/.exec(f), k = /^#(.)(.)(.)$/.exec(f);
  if (h) r = h.slice(1).map(v => parseInt(v, 16)); else if (k) r = k.slice(1).map(v => parseInt(v + v, 16)); else if (g) r = g.slice(1).map(Number);
  let b = 'weiss', d = 1e9; for (const [n, c] of Object.entries(LACK)) { const q = Math.hypot(c[0] - r[0], c[1] - r[1], c[2] - r[2]); if (q < d) { d = q; b = n; } } return LACKN[f] = b;
}
karte = (x, y, w, h, fill, r = 999) => {
  if (teil((h < 62 ? 'k_' : 't_') + lack(fill), x, y, w, h)) return;
  r = Math.min(r, h / 2, w / 2); X.fillStyle = fill; rr(x, y, w, h, r); X.fill(); X.lineWidth = 5; X.strokeStyle = '#7c4b22'; X.stroke();
};
const RAND_SYM = /^((?:\p{Extended_Pictographic}|\p{Regional_Indicator})[\u{1F3FB}-\u{1F3FF}\u200d\ufe0f\p{Extended_Pictographic}]*)\s*/u;
const trenne = s => { const m = RAND_SYM.exec(s || ''); return m ? [m[1], s.slice(m[0].length)] : ['', s || '']; };
function symbol(s, x, y, g) { if (!s) return; X.font = `${g}px ${FONT}`; X.textAlign = 'center'; X.textBaseline = 'middle'; X.fillStyle = '#fff'; X.fillText(s, x, y); }
function knopf(farbe, x, y, d) { const b = bildVon('u/r_' + farbe); if (b) X.drawImage(b, x - d * .6, y - d * .6 + d * .02, d * 1.2, d * 1.2); }
function balkenBild(x, y, w, h, f, farbe) { teil('rinne', x, y, w, h); if (f > 0) teil('k_' + lack(farbe), x + 4, y + 4, Math.max(h - 8, (w - 8) * Math.min(1, f)), h - 8); }

// ---------- Spieltafel: Titel, Aufgabe und Antwort-Knöpfe ----------
let BALKEN = {};
const BUNT = ['#ff5c98', '#3d93ea', '#ffc62e', '#54b457', '#9a62e0', '#ff9130'];
function antwortKnopf(b, i, yy, h, max, nr) {                      // großer Knopf: runde Plakette mit Nummer/Symbol, Füllstand, Zahl
  let [sym, name] = trenne(b.name); const m = /^([1-9A-D])\s+(?=\S)/.exec(name); let zeichen = ''; if (m) { zeichen = m[1]; name = name.slice(m[0].length); }
  const f = Math.min(1, b.wert / b.max), key = nr + '|' + i, w0 = BALKEN[key] ?? 0, wert = BALKEN[key] = Math.abs(f - w0) < .004 ? f : w0 + (f - w0) * .35, vorn = b.wert > 0 && b.wert >= max;
  teil('k_weiss', SL + 24, yy, SB - 48, h); if (wert > .001) teil('k_' + lack(b.farbe).replace('braun', 'orange'), SL + 29, yy + 4, Math.max(h - 6, (SB - 58) * wert), h - 9);
  const d = h + 8, kx = SL + 24 + h / 2; knopf(zeichen ? 'gold' : 'weiss', kx, yy + h / 2, d); let tx = SL + 24 + h + 20;
  if (zeichen) { text(zeichen, kx, yy + h / 2, 32, INK, 'center', 900); if (sym) { symbol(sym, tx + 14, yy + h / 2, 32); tx += 40; } } else if (sym) symbol(sym, kx, yy + h / 2, 34);
  const zahlen = b.max > b.wert && b.max > Math.max(1, max) ? `${b.wert.toLocaleString('de-DE')} / ${b.max.toLocaleString('de-DE')}` : b.wert.toLocaleString('de-DE');
  X.font = schrift(900, 27); const zw = Math.max(58, X.measureText(zahlen).width + 30); teil(vorn ? 'k_gold' : 'k_weiss', SR - 34 - zw, yy + 8, zw, h - 17); text(zahlen, SR - 34 - zw / 2, yy + h / 2 - 1, 27, INK, 'center', 900);
  text(name, tx, yy + h / 2, 29, INK, 'left', 900, SR - 48 - zw - tx);
}
// Spielfelder als Reihe großer Knöpfe (Buchstaben, Zahlen, Bilder)
function kachelMass(k) { const n = k.spalten || k.l.length, q = Math.min(k.l.length <= 3 ? 250 : 124, (SB - 50) / n), h = k.l.length <= 3 ? 84 : Math.min(100, Math.max(74, q - 8)); return { q, h }; }
function kachelReihe(y, k) {
  const { q, h } = kachelMass(k), n = k.l.length, x0 = 540 - n * q / 2;
  k.l.forEach((c, i) => { const f = lack(c.f || '#ffffff'), hell = ['gelb', 'weiss', 'gold', 'mint', 'silber'].includes(f), x = x0 + i * q, m = x + q / 2, lang = c.s.length > 2; teil('k_' + f, x + 4, y, q - 8, h);
    if (!c.s) return; const my = y + h / 2 - (c.k ? 13 : 2), g = lang ? 36 : Math.min(54, h * .58); if (SYM_RE.test(c.s)) symbol(c.s, m, my, g); else text(c.s, m, my, g, hell ? INK : '#fff', 'center', 900, q - 22);
    if (c.k) text(c.k, m, y + h - 24, 23, hell ? INK : '#fff', 'center', 900, q - 22); });
}
eventPanel = (t, y) => {
  const e = S.event, r = S.ergebnis, KH = 70, AH = 56, AZ = 66;
  if (e) {
    const zeilen = umbrechen(e.text, 32, 800, SB - 70, 2), bal = e.balken || [], pzl = e.preis ? umbrechen(e.preis, 25, 800, SB - 130, 2) : [], y1 = y + 34, yt = y1 + 74, tEnde = yt + zeilen.length * 40, pz = pzl.length ? pzl.length * 30 + 4 : 0, unten = tEnde - 10 + pz;
    const hoch = unten - y1 + (e.kacheln ? kachelMass(e.kacheln).h + 20 : e.rennen ? 20 + 36 * e.rennen.length : e.rad ? 222 : e.regenbogen ? 76 : bal.length ? bal.length * AZ + 18 : 24);
    teil('t_weiss', SL, y1, SB, hoch);
    teil('t_pink', SL + 6, y - 4, SB - 12, KH); knopf('weiss', SL + 50, y + 31, 84); symbol(e.icon, SL + 50, y + 31, 50);
    text(e.titel, SL + 106, y + 31, 37, '#fff', 'left', 900, SB - (e.faktor > 1 ? 360 : 290)); if (e.faktor > 1) text(`×${e.faktor}`, SR - 200, y + 31, 34, GELB, 'right', 900);
    teil(e.rest <= 10 ? 'k_gold' : 'k_weiss', SR - 176, y + 7, 154, 48); symbol('⏱', SR - 148, y + 30, 32); text(zeit(e.rest), SR - 86, y + 30, 31, e.rest <= 10 ? '#c0271f' : INK, 'center', 900, 90);
    zeilen.forEach((z, i) => text(z, 540, yt + i * 40, 32, INK, 'center', 800, SB - 60));
    if (pzl.length) { const by = tEnde - 18; pzl.forEach((z, i) => { text(z, 540 + 16, by + 12 + i * 30, 25, '#8a4f16', 'center', 800, SB - 130); if (!i) { X.font = schrift(800, 25); symbol('🏆', 540 - X.measureText(z).width / 2 - 8, by + 11, 30); } }); }
    X.fillStyle = 'rgba(120,70,30,.18)'; const zb = (SB - 90) * Math.max(0, Math.min(1, e.rest / e.dauer)); rr(SL + 45, y + KH + 1, SB - 90, 7, 3.5); X.fill(); X.fillStyle = e.rest <= 10 ? '#ee4a42' : '#ffc62e'; if (zb > 7) { rr(SL + 45, y + KH + 1, zb, 7, 3.5); X.fill(); }
    if (BALKEN.id !== e.id) BALKEN = { id: e.id }; const max = Math.max(0, ...bal.map(b => b.wert)); bal.forEach((b, i) => antwortKnopf(b, i, unten + i * AZ, AH, max, e.id));
    if (e.kacheln) kachelReihe(unten, e.kacheln);
    if (e.rennen) krabbenRennen(t, unten, e.rennen);
    if (e.rad) gluecksRad(t, unten + 4, e);
    if (e.regenbogen) { const fb = ['#ee4a42', '#ff9130', '#ffc62e', '#54b457', '#3d93ea', '#9a62e0'], n = e.regenbogen.length, q = 66, x0 = 540 - (n - 1) * q / 2 * 1.3; e.regenbogen.forEach((an, i) => { const x = x0 + i * q * 1.3; teil('rinne', x - 36, unten, 72, 52); if (an) teil('k_' + lack(fb[i]), x - 33, unten + 3, 66, 45); }); }
    return y1 + hoch;
  }
  if (r) {
    const zl = umbrechen(r.text, 33, 900, SB - 80, 2), h = 62 + zl.length * 42 + (r.gewinner ? 62 : 14), y1 = y + 34; teil(r.gut ? 't_gelb' : 't_weiss', SL, y1, SB, h);
    teil(r.gut ? 't_gold' : 't_braun', SL + 90, y - 4, SB - 180, 66); knopf('weiss', SL + 118, y + 29, 82); symbol(r.icon, SL + 118, y + 29, 48); text(r.titel, 562, y + 29, 34, r.gut ? INK : '#fff', 'center', 900, SB - 330);
    zl.forEach((z, i) => text(z, 540, y1 + 60 + i * 42, 33, INK, 'center', 900, SB - 70));
    if (r.gewinner) { const yy = y1 + 46 + zl.length * 42; teil('k_pink', SL + 40, yy, SB - 80, 50); text(r.gewinner, 540, yy + 24, 28, '#fff', 'center', 900, SB - 130); }
    return y1 + h;
  }
  return null;
};
// Einblendung: Lackschild mit großem Symbol in der Plakette
bannerZeichnen = (b, age, k) => {
  const [sym, oben] = trenne(b.oben), hell = ['gelb', 'weiss', 'gold', 'mint', 'silber'].includes(lack(b.farbe)), f = hell ? INK : '#fff', pop = age < .4 ? 1 + Math.sin(age / .4 * Math.PI) * .05 : 1, tx = sym ? 66 : 0, tw = SB - (sym ? 210 : 70);
  X.save(); X.globalAlpha = k; X.translate(540, KOPF_UNTEN + 210); X.scale((.85 + .15 * k) * pop, (.85 + .15 * k) * pop); teil('t_' + lack(b.farbe), -SB / 2, -66, SB, 132);
  if (sym) { knopf('weiss', -SB / 2 + 84, -2, 108); symbol(sym, -SB / 2 + 84, -2, 66); }
  text(oben, tx, -23, 42, f, 'center', 900, tw); text(b.unten, tx, 28, 30, f, 'center', 800, tw); X.restore();
};
schild = (x, y, oben, unten, farbe, a, w = 620) => {
  w = Math.min(w, SB); X.save(); X.globalAlpha = Math.max(0, a); X.translate(Math.max(SL + w / 2, Math.min(SR - w / 2, x)), y); teil('t_' + lack(farbe), -w / 2, -56, w, 112);
  const [sym, u] = trenne(unten); text(oben, 0, -18, 36, '#fff', 'center', 900, w - 60); text(sym ? `${sym} ${u}` : u, 0, 27, 27, '#fff', 'center', 800, w - 60); X.restore();
};
willkommenPopup = (b, age, k) => {
  const pop = age < .35 ? 1 + Math.sin(age / .35 * Math.PI) * .06 : 1, w = SB, h = 190, ix = -w / 2 + 96;
  X.save(); X.globalAlpha = k; X.translate(540, KOPF_UNTEN + 226); X.scale((.85 + .15 * k) * pop, (.85 + .15 * k) * pop); teil('t_blau', -w / 2, -h / 2, w, h); knopf('weiss', ix, -2, 138);
  if (b.bild && b.bild.complete && b.bild.naturalWidth) { X.save(); X.beginPath(); X.arc(ix, -5, 53, 0, 7); X.clip(); X.drawImage(b.bild, ix - 53, -58, 106, 106); X.restore(); } else symbol('🏠', ix, -4, 84);
  const tx = -w / 2 + 182, tw = w - 222; text('Neu in Muschel-Tal!', tx, -52, 30, GELB, 'left', 900, tw); text(b.name, tx, 0, 48, '#fff', 'left', 900, tw); text('ist eingezogen – vielen Dank!', tx, 50, 27, '#fff', 'left', 800, tw);
  [[w / 2 - 24, -h / 2 + 10, 62, .3], [-w / 2 + 20, h / 2 - 12, 48, -.5]].forEach(([x, y, g, d]) => mittig(X, 'd/muschel', x, y, g, d)); X.restore();
};
window.dankePopup = (b, age, k) => {
  const pop = 1 + (age < .5 ? Math.sin(age / .5 * Math.PI) * .1 : Math.sin(age * 5) * .014), w = SB, h = 230;
  X.save(); X.globalAlpha = k; X.translate(540, KOPF_UNTEN + 245); X.scale((.8 + .2 * k) * pop, (.8 + .2 * k) * pop); teil('t_gelb', -w / 2, -h / 2, w, h);
  for (const v of [-1, 1]) { X.save(); X.translate(v * (w / 2 - 88), 0); X.rotate(v * Math.sin(age * 4) * .16); const g = 1 + Math.sin(age * 7) * .07; X.scale(g, g); symbol('💖', 0, 0, 112); X.restore(); }
  text('Tausend Dank!', 0, -58, 56, '#b3245a', 'center', 900, w - 330); text(b.name, 0, 8, 50, INK, 'center', 900, w - 330); text('Du bist der Wahnsinn!', 0, 64, 30, INK, 'center', 800, w - 330);
  for (const [x, y, g, d] of [[w / 2 - 24, -h / 2 + 10, 70, .3], [-w / 2 + 24, -h / 2 + 10, 70, -.3], [w / 2 - 20, h / 2 - 12, 50, .5], [-w / 2 + 20, h / 2 - 12, 50, -.5]]) mittig(X, 'd/muschel', x, y, g, d); X.restore();
};
// Namensschilder: je Name einmal vorgezeichnet, pro Bild nur eingesetzt
const NAMEN = new Map();
function namenBild(key, w, h, mal) { let s = NAMEN.get(key); if (s) { NAMEN.delete(key); NAMEN.set(key, s); return s; } if (!bildVon('u/n_weiss') || !bildVon('u/n_gold') || !bildVon('u/k_dunkel')) return null; const R0 = 12, cv = document.createElement('canvas'); cv.width = Math.ceil((w + 2 * R0) * Q0); cv.height = Math.ceil((h + 2 * R0) * Q0); const e = X; X = cv.getContext('2d'); X.setTransform(Q0, 0, 0, Q0, R0 * Q0, R0 * Q0); mal(); X = e; s = { cv, w: cv.width / Q0, h: cv.height / Q0 }; NAMEN.set(key, s); if (NAMEN.size > 160) NAMEN.delete(NAMEN.keys().next().value); return s; }
window.tafelnLeeren = () => { KLEIN.clear(); SATZ.clear(); NAMEN.clear(); };
const setzeSchild = (s, x, y) => { if (s) X.drawImage(s.cv, Math.round((x - 12) * Q0) / Q0, Math.round((y - 12) * Q0) / Q0, s.w, s.h); };
schilderZeichnen = t => {
  X.setTransform(Q0, 0, 0, Q0, 0, 0); const liste = SCHILDER.splice(0);
  for (const [nr, name] of Object.entries(S.jobs || {})) { const gp = GP(+nr); if (!gp || !name) continue; const sx = 540 + (gp.x - cam.x) * cam.z, sy = MITTE_Y + (gp.y - 118 - cam.y) * cam.z; if (sx < -200 || sx > W + 200 || sy < KOPF_UNTEN || sy > H) continue; X.font = schrift(900, 23); const w = Math.min(260, X.measureText(name).width) + 64, h = 44; setzeSchild(namenBild('j' + name, w, h, () => { neun(X, 'n_gold', 0, 0, w, h); symbol('💼', 26, h / 2 - 1, 26); text(name, 46, h / 2 - 1, 23, INK, 'left', 900, 260); }), sx - w / 2, sy); }
  for (const { p, pl } of liste) {
    const sx = 540 + (pl.x - cam.x) * cam.z, sy = MITTE_Y + (pl.y + 20 - cam.y) * cam.z; if (sy < KOPF_UNTEN - 10 || sy > H + 40 || sx < -220 || sx > W + 220) continue; const maxW = Math.round(Math.max(170, pl.w * cam.z + 70)), f = p.farbe || FARBEN[p.platz % FARBEN.length], key = 'h' + p.name + '|' + f + '|' + maxW; let s = NAMEN.get(key);
    if (!s) { let fs = 28; X.font = schrift(900, fs); while (X.measureText(p.name).width > maxW - 58 && fs > 18) X.font = schrift(900, --fs); const w = Math.min(maxW, X.measureText(p.name).width + 58), h = fs + 22; s = namenBild(key, w, h, () => { neun(X, 'n_weiss', 0, 0, w, h); const cx = 25, cy = h / 2 - 1, haus = () => { X.beginPath(); X.moveTo(cx - 12, cy); X.lineTo(cx, cy - 11); X.lineTo(cx + 12, cy); X.lineTo(cx + 8, cy); X.lineTo(cx + 8, cy + 9); X.lineTo(cx - 8, cy + 9); X.lineTo(cx - 8, cy); X.closePath(); }; X.fillStyle = 'rgba(70,35,10,.35)'; X.save(); X.translate(1, 2.5); haus(); X.fill(); X.restore(); const g = X.createLinearGradient(0, cy - 11, 0, cy + 9); g.addColorStop(0, mix(f, 1.25)); g.addColorStop(1, mix(f, .8)); X.fillStyle = g; haus(); X.fill(); text(p.name, 43, cy, fs, INK, 'left', 900, w - 54); }); if (s) s.b = w; }
    if (s) {
      setzeSchild(s, sx - s.b / 2, sy); const n = (p.muscheln || 0).toLocaleString('de-DE'), k = 't' + n; let m = NAMEN.get(k);   // Kontostand als eigenes kleines Schild (gleiche Zahl = gleiches Bild)
      if (!m) { X.font = schrift(900, 22); const w = X.measureText(n).width + 52; m = namenBild(k, w, 34, () => { neun(X, 'k_dunkel', 0, 0, w, 34); mittig(X, 'd/taler', 20, 16, 25); text(n, 37, 16, 22, '#ffe27a', 'left', 900, 200); }); if (m) m.b = w; }
      if (m) setzeSchild(m, sx - m.b / 2, sy + 42);
    }
  }
};
passantenSchilder = () => {
  X.setTransform(Q0, 0, 0, Q0, 0, 0); const weit = cam.z < 1.15;
  for (const { x, y, name } of PASSANTEN.splice(0)) { if (!name || weit) continue; const sx = 540 + (x - cam.x) * cam.z, sy = MITTE_Y + (y - 24 - cam.y) * cam.z - 14; if (sy < KOPF_UNTEN || sy > H || sx < -160 || sx > W + 160) continue; const key = 'p' + name; let s = NAMEN.get(key); if (!s) { X.font = schrift(900, 21); const w = Math.min(250, X.measureText(name).width) + 34; s = namenBild(key, w, 34, () => { neun(X, 'k_dunkel', 0, 0, w, 34); text(name, w / 2, 16, 21, '#fff', 'center', 900, 250); }); if (s) s.b = w; } if (s) setzeSchild(s, sx - s.b / 2, sy - 17); }
};

// ---------- Cappys Studio: schmale Moderationsfläche oben, darunter gehört alles dem Spiel ----------
const STUDIO_U = 512, BOX = { x: 508, y: 306, w: 456, h: 190 };   // TikToks Kopfzeile verdeckt die obersten 290 Punkte: Gesicht und Tafel beginnen erst darunter
const CAPPY_G = .86, CAPPY_FEST = 262;                              // Cappy etwas kleiner, Augenhöhe bleibt
function holz(y, h) {
  const lb = bildVon('u/leiste'); if (lb) { X.drawImage(lb, 0, y, W, 72); return; }
  const g = X.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#d39a5e'); g.addColorStop(.5, '#b87a43'); g.addColorStop(1, '#9a602f'); X.fillStyle = 'rgba(30,14,4,.35)'; X.fillRect(0, y + h, W, 9); X.fillStyle = g; X.fillRect(0, y, W, h);
  X.fillStyle = 'rgba(90,50,20,.22)'; for (let i = 0; i < 4; i++) X.fillRect(0, y + 9 + i * 13, W, 1.5); X.fillStyle = '#7c4b22'; X.fillRect(0, y, W, 4); X.fillRect(0, y + h - 4, W, 4); X.fillStyle = 'rgba(255,235,200,.45)'; X.fillRect(0, y + 4, W, 2);
}
// Cappys Tafel: nur Anweisungen – was kann ich JETZT schreiben, wie entstehen Gebäude und Jobs. Ihre Sprüche stehen hier nie.
function boxText(t) {
  const e = S.event, a = S.aufgabe; if (e) return { kopf: 'Jetzt mitmachen!', gross: e.text }; if (a) return { kopf: 'Mini-Aufgabe', gross: a.text };
  const l = [TAFEL.haus, S.projekt ? TAFEL.bau : TAFEL.wahl, TAFEL.haus, TAFEL.taler, TAFEL.haus, TAFEL.job, TAFEL.haus, TAFEL.mehr]; return { seite: l[Math.floor(t / 8000) % l.length] };
}
const TAFEL = {
  haus: [['🏠', 'Schreib „Haus“', '= mitspielen! Dein Haus wächst jedes Mal']],
  taler: ['Muschel-Taler 🪙 sammeln', [['🏠', '„Haus“ schreiben: +2 🪙'], ['🏆', 'Bei Events: bis zu 100 🪙'], ['🪙', '„Taler“ = dein Kontostand']]],
  bau: 'bau',
  wahl: ['So entstehen Gebäude', [['🗳️', 'Abstimmung: 1, 2 oder 3'], ['🏠', '„Haus“ füllt die Baukasse'], ['🏗️', 'Kasse voll = es steht!']]],
  job: ['So bekommst du einen Job', [['🏗️', 'Ein Gebäude wird fertig'], ['🎲', 'Mitschreiben = im Lostopf'], ['💼', 'Job: alle 5 Min. +5 🪙']]],
  mehr: ['Das kannst du schreiben', [['🎨', 'Farbe: „rot“, „blau“ …'], ['🏊', '„Pool“ oder „Garten“'], ['📍', '„Wo ist mein Haus?“']]],
};
function boxZeichnen(t) {
  const b = BOX, i = boxText(t);
  if (!teil('neon', b.x, b.y, b.w, b.h)) { X.fillStyle = '#171331'; rr(b.x, b.y, b.w, b.h, 22); X.fill(); }
  const mx = b.x + b.w / 2, max = b.w - 40;
  if (i.gross) {
    const oben = i.kopf ? 42 : 0; if (i.kopf) text(i.kopf, mx, b.y + 28, 28, '#ffd84d', 'center', 900, max);
    const sauberT = i.gross.replace(/\s*…\s*/g, ' … ').replace(/^ … /, ''), platz = b.h - 26 - oben; let px = 39, z; do { px -= 2; z = umbrechen(sauberT, px, 800, max, 9); } while (px > 19 && z.length * px * 1.17 > platz);
    z.forEach((l, k) => text(l, mx, b.y + oben + (b.h - oben) / 2 - (oben ? 4 : 0) + (k - (z.length - 1) / 2) * px * 1.17, px, '#fff', 'center', 800, max)); return;
  }
  const s = i.seite;
  if (s === 'bau') {                                                // laufender Bau: Balken und genau eine Anweisung
    const p = S.projekt, f = Math.min(1, p.stand / p.ziel); text(`Wir bauen: ${p.name}`, mx, b.y + 32, 31, '#ffd84d', 'center', 900, max);
    balkenBild(b.x + 26, b.y + 58, b.w - 52, 42, f, '#54b457'); text(`${Math.floor(p.stand).toLocaleString('de-DE')} / ${p.ziel.toLocaleString('de-DE')} 🪙`, mx, b.y + 78, 24, f > .5 ? '#fff' : INK, 'center', 900, max - 60);
    text('Schreib „Haus“ und hilf mit!', mx, b.y + 126, 30, '#fff', 'center', 900, max); text('Fertig = ein neuer Job wird verlost', mx, b.y + 162, 23, '#cfe9ff', 'center', 800, max); return;
  }
  if (s.length === 2) {
    text(s[0], mx, b.y + 32, 31, '#ffd84d', 'center', 900, max);
    s[1].forEach(([sy, l], k) => { const y = b.y + 78 + k * 39; symbol(sy, b.x + 40, y, 32); text(l, b.x + 68, y, 28, '#fff', 'left', 800, b.w - 86); });
  } else {
    const [sy, gross, klein] = s[0], puls = 1 + .03 * Math.sin(t * .005); symbol(sy, b.x + 62, b.y + 76, 66 * puls); text(gross, b.x + 108, b.y + 76, 43, '#ffd84d', 'left', 900, b.w - 126); text(klein, mx, b.y + 143, 27, '#fff', 'center', 800, max);
  }
}
function fahnen(liste, y) {                                        // drei Wimpel unter der Holzleiste
  const n = liste.length, lw = 14, w = (SB - lw * (n - 1)) / n;
  liste.forEach(([farbe, oben, unten], i) => {
    const x = SL + i * (w + lw), wb = bildVon('u/w_' + farbe); if (wb) X.drawImage(wb, x - 8 * w / 270, y, 286 * w / 270, 112);
    text(oben, x + w / 2, y + 24, 27, '#fff', 'center', 900, w - 16); text(unten, x + w / 2, y + 55, 24, '#fff', 'center', 800, w - 30);
  });
}
kopf = t => {
  X.setTransform(Q0, 0, 0, Q0, 0, 0);
  const raum = bildVon('c/raum'); if (raum) X.drawImage(raum, 0, 0, raum.width, raum.height * (STUDIO_U + 20) / 600, 0, 0, W, STUDIO_U + 20); else { X.fillStyle = '#4a3a7a'; X.fillRect(0, 0, W, STUDIO_U + 20); }
  boxZeichnen(t); holz(STUDIO_U, 58);
  // Leiste: links wechselnde Infos, rechts der Countdown zum nächsten Event
  const z = S.ziel, tipps = [`🪙 Baukasse: ${Math.floor(S.kasse || 0).toLocaleString('de-DE')}`, '🏠 „Haus“ schreiben = mitspielen!'];
  if (S.projekt) tipps.push(`🏗️ ${S.projekt.name}: ${Math.floor(S.projekt.stand / S.projekt.ziel * 100)} %`);
  if (z) tipps.push(`${z.icon || '🏝️'} ${z.name}: ${(S.bewohner || 0).toLocaleString('de-DE')} / ${z.ziel.toLocaleString('de-DE')}`);
  const e = S.event, a = S.aufgabe, rest = e ? e.rest : a ? a.rest : S.eventIn || 0;
  text(e ? '🏆 Schreib deine Antwort in den Chat!' : a ? '⚡ Mini-Aufgabe' : tipps[Math.floor(t / 6000) % tipps.length], SL + 4, STUDIO_U + 29, 30, '#fff', 'left', 900, e ? SB - 10 : SB - 250);
  if (!e) text(a ? `⏱ ${zeit(rest)}` : `Event in ${zeit(rest)}`, SR - 4, STUDIO_U + 29, 30, '#ffe27a', 'right', 900, 235);
  const y = STUDIO_U + 72, ep = eventPanel(t, y + 6); if (ep) return ep + 8;
  if (a) {
    teil('t_gelb', SL, y + 6, SB, 138); knopf('weiss', SL + 62, y + 73, 92); symbol('⚡', SL + 62, y + 73, 56); text(a.text, SL + 124, y + 48, 31, INK, 'left', 900, SB - 160);
    balkenBild(SL + 124, y + 78, SB - 160, 44, a.stand / a.ziel, '#2fb3a0'); text(`${a.stand} / ${a.ziel}`, SL + 124 + (SB - 160) / 2, y + 99, 26, a.stand / a.ziel > .5 ? '#fff' : INK, 'center', 900, 200);
    return y + 152;
  }
  const top = topFuenf().slice(0, 3); if (top.length) fahnen(top.map((p, k) => [['gold', 'silber', 'bronze'][k], `${k + 1}. ${String(p.name).replace(/^@/, '')}`, `${(p.muscheln || 0).toLocaleString('de-DE')} 🪙`]), STUDIO_U + 58);
  return top.length ? STUDIO_U + 158 : STUDIO_U + 70;
};
// Cappy: Mund im Takt der Stimme, Blinzeln, Atmen; kleine Eigenarten nur in Sprechpausen und nie während eines Events
const CAP = { m: 0, eigen: null, naechste: 0, letzte: '', hops: -1e6, nies: -1e6, sucht: -1e6 };
cappyHops = () => { CAP.hops = performance.now(); }; cappyNiest = () => { CAP.nies = performance.now(); }; cappySucht = () => { CAP.sucht = performance.now(); };
// Kopf und Körper getrennt (einmal je Gesicht ausgeschnitten, danach nur zwei kleine Bilder pro Bild): Der Kopf neigt sich, schaut herum und nickt, Kette und Mikro bleiben ruhig
const KOPF_RAND = [[-40, -60], [600, -60], [600, 206], [404, 210], [395, 246], [380, 266], [352, 268], [336, 298], [290, 309], [240, 303], [206, 285], [188, 256], [181, 213], [100, 211], [-40, 211]];
const KOPF_INNEN = [[-40, -60], [600, -60], [600, 213], [407, 215], [402, 236], [378, 216], [370, 236], [350, 248], [326, 262], [290, 284], [246, 278], [222, 262], [211, 238], [206, 216], [180, 240], [177, 216], [100, 214], [-40, 214]];
const kopfTeile = new Map();
function schnitt(b, rand, weich, innen) {
  const c = document.createElement('canvas'), k = c.getContext('2d'); c.width = b.width; c.height = b.height; k.drawImage(b, 0, 0);
  k.globalCompositeOperation = innen ? 'destination-in' : 'destination-out'; k.filter = `blur(${weich}px)`; k.beginPath(); rand.forEach(([x, y], i) => i ? k.lineTo(x, y) : k.moveTo(x, y)); k.closePath(); k.fill(); return c;
}
const kopfVon = (n, b) => kopfTeile.get(n) || (kopfTeile.set(n, schnitt(b, KOPF_RAND, 2.5, true)), kopfTeile.get(n));
const koerperVon = b => kopfTeile.get('koerper') || (kopfTeile.set('koerper', schnitt(b, KOPF_INNEN, 3, false)), kopfTeile.get('koerper'));
// Kopfhaltung: alle 1,5–4 Sekunden ein neues Ziel (schräg, links, rechts, geradeaus), weich angefahren; beim Reden lebhafter und mit kleinem Nicken im Takt
const HALT = { dreh: 0, x: 0, y: 0, zd: 0, zx: 0, zy: 0, bis: 0, t: 0, nick: 0 };
function kopfHaltung(t, spricht) {
  const dt = Math.min(.1, Math.max(0, (t - HALT.t) / 1000)); HALT.t = t;
  if (t > HALT.bis) {
    const k = spricht ? 1 : .75, seite = HALT.zd > 1 ? -1 : HALT.zd < -1 ? 1 : Math.random() < .5 ? -1 : 1, mitte = Math.random() < .22;
    HALT.zd = mitte ? 0 : seite * (2.2 + Math.random() * 2.6) * k; HALT.zx = mitte ? 0 : seite * (2 + Math.random() * 5) * k; HALT.zy = (Math.random() * 6 - 2) * k;
    HALT.bis = t + (spricht ? 1300 + Math.random() * 1500 : 2200 + Math.random() * 2200);
  }
  const f = 1 - Math.exp(-dt * (spricht ? 4.2 : 2.6)); HALT.dreh += (HALT.zd - HALT.dreh) * f; HALT.x += (HALT.zx - HALT.x) * f; HALT.y += (HALT.zy - HALT.y) * f;
  HALT.nick += (CAP.m - HALT.nick) * (1 - Math.exp(-dt * 9));
  return [HALT.dreh + .5 * Math.sin(t * .0011), HALT.x + 1.2 * Math.sin(t * .0008), HALT.y + 1.2 * Math.sin(t * .0021) - 4 * HALT.nick];
}
// Spaziergang: etwa alle 3 Minuten steht Cappy auf, läuft einmal nach links und nach rechts und setzt sich wieder ans Mikro (nur zwischen den Events, der Mund läuft weiter)
const GANG = { t: 0, naechster: 0, dauer: 10.4 };
cappyLauf = (q = 0) => { GANG.t = performance.now() - q * 1000; };
const TISCH = [[[-5, 300], [112, 300], [112, 410], [-5, 410]], [[375, 279], [404, 284], [456, 306], [454, 330], [550, 372], [550, 410], [500, 410], [440, 358], [404, 345], [375, 337], [352, 327], [345, 308], [352, 288]]];
function tischVon(b) {                                            // Melone und Mikro bleiben stehen, während Cappy läuft
  let c = kopfTeile.get('tisch'); if (c) return c; c = document.createElement('canvas'); c.width = b.width; c.height = b.height; const k = c.getContext('2d');
  k.beginPath(); TISCH.forEach(p => p.forEach(([x, y], i) => i ? k.lineTo(x, y) : k.moveTo(x, y))); k.clip(); k.drawImage(b, 0, 0); kopfTeile.set('tisch', c); return c;
}
const weichZ = q => { q = Math.max(0, Math.min(1, q)); return q * q * (3 - 2 * q); };
// Bilder im Bogen: 0–7 Laufen nach links, 8 halb gedreht, 9 von vorn; nach rechts gespiegelt. Ablauf je [bis Sekunde, Bild, Seite]
const DREHUNG = [[1.0, 9, 1], [1.2, 8, 1], [3.15, -1, 1], [3.27, 8, 1], [3.39, 9, 1], [3.51, 8, -1], [6.5, -1, -1], [6.65, 8, -1], [7.75, 9, 1], [7.9, 8, 1], [9.1, -1, 1], [9.3, 8, 1], [99, 9, 1]];
const HUTPLATZ = { 8: [158, .64, 0], 9: [200, .68, .04] };
function gangStand(q) {                                           // Ort, Größe, Blickrichtung und Bild zur Sekunde q
  const D = GANG.dauer, zu = weichZ((q - .2) / 1) * weichZ((D - .2 - q) / 1), gehe = (a, b, v, d) => a + (b - a) * Math.max(0, Math.min(1, (q - v) / d));
  const x = q < 3.3 ? gehe(300, 142, 1.1, 2.05) : q < 7 ? gehe(142, 372, 3.51, 2.99) : gehe(372, 300, 7.9, 1.2), [, n, seite] = DREHUNG.find(d => q < d[0]), geht = n < 0, weg = seite > 0 ? 900 - x : x, froh = q > 6.75 && q < 7.65;
  return { s: 1.386 + (.79 - 1.386) * zu, x: 318 + (x - 318) * zu, y: 641 + (505 - 641) * zu, seite, bild: geht ? Math.floor((weg / 66 * 8) % 8) : n, hops: froh ? Math.abs(Math.sin((q - 6.75) / .9 * Math.PI * 2)) * 14 : geht ? Math.abs(Math.sin(weg / 66 * Math.PI * 2)) * 2.5 : 0 };
}
function gangZeichnen(q, bl, a) {
  const b = bildVon('c/gang'), g = gangStand(q); X.save(); X.globalAlpha *= a; X.beginPath(); X.rect(0, 0, BOX.x, STUDIO_U); X.clip(); X.translate(g.x, g.y - g.hops); X.scale(g.s * g.seite, g.s); X.translate(-200, -317);
  if (g.s < .85) { X.fillStyle = 'rgba(20,8,40,.30)'; X.beginPath(); X.ellipse(200, 312 + g.hops, g.bild === 9 ? 92 : 122, 11, 0, 0, 7); X.fill(); }
  X.drawImage(b, g.bild % 4 * 320, (g.bild >> 2) * 296, 320, 296, 40, 28, 320, 296);
  // Mund und Blinzeln als kleine Flicken (seitlich und von vorn; das kurze Drehbild kommt ohne aus)
  const mu = Math.round(CAP.m * 3), [hx, hs, hd] = HUTPLATZ[g.bild] || [130, .58, -.05], vorn = g.bild === 9, flick = k => X.drawImage(b, (k + (vorn ? 4 : 0)) * 130, 888, 130, 110, vorn ? 135 : 60, 70, 130, 110);
  if (g.bild !== 8) { if (mu > 0) flick(mu - 1); if (bl) flick(3); }
  const hut = WINTER && bildVon('c/muetze'); if (hut) { X.translate(hx, 71); X.scale(hs, hs); X.rotate(hd); X.drawImage(hut, -hut.width * .46, -hut.height); }
  X.restore();
}
shellyZeichnen = t => {
  if (S.shelly === false) return; X.setTransform(Q0, 0, 0, Q0, 0, 0);
  const roh = shellyMund(t), spricht = roh >= 0, ziel = Math.max(0, roh); CAP.m += (ziel - CAP.m) * (ziel > CAP.m ? .72 : .5);
  if (!CAP.naechste) CAP.naechste = t + 60000;
  if (spricht || S.event) CAP.eigen = null; else if (!CAP.eigen && t > CAP.naechste) { const l = ['kauen', 'nicken', 'gaehnen', 'brille'].filter(x => x !== CAP.letzte); CAP.letzte = l[Math.random() * l.length | 0]; CAP.eigen = { art: CAP.letzte, t }; CAP.naechste = t + 120000 + Math.random() * 60000; }
  let bildN = 'q' + Math.round(CAP.m * 5), dy = 0, dx = 0, sy = 1 + .004 * Math.sin(t * .0021) + .006 * CAP.m, sx = 1; const bl = (t + 900) % 3600;
  const feier = !S.event && S.ergebnis?.gut && bildVon('c/g0'); if (bl < 120 && CAP.m < .3) bildN = 'z0'; if (feier) bildN = 'g' + Math.round(CAP.m * 5);
  if (CAP.eigen) {
    const q = (t - CAP.eigen.t) / 1000, art = CAP.eigen.art; if (q > 3) CAP.eigen = null;
    else if (art === 'kauen') { bildN = q % .5 < .25 ? 'q1' : 'q0'; sx = 1 + .004 * Math.sin(q * 12); }
    else if (art === 'nicken') { bildN = q < .6 ? 'h0' : q < 2.3 ? 'z0' : 'q0'; dy = q < 2.3 ? Math.min(1, q / 1.9) ** 2 * 13 : 0; }
    else if (art === 'gaehnen') bildN = q < .4 ? 'h0' : q < 1.9 ? (bildVon('c/z1') ? 'z1' : 'q4') : 'h0';
    else dy = Math.sin(Math.min(1, q / .5) * Math.PI) * 6;
  }
  if (!GANG.naechster) GANG.naechster = t + 180000;
  if (t > GANG.naechster && !S.event && (S.eventIn ?? 99) > 11 && !CAP.eigen) { GANG.naechster = t + 170000 + Math.random() * 20000; GANG.t = t; }
  const gq = GANG.t ? (t - GANG.t) / 1000 : 99, laeuft = gq < GANG.dauer && !!bildVon('c/gang'), sitz = laeuft ? Math.max(0, 1 - gq / .2, (gq - GANG.dauer + .2) / .2) : 1;   // 1 = sitzt am Mikro
  if (laeuft) { CAP.eigen = null; if (gq < .2) dy -= gq * 30; }
  const ni = (t - CAP.nies) / 1000; if (ni < .7) { bildN = ni < .3 ? 'z0' : ni < .55 ? 'z1' : 'z0'; dy += ni < .3 ? -ni * 24 : Math.max(0, 14 - (ni - .3) * 40); }
  const su = (t - CAP.sucht) / 1000; if (su < 3.4) dx = Math.sin(su * 3.7) * 9 * Math.min(1, (3.4 - su) * 2);   // Cappy schnuppert nach der Melone
  const h = (t - CAP.hops) / 1000; if (h < .55) dy -= Math.abs(Math.sin(h / .55 * Math.PI * 2)) * 16;
  const b = bildVon('c/' + bildN) || (bildN = 'q0', bildVon('c/q0')), m = MASSE.cappy; if (!b || !m) return;
  const w = m[2] - m[0], hh = m[3] - m[1], u = STUDIO_U; X.save(); X.beginPath(); X.rect(0, 0, W, STUDIO_U); X.clip();
  if (laeuft && sitz < 1) gangZeichnen(gq, bl < 130 && CAP.m < .3, Math.min(1, (1 - sitz) * 2));
  X.translate(300, CAPPY_FEST); X.scale(CAPPY_G, CAPPY_G); X.translate(-300, -CAPPY_FEST);
  const q0 = bildVon('c/q0') || b, fx = w * sx / b.width, fy = hh * sy / b.height, [dreh, kx, ky] = kopfHaltung(t, spricht), hopser = Math.min(0, dy);
  if (sitz < 1) { X.save(); X.translate(m[0], CAPPY_DY + m[1]); X.scale(w / b.width, hh / b.height); X.drawImage(tischVon(q0), 0, 0); X.restore(); }
  if (sitz > 0) { X.globalAlpha = Math.min(1, sitz * 2);
  X.translate(m[0] + w * (1 - sx) / 2, CAPPY_DY + m[1] + hh * (1 - sy) + hopser); X.scale(fx, fy); X.drawImage(koerperVon(q0), 0, 0);
  X.translate(290 + kx + dx, 292 + ky + dy - hopser); X.rotate(dreh * Math.PI / 180); X.drawImage(kopfVon(bildN, b), -290, -292);
  const hut = WINTER && bildVon('c/muetze'); if (hut) { X.translate(-7, -184); X.rotate(.07); X.drawImage(hut, -hut.width * .46, -hut.height); }   // Weihnachtsmütze
  }
  X.restore();
  // Kennzeichnung für TikTok: Moderation mit KI-Stimme
  teil('k_dunkel', BOX.x + 4, BOX.y - 41, 218, 30); text('Cappy · KI-Stimme', BOX.x + 113, BOX.y - 25, 17, '#fff', 'center', 800, 200);
};
var CAPPY_DY = -20;

// ---------- Nacht: gleiche Stimmung, Lichter passend zur Hausgröße ----------
nachtZeichnen = t => {
  const L = tageslicht(t); if (L.nacht <= .01 && L.rot <= .01) return;
  X.save(); X.setTransform(Q0, 0, 0, Q0, 0, 0); X.globalCompositeOperation = 'multiply'; const n = L.nacht * (WINTER ? .54 : .66), r = L.rot * .35;
  X.fillStyle = `rgb(${255 - n * 205 | 0},${255 - n * 180 - r * 90 | 0},${255 - n * 95 - r * 160 | 0})`; X.fillRect(0, STUDIO_U - 30, W, H - STUDIO_U + 30); X.restore();
  if (L.nacht < .15) return;
  const a = Math.min(1, (L.nacht - .15) / .5), fl = .92 + Math.sin(t * .01) * .05; X.save(); X.globalCompositeOperation = 'lighter';
  LICHTER.forEach(l => { if (sichtbar(l.x, l.y, 40)) { X.globalAlpha = .85 * a; X.drawImage(GLUT, l.x - 34, l.y - 34, 68, 68); } });
  if (sichtbar(IX, IY, PLATZ_R)) { X.globalAlpha = .75 * a; for (let i = 0; i < 8; i++) { const w = i / 8 * 6.283; X.drawImage(GLUT, IX + Math.cos(w) * (PLATZ_R - 22) - 32, IY + Math.sin(w) * (PLATZ_R - 22) - 56, 64, 64); } if (WINTER) for (const d of [-84, 84]) X.drawImage(GLUT, IX + d - 65, IY - 105, 130, 130); X.globalAlpha = .5 * a * fl; X.drawImage(GLUT, IX - 110, IY - 110, 220, 220); }
  S.spieler.forEach(p => { const pl = platzVon(p); if (!pl || !sichtbar(pl.x, pl.y, 60)) return; const h = hausHoehe(bauStufe(p.stufe), HAUS_U(pl, p.stufe)), g = p.stufe < 8 ? 40 : Math.min(130, h * .95); X.globalAlpha = .62 * a * (p.stufe < 8 ? fl : 1); X.drawImage(GLUT, pl.x - g / 2, pl.y - 9 - h * .38 - g / 2, g, g); });
  (S.fertig || []).forEach((_, i) => { const pl = GP(i); if (pl && sichtbar(pl.x, pl.y, 120)) { X.globalAlpha = .5 * a; X.drawImage(GLUT, pl.x - 75, pl.y - 110, 150, 150); } });
  X.restore();
};

// Leichter Schneefall: ein vorgemaltes Flöckchen, 28-mal verschoben eingesetzt (kaum Rechenarbeit)
if (WINTER) {
  const FL = document.createElement('canvas'); FL.width = FL.height = 24; { const c = FL.getContext('2d'), g = c.createRadialGradient(12, 12, 0, 12, 12, 12); g.addColorStop(0, '#fff'); g.addColorStop(.45, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(190,215,250,0)'); c.fillStyle = g; c.fillRect(0, 0, 24, 24); }
  const GOLD = document.createElement('canvas'); GOLD.width = GOLD.height = 24; if (SILVESTER) { const c = GOLD.getContext('2d'); c.translate(12, 12); c.fillStyle = '#ffc83a'; c.beginPath(); for (let k = 0; k < 8; k++) { const r = k % 2 ? 3.6 : 11, w = k * Math.PI / 4; c.lineTo(Math.cos(w) * r, Math.sin(w) * r); } c.fill(); }   // Silvester: jede zweite Flocke ist ein goldener Funke
  const F = Array.from({ length: 28 }, (_, i) => { const n = i % 5 / 4; return { x: i * 397 % 1080, y: i * 811 % 1500, v: .045 + n * .06, g: 7 + n * 9, w: i * 1.7 }; }), nacht = nachtZeichnen;
  nachtZeichnen = t => { nacht(t); X.save(); X.setTransform(Q0, 0, 0, Q0, 0, 0); X.globalAlpha = .9; for (let i = 0; i < 28; i++) { const f = F[i]; X.drawImage(SILVESTER && i % 2 ? GOLD : FL, (f.x + Math.sin(t * .0006 + f.w) * 34 + 1080) % 1080, 440 + (f.y + t * f.v) % 1500, f.g, f.g); } X.restore(); };
}

// ---------- Events auf der Insel ----------
const fischAn = (n, x, y, u, t, links) => setze(X, n, x, y, u, links);
eventWelt = t => {
  const e = S.event, id = e?.id, ex = e?.extra || {}, bei = (a, r) => { const q = rand(a) * K * r; return [IX + Math.cos(a) * RX * q, IY + Math.sin(a) * RY * q]; };
  schatzKreuze().forEach((p, i) => {
    const los = S.ergebnis?.extra?.loesung; setze(X, 'd/kreuzx', p.x, p.y + 6, 30); karte(p.x - 20, p.y - 66, 40, 36, '#fff', 11); text('ABCD'[i], p.x, p.y - 48, 26, INK, 'center', 900);
    if (los === i) mittig(X, 'd/truhe', p.x, p.y - 16 - Math.abs(Math.sin(t * .006)) * 10, 62);
  });
  if (id === 'meeresbesuch') meerTier(t, ex.art, (e.dauer - e.rest) / e.dauer);
  if (ex.schildkroeten != null) for (let k = 0; k < 6; k++) { const [x, y] = bei(1.15 + k * .07, .97 + Math.max(0, Math.min(1, ex.schildkroeten * 1.1 - k * .02)) * .2); setze(X, 'd/schildkroete' + ((t / 170 | 0) + k) % 4, x, y + 8, 20); }
  if (ex.blumen) for (let k = 0; k < Math.min(60, ex.blumen); k++) { const a = k * 2.39996, r = PLATZ_R + 18 + (k % 4) * 9; mittig(X, 'd/blume' + (k % 5 + 1), IX + Math.cos(a) * r, IY + Math.sin(a) * r * .9, 19 + (k % 3) * 4); }
  if (ex.fische) for (let k = 0; k < ex.fische; k++) { const [x, y] = bei(-.9 + k * (1.8 / Math.max(1, ex.fische - 1)), 1.12); mittig(X, (k % 3 ? 'd/fisch' : 'd/fischb') + (t / 200 + k & 1), x + Math.sin(t * .002 + k) * 8, y, 40); }
  if (ex.hai) { const a = t * .0008, [x, y] = bei(a, 1.09); setze(X, 'd/hai', x, y, 38, Math.sin(a) > 0); }
  if (ex.goldmuscheln) for (let k = 0; k < ex.goldmuscheln; k++) { const [x, y] = bei(k * .31 + .4, 1.012); X.drawImage(goldMuschel(), x - 12, y - 12 + Math.sin(t * .006 + k) * 1.6, 24, 24); }
  if (id === 'flaschenpost') { const [x, y] = bei(2.2, 1.4 - Math.min(1, (e.dauer - e.rest) / 20) * .36); setze(X, 'd/flaschenpost', x, y + Math.sin(t * .004) * 6, 32); }
  if (id === 'moewenalarm') { const a = t * .0012, x = IX + Math.cos(a) * 230, y = IY - 120 + Math.sin(a * 2) * 90, li = Math.sin(a) > 0; moeweSetzen(x, y, 62, t, 0, li); mittig(X, 'd/muschel', x, y + 26, 24); }
};
let GOLD = null;
function goldMuschel() {
  if (GOLD) return GOLD; const m = MASSE['d/muschel'], b = bildVon('d/muschel'), cv = document.createElement('canvas'); cv.width = cv.height = 96; if (!b) return cv; const c = cv.getContext('2d'), k = 92 / Math.max(m[0], m[1]); 
  c.drawImage(b, 48 - m[0] * k / 2, 48 - m[1] * k / 2, m[0] * k, m[1] * k); c.globalCompositeOperation = 'multiply'; c.fillStyle = '#ffc61a'; c.fillRect(0, 0, 96, 96); c.globalCompositeOperation = 'destination-in'; c.drawImage(b, 48 - m[0] * k / 2, 48 - m[1] * k / 2, m[0] * k, m[1] * k); return GOLD = cv;
}
function gischt(c, x, y, g, t) { for (let s = 0; s < 7; s++) { c.fillStyle = 'rgba(255,255,255,.8)'; c.beginPath(); c.arc(x + (s - 3) * g * .32, y + Math.sin(t * .02 + s * 2) * g * .1, g * (.12 + (s * 7 % 3) * .04), 0, 7); c.fill(); } }
function delfinSprung(c, x, y, hoch, u, ph, t) {                   // ph 0…1: auftauchen, springen, eintauchen
  const hy = y - Math.sin(ph * Math.PI) * hoch, m = MASSE['d/delfin']; if (!m) return; c.save(); c.translate(x, hy); c.rotate(-Math.cos(ph * Math.PI) * .75); mittig(c, 'd/delfin', 0, 0, u); c.restore(); if (ph > .9 || ph < .1) gischt(c, x, y, u * .3, t);
}
meerTier = (t, art, q) => {
  const a = -2.4 + q * 1.6, r = rand(a) * K * 1.12, x = IX + Math.cos(a) * RX * r, y = IY + Math.sin(a) * RY * r + Math.sin(t * .0016) * 3;   // oben vor dem Nordstrand – links und rechts liegen die eigenen Inseln
  if (art === 'wal') { setze(X, 'd/wal', x, y, 74); const h = (t * .0006) % 1; for (let k = 0; k < 9; k++) { const w = (k - 4) / 4, p = (h + k * .13) % 1; X.fillStyle = `rgba(225,250,255,${.85 * (1 - p)})`; X.beginPath(); X.arc(x - 14 + w * 40 * p, y - 62 - Math.sin(p * Math.PI) * 58, 4 + p * 4, 0, 7); X.fill(); } }
  else if (art === 'delfine') for (let k = 0; k < 3; k++) delfinSprung(X, x + k * 76 - 76, y, 58, 72, (t * .0007 + k * .33) % 1, t);
  else setze(X, 'd/piraten', x, y, 78);
};
const bildschirmAlt = eventBildschirm;
eventBildschirm = t => {
  const e = S.event, id = e?.id;
  if (id === 'muschelregen' || id === 'bauturbo') { X.setTransform(Q0, 0, 0, Q0, 0, 0); for (let i = 0; i < 34; i++) mittig(X, id === 'bauturbo' ? (i % 2 ? 'd/blitz' : 'd/hammer') : (i % 4 ? 'd/muschel' : 'd/perle'), (i * 137) % 1000 + 40, (t * (.2 + (i % 5) * .045) + i * 233) % 1500 + 520, 38 + (i % 3) * 12, Math.sin(t * .002 + i) * .5); return; }
  if (e?.extra?.ballons) { X.setTransform(Q0, 0, 0, Q0, 0, 0); for (let i = 0; i < e.extra.ballons; i++) mittig(X, 'd/ballon_' + ['rosa', 'gelb', 'blau', 'gruen', 'lila', 'rot'][i % 6], 170 + (i % 6) * 148 + Math.sin(t * .001 + i) * 14, Math.max(980, KOPF_UNTEN + 130) + Math.floor(i / 6) * 190 + Math.sin(t * .0015 + i * 2) * 18, 128); return; }
  bildschirmAlt(t);
};
const TEAMKRABBE = {};
function teamKrabbe(name, i) {                                     // Krabbe einmal in der Teamfarbe einfärben
  const key = name + i; if (TEAMKRABBE[key]) return TEAMKRABBE[key]; const n = 'd/krabbe' + i, b = bildVon(n), m = MASSE[n]; if (!b) return null; const cv = document.createElement('canvas'); cv.width = m[0]; cv.height = m[1]; const c = cv.getContext('2d');
  c.filter = { rot: 'none', blau: 'hue-rotate(215deg) brightness(1.25)', gelb: 'hue-rotate(48deg) brightness(1.9)', gruen: 'hue-rotate(120deg) brightness(1.1)' }[name]; c.drawImage(b, 0, 0); return TEAMKRABBE[key] = cv;
}
krabbenRennen = (t, y, teams) => {
  const farbe = { rot: '#e8433c', blau: '#3fa0e8', gelb: '#ffc21a', gruen: '#57b85a' };
  teams.forEach((tm, i) => {
    if (!farbe[tm.name]) {                                          // Rennen mit Zuschauer-Namen oder gemeinsamer Fortschritt
      const yy = y + 12 + i * 36, x0 = SL + 250, x1 = SR - 60, f = Math.min(1, tm.wert / tm.max), fb = ['#ffc62e', '#3d93ea', '#54b457', '#ff5c98'][i % 4];
      teil('rinne', x0 - 20, yy - 16, x1 - x0 + 34, 33); if (f > 0) teil('k_' + lack(fb), x0 - 18, yy - 14, Math.max(30, (x1 - x0) * f + 20), 27);
      text(tm.name, SL + 22, yy, 22, INK, 'left', 900, 200); symbol('🦀', x0 + (x1 - x0) * f, yy - 2, 34); text(String(tm.wert), x1 + 34, yy, 19, INK, 'center', 900); return;
    }
    const yy = y + 12 + i * 36, x0 = SL + 104, x1 = SR - 60, f = Math.min(1, tm.wert / tm.max), f0 = farbe[tm.name];
    teil('rinne', x0 - 20, yy - 16, x1 - x0 + 34, 33); if (f > 0) teil('k_' + lack(f0), x0 - 18, yy - 14, Math.max(30, (x1 - x0) * f + 20), 27);
    for (let k = 0; k < 6; k++) { X.fillStyle = k % 2 ? '#fff' : INK; X.fillRect(x1 - 2, yy - 13 + k * 4, 4, 4); X.fillStyle = k % 2 ? INK : '#fff'; X.fillRect(x1 + 2, yy - 13 + k * 4, 4, 4); }
    text({ rot: 'Rot', blau: 'Blau', gelb: 'Gelb', gruen: 'Grün' }[tm.name], SL + 20, yy, 22, mix(f0, .8), 'left', 900);
    { const cv = teamKrabbe(tm.name, ((t / 110 | 0) + i) % 4); if (cv) { const h = 38, w = cv.width / cv.height * h; X.drawImage(cv, x0 + (x1 - x0) * f - w / 2, yy - 21, w, h); } } text(String(tm.wert), x1 + 34, yy, 19, INK, 'center', 900);
  });
};

// ---------- Überraschungen und Geschenk-Shows ----------
momenteZeichnen = t => {
  const D = { ballon: 12, moewen: 7, konfetti: 4.5, herzen: 4.5, delfine: 7, krabben: 9, blasen: 6, drachen: 10 };
  for (let i = MOMENTE.length - 1; i >= 0; i--) {
    const m = MOMENTE[i], q = (t - m.t) / 1000, d = D[m.art]; if (!d || q > d) { MOMENTE.splice(i, 1); continue; }
    if (m.art === 'ballon') { const x = -160 + q / 12 * 1400, y = 1150 + Math.sin(q * 1.3) * 30; mittig(X, 'd/heissluft', x, y, 300); karte(x - 120, y + 150, 240, 46, '#fff', 23); text('🐚 Muschel-Tal', x, y + 174, 26, INK, 'center', 900, 210); }
    else if (m.art === 'moewen') for (let k = 0; k < 8; k++) mittig(X, 'd/moewe' + ((t / 80 | 0) + k * 2) % 6, -100 + q / 7 * 1400 - (k % 4) * 80, 1000 + (k * 53) % 260 + Math.sin(q * 3 + k) * 12, 82);
    else if (m.art === 'konfetti' || m.art === 'herzen') {
      m.teile ||= Array.from({ length: m.art === 'herzen' ? 46 : 90 }, (_, k) => ({ x: Math.random() * 1080, v: .6 + Math.random() * .8, d: Math.random() * 6, c: ['#ffd23f', '#ff6fa3', '#7fe0c8', '#3fa0e8', '#ff8a2a', '#b58ad0'][k % 6] })); X.globalAlpha = Math.min(1, (4.5 - q) * 2);
      for (const p of m.teile) if (m.art === 'konfetti') { const y = KOPF_UNTEN - 40 + q * 380 * p.v, dreh = Math.cos(q * 5 + p.d); if (y < KOPF_UNTEN) continue; X.fillStyle = mix(p.c, dreh > 0 ? 1.1 : .8); X.fillRect(p.x + Math.sin(q * 3 + p.d) * 30 - 8, y - 6 * Math.abs(dreh), 16, Math.max(2, 13 * Math.abs(dreh))); } else mittig(X, 'd/herz', p.x + Math.sin(q * 2 + p.d) * 25, 1960 - q * 420 * p.v, 40 + p.d * 6, Math.sin(q * 2 + p.d) * .25);
      X.globalAlpha = 1;
    } else if (m.art === 'delfine') for (let k = 0; k < 3; k++) delfinSprung(X, -120 + q / 7 * 1350 - k * 130, 1720, 190, 170, (q * .8 + k * .33) % 1, t);
    else if (m.art === 'krabben') for (let k = 0; k < 6; k++) mittig(X, 'd/krabbe' + ((t / 110 | 0) + k) % 4, 1180 - q / 9 * 1600 + k * 95, 1820 + Math.sin(q * 8 + k) * 4, 92);
    else if (m.art === 'blasen') { m.teile ||= Array.from({ length: 30 }, () => ({ x: Math.random() * 1080, v: .5 + Math.random() * .7, r: 34 + Math.random() * 60, d: Math.random() * 6 })); X.globalAlpha = Math.min(1, (6 - q) * 1.5); for (const b of m.teile) mittig(X, 'd/blase', b.x + Math.sin(q * 2 + b.d) * 30, 1960 - q * 330 * b.v, b.r); X.globalAlpha = 1; }
    else mittig(X, 'd/drachen', 1200 - q / 10 * 1400, 1050 + Math.sin(q * 1.6) * 60, 230, Math.sin(q * 2) * .15);
  }
};
const unterStudio = f => t => { X.save(); X.setTransform(Q0, 0, 0, Q0, 0, 0); X.beginPath(); X.rect(0, STUDIO_U + 58, W, H); X.clip(); f(t); X.restore(); };
momenteZeichnen = unterStudio(momenteZeichnen);
const showsAlt = showsZeichnen;
showsZeichnen = t => {
  const s = SHOWS[0]; if (!s) return; if (!['delfin', 'ballon', 'flugzeug', 'yacht', 'goldregen', 'herzregen', 'muschelkonfetti', 'seifenblasen'].includes(s.art)) return showsAlt(t);
  if (!s.t) { s.t = t; const p = sp(s.id), pl = p && platzVon(p); s.pl = pl; if (pl && s.coins >= 100) fokus(pl, SHOW_DAUER[s.art] * 1000); }
  const age = (t - s.t) / 1000, D = SHOW_DAUER[s.art] || 6, q = age / D; if (age > D) { SHOWS.shift(); return; }
  const danke = `Danke ${s.name}!`, fuer = `für ${s.fuer || s.gift}`, ein = Math.min(1, age * 3, (D - age) * 3); X.setTransform(Q0, 0, 0, Q0, 0, 0);
  if (s.art === 'delfin') { const x = -150 + q * (W + 300); X.save(); X.translate(x, 1230 - Math.sin(q * Math.PI) * 330); X.rotate(-Math.cos(q * Math.PI) * .7); mittig(X, 'd/delfin', 0, 0, 330); X.restore(); schild(x - 30, 1400, danke, fuer, PINK, ein); }
  else if (s.art === 'ballon') { const x = 200 + q * 680, y = 1500 - q * 420 + Math.sin(t * .002) * 10; mittig(X, 'd/heissluft', x, y, 460); schild(x, y + 290, danke, fuer, PINK, ein, 460); }
  else if (s.art === 'flugzeug') { const x = q < .25 ? 1300 - 760 * (1 - (1 - q / .25) ** 2) : q < .78 ? 540 - (q - .25) * 60 : 508 - 1000 * ((q - .78) / .22) ** 2, y = 1000 + Math.sin(t * .003) * 7; mittig(X, 'd/flugzeug' + (t / 60 | 0) % 3, x, y, 290); X.strokeStyle = '#fff'; X.lineWidth = 3; X.beginPath(); X.moveTo(x, y + 60); X.lineTo(x, y + 130); X.stroke(); X.save(); X.translate(x, y + 180); X.rotate(Math.sin(t * .004) * .015); karte(-SB / 2 + 40, -50, SB - 80, 104, '#fffaf0', 18); text(danke, 0, -14, 36, PINK, 'center', 900, SB - 130); text(fuer, 0, 28, 25, INK, 'center', 800, SB - 130); X.restore(); }
  else if (s.art === 'yacht') { const x = -320 + q * (W + 640); gischt(X, x - 190, 1700, 90, t); mittig(X, 'd/yacht', x, 1600 + Math.sin(t * .002) * 5, 430); schild(540, 1330, danke, fuer, PINK, ein); }
  else {
    const n = { herzregen: 'd/herz', muschelkonfetti: 'd/muschel', seifenblasen: 'd/blase', goldregen: 'd/muenze' }[s.art], viel = s.art === 'goldregen' ? 40 : 22;
    for (let i = 0; i < viel; i++) { const hoch = s.art === 'seifenblasen' || s.art === 'herzregen', v = (t * (.16 + (i % 5) * .04) + i * 197) % 1350, y = hoch ? 1950 - v : 640 + v; X.globalAlpha = ein; mittig(X, n, (i * 131) % 1000 + 40 + Math.sin(t * .0018 + i) * 24, y, 46 + (i % 4) * 14, Math.sin(t * .002 + i) * .4); }
    X.globalAlpha = 1; schild(540, 1060, danke, fuer, PINK, ein, 620);
  }
};
showsZeichnen = unterStudio(showsZeichnen);
// Straßenschilder: kleine Holzschilder statt großer Blechtafeln
strSchildBild = (name, senk) => {
  const key = name + (senk ? '|s' : ''); if (STR_BILD[key]) return STR_BILD[key];
  const f = NAH * Q0, m0 = document.createElement('canvas').getContext('2d'); m0.font = schrift(900, 8.5); const tw = Math.ceil(m0.measureText(name).width + 16), bw = tw + 6, bh = 20, c = document.createElement('canvas'); c.width = Math.ceil((senk ? bh : bw) * f); c.height = Math.ceil((senk ? bw : bh) * f);
  const b = c.getContext('2d'); b.setTransform(f, 0, 0, f, c.width / 2, c.height / 2); if (senk) b.rotate(-Math.PI / 2);
  b.fillStyle = 'rgba(60,35,10,.35)'; b.beginPath(); b.roundRect(-tw / 2 + 1, -5.5, tw, 14, 4); b.fill(); const g = b.createLinearGradient(0, -7, 0, 7); g.addColorStop(0, '#d9a468'); g.addColorStop(1, '#a86c38'); b.fillStyle = g; b.beginPath(); b.roundRect(-tw / 2, -7, tw, 14, 4); b.fill(); b.strokeStyle = '#7c4b22'; b.lineWidth = .9; b.stroke();
  b.font = schrift(900, 8.5); b.textAlign = 'center'; b.textBaseline = 'alphabetic'; b.fillStyle = 'rgba(80,45,15,.6)'; b.fillText(name, .3, 3.5); b.fillStyle = '#fffaf0'; b.fillText(name, 0, 3);
  return STR_BILD[key] = { cv: c, w: c.width / f, h: c.height / f };
};
// Farbrolle beim Streichen, Funken und Symbole laufen über die gemeinsamen Bilder
hausGestrichen = (p, pl, t, sa, q) => {
  if (cam.z >= 1.15) SCHILDER.push({ p, pl }); const e = q < .5 ? 2 * q * q : 1 - (-2 * q + 2) ** 2 / 2, br = HAUS_U(pl, p.stufe) * 1.7, kante = pl.x - br + br * 2 * e, h = hausHoehe(bauStufe(p.stufe), HAUS_U(pl, p.stufe));
  const teil = (x, farbe) => { X.save(); X.beginPath(); X.rect(x, pl.y - 260, 400, 420); X.clip(); haus({ ...p, farbe }, pl, t, true); X.restore(); };
  teil(kante, sa.alt || null); teil(kante - 400, sa.neu); setze(X, 'd/farbrolle', kante, pl.y - h * .4 + Math.sin(t * .02) * h * .3 + 14, 20);
  if (Math.random() < .35 && fx.length < 400) fx.push({ x: kante, y: pl.y - h * .4, vx: (Math.random() - .5) * 2.5, vy: -1 - Math.random() * 2, t: performance.now(), punkt: sa.neu, s: 2 + Math.random() * 2.5 });
};
// Glücksrad und Symbolkarten nutzen dieselben Farben, nur weicher
const radAlt = gluecksRad; gluecksRad = (t, y, e) => { X.fillStyle = 'rgba(60,30,10,.28)'; X.beginPath(); X.arc(543, y + 111, 104, 0, 7); X.fill(); { const g = X.createLinearGradient(0, y, 0, y + 210); g.addColorStop(0, '#ffe58a'); g.addColorStop(.5, '#f0ad24'); g.addColorStop(1, '#b8741a'); X.fillStyle = g; } X.beginPath(); X.arc(540, y + 104, 108, 0, 7); X.fill(); for (let i = 0; i < 20; i++) { const a = i / 20 * 6.283; X.fillStyle = (i + (t / 260 | 0)) % 2 ? '#fff7d0' : '#ff7a3a'; X.beginPath(); X.arc(540 + Math.cos(a) * 102, y + 104 + Math.sin(a) * 102, 3.6, 0, 7); X.fill(); } radAlt(t, y, e); const g = X.createRadialGradient(505, y + 60, 5, 540, y + 104, 100); g.addColorStop(0, 'rgba(255,255,255,.4)'); g.addColorStop(.6, 'rgba(255,255,255,0)'); X.fillStyle = g; X.beginPath(); X.arc(540, y + 104, 94, 0, 7); X.fill(); };
}
function neuEreignis(e) { if (e.typ === 'mjuep') cappyHops(); if (e.typ === 'niesen') cappyNiest(); if (e.typ === 'melone') cappySucht(); if (/^(neuHallo|follow|willkommen|umzug|meilenstein)$/.test(e.typ)) cappyHops(); if (e.typ === 'zustand' && e.s?.dorf) DORF = e.s.dorf; }
