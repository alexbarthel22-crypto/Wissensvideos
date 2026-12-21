// Schimpfwortfilter für frei eingegebene Namen (z. B. Spitznamen von Haustieren).
// Text wird vereinfacht (Kleinbuchstaben, Umlaute, Zahlen-/Sonderzeichen-Tricks wie "sch31ss3", Trennzeichen, doppelte Buchstaben)
// und dann auf bekannte Schimpf-, Hass- und Sexualwörter geprüft.
const LEET = { "0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "8": "b", "@": "a", "$": "s", "!": "i", "|": "i", "+": "t" };
const norm = t => String(t || "").toLowerCase().replace(/ß/g, "ss").replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u")
  .normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[0-9@$!|+]/g, c => LEET[c] || c).replace(/[^a-z]/g, "").replace(/(.)\1+/g, "$1");
// Teilwörter (lang genug, damit kaum harmlose Treffer entstehen)
const TEIL = ["arsch", "scheis", "scheiss", "fick", "fotze", "hure", "nutte", "schlampe", "wichs", "wixer", "spast", "mongo", "missgeburt", "hurensohn", "bastard", "neger", "nigg", "nazi", "hitler", "siegheil", "heilhitler", "kanake", "schwuchtel", "pimmel", "schwanz", "penis", "vagina", "titte", "pisser", "kacke", "drecksau", "vollidiot", "idiot", "behindert", "pussy", "fuck", "shit", "bitch", "cunt", "asshole", "whore", "slut", "rape", "vergewalt", "porno", "blowjob", "dildo", "hitler", "gestapo", "ss", "verreck", "krepier", "lutsch", "sexy", "titten"].filter(w => w.length >= 4).map(w => norm(w)).filter(Boolean);
// Kurze Wörter nur als ganzes Wort
const GANZ = ["ss", "sex", "arsch", "fut", "tot", "dick", "hass", "pimmel", "geil"].map(norm);
export function unerlaubt(text) {
  const s = String(text || "");
  if (/https?:|www\.|\.(de|com|net|org|ru|io)\b|@/i.test(s)) return true;
  const n = norm(s); if (!n) return false;
  if (TEIL.some(w => n.includes(w))) return true;
  const toks = s.toLowerCase().split(/[^a-zäöüß0-9@$!|+]+/).map(norm).filter(Boolean);
  return toks.some(t => GANZ.includes(t));
}
