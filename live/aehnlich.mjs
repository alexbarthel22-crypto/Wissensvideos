// Ähnlich geschriebene Wörter erkennen: Tippfehler („leuchturm“), Buchstabendreher („muschle“) und „nach Gehör“ geschrieben („fulkan“, „sehpfertchen“)
import { normal } from './filter.mjs';
const klang = w => normal(w).replace(/qu/g, 'kw').replace(/ph/g, 'f').replace(/v/g, 'f').replace(/w/g, 'f').replace(/sch|sh/g, 's').replace(/ck|c(?!h)|q/g, 'k').replace(/tz|z/g, 'ts').replace(/dt|th/g, 't').replace(/x/g, 'ks')
  .replace(/y/g, 'i').replace(/ie/g, 'i').replace(/ai|ei/g, 'ei').replace(/aeu|oi/g, 'eu').replace(/([aeiou])h(?![aeiou])/g, '$1').replace(/ae/g, 'e').replace(/d\b/g, 't').replace(/g\b/g, 'k').replace(/b\b/g, 'p').replace(/(.)\1+/g, '$1');
function abstand(a, b) {                                  // fehlende, falsche, zusätzliche Buchstaben und Dreher zählen je 1
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
  }
  return d[a.length][b.length];
}
const TABU = new Set(['haus', 'hause', 'house', 'haut'].map(normal));   // „Haus“ ist immer das Haus, nie ein Tippfehler
// 0 = gleich, 1–3 = so viele Fehler, 9 = anderes Wort. Kurze Wörter: höchstens ein Fehler und gleicher Anfangsbuchstabe
export function fehler(text, wort) {
  const a = normal(text), b = normal(wort); if (!a || !b) return 9; if (a === b) return 0;
  if (b.length < 4 || a.length < 3 || TABU.has(a) || !/[aeiouy]/.test(a)) return 9;   // nur Mitlaute = von der Lückenwort-Tafel abgeschrieben
  const max = b.length <= 7 ? 1 : b.length <= 10 ? 2 : 3; if (Math.abs(a.length - b.length) > max + 1) return 9;
  const ka = klang(text), kb = klang(wort); if (ka === kb && ka.length >= 3) return 1;
  if (b.length <= 5 && a[0] !== b[0]) return 9;
  const n = Math.min(abstand(a, b), ka.length >= 5 ? abstand(ka, kb) + 1 : 9); return n <= max ? n : 9;
}
// Welches Wort aus der Liste ist gemeint? Nur, wenn es eindeutig am nächsten liegt
export function gemeint(text, liste) {
  const l = liste.map(w => [fehler(text, w), w]).filter(x => x[0] < 9).sort((x, y) => x[0] - y[0]);
  return l.length && (l.length === 1 || l[0][0] < l[1][0]) ? l[0][1] : null;
}
const ZAHLEN = ['null', 'eins', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf', 'dreizehn', 'vierzehn', 'fünfzehn', 'sechzehn', 'siebzehn', 'achtzehn', 'neunzehn', 'zwanzig'].map(normal);
export const alsZiffer = t => { const i = ZAHLEN.indexOf(normal(t)); return i < 0 ? null : String(i); };
