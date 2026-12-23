// 📡 23.12.: Live-Anzeige – merkt sich bei jeder Buchung (oder Nachricht), bei WEM sich gerade etwas geändert hat.
// Marke: x/bew/<zeit>/<name>/<1 = von jemand anderem ausgelöst, 0 = selbst>. Der Live-Stand (muscheln.mjs → liveStand) rechnet nur
// diese Namen neu statt jedes Mal alle Buchungen aller Bewohner zu zählen.
const NACHRICHT = new Set(["klopfan", "geschenkt", "duellmeld", "preismeld", "duellein", "erfmeld", "paket", "danke", "like"]);
export function mitMarken(st) {
  const gemerkt = new Set();
  const w = Object.create(st);
  w.akteur = null;// handelnder Spieler (wird gesetzt, sobald er feststeht)
  const marke = (k, weg) => {
    const t = String(k).split("/");
    const n = t[0] === "b" ? t[1] : t[0] === "x" && !weg && NACHRICHT.has(t[1]) ? t[2] : t[0] === "x" && t[1] === "spiel" ? "_spiel" : t[0] === "c" ? t[1] : null;
    if (!n || gemerkt.has(n)) return null;
    gemerkt.add(n);
    return st.set("x/bew/" + Date.now() + "/" + n + "/" + (n === w.akteur ? 0 : 1), "1").catch(() => {});
  };
  w.get = (...a) => st.get(...a); w.list = (...a) => st.list(...a);
  // erst speichern, dann markieren – so sieht der Live-Stand die Buchung sicher
  w.set = async (k, ...a) => { const r = await st.set(k, ...a); await marke(k, false); return r; };
  w.delete = async (k) => { const r = await st.delete(k); await marke(k, true); return r; };
  return w;
}
// kurzer Fingerabdruck eines Namens: der öffentliche Live-Stand nennt so keine Namen, jeder Browser erkennt nur seinen eigenen
export const kurz = (n) => { let h = 2166136261; for (let i = 0; i < n.length; i++) { h ^= n.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); };
