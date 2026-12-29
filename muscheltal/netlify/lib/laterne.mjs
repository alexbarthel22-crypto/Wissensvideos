// 🏮 Wunsch-Laternen (29.12.2026, Alex): Neujahrs-Event am Nordstrand der Haupt-Insel. Jede verknüpfte Person darf einmal am Tag einen frei
// geschriebenen Wunsch steigen lassen, bis 2. Januar 2027, 12 Uhr. Alle Wünsche zählen gemeinsam: Ziel 50, danach 75 und 100.
// "x/lat/<Tag>/<Name>" = {t: Zeitpunkt, w: Wunsch} · Lohn im Kontobuch: "b/<Name>/laterne/s<Stufe>/<Taler>" · Wünsche werden am 1.2.2027 gelöscht ("x/latweg" = erledigt)
export const LAT_BIS = Date.parse("2027-01-02T12:00:00+01:00"), LAT_WEG = Date.parse("2027-02-01T00:00:00+01:00"), LAT_MAX = 120;
/* [Wünsche, Taler, Gegenstand] – jede Person, die mindestens einen Wunsch abgeschickt hat */
export const LAT_STUFEN = [[50, 10], [75, 15, "titel_lichtblick"], [100, 25, "deko_himmelslaterne"]];
/* Eigener Wortfilter: anders als bei Haustiernamen (wortfilter.mjs) bleiben Doppelbuchstaben erhalten, sonst wären „Minute“, „weniger“ oder „Titel“ gesperrt */
const BOESE = ["arsch", "scheis", "scheiß", "schais", "fick", "fotze", "hure", "nutte", "schlampe", "wichs", "wixer", "wixxer", "spast", "mongo", "missgeburt", "mistgeburt", "bastard", "neger", "nigg", "nazi", "hitler", "siegheil", "kanake", "schwuchtel", "transe", "zigeuner", "pimmel", "schwanz", "penis", "vagina", "muschi", "titte", "pisser", "verpiss", "kacke", "drecksau", "idiot", "behindert", "pussy", "fuck", "shit", "bitch", "cunt", "asshole", "whore", "slut", "vergewalt", "porno", "blowjob", "dildo", "gestapo", "verreck", "krepier", "umbring", "abstech", "sexy", "orospu", "siktir", "kurwa", "hackfresse"];
const GANZ = ["sex", "fut", "hs", "huso", "hdf", "amk", "porn", "rape", "geil", "depp", "piss", "kys", "fck", "stirb"];
const HARMLOS = /^(barsch|marsch|harsch|mongole|kinder\p{L}*sexy)/u, LEET = { "0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s", "!": "i", "|": "i", "+": "t" };
function boese(t) {
  t = t.toLowerCase(); if (!/\p{L}/u.test(t)) return false;
  t = t.replace(/[0-9@$!|+]/g, c => LEET[c] || c).replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u").normalize("NFD").replace(/[\u0300-\u036f]/g, ""); if (HARMLOS.test(t)) return false;
  return [t.replace(/(.)\1{2,}/gu, "$1"), t.replace(/(.)\1{2,}/gu, "$1$1")].some(x => BOESE.some(b => x.includes(b)) || GANZ.includes(x));
}
/* Wunsch prüfen: Wort für Wort (sonst wäre „war schön“ gesperrt), dazu auseinander geschriebene Wörter, Links und Telefonnummern */
export function wunschPruefen(roh) {
  const w = String(roh || "").normalize("NFC").replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, " ").replace(/\s+/g, " ").trim();
  if ([...w].length < 3 || !/\p{L}/u.test(w)) return { grund: "kurz" };
  if ([...w].length > LAT_MAX) return { grund: "lang" };
  if (/https?:|www\.|\w\.(de|com|net|org|ru|io|me|gg)\b/i.test(w)) return { grund: "link" };
  if (/(\+?\d[\s\/.-]?){7,}/.test(w)) return { grund: "nummer" };
  const T = w.split(/[^\p{L}\p{N}@$!|+*]+/u).filter(Boolean).map(t => t.replace(/^@/, "").replace(/!+$/, "").replace(/\*/g, ""));
  let einzeln = ""; for (const t of [...T, "ENDE"]) { if ([...t].length === 1) { einzeln += t; continue; } if (einzeln.length > 2 && boese(einzeln)) return { grund: "wort" }; einzeln = ""; }
  if (T.some(boese)) return { grund: "wort" };
  return { w };
}
