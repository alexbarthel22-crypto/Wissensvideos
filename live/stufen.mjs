// Gebäudestufen: 500 gezeichnete Gebäude (seite/stufen.json, seite/bilder/h/NNN.webp), danach endlose Stufen auf der eigenen Insel.
// Anfangs steigt man fast mit jedem Kommentar auf, später dauert eine Stufe länger – ab der eigenen Insel bleibt der Abstand gleich.
import fs from 'node:fs';
export const NAMEN = JSON.parse(fs.readFileSync(new URL('./seite/stufen.json', import.meta.url), 'utf8'));
export const DORF = NAMEN.length;                                   // ab dieser Stufe: eigene Insel
export const INSEL_SCHRITT = 500;                                    // Muscheln je Insel-Stufe
export const ab = n => n <= DORF ? Math.round(.0004 * n ** 3 + .2 * n * n + 3 * n) : ab(DORF) + (n - DORF) * INSEL_SCHRITT;
export function stufeVon(m) {
  if (m >= ab(DORF)) return DORF + Math.floor((m - ab(DORF)) / INSEL_SCHRITT);
  let u = 0, o = DORF; while (o - u > 1) { const k = (u + o) >> 1; if (m >= ab(k)) u = k; else o = k; }
  return u;
}
const RANG = ['Insel', 'Hafeninsel', 'Garteninsel', 'Brückeninsel', 'Leuchtturm-Insel', 'Palastinsel', 'Perleninsel', 'Sterneninsel', 'Königsinsel'];
export function info(n) {
  n = Math.max(0, n | 0);
  if (n < DORF) return { name: NAMEN[n], ab: ab(n), art: NAMEN[n].split('-').pop() };
  const l = n - DORF, z = Math.floor(l / 10), r = RANG[Math.min(z, RANG.length - 1)], w = z < RANG.length ? l % 10 : l - (RANG.length - 1) * 10;
  return { name: w ? `${r} Stufe ${w + 1}` : r, ab: ab(n), art: r + z, insel: true };
}
// CFG.stufen[n] funktioniert weiter wie früher – nur ohne Ende
export const STUFEN = new Proxy({}, { get: (_, k) => k === 'length' ? DORF + 60 : /^\d+$/.test(String(k)) ? info(+k) : undefined });
