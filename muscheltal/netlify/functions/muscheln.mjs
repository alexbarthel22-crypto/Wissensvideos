// Taler-Konten: Namen beanspruchen, Kontobuch, Login-Serie, Aufgaben, schwebende Muschel-Taler, Spenden.
// Jede Buchung ist ein eigener Eintrag mit festem Schlüssel "b/<name>/<art>/<kennung>/<betrag>" – der Betrag steht im Schlüssel,
// so ergibt sich der Kontostand aus einer einzigen Liste. Feste Schlüssel (z. B. login/2026-11-10) verhindern Doppelbuchungen.
import { getStore } from "@netlify/blobs";
import { mitMarken, kurz } from "../lib/bewegung.mjs";
import { JOBS, PALASTFEST, WOCHENZIELE, IDEENGEBER } from "../lib/jobs.mjs";
// 🎉 Palast-Fest: Start „YYYY-MM-DDTHH:MM“ in Berliner Zeit → ms
const berlinMs = (t) => { const g = Date.parse(t + ":00Z"); if (!isFinite(g)) return NaN; const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: "Europe/Berlin", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).formatToParts(new Date(g)).map(x => [x.type, x.value])); const als = Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute); return g - (als - g); };
function festStartStr(P,n){if(P.start)return P.start;const w=P.woechentlich;if(!w)return null;const ymd=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Berlin'}).format(new Date(n)),b=Date.parse(ymd+'T00:00:00Z');for(let d=-1;d<8;d++){const t=new Date(b+d*864e5);if(t.getUTCDay()!==w.tag)continue;const s=t.toISOString().slice(0,10)+'T'+w.zeit;if(berlinMs(s)+(P.dauer||60)*60000>n)return s;}return null;}/* 7.12.: wöchentlich (insel.json → palastfest.woechentlich {tag: 0=So…1=Mo, zeit}) */
const festJetzt = () => { const P = PALASTFEST || {}, n = Date.now(), st = festStartStr(P, n); if (!st) return false; const s = berlinMs(st); return n >= s && n < s + (P.dauer || 60) * 60000; };
import { BEWOHNER, NACHBARN, NACHBAR_GRUPPEN, SEIT, INSEL, INSEL_AB, EINGELADEN_VON, UMBENANNT, NEUAB, ERF_GUELTIG, ENTZUG, ENTZUG_ALLE, LISTE_AB, AUSGESCHLOSSEN } from "../lib/bewohner.mjs";
import { liveVergeben } from "./live.mjs";
import { KEKSE } from "../lib/keks.mjs";
import { CODES } from "../lib/codes.mjs";
import { UMZUG } from "../lib/umzug.mjs";
import { wegProzent } from "../lib/weg.mjs";
import { SHOP, HAUSTIERE } from "../lib/shop.mjs";
import { QUIZ } from "../lib/quiz.mjs";
import { belohnen, geloest, rueckkehr, annehmen, abgeben, meine, gewaehlt } from "../lib/vermisst.mjs";
import { LAT_BIS, LAT_WEG, LAT_STUFEN, wunschPruefen } from "../lib/laterne.mjs";
import { BW_VON, BW_BIS, BW_ICH, BW_ALLE } from "../lib/bauwahn.mjs";
import { unerlaubt } from "../lib/wortfilter.mjs";

// Schlüssel gilt: der vom Beanspruchen (h) oder einer aus einer Anmeldung mit Name + PIN (hs, höchstens 5 Geräte)
// 🧪 Testspieler: nur mit dem geheimen Code von Alex' Gerät (hier nur der SHA-256)
/* 🥠 28.12. (Alex): Die ersten 300 bekommen alle einen anderen Spruch. Jede vergebene Nummer liegt unter x/keksnr/<nr>/<name>.
   Greifen zwei gleichzeitig nach derselben Nummer, sieht mindestens einer beide Einträge und nimmt eine andere. Danach entscheidet der Zufall. */
async function keksNr(store, nm) {
  const zufall = () => Math.floor(Math.random() * KEKSE.length); if (nm === TST) return zufall();
  for (let v = 0; v < 6; v++) {
    const weg = new Set((await liste(store, "x/keksnr/")).map(k => +k.split("/")[2])), frei = KEKSE.map((_, i) => i).filter(i => !weg.has(i)); if (!frei.length) return zufall();
    const i = frei[Math.floor(Math.random() * frei.length)], pre = "x/keksnr/" + i + "/"; await store.set(pre + nm, "1");
    if ((await liste(store, pre)).length === 1) return i;
    await store.delete(pre + nm);
  }
  return zufall();
}
const CPFZ = new Map();// letzte getippte Cappy-Frage je Name (nur Zeit)
const TST = "test.muschel", ohneTest = L => L.filter(k => !k.split("/").includes(TST));// 🧪 24.12.: Testspieler zählt nirgends mit (Events, Forschung, Weltenbaum, Sandburg, Inselkasse, Duelle, Einladungen)
const testOk = async d => (await sha(String(d.test || ""))) === "cd83e68f662ac07d487af405bd46f7fa90f75dd338ac4b4da95d441131ab07e7";
const tokOk = (c, h) => !!c && (c.h === h || (Array.isArray(c.hs) && c.hs.includes(h)));
// Angemeldet bleiben: Name + Schlüssel zusätzlich als HttpOnly-Cookie (nur der Server liest es). Leert der Browser seinen
// Seitenspeicher (z. B. Safari nach 7 Tagen ohne Besuch), stellt die Seite die Anmeldung damit still wieder her – die PIN
// braucht man so nur beim Wechsel in einen anderen Browser oder auf ein anderes Handy.
const mitCookie = (res, nm, token) => { res.headers.append("set-cookie", "mt-k=" + encodeURIComponent(nm + "|" + token) + "; Max-Age=157680000; Path=/api/muscheln; HttpOnly; Secure; SameSite=Lax"); return res; };
// 10.12.: öffentliche Stände (Events, Forschung) dürfen 30 s im Netlify-Zwischenspeicher liegen – spart Server-Aufrufe bei vielen Besuchern
const jsonCdn = (d) => new Response(JSON.stringify(d), { status: 200, headers: { "content-type": "application/json", "cache-control": "public, max-age=0, must-revalidate", "netlify-cdn-cache-control": "public, s-maxage=30, stale-while-revalidate=60" } });
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
// 🔨 2.1.2027 (Alex): „Deine Hütte wird gebaut“ – sofort mitspielen mit eingetipptem Namen, bestätigt erst die nächste Followerliste.
// x/bau/<name> = {ts, q (tt/ig), kt, von}. Fehlt der Name in einer Liste, die nach dem Eintragen eingespielt wurde, ist der Bau abgebrochen.
// 6 Stunden Puffer: Die Liste wird etwas früher heruntergeladen als eingespielt.
const bauAlt = B => !B || !(B.ts >= LISTE_AB - 6 * 36e5), imBau = n => !!n && !n.startsWith("~") && n !== TST && n !== "echter.alex" && !BEWOHNER.has(n);
// Im Bau gesperrt: alles, was anderen Talern bringt oder den (ungeprüften) Namen anderen zeigt
const BAU_NIE = AUSGESCHLOSSEN;
const BAUZU = new Set(["schenken", "geschenk", "like", "gruss", "klopf", "duellNeu", "duellAn", "duellAblehnen", "duellGeteilt", "spende", "laterne", "vermAn", "premium", "keksstory"]);
const NAME = /^@[a-z0-9._]{1,40}$/;
const DEZEMBER = () => { if (process.env.ADVENT_TEST === "1") return true; const p = new Intl.DateTimeFormat("en-GB", { timeZone: TZ, month: "numeric", day: "numeric" }).formatToParts(new Date()), g = k => +p.find(x => x.type === k).value; return g("month") === 12 || (g("month") === 1 && g("day") <= 23); };// 🎄 Winter-Herz nur im Dezember
const XMASZEIT = () => DEZEMBER();// ❄️ Winter-Platz an der Hütte: 1.12. bis 23.1. (28.12., Alex: angelegte Deko bleibt stehen)
function zufallHash(x, y) { let h = (x * 374761393 + y * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }// gleiche Formel wie hash() in der App (Regatta-Sieger)
// 👻 Geisterschiff: eine Stunde pro Nacht (gleiche Formel wie geistStd() in der App); h = Stunden seit 1.1.2026 UTC
const geistStunde = h => { const ms = Date.UTC(2026, 0, 1) + h * 36e5, z = new Date(ms).toLocaleString("sv-SE", { timeZone: "Europe/Berlin" }), H = +z.slice(11, 13), ab = new Date(ms - (H < 12 ? 12 * 36e5 : 0)).toLocaleDateString("sv-SE", { timeZone: "Europe/Berlin" }), n = Math.floor(Date.parse(ab + "T12:00:00Z") / 864e5), m = +ab.slice(5, 7), L = m >= 5 && m <= 8 ? [23, 0, 1] : [20, 21, 22, 23, 0, 1]; return H === L[Math.floor(zufallHash(n, 613) * L.length)]; };
const regattaStart = h => h * 3600 + Math.floor(zufallHash(h, 77) * 24) * 150 + 6;// Sekunden seit 1.1.2026 – feste Startzeit (App reserviert diesen Platz im Zeitplan)
async function regattaSieger(store, h) {/* geheim: je Stunde aus einem Server-Geheimnis; wird erst nach Ablauf der Tipp-Zeit verraten */
  let sec = await store.get("x/regattasecret");
  if (!sec) { await store.set("x/regattasecret", crypto.randomUUID() + crypto.randomUUID()); sec = await store.get("x/regattasecret"); }
  return parseInt((await sha(sec + ":" + h)).slice(0, 8), 16) % 5;
}
const JOBNEU = new Set(["ajana.mrsli06", "buddiesmum91", "wilma.bchmn", "lara_lara199", "e.l0780", "sam5961059", "_bxsti7", "nxemi.blk", "_luisa906", "benjiweimerskirc", "keineahnung1.7", "jj8090.30", "litreally_nightwing", "dilara.kss1", "frosiafrosiafrosia", "miriamm.296", "swg.seliii", "talia.ksr", "johanna_8.12", "ilvana.esn45", "ce_bear_", "l4n4.2202", "luana.mus1c"]);// 27.12.: bekommen „Traumjob gesucht“ einmalig beim nächsten Login
const GAST_ERF = new Set(["AUF", "UNTER", "SCOOT", "BRUCH", "PIZZA", "FAULPELZ", "NACHT", "FRUEH", "TIEFSEE", "REGENGANG", "COZY", "LEBKUCHEN", "MOND", "AHNEN", "WETTERLEUCHT", "PFAU", "BEWERBER"]);// 26.12.: als Gast möglich, beim Verknüpfen übernommen
const ERF_CLIENT = new Set(["PLEITE", "CARDIO", "PFAU", "DELFIN", "SCHMETTER", "TINTE", "LUPE", "AUF", "UNTER", "CAPFUND", "JOBRADAR", "BEWERBER", "IDEENSCOUT", "SCOOT", "SCHOEPFER", "WAL", "SCHILD", "MOND", "NACHT", "FRUEH", "TIEFSEE", "TUER", "REGENGANG", "LEBKUCHEN", "SCHNAPS", "BRUCH", "FAULPELZ", "PIZZA", "COZY", "AHNEN", "WETTERLEUCHT", "ANGEKOMMEN"]);
const STICKER = new Set(["palast", "doener", "bar", "villa", "acai", "werkstatt", "baeckerei", "nagel", "markt", "kiosk", "boba", "pizza", "tierheim", "hotel", "yacht", "cocobay", "kokosbad", "coast", "kokos", "cococare", "katzencafe", "friseur", "matcha", "palmcourt", "gym", "ev_pilates", "sunkenpearl", "angeln_sp", "angeln_wb", "dach", "angeln_kokos", "gaming", "feuer", "anleger", "gpearl", "ev_wochenmarkt", "ev_flohmarkt", "ev_konzert", "ev_feuerwerk", "sandburg", "angeln", "ev_kino", "ev_quiz", "ev_sunset", "ev_yoga", "ev_turnier", "ev_clubnacht", "ev_palastfest", "seestern", "geheimtuer", "advent", "nv_capy", "nv_otter", "nv_papagei", "nv_ballon", "nv_qualle", "nv_gluehw", "nv_geist"]);
const SERIE = [3, 4, 6, 8, 10, 12, 22, 8, 9, 10, 11, 12, 15, 35];// 27.12.: 14 Tage; ab Tag 15 wieder von vorn, je volle 14 Tage am Stück +1 pro Tag (höchstens +10)
const SERTAGE = [3, 7, 14, 21, 30, 50, 75, 100, 150, 200, 365];// Erfolge TAG<n>
// 🎣 Angelstellen: je Insel eigene Fänge in den Güteklassen 0 Gewöhnlich … 8 Kosmisch (kein Einzigartig). Manche beißen nur zu
// bestimmter Tageszeit (Berlin) oder bei bestimmtem Wetter (Hamburg, vom Server geprüft). Nur selten gibt es zusätzlich 1–3 Muschel-Taler.
const WETTERFANG = new Set(["regen", "sturm", "sonne"]);
const GUETE = [30, 22, 15, 11, 8, 6, 4, 2.4, 1.2, 0.4];
export const FISCHE = {stiefel: [0, 0, ""], sardine: [0, 0, ""], qualle: [0, 0, ""], krabbe: [1, 0, ""], seestern: [1, 0, ""], kugel: [2, 0, ""], tinte: [2, 0, "nacht"], hummer: [3, 0, ""], kompass: [3, 0, "regen"], hai: [4, 0, ""], schluessel: [4, 0, "morgen"], ring: [5, 0, ""], amphore: [5, 0, "sturm"], geist: [6, 0, "nacht"], krone: [7, 0, "morgen"], mondfisch: [8, 0, "klarnacht"], treibholz: [0, 1, ""], garnele: [0, 1, ""], seegras: [0, 1, ""], schnecke: [1, 1, ""], schwamm: [1, 1, ""], clown: [2, 1, ""], kokosnuss: [2, 1, "sonne"], okto: [3, 1, ""], koralle: [3, 1, "sonne"], anker: [4, 1, ""], auster: [4, 1, "regen"], dreizack: [5, 1, ""], muenze: [5, 1, "abend"], drache: [6, 1, "sturm"], diamant: [7, 1, "nacht"], sternfisch: [8, 1, "klarnacht"], sp_falter: [0, 2, ""], sp_pottwal: [2, 2, ""], sp_laterne: [4, 2, "nacht"], sp_kiste: [5, 2, "regen"], sp_sturmperle: [6, 2, "sturm"], wb_blatt: [0, 3, ""], wb_wurzelaal: [1, 3, ""], wb_eichel: [2, 3, ""], wb_moos: [3, 3, ""], wb_tropfen: [4, 3, "regen"], wb_sonne: [4, 3, "sonne"], wb_gluehw: [6, 3, "nacht"], wb_karpfen: [7, 3, "fest"], vm_karpfen: [6, 0, "vollmond"], vm_rochen: [6, 1, "vollmond"], vm_qualle: [6, 2, "vollmond"], vm_forelle: [6, 3, "vollmond"], nb_rochen: [6, 2, "nebel"], nb_schleier: [6, 2, "nebel"], nb_karpfen: [6, 3, "nebel"], nb_forelle: [6, 3, "nebel"], sp_nautilus: [1, 2, ""], sp_seepferd: [2, 2, ""], sp_fetzen: [3, 2, "abend"], sp_kraken: [7, 2, "sturm"], sp_galaxie: [8, 2, "klarnacht"], wb_bernstein: [5, 3, "morgen"], wb_samen: [8, 3, "klarnacht"]};// 27.12.: 7 neue Fänge füllen bei Sunken Pearl und Weltenbaum die fehlenden Güteklassen
// 📏 14.12.: Größen in cm für alles Lebende, das man angeln kann [min, max]. Stufe nach Zufalls-Perzentil p:
// p < 5 % Winzling · 5–80 % Normal · 80–95 % Groß · 95–99 % Riesig · ab 99 % Rekordverdächtig. Größe = Dreiecksverteilung (Spitze bei 40 %).
export const FGR = { wb_eichel:[1,5],schnecke:[1,12],garnele:[2,15],wb_gluehw:[2,10],sp_laterne:[3,15],krabbe:[4,20],clown:[5,14],seestern:[6,40],sp_falter:[8,22],sardine:[8,25],qualle:[5,60],schwamm:[5,50],auster:[5,30],koralle:[5,40],kugel:[10,50],wb_moos:[10,60],sternfisch:[10,80],drache:[20,45],hummer:[20,65],tinte:[15,90],wb_wurzelaal:[20,120],wb_karpfen:[30,110],okto:[30,200],hai:[40,120],mondfisch:[80,330],sp_pottwal:[300,600],vm_karpfen:[25,95],vm_rochen:[40,180],vm_qualle:[15,90],vm_forelle:[20,75],nb_rochen:[45,190],nb_schleier:[12,55],sp_nautilus:[8,27],sp_seepferd:[4,30],sp_fetzen:[15,40],sp_kraken:[40,150],nb_karpfen:[25,100],nb_forelle:[20,80] };
function fischGroesse(f, p) {
  const g = FGR[f]; if (!g) return null;
  const c = 0.4, q = p < c ? Math.sqrt(p * c) : 1 - Math.sqrt((1 - p) * (1 - c)), roh = g[0] + (g[1] - g[0]) * q;
  return { cm: g[1] <= 20 ? Math.round(roh * 10) / 10 : Math.round(roh), stufe: p < 0.05 ? 0 : p < 0.8 ? 1 : p < 0.95 ? 2 : p < 0.99 ? 3 : 4 };
}
const zz = () => crypto.getRandomValues(new Uint32Array(1))[0] / 2 ** 32;
const SONDERFANG = new Set(["vollmond", "nebel", "fest"]);// zählen nicht zu den normalen Güteklassen, sondern haben je Bedingung zusammen eine feste Chance
const PRO = {}; for (const [t, i, b] of Object.values(FISCHE)) if (!SONDERFANG.has(b)) PRO[i + "/" + t] = (PRO[i + "/" + t] || 0) + 1;// Fänge je Insel und Güteklasse
const ERKC = new Map();// letzte Erkunden-Prüfung je Person
let WJ = { t: 0, code: 0, wind: 0 };
async function wetterJetzt() {
  if (Date.now() - WJ.t < 6e5) return WJ;
  try { const r = await fetch("https://api.open-meteo.com/v1/forecast?latitude=" + WLAT + "&longitude=" + WLON + "&current=weather_code,wind_speed_10m&timezone=GMT&forecast_days=1"); const j = await r.json(); WJ = { t: Date.now(), code: j.current.weather_code, wind: j.current.wind_speed_10m }; } catch (e) {}
  return WJ;
}
// 🌕 echte Mondphase, gleiche Formel wie vorlage.html (mondAlter/vollmond)
function vollmondJetzt(jetzt = Date.now()) { const h = Number(new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Berlin", hour: "2-digit", hour12: false }).format(new Date(jetzt))) % 24, ms = jetzt - jetzt % 36e5 + (h >= 12 ? 24 - h : -h) * 36e5;/* ganze Nacht, entschieden an ihrer Mitternacht */ const S = 29.530588853, a = ((ms - Date.UTC(2000, 0, 6, 18, 14)) / 864e5) % S; return Math.abs((a < 0 ? a + S : a) - 14.765) < .75; }
function bedingungOk(b, w, h) {
  const c = w.code, regen = (c >= 51 && c <= 67) || (c >= 80 && c <= 82) || c >= 95, klar = c <= 2, nacht = h >= 22 || h < 5;
  if (!b) return true;
  if (b === "nacht") return nacht; if (b === "morgen") return h >= 5 && h < 9; if (b === "abend") return h >= 18 && h < 22;
  if (b === "nebel") return c === 45 || c === 48;/* 🌫️ 23.12.: Nebel-Fische – nur bei echtem Nebel */
  if (b === "vollmond") return (h >= 20 || h < 6) && vollmondJetzt();/* 🌕 23.12.: Vollmond-Fische */
  if (b === "fest") return festJetzt();/* 3.12.: Kronen-Karpfen nur während des Palast-Fests */
  if (b === "regen") return regen; if (b === "sturm") return c >= 95 || w.wind >= 35; if (b === "sonne") return klar && h >= 8 && h < 18; if (b === "klarnacht") return klar && nacht;
  return false;
}
async function fischZiehen(insel, bonus = 0) {// bonus: 🪱 Premium-Köder – Chance auf „Selten“ oder besser um so viel höher (0.1 = +10 Prozentpunkte)
  const w = await wetterJetzt(), h = Number(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", hourCycle: "h23" }).format(new Date()));
  const L = Object.entries(FISCHE).filter(([, [t, i, b]]) => i === insel && bedingungOk(b, w, h));
  // 24.11.: Wetter-Fänge (Regen, Sturm, Sonne) sind bei ihrem Wetter 3× so wahrscheinlich – man hat ja nur einen Versuch am Tag; Tageszeit-Fänge unverändert
  const vmG = L.reduce((a, [, [t, i, b]]) => SONDERFANG.has(b) ? a : a + GUETE[t] / PRO[i + "/" + t] * (WETTERFANG.has(b) ? 3 : 1), 0) * .25;// Vollmond-Fisch: 20 % Chance; Nebel-Fische: zusammen 20 % (2 je Insel)
  const nbN = L.filter(([, [, , b]]) => b === "nebel").length;
  const gw0 = (t, i, b) => b === "vollmond" || b === "fest" ? vmG :/* 28.12. (Alex): Kronen-Karpfen beim Palast-Fest: 20 % */ b === "nebel" ? vmG / nbN : GUETE[t] / PRO[i + "/" + t] * (WETTERFANG.has(b) ? 3 : 1);
  let fS = 1, fN = 1; if (bonus) { let a = 0, s0 = 0; for (const [, [t, i, b]] of L) { const g = gw0(t, i, b); s0 += g; if (t >= 2) a += g; } const q = a / s0; if (q > 0 && q < 1) { const z = Math.min(.95, q + bonus); fS = z / q; fN = (1 - z) / (1 - q); } }
  const gw = (t, i, b) => gw0(t, i, b) * (t >= 2 ? fS : fN);
  const sum = L.reduce((a, [, [t, i, b]]) => a + gw(t, i, b), 0), r = zz() * sum; let s = 0;
  for (const [id, [t, i, b]] of L) { s += gw(t, i, b); if (r < s) return id; } return L[0][0];
}
// 🪱 Köder (Meerkauf): Vorrat in x/koeder/<name>/<sorte>
const KOEDER = { premium: 1, riesen: 1 }, KOEDER_MAX = 3;
// 🏷️ Meerkauf-Preise und Angebot der Woche: jeden Montag ist reihum ein anderer Artikel günstiger
const MEER = { retter: [16, 2], premium: [10, 1], regal: [40, 3], riesen: [10, 1] };// [Preis, Rabatt im Angebot]
const MEERW = ["retter", "premium", "ticket", "regal", "riesen"];// 27.12.: 5 Wochen reihum, mit eigener Ticket-Woche (+3: laufende und nächste Woche bleiben, wie sie waren)
const TICKP = { silber: [54, 60], gold: [117, 130], goldS: [63, 70] };// Fähren-Tickets [im Angebot, normal]; goldS = mit Silber
const meerAngebot = heute => MEERW[(Math.floor(Date.parse(woche(heute) + "T12:00:00Z") / 6048e5) + 3) % 5];
const tickPreis = (k, heute) => TICKP[k][meerAngebot(heute) === "ticket" ? 0 : 1];
const tickM = (nm, k, heute) => meerAngebot(heute) === "ticket" ? tickPreis(k, heute) : mitP(nm, "Meerkauf", TICKP[k][1]);
const meerPreis = (k, heute) => MEER[k][0] - (meerAngebot(heute) === k ? MEER[k][1] : 0);
const meerM = (nm, k, heute) => meerAngebot(heute) === k ? meerPreis(k, heute) : mitP(nm, "Meerkauf", MEER[k][0]);// Angebot der Woche: kein Mitarbeiter-Rabatt obendrauf
const meerInfo = heute => ({ k: meerAngebot(heute), p: Object.fromEntries(Object.keys(MEER).map(k => [k, [meerPreis(k, heute), MEER[k][0]]]).concat(Object.keys(TICKP).map(k => [k, [tickPreis(k, heute), TICKP[k][1]]]))) });
const koederN = async (st, nm, k) => Number((await st.get("x/koeder/" + nm + "/" + k)) || 0) || 0;
const TUNPREIS = [0, 95];// gleiche Preise wie TUNP in vorlage.html
const tuneVon = B => { const o = {}; for (const e of B) if (e.art === "tuning") { const i = e.id.lastIndexOf("."), f = e.id.slice(0, i), s = Number(e.id.slice(i + 1)); if (s > (o[f] || 0)) o[f] = s; } return o; };
const koederTag = (B, heute) => { const o = { tag: heute }; for (const k in KOEDER) o[k] = B.filter(e => e.art === "koeder" && e.id.startsWith(heute + "-") && e.id.endsWith("-" + k)).length; return o; };// 24.12.: heute gekauft, ab 0 Uhr wieder 0
const koederAlle = async (st, nm) => { const K = Object.keys(KOEDER), N = await Promise.all(K.map(k => koederN(st, nm, k))); return Object.fromEntries(K.map((k, i) => [k, N[i]])); };
// 🏰 Sandburg: Woche Mo–So; Sonntag ab 18 Uhr holt die Flut die Burg (dann kein Bauen)
function flutJetzt() { const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: "Europe/Berlin", weekday: "short", hour: "2-digit", hourCycle: "h23" }).formatToParts(new Date()).map(x => [x.type, x.value])); return p.weekday === "Sun" && +p.hour >= 18; }
const TZ = "Europe/Berlin";
const tag = (t = Date.now()) => new Intl.DateTimeFormat("sv-SE", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date(t));
const gestern = (d) => { const t = new Date(d + "T12:00:00Z"); t.setUTCDate(t.getUTCDate() - 1); return t.toISOString().slice(0, 10); };
const woche = (d) => { const t = new Date(d + "T12:00:00Z"), w = (t.getUTCDay() + 6) % 7; t.setUTCDate(t.getUTCDate() - w); return t.toISOString().slice(0, 10); };
async function sha(s) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join(""); }
// Regenbogen: stimmt die Kennung mit der letzten Regenstunde (Hamburg, letzte 3 Std.) überein und ist es jetzt trocken?
const WLAT = 53.592, WLON = 9.949;
// 🌠 Sternschnuppen-Nacht? (gleiche Formel wie in vorlage.html)
function sternNacht(d){const n=Math.floor(Date.parse(d+'T12:00:00Z')/864e5)+3,t=n%7,w=(n-t)/7,h=k=>{let x=Math.imul(w*31+k*977+7,2654435761);x=Math.imul(x^x>>>15,2246822519);x^=x>>>13;return x>>>0;},a=h(1)%7;return t===a||h(2)%2===1&&t===(a+2+h(3)%4)%7;}
async function regenEnde(id) {
  if (process.env.RB_TEST === "1" && id === "test") return true; // nur lokal zum Testen
  if (!/^\d{4}-\d\d-\d\dT\d\d:00$/.test(id)) return false;
  try {
    const r = await fetch("https://api.open-meteo.com/v1/forecast?latitude=" + WLAT + "&longitude=" + WLON + "&hourly=precipitation&past_hours=3&forecast_hours=1&timezone=GMT&forecast_days=1");
    const j = await r.json(), P = j.hourly.precipitation, Z = j.hourly.time;
    let i = P.length - 2; while (i >= 0 && !(P[i] > .1)) i--;
    return i >= 0 && !(P[P.length - 1] > .1) && Z[i] === id;
  } catch (e) { return false; }
}
// Flaschenpost: Frage und Antwort-Reihenfolge hängen von Name und Flasche ab (jeder bekommt eine andere Frage)
function quizH(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
function quizFrage(nm, fl) {
  const Q = QUIZ[quizH(nm + "|" + fl) % QUIZ.length], o = Q.a.map((t, i) => [t, i]);
  if (o.length > 2) for (let i = o.length - 1; i > 0; i--) { const j = quizH(nm + fl + "#" + i) % (i + 1); [o[i], o[j]] = [o[j], o[i]]; }
  return { q: Q.q, a: o.map(x => x[0]), r: o.findIndex(x => x[1] === Q.r) };
}
async function liste(store, prefix) { const out = []; let cursor; do { const r = await store.list({ prefix, cursor }); out.push(...r.blobs.map(b => b.key)); cursor = r.cursor; } while (cursor); return out; }

// Job-Zuschlag pro Login-Tag: Team +2, Leitung +3, Ämter (Bürgermeister/in, Palast-Leitung …) +4
/* 🏷️ 25.12.: Mitarbeiter-Rabatt: 10 % auf alles im eigenen Laden (aufgerundet zugunsten der Person), nicht auf schon Reduziertes. Gleiche Rechnung wie mitP in vorlage.html */
const RABORT = { mode: "Coast & Cotton", frisur: "Föhn & Flut", tier: "Tierheim Pfotenkuss" };// Shop-Kategorie → Laden
const rab10 = p => p > 1 ? p - Math.ceil(p / 10) : p;
const mitP = (nm, ort, p) => { const J = ort && job(nm); return J && J.ort === ort ? rab10(p) : p; };
function job(nm) {
  const j = JOBS[nm]; if (!j) return null;
  if (j[2] && Date.parse(j[2] + ":00+01:00") <= Date.now()) return null;
  const b = (j[0] || "").toLowerCase(), o = j[1] || "";
  const z = /bürgermeister|palast/.test(b) || /palast/i.test(o) && b !== "team" ? 4 : /^(leitung|inhaber)/.test(b) ? 3 : 2;
  return { beruf: j[0] || "", ort: o, z };
}
// Kontobuch lesen: Einträge mit Art, Kennung, Betrag
// 🎣 letzter Fang an einer Angelstelle: { f: Fisch, t: Zeit (ms) } – alte Fänge ohne Zeit zählen ab Mitternacht ihres Tages
const ANGEL_PAUSE = 6 * 3600 * 1000;
function angelLetzt(B, i) {
  let best = { f: null, t: 0 };
  for (const e of B) {
    if (e.art !== "angeln") continue;
    const u = e.id.indexOf("_"), tg = e.id.slice(0, u), st = Number(tg.slice(tg.lastIndexOf("-") + 1));
    if (st !== i) continue;
    const [f, ms] = e.id.slice(u + 1).split("~"), t = ms ? Number(ms) : (Date.parse(tg.slice(0, 10) + "T00:00:00+01:00") || 0);
    if (t > best.t) best = { f, t };
  }
  return best;
}
// 🎉 2.1.2027: zum Palast-Fest ab 19 Uhr darf am Weltenbaum noch einmal geangelt werden, wer heute schon vorher dort war
const FEST_WB = Date.parse("2027-01-02T19:00:00+01:00");
const angelAb = (B, i) => { const l = angelLetzt(B, i), j = Date.now(); return !l.t || (i === 3 && j >= FEST_WB && j < FEST_WB + 5 * 36e5 && l.t < FEST_WB) ? 0 : l.t + ANGEL_PAUSE; };
const TIERFUND_MAX = 3, TIERFUND_TAG = 10;// 17.12.: höchstens 3 Funde pro Stunde (gleitend) und 10 pro Tag
async function tfStunde(store, nm) { let a = []; try { a = JSON.parse((await store.get("x/tfh/" + nm)) || "[]"); } catch (e) {} const g = Date.now() - 3600e3; return a.filter(t => t > g); }
// 🌳 Weltenbaum (3.12.): Stufen (im Spiel geheim, man sieht nur den Fortschritt bis zur nächsten)
const WB_STUFEN = [100, 500, 1500, 3000];
async function wbInfo(store, nm) {
  // 3.12. (Tempo): nur die Güsse von heute auflisten; die Summe aller früheren Tage steht im Zwischenspeicher x/wbalt (einmal am Tag neu gezählt)
  const heute = tag(), [L, alt0] = await Promise.all([liste(store, "x/giess/" + heute + "/"), store.get("x/wbalt")]);
  let alt = null; try { alt = JSON.parse(alt0 || "null"); } catch (e) {}
  if (!alt || alt.tag !== heute || !alt.ot) { const A = ohneTest(await liste(store, "x/giess/")); alt = { tag: heute, ot: 1, n: A.filter(k => k.split("/")[2] !== heute).length }; try { await store.set("x/wbalt", JSON.stringify(alt)); } catch (e) {} }
  const nH = ohneTest(L).length, gesamt = alt.n + nH, stufe = WB_STUFEN.filter(x => gesamt >= x).length, ziel = WB_STUFEN[stufe] || null, ab = stufe ? WB_STUFEN[stufe - 1] : 0;
  return { gesamt, stufe, ab, ziel, heute: nH, ich: nm ? L.includes("x/giess/" + heute + "/" + nm) : false };
}
// 🧁 Bäckerei-Ofen (3.12.): kostenlos backen, Vorratskammer (3 Plätze, im Inventar), verschenken (Paket vor der Hütte), mittwochs 6–12 Uhr verkaufen
const GEBAECK = { muffin: { n: "Muffin", h: 2, p: 4 }, kuchen: { n: "Muschelkuchen", h: 4, p: 7 }, torte: { n: "Torte", h: 8, p: 10 } };
const PAKET_MAX = 5, vorratMax = async (st, nm) => (await liste(st, "b/" + nm + "/regal/")).length ? 4 : 3;// 🍪 4 Plätze mit Keksregal (Meerkauf)
const marktOffen = () => { if (process.env.MARKT_TEST) return true; const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: "Europe/Berlin", weekday: "short", hour: "2-digit", hourCycle: "h23" }).formatToParts(new Date()).map(x => [x.type, x.value])); return (p.weekday === "Wed" && +p.hour >= 6 && +p.hour < 12) || (p.weekday === "Sat" && +p.hour >= 10 && +p.hour < 18); };// 25.12.: auch samstags am Gebäckstand auf dem Flohmarkt
const jget = async (st, k, def) => { try { const v = await st.get(k); return v ? JSON.parse(v) : def; } catch (e) { return def; } };
async function ofenInfo(store, nm, melden) {
  const [ofen, vorrat, pk, dk, max] = await Promise.all([jget(store, "x/ofen/" + nm, null), jget(store, "x/vorrat/" + nm, []), liste(store, "x/paket/" + nm + "/"), melden ? liste(store, "x/danke/" + nm + "/") : [], vorratMax(store, nm)]);
  const pakete = (await Promise.all(pk.map(async k => ({ id: k.split("/")[3], ...(await jget(store, k, {})) })))).filter(x => x.s).sort((a, b) => a.t - b.t);
  const danke = [];
  for (const k of dk) { const x = await jget(store, k, null); if (x) danke.push(x); await store.delete(k); }
  return { ofen: ofen ? { s: ofen.s, fertig: ofen.t + GEBAECK[ofen.s].h * 3600e3 } : null, vorrat, max, pakete: pakete.map(x => ({ id: x.id, s: x.s, von: "@" + x.von, dk: !!x.dk })), danke, markt: marktOffen() };
}
// 🧺 Reuse (2.12.)
const REUSE_PREIS = 99, REUSE_DAUER = 8 * 3600e3;
async function reuseInfo(store, nm, B) {// 17.12.: jede Angelstelle hat ihre eigene Reuse (einzeln kaufen, einzeln auslegen)
  const st = await Promise.all([0, 1, 2, 3].map(async i => {
    const hat = B.some(e => e.art === "reuse" && (e.id === "kauf" + i || (i === 0 && e.id === "kauf")));
    let aus = null; try { aus = JSON.parse((await store.get("x/reuse/" + nm + "/" + i)) || "null"); } catch (e) {}
    return { hat, fertig: hat && aus ? aus.t + REUSE_DAUER : null };
  }));
  return { preis: REUSE_PREIS, st };
}
// 🔬 Forschungsstation (1.12.): gemeinsame Forschungspunkte aller Bewohner. Je Person höchstens 25 Punkte am Tag.
// Tageswerte je Person: x/fpt/<tag>/<name>; vergangene Tage werden zu x/fpday/<tag> = {name: punkte} zusammengefasst.
const FORSCH_STUFEN = [15000, 40000, 90000, 180000], FORSCH_MAX = 100;
// 20.12.: Erfolge für Gemeinschaft + Forschen (Starthilfe, Baumgießer, Rundum-Forscher)
const ERFW_NEU = { STARTHILFE1: 10, STARTHILFE2: 15, STARTHILFE3: 25, GIESSER1: 5, GIESSER2: 10, GIESSER3: 15, FORSCHALL: 5,
  // 22.12.: Gemeinschafts-Erfolge
  BEGRUESS: 5, PATE1: 5, PATE2: 5, PATE3: 5, WECKRUF: 10, GUTNACHBAR: 5, GEGENLIEBE: 5, BUMMLER1: 5, BUMMLER2: 5, BUMMLER3: 5, BUMMLER4: 5, BUMMLER5: 5, TAUSCH: 5, VOLLHAUS: 10, GIESSBANDE: 10, RUECKENWIND: 0, LEUCHTFEUER: 0,
  // 23.12.: Angeln, Sternschnuppen, Meerkauf, Haustiere
  MONDFAENGER: 5, NEBELFAENGER: 5, WUNSCH: 5, GLUECKGLAS: 5, GEISTER: 5, GERETTET: 5, SCHNAEPP: 5, ZOO1: 5, ZOO2: 5, ZOO3: 10,
  // 27.12.: göttlicher/kosmischer Fang, 25 schwebende Taler, 5 Plätze an einem Tag
  SMASH: 15, HERZTIER: 10, KOSMOS: 10, JACKPOT: 15, KLEINGELD: 5, RAKETE: 5 };
const KLEING_ZIEL = 25, RAKETE_ZIEL = 5, JACKPOT_AB = 7;
const abcN = N => new Set([...N].map(n => (/[a-z]/.exec(String(n).toLowerCase()) || [""])[0]).filter(Boolean)).size;// 🔤 verschiedene Anfangsbuchstaben (Zahlen, Punkte und Striche davor zählen nicht)
const ERFW = {BAUHELFER:5,FINDER1:5,FINDER2:5,FINDER3:10,FINDER4:10,FINDER5:25,CAPFUND:5,COZY:5,CAPPYGLUECK:5,PLEITE:5,UNDERCOVER:5,GHOSTING:5,ZWILLING:5,TIMING:5,JOBRADAR:5,BEWERBER:5,IDEENSCOUT:5,SMASH:15,HERZTIER:10,KOSMOS:10,JACKPOT:15,KLEINGELD:5,ABC:5,RAKETE:5,HAERTE:5,HAERTE4:5,KAMPFANSAGE:5,ENDGEGNER:10,THRON:10,UNANTAST:10,SCHATZ:10,MOEWE:5,DRACHE:5,CAPY:5,OTTER:5,PAPAGEI:5,BALLON:5,QUALLE:5,GLUEHW:5,EWIG:10,STIEFEL:5,CARDIO:5,PFAU:5,BADHAIR:5,GRANDSLAM:25,RUECKENWIND:0,LEUCHTFEUER:0,GYMRAT1:5,GYMRAT3:5,GYMRAT5:5,GYMRAT8:5,GYMRAT10:5,ANGEKOMMEN:5,REGPROFI:25,SCHMETT5:15,DELFIN:5,SCHMETTER:5,TINTE:10,STARTHILFE1:10,STARTHILFE2:15,STARTHILFE3:25,GIESSER1:5,GIESSER2:10,GIESSER3:15,FORSCHALL:5,EVENTPROFI:25,TESTER:0,OG:0,ERSTER:0,SCHOEPFER:0,ERSTFOL:0,GRUENDER:0,GEBBOTE1:5,GEBBOTE3:5,SHOPPER1:5,SHOPPER2:5,BAECKER1:5,BAECKER2:5,BOTSCHAFTER1:5,BOTSCHAFTER2:5,LEBKUCHEN:5,LUPE:5,TIERFREUND:5,DUELLANT:5,LIVE:5,FAULPELZ:5,REGENGANG:5,WAL:5,SCHILD:5,NACHBAR:5,HEILIG:5,SILVESTER:5,SCOOT:5,NASCHKATZE:5,NASCHDEALER:5,AUFG10:5,GEBBOTE25:15,SHOPPER5:15,BAECKER5:15,ANGELMARA:15,MEISTERANGLER:15,WOCHENSIEGER:15,DUELLSERIE:15,REKORD:15,AUFG100:15,MARATHON:15,KLUG:15,GROSSHERZ:15,FREUNDE30:25,TAG3:5,TAG14:15,TAG21:15,TAG30:20,TAG50:20,TAG75:20,TAG100:25,TAG150:25,TAG200:25,TAG365:25,AUFG500:25,FREUNDE7:10,MITTERNACHT:10,BOTSCHAFTER5:25};
const erfTaler = id => ERFW[id] ?? ERFW_NEU[id] ?? 10;// Muschel-Taler je Erfolg (gleiche Tabelle wie im Browser)
const NBFISCHE = Object.keys(FISCHE).filter(f => FISCHE[f][2] === "nebel");
const VMFISCHE = Object.keys(FISCHE).filter(f => FISCHE[f][2] === "vollmond");
const ZOO = [[3, "ZOO1"], [5, "ZOO2"], [10, "ZOO3"]], tiereN = B => new Set(B.filter(e => e.art === "kauf" && e.id.slice(11).startsWith("tier_")).map(e => e.id.slice(11))).size;// verschiedene je adoptierte Haustiere
async function erfFuer(store, name, id) {
  const es = getStore("erfolge"), pre = "e/" + name + "/" + id + "/";
  if ((await es.list({ prefix: pre })).blobs.length) return false;
  await es.set(pre + Date.now(), "1");
  const b = erfTaler(id); if (b > 0) await store.set("b/" + name + "/erf/" + id + "/" + b, String(Date.now()));
  return true;
}
// Erfolg an jemand anderen vergeben und beim nächsten Besuch melden
// 🧭 23.12.: Weltenbummler – einmal gezählte Hütten bleiben gezählt, auch wenn jemand umzieht oder auszieht (x/bummlerw/<Name>/<Bewohner>). Beim ersten Mal: bisherige Hütten übernehmen, x/bummlerb = Ausgleich bis zur schon erreichten Stufe
const BUMMLER_ST = [[3, "BUMMLER1"], [10, "BUMMLER2"], [25, "BUMMLER3"], [50, "BUMMLER4"], [100, "BUMMLER5"]];
/* 🏘️ 24.12.: Nachbar-Check für alle – eingetragene Gruppe, sonst die Hütten links und rechts (Liste vom Browser, der die Karte kennt; geprüft: Bewohner derselben Insel, höchstens 2) */
function checkNachbarn(nm, nb) {
  const g = NACHBAR_GRUPPEN.find(q => q.includes(nm)); if (g && g.length > 1) return g.filter(x => x !== nm);
  return [...new Set((Array.isArray(nb) ? nb : []).slice(0, 2).map(x => String(x).toLowerCase().replace(/^@/, "")))].filter(x => x !== nm && BEWOHNER.has(x) && INSEL[x] != null && INSEL[x] === INSEL[nm]);
}
/* 🏡 26.12.: Gute Nachbarschaft für alle – eingetragene Gruppe oder die Hütten rundherum (auch schräg; Liste vom Browser, der die Karte kennt, höchstens 8 derselben Insel) */
const rundum = (nm, um) => [...new Set([...NACHBAR_GRUPPEN.filter(g => g.includes(nm)).flat(), ...(Array.isArray(um) ? um : []).slice(0, 8).map(x => String(x).toLowerCase().replace(/^@/, "")).filter(x => INSEL[x] != null && INSEL[x] === INSEL[nm])])].filter(x => x !== nm && BEWOHNER.has(x));
async function bummlerN(store, nm, W) {
  const pre = "x/bummlerw/" + nm + "/", bk = "x/bummlerb/" + nm, weg = x => x && INSEL[x] != null && INSEL[nm] != null && INSEL[x] !== INSEL[nm];
  if (!W) W = new Set(await Promise.all((await liste(store, "x/klopft/" + nm + "/")).map(k => store.get(k))));
  const da = new Set((await liste(store, pre)).map(k => k.split("/")[3])); let b = await store.get(bk);
  const neu = [...W].filter(x => weg(x) && !da.has(x)); await Promise.all(neu.map(x => store.set(pre + x, "1")));
  const n = da.size + neu.length;
  if (b === null) { const hat = new Set((await liste(getStore("erfolge"), "e/" + nm + "/BUMMLER")).map(k => k.split("/")[2])); b = Math.max(0, ...BUMMLER_ST.filter(z => hat.has(z[1])).map(z => z[0] - n)); await store.set(bk, String(b)); }
  return n + (Number(b) || 0);
}
async function erfMeld(store, name, id) { if (!(await erfFuer(store, name, id))) return false; await store.set("x/erfmeld/" + name + "/" + id, "1"); return true; }
// 🔎 31.12. (Alex): Rückhol-Bonus einmalig nachtragen, der durch einen versehentlichen Auszug verloren ging: [Helfer, zurückgeholt]. Schon bezahlt → nur fehlende Buchungen ergänzen, nie doppelt
const VERMN = [["wilma.bchmn", "_joelin.a"]]; let VNOK = false;
async function vermNachtrag(store) {
  if (VNOK) return;
  try {
    for (const [von, n] of VERMN) {
      const mk = "x/bereinigt/verm-" + von + "-" + n; if (await store.get(mk)) continue; if (!BEWOHNER.has(von) || !BEWOHNER.has(n)) continue;
      const da = (await liste(store, "x/vermerf/" + von + "/" + n + "-")).map(k => Number(k.slice(k.lastIndexOf("-") + 1)) || 0).sort().pop(), d = JSON.parse((await store.get("x/vermda/" + n)) || "null");
      if (da) await store.set("b/" + n + "/vermisst/" + von + "-" + da + "/30", String(da));
      else await belohnen(store, getStore({ name: "erfolge", consistency: "strong" }), n, von, (d && (d.seit || d.t)) || 1798639200000);
      await store.delete("x/vermda/" + n); await store.set(mk, String(Date.now()));
    }
    VNOK = true;
  } catch (e) {}
}
// 💝 23.12.: „Rückenwind“ gibt es für jeden ersten Echtgeld-Kauf – bisherige Käufer einmalig nachtragen (x/euro/<Zahlung> = {nm, von, item}); erstattete Käufe zählen nicht
let RWN = false;
async function rueckenwindNachtrag(store) {
  if (RWN) return;
  try {
    const mk = "x/bereinigt/rueckenwind-kauf"; if (await store.get(mk)) { RWN = true; return; }
    // bis hierhin gab es „Rückenwind“ nur fürs Spenden → diese Spender bekommen „Leuchtfeuer“
    for (const k of await liste(getStore("erfolge"), "e/")) { const [, n, id] = k.split("/"); if (id === "RUECKENWIND") { await erfMeld(store, n, "LEUCHTFEUER"); await getStore("erfolge").delete(k); await store.delete("x/erfmeld/" + n + "/RUECKENWIND").catch(() => {}); } }// strikt getrennt: Rückenwind behält nur, wer etwas gekauft hat (folgt gleich)
    for (const k of await liste(store, "x/euro/")) {
      let v = null; try { v = JSON.parse(await store.get(k)); } catch (e) {} if (!v || !v.nm) continue;
      if ((await liste(store, "b/" + v.nm + "/euro-zurueck/" + k.slice(7) + "/")).length) continue;
      if (v.item && !SHOP.bundles?.[v.item] && !(await store.get("x/sonder/" + v.item + "/" + v.nm))) continue;
      await erfMeld(store, v.von || v.nm, "RUECKENWIND");
    }
    await store.set(mk, String(Date.now())); RWN = true;
  } catch (e) {}
}
const NEU_H = 48 * 3600e3, istNeu = (n, t = Date.now()) => !!NEUAB[n] && t >= NEUAB[n] - 3600e3 && t < NEUAB[n] + NEU_H;// „neu“ = bis 48 h nach dem Einzug
// 🔄 Tauschfreunde: beide haben sich heute etwas geschenkt (Muschel-Taler oder Gebäck); nm hat gerade an „an“ verschenkt
async function tausch(store, nm, an, heute) {
  const zurueck = (await liste(store, "b/" + nm + "/geschenk_in/" + heute + "-" + an + "/")).length || await store.get("x/paketlog/" + an + "/" + heute + "/" + nm);
  if (!zurueck) return false;
  await erfMeld(store, an, "TAUSCH"); return erfFuer(store, nm, "TAUSCH");
}
// ⏰ Weckruf: an jemanden verschenkt, dessen letzter Login mind. 5 Tage her ist → Merker; eingelöst, wenn er wieder einloggt
async function weckMerken(store, nm, an, heute) {
  const L = (await buch(store, an)).filter(e => e.art === "login").map(e => e.id.slice(0, 10)).sort().pop();
  if (L && Date.parse(heute) - Date.parse(L) >= 5 * 864e5) await store.set("x/weck/" + an + "/" + nm, String(Date.now()));
}
// 💧 Gießkannen-Bande: 25 verschiedene Bewohner gießen innerhalb von 24 Stunden → genau diese bekommen den Erfolg
async function giessBande(store, nm, heute) {
  const ab = Date.now() - 24 * 3600e3, W = new Set(), pg = "x/giess/" + gestern(heute) + "/", ph = "x/giess/" + heute + "/";
  for (const k of await liste(store, ph)) W.add(k.slice(ph.length));
  await Promise.all((await liste(store, pg)).map(async k => { if (Number(await store.get(k)) >= ab) W.add(k.slice(pg.length)); }));
  W.delete("test.muschel"); if (W.size < 25) return false;
  const hat = new Set((await liste(store, "x/giessbande/")).map(k => k.slice(13))); let ich = false;
  await Promise.all([...W].filter(n => !hat.has(n)).map(async n => {
    const neu = n === nm ? (ich = await erfFuer(store, n, "GIESSBANDE")) : await erfMeld(store, n, "GIESSBANDE");
    await store.set("x/giessbande/" + n, neu ? "1" : "0");
  }));
  return ich;
}
// Event-Zeiten (Berlin) – für Event-Sticker und „Volles Haus“
function evAktiv(ev) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: TZ, weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).formatToParts(new Date()).map(x => [x.type, x.value]));
  const h = +p.hour + p.minute / 60, wd = p.weekday;
  const aktiv = { wochenmarkt: wd === "Wed" && h >= 6 && h < 12, flohmarkt: wd === "Sat" && h >= 10 && h < 18, konzert: wd === "Sun" && h >= 16 && h < 19, feuerwerk: wd === "Fri" && h >= 20 && h < 20.5, kino: (wd === "Fri" || wd === "Sat") && h >= 20.5 && h < 22.5, quiz: wd === "Tue" && h >= 19 && h < 20, sunset: wd === "Thu" && h >= 18 && h < 21, yoga: wd === "Sat" && h >= 7 && h < 8, pilates: wd === "Sun" && h >= 10 && h < 11.5, turnier: wd === "Sun" && h >= 14 && h < 17, clubnacht: (wd === "Fri" && h >= 22) || (wd === "Sat" && h < 2), palastfest: festJetzt() };// 23.11.: Kino ab 20:30 (nach dem 30-Min.-Feuerwerk)
  return process.env.EV_TEST === "1" ? ev in aktiv : !!aktiv[ev];
}
// Starthilfe: Ein eingeladener Freund hat seine erste Aufgabe erledigt → der Einladende bekommt Stufe 1 (1 Freund), 2 (3), 3 (10)
async function starthilfe(store, nm) {
  let e = null; try { e = JSON.parse((await store.get("x/eingeladen/" + nm)) || "null"); } catch (x) {}
  if (!e || !e.von || await store.get("x/starthilfe/" + nm)) return null;
  await store.set("x/starthilfe/" + nm, e.von); await store.set("x/starthilfe-von/" + e.von + "/" + nm, String(Date.now()));
  const n = (await store.list({ prefix: "x/starthilfe-von/" + e.von + "/" })).blobs.length;
  for (const [g, id] of [[1, "STARTHILFE1"], [3, "STARTHILFE2"], [10, "STARTHILFE3"]]) if (n >= g) await erfMeld(store, e.von, id);
  return e.von;
}
const SOFORT = new Map();// 23.12.: Erfolge, die „nebenbei“ entstehen (z. B. beim Forschen) – kommen gleich mit der laufenden Antwort als erfNeu mit
// q = Art der Forschungspunkte (quest, erf, fisch, neu, sticker, cappy, spiel, zeit, spende; bis 28.12. faehre statt cappy) – 9 Arten gesammelt = „Rundum-Forscher“
async function forschDazu(store, nm, heute, p, q) {
  if (!(p > 0) || !nm || nm === TST) return 0; p = Math.floor(p);
  const k = "x/fpt/" + heute + "/" + nm, cur = Number(await store.get(k)) || 0, add = Math.min(p, FORSCH_MAX - cur);
  if (add > 0) { await store.set(k, String(cur + add)); if (FORSCHC.d && FORSCHC.d.heute === heute) { const D = FORSCHC.d; D.gesamt += add; if (!D.heuteW[nm]) D.forscher++; D.heuteW[nm] = (D.heuteW[nm] || 0) + add; } try { await store.set("x/fday/" + nm + "/" + heute, "1"); } catch (e) {} }
  if (q) try {// 23.12.: die Punkt-Art zählt auch, wenn das Tages-Maximum erreicht ist oder die Spende unter 10 Muschel-Talern liegt
    let neu = false; for (const x of [].concat(q)) { const mk = "x/fq/" + nm + "/" + x; if (!(await store.get(mk))) { await store.set(mk, "1"); neu = true; } }
    if (neu && (await store.list({ prefix: "x/fq/" + nm + "/" })).blobs.length >= 9 && await erfMeld(store, nm, "FORSCHALL")) SOFORT.set(nm, [...(SOFORT.get(nm) || []), "FORSCHALL"]);
  } catch (e) {}
  return Math.max(0, add);
}
// 26.12. (Alex): zweite Änderung des Figuren-Geschlechts auf Anfrage von Hand: { "name": "f" | "m" | "d" }
const FIG_HAND = {};
let FORSCHC = { t: 0, d: null }; const FPDAY = new Map();// abgeschlossene Tage ändern sich nie
// 🎯 10.12.: Gemeinsame Ziele/Events aller Bewohner (insel.json → wochenziele).
// Mit „start“ (YYYY-MM-DDTHH:MM, Berliner Zeit) ist es ein einmaliges Event über „tage“ Tage; start = null → startet erst mit dem Spielstart (noch gesperrt).
// Ohne „start“-Feld läuft das Ziel jede Woche (Mo–So) neu. Beitrag je Person: x/wz/<zeitraum>/<ziel-id>/<name> = Anzahl.
// Ist das Ziel geschafft, bekommt jeder mit Beitrag ≥ 1 die Belohnung (1× je Zeitraum; noch 7 Tage nach Ende abholbar).
const WZC = { t: 0, k: "", d: null };
function wzZeit(z, n = Date.now()) {
  if ("start" in z) {
    if (!z.start) return { pid: "", status: "bald" };
    const s = berlinMs(z.start), e = s + (Number(z.tage) || 7) * 864e5;
    return { pid: "e" + z.start.slice(0, 10), status: n < s ? "bald" : n < e ? "laeuft" : "vorbei", s, e, nachher: n < e + 7 * 864e5 };
  }
  const w = woche(tag(n)), s = berlinMs(w + "T00:00");
  return { pid: w, status: "laeuft", s, e: s + 7 * 864e5, vorher: woche(tag(s - 3 * 864e5)), nachher: true };
}
/* ⚡ 24.12.: viele kleine Werte gleichzeitig statt nacheinander lesen (vorher 2–3,5 Sek. Wartezeit bei Events und Forschung) */
async function holAlle(store, K) { const o = []; for (let i = 0; i < K.length; i += 60) o.push(...(await Promise.all(K.slice(i, i + 60).map(k => store.get(k))))); return o; }
async function wzZaehlen(store, z, pid) {
  if (!pid) return { gesamt: 0, helfer: 0, top: [] };
  const pre = "x/wz/" + pid + "/" + z.id + "/", K = (await liste(store, pre)).filter(k => k.slice(pre.length) !== "test.muschel"), W = await holAlle(store, K), L = K.map((k, i) => [k.slice(pre.length), Number(W[i]) || 0]);// 🧪 Testspieler zählt nicht
  return { gesamt: L.reduce((a, x) => a + x[1], 0), helfer: L.length, top: L.filter(([n]) => BEWOHNER.has(n)).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([n, v]) => ({ n: "@" + n, p: v })) };
}
/* ⏰ 24.12.: insel.json → verlaengerung {tage, text}: Ist das Ziel am Ende nicht geschafft, läuft das Event von selbst weiter. Entschieden wird genau einmal je Event (x/wzverl/…: 1 = verlängert, 0 = rechtzeitig geschafft) */
const VERLC = new Map();
/* 🏁 29.12. (Alex): insel.json → schluss (Berliner Zeit) beendet ein Event vorzeitig, Lohn gibt es dann noch 25 Tage */
async function wzVerl(store, z, t0) {
  const t = await wzVerl0(store, z, t0); if (!z.schluss || !t.e) return t;
  const e = Math.min(t.e, berlinMs(z.schluss)), n = Date.now(); return { ...t, e, status: n < e ? t.status : "vorbei", nachher: n < e + 25 * 864e5 };
}
const latZahl = async store => Date.now() < LAT_BIS ? ohneTest(await liste(store, "x/lat/")).length : 0;
async function wzVerl0(store, z, t) {
  const v = z.verlaengerung, n = Date.now(); if (!v || !t.e || !t.pid || (n < t.e && !v.sofort)) return t;// sofort (26.12.): gilt gleich ab Veröffentlichung, nicht erst am alten Ende
  const k = "x/wzverl/" + t.pid + "-" + z.id; let f = VERLC.get(k);
  if (!f) { f = await store.get(k); if (f === null) { f = (await wzZaehlen(store, z, t.pid)).gesamt < z.ziel ? "1" : "0"; await store.set(k, f); } VERLC.set(k, f); }
  if (f !== "1") return t; const e = t.e + v.tage * 864e5;
  return { ...t, ende0: t.e, e, verl: v.tage, status: n < e ? "laeuft" : "vorbei", nachher: n < e + 7 * 864e5 };
}
async function wzStand(store) {
  const Z = await Promise.all((WOCHENZIELE || []).map(async z => [z, await wzVerl(store, z, wzZeit(z))])), key = Z.map(([z, t]) => z.id + t.pid).join("|");
  if (!(WZC.d && WZC.k === key && Date.now() - WZC.t < 30000)) { const d = {}; await Promise.all(Z.map(async ([z, t]) => { d[z.id] = await wzZaehlen(store, z, t.pid); })); WZC.d = d; WZC.k = key; WZC.t = Date.now(); }
  return { Z, d: WZC.d };
}
async function wzDazu(store, nm, heute, art, n = 1) {
  if (nm === TST) return;
  for (const z of WOCHENZIELE || []) {
    if (z.art !== art) continue;
    const t = await wzVerl(store, z, wzZeit(z)); if (t.status !== "laeuft") continue;
    const k = "x/wz/" + t.pid + "/" + z.id + "/" + nm, alt = Number(await store.get(k)) || 0;
    await store.set(k, String(alt + n));
    if (WZC.d && WZC.d[z.id] && WZC.k.includes(z.id + t.pid)) { WZC.d[z.id].gesamt += n; if (!alt) WZC.d[z.id].helfer++; }
  }
}
function wzListe(S, ich) { return S.Z.map(([z, t]) => ({ id: z.id, icon: z.icon, titel: z.titel, text: t.verl ? z.verlaengerung.text || z.text : z.text, ...(t.verl ? { verlaengert: t.verl, ende0: t.ende0 } : {}), einheit: z.einheit, ziel: z.ziel, status: t.status, start: t.s || null, ende: t.e || null, woechentlich: !("start" in z), ...(S.d[z.id] || { gesamt: 0, helfer: 0, top: [] }), ...(ich ? ich[z.id] : {}) })); }
async function forschStand(store, heute) {
  if (FORSCHC.d && Date.now() - FORSCHC.t < 30000 && FORSCHC.d.heute === heute) return FORSCHC.d;
  const tage = {}, [KT, KD] = await Promise.all([liste(store, "x/fpt/"), liste(store, "x/fpday/")]);
  for (const k of KT) { const [, , tag, n] = k.split("/"); if (n !== TST) (tage[tag] = tage[tag] || []).push(n); }
  const fertig = new Set(KD.map(k => k.split("/")[2]));
  for (const tag of Object.keys(tage)) {
    if (tag >= heute) continue;
    if (!fertig.has(tag)) { const D = {}; for (const n of tage[tag]) D[n] = Number(await store.get("x/fpt/" + tag + "/" + n)) || 0; if (!(await store.get("x/fpday/" + tag))) await store.set("x/fpday/" + tag, JSON.stringify(D)); fertig.add(tag); }
    for (const n of tage[tag]) await store.delete("x/fpt/" + tag + "/" + n);
  }
  let gesamt = 0; const woche = {}, grenze = tag(Date.now() - 6 * 864e5);
  const FT = [...fertig], HN = tage[heute] || [], [FD, HW] = await Promise.all([Promise.all(FT.map(async t => { if (!FPDAY.has(t)) { const r = await store.get("x/fpday/" + t); if (!r) return {}; try { FPDAY.set(t, JSON.parse(r)); } catch (e) { return {}; } } return FPDAY.get(t); })), holAlle(store, HN.map(n => "x/fpt/" + heute + "/" + n))]);
  for (let i = 0; i < FT.length; i++) { const t = FT[i], D = FD[i]; for (const [n, v] of Object.entries(D)) { if (n === TST) continue; gesamt += v; if (t >= grenze) woche[n] = (woche[n] || 0) + v; } }
  const heuteW = {}; for (let i = 0; i < HN.length; i++) { const n = HN[i], v = Number(HW[i]) || 0; heuteW[n] = v; gesamt += v; woche[n] = (woche[n] || 0) + v; }
  const top = Object.entries(woche).filter(([n]) => BEWOHNER.has(n)).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([n, v]) => ({ n: "@" + n, p: v }));
  FORSCHC = { t: Date.now(), d: { heute, gesamt, top, heuteW, forscher: Object.keys(heuteW).length } };
  return FORSCHC.d;
}
async function buch(store, nm) {
  return (await liste(store, "b/" + nm + "/")).map(k => { const [, , art, id, a] = k.split("/"); return { art, id, a: Number(a) || 0 }; });
}
// Einmaliges Zurücksetzen (z. B. zum Testen): Beanspruchung, Kontobuch, Aufgaben und Spenden des Namens werden gelöscht.
// Läuft je Eintrag genau einmal (Merker x/reset/<name>/<nr>); danach kann der Name neu beansprucht werden.
// [Name, Lauf-Nr., optional: ab Zeitpunkt (ms) – dann werden auch Erfolge und Story-Buchungen ab diesem Zeitpunkt gelöscht]
const TEST_12_11 = 1794438000000; // 12.11.2026 0:00 Uhr (Berlin): Testlauf mit mehreren Testern
const RESET = [...["marina.cgnn", "ju1e_smt", "mimposible", "maja.gnw", "eeli_mxo", "luna.gsn02", "toca_lexi00"].map(n => [n, 1, TEST_12_11]), ["haltsmaulimmeroderso", 1, 0, { kasse: false }], ["marie_nwd0", 1, 0, { voll: true }], ["jad.telti", 1, 0, { voll: true }], ["lydiahollatz", 1, 0, { voll: true }], ["amytorchi21", 1, 0, { voll: true }], ["minuscha99", 1, 0, { voll: true }], ["minuscha99", 2, 0, { voll: true }]/* 18.12.: erneut komplett zurück */, ["alex.erklaert", 1, 0, { voll: true }]];// 7.12.: @alex.erklaert komplett entfernt// 6.12.: @minuscha99 komplett zurück (Test)// 24.11.: @lydiahollatz komplett zurück · 1.12.: @amytorchi21 komplett zurück (Test)
// 22.11.: @jad.telti komplett zurück (Verknüpfung, Muschel-Taler, Erfolge, Sticker, Spielstände …)
// 18.11.: Test-Konto (Zahlung + Events) komplett zurück auf 0// 17.11.: Beanspruchung entfernt, Konto auf 0 (Spenden in der Inselkasse bleiben)
// Vollständiges Zurücksetzen eines Test-Kontos: alles, was der Name getan hat, wird gelöscht (Konto, Aufgaben, Ausrüstung,
// Sticker, Fische, Sandburg-Beiträge, Likes, Anklopfen, Flaschenpost, Premium/Startangebot, Echtgeld-Testkäufe, Einladungs-Bonus
// des Einladenden, einzigartige Items, alle Erfolge, Spenden). Danach startet der Name wieder bei 0 und kann neu beansprucht werden.
const DA_HEUTE = new Map(), TAGDA = new Map();
async function vollReset(store, n) {
  for (const k of await liste(store, "")) {
    const t = k.split("/");
    if (k.startsWith("x/reset/") || k.startsWith("x/zurueck/") || k.startsWith("x/nullung/")) continue;
    let weg = (["c", "a", "s", "b", "q"].includes(t[0]) && t[1] === n) || (t[0] === "x" && t.slice(2).includes(n)) || (t[0] === "b" && t[2] === "einladung" && t[3] === n);
    if (!weg && t[0] === "x" && (t[1] === "einzig" || t[1] === "euro" || t[1] === "unterst")) { const v = String((await store.get(k)) || ""); weg = v === n || v.includes('"nm":"' + n + '"'); }
    if (weg) await store.delete(k);
  }
  const es = getStore("erfolge");
  for (const k of await liste(es, "e/" + n + "/")) await es.delete(k);
}
// PIN vergessen: Name wieder freigeben (nur die Beanspruchung wird gelöscht – Muschel-Taler, Erfolge, Käufe bleiben).
// Danach kann der Spieler seinen Namen neu beanspruchen und eine neue PIN wählen. [Name, Lauf-Nr.] – läuft je Eintrag einmal.
const FREIGEBEN = [["l_i09", 1]];// 20.11.: Verknüpfung von @l_i09 entfernt (Nutzerwunsch); seit 26.12. besser: „PIN zurücksetzen“ auf der Statistik-Seite
async function freigeben(store) {
  for (const [n, nr] of FREIGEBEN) {
    const mk = "x/frei/" + n + "/" + nr;
    if (await store.get(mk)) continue;
    await store.set(mk, String(Date.now()));
    await store.delete("c/" + n); await store.delete("x/pinfail/" + n);
  }
}

// ================= 🎮 Spiele im Golden Pearl: Wochen-Rangliste je Spiel, Top 3 gewinnen Muschel-Taler (Wertung Mo 0 Uhr – So 20 Uhr) =================
// Plausibilitätsprüfung: Lauf nur mit Start-Kennung vom Server, Dauer vom Server gemessen, je Spiel höchstens so viele Punkte wie in der Zeit möglich.
// Höchstwerte aus den echten Spielregeln (T = Spieldauer in s, mit Reserve) – nichts Ehrliches darf daran scheitern:
// Taucher: Tempo 150+Weg/40 → Weg ≤ 6000·(e^(T/40)−1); je 230 px höchstens 4 Perlen à 25 → ≤ 0,54 Punkte pro px
// Turm: jeder Tipp = 1 Block → höchstens 8 Tipps pro Sekunde; Memory: Zeit in ms (+2 s je Fehler), schneller als 5 s geht nicht
const SPIELE = { /* 24.12.: keine Mindestdauer mehr – wer schnell tippt, verliert auch mal in unter 0,3 s; die Punktegrenze schützt weiter */taucher: { min: 0, grenze: T => 1.25 * (0.54 * 6000 * (Math.exp(T / 40) - 1)) + 150 }, turm: { min: 0, grenze: T => 15 * T + 5 }/* 15.12.: schnelles Tippen schafft >8 Blöcke/s – vorher fälschlich „unplausibel“ */, memory: { min: 5000 }, schleuder: { min: 4000, grenze: T => 505 } };// Schleuder: 10 Schüsse à höchstens 50 Punkte, mindestens 4 s
const stiefelN = B => B.filter(e => (e.art === "angeln" || e.art === "reuse") && /_stiefel(~|$)/.test(e.id)).length;/* 27.12.: Reuse zählt mit */// 🥾 gefangene Stiefel laut Kontobuch
/* 27.12. (Alex): gleiche Punktzahl → die kürzere Zeit liegt vorn (alle Punkte-Spiele, normal, schwer, Wall of Fame, Duelle). Fehlt bei alten Ergebnissen die Zeit, zählt wer zuerst da war */
const spVgl = k => (a, b) => (k === "memory" ? a.s - b.s : b.s - a.s) || (k !== "memory" && a.d && b.d ? a.d - b.d : 0) || a.t - b.t;
const spD = (k, x) => k !== "memory" && x && x.d ? { d: x.d } : {};
const duellSieg = (k, s, dz, D) => k === "memory" ? s < D.s : s > D.s || (s === D.s && !!dz && !!D.d && dz < D.d);
const SP_PREIS = [20, 10, 5];// Platz 1–3 je Spiel (wird im Spiel nicht verraten)
function spWoche(t = Date.now()) { /* 18.12.: Ausnahme zum Spielstart – die erste Wertung läuft vom 20.12. bis So 27.12. 20 Uhr, danach wöchentlich wie gewohnt */ if (t >= berlinMs("2026-12-20T00:00") && t < berlinMs("2026-12-27T20:00")) return woche("2026-12-21"); const p = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: TZ, weekday: "short", hour: "2-digit", hourCycle: "h23" }).formatToParts(new Date(t)).map(x => [x.type, x.value])), d = tag(t); return p.weekday === "Sun" && +p.hour >= 20 ? woche(new Date(new Date(d + "T12:00:00Z").getTime() + 864e5).toISOString().slice(0, 10)) : woche(d); }// ab So 20 Uhr zählt schon die neue Woche
async function spTop(store, w, k) {
  const L = (await Promise.all((await liste(store, "x/spiel/" + w + "/" + k + "/")).filter(key => !key.endsWith("/test.muschel")).map(async key => { try { const v = JSON.parse((await store.get(key)) || "null"); return v ? { n: "@" + key.split("/").pop(), s: v.s, t: v.t, d: v.d } : null; } catch (e) { return null; } }))).filter(Boolean);/* 23.12. (Tempo): gleichzeitig laden */
  return L.filter(x => !imBau(x.n.slice(1)))/* 🔨 Hütten im Bau und Ausgezogene zählen nicht */.sort(spVgl(k)); }
// 🏆 Wall of Fame (23.12.): bester Spieler aller Zeiten je Spiel. Jede fertige Woche (So 20 Uhr) wird einmalig in x/hof eingetragen; gespeichert Top 10 (Nachrücker, falls jemand auszieht), gezeigt wird nur Platz 1
const hofMix = (k, A, B) => { const vgl = spVgl(k), M = new Map(); for (const x of [...A, ...B]) { const a = M.get(x.n); if (!a || vgl(x, a) < 0) M.set(x.n, x); }
  return [...M.values()].sort(vgl); };
// 🎾 Palm Court: Rekord von Señor Smash (gleich wie PCREK in vorlage.html), Bestwerte nur aus den Schlüsseln lesen (keine Einzelabfragen)
const PALMREK = 150;
const palmAlle = async store => { const G = new Set(); return (await liste(store, "x/palm/")).sort().map(k => { const m = /^x\/palm\/(\d{5})-(\d{7})-(.+)$/.exec(k); return m ? { k, s: 99999 - Number(m[1]), d: Number(m[2]), nm: m[3] } : null; }).filter(x => x && !G.has(x.nm) && G.add(x.nm)); };
const palmMix = L => { const M = L.map(x => ({ n: "@" + x.nm, s: x.s, d: x.d })); let i = M.findIndex(x => x.s <= PALMREK); if (i < 0) i = M.length; M.splice(i, 0, { n: "Señor Smash", s: PALMREK, smash: 1 }); return M; };
const hofWohnt = x => BEWOHNER.has(x.n.slice(1));// Ausgezogene erscheinen nicht mehr (Datenschutz)
// Erfolg an jemanden vergeben, der gerade nicht selbst anfragt (einmalig, mit Talern und Meldung beim nächsten Besuch)
async function erfStill(store, nm, k) { const es = getStore("erfolge"), ep = "e/" + nm + "/" + k + "/"; if ((await es.list({ prefix: ep })).blobs.length) return; await es.set(ep + Date.now(), "1"); const bp = "b/" + nm + "/erf/" + k + "/"; if (!(await liste(store, bp)).length) await store.set(bp + erfTaler(k), String(Date.now())); await store.set("x/erfmeld/" + nm + "/" + k, "1"); }
// 👑 24.12.: Thronräuber (fremden Rekord abgelöst) + Unantastbar (28 Tage am Stück auf der Tafel). H.r[k] = {n, seit: Tag des Eintrags}; vorher ausgezogen = keine Ablösung
function hofWechsel(H, k, d, E) { const R = H.r || (H.r = {}), a = R[k], x = (H.s[k] || []).find(hofWohnt); if (!x) return; if (!a || a.n !== x.n) { if (a && hofWohnt(a)) E.push([x.n.slice(1), "THRON"]); R[k] = { n: x.n, seit: d }; } else if (Date.parse(d) - Date.parse(a.seit) >= 28 * 864e5) E.push([x.n.slice(1), "UNANTAST"]); }
async function hofMeisseln(store) {
  let H = null; try { H = JSON.parse((await store.get("x/hof")) || "null"); } catch (e) { return null; } H = H || { w: [], s: {} };
  const jetzt = spWoche(); let neu = false; const EW = [], EX = [];
  for (let i = 4; i >= 1; i--) { const w = woche(new Date(new Date(jetzt + "T12:00:00Z").getTime() - i * 7 * 864e5).toISOString().slice(0, 10)); if (H.w.includes(w)) continue; neu = true;
    for (const k of Object.keys(SPIELE)) { const T = (await spTop(store, w, k)).slice(0, 10).map(x => ({ ...x, w })), M = hofMix(k, H.s[k] || [], T); H.s[k] = M.slice(0, 10);
      const top = H.s[k].find(hofWohnt); if (top) EW.push(top.n.slice(1)); hofWechsel(H, k, w, EX); }// Wer So 20 Uhr auf der Tafel steht, bekommt den Erfolg EWIG (einmalig)
    H.w = [...H.w, w].slice(-12); }
  if (EW.length) { const es = getStore("erfolge"); for (const nm of new Set(EW)) { const ep = "e/" + nm + "/EWIG/"; if (!(await es.list({ prefix: ep })).blobs.length) { await es.set(ep + Date.now(), "1"); const bp = "b/" + nm + "/erf/EWIG/"; if (!(await liste(store, bp)).length) await store.set(bp + erfTaler("EWIG"), String(Date.now())); await store.set("x/erfmeld/" + nm + "/EWIG", "1"); } } }
  if (neu) { await store.set("x/hof", JSON.stringify(H)); for (const [n, q] of EX) await erfStill(store, n, q); } return H; }
async function hofStand(store) { const H = (await hofMeisseln(store)) || { s: {} }, out = {}; for (const k of Object.keys(SPIELE)) out[k] = (H.s[k] || []).filter(hofWohnt).slice(0, 1).map(x => ({ n: x.n, s: x.s, t: x.t, ...spD(k, x) }));
  /* ⚔️ 24.12.: Herausforderer = liegt diese Woche auf Platz 1 und wäre damit So 20 Uhr auf der Tafel */
  const w = spWoche(), her = {}; await Promise.all(Object.keys(SPIELE).map(async k => { const h = await hofHer(store, H, k, w); if (h) her[k] = h; })); return { ok: true, hof: out, her, sch: await hofSchwer(store).catch(() => null) }; }
// 🔥 24.12.: Meister der schweren Runden – bester Wert aller Zeiten je schwerem Spiel. Jeder abgeschlossene Tag wird einmalig in x/hofs eingetragen (bis 14 Tage zurück), heute = Herausforderer
async function hofsMeisseln(store) {
  const d = tag(), vor = (x, i) => new Date(Date.parse(x + "T12:00:00Z") - i * 864e5).toISOString().slice(0, 10); let H = JSON.parse((await store.get("x/hofs")) || "null") || { d: [], s: {} }, neu = false; const EX = [];
  const offen = []; for (let i = 14; i >= 1; i--) { const x = vor(d, i); if (!H.d.includes(x)) offen.push(x); }
  const T = await Promise.all(offen.map(x => spTopTag(store, x))); offen.forEach((x, i) => { const k = spTagesSpiel(x); if (T[i].length) H.s[k] = hofMix(k, H.s[k] || [], T[i].slice(0, 10)).slice(0, 10); H.d.push(x); neu = true; if (T[i].length) { const m = H.s[k].find(hofWohnt); if (m) EX.push([m.n.slice(1), "ENDGEGNER"]); } for (const q of SP_TAG) hofWechsel(H, q, x, EX); });
  if (neu) { H.d = H.d.sort().slice(-20); await store.set("x/hofs", JSON.stringify(H)); for (const [n, q] of EX) await erfStill(store, n, q); } return H; }
// 🌙 24.12.: vor Mitternacht begonnen, danach beendet: ist der Tag schon eingetragen, kommt das Ergebnis trotzdem noch auf die Wall of Fame
async function hofsNachtrag(store, nm, k, d, s, dz) {
  if (nm === TST) return; const H = await hofsMeisseln(store); if (!H.d.includes(d)) return; const EX = [];
  H.s[k] = hofMix(k, H.s[k] || [], [{ n: "@" + nm, s, t: Date.now(), d: dz }]).slice(0, 10); const m = H.s[k].find(hofWohnt);
  if (m && m.n === "@" + nm) EX.push([nm, "ENDGEGNER"]); hofWechsel(H, k, d, EX);
  await store.set("x/hofs", JSON.stringify(H)); for (const [n, q] of EX) await erfStill(store, n, q); }
async function hofSchwer(store) {
  const H = await hofsMeisseln(store), d = stag(), vor = (x, i) => new Date(Date.parse(x + "T12:00:00Z") - i * 864e5).toISOString().slice(0, 10);
  const k = spTagesSpiel(d), her = await hofHer(store, H, k, null, await spTopTag(store, d)), out = {};
  for (const q of SP_TAG) { let n = 0; while (vor(d, -n) < SP_START || spTagesSpiel(vor(d, -n)) !== q) n++; const x = (H.s[q] || []).filter(hofWohnt)[0]; out[q] = { r: x ? { n: x.n, s: x.s, t: x.t, ...spD(q, x) } : null, wann: vor(d, -n) }; }
  return { heute: k, her, s: out }; }
async function hofHer(store, H, k, w, L) { const x = (L || (await spTop(store, w, k))).filter(hofWohnt)[0], a = (H.s[k] || []).filter(hofWohnt)[0]; if (!x || (a && hofMix(k, [a], [{ ...x, n: "!" }])[0].n !== "!")) return null; return { n: x.n, s: x.s, t: x.t, ...spD(k, x) }; }
async function spPreise(store) {
  try { await hofMeisseln(store); } catch (e) {}
  try { await hofsMeisseln(store); } catch (e) {}
  // abgeschlossene Wochen (bis 4 Wochen zurück) einmalig auszahlen
  const jetzt = spWoche();
  for (let k = 1; k <= 4; k++) { const w = woche(new Date(new Date(jetzt + "T12:00:00Z").getTime() - k * 7 * 864e5).toISOString().slice(0, 10)), mk = "x/spielpreis/" + w;
    if (await store.get(mk)) continue; await store.set(mk, String(Date.now()));
    const S1 = [];
    for (const sp of Object.keys(SPIELE)) { const L = await spTop(store, w, sp); if (L.length) S1.push(L[0].n.slice(1)); for (let i = 0; i < 3 && i < L.length; i++) { const nm = L[i].n.slice(1), pre = "b/" + nm + "/spielpreis/" + w + "-" + sp + "-" + (i + 1) + "/"; if (!(await liste(store, pre)).length) { await store.set(pre + SP_PREIS[i], String(Date.now())); await store.set("x/preismeld/" + nm + "/" + w + "-" + sp, JSON.stringify({ sp, platz: i + 1, m: SP_PREIS[i], s: L[i].s, ...spD(sp, L[i]) })); }
      if (i === 0) { const es = getStore("erfolge"), ep = "e/" + nm + "/WOCHENSIEGER/"; if (!(await es.list({ prefix: ep })).blobs.length) { await es.set(ep + Date.now(), "1"); const bp = "b/" + nm + "/erf/WOCHENSIEGER/"; if (!(await liste(store, bp)).length) await store.set(bp + erfTaler("WOCHENSIEGER"), String(Date.now())); await store.set("x/erfmeld/" + nm + "/WOCHENSIEGER", "1"); } } } }
    /* 21.12.: Grand Slam – in derselben Woche in ALLEN Spielen Platz 1 (+25 Muschel-Taler, einmalig) */
    if (S1.length === Object.keys(SPIELE).length && S1.every(x => x === S1[0])) { const nm = S1[0], es = getStore("erfolge"), ep = "e/" + nm + "/GRANDSLAM/"; if (!(await es.list({ prefix: ep })).blobs.length) { await es.set(ep + Date.now(), "1"); const bp = "b/" + nm + "/erf/GRANDSLAM/"; if (!(await liste(store, bp)).length) await store.set(bp + "25", String(Date.now())); await store.set("x/erfmeld/" + nm + "/GRANDSLAM", "1"); } } }
}
// ⚔️ Duelle: Herausforderung mit derselben Strecke (gleicher Startwert); Gegner spielen am Golden Pearl, beide sehen das Ergebnis
async function duellInfo(store, id) { let D = null; try { D = JSON.parse((await store.get("x/duell/" + id)) || "null"); } catch (e) {} if (!D || D.von === TST) return { ok: false, grund: "weg" }; if (!SPIELE[D.k]) return { ok: false, grund: "weg" };
  const A = []; for (const k of await liste(store, "x/duellerg/" + id + "/")) { const [v, dz] = String(await store.get(k)).split("|").map(Number); if (v >= 0) A.push({ n: "@" + k.split("/").pop(), s: v, t: 0, ...spD(D.k, { d: dz }), besser: duellSieg(D.k, v, dz, D) }); }
  A.sort(spVgl(D.k)); return { ok: true, id, k: D.k, von: "@" + D.von, s: D.s, ...spD(D.k, D), t: Number(D.t) || 0, geteilt: !!D.geteilt, antworten: A.slice(0, 20) }; }
// 🎯 24.12.: Dein nächster Gegner = Platz direkt über dir (auf Platz 1: der Verfolger; noch ohne Ergebnis: der letzte Platz der Liste)
// 🧪 26.12. (Alex): Der Testspieler steht in keiner Liste, sieht für sich selbst aber, auf welchem Platz er wäre (nur in seiner eigenen Antwort)
async function mitTest(store, L, nm, k, key) {
  if (nm !== TST) return L; let v = null; try { v = JSON.parse((await store.get(key)) || "null"); } catch (e) {} if (!v) return L;
  return [...L, { n: "@" + TST, s: v.s, t: v.t, d: v.d }].sort(spVgl(k));
}
const spGegner = (L, i) => { const g = i > 0 ? L[i - 1] : i === 0 ? L[1] : L[L.length - 1]; return g ? { n: g.n, s: g.s, ...(g.d ? { d: g.d } : {}), vorn: i !== 0 } : null; };
// 🔥 24.12.: Jeden Tag (0 Uhr) ist reihum ein anderes Minispiel zusätzlich „schwer“ spielbar – eigene Tagesliste x/spiels/<tag>/<spiel>/<name>, ohne Einfluss auf Wochenwertung, Wall of Fame, Rekorde und Duelle
const SP_START = "2026-12-25";// 🔥 erster schwerer Tag
const stag = () => { const d = tag(); return d < SP_START ? SP_START : d; };// Tag der schweren Runde: am Abend der Veröffentlichung (24.12.) läuft schon die vom 25.12., ohne Wechsel um 0 Uhr (Alex)
const SP_TAG = ["turm", "schleuder", "memory", "taucher"], spTagesSpiel = d => SP_TAG[Math.floor(Date.parse(d + "T12:00:00Z") / 864e5) % 4];
async function spTopTag(store, d) { const k = spTagesSpiel(d); const L = (await Promise.all((await liste(store, "x/spiels/" + d + "/" + k + "/")).filter(q => !q.endsWith("/" + TST)).map(async q => { try { const v = JSON.parse((await store.get(q)) || "null"); return v ? { n: "@" + q.split("/").pop(), s: v.s, t: v.t, d: v.d } : null; } catch (e) { return null; } }))).filter(x => x && BEWOHNER.has(x.n.slice(1)));
  return L.sort(spVgl(k)); }
async function spTagStand(store, nm) { const d = stag(), g = new Date(Date.parse(d + "T12:00:00Z") - 864e5).toISOString().slice(0, 10), [L, G] = await Promise.all([spTopTag(store, d), spTopTag(store, g)]), E = await mitTest(store, L, nm, spTagesSpiel(d), "x/spiels/" + d + "/" + spTagesSpiel(d) + "/" + nm), i = nm ? E.findIndex(x => x.n === "@" + nm) : -1, kurz = q => x => ({ n: x.n, s: x.s, ...spD(q, x) }), kh = spTagesSpiel(d), kg = spTagesSpiel(g);
  return { tag: d, k: spTagesSpiel(d), top: L.slice(0, 3).map(kurz(kh)), ich: i >= 0 ? { s: E[i].s, platz: i + 1, ...spD(kh, E[i]) } : null, gegner: spGegner(E, i), gestern: G[0] ? { k: kg, ...kurz(kg)(G[0]) } : null }; }
async function spRang(store, nm) { const w = spWoche(), out = {}; await Promise.all(Object.keys(SPIELE).map(async k => { const L = await spTop(store, w, k), E = await mitTest(store, L, nm, k, "x/spiel/" + w + "/" + k + "/" + nm), i = nm ? E.findIndex(x => x.n === "@" + nm) : -1; out[k] = { top: L.slice(0, 3).map(x => ({ n: x.n, s: x.s, ...spD(k, x) })), ich: i >= 0 ? { s: E[i].s, platz: i + 1, ...spD(k, E[i]) } : null, gegner: spGegner(E, i) }; })); return { ok: true, woche: w, spiele: out }; }
/* 🐾 27.12.: eigene Haustiere (daten/haustiere.json) ziehen mit dem Update ein: ins Inventar, Name gesetzt, sofort angelegt. Je Tier genau einmal (x/eigentier/<id> = {nm, t, neu}); neu = 1, bis der Besitzer das Fenster gesehen hat */
async function eigeneTiere(store) {
  for (const [id, n, name] of HAUSTIERE) {
    const mk = "x/eigentier/" + id; if (await store.get(mk)) continue;
    if (!(await buch(store, n)).some(e => e.art === "kauf" && e.id.endsWith("-" + id))) await store.set("b/" + n + "/kauf/" + tag() + "-" + id + "/0", String(Date.now()));
    await store.set("x/einzig/" + id, n);
    const les = async (k) => { try { return JSON.parse((await store.get(k)) || "{}"); } catch (e) { return {}; } };
    const T0 = await les("x/tname/" + n), G = await les("x/tnamen"), a = await les("a/" + n); T0[id] = name; G[n] = T0; a.tier = id;
    await store.set("x/tname/" + n, JSON.stringify(T0)); await store.set("x/tnamen", JSON.stringify(G)); await store.set("a/" + n, JSON.stringify(a));
    const alle = await ausruestungAlle(store); alle[n] = a; await store.set("x/ausruestung", JSON.stringify(alle));
    await store.set(mk, JSON.stringify({ nm: n, t: Date.now(), neu: 1 }));
  }
}
async function zuruecksetzen(store) {
  for (const [n, nr, ab, opt] of RESET) {
    const mk = "x/reset/" + n + "/" + nr;
    if (await store.get(mk)) continue;
    await store.set(mk, String(Date.now()));
    for (const pre of ["c/" + n, "b/" + n + "/", "q/" + n + "/", "q2/" + n + "/"])
      for (const k of await liste(store, pre)) if (k === "c/" + n || pre.endsWith("/")) await store.delete(k);
    for (const k of await liste(store, "r/")) {
      const L = JSON.parse((await store.get(k)) || "[]");
      if (Array.isArray(L) && L.includes(n)) await store.set(k, JSON.stringify(L.filter(x => x !== n)));
    }
    const kasse = getStore({ name: "inselkasse", consistency: "strong" });
    if (!(opt && opt.kasse === false)) for (const k of await liste(kasse, "s/" + n + "/")) await kasse.delete(k);
    if (opt && opt.voll) await vollReset(store, n);
    if (ab) {
      // im Test verdiente Erfolge und Story-Buchungen (Zeitstempel im Schlüssel) ebenfalls entfernen
      const es = getStore("erfolge");
      for (const k of await liste(es, "e/" + n + "/")) if (Number(k.split("/").pop()) >= ab) await es.delete(k);
      for (const k of await liste(kasse, "b/" + n + "/")) if (Number(String(k.split("/").pop()).split("-")[0]) >= ab) await kasse.delete(k);
    }
  }
  /* 19.12.: @minuscha99 behält ihre gekaufte Polarlicht-Robbe (Echtgeld) – nach jedem Reset einmalig wieder ins Inventar (und als einzigartig markiert) */
  for (const [n, id] of [["minuscha99", "tier_robbe_11"]]) {
    const m = "x/gab/" + n + "/" + id + "/" + (await store.get("x/reset/" + n + "/2") ? "2" : "0"); if (await store.get(m)) continue; if (!(await store.get("x/reset/" + n + "/2"))) continue;
    await store.set(m, String(Date.now())); await store.set("b/" + n + "/kauf/2026-12-19-" + id + "/0", String(Date.now())); await store.set("x/einzig/" + id, n);
  }
}
// Teil-Zurücksetzen auf einen Zeitpunkt: alles, was ab „ab“ (ms) passiert ist, wird gelöscht (Buchungen, Spenden,
// Erfolge, Story, Aufgabenliste von heute; Beanspruchung nur, wenn sie erst danach erfolgte). Läuft je Eintrag genau einmal.
const HEUTE_9 = 1794556800000; // 13.11.2026 9:00 Uhr (Berlin)
const TEST_14_11_13 = 1794657600000; // 14.11.2026 13:00 Uhr (Berlin): @charlieeee5108 ist Testkonto
const ZURUECK = [["toca_lexi00", 1, HEUTE_9], ["charlieeee5108", 1, TEST_14_11_13]];
async function zurueckAuf(store) {
  for (const [n, nr, ab] of ZURUECK) {
    const mk = "x/zurueck/" + n + "/" + nr;
    if (await store.get(mk)) continue;
    await store.set(mk, String(Date.now()));
    const c = JSON.parse((await store.get("c/" + n)) || "null");
    if (c && Number(c.ts) >= ab) await store.delete("c/" + n);
    for (const k of await liste(store, "b/" + n + "/")) if (Number(await store.get(k)) >= ab) await store.delete(k);
    for (const Q of ["q/", "q2/"]) for (const k of await liste(store, "q/" + n + "/")) if (k.endsWith("/" + tag(ab))) await store.delete(k);
    const kasse = getStore({ name: "inselkasse", consistency: "strong" });
    for (const k of await liste(kasse, "s/" + n + "/")) if (Number(String(k.split("/")[2]).split("-")[0]) >= ab) await kasse.delete(k);
    for (const k of await liste(kasse, "b/" + n + "/")) if (Number(String(k.split("/").pop()).split("-")[0]) >= ab) await kasse.delete(k);
    const es = getStore("erfolge");
    for (const k of await liste(es, "e/" + n + "/")) if (Number(k.split("/").pop()) >= ab) await es.delete(k);
  }
}
// Einmalig (18./19.11.): ALLE Bewohner zurück auf den Stand 18.11.2026 18:00 Uhr (Berlin) – alles, was danach passiert ist
// (Beanspruchungen, Buchungen, Aufgaben, Erfolge, Sticker, Fische, Sandburg, Likes, Anklopfen, Flaschenpost, Einladungen,
// Shop-Käufe samt Ausrüstung, Spenden, Story) wird gelöscht. Echtgeld-Käufe (Stripe) bleiben erhalten.
// 20.11.: nochmal (Lauf 2) – wieder alles nach 18.11. 18:00 bis zur nächsten Veröffentlichung
// 21.11.: nochmal (Lauf 3) – inkl. Golden Pearl (Spielstände, Duelle, Preise) und Sturm-Treibgut
// 23.11.: nochmal (Lauf 4) – Tester haben ausprobiert (Bootsfahrt usw.), wieder alles nach 18.11. 18:00 zurück
const ALLE_AB = 1795021200000, ALLE_NR = 4;
let ALLE_OK = false;
// parallel (schneller), höchstens 40 gleichzeitig
async function jeParallel(L, f) { for (let i = 0; i < L.length; i += 40) await Promise.all(L.slice(i, i + 40).map(f)); }
async function allesZurueck(store) {
  if (ALLE_OK) return;
  const mk = "x/zurueck-alle/" + ALLE_NR;
  if (await store.get(mk)) { ALLE_OK = true; return; }
  // Sperre gegen gleichzeitige Läufe; bricht ein Lauf ab (Zeitlimit), macht der nächste Aufruf nach 60 s weiter
  const lk = mk + "-lauf", lv = Number(await store.get(lk)) || 0;
  if (Date.now() - lv < 60000) return;
  await store.set(lk, String(Date.now()));
  // Obergrenze = Zeitpunkt des ersten Laufs (Deploy): was danach passiert, bleibt immer erhalten
  const bk = mk + "-bis"; let BIS = Number(await store.get(bk)) || 0;
  if (!BIS) { BIS = Date.now(); await store.set(bk, String(BIS)); }
  const AB = ALLE_AB, T = tag(AB), TB = tag(BIS), num = v => Number(v) || 0, js = v => { try { return JSON.parse(v); } catch (e) { return null; } };
  const drin = ts => ts >= AB && ts < BIS, datum = k => (k.match(/\d{4}-\d{2}-\d{2}/g) || []).pop() || "";// letztes Datum im Schlüssel (Sandburg: Woche/Name/Tag)
  const klopfWeg = new Set(), weg = [];
  const L = (await liste(store, "")).filter(k => !k.startsWith("x/zurueck-alle/"));
  await jeParallel(L, async k => {
    const t = k.split("/"), d = datum(k);
    if (t[0] === "x" && ["reset", "zurueck", "nullung", "aufraeumen", "start", "euro", "unterst", "unterstpi", "shop", "tierheim", "bereinigt", "einzig", "einzig-res", "sonder", "ausruestung", "gesehen", "strecke", "fstreak", "einlmeld"].includes(t[1])) return;
    if (d && d < T) return;// alles vor dem 18.11. bleibt sicher
    let w = false;
    if (t[0] === "c") { const c = js(await store.get(k)); w = !!c && drin(num(c.ts)); }
    else if (t[0] === "b") w = !["euro", "euro-zurueck", "null"].includes(t[2]) && drin(num(await store.get(k)));
    else if (t[0] === "q" || t[0] === "r") w = d > T && d <= TB;
    else if (t[0] === "live") w = drin(num(await store.get(k)));
    else if (t[0] === "x") {
      const a = t[1];
      if (["klick", "eingeladen", "geschenkt"].includes(a)) { const v = js(await store.get(k)); w = !!v && drin(num(v.ts || v.t)); }
      else if (["fisch", "like", "premium", "sticker", "sand"].includes(a)) w = drin(num(await store.get(k)));
      else if (a === "klopfan") { w = drin(num(t[3].split("-")[0])); if (w) klopfWeg.add(t[3].split("-").slice(1).join("-") + "|" + t[2]); }
      else if (a === "flasche") { const h0 = Date.UTC(2026, 0, 1) + Math.floor(num(t[4]) / 10) * 3.6e6; w = h0 + 3.6e6 > AB && h0 < BIS; }
      else if (a === "codeversuch" || a === "klopft") w = d > T && d <= TB;
      else if (a === "rangcache") w = true;
      else if (["spiel", "spiels", "hofs", "spielts", "spiellauf", "spielletzt", "spiellast", "spielpreis", "duell", "duellvon", "duellmeld", "duellein", "duellerg", "preismeld", "treibgut", "erfmeld"].includes(a)) w = true;// alles erst nach dem 18.11. entstanden
    }
    if (w) weg.push(k);
  });
  await jeParallel(weg, k => store.delete(k));
  // Anklopfen am 18.11. nach 18 Uhr: Tagesmerker des Klopfenden löschen
  await jeParallel(await liste(store, "x/klopft/"), async k => { const t = k.split("/"); if (t[3] === T && klopfWeg.has(t[2] + "|" + (await store.get(k)))) await store.delete(k); });
  // Einzigartige Items und Ausrüstung: nur was nach dem Zurücksetzen noch im Besitz ist
  const B = {}; for (const k of await liste(store, "b/")) { const [, n, art, id] = k.split("/"); if (art === "kauf") (B[n] = B[n] || new Set()).add(id.slice(11)); }
  await jeParallel(await liste(store, "x/einzig/"), async k => { const n = await store.get(k); if (!(B[n] && B[n].has(k.slice(9)))) await store.delete(k); });
  const alle = {};
  await jeParallel(await liste(store, "a/"), async k => {
    const n = k.slice(2), a = js(await store.get(k)) || {}, neu = {};
    for (const [slot, id] of Object.entries(a)) if (B[n] && B[n].has(id)) neu[slot] = id;
    if (Object.keys(neu).length) { alle[n] = neu; if (Object.keys(neu).length !== Object.keys(a).length) await store.set(k, JSON.stringify(neu)); } else await store.delete(k);
  });
  await store.set("x/ausruestung", JSON.stringify(alle));
  const kasse = getStore({ name: "inselkasse", consistency: "strong" });
  await jeParallel(await liste(kasse, "s/"), async k => { if (drin(num(String(k.split("/")[2]).split("-")[0]))) await kasse.delete(k); });
  await jeParallel(await liste(kasse, "b/"), async k => { if (drin(num(String(k.split("/").pop()).split("-")[0]))) await kasse.delete(k); });
  const es = getStore("erfolge");
  await jeParallel(await liste(es, "e/"), async k => { if (drin(num(k.split("/").pop()))) await es.delete(k); });
  WERTE = null;
  await store.set(mk, String(Date.now())); ALLE_OK = true;
}
// Ausgezogene (nicht mehr in der Bewohnerliste): einmal täglich wird ihr Name überall entfernt.
// Persönliches (Beanspruchung, Kontobuch, Aufgaben, Erfolge) wird gelöscht; Spenden und Story-Boni der
// Inselkasse bleiben mit gleichem Betrag erhalten, laufen aber unter einer zufälligen Kennung statt dem Namen.
async function speerNeu(store) {// 20.12.: einmalig – wer beim Update schon 500 Punkte im Speer hat (ohne Zeit), spielt neu
  const mk = "x/speerneu/1"; if (await store.get(mk)) return; await store.set(mk, String(Date.now()));
  const w = spWoche(); for (const key of await liste(store, "x/spiel/" + w + "/schleuder/")) { try { const v = JSON.parse((await store.get(key)) || "null"); if (v && v.s >= 500 && !v.d) await store.delete(key); } catch (e) {} }
}
async function aufraeumen(store) {
  const mk = "x/aufraeumen/" + tag();
  if (await store.get(mk)) return;
  await store.set(mk, String(Date.now()));
  if (!BEWOHNER || BEWOHNER.size < 100) return; // Sicherheitsnetz: nie bei leerer/kaputter Liste
  const BAU = new Set(); for (const k of await liste(store, "x/bau/")) { const n = k.slice(6); let B = null; try { B = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (BEWOHNER.has(n)) continue; if (bauAlt(B)) await store.delete(k); else BAU.add(n); }// 🔨 Hütten im Bau behalten ihren Spielstand
  const weg = n => !!n && !n.startsWith("~") && n !== "test.muschel" && !BEWOHNER.has(n) && !BAU.has(n);// 🧪 Testspieler bleibt
  for (const pre of ["c/", "b/", "q/", "q2/"])
    for (const k of await liste(store, pre)) { const n = pre === "c/" ? k.slice(2) : k.split("/")[1]; if (weg(n)) await store.delete(k); }
  for (const k of await liste(store, "r/")) {
    const L = JSON.parse((await store.get(k)) || "[]");
    if (Array.isArray(L) && L.some(weg)) await store.set(k, JSON.stringify(L.filter(n => !weg(n))));
  }
  const es = getStore("erfolge");
  for (const k of await liste(es, "e/")) if (weg(k.split("/")[1])) await es.delete(k);
  const kasse = getStore({ name: "inselkasse", consistency: "strong" }), anon = {};
  for (const pre of ["s/", "b/"]) for (const k of await liste(kasse, pre)) {
    const t = k.split("/"), n = t[1];
    if (!weg(n)) continue;
    const id = anon[n] || (anon[n] = "~" + crypto.randomUUID().slice(0, 8));
    t[1] = id; await kasse.set(t.join("/"), (await kasse.get(k)) || "1"); await kasse.delete(k);
  }
}
// 🎟️ Fähren-Ticket: 0 keins · 1 Silber · 2 Gold
const ticketVon = B => B.some(e => e.art === "ticket" && e.id === "gold") ? 2 : B.some(e => e.art === "ticket") ? 1 : 0;
const GESEHEN0 = { buddiesmum91: ["job:Coco Bay|Team"] };// kennt ihr Job-Fenster schon – kommt nur bei einem neuen Job wieder
// 👻 25.12.: Ghosting – an wie vielen Tagen schon bei derselben Hütte geklopft, die nie zurückgeklopft hat (nur: diese eine Hütte, sonst die beste)
const ghostN = async (store, nm, nur) => {
  const N = {}; for (const k of await liste(store, "x/klopft/" + nm + "/")) { const an = k.split("/")[4]; if (an && (!nur || an === nur)) N[an] = (N[an] || 0) + 1; }
  let L = Object.entries(N).sort((a, b) => b[1] - a[1]);
  // höchste zuerst, je 10 gleichzeitig: die erste ohne Zurückklopfen zählt
  for (; L.length; L = L.slice(10)) { const T = L.slice(0, 10), z = await Promise.all(T.map(([an]) => liste(store, "x/klopft/" + an + "/"))), i = z.findIndex(K => !K.some(x => x.endsWith("/" + nm))); if (i >= 0) return T[i][1]; }
  return 0;
};
const gesehenVon = async (store, nm) => { let L = []; try { L = JSON.parse((await store.get("x/einmal/" + nm)) || "[]"); } catch (e) {} return [...new Set([...(GESEHEN0[nm] || []), ...L])]; };
const TEXT = { richtfest: "Beim Richtfest dabei gewesen 🎏", laterne: "Wunsch-Laternen: gemeinsam geschafft 🏮", vermisst: "Vermissten-Anzeige gelöst 🔎", idee: "Danke für deine Gebäude-Idee 💡", palmtag: "Tennis auf dem Palm Court 🎾", cappy: "Von Cappy geschenkt 🤍", natur: "Natur-Event 🌿", verkauf: "Im Inventar verkauft 💰", schenken: "Muschel-Taler verschenkt 🎁", geschenk_in: "Geschenk von einem Freund 🎁", giessen: "Weltenbaum gegossen 🌳", gebaeck: "Gebäck verkauft 🧁", shake: "Protein-Shake an der Gymbar 🥤", tuning: "Fahrzeug-Tuning in der Werkstatt 🔧", ticket: "Fähren-Ticket im Meerkauf 🎟️", koeder: "Köder im Meerkauf 🪱", retter: "Serien-Retter im Meerkauf 🛟", regal: "Keksregal im Meerkauf 🍪", schaufel: "Schaufel im Meerkauf 🛒", schatz: "Schatz gefunden 🗺️", tierfund: "Fund deines Haustiers 🐾", reuse: "Reuse 🧺", boot: "Bootsfahrt ⛵", eingeladen: "Von einem Freund eingeladen", spielpreis: "Golden Pearl: Wochen-Preis", spieltag: "Golden Pearl: Schwere Tagesrunde", wochenziel: "Wochenziel geschafft 🎯", treibgut: "Sturm-Treibgut", login: "Login-Serie", starter: "Starter-Pfad geschafft 🧭", zurueck: "Willkommen zurück 🤗", quest: "Aufgabe", qbonus: "Alle 3 Aufgaben", quest2: "Aufgabe", qbonus2: "Alle 3 Aufgaben ab 12 Uhr", shell: "Schwebende Muschel", erf: "Neuer Erfolg", story: "Story geteilt", keksstory: "Glückskeks in der Story geteilt 🥠", spende: "Spende Inselkasse", tresor: "Tresor des Schöpfers", code: "Geheimcode aus dem Video", einladung: "Freund eingeladen", kauf: "Muschel-Shop", null: "Neustart: alle Konten auf 0", stern: "Sternschnuppe 🌠", angeln: "Fang am Angelsteg 🎣", euro: "Taler-Paket gekauft/geschenkt 💎", "euro-zurueck": "Taler-Paket erstattet", regenbogen: "Schatz am Regenbogen 🌈", flasche: "Flaschenpost-Quiz 🍾", geschenk: "Tagesgeschenk 🎁", neupaket: "Willkommens-Paket 🎁", advgeschenk: "❄️ Winter-Geschenk des Tages" };

// Einmal-Aufgaben (Zurücksetzen, Aufräumen) nur einmal pro Tag und Server-Instanz prüfen – spart bei jeder Muschel-Aktion
// rund 10 Speicherabfragen (schnellere Gutschriften)
// Umbenannte Bewohner (gleiche Folge-Zeit, neuer TikTok-Name): alles vom alten Namen auf den neuen umziehen –
// Verknüpfung/PIN, Kontobuch, Aufgaben, Ausrüstung, Sticker, Spielstände, Erfolge, Spenden … Läuft je Paar genau einmal.
async function umbenennen(store) {
  for (const [a, n] of UMBENANNT || []) {
    const mk = "x/umbenannt/" + a + "/" + n;
    if (await store.get(mk)) continue;
    const neuWert = v => typeof v !== "string" ? v : v === a ? n : v.split('"' + a + '"').join('"' + n + '"').split("@" + a + '"').join("@" + n + '"');
    /* 20.12.: nur Schlüssel mit dem alten Namen umziehen (parallel); Werte anderer Schlüssel nur in der Ausrüstungs-Sammelliste ersetzen – früher wurde der GANZE Speicher nacheinander gelesen (Zeitüberschreitung, alle Anfragen hingen) */
    const zieh = async (st, k) => { const t = k.split("/"); if (!t.includes(a)) { const v = await st.get(k); const w = neuWert(v); if (w !== v) await st.set(k, w); return; } const v = await st.get(k); await st.set(t.map(x => x === a ? n : x).join("/"), neuWert(v)); await st.delete(k); };
    const alle = await liste(store, "");
    await jeParallel(alle.filter(k => !k.startsWith("x/umbenannt/") && (k.split("/").includes(a) || ["x/ausruestung", "x/hauttoene", "x/figuren", "x/nschild", "x/tnamen"].includes(k))), k => zieh(store, k));
    const es = getStore("erfolge"); await jeParallel(await liste(es, "e/" + a + "/"), k => zieh(es, k));
    const kasse = getStore({ name: "inselkasse", consistency: "strong" }); for (const pre of ["s/" + a + "/", "b/" + a + "/"]) await jeParallel(await liste(kasse, pre), k => zieh(kasse, k));
    await store.set(mk, String(Date.now()));
  }
}
// 24.11.: KOMPLETT-RESET (einmalig bei der nächsten Veröffentlichung): alle Konten, Muschelbewegungen, Erfolge, Sticker,
// Aufgaben, Käufe/Ausrüstung, Tiere, Spielstände, Duelle, Spenden, Fahrgeld, Verknüpfungen – alles auf 0.
// Bleibt: mit Echtgeld gekaufte Muschel-Taler (b/<name>/euro…, x/euro/…), System-Merker; „Gründer“ wird aus der Followerliste berechnet.
const NULL_ALLES = "x/null-alles/2026-12-20";// 20.12.: Komplett-Reset vor dem Spielstart (alles inkl. Echtgeld; Ranglisten „liverang“ + „live/“ bleiben)// 24.11. abends: nochmal alles auf 0 (Tests seit 23.11.)
async function nullAlles(store) {
  if (await store.get(NULL_ALLES)) return;
  const lk = NULL_ALLES + "-lauf", lv = Number(await store.get(lk)) || 0;
  if (Date.now() - lv < 60000) return;
  await store.set(lk, String(Date.now()));
  const SYS = ["x/zurueck-alle/", "x/null-alles/", "x/nullung/", "x/reset/", "x/zurueck/", "x/umbenannt/", "x/frei/", "x/bereinigt/", "x/aufraeumen/"];
  const L = await liste(store, "");
  await jeParallel(L, async k => { const t = k.split("/");
    if (SYS.some(p => k.startsWith(p))) return;
    if (k === "liverang" || k.startsWith("live/") || k.startsWith(NULL_ALLES)) return;// LIVE-Rangliste bleibt
    await store.delete(k); });
  const es = getStore("erfolge"); await jeParallel(await liste(es, ""), k => es.delete(k));
  const kasse = getStore({ name: "inselkasse", consistency: "strong" }); await jeParallel([...await liste(kasse, "s/"), ...await liste(kasse, "b/")], k => kasse.delete(k));
  try { const st = getStore({ name: "statistik", consistency: "strong" }); for (const k of [...await liste(st, "s/"), ...await liste(st, "agg/")]) await st.delete(k); } catch (e) {}
  WERTE = null; FORSCHC = { t: 0, d: null };
  await store.set(NULL_ALLES, String(Date.now()));
}
let VOR = { tag: "", p: null };
// Alle Konten einmalig auf 0 setzen (16.11.): je Name eine Gegenbuchung „Neustart“ über den aktuellen Kontostand.
// Buchungen bleiben erhalten (Login-Serie, Tresor, Codes, Einladungen, Shop-Inventar zählen weiter nur einmal).
const NULLUNG = "x/nullung/2026-11-16";
async function nullen(store) {
  if (await store.get(NULLUNG)) return;
  await store.set(NULLUNG, String(Date.now()));
  const sum = {};
  for (const k of await liste(store, "b/")) { const [, n, , , a] = k.split("/"); sum[n] = (sum[n] || 0) + (Number(a) || 0); }
  const id = tag() + "-" + Date.now();
  for (const [n, v] of Object.entries(sum)) if (v !== 0) await store.set("b/" + n + "/null/" + id + "/" + (-v), "1");
  WERTE = null;
  for (const k of ["x/rangcache", "x/werte", "r/" + tag()]) await store.delete(k);
}
function vorarbeit(store) {
  const t = tag();
  if (VOR.tag !== t) VOR = { tag: t, p: (async () => { await umbenennen(store); await nullAlles(store); await nullen(store); await zuruecksetzen(store); await zurueckAuf(store); await freigeben(store); await speerNeu(store); await aufraeumen(store); await eigeneTiere(store);/* immer zuletzt */ })().catch(() => { VOR.tag = ""; }) };
  /* 20.12.: Wartung blockiert Anfragen höchstens 6 s (läuft danach im Hintergrund weiter) */
  return Promise.race([VOR.p.then(() => ALLE_OK || allesZurueck(store)), new Promise(r => setTimeout(r, 6000))]).catch(() => {});
}
// Erfolg „Nachbarn“: nur für beanspruchte Namen, die in der Nachbarn-Liste stehen (+10 Muschel-Taler, einmalig)
// 👯 14.12.: Freundschafts-Serie – Tage am Stück, an denen beide Nachbarn eingeloggt waren
// 🎣 14.12.: „Meister-Angler“ – alle Fänge einer Insel im Album
async function meisterAngler(store, nm) {
  const hab = new Set((await liste(store, "x/fisch/" + nm + "/")).map(k => k.split("/")[3]));
  const proInsel = {}; for (const [id, [, i]] of Object.entries(FISCHE)) (proInsel[i] = proInsel[i] || []).push(id);
  return Object.values(proInsel).some(L => L.every(id => hab.has(id)));
}
async function freundSerien(store, nm, heute) {
  const out = [], frd = [...new Set((NACHBAR_GRUPPEN || []).filter(g => g.includes(nm)).flat())].filter(f => f !== nm);
  if (!frd.length) return out;
  const tage = async (n) => new Set((await buch(store, n)).filter(e => e.art === "login").map(e => e.id.slice(0, 10)));
  const ta = await tage(nm);
  const TB = await Promise.all(frd.slice(0, 6).map(tage));
  for (const [i, f] of frd.slice(0, 6).entries()) {
    const tb = TB[i], beide = ta.has(heute) && tb.has(heute);
    let d0 = beide ? heute : gestern(heute), n = 0; while (ta.has(d0) && tb.has(d0) && n < 400) { n++; d0 = gestern(d0); }
    out.push({ n: f, tage: n, heute: beide, er: tb.has(heute) });
  }
  return out;
}
async function nachbarErf(store, nm) {
  if (!NACHBARN || !NACHBARN.has(nm)) return false;
  const es = getStore("erfolge"), pre = "e/" + nm + "/NACHBAR/";
  if ((await es.list({ prefix: pre })).blobs.length) return false;
  await es.set(pre + Date.now(), "1");
  const bp = "b/" + nm + "/erf/NACHBAR/";
  if (!(await store.list({ prefix: bp })).blobs.length) await store.set(bp + erfTaler("NACHBAR"), String(Date.now()));
  return true;
}
// Erfolg „Live-Fan“: wer im TikTok-LIVE war (Merker live/<name>) und beansprucht ist
async function liveErf(store, nm) { return (await store.get("live/" + nm)) ? await liveVergeben(store, nm) : false; }
// Taler-Rangliste zwischenspeichern (Server-Speicher + Blob, 45 s): das Durchzählen aller Buchungen dauert,
// die Rangliste soll aber sofort da sein
// 🏅 Erfolge-Rangliste: verschiedene Erfolge je beanspruchtem Namen (Server- und Browser-Erfolge, jeder einmal), 60 s zwischengespeichert
// alle Angelstellen (0 Haupt-Insel, 1 Kokos-Küste, 2 Sunken Pearl, 3 Weltenbaum) – für „Angel-Influencer"; bei neuer Angelstelle hier ergänzen
const EVENTPROFI_ST = ["ev_wochenmarkt", "ev_flohmarkt", "ev_konzert", "ev_feuerwerk", "ev_kino", "ev_quiz", "ev_sunset", "ev_yoga", "ev_turnier", "ev_clubnacht", "ev_pilates", "ev_palastfest"];
const ANGELSTELLEN = [0, 1, 2, 3];
const NICHT_RANG = new Set(["ERSTER", "GRUENDER", "TESTER", "ERSTFOL", "OG", "LEBKUCHEN", "RUECKENWIND", "LEUCHTFEUER", "HERZTIER"]);// feste Abzeichen (Schöpfer, Gründer) zählen nie für die Erfolge-Rangliste
// Nicht als „erspielt“ gezählt: gekaufte (Echtgeld), erstattete, geschenkte, Einlade-Belohnung und Verkauf aus dem Inventar.
const NICHT_ERSPIELT = new Set(["code", "euro", "euro-zurueck", "geschenk_in", "einladung", "eingeladen", "verkauf", "null", "neupaket", "idee", "vermisst"]);
// 🎁 25.12.: Willkommens-Paket für neue Spieler – einmalig statt des ersten Tagesgeschenks, öffnet am Morgen nach dem Verknüpfen (6 Uhr), 4 Taler (zählen nicht für die Rangliste); null = keins (mehr)
const neuPaket = (B, ts) => { if (!(ts >= Date.parse("2026-12-25T00:00:00+01:00")) || B.some(e => e.art === "neupaket" || e.art === "geschenk")) return null; const m = new Date(Date.parse(tag(ts - 6 * 36e5)/* 26.12. (Alex): nie länger als 24 Stunden – wer nachts vor 6 Uhr kommt, darf schon am selben Morgen öffnen */ + "T12:00:00Z") + 864e5).toISOString().slice(0, 10); return { ab: berlinMs(m + "T06:00") }; };
// 25.12.: dasselbe Paket für alle, die mindestens 2 ganze Tage weg waren (x/wpaket/<Name> = öffnet am nächsten Morgen) – wird beim ersten Besuch des Tages geprüft
async function rueckPaket(store, nm, heute, ts) {
  if (await store.get("x/wpaket/" + nm)) return;
  const [B, T, E] = await Promise.all([buch(store, nm), liste(store, "x/tagda/" + nm + "/"), liste(getStore({ name: "erfolge", consistency: "strong" }), "e/" + nm + "/")]); if (neuPaket(B, ts)) return;
  const plus = (t, n) => new Date(Date.parse(t + "T12:00:00Z") + n * 864e5).toISOString().slice(0, 10);
  const L = [...T.map(k => k.split("/").pop()), ...B.filter(e => !["geschenk_in", "spielpreis", "eingeladen", "einladung"].includes(e.art)).map(e => e.id.slice(0, 10)), ...E.map(k => Number(k.split("/")[3])).concat(ts).filter(z => z > 1e12).map(z => tag(z))].filter(t => /^\d{4}-\d\d-\d\d$/.test(t) && t < heute).sort();
  if (L.length && L[L.length - 1] <= plus(heute, -3)) await store.set("x/wpaket/" + nm, JSON.stringify({ ab: berlinMs(plus(tag(Date.now() - 6 * 36e5), 1) + "T06:00"), z: 1 }));
}
// 🎟️ 25.12.: Fähren-Gutschein aus dem Paket = 3 kostenlose Fahrten; zählt nur bei Fahrten, die sonst Taler kosten, verfällt nie
const GUTF = 3, gutRest = B => ticketVon(B) === 2 ? 0 : Math.max(0, B.filter(e => e.art === "gutschein").length * GUTF - B.filter(e => e.art === "gutfahrt").length);
// 20.12.: Rangliste = alle ERSPIELTEN Muschel-Taler insgesamt (Summe aller Einnahmen). Ausgeben, Spenden und Verschenken ändern nichts.
const verdient = keys => { let s = 0; for (const k of keys) { const [, , art, , a0] = k.split("/"), a = Number(a0) || 0; if (a > 0 && !NICHT_ERSPIELT.has(art)) s += a; } return s; };
// verschiedene Erfolge eines Namens (Buchungen + Erfolge-Einträge, jeder einmal; entzogene zählen wie im Muschelpass nicht)
function erfAnzahl(n, bKeys, eKeys) {
  const TS = {}, S = new Set();
  for (const k of eKeys) { const [, , K, ts] = k.split("/"), t = Number(ts); if (t && (TS[K] == null || t < TS[K])) TS[K] = t; }
  const entzogen = id => { const t = TS[id]; if (t == null) return false; const e = (ENTZUG[n] || {})[id]; if (e != null && (Array.isArray(e) ? t >= e[0] && t <= e[1] : t <= e)) return true; const v = ENTZUG_ALLE[id]; if (v) { const Z = Array.isArray(v[0]) ? v : [v]; if (Z.some(([a, b]) => t >= a && t <= b)) return true; } return false; };
  const dazu = id => { if (!NICHT_RANG.has(id) && ERF_GUELTIG.has(id) && !entzogen(id)) S.add(id); };
  for (const k of bKeys) { const t = k.split("/"); if (t[2] === "erf") dazu(t[3]); }
  for (const k of eKeys) dazu(k.split("/")[2]);
  return S.size;
}
// 27.12.: Pfeile in der Erfolge-Rangliste – Stand zu Beginn des gestrigen Tages (wie bei den Talern), aus den Zeitpunkten der Erfolge gerechnet
const tagBeginn = d => { let t = Date.parse(d + "T00:00:00Z") - 2 * 36e5; if (berlinTag(t) !== d) t += 36e5; return t; };
function erfVorher(n, bKeys, eKeys, bis) {
  const TS = {}; for (const k of eKeys) { const [, , K, ts] = k.split("/"), t = Number(ts) || 0; if (TS[K] == null || t < TS[K]) TS[K] = t; }
  const alt = id => TS[id] == null || TS[id] < bis;
  return erfAnzahl(n, bKeys.filter(k => { const t = k.split("/"); return t[2] !== "erf" || alt(t[3]); }), eKeys.filter(k => alt(k.split("/")[2])));
}
// 📡 23.12.: laufende Werte aller verknüpften Namen (x/werte): {name: [erspielte Taler, Erfolge]}. Neu gerechnet werden nur Namen mit
// einer Marke (lib/bewegung.mjs); alle 30 Min. und bei Tageswechsel wird zur Sicherheit komplett neu gezählt.
const WERTE_FRISCH = 8000, WERTE_VOLL = 30 * 60000, MARKE_ALT = 3 * 60000;
let WERTE = null, WERTE_P = null;
async function werteNeu(store) {
  const jetzt = Date.now(), heute = tag();
  let C = null; try { C = JSON.parse((await store.get("x/werte")) || "null"); } catch (e) {}
  if (C && C.v === 1 && C.tag === heute && jetzt - C.t < WERTE_FRISCH) return C;
  const es = getStore({ name: "erfolge", consistency: "strong" }), marken = (await liste(store, "x/bew/")).map(k => { const [, , ts, n, f] = k.split("/"); return { k, ts: Number(ts) || 0, n, f: f === "1" }; });
  if (!C || C.v !== 1 || C.tag !== heute || !C.vorE || !C.vorH || jetzt - C.voll > WERTE_VOLL) {
    const [cL, bL, eL, vor, hat] = await Promise.all([liste(store, "c/"), liste(store, "b/"), liste(es, "e/"), store.get("r/" + gestern(heute)), store.get("r/" + heute)]);
    const W = {}, B = {}, E = {}, V = {}, H = {}, bis = tagBeginn(gestern(heute)), bisH = tagBeginn(heute);
    for (const k of bL) { const n = k.split("/")[1]; (B[n] = B[n] || []).push(k); } for (const k of eL) { const n = k.split("/")[1]; (E[n] = E[n] || []).push(k); }
    for (const c of cL) { const n = c.slice(2); if (n !== "test.muschel" && BEWOHNER.has(n)) W[n] = [verdient(B[n] || []), erfAnzahl(n, B[n] || [], E[n] || [])]; if (W[n]) { V[n] = [0, erfVorher(n, B[n] || [], E[n] || [], bis)]; H[n] = erfVorher(n, B[n] || [], E[n] || [], bisH); } }
    C = { v: 1, tag: heute, voll: jetzt, w: W, vor: JSON.parse(vor || "null"), vorE: reihe(V, 1).slice(0, 100).map(x => x[0]), vorH: H };
    if (!hat) await store.set("r/" + heute, JSON.stringify(reihe(W, 0).slice(0, 50).map(x => x[0])));
  } else {
    const namen = [...new Set(marken.map(m => m.n))].filter(n => n !== "_spiel" && n !== "test.muschel" && BEWOHNER.has(n));
    await Promise.all(namen.map(async n => { const [c, b, e] = await Promise.all([store.get("c/" + n), liste(store, "b/" + n + "/"), liste(es, "e/" + n + "/")]); if (c) C.w[n] = [verdient(b), erfAnzahl(n, b, e)]; else delete C.w[n]; }));
  }
  if (!C.sp || C.spW !== spWoche() || marken.some(m => m.n === "_spiel")) { const R = await spRang(store, null); C.sp = Object.fromEntries(Object.entries(R.spiele).map(([k, v]) => [k, v.top])); C.spW = R.woche; }
  C.t = jetzt; C.bew = marken.filter(m => m.n !== "_spiel" && jetzt - m.ts < MARKE_ALT).map(m => [kurz(m.n), m.ts, m.f ? 1 : 0]);
  await store.set("x/werte", JSON.stringify(C));
  // Marken erst nach 3 Minuten löschen: so geht auch bei zwei gleichzeitigen Berechnungen keine Änderung verloren
  await Promise.all(marken.filter(m => jetzt - m.ts >= MARKE_ALT).slice(0, 200).map(m => store.delete(m.k).catch(() => {})));
  return C;
}
async function werte(store) {
  if (WERTE && WERTE.tag === tag() && Date.now() - WERTE.t < WERTE_FRISCH) return WERTE;
  if (!WERTE_P) WERTE_P = werteNeu(store).then(C => (WERTE = C)).finally(() => { WERTE_P = null; });// gleichzeitige Anfragen teilen sich eine Berechnung
  return WERTE_P;
}
const reihe = (W, i) => Object.entries(W).map(([n, v]) => [n, v[i]]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1));
const erfDaten = async store => reihe((await werte(store)).w, 1);
async function rangDaten(store) { const C = await werte(store); return { order: reihe(C.w, 0), vor: C.vor, beansprucht: Object.keys(C.w).length }; }
// 🎣 27.12.: Angel-Rangliste – jeder verschiedene Fang zählt einmal. Zwischenstand 60 s; „heute“ = Reihenfolge zu Tagesbeginn, „vor“ = die vom Vortag (Pfeile)
async function fischRang(store, me) {
  const heute = tag(), zaehl = L => new Set(L.filter(f => FISCHE[f])).size; let C = null; try { C = JSON.parse((await store.get("x/fischrang")) || "null"); } catch (e) {}
  if (!C || C.tag !== heute || Date.now() - C.t > 60000) {
    const M = {}; for (const k of await liste(store, "x/fisch/")) { const [, , n, f] = k.split("/"); if (n !== TST && BEWOHNER.has(n)) (M[n] = M[n] || []).push(f); }
    const w = Object.fromEntries(Object.entries(M).map(([n, L]) => [n, [zaehl(L)]])), O = reihe(w, 0).map(x => x[0]);
    C = { t: Date.now(), tag: heute, w, vor: C && C.tag !== heute ? C.heute : (C && C.vor) || O, heute: C && C.tag === heute ? C.heute : O };
    await store.set("x/fischrang", JSON.stringify(C));
  }
  const w = { ...C.w }; for (const n of Object.keys(w)) if (!BEWOHNER.has(n)) delete w[n];
  if (me && me !== TST && BEWOHNER.has(me)) w[me] = [zaehl((await liste(store, "x/fisch/" + me + "/")).map(k => k.split("/")[3]))];// eigener Stand immer frisch
  return { order: reihe(w, 0), vor: C.vor };
}
const talerTop = (order, vor) => order.slice(0, 20).map(([n, v], i) => { const j = vor ? vor.indexOf(n) : -1; return { n: "@" + n, stand: v, d: vor ? (j < 0 ? "neu" : j - i) : null }; });
async function kasseStand() {
  const ks = getStore({ name: "inselkasse", consistency: "strong" });
  const [alt, b, s] = await Promise.all([ks.get("stand", { type: "json" }), liste(ks, "b/").then(ohneTest), liste(ks, "s/").then(ohneTest)]), ziel = {};
  let bonus = Number(((typeof alt === "string" ? JSON.parse(alt) : alt) || {}).bonus) || 0;
  const je = {}; for (const k of b) { const [, n, z] = k.split("/"), ts = Number(String(z).split("-")[0]); if (ts > 0) (je[n] = je[n] || []).push(ts); }// alte Story-Buchungen: je Name höchstens eine pro 7 Tage (wie kasse.mjs)
  for (const L of Object.values(je)) { let last = 0; for (const t of L.sort((x, y) => x - y)) if (!last || t - last >= 7 * 864e5) { bonus += 50; last = t; } }
  for (const k of s) { const p = k.split("/"), a = Number(p[p.length - 1]) || 0, i = String(p[2] || "").indexOf("-Z"); bonus += a; if (i >= 0) { const z = p[2].slice(i + 2); ziel[z] = (ziel[z] || 0) + a; } }
  return { bonus, ziel };
}
// Alles, was auf der Seite live mitläuft – für alle Besucher dieselbe Antwort (10 s im Netlify-Zwischenspeicher, deshalb günstig)
async function liveStand(store) {
  const [C, kasse, lr] = await Promise.all([werte(store), kasseStand().catch(() => null), store.get("liverang")]), m = reihe(C.w, 0), e = reihe(C.w, 1);
  let lrt = 0; try { lrt = JSON.parse(lr || "null").ts || 0; } catch (x) {}
  return { ok: true, t: C.t, bew: C.bew || [], kasse, lr: lrt, sp: C.sp, einwohner: BEWOHNER.size, beansprucht: Object.keys(C.w).length,
    m: { top: talerTop(m, C.vor), w: m.map(x => x[1]) }, e: { top: talerTop(e, C.vorE), w: e.map(x => x[1]) } };
}
// Freunde einladen: Klick auf den Einladungslink wird mit Zeitpunkt beim Server vermerkt (Token). Beim Beanspruchen zählt
// die Einladung nur, wenn der Neue erst NACH dem Klick eingezogen ist, nicht sich selbst einlädt und noch nie gezählt wurde.
// Belohnung: je +20 Muschel-Taler (seit 21.12., vorher 15; zählen nicht für die Rangliste) für den Einladenden und den Eingeladenen, Erfolg „Inselbotschafter“ in 5 Stufen: 1 · 3 · 5 · 10 · 25 Einladungen (je +10).
const berlinTag = ms => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date(ms));
// 23.12.: mehrere Einladungslinks möglich (kommagetrennt, neuester zuletzt) – es zählt der neueste gültige
async function einladungPruefen(store, nm, kts) { if (nm === TST) return null; for (const kt of String(kts || "").split(",").slice(-5).reverse()) { const v = await einladungEine(store, nm, kt); if (v) return v; }
  // 23.12.: von Alex bestätigte Einladung (insel.json → eingeladen_von), z. B. wenn der Link auf einem anderen Gerät geöffnet wurde
  const von = EINGELADEN_VON[nm]; return von && von !== nm && BEWOHNER.has(von) && !(await store.get("x/eingeladen/" + nm)) ? einladungGut(store, nm, von) : null; }
// 23.12.: Einlader beim Verknüpfen selbst angegeben – nur wer in den letzten 14 Tagen eingezogen ist; der Einlader muss schon da gewesen sein, nie gegenseitig
async function einladungName(store, nm, v) {
  const von = String(v || "").trim().toLowerCase().replace(/^@/, "");
  if (!von || von === nm || von === "echter.alex" || von === "test.muschel" || !BEWOHNER.has(von) || !SEIT[nm] || !SEIT[von]) return null;
  if (SEIT[nm] < berlinTag(Date.now() - 14 * 864e5) || SEIT[von] > SEIT[nm]) return null;
  if (await store.get("x/eingeladen/" + nm)) return null;
  if ((JSON.parse((await store.get("x/eingeladen/" + von)) || "{}")).von === nm) return null;
  // Abgleich mit dem Link: Es muss eine noch nicht verbrauchte Öffnung genau dieses Einladungslinks geben (höchstens 14 Tage alt, nicht erst nach dem Einzug) – jede zählt nur einmal
  const K = await liste(store, "x/klick/"), P = [];
  for (let i = 0; i < K.length; i += 100) P.push(...await Promise.all(K.slice(i, i + 100).map(async q => [q, JSON.parse((await store.get(q)) || "null")])));
  const T = P.filter(([, k]) => k && k.von === von && !k.fuer && Date.now() - k.ts < 14 * 864e5 && berlinTag(k.ts) <= SEIT[nm]).sort((a, b) => a[1].ts - b[1].ts)[0];
  if (!T) return null;
  await store.set(T[0], JSON.stringify({ ...T[1], fuer: nm }));
  return einladungGut(store, nm, von);
}
async function einladungEine(store, nm, kt) {
  if (!kt || !/^[0-9a-f-]{36}$/.test(kt)) return null;
  const k = JSON.parse((await store.get("x/klick/" + kt)) || "null");
  if (!k || !k.von || k.von === nm || !BEWOHNER.has(k.von)) return null;
  if (!SEIT || !SEIT[nm] || SEIT[nm] < berlinTag(k.ts)) return null;// war schon vor dem Klick Bewohner
  if (await store.get("x/eingeladen/" + nm)) return null;
  await store.set("x/klick/" + kt, JSON.stringify({ ...k, fuer: k.fuer || nm }));// verbraucht: kann nicht mehr über das Namensfeld genutzt werden
  return einladungGut(store, nm, k.von);
}
const EINL_NAMEN = new Set(Object.entries(EINGELADEN_VON).flat());
async function einladungGut(store, nm, von) {
  const k = { von };
  await store.set("x/eingeladen/" + nm, JSON.stringify({ von: k.von, ts: Date.now() }));
  await store.set("b/" + k.von + "/einladung/" + nm + "/20", String(Date.now()));
  await store.set("b/" + nm + "/eingeladen/" + k.von + "/20", String(Date.now()));// 21.11.: auch der eingeladene Freund bekommt Muschel-Taler (seit 21.12. je 20, zählen nicht für die Rangliste)
  const anzahl = (await store.list({ prefix: "b/" + k.von + "/einladung/" })).blobs.length;
  { const es = getStore("erfolge"); for (const [g, id] of [[1, "BOTSCHAFTER1"], [3, "BOTSCHAFTER2"], [5, "BOTSCHAFTER3"], [10, "BOTSCHAFTER4"], [25, "BOTSCHAFTER5"]]) {
    if (anzahl < g) continue; const pre = "e/" + k.von + "/" + id + "/";
    if (!(await es.list({ prefix: pre })).blobs.length) { await es.set(pre + Date.now(), "1"); await store.set("b/" + k.von + "/erf/" + id + "/" + erfTaler(id), String(Date.now())); await store.set("x/erfmeld/" + k.von + "/" + id, "1"); } } }// 24.12.: mit Erfolgs-Pop-up beim nächsten Besuch
  return k.von;
}
// ---------- Muschel-Shop ----------
// Tagesangebot: je Kategorie 2 Items, Seltenheit nach Gewicht (Stufe zuerst, dann Item), für alle gleich, neu um 0:00 Uhr (Berlin).
// Einmal am Tag erzeugt und gespeichert (x/shop/<tag>); „Einzigartig“-Items gibt es nur ein einziges Mal (x/einzig/<id>).
function zufall(seed) { let h = 2166136261; for (const ch of seed) h = Math.imul(h ^ ch.charCodeAt(0), 16777619); return () => { h += 0x6D2B79F5; let t = h; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// 🐾 Tierheim-Shop (Tierheim eröffnet 17.11.); täglich um 0:00 neu, je Tierart 2 Tiere (Stufe nach Gewicht, „Einzigartig“ nie)
const TIERHEIM_AB = 800;
const tierheimOffen = () => true;// eröffnet am 17.11.2026
async function tierAngebot(store, heute) {
  const k = "x/tierheim/" + heute, alt = await store.get(k); if (alt) return JSON.parse(alt);
  const r = zufall("tierheim-" + heute), ids = [], arten = [...new Set(Object.keys(SHOP.items).filter(id => SHOP.items[id][0] === "tier").map(id => id.split("_")[1]))];
  for (const art of arten) {
    let pool = Object.entries(SHOP.items).filter(([id, v]) => v[0] === "tier" && id.split("_")[1] === art && v[2] < 10);
    for (let n = 0; n < 2 && pool.length; n++) {
      const st = [...new Set(pool.map(([, v]) => v[2]))], sum = st.reduce((s, x) => s + SHOP.stufen[x - 1], 0);
      let z = r() * sum, w = st[st.length - 1]; for (const x of st) { z -= SHOP.stufen[x - 1]; if (z < 0) { w = x; break; } }
      const kand = pool.filter(([, v]) => v[2] === w), pick = kand[Math.floor(r() * kand.length)][0];
      ids.push(pick); pool = pool.filter(([id]) => id !== pick);
    }
  }
  await store.set(k, JSON.stringify(ids)); return ids;
}
async function angebot(store, heute) {
  const k = "x/shop/" + heute, alt = await store.get(k);
  if (alt) { const L = JSON.parse(alt); if (!L.some(id => SHOP.items[id] && SHOP.items[id][2] === 10)) return L; }// „Einzigartig“ nie im Shop (17.11.)
  const weg = new Set((await liste(store, "x/einzig/")).map(x => x.slice(9))), r = zufall("muschelshop-" + heute), ids = [];
  for (const kat of SHOP.kat) {
    let pool = Object.entries(SHOP.items).filter(([id, v]) => v[0] === kat && v[2] < 10 && !weg.has(id) && !SCHILD_FEST.has(id));// 🌅 nur durch den Starter-Pfad, 🎄 nur durch den Geheimcode
    for (let n = 0; n < 2 && pool.length; n++) {
      const st = [...new Set(pool.map(([, v]) => v[2]))], sum = st.reduce((s, x) => s + SHOP.stufen[x - 1], 0);
      let z = r() * sum, w = st[st.length - 1]; for (const x of st) { z -= SHOP.stufen[x - 1]; if (z < 0) { w = x; break; } }
      const kand = pool.filter(([, v]) => v[2] === w), pick = kand[Math.floor(r() * kand.length)][0];
      ids.push(pick); const rest = pool.filter(([id, v]) => v[1] !== SHOP.items[pick][1]);// zweites Item möglichst aus einem anderen Bereich
      pool = rest.length ? rest : pool.filter(([id]) => id !== pick);
    }
  }
  await store.set(k, JSON.stringify(ids));
  return ids;
}
/* 19.12.: Verkauf im Inventar: Besitz = Käufe minus Verkäufe (Buchung art „verkauf“, id = Zeit-id) */
const besitz = (B) => { const c = {}; for (const e of B) { if (e.art === "kauf") c[e.id.slice(11)] = (c[e.id.slice(11)] || 0) + 1; else if (e.art === "verkauf") c[e.id.slice(14)] = (c[e.id.slice(14)] || 0) - 1; } return Object.keys(c).filter(k => c[k] > 0); };
// 🗺️ Schatzsuche (24.12.): weitere Schätze hier und in vorlage.html (SCHAETZE) eintragen; SCHATZ_LOHN = Titel/Rahmen ab so vielen gehobenen Schätzen (steigerbar)
const SCHAETZE = { wb1: { x: 2312, y: -326, taler: 8 } };
const SCHATZ_LOHN = [[1, "rahmen_schatz"], [1, "titel_schatz1"]];
const schatzVon = B => ({ karte: B.filter(e => e.art === "schatzkarte").map(e => e.id), fund: B.filter(e => e.art === "schatz").map(e => e.id) });
// 🎁 27.12.: Treue-Geschenke, je einmal ab so vielen Tagen am Stück; gibt es nur hier (Zeichnungen: treue_art.py)
const TREUEG = [[8, "schild_stammgast"], [15, "kopf_perlencap"], [29, "titel_seele"], [43, "fahne_flamme"], [57, "schuhe_leucht"], [85, "rahmen_korallenriff"], [113, "deko_brunnen"], [141, "brille_muschel"], [183, "tier_seedrache_1"], [225, "pass_leuchtbucht"], [267, "dach_muschel"], [309, "fz_manta"], [365, "komplett_legende"], [365, "schild_legende"]];
const SCHILD_FEST = new Set([...TREUEG.map(x => x[1]), "schild_sunrise", "rahmen_schatz", "titel_schatz1", "titel_lichtblick", "deko_himmelslaterne", "hose_bauhelfer", "titel_polier", "deko_bagger", "kopf_bauhelm", "shirt_warnweste", "schild_baumeister", ...CODES.filter(c => c.schild).map(c => "schild_" + c.schild)]);
// 🎄 23.12.: Code-Namensschild ist ein richtiger Inventar-Gegenstand (vorher nur in x/nschild – ein anderes Schild verdeckte es, zurückwechseln ging nicht). Trägt man noch keins, wird es angelegt.
async function schildGeben(store, nm, c) {
  const id = "schild_" + c.schild; if (!SHOP.items[id]) return false;
  await store.set("b/" + nm + "/kauf/" + tag() + "-" + id + "/0", String(Date.now()));
  const a = JSON.parse((await store.get("a/" + nm)) || "{}"), frei = !a.schild;
  if (frei) { a.schild = id; await store.set("a/" + nm, JSON.stringify(a)); const alle = await ausruestungAlle(store); alle[nm] = a; await store.set("x/ausruestung", JSON.stringify(alle)); }
  let G = {}; try { G = JSON.parse((await store.get("x/nschild")) || "{}"); } catch (e) {}
  if (G[nm]) { delete G[nm]; await store.set("x/nschild", JSON.stringify(G)); }
  return frei;
}
// 26.12.: Wer vor dem neuen Start-Look schon Kleidung/Frisur/Kopf/Brille gekauft oder geschenkt bekommen hat, behält sein bisheriges Aussehen.
// Wird genau einmal aus den Kontobüchern ermittelt und bleibt danach fest.
let OPTIK = null;
async function optikAlt(store) {
  if (OPTIK) return OPTIK;
  try {
    const da = await store.get("x/optikalt"); if (da) return (OPTIK = JSON.parse(da));
    const S = new Set(), P = ["frisur", "shirt", "hose", "schuhe", "komplett", "kopf", "brille"];
    for (const k of await liste(store, "b/")) { const t = k.split("/"); if (t[2] !== "kauf") continue; const it = SHOP.items[t[3].slice(11)]; if (it && P.includes(it[1])) S.add(t[1]); }
    for (const [n, a] of Object.entries(await ausruestungAlle(store))) if (P.some(p => a[p])) S.add(n);
    await store.set("x/optikalt", JSON.stringify([...S])); return (OPTIK = [...S]);
  } catch (e) { return []; }
}
async function ausruestungAlle(store) { return JSON.parse((await store.get("x/ausruestung")) || "{}"); }
// 🎉 25.12.: Besonderes – Undercover, Zwilling, Perfektes Timing
const undercover = async (store, nm, was) => {// was: frisur, outfit, haut – alle drei am selben Tag gewechselt
  const p = "x/undercover/" + nm + "/" + tag() + "/"; await store.set(p + was, "1");
  return (await liste(store, p)).length >= 3 && await erfFuer(store, nm, "UNDERCOVER");
};
const timingJetzt = () => { const u = new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date()); return u === "11:11" || u === "22:22"; };
const KLEID = id => String(id || "").startsWith("mkleid_");// 👗 25.12.: Kleid liegt auf dem Platz „shirt“ und ersetzt das Unterteil
const gleichesOutfit = (a, b) => !!a && !!b && (a.komplett || b.komplett ? a.komplett === b.komplett : !!a.shirt && a.shirt === b.shirt && (KLEID(a.shirt) || !!a.hose && a.hose === b.hose));
const bisMitternacht = () => { const n = Date.now(), h = new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23" }).format(new Date(n)).split(":").map(Number); return 86400000 - ((h[0] * 60 + h[1]) * 60 + h[2]) * 1000; };

export default async (req) => {
  const kopie = req.method === "POST" ? req.clone() : null, r = await antwort(req);
  if (kopie && SOFORT.size) try {
    const nm = String((await kopie.json()).name || "").trim().toLowerCase().replace(/^@/, ""), L = SOFORT.get(nm);
    if (L && r.ok) { const d = await r.clone().json(); if (d.ok) { SOFORT.delete(nm); await Promise.all(L.map(k => store0().delete("x/erfmeld/" + nm + "/" + k))); d.erfNeu = [...new Set([...(d.erfNeu || []), ...L])]; d.erfMeld = [...new Set([...(d.erfMeld || []), ...L])]; return json(d); } }
  } catch (e) {}
  return r;
};
const store0 = () => getStore({ name: "muscheln", consistency: "strong" });
const antwort = async (req) => {
  const START = Date.now();
  const store = mitMarken(getStore({ name: "muscheln", consistency: "strong" }));
  await vorarbeit(store);
  const url = new URL(req.url);
  if (req.method === "GET" && url.searchParams.get("weltenbaum")) return json({ ok: true, ...(await wbInfo(store, null)) });// 🌳
  if (req.method === "GET" && url.searchParams.get("wochenziele")) { const S = await wzStand(store); return jsonCdn({ ok: true, ziele: wzListe(S), lat: await latZahl(store) }); }
  if (req.method === "GET" && url.searchParams.get("forschung")) { const F = await forschStand(store, tag()); return jsonCdn({ ok: true, gesamt: F.gesamt, stufen: FORSCH_STUFEN, top: F.top, forscher: F.forscher, max: FORSCH_MAX }); }
  if (req.method === "GET" && url.searchParams.get("duell")) { const id = String(url.searchParams.get("duell")).replace(/[^a-z0-9]/g, "").slice(0, 12); return json(await duellInfo(store, id)); }
  if (req.method === "GET" && url.searchParams.get("spielrang")) { { const [R, T] = await Promise.all([spRang(store, null), spTagStand(store, null), spPreise(store).catch(() => {})]); return json({ ...R, schwer: T }); } }
  if (req.method === "GET" && url.searchParams.get("palmtop")) return json({ ok: true, top: palmMix((await palmAlle(store)).filter(x => x.nm !== TST && BEWOHNER.has(x.nm))).slice(0, 5) });
  if (req.method === "GET" && url.searchParams.get("hof")) return json(await hofStand(store));
  if (req.method === "GET" && url.searchParams.get("live")) return new Response(JSON.stringify(await liveStand(store)), { headers: { "content-type": "application/json", "cache-control": "public, max-age=0, must-revalidate", "netlify-cdn-cache-control": "public, durable, s-maxage=10, stale-while-revalidate=20" } });// 📡
  if (req.method === "GET" && url.searchParams.get("erftop")) {
    const order = await erfDaten(store), vorE = (await werte(store)).vorE, me = (url.searchParams.get("name") || "").trim().toLowerCase().replace(/^@/, "");
    const top = talerTop(order, vorE);
    let platz = null, stand = null; if (me) { const i = order.findIndex(x => x[0] === me); if (i >= 0) { platz = i + 1; stand = order[i][1]; } }
    return json({ top, platz, stand, bis10: platz && platz > 20 && top[19] ? top[19].stand - stand + 1 : null, anzahl: order.length });
  }
  if (req.method === "GET" && url.searchParams.get("fischtop")) {
    const me = (url.searchParams.get("name") || "").trim().toLowerCase().replace(/^@/, ""), { order, vor } = await fischRang(store, me), top = talerTop(order, vor), i = me ? order.findIndex(x => x[0] === me) : -1;
    return json({ top, platz: i >= 0 ? i + 1 : null, stand: i >= 0 ? order[i][1] : null, bis10: i >= 20 ? top[19].stand - order[i][1] + 1 : null, anzahl: order.length });
  }
  if (req.method === "GET" && url.searchParams.get("top")) {
    // Taler-Rangliste: Top 10 der beanspruchten Namen nach Kontostand, Pfeile im Vergleich zu gestern, optional eigener Platz
    const { order, vor, beansprucht } = await rangDaten(store);
    const top = talerTop(order, vor);
    const me = (url.searchParams.get("name") || "").trim().toLowerCase().replace(/^@/, "");
    let platz = null, stand = null;
    if (me) { const i = order.findIndex(x => x[0] === me); if (i >= 0) { platz = i + 1; stand = order[i][1]; } }
    const bis10 = platz && platz > 20 && top[19] ? top[19].stand - stand + 1 : null;
    return json({ top, platz, stand, bis10, anzahl: order.length, beansprucht: beansprucht ?? null, einwohner: BEWOHNER.size });
  }
  if (req.method === "GET" && url.searchParams.get("shop")) {
    const ids = await angebot(store, tag());
    const weg = []; for (const id of ids) if (SHOP.items[id][2] === 10 && await store.get("x/einzig/" + id)) weg.push(id);
    return json({ tag: tag(), ids, weg, bis: bisMitternacht() });
  }
  if (req.method === "GET" && url.searchParams.get("sonder")) {// 💎 Sonderangebote (Einzigartig, Echtgeld): welche sind schon vergeben?
    const weg = []; for (const id of Object.keys(SHOP.items)) if (SHOP.items[id][4] && await store.get("x/einzig/" + id)) weg.push(id);
    return json({ ok: true, weg });
  }
  // öffentlich: nur die Anzahl der Likes eines Passes (für Besucher ohne beanspruchten Namen)
  if (req.method === "GET" && url.searchParams.get("likes")) {
    const an = String(url.searchParams.get("likes")).toLowerCase().replace(/^@/, "");
    if (!BEWOHNER.has(an) && an !== "echter.alex") return json({ n: 0 });
    return json({ n: (await liste(store, "x/like/" + an + "/")).length });
  }
  if (req.method === "GET" && url.searchParams.get("sand")) {
    const wo = woche(tag());
    return json({ woche: wo, n: ohneTest(await liste(store, "x/sand/" + wo + "/")).length, flut: flutJetzt() });
  }
  if (req.method === "GET" && url.searchParams.get("tierheim")) {
    const offen = tierheimOffen();
    return json({ tag: tag(), offen, ids: offen ? await tierAngebot(store, tag()) : [], weg: [], bis: bisMitternacht(), ab: TIERHEIM_AB });
  }
  if (req.method === "GET" && url.searchParams.get("rsieger")) {/* Regatta: Siegerboot erst 48 s nach Start (Tipp-Zeit vorbei) – für alle gleich, deshalb cachebar */
    const h = Math.floor(Number(url.searchParams.get("rsieger"))), jetzt = (Date.now() - Date.UTC(2026, 0, 1)) / 1000, hJ = Math.floor(jetzt / 3600);
    if (!(h >= 0) || h < hJ - 1 || h > hJ || jetzt < regattaStart(h) + 82) return new Response(JSON.stringify({ w: null }), { headers: { "content-type": "application/json", "cache-control": "no-store" } });
    return new Response(JSON.stringify({ w: await regattaSieger(store, h) }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=600" } });
  }
  // 28.12. (Alex): selbst gewählte Geschlechter für die Anrede auf Erfolge- und Berufe-Seite (steht genauso in ?aus=1)
  if (req.method === "GET" && url.searchParams.get("fg")) return new Response(JSON.stringify({ ...JSON.parse((await store.get("x/figuren")) || "{}"), ...FIG_HAND, [TST]: undefined }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=30" } });
  if (req.method === "GET" && url.searchParams.get("aus")) return new Response(JSON.stringify({ ...Object.fromEntries(Object.entries(await ausruestungAlle(store)).filter(([n]) => !imBau(n)))/* 🔨 ungeprüfte Namen nie öffentlich */, [TST]: undefined, _weg: await wegProzent(store)/* 📱 Balken zur App, nur Prozent */, _tn: { ...JSON.parse((await store.get("x/tnamen")) || "{}"), [TST]: undefined }/* 🧪 Ausrüstung des Testspielers sieht niemand */, _hf: JSON.parse((await store.get("x/hauttoene")) || "{}"), _fg: { ...JSON.parse((await store.get("x/figuren")) || "{}"), ...FIG_HAND }, _opt: await optikAlt(store), _ns: JSON.parse((await store.get("x/nschild")) || "{}") }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=30" } });
  if (req.method === "GET" && url.searchParams.get("jobruhe")) {
    // 💼 23.12.: wer mit Job seit mindestens 14 Tagen nicht aktiv war (gezählt ab Spielstart 20.12. 15 Uhr bzw. Einzug) – Hinweis für Alex bei
    // jedem Update und jeder Followerliste. Nie Verknüpfte zählen als nicht eingeloggt (4. Wert = verknüpft 1/0).
    const jt = Date.now(), ruhig = [], start = Date.parse("2026-12-20T15:00:00+01:00");
    const namen = Object.keys(JOBS);
    for (let i = 0; i < namen.length; i += 20) await Promise.all(namen.slice(i, i + 20).map(async n => {
      const c = JSON.parse((await store.get("c/" + n)) || "null"); let z = Math.max(start, Date.parse((SEIT[n] || "") + "T12:00:00Z") || 0, c ? Number(c.ts) || 0 : 0);
      for (const e of await buch(store, n)) { const m = /^(\d{4}-\d\d-\d\d)/.exec(e.id); if (m && ["login", "quest", "quest2", "angeln", "reuse", "giessen"].includes(e.art)) z = Math.max(z, Date.parse(m[1] + "T12:00:00Z")); }
      z = Math.max(z, Number(await store.get("x/da/" + n)) || 0);
      for (const k of await liste(store, "x/fahrt/" + n + "/")) z = Math.max(z, Number(k.split("/")[3]) || 0);
      const tage = Math.floor((jt - z) / 864e5); if (tage >= 14) ruhig.push([n, tage, JOBS[n], c ? 1 : 0]);
    }));
    ruhig.sort((x, y) => y[1] - x[1]);
    return new Response(JSON.stringify({ ruhig, jobs: namen.length }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=600" } });
  }
  if (req.method === "GET" && url.searchParams.get("einladungen")) {
    // Liste der angerechneten Einladungen (für die Nachbarschaft beim nächsten Listen-Update)
    const L = [];
    for (const k of await liste(store, "x/eingeladen/")) { const v = JSON.parse((await store.get(k)) || "{}"); L.push([v.von, k.slice(13), v.ts]); }
    return json({ einladungen: L });
  }
  if (req.method === "GET") {
    // öffentlich: nur, ob ein Name beansprucht ist (für den Hinweis im Muschelpass)
    const n = (url.searchParams.get("name") || "").trim().toLowerCase();
    if (!NAME.test(n)) return json({ fehler: "Name" }, 400);
    return json({ beansprucht: !!(await store.get("c/" + n.slice(1))) });
  }
  if (req.method !== "POST") return json({ fehler: "Methode" }, 405);
  let d = {};
  try { d = await req.json(); } catch (e) {}
  const name = String(d.name || "").trim().toLowerCase(), act = String(d.act || "");
  if (act === "klick") {
    // Einladungslink geöffnet: Werber + Zeitpunkt merken (ohne Anmeldung)
    const von = String(d.von || "").trim().toLowerCase().replace(/^@/, "");
    if (!/^[a-z0-9._]{1,40}$/.test(von) || !BEWOHNER.has(von)) return json({ ok: false });
    const kt = crypto.randomUUID();
    await store.set("x/klick/" + kt, JSON.stringify({ von, ts: Date.now() }));
    return json({ ok: true, kt });
  }
  if (act === "wer") {
    const m = (req.headers.get("cookie") || "").match(/(?:^|;\s*)mt-k=([^;]+)/);
    const [n, t] = m ? decodeURIComponent(m[1]).split("|") : [];
    if (!n || !t) return json({ ok: false });
    const c = JSON.parse((await store.get("c/" + n)) || "null");
    if (!tokOk(c, await sha(t))) return json({ ok: false });
    return mitCookie(json({ ok: true, n: "@" + n, t, bau: imBau(n) ? 1 : undefined }), n, t);
  }
  if (act === "pinLogin") {
    // 🔑 Anmelden mit Name + Muschel-PIN (in jedem Browser); nach 5 falschen Versuchen 1 Stunde gesperrt
    const n = String(d.name || "").trim().toLowerCase().replace(/^@/, ""), pin = String(d.pin || "");
    if (!/^[a-z0-9._]{1,40}$/.test(n) || !/^\d{4}$/.test(pin)) return json({ ok: false, grund: "eingabe" });
    if (n === "test.muschel" && !(await testOk(d))) return json({ ok: false, grund: "eingabe" });
    const c = JSON.parse((await store.get("c/" + n)) || "null");
    if (!c) return json({ ok: false, grund: "frei" });
    if (!c.pin) return json({ ok: false, grund: "keinepin" });
    const fk = "x/pinfail/" + n, F = JSON.parse((await store.get(fk)) || '{"n":0,"t":0}'), jetzt = Date.now();
    if (F.n >= 5 && jetzt - F.t < 3600e3) return json({ ok: false, grund: "gesperrt", min: Math.ceil((3600e3 - (jetzt - F.t)) / 60000) });
    if (c.pin !== (await sha(n + "|" + pin))) { const nn = (jetzt - F.t < 3600e3 ? F.n : 0) + 1; await store.set(fk, JSON.stringify({ n: nn, t: jetzt })); return json({ ok: false, grund: nn >= 5 ? "gesperrt" : "falsch", rest: Math.max(0, 5 - nn), min: 60 }); }
    if (F.n) await store.delete(fk);
    const t = crypto.randomUUID() + "-" + crypto.randomUUID();
    c.hs = [...(Array.isArray(c.hs) ? c.hs : []), await sha(t)].slice(-5);
    await store.set("c/" + n, JSON.stringify(c));
    return mitCookie(json({ ok: true, n: "@" + n, t, bau: imBau(n) ? 1 : undefined }), n, t);
  }
  if (act === "pinNeu") {
    // 🔑 26.12.: PIN vergessen – Alex erzeugt auf der Statistik-Seite einen Einmal-Code (x/pinreset/<Name> = {h, bis, v}). Hier wird nur PIN + Schlüssel in c/<Name> ausgetauscht, sonst nichts angefasst
    const n = String(d.name || "").trim().toLowerCase().replace(/^@/, ""), pin = String(d.pin || ""), code = String(d.code || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (!/^[a-z0-9._]{1,40}$/.test(n) || !/^\d{4}$/.test(pin) || code.length !== 6) return json({ ok: false, grund: "eingabe" });
    const k = "x/pinreset/" + n, R = JSON.parse((await store.get(k)) || "null"), roh = await store.get("c/" + n), c = JSON.parse(roh || "null");
    if (!R || !c) return json({ ok: false, grund: "code" });
    if (Date.now() > R.bis || R.v >= 5) { await store.delete(k); return json({ ok: false, grund: "abgelaufen" }); }
    if (R.h !== (await sha(n + "|" + code))) { R.v++; await store.set(k, JSON.stringify(R)); return json({ ok: false, grund: R.v >= 5 ? "abgelaufen" : "code", rest: Math.max(0, 5 - R.v) }); }
    const t = crypto.randomUUID() + "-" + crypto.randomUUID();
    await store.set("c/" + n, JSON.stringify({ ...c, h: await sha(t), hs: [], pin: await sha(n + "|" + pin) }));
    await store.delete(k); await store.delete("x/pinfail/" + n).catch(() => {});
    return mitCookie(json({ ok: true, n: "@" + n, t, bau: imBau(n) ? 1 : undefined }), n, t);
  }
  if (!NAME.test(name)) return json({ fehler: "Name" }, 400);
  const nm = name.slice(1), heute = tag();

  if (act === "claim") {
    if (nm === "test.muschel" && !(await testOk(d))) return json({ ok: false, grund: "eingabe" });
    if (nm === "echter.alex") return json({ ok: false, beansprucht: true });// Schöpfer: nicht beanspruchbar
    if (await store.get("c/" + nm)) return json({ ok: false, beansprucht: true });
    const pin = String(d.pin || "");
    if (!/^\d{4}$/.test(pin)) return json({ ok: false, grund: "pin" });// Muschel-PIN (4 Ziffern) ist Pflicht
    const neuBau = imBau(nm);
    if (neuBau) {// 🔨 noch keine Hütte: nur mit ausdrücklichem „bau“, erlaubten Namen und höchstens 600 offenen Baustellen
      if (!d.bau || !/^(?=.*[a-z])[a-z0-9._]{2,30}$/.test(nm) || unerlaubt(nm.replace(/[._]/g, " ")) || BAU_NIE.includes(nm)) return json({ ok: false, grund: "name" });
      if ((await liste(store, "x/bau/")).length >= 600) return json({ ok: false, grund: "voll" });
      await store.set("x/bau/" + nm, JSON.stringify({ ts: Date.now(), q: d.q === "ig" ? "ig" : d.q === "tt" ? "tt" : "", kt: String(d.kt || "").slice(0, 400), von: String(d.von || "").slice(0, 41) }));
    }
    const token = crypto.randomUUID() + "-" + crypto.randomUUID();
    await store.set("c/" + nm, JSON.stringify({ h: await sha(token), ts: Date.now(), pin: await sha(nm + "|" + pin) }));
    // bei gleichzeitigem Beanspruchen gewinnt, wessen Eintrag gespeichert blieb
    await new Promise(r => setTimeout(r, 300));
    const c = JSON.parse((await store.get("c/" + nm)) || "{}");
    if (c.h !== (await sha(token))) return json({ ok: false, beansprucht: true });
    if (neuBau) return mitCookie(json({ ok: true, token, bau: 1, neu: [] }), nm, token);
    const nachbar = await nachbarErf(store, nm), live = await liveErf(store, nm);
    const von = await einladungPruefen(store, nm, String(d.kt || "").slice(0, 400)) || await einladungName(store, nm, d.von);
    return mitCookie(json({ ok: true, token, von, neu: [...(nachbar ? ["NACHBAR"] : []), ...(live ? ["LIVE"] : [])] }), nm, token);
  }
  // alle weiteren Aktionen nur mit dem Schlüssel des Besitzers
  const c = JSON.parse((await store.get("c/" + nm)) || "null");
  if (!tokOk(c, await sha(String(d.token || "")))) return json({ fehler: "Nicht beansprucht", nr: Number(await store.get(NULL_ALLES)) || 0, bauweg: !c && imBau(nm) ? 1 : undefined }, 403);
  // 🔨 Hütte im Bau: abgebrochen (Liste ohne den Namen) oder fertig (Name steht in der Liste)
  const BAUT = imBau(nm); let bauFertig = null;
  if (BAUT || act === "stand") { let B = null; try { B = JSON.parse((await store.get("x/bau/" + nm)) || "null"); } catch (e) {}
    if (BAUT && B && bauAlt(B)) { await store.delete("c/" + nm); await store.delete("x/bau/" + nm); return json({ fehler: "Bau abgebrochen", bauweg: 1 }, 403); }
    if (!BAUT && B) { await store.delete("x/bau/" + nm); bauFertig = { von: await einladungPruefen(store, nm, B.kt).catch(() => null) || await einladungName(store, nm, B.von).catch(() => null) }; } }
  if (BAUT && (BAUZU.has(act) || act === "ofen" && d.was === "schenken")) return json({ ok: false, grund: "bau", bau: 1 });
  store.akteur = nm;
  // 📅 25.12.: einmal am Tag merken, dass jemand da war – auch ohne abgeholten Tagesbonus (für die Betreiber-Statistik)
  if (nm !== "test.muschel" && TAGDA.get(nm) !== heute) { TAGDA.set(nm, heute); const k = "x/tagda/" + nm + "/" + heute; try { if (!(await store.get(k))) { await store.set(k, "1"); await rueckkehr(store, getStore("erfolge"), nm, h => BEWOHNER.has(h) && h !== TST).catch(() => {});/* 🔎 stand am Vermissten-Brett */ await rueckPaket(store, nm, heute, Number(c.ts)); } } catch (e) {} }
  const paketDa = async B => { const N = neuPaket(B, Number(c.ts)); if (N) return N; try { const P = JSON.parse((await store.get("x/wpaket/" + nm)) || "null"); if (P && P.ab - Date.now() > 864e5) { P.ab -= 864e5; await store.set("x/wpaket/" + nm, JSON.stringify(P)); }/* 26.12.: alte, zu lange Countdowns kürzen */ return P; } catch (e) { return null; } };
  // 🟢 23.12.: gerade aktiv (nur für die Betreiber-Statistik): letzter Zeitpunkt, Beginn, Bereich – beim Verlassen gelöscht
  if (act === "hier") {
    const k = "x/hier/" + nm; if (nm === "test.muschel") return json({ ok: true }); if (d.weg) { await Promise.all([store.set("x/zul/" + heute + "/" + nm, String(Date.now())), store.delete(k)]); return json({ ok: true }); }// 26.12.: x/zul = zuletzt da (Statistik „Zuletzt aktiv“), nach 2 Tagen gelöscht
    let a = null; try { a = JSON.parse((await store.get(k)) || "null"); } catch (e) {}
    const n = Date.now(); await store.set(k, JSON.stringify({ t: n, s: a && n - a.t < 3e5 ? a.s : n, o: String(d.o || "").replace(/[^a-z_]/g, "").slice(0, 24) }));
    const erfNeu = []; try { if (timingJetzt() && await erfFuer(store, nm, "TIMING")) erfNeu.push("TIMING"); } catch (e) {}
    return json(erfNeu.length ? { ok: true, erfNeu } : { ok: true });
  }
  // 💼 23.12.: Bewohner mit Job – einmal am Tag merken, dass sie da waren (für ?jobruhe=1)
  if (JOBS[nm] && DA_HEUTE.get(nm) !== heute) { DA_HEUTE.set(nm, heute); await store.set("x/da/" + nm, String(Date.now())).catch(() => {}); }
  // 👯 23.12.: bestätigte Einladung nachtragen, wenn der Freund schon verknüpft ist – sobald einer von beiden das Spiel öffnet
  if (EINL_NAMEN.has(nm)) for (const [neu, von] of Object.entries(EINGELADEN_VON)) { if (neu !== nm && von !== nm) continue;
    try { if (neu !== von && BEWOHNER.has(neu) && BEWOHNER.has(von) && !(await store.get("x/eingeladen/" + neu)) && (await store.get("c/" + neu))) { await einladungGut(store, neu, von); await store.set("x/einlvon/" + neu, von); } } catch (e) {} }
  // 🧪 Testspieler bleibt für andere unsichtbar: nichts an andere schicken, keine fremden Duelle beantworten
  if (nm === "test.muschel" && ((d.an && String(d.an).toLowerCase().replace(/^@/, "") !== nm) || d.duell)) return json({ ok: false, grund: "test" });
  // 🌟 22.12.: Starter-Pfad für neu Verknüpfte – 5 Schritte, am Ende Namensschild „Erster Morgen“ (nicht kaufbar) + 10 Muschel-Taler
  const START_EXTRA = ["buddiesmum91"], startTaler = START_EXTRA.includes(nm) ? 0 : 10;// Ausnahmen: Pfad trotz früherer Verknüpfung, nur Namensschild, keine Taler
  const startPfad = async (B0) => {
    if (!(c.ts >= Date.parse("2026-12-22T00:00:00+01:00")) && !START_EXTRA.includes(nm)) return null;
    const B = B0 || await buch(store, nm); if (B.some(e => e.art === "starter")) return null;
    const [ps, cf] = await Promise.all([store.get("x/passda/" + nm), store.get("x/cpfrage/" + nm)]);
    // 26.12.: 4 Schritte – alle 3 Tagesaufgaben an einem Tag, eigenen Muschelpass ansehen, Cappy fragen, 2. Login-Tag
    return [B.some(e => e.art === "qbonus"), !!ps, !!cf || B.some(e => e.art === "giessen" && e.id.slice(0, 10) <= "2026-12-25"), new Set(B.filter(e => e.art === "login").map(e => e.id.slice(0, 10))).size > 1];
  };
  if (act === "pinSetzen") {
    // Muschel-PIN nachträglich festlegen (für alle, die vor der PIN beansprucht haben) oder ändern
    const pin = String(d.pin || ""); if (!/^\d{4}$/.test(pin)) return json({ ok: false, grund: "pin" });
    c.pin = await sha(nm + "|" + pin); await store.set("c/" + nm, JSON.stringify(c)); return json({ ok: true });
  }

  const setze = async (art, id, a) => {
    const pre = "b/" + nm + "/" + art + "/" + id + "/";
    if ((await store.list({ prefix: pre })).blobs.length) return false;
    await store.set(pre + a, String(Date.now()));
    try { const FP = { quest: 1, erf: 3 }[art]; if (FP) await forschDazu(store, nm, heute, FP, art); } catch (e) {}// 🔬 Forschungspunkte
    return true;
  };
  // vom Server vergebener Erfolg (nur einmal; +10 Muschel-Taler; auch in der Erfolgsliste für alle sichtbar)
  const erfGib = async (k) => {
    const es = getStore("erfolge"), pre = "e/" + nm + "/" + k + "/";
    if ((await es.list({ prefix: pre })).blobs.length) return false;
    await es.set(pre + Date.now(), "1"); await setze("erf", k, erfTaler(k)); return true;
  };
  // 🏷️ „Schnäppchenjäger“: alle Wochenangebote im Meerkauf einmal zum Angebotspreis gekauft (das einmalige Keksregal zählt auch, wenn man es schon besitzt)
  const schnapp = async (k) => { try {
    if (meerAngebot(heute) === k) await store.set("x/schnapp/" + nm + "/" + k, "1");
    const S = new Set((await liste(store, "x/schnapp/" + nm + "/")).map(q => q.split("/")[3]));
    if (!S.has("regal") && (await liste(store, "b/" + nm + "/regal/")).length) S.add("regal");
    if (!S.has("retter") && Number((await store.get("x/retter/" + nm)) || 0) > 0) { S.add("retter"); await store.set("x/schnapp/" + nm + "/retter", "1"); }// 24.12.: ein vorhandener Serien-Retter zählt mit (mehr als einen kann man nicht besitzen)
    if (Object.keys(MEER).every(q => S.has(q)) && (await erfGib("SCHNAEPP"))) return ["SCHNAEPP"]; } catch (e) {} return []; };
  // 🚀 27.12.: „Raketenstart“ – heute mindestens 5 Plätze in der Erfolge-Rangliste geklettert. Platz = 1 + alle mit MEHR Erfolgen (Gleichstand zählt nicht als Aufstieg);
  // wer heute früh noch gar nicht in der Rangliste stand, zählt erst ab dem nächsten Tag. Der eigene Stand wird frisch gezählt.
  const rakete = async () => { try {
    if ((await liste(store, "b/" + nm + "/erf/RAKETE/")).length) return false;
    const C = await werte(store), H = C.vorH || {}, a = H[nm] || 0; if (!a) return false;
    const [b, e] = await Promise.all([liste(store, "b/" + nm + "/"), liste(getStore({ name: "erfolge", consistency: "strong" }), "e/" + nm + "/")]), j = erfAnzahl(nm, b, e);
    const vor = Object.entries(H).filter(([n, v]) => n !== nm && v > a).length, nun = Object.entries(C.w).filter(([n, v]) => n !== nm && v[1] > j).length;
    return vor - nun >= RAKETE_ZIEL && await erfGib("RAKETE"); } catch (x) { return false; } };
  if (act === "rakete") return json({ ok: true, erfNeu: (await rakete()) ? ["RAKETE"] : [] });
  const berlinStunde = () => Number(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", hourCycle: "h23" }).format(new Date()));
  const J = job(nm);
  // 🐦🐀🌦️ 19.12.: Early Bird (5–6 Uhr erkunden), Labor-Ratte (7 Tage in Folge Forschungspunkte), Wetter-Nerd (Sonne, Regen, Sturm, Gewitter erlebt) – Prüfung beim Erkunden, höchstens alle 5 Minuten je Person
  const erkundErf = async () => {
    const neu = [], jetzt = Date.now(); if ((ERKC.get(nm) || 0) > jetzt - 3e5) return neu; ERKC.set(nm, jetzt);
    try { if (berlinStunde() === 5 && (await erfGib("FRUEHVOGEL"))) neu.push("FRUEHVOGEL"); } catch (e) {}
    try { const ds = new Set((await liste(store, "x/fday/" + nm + "/")).map(k => k.split("/").pop())); let t = ds.has(heute) ? heute : gestern(heute), n = 0; while (ds.has(t) && n < 7) { n++; t = gestern(t); } if (n >= 7 && (await erfGib("LABORRATTE"))) neu.push("LABORRATTE"); } catch (e) {}
    try { const w = await wetterJetzt(), c = w.code, h = berlinStunde(), arten = []; if (c >= 95) arten.push("gewitter"); if (c >= 95 || w.wind >= 35) arten.push("sturm"); if ((c >= 51 && c <= 67) || (c >= 80 && c <= 82) || c >= 95) arten.push("regen"); if (c <= 2 && h >= 8 && h < 18) arten.push("sonne");
      const pre = "x/wetter/" + nm + "/"; for (const x of arten) if ((await store.get(pre + x)) === null) await store.set(pre + x, String(jetzt));
      if (arten.length) { const hab = await liste(store, pre); if (["sonne", "regen", "sturm", "gewitter"].every(x => hab.some(k => k.endsWith("/" + x))) && (await erfGib("WETTERNERD"))) neu.push("WETTERNERD"); } } catch (e) {}
    return neu;
  };

  // heutiger Login-Bonus: Serien-Tag aus dem gestrigen Eintrag (sonst Tag 1)
  const serie = async (B) => {
    const L = B.filter(e => e.art === "login");
    const h = L.find(e => e.id.startsWith(heute)), g = L.find(e => e.id.startsWith(gestern(heute)));
    const g2 = L.find(e => e.id.startsWith(gestern(gestern(heute))));
    const gTag = g ? Number(g.id.split("_")[1]) || 1 : 0, g2Tag = g2 ? Number(g2.id.split("_")[1]) || 1 : 0;
    // 🛟 23.12.: Serien-Retter (Meerkauf) – genau ein verpasster Tag wird überbrückt; verbraucht wird er erst beim Abholen (act "login")
    const gerettet = new Set((await liste(store, "x/gerettet/" + nm + "/")).map(k => k.split("/")[3]));
    const retter = !h && !g && !!g2 && Number((await store.get("x/retter/" + nm)) || 0) > 0;
    if (retter) gerettet.add(gestern(heute));
    // verpasster Tag: nur eine Stufe zurück (statt Tag 1)
    const t = h ? Number(h.id.split("_")[1]) || 1 : (gTag ? gTag % SERIE.length + 1 : retter ? g2Tag % SERIE.length + 1 : (g2Tag || 1));
    // Runden-Bonus (Feld „treue“, 27.12.): +1 Taler pro Tag je volle 14 Tage ohne Unterbrechung (bis gestern), höchstens +10
    const tage = new Set(L.map(e => e.id.slice(0, 10)));
    let lauf = 0, d0 = gestern(heute); while ((tage.has(d0) || gerettet.has(d0)) && lauf < 400) { if (tage.has(d0)) lauf++; d0 = gestern(d0); }
    const treue = Math.min(10, Math.floor(lauf / SERIE.length));
    const zuletzt = [heute, gestern(heute), gestern(gestern(heute))];
    const zurueck = !h && !g && !g2 && L.length && !B.some(e => e.art === "zurueck" && zuletzt.some(t => e.id.startsWith(t))) ? 10 : 0;// 🤗 22.12.: mindestens 2 ganze Tage weg → +10 Willkommen-zurück
    // 🎁 Treue-Geschenke: zählt die längste Serie, die jemand je hatte (heute mitgezählt); einmal bekommen, für immer behalten
    let n = 0, beste = 0, vd = ""; for (const x of [...new Set([...tage, heute])].sort()) { const v1 = gestern(x); n = vd && (v1 === vd || (gerettet.has(v1) && gestern(v1) === vd)) ? n + 1 : 1; vd = x; if (n > beste) beste = n; }
    const hab = new Set(besitz(B)), fehlt = TREUEG.filter(([, id]) => !hab.has(id)), gesch = fehlt.filter(([z]) => z <= beste).map(x => x[1]), nx = fehlt.find(([z]) => z > beste);
    const naechst = h && gesch.length ? [lauf + 2, gesch[0]] : nx || null;// heute schon abgeholt und noch etwas offen → morgen
    return { gesch, naechst, tag: t, abgeholt: !!h, betrag: SERIE[t - 1], lauf: lauf + 1, treue, job: J, zurueck, retter, gerettet, tage };
  };

  if (act === "teilen") {// 👯 24.12.: eigener Einladungslink geteilt/kopiert – nur Anzahl + Zeitpunkt für die Statistik, höchstens 1× pro Minute
    if (nm === TST) return json({ ok: true });
    let v = {}; try { v = JSON.parse((await store.get("x/teil/" + nm)) || "{}"); } catch (e) {}
    if (Date.now() - (v.ts || 0) < 60000) return json({ ok: true });
    await store.set("x/teil/" + nm, JSON.stringify({ n: (v.n || 0) + 1, ts: Date.now() }));
    return json({ ok: true });
  }
  if (act === "starterLohn") {
    const p = await startPfad();
    if (!p || !p.every(Boolean)) return json({ ok: false });
    const ok = await setze("starter", "fertig", startTaler);
    if (!ok) return json({ ok });
    await setze("kauf", heute + "-schild_sunrise", 0);// 🌅 ins Inventar
    let hat = !!JSON.parse((await store.get("a/" + nm)) || "{}").schild;
    try { hat = hat || !!JSON.parse((await store.get("x/nschild")) || "{}")[nm]; } catch (e) {}
    let aus = null; if (!hat) { aus = JSON.parse((await store.get("a/" + nm)) || "{}"); aus.schild = "schild_sunrise"; await store.set("a/" + nm, JSON.stringify(aus)); const alle = await ausruestungAlle(store); alle[nm] = aus; await store.set("x/ausruestung", JSON.stringify(alle)); }// 25.12.: noch kein Schild → gleich hier anlegen
    return json({ ok, frage: hat, taler: startTaler, ...(aus ? { aus } : {}) });// hat schon ein Schild → der Browser fragt: tragen oder ins Inventar
  }
  if (act === "zurueck") {// 🤗 eigener Willkommen-zurück-Bonus, getrennt vom Login-Bonus
    const s = await serie(await buch(store, nm)), ok = !!s.zurueck && (await setze("zurueck", heute, s.zurueck));
    return json({ ok, summe: ok ? s.zurueck : 0 });
  }
  if (act === "login") {
    const B = await buch(store, nm), s = await serie(B);
    if (s.abgeholt) return json({ ok: false, schon: true });
    const sum = s.betrag + s.treue + (J ? J.z : 0);
    const ok = await setze("login", heute + "_" + s.tag, sum);
    if (ok && s.retter) { await store.set("x/gerettet/" + nm + "/" + gestern(heute), "1"); await store.delete("x/retter/" + nm); }
    // Geheime Erfolge beim Login: 7/30/100 Tage am Stück, Heiligabend, Silvester (je +10 Muschel-Taler, nur einmal)
    const neu = [];
    if (ok) {
      const tage = new Set((await buch(store, nm)).filter(e => e.art === "login").map(e => e.id.slice(0, 10)));
      let lauf = 0, d0 = heute;
      while ((tage.has(d0) || s.gerettet.has(d0)) && lauf < 400) { if (tage.has(d0)) lauf++; d0 = gestern(d0); }// geretteter Tag unterbricht nicht, zählt aber nicht mit
      const md = heute.slice(5), K = [];
      if (s.retter) K.push("GERETTET");// 🛟 23.12.: Serien-Retter hat gerade die Serie bewahrt
      if (B.some(e => e.art === "stern")) K.push("WUNSCH");// schon vor dem Erfolg eine Sternschnuppe gefangen
      for (const [z, k] of ZOO) if (tiereN(B) >= z) K.push(k);// schon vorher genug Haustiere adoptiert
      for (const z of SERTAGE) if (lauf >= z) K.push("TAG" + z);
      if (md === "12-24") K.push("HEILIG");
      if (md === "12-31") K.push("SILVESTER");
      const es = getStore("erfolge");
      for (const k of K) {
        const pre = "e/" + nm + "/" + k + "/";
        if ((await es.list({ prefix: pre })).blobs.length) continue;
        await es.set(pre + Date.now(), "1");
        await setze("erf", k, erfTaler(k));
        neu.push(k);
      }
    }
    const trg = { gesch: [], auto: [] };// 🎁 Treue-Geschenke; ist der Platz noch leer, gleich anlegen
    if (ok && s.gesch.length) try {
      const a = JSON.parse((await store.get("a/" + nm)) || "{}");
      for (const id of s.gesch) if (await setze("kauf", heute + "-" + id, 0)) { trg.gesch.push(id); const sl = SHOP.items[id][1]; if (!a[sl] && !(sl === "komplett" && (a.shirt || a.hose || a.schuhe))) { a[sl] = id; trg.auto.push(id); } }
      if (trg.auto.length) { await store.set("a/" + nm, JSON.stringify(a)); const alle = await ausruestungAlle(store); alle[nm] = a; await store.set("x/ausruestung", JSON.stringify(alle)); trg.aus = a; }
    } catch (e) {}
    if (ok) try {// 22.12.: Weckruf (Schenker weckt Abwesenden) + Pate (begrüßter Neuling schafft 7 Tage am Stück)
      for (const k of await liste(store, "x/weck/" + nm + "/")) { await erfMeld(store, k.split("/")[3], "WECKRUF"); await store.delete(k); }
      if (neu.includes("TAG7")) for (const k of await liste(store, "x/gruss/" + nm + "/")) {
        const g = k.split("/")[3]; await store.set("x/pate/" + g + "/" + nm, "1");
        const n = (await liste(store, "x/pate/" + g + "/")).length;
        for (const [z, id] of [[1, "PATE1"], [3, "PATE2"], [5, "PATE3"]]) if (n >= z) await erfMeld(store, g, id);
      }
    } catch (e) {}
    if (await nachbarErf(store, nm)) neu.push("NACHBAR");
    if (await liveErf(store, nm)) neu.push("LIVE");
    return json({ ok, tag: s.tag, betrag: s.betrag, treue: s.treue, job: J, summe: sum, neu, ...trg });
  }
  if (act === "quests") {
    // 29.12. (Alex): Keine Aufgabe (beide Runden) kommt innerhalb von 3 Tagen noch einmal. Der Browser schickt je Platz eine gemischte Kandidatenliste (kand), der Server nimmt die erste freie.
    // Deshalb werden unerledigte Aufgaben auch nicht mehr auf den nächsten Tag übernommen.
    const qKey = x => String(x).replace(/^(idee|jobtafel|neu):.*/, "$1").replace(/^schenkneu:.*/, "schenken")/* 29.12. (Alex): nie zwei Aufgaben „Taler schenken“ an einem Tag */.replace(/^ideen$/, "idee").replace(/^angeln_.*/, "angeln");// Tafeln/Neue zählen als dieselbe Aufgabe, auch wenn der Ort wechselt
    const VT = [gestern(heute)]; VT.push(gestern(VT[0])); VT.push(gestern(VT[1]));
    const zuletzt = await Promise.all(VT.map(async t => new Set((await Promise.all(["q/", "q2/"].map(k => store.get(k + nm + "/" + t)))).flatMap(x => JSON.parse(x || "[]") || []).map(qKey))));
    const listen = L => (Array.isArray(L) ? L : []).slice(0, 3).map(l => (Array.isArray(l) ? l : []).slice(0, 60).map(x => String(x).slice(0, 80)));
    // erste Aufgabe, die heute noch nicht vergeben ist und in den letzten 3 (notfalls 2, 1, 0) Tagen nicht dran war
    const waehl = (l, alle, weg) => { const W = new Set(weg.map(qKey)); for (let n = 3; n >= 0; n--) for (const L of [l, alle]) { const x = L.find(x => !W.has(qKey(x)) && !zuletzt.slice(0, n).some(z => z.has(qKey(x)))); if (x) return x; } };
    const kurz = x => zuletzt.some(z => z.has(qKey(x)));
    // 29.12.: Aufgaben, die gerade gar nicht gehen (heute schon gemacht, kein Gebäck, zu wenig Taler, Event vorbei), werden nicht vergeben
    let zuCache = null; const gehtNicht = () => zuCache = zuCache || (async () => {
      const Z = new Set(BAUT ? ["schenken", "schenkneu", "spende", "klopf", "herz", "gebaeck", "laterne", "treffen", "nachbar"] : []), [BU, vor, fl, kl, lat] = await Promise.all([buch(store, nm), jget(store, "x/vorrat/" + nm, []), liste(store, "x/flasche/" + nm + "/" + heute + "/"), liste(store, "x/klopft/" + nm + "/" + heute + "/"), store.get("x/lat/" + heute + "/" + nm)]);
      if (BU.some(e => e.art === "schenken" && e.id.startsWith(heute)) || BU.reduce((s, e) => s + e.a, 0) < 5) Z.add("schenken");
      if (BU.reduce((s, e) => s + e.a, 0) < 5) Z.add("spende");
      if (!vor.length) Z.add("gebaeck"); if (fl.length >= 3) Z.add("flasche"); if (kl.length >= 15) Z.add("klopf"); if (lat || heute >= "2027-01-02") Z.add("laterne");
      return Z; })();
    let q = JSON.parse((await store.get("q/" + nm + "/" + heute)) || "null");
    if (!q) {
      const erst = !(await liste(store, "q/" + nm + "/")).length, hk = "x/hofq/" + nm, hl = await store.get(hk);
      if (erst && Array.isArray(d.start) && d.start.length >= 2) {
        // 20.12.: Am allerersten Tag nach dem Verknüpfen: Angeln, Minispiel im Golden Pearl (1.12.: immer dabei), zufälliger Ort
        q = d.start.slice(0, 3).map(x => String(x).slice(0, 80)); if (!q.includes("gpspiel")) q[1] = "gpspiel";
      } else {
        const zu = await gehtNicht(), hofZu = hl && Date.parse(heute) - Date.parse(hl) < 7 * 864e5;// 🏆 „Wall of Fame ansehen“: höchstens 1× in 7 Tagen
        const K = listen(Array.isArray(d.kand) ? d.kand : (Array.isArray(d.vorschlag) ? d.vorschlag : []).map(x => [x])).map(l => l.filter(x => !(x === "hof" && hofZu) && !zu.has(qKey(x)) && !zu.has(x)));
        q = []; for (const l of K) { const x = waehl(l, K.flat(), q); if (x) q.push(x); }
      }
      if (q.includes("hof")) await store.set(hk, heute);
      if (q.length) await store.set("q/" + nm + "/" + heute, JSON.stringify(q));
    }
    // 22.12.: Aufgaben für unbesetzte Ämter (Bürgermeister/in, Palast-Leitung) durch andere ersetzen, solange sie noch offen sind
    const leer = ["bm", "beet", "palast"].filter(k => Array.isArray(d.leer) && d.leer.includes(k));
    if (q.some(x => leer.includes(x))) {
      const fertig = (await buch(store, nm)).filter(e => e.art === "quest" && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop()));
      const neu = (Array.isArray(d.vorschlag) ? d.vorschlag : []).map(x => String(x).slice(0, 80)).concat(listen(d.kand).flat(), "pass", "anleger", "shop_meer").filter(x => !leer.includes(x) && !q.some(y => qKey(y) === qKey(x))).sort((a, b) => kurz(a) - kurz(b));
      q = q.map((x, k) => leer.includes(x) && !fertig.includes(k) && neu.length ? neu.shift() : x);
      await store.set("q/" + nm + "/" + heute, JSON.stringify(q));
    }
    // 27.12. (Alex): „Laden ansehen“ – ab 28.12. bekommt jede/r einmal sicher eine solche Aufgabe (nicht am allerersten Spieltag), danach zufällig; nie dieselbe an zwei Tagen hintereinander
    if (heute >= "2026-12-28" && q.length && Array.isArray(d.shop)) {
      const SH = ["shop_fr", "shop_mo", "shop_th", "shop_meer", "shop_tune"], L = d.shop.filter(x => SH.includes(x)), vor = q.join();
      const g = SH.filter(kurz), fertig = (await buch(store, nm)).filter(e => e.art === "quest" && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop()));
      const frei = () => L.find(x => !g.includes(x) && !q.includes(x));
      q.forEach((x, k) => { if (SH.includes(x) && g.includes(x) && !fertig.includes(k)) q[k] = frei() || "pass"; });
      if (!(await store.get("x/shopq/" + nm)) && (await liste(store, "q/" + nm + "/")).some(k => !String(k.key || k).endsWith(heute))) {
        const i = q.findIndex((x, k) => !fertig.includes(k));
        if (!q.some(x => SH.includes(x)) && i >= 0 && frei()) q[i] = frei();
        if (q.some(x => SH.includes(x))) await store.set("x/shopq/" + nm, heute);
      }
      if (q.join() !== vor) await store.set("q/" + nm + "/" + heute, JSON.stringify(q));
    }
    // 22.12.: alle bekommen die Aufgabe im neuen Gym (ersetzt die erste noch offene)
    if (heute === "2026-12-22" && q.length && !q.includes("gym") && (await liste(store, "q/" + nm + "/")).some(k => !String(k.key || k).endsWith(heute))) {// nicht am ersten Spieltag
      const fertig = (await buch(store, nm)).filter(e => e.art === "quest" && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop()));
      const i = q.findIndex((x, k) => !fertig.includes(k));
      if (i >= 0) { q[i] = "gym"; await store.set("q/" + nm + "/" + heute, JSON.stringify(q)); }
    }
    // 🔎 28.12. (Alex): Wer bis dahin verknüpft war, bekommt beim nächsten Besuch ab 29.12. genau einmal „Steckbriefe am Vermissten-Brett ansehen“
    if (heute >= "2026-12-29" && d.vmb && q.length && Number(c.ts) < tagBeginn("2026-12-29") && !(await store.get("x/vmq/" + nm))) {
      let da = q.includes("vermisst") || kurz("vermisst");
      if (!da) {
        const fertig = (await buch(store, nm)).filter(e => e.art === "quest" && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop())), offen = q.map((x, k) => k).filter(k => !fertig.includes(k));
        const i = offen.find(k => !q[k].startsWith("shop_")) ?? offen[0];
        if (i != null) { q[i] = "vermisst"; da = true; await store.set("q/" + nm + "/" + heute, JSON.stringify(q)); }
      }
      if (da) await store.set("x/vmq/" + nm, heute);
    }
    // 29.12. (Alex): zweite Aufgaben-Runde ab 12 Uhr (je 2 Taler, alle drei +2). Runde 1 bleibt bis Mitternacht offen; am allerersten Spieltag gibt es nur Runde 1.
    // Eigene Buchungsarten quest2/qbonus2: zählen NICHT für Aufgaben-Erfolge und Forschungspunkte
    let r2 = []; const r2ab = q.length > 0 && (await liste(store, "q/" + nm + "/")).some(k => !String(k.key || k).endsWith(heute));
    if (r2ab && berlinStunde() >= 12) {
      const K = listen(d.vorschlag2).map(L => L.filter(x => !leer.includes(x)));
      const da = JSON.parse((await store.get("q2/" + nm + "/" + heute)) || "null");
      if (da) {
        r2 = da; const vor = r2.join();
        if (r2.some(x => leer.includes(x))) { const f2 = (await buch(store, nm)).filter(e => e.art === "quest2" && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop()) - q.length); r2 = r2.map((x, k) => leer.includes(x) && !f2.includes(k) ? waehl(K.flat(), [], [...q, ...r2]) || x : x); }
        if (r2.join() !== vor) await store.set("q2/" + nm + "/" + heute, JSON.stringify(r2));
      } else {
        const zu = await gehtNicht(); K.forEach((L, k) => K[k] = L.filter(x => !zu.has(qKey(x)) && !zu.has(x)));
        for (const L of K) { const x = waehl(L, K.flat(), [...q, ...r2]); if (x) r2.push(x); }
        if (r2.length === 3) await store.set("q2/" + nm + "/" + heute, JSON.stringify(r2)); else r2 = [];
      }
    }
    // heute schon getan, aber (z. B. Verbindung weg) noch nicht abgehakt → der Browser holt es nach
    const tat = []; if ([...q, ...r2].some(x => qKey(x) === "schenken" || x === "laterne")) { const Z = await gehtNicht(); if (Z.has("schenken") && (await buch(store, nm)).some(e => e.art === "schenken" && e.id.startsWith(heute))) { tat.push("schenken"); const sn = [...q, ...r2].find(x => x.startsWith("schenkneu:")); if (sn && await store.get("x/schenkneu/" + nm + "/" + heute)) tat.push(sn); } if (await store.get("x/lat/" + heute + "/" + nm)) tat.push("laterne"); }
    return json({ ok: true, quests: q, r2, r2ab, tat });
  }
  if (act === "quest") {
    const i = Number(d.i);
    const q = JSON.parse((await store.get("q/" + nm + "/" + heute)) || "[]");
    if (q.length && i >= q.length) {// zweite Runde
      const r2 = JSON.parse((await store.get("q2/" + nm + "/" + heute)) || "[]");
      if (!(Number.isInteger(i) && i < q.length + r2.length)) return json({ fehler: "Aufgabe" }, 400);
      const ok = await setze("quest2", heute + "-" + i, 2), B = await buch(store, nm);
      const bonus = B.filter(e => e.art === "quest2" && e.id.startsWith(heute)).length >= r2.length ? await setze("qbonus2", heute, 2) : false;
      return json({ ok, bonus, neu: [], w: 2 });
    }
    if (!(i >= 0 && i < q.length)) return json({ fehler: "Aufgabe" }, 400);
    const ok = await setze("quest", heute + "-" + i, 5);
    if (ok && q[i] === "hof") try { await store.set("x/hofq/" + nm, heute); } catch (e) {}// Woche zählt ab dem Ansehen
    if (ok) try { await starthilfe(store, nm); } catch (e) {}// 20.12.: Starthilfe für den Einladenden
    let bonus = false;
    const B = await buch(store, nm);
    if (B.filter(e => e.art === "quest" && e.id.startsWith(heute)).length >= q.length && q.length === 3) bonus = await setze("qbonus", heute, 5);
    // Erfolge für erledigte Aufgaben insgesamt: 10, 100, 500 (je +10 Muschel-Taler, nur einmal)
    const neu = [], anz = B.filter(e => e.art === "quest").length, es = getStore("erfolge");
    for (const [n, k] of [[10, "AUFG10"], [100, "AUFG100"], [500, "AUFG500"]]) {
      if (anz < n) continue;
      const pre = "e/" + nm + "/" + k + "/";
      if ((await es.list({ prefix: pre })).blobs.length) continue;
      await es.set(pre + Date.now(), "1"); await setze("erf", k, erfTaler(k)); neu.push(k);
    }
    // 1.12.: Erfolg „Tagwerk“ – das erste Mal alle Tages-Aufgaben erledigt
    if (bonus && await erfGib("TAGWERK")) neu.push("TAGWERK");
    return json({ ok, bonus, neu, anz });
  }
  if (act === "shell") {
    // 20.11.: 10 schwebende Muschel-Taler pro Stunde und Insel (je 1 🐚), pro Spieler höchstens 10 pro Stunde über alle Inseln.
    // Kennung „Stunde-Insel-Nr.“, gilt nur in der aktuellen (oder gerade vergangenen) Stunde
    const m = /^(\d{1,2})-(\d)-(\d)$/.exec(String(d.i || "")), h = berlinStunde();
    if (!m || !(Number(m[1]) === h || Number(m[1]) === h - 1)) return json({ fehler: "Muschel" }, 400);
    const hh = String(m[1]).padStart(2, "0");
    if ((await liste(store, "b/" + nm + "/shell/" + heute + "-" + hh + "-")).length >= 10) return json({ ok: false, grund: "limit" });
    // 24.11.: zusätzlich höchstens 20 schwebende Muschel-Taler pro Tag (ca. 2 Stunden Spielzeit)
    if ((await liste(store, "b/" + nm + "/shell/" + heute + "-")).length >= 20) return json({ ok: false, grund: "tag" });
    // 27.12.: höchstens alle 100 s ein schwebender Taler (im Spiel liegen mindestens 2 Minuten dazwischen)
    if (Date.now() - Number((await store.get("x/shellzeit/" + nm)) || 0) < 1e5) return json({ ok: false, grund: "pause" });
    const ok = await setze("shell", heute + "-" + hh + "-" + m[2] + "-" + m[3], 1); if (ok) await store.set("x/shellzeit/" + nm, String(Date.now()));
    // 🪙 27.12.: „Kleingeldjäger“ – 25 schwebende Taler insgesamt
    try { if (ok && !(await liste(store, "b/" + nm + "/erf/KLEINGELD/")).length && (await liste(store, "b/" + nm + "/shell/")).length >= KLEING_ZIEL && (await erfGib("KLEINGELD"))) return json({ ok, erfNeu: ["KLEINGELD"], stand: (await buch(store, nm)).reduce((s, e) => s + e.a, 0) }); } catch (e) {}
    return json({ ok });
  }
  // 🎒 26.12.: Was ein Gast vor dem Verknüpfen gesammelt hat. Taler laufen als normale schwebende Muscheln (gleiche Kennung, 10 pro Stunde, 20 am Tag), darum lässt sich nichts doppelt buchen
  if (act === "gast") {
    const neuK = Date.now() - Number(c.ts || 0) < 864e5, tage = new Set(); for (let i = 0; i <= (neuK ? 7 : 1); i++) tage.add(berlinTag(Date.now() - i * 864e5));
    const h = berlinStunde(), Z = {}; let taler = 0, n = 0;
    for (const x of Array.isArray(d.sh) ? d.sh.slice(0, 40) : []) {
      const tg = String((x || [])[0]), m = /^(\d{1,2})-(\d)-(\d)$/.exec(String((x || [])[1] || "")); if (!m || !tage.has(tg) || Number(m[1]) > 23 || (tg === heute && Number(m[1]) > h) || n >= 20) continue;
      if (!Z[tg]) Z[tg] = (await liste(store, "b/" + nm + "/shell/" + tg + "-")).map(k => k.split("/")[3]);
      const hh = String(m[1]).padStart(2, "0"), id = tg + "-" + hh + "-" + m[2] + "-" + m[3]; if (Z[tg].length >= 20 || Z[tg].includes(id) || Z[tg].filter(k => k.startsWith(tg + "-" + hh + "-")).length >= 10) continue;
      if (await setze("shell", id, 1)) { taler++; n++; Z[tg].push(id); }
    }
    const E = [...new Set(Array.isArray(d.e) ? d.e.map(String) : [])].filter(k => GAST_ERF.has(k)).slice(0, 16); let erf = 0; for (const k of E) if (!(k === "LEBKUCHEN" && !DEZEMBER()) && await setze("erf", k, erfTaler(k))) erf++;
    const B = await buch(store, nm); return json({ ok: true, taler, erf, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  if (act === "erf") {
    const k = String(d.key || "").toUpperCase();
    // nur Erfolge, die im Browser vergeben werden (alle anderen bucht der Server selbst) – sonst ließen sich mit erfundenen Namen Muschel-Taler erzeugen
    if (!ERF_CLIENT.has(k)) return json({ fehler: "Erfolg" }, 400);
    if (k === "NACHT" && berlinStunde() !== 3) return json({ ok: false, grund: "zeit" });// Nachteule nur zwischen 3 und 4 Uhr
    if (k === "FRUEH" && (berlinStunde() < 6 || berlinStunde() > 9)) return json({ ok: false, grund: "zeit" });// Frühaufsteher: nur rund um den Sonnenaufgang
    if (k === "TIEFSEE" && berlinStunde() >= 8 && berlinStunde() < 16) return json({ ok: false, grund: "zeit" });// Deep Talk: nur abends/nachts
    if (k === "PLEITE") { const B = await buch(store, nm); if (B.reduce((x, e) => x + e.a, 0) !== 0 || !B.some(e => e.a < 0)) return json({ ok: false, grund: "stand" }); }// Pleitegeier: genau 0 und schon etwas ausgegeben
    if (k === "SCHNAPS") { const st = (await buch(store, nm)).reduce((x, e) => x + e.a, 0); if (!(st >= 111 && st <= 999 && st % 111 === 0)) return json({ ok: false, grund: "stand" }); }// Zahlen-Zauber: Kontostand muss gerade stimmen
    if (k === "CARDIO" && !(Number((await store.get("x/shake/" + nm)) || 0) - 864e5 > Date.now() - 300000)) return json({ ok: false, grund: "zeit" });// Cardio? Nein danke: nur kurz nach einem echten Shake
    if (k === "LEBKUCHEN" && !DEZEMBER()) return json({ ok: false, grund: "zeit" });// Lebkuchen-Finder: nur im Dezember (Winter-Herz)
    if ((k === "REGENGANG" || k === "COZY") && !(process.env.RB_TEST === "1" && d.test) && !bedingungOk("regen", await wetterJetzt(), 0)) return json({ ok: false, grund: "wetter" });// Pfützen-Pirat: nur bei echtem Regen
    return json({ ok: await setze("erf", k, erfTaler(k)) });
  }
  // Tresor des Schöpfers (Schlossinsel): einmalige Verlosung je Name – 1 bis 12 Muschel-Taler (10–12 mit halber Wahrscheinlichkeit)
  // Geheimcode aus einem TikTok-Video: gilt nur an den angegebenen Tagen, je Name einmal; höchstens 10 Versuche pro Tag
  if (act === "code") {
    const k = String(d.code || "").toUpperCase().replace(/[^A-Z0-9ÄÖÜ]/g, "").slice(0, 30);
    const vk = "x/codeversuch/" + nm + "/" + heute, vers = Number(await store.get(vk)) || 0;
    if (vers >= 10) return json({ ok: false, grund: "versuche" });
    const c = CODES.find(c => c.code === k && heute >= c.von && heute <= c.bis);
    if (!c) {
      await store.set(vk, String(vers + 1));
      const c2 = CODES.find(c => c.code === k);// 15.12.: abgelaufen / noch nicht gültig / unbekannt unterscheiden
      return json({ ok: false, grund: c2 ? (heute > c2.bis ? "abgelaufen" : "frueh") : "falsch" });
    }
    const betrag = Number(c.muscheln) || 10;// 21.12.: Betrag je Code aus daten/codes.json (Standard 10; zählt nie für die Rangliste)
    const ok = await setze("code", k, betrag);
    const an = ok && c.schild ? await schildGeben(store, nm, c) : false;// rot-grünes Weihnachts-Namensschild ins Inventar; trägt man schon eins, fragt der Browser
    return json({ ok, grund: ok ? null : "schon", betrag, keks: ok && c.keks ? 1 : undefined, schild: ok && c.schild ? c.schild : undefined, frage: ok && c.schild ? !an : undefined });
  }
  // 🥠 28.12. (Alex): Glückskeks aus dem Code – liegt im Inventar, geht genau einmal auf; der Spruch bleibt danach lesbar
  // 🏮 Wunsch-Laternen: Stand der gemeinsamen Wünsche und Lohn für alle, die mitgemacht haben (jede Stufe genau einmal)
  const latStand = async () => {
    if (START > LAT_WEG) { if (!(await store.get("x/latweg"))) { for (const k of await liste(store, "x/lat/")) await store.delete(k); await store.set("x/latweg", "1"); } return undefined; }
    const L = await liste(store, "x/lat/"), n = ohneTest(L).length, ich = L.filter(k => k.split("/")[3] === nm), neu = [];
    if (ich.length) for (const [z, taler, item] of LAT_STUFEN) if (n >= z && await setze("laterne", "s" + z, taler)) { if (item) await store.set("b/" + nm + "/kauf/" + tag() + "-" + item + "/0", String(Date.now())); neu.push(z); }
    return { n, h: ich.some(k => k.split("/")[2] === heute) ? 1 : 0, m: ich.length, an: START < LAT_BIS ? 1 : 0, neu: neu.length ? neu : undefined };
  };
  // 🏁 Event vorbei: allen, die mitgemacht haben, einmal danken; der Lohn wird von selbst gutgeschrieben (falls noch nicht abgeholt)
  const wzDank = async () => {
    if (nm === TST) return;
    for (const z of WOCHENZIELE || []) if (z.schluss) {
      const t = await wzVerl(store, z, wzZeit(z)); if (t.status !== "vorbei" || !t.nachher) continue;
      const [m, da] = await Promise.all([store.get("x/wz/" + t.pid + "/" + z.id + "/" + nm), store.get("x/wzdank/" + nm)]); if (!(Number(m) > 0) || da) continue;
      const g = (await wzStand(store)).d[z.id] || {}; if (!(g.gesamt >= z.ziel)) continue;
      const b = Number(z.belohnung) || 10; await setze("wochenziel", t.pid + "-" + z.id, b); return { m: Number(m), n: g.gesamt, h: g.helfer, b };
    }
  };
  if (act === "wzDankOk") { await store.set("x/wzdank/" + nm, "1"); return json({ ok: true }); }
  // 🏗️ Bau-Wahn: Spielzeit zählt nur in Schritten von höchstens 60 Sek. (mehrere Tabs zählen nicht doppelt), gesammelt über alle Besuche
  if (act === "bauwahn") {
    const jetzt = Date.now(), an = jetzt >= BW_VON && jetzt < BW_BIS, kasse = getStore({ name: "inselkasse", consistency: "strong" });
    if (jetzt < BW_VON || jetzt > BW_BIS + 14 * 864e5) return json({ ok: true, an: false, von: BW_VON, bis: BW_BIS });
    let Z = null; try { Z = JSON.parse((await store.get("x/bwz/" + nm)) || "null"); } catch (e) {}
    Z = Z || { t: 0, sek: 0, tag: "", h: 0 };
    if (Z.tag !== heute) { Z.tag = heute; Z.h = 0; }
    let plus = 0;
    if (an && d.tick) {
      const dt = (jetzt - Z.t) / 1000;
      if (dt >= 45) { if (dt <= 100) Z.sek += Math.min(60, dt); Z.t = jetzt; }
      if (Z.sek >= 300 && Z.h < 100) {
        Z.sek -= 300; Z.h += 10; plus = 10;
        const ziel = /^[0-9]_-?[0-9]{1,2}_-?[0-9]{1,2}$/.test(String(d.ziel || "")) ? "-Z" + d.ziel : "";
        if (nm !== TST) await kasse.set("s/" + nm + "/" + jetzt + "-bw" + ziel + "/10", "1");
      }
      if (Z.h >= 100) Z.sek = 0;
      await store.set("x/bwz/" + nm, JSON.stringify(Z));
    }
    const je = {}; let alle = 0;
    for (const k of await liste(kasse, "s/")) { const p = k.split("/"); if (!String(p[2]).includes("-bw")) continue; const a = Number(p[3]) || 0; alle += a; je[p[1]] = (je[p[1]] || 0) + a; }
    const ich = je[nm] || 0, neu = [];
    for (const [z, item, wert] of [...BW_ICH.map(x => [...x, ich]), ...BW_ALLE.map(x => [...x, ich ? alle : 0])]) {
      if (wert < z || (await store.get("x/bwl/" + nm + "/" + item)) !== null) continue;
      await store.set("x/bwl/" + nm + "/" + item, "1");
      if (item === "erfolg") await erfGib("BAUHELFER");
      else if (item !== "richtfest") await store.set("b/" + nm + "/kauf/" + tag() + "-" + item + "/0", String(jetzt));
      neu.push(item);
    }
    // 🎏 Richtfest: wer 19–20 Uhr beim Feuerwerk im Spiel ist, bekommt einmal Sticker + 5 Taler
    if (an && alle >= 4000 && new Date(jetzt).toLocaleString("de-DE", { timeZone: "Europe/Berlin", hour: "2-digit" }).startsWith("19") && (await setze("richtfest", "2027", 5))) {
      await store.set("x/sticker/" + nm + "/richtfest", String(jetzt)); neu.push("dabei");
    }
    const top = Object.entries(je).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([n, p]) => ({ n: "@" + n, p }));
    return json({ ok: true, an, von: BW_VON, bis: BW_BIS, alle, ich, heute: Z.h, sek: Math.floor(Z.sek), plus, neu, top, helfer: Object.keys(je).length });
  }
  if (act === "laterne") {
    if (START >= LAT_BIS) return json({ ok: false, grund: "vorbei" });
    const p = wunschPruefen(d.wunsch); if (p.grund) return json({ ok: false, grund: p.grund });
    const k = "x/lat/" + heute + "/" + nm; if (await store.get(k)) return json({ ok: false, grund: "schon", lat: await latStand() });
    await store.set(k, JSON.stringify({ t: Date.now(), w: p.w })); return json({ ok: true, lat: await latStand() });
  }
  if (act === "keks") {
    const bk = await buch(store, nm); if (!CODES.some(c => c.keks && bk.some(e => e.art === "code" && e.id === c.code))) return json({ ok: false, grund: "keiner" });
    let z = await store.get("x/keks/" + nm);
    if (z == null) { z = String(await keksNr(store, nm)); await store.set("x/keks/" + nm, z); }
    return json({ ok: true, spruch: KEKSE[Number(z)] || KEKSE[0], story: bk.some(e => e.art === "keksstory") ? 1 : 0 });
  }
  // 📲 Glückskeks-Spruch in der Story geteilt: einmal 5 Taler
  if (act === "keksstory") {
    if ((await store.get("x/keks/" + nm)) == null) return json({ ok: false, grund: "keiner" });
    return json({ ok: await setze("keksstory", "einmal", 5) });
  }
  if (act === "tresor") {
    const pre = "b/" + nm + "/tresor/einmal/";
    const L = (await store.list({ prefix: pre })).blobs;
    if (L.length) return json({ ok: false, betrag: Number(L[0].key.slice(pre.length)) || 0 });
    /* 18.12.: 1–12 Muschel-Taler; 10–12 seltener (halbe Chance) */ const W = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(v => [v, v >= 10 ? 1 : 2]), SW = W.reduce((x, y) => x + y[1], 0); let rz = crypto.getRandomValues(new Uint32Array(1))[0] % SW, betrag = 1; for (const [v, w] of W) { if (rz < w) { betrag = v; break; } rz -= w; }
    await store.set(pre + betrag, String(Date.now()));
    return json({ ok: true, betrag });
  }
  // Sternschnuppe (nur nachts, 19–6 Uhr Berlin): Rubbellos mit 1–3 Muschel-Taler, höchstens 2× pro Nacht
  if (act === "stern") {
    const h = Number(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", hourCycle: "h23" }).format(new Date()));
    if (!(h >= 19 || h < 6)) return json({ ok: false, grund: "tag" });
    const nacht = h < 6 ? gestern(heute) : heute, pre = "b/" + nm + "/stern/" + nacht + "-";
    if (!sternNacht(nacht)) return json({ ok: false, grund: "tag" });// 22.12.: nur 1–2 zufällige Nächte pro Woche
    const schon = (await liste(store, pre)).length;
    if (schon >= 2) return json({ ok: false, grund: "genug" });
    const id = String(Number(d.id) || 0).slice(0, 12), betrag = 1 + (crypto.getRandomValues(new Uint32Array(1))[0] % 2);
    if (!(await setze("stern", nacht + "-" + id, betrag))) return json({ ok: false, grund: "genug" });
    return json({ ok: true, betrag, rest: 1 - schon, erfNeu: (await erfGib("WUNSCH")) ? ["WUNSCH"] : [] });
  }
  // Regenbogen: Schatztruhe mit 3 Muschel-Taler, einmalig pro Regen-Ende. Kennung = letzte Regenstunde; der Server prüft sie selbst beim Wetterdienst.
  if (act === "regenbogen") {
    const id = String(d.id || "");
    if (!(await regenEnde(id))) return json({ ok: false, grund: "kein" });
    const ok = await setze("regenbogen", id.replace(/[^0-9T]/g, ""), 3), B0 = await buch(store, nm), erfNeu = [];
    if (ok && B0.filter(e => e.art === "regenbogen").length >= 3 && (await erfGib("REGENBOGEN"))) erfNeu.push("REGENBOGEN");
    const B = erfNeu.length ? await buch(store, nm) : B0;
    return json({ ok, erfNeu, grund: ok ? null : "schon", stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 🍾 Flaschenpost: Quizfrage zu Muschel-Tal. Flasche = Stunde*10+Nr (nur aktuelle/letzte Stunde), höchstens 3 pro Tag, je Flasche 1 Versuch, richtig = +1
  // 🐦 Muschel-Möwe: 3× pro Stunde, antippen = 1 Muschel-Taler, höchstens 3× am Tag
  if (act === "moewe") {
    const mw = Math.floor(Number(d.mw)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!(mw >= 0) || !(mw % 10 < 3) || Math.floor(mw / 10) < hJetzt - 1 || Math.floor(mw / 10) > hJetzt) return json({ ok: false, grund: "weg" });
    const xk = "x/moewe/" + nm + "/" + heute + "/" + mw;
    if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    if ((await liste(store, "x/moewe/" + nm + "/" + heute + "/")).length >= 3) return json({ ok: false, grund: "genug" });
    const betrag = 1; await store.set(xk, String(betrag)); await setze("moewe", heute + "-" + mw, betrag);
    const erfNeu = (await liste(store, "x/moewe/" + nm + "/")).length >= 5 && (await erfGib("MOEWE")) ? ["MOEWE"] : [];
    const B = await buch(store, nm);
    return json({ ok: true, betrag, erfNeu, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 🦋 Schmetterlings-Sammler: Schwärme an 5 verschiedenen Tagen entdeckt (Kennung = Stunde*10)
  if (act === "schmett") {
    const sc = Math.floor(Number(d.sc)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!(sc >= 0) || sc % 10 !== 0 || Math.floor(sc / 10) < hJetzt - 1 || Math.floor(sc / 10) > hJetzt) return json({ ok: false, grund: "weg" });
    const xk = "x/schmett/" + nm + "/" + heute + "/" + sc;
    if (!(await store.get(xk))) await store.set(xk, "1");
    const tage = new Set((await liste(store, "x/schmett/" + nm + "/")).map(k => k.split("/")[3])), erfNeu = [];
    if (tage.size >= 5 && (await erfGib("SCHMETT5"))) erfNeu.push("SCHMETT5");
    return json({ ok: true, tage: tage.size, erfNeu });
  }
  // 🍉🦦🦜🎈🪼✨👻 Natur-Events 3 (23.12.): Kennung = Stunde*10+Nr; je Event höchstens 3 Belohnungen am Tag, dazu der Sticker; Geisterschiff nur in seiner Stunde, ohne Taler
  // 🐋🐢 26.12.: erster Wal und erste Schildkröte des Tages = je 1 Muschel-Taler
  if (act === "gruss") {
    const t = String(d.t); if (t !== "w" && t !== "s") return json({ ok: false });
    const xk = "x/gruss/" + nm + "/" + heute + "/" + t; if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    await store.set(xk, "1"); await setze("natur", heute + "-" + t + "-gruss", 1);
    const B = await buch(store, nm); return json({ ok: true, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  if (act === "natur") {
    const N = { ca: ["nv_capy", 3], ot: ["nv_otter", 3], pa: ["nv_papagei", 3], ba: ["nv_ballon", 1], lq: ["nv_qualle", 3], gw: ["nv_gluehw", 3], gs: ["nv_geist", 1] }[String(d.t)], t = String(d.t), id = Math.floor(Number(d.id)), hh = Math.floor(id / 10), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!N || !(id >= 0) || !(id % 10 < N[1]) || hh > hJetzt || hh < hJetzt - 1 || (hh < hJetzt && Date.now() % 36e5 > 12e4)) return json({ ok: false, grund: "weg" });
    if (t === "gs" && !geistStunde(hh)) return json({ ok: false, grund: "weg" });
    const pre = "x/natur/" + nm + "/" + heute + "/" + t + "-", xk = pre + id;
    if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    const n = (await liste(store, pre)).length; await store.set(xk, "1");
    const perle = t === "ot" && zz() < 0.2, betrag = t === "gs" || n >= 3 ? 0 : perle ? 2 : 1; if (betrag) await setze("natur", heute + "-" + t + "-" + id, betrag);
    const sk = "x/sticker/" + nm + "/" + N[0], stNeu = (await store.get(sk)) === null;
    if (stNeu) { await store.set(sk, String(Date.now())); try { await forschDazu(store, nm, heute, 2, "sticker"); } catch (e) {} }
    const EK = { gs: "GEISTER", ca: "CAPY", ot: "OTTER", pa: "PAPAGEI", ba: "BALLON", lq: "QUALLE", gw: "GLUEHW" }[t], erfNeu = (await erfGib(EK)) ? [EK] : [], B = await buch(store, nm);
    return json({ ok: true, betrag, perle, stNeu, erfNeu, sticker: (await liste(store, "x/sticker/" + nm + "/")).map(k => k.split("/")[3]), stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 🪁 Drachen: bei Wind, antippen = 1 Muschel-Taler, höchstens 3× am Tag (Kennung = Stunde*10)
  if (act === "drache") {
    const dk = Math.floor(Number(d.dk)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!(dk >= 0) || dk % 10 !== 0 || Math.floor(dk / 10) < hJetzt - 1 || Math.floor(dk / 10) > hJetzt) return json({ ok: false, grund: "weg" });
    const xk = "x/drache/" + nm + "/" + heute + "/" + dk;
    if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    if ((await liste(store, "x/drache/" + nm + "/" + heute + "/")).length >= 3) return json({ ok: false, grund: "genug" });
    await store.set(xk, "1"); await setze("drache", heute + "-" + dk, 1);
    const erfNeu = (await liste(store, "x/drache/" + nm + "/")).length >= 5 && (await erfGib("DRACHE")) ? ["DRACHE"] : [];
    const B = await buch(store, nm);
    return json({ ok: true, betrag: 1, erfNeu, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // ⛵ Regatta: 1× pro Stunde; Tipp auf eines von 5 Booten, Auswertung nach dem Rennen: richtig = +2 Muschel-Taler, höchstens 3 Siege am Tag. Siegerboot = zufällig je Stunde (hash(Stunde, 4242), gleiche Formel wie in der App)
  if (act === "regatta" || act === "regattaAus") {
    const rg = Math.floor(Number(d.rg)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!(rg >= 0) || rg < hJetzt - 1 || rg > hJetzt) return json({ ok: false, grund: "weg" });
    const tk = "x/regatta/" + nm + "/" + rg, jetztS = (Date.now() - Date.UTC(2026, 0, 1)) / 1000, st0 = regattaStart(rg);
    if (act === "regatta") {
      const boot = Math.floor(Number(d.boot));
      if (!(boot >= 0 && boot < 5)) return json({ ok: false, grund: "boot" });
      if (jetztS < st0 - 5 || jetztS > st0 + 80) return json({ ok: false, grund: "spaet" });// Tipps nur beim Start (vom Server geprüft)
      if (await store.get(tk)) return json({ ok: false, grund: "schon" });
      await store.set(tk, String(boot)); return json({ ok: true });
    }
    if (jetztS < st0 + 128) return json({ ok: false, grund: "frueh" });
    const win = await regattaSieger(store, rg), tip = await store.get(tk), ak = "x/regattaaus/" + nm + "/" + rg;
    if (tip == null) return json({ ok: false, grund: "kein" });
    if (await store.get(ak)) return json({ ok: false, grund: "schon" });
    await store.set(ak, "1");
    const gewinn = Number(tip) === win, siege = (await liste(store, "x/regattaw/" + nm + "/" + heute + "/")).length;
    let betrag = 0;
    const erfNeu = [];
    if (gewinn && siege < 3) { betrag = 2; await store.set("x/regattaw/" + nm + "/" + heute + "/" + rg, "2"); await setze("regatta", heute + "-" + rg, 2);
      if ((await liste(store, "x/regattaw/" + nm + "/")).length >= 10 && (await erfGib("REGPROFI"))) erfNeu.push("REGPROFI"); }// 21.12.: Regatta-Profi = 10 gezählte Siege
    const B = await buch(store, nm);
    return json({ ok: true, win: gewinn, winner: win, betrag, erfNeu, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  if (act === "flasche" || act === "flascheAntwort") {
    const fl = Math.floor(Number(d.fl)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6);
    if (!(fl >= 0) || !(fl % 10 < 2) || Math.floor(fl / 10) < hJetzt - 1 || Math.floor(fl / 10) > hJetzt) return json({ ok: false, grund: "weg" });
    const f = quizFrage(nm, fl), xk = "x/flasche/" + nm + "/" + heute + "/" + fl;
    if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    if ((await liste(store, "x/flasche/" + nm + "/" + heute + "/")).length >= 3) return json({ ok: false, grund: "genug" });
    if (act === "flasche") return json({ ok: true, q: f.q, a: f.a });
    const w = Math.floor(Number(d.wahl)); await store.set(xk, String(w));
    const richtig = w === f.r; if (richtig) await setze("flasche", heute + "-" + fl, 1);
    const sk = "x/fstreak/" + nm, serie = richtig ? (Number(await store.get(sk)) || 0) + 1 : 0; await store.set(sk, String(serie));
    const neuF = serie >= 10 && (await erfGib("KLUG")) ? ["KLUG"] : [];
    const B = await buch(store, nm);
    return json({ ok: true, richtig, loesung: f.a[f.r], neu: neuF, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 🎁 Tagesgeschenk vor der eigenen Hütte: 1–3 Muschel-Taler, 1× pro Tag
  // 🏰 Sandburg: 1× pro Tag mitbauen (gemeinsamer Fortschritt der Woche)
  if (act === "sandburg") {
    if (flutJetzt()) return json({ ok: false, grund: "flut" });
    const wo = woche(heute), k = "x/sand/" + wo + "/" + nm + "/" + heute;
    if (await store.get(k)) return json({ ok: false, grund: "schon", n: ohneTest(await liste(store, "x/sand/" + wo + "/")).length });
    await store.set(k, String(Date.now()));// keine Muschel-Taler – nur gemeinsamer Fortschritt
    return json({ ok: true, n: ohneTest(await liste(store, "x/sand/" + wo + "/")).length });
  }
  // 🌳 Weltenbaum (3.12.): jede Person gießt 1× am Tag (+4 🐚); alle Güsse zählen gemeinsam für das Wachstum
  if (act === "giessen") {
    const ok = await setze("giessen", heute, 4);
    if (ok) await store.set("x/giess/" + heute + "/" + nm, String(Date.now()));
    const erfNeu = [];
    if (ok) try {// 20.12.: Baumgießer – an 3 / 7 / 14 verschiedenen Tagen den Weltenbaum gegossen
      await store.set("x/giesstage/" + nm + "/" + heute, "1");
      const tage = (await store.list({ prefix: "x/giesstage/" + nm + "/" })).blobs.length;
      for (const [g, id] of [[3, "GIESSER1"], [7, "GIESSER2"], [14, "GIESSER3"]]) if (tage >= g && await erfFuer(store, nm, id)) erfNeu.push(id);
      if (nm !== "test.muschel" && await giessBande(store, nm, heute)) erfNeu.push("GIESSBANDE");
    } catch (e) {}
    const B = await buch(store, nm);
    return json({ ok, grund: ok ? null : "heute", betrag: ok ? 4 : 0, stand: B.reduce((s, e) => s + e.a, 0) /* Erfolge sind schon im Kontobuch */, wb: await wbInfo(store, nm), erfNeu });
  }
  // 🧁 Bäckerei-Ofen (3.12.)
  if (act === "ofen") {
    const was = String(d.was || ""), ok = (x = {}) => ofenInfo(store, nm).then(o => json({ ok: true, ...x, o }));
    const nein = async (grund, x = {}) => json({ ok: false, grund, ...x, o: await ofenInfo(store, nm) });
    const vk = "x/vorrat/" + nm, V = await jget(store, vk, []);
    if (was === "backen") {
      const s0 = String(d.sorte || ""); if (!GEBAECK[s0]) return nein("sorte");
      if (await store.get("x/ofen/" + nm)) return nein("belegt");
      await store.set("x/ofen/" + nm, JSON.stringify({ s: s0, t: Date.now() })); return ok();
    }
    if (was === "abholen") {
      const o = await jget(store, "x/ofen/" + nm, null); if (!o) return nein("leer");
      if (Date.now() < o.t + GEBAECK[o.s].h * 3600e3) return nein("frueh");
      if (V.length >= await vorratMax(store, nm)) return nein("voll");
      V.push({ s: o.s }); await store.set(vk, JSON.stringify(V)); await store.delete("x/ofen/" + nm);
      /* 16.12.: Erfolge „Meisterbäcker I–V“ (1/5/10/20/50 abgeholt) und „Sahne-Schnitte“ (alle 3 Sorten) – zählt nach dem Abholen */
      const erfNeu = []; try { await store.set("x/gebacken/" + nm + "/" + Date.now() + "-" + o.s, "1"); const GL = (await liste(store, "x/gebacken/" + nm + "/")).map(k => k.split("-").pop()), n = GL.length;
        for (const [g, k] of [[1, "BAECKER1"], [5, "BAECKER2"], [10, "BAECKER3"], [20, "BAECKER4"], [50, "BAECKER5"]]) if (n >= g && (await erfGib(k))) erfNeu.push(k);
        if (["muffin", "kuchen", "torte"].every(x => GL.includes(x)) && (await erfGib("TORTENFAN"))) erfNeu.push("TORTENFAN"); } catch (e) {}
      return ok({ s: o.s, erfNeu });
    }
    const i = Math.floor(Number(d.i)), it = V[i];
    if (was === "naschen" || was === "verkaufen" || was === "schenken") {
      if (!it) return nein("weg");
      if (was === "verkaufen") {
        if (!marktOffen()) return nein("markt");
        if (Number(d.ort) !== 1) return nein("ort");// 23.12.: nur vor Ort an einem Marktstand
        V.splice(i, 1); await store.set(vk, JSON.stringify(V));
        const g = GEBAECK[it.s]; await setze("gebaeck", heute + "-" + Date.now() + "-" + it.s, g.p);
        const erfNeu = []; try { if (await erfGib("NASCHDEALER")) erfNeu.push("NASCHDEALER"); } catch (e) {}/* 16.12.: „Nasch-Dealer“ – erstes Gebäck auf dem Wochenmarkt verkauft */
        const B = await buch(store, nm); return ok({ betrag: g.p, stand: B.reduce((s, e) => s + e.a, 0), erfNeu });
      }
      if (was === "schenken") {
        const an = String(d.an || "").toLowerCase().replace(/^@/, "");
        if (!/^[a-z0-9._]{1,40}$/.test(an) || an === nm) return nein("an");
        if (!(await store.get("c/" + an))) return nein("spielt");
        if (await store.get("x/paketlog/" + nm + "/" + heute + "/" + an)) return nein("heute");
        if ((await liste(store, "x/paket/" + an + "/")).length >= PAKET_MAX) return nein("viel");
        V.splice(i, 1); await store.set(vk, JSON.stringify(V));
        await store.set("x/paketlog/" + nm + "/" + heute + "/" + an, "1");
        await store.set("x/paket/" + an + "/" + Date.now() + "-" + nm, JSON.stringify({ s: it.s, von: nm, t: Date.now() }));
        /* 16.12.: Erfolge „Gebäckbote I–V“ – 1/3/5/10/25 Mal Gebäck verschenkt */
        const erfNeu = []; try { const n = (await liste(store, "x/paketlog/" + nm + "/")).length; for (const [g, id] of [[1, "GEBBOTE1"], [3, "GEBBOTE3"], [5, "GEBBOTE5"], [10, "GEBBOTE10"], [25, "GEBBOTE25"]]) if (n >= g && (await erfGib(id))) erfNeu.push(id); if (await tausch(store, nm, an, heute)) erfNeu.push("TAUSCH"); await weckMerken(store, nm, an, heute); } catch (e) {}
        return ok({ an: "@" + an, s: it.s, erfNeu });
      }
      V.splice(i, 1); await store.set(vk, JSON.stringify(V));
      const erfN = []; try { if (await erfGib("NASCHKATZE")) erfN.push("NASCHKATZE"); } catch (e) {}/* 16.12.: „Naschkatze“ – erstes Gebäck vernascht */
      return ok({ s: it.s, erfNeu: erfN });// naschen
    }
    if (was === "paket" || was === "danke") {
      const id = String(d.id || ""); if (!/^\d+-[a-z0-9._]{1,40}$/.test(id)) return nein("paket");
      const pk = "x/paket/" + nm + "/" + id, P = await jget(store, pk, null); if (!P) return nein("paket");
      if (was === "danke") {
        if (!P.dk) { P.dk = 1; await store.set(pk, JSON.stringify(P)); await store.set("x/danke/" + P.von + "/" + Date.now() + "-" + nm, JSON.stringify({ wer: "@" + nm, s: P.s })); }
        return ok();
      }
      const wie = String(d.wie || "");
      if (wie === "lager") { if (V.length >= await vorratMax(store, nm)) return nein("voll"); V.push({ s: P.s, von: P.von }); await store.set(vk, JSON.stringify(V)); }
      else if (wie !== "naschen") return nein("wie");
      await store.delete(pk);
      const erfN = []; if (wie === "naschen") { try { if (await erfGib("NASCHKATZE")) erfN.push("NASCHKATZE"); } catch (e) {} }
      return ok({ s: P.s, erfNeu: erfN });
    }
    if (was === "info") return ok();
    return nein("was");
  }
  // 🐾 Tier-Fund (3.12.): Das Haustier, das beim Erkunden hinterherläuft, findet ab und zu Muschel-Taler – höchstens 3 Funde am Tag
  // (je 1 🐚), mindestens 3 Minuten Abstand. Nur mit einem eigenen, gerade mitgenommenen Tier.
  if (act === "tierfund") {
    const B0 = await buch(store, nm); let aus = {}; try { aus = JSON.parse((await store.get("a/" + nm)) || "{}"); } catch (e) {}
    if (!aus.tier || !besitz(B0).includes(aus.tier)) return json({ ok: false, grund: "tier" });
    const F = B0.filter(e => e.art === "tierfund" && e.id.startsWith(heute + "-")), H = await tfStunde(store, nm);
    if (F.length >= TIERFUND_TAG) return json({ ok: false, grund: "tag", heute: 99 });
    if (H.length >= TIERFUND_MAX) return json({ ok: false, grund: "stunde", heute: H.length, ab: H[0] + 3600e3 });
    const lz = Number((await store.get("x/tfz/" + nm)) || 0); if (Date.now() - lz < 3 * 60e3) return json({ ok: false, grund: "frueh", heute: H.length });
    await store.set("x/tfz/" + nm, String(Date.now()));
    const ok = await setze("tierfund", heute + "-" + (F.length + 1), 1); const B = await buch(store, nm);
    if (ok) { H.push(Date.now()); await store.set("x/tfh/" + nm, JSON.stringify(H)); }
    return json({ ok, betrag: ok ? 1 : 0, heute: H.length, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 🧺 Reuse (2.12.): einmal kaufen (99 🐚, feste Ware, kein Zufall beim Preis), an einer Angelstelle auslegen, nach 8 Stunden einholen:
  // 1 Fisch (wie beim Angeln, kommt ins Fisch-Album) + zu 50 % 1 🐚 (26.12.). Je Person 1 Reuse, immer nur an einer Stelle; blockiert das normale Angeln nicht.
  if (act === "reuse") {
    const was = String(d.was || ""), i = [0, 1, 2, 3].includes(Number(d.insel)) ? Number(d.insel) : -1;
    if (i < 0) return json({ ok: false, grund: "stelle" });
    const rk = "x/reuse/" + nm + "/" + i, B0 = await buch(store, nm), stand0 = B0.reduce((s, e) => s + e.a, 0);
    let aus = null; try { aus = JSON.parse((await store.get(rk)) || "null"); } catch (e) {}
    const hat = B0.some(e => e.art === "reuse" && (e.id === "kauf" + i || (i === 0 && e.id === "kauf")));
    if (was === "kaufen") {
      if (hat) return json({ ok: false, grund: "schon", reuse: await reuseInfo(store, nm, B0) });
      if (stand0 < REUSE_PREIS) return json({ ok: false, grund: "geld", stand: stand0 });
      const ok = await setze("reuse", "kauf" + i, -REUSE_PREIS); const B = await buch(store, nm);
      return json({ ok, stand: B.reduce((s, e) => s + e.a, 0), reuse: await reuseInfo(store, nm, B) });
    }
    if (!hat) return json({ ok: false, grund: "keine" });
    if (was === "auslegen") {
      if (aus) return json({ ok: false, grund: "draussen", reuse: await reuseInfo(store, nm, B0) });
      await store.set(rk, JSON.stringify({ i, t: Date.now() }));
      return json({ ok: true, reuse: await reuseInfo(store, nm, B0) });
    }
    if (was === "einholen") {
      if (!aus) return json({ ok: false, grund: "nichts", reuse: await reuseInfo(store, nm, B0) });
      if (Date.now() < aus.t + REUSE_DAUER) return json({ ok: false, grund: "frueh", reuse: await reuseInfo(store, nm, B0) });
      await store.delete(rk);
      const f = await fischZiehen(aus.i), rb = zz() < 0.5 ? 1 : 0, ok = await setze("reuse", heute + "-" + aus.i + "_" + f + "~" + Date.now(), rb);
      if (ok) { const neuArt = (await store.get("x/fisch/" + nm + "/" + f)) === null; await store.set("x/fisch/" + nm + "/" + f, String(Date.now())); try { await forschDazu(store, nm, heute, 1 + (neuArt ? 5 : 0), neuArt ? ["fisch", "neu"] : "fisch"); } catch (e) {} try { await wzDazu(store, nm, heute, "fisch"); } catch (e) {} }
      const erfNeu = ok && FISCHE[f][0] >= JACKPOT_AB && (await erfGib("JACKPOT")) ? ["JACKPOT"] : [], B = await buch(store, nm);
      if (ok && f === "stiefel" && stiefelN(B) >= 5 && (await erfGib("STIEFEL"))) erfNeu.push("STIEFEL");
      return json({ ok, erfNeu, fisch: ok ? f : null, betrag: ok ? rb : 0, insel: aus.i, stand: B.reduce((s, e) => s + e.a, 0), fische: (await liste(store, "x/fisch/" + nm + "/")).map(k => k.split("/")[3]), reuse: await reuseInfo(store, nm, B) });
    }
    return json({ ok: false, grund: "was" });
  }
  // 🎣 Angeln: 1 Fang alle 6 Stunden je Angelstelle (der Server bestimmt den Fisch); jeder Fisch kommt ins Fisch-Album.
  // Buchungs-Id: <tag>-<stelle>_<fisch>~<ms> (alte Fänge ohne „~ms“ zählen ab Mitternacht ihres Tages)
  if (act === "angeln") {
    const insel = [1, 2, 3].includes(Number(d.insel)) ? Number(d.insel) : 0, tagId = heute + "-" + insel + "_";
    const B0 = await buch(store, nm);
    const ab0 = angelAb(B0, insel);
    if (ab0 > Date.now()) return json({ ok: false, grund: "schon", ab: ab0 });
    const kd = KOEDER[d.koeder] ? String(d.koeder) : "", kN = kd ? await koederN(store, nm, kd) : 0, mit = kN > 0 ? kd : "";// 🪱 Köder nur, wenn wirklich vorhanden
    const f = await fischZiehen(insel, mit === "premium" ? .1 : 0), betrag = zz() < 0.15 ? 1 + Math.floor(zz() * 3) : 0, ok = await setze("angeln", tagId + f + "~" + Date.now(), betrag);
    const NEBEN = ok ? (async () => { const neuArt = (await store.get("x/fisch/" + nm + "/" + f)) === null; await store.set("x/fisch/" + nm + "/" + f, String(Date.now())); await Promise.all([(async () => { try { await forschDazu(store, nm, heute, 1 + (neuArt ? 5 : 0), neuArt ? ["fisch", "neu"] : "fisch"); } catch (e) {} })(), (async () => { try { await wzDazu(store, nm, heute, "fisch"); } catch (e) {} })()]); })() : null;/* 23.12. (Tempo): läuft gleichzeitig mit dem Rest */// 🔬 1 Punkt je Fang, +5 für eine neue Art
    let gr = null;// 📏 Größe würfeln, nur die größte je Art merken (Schlüssel x/fischcm/<name>/<fisch>/<cm>)
    if (ok && FGR[f]) { try { { let u = zz(); if (mit === "riesen") u = u < .7 ? u * .8 / .7 : .8 + (u - .7) * .2 / .3; gr = fischGroesse(f, u); }/* 🐋 Riesen-Köder: „Groß“ oder besser 30 % statt 20 % */ const pre = "x/fischcm/" + nm + "/" + f + "/", alt = (await liste(store, pre)).map(k => Number(k.split("/").pop())).filter(x => x > 0);
      gr.best = alt.length ? Math.max(...alt) : null; gr.rekord = gr.best !== null && gr.cm > gr.best;
      if (gr.best === null || gr.cm > gr.best) { await Promise.all((await liste(store, pre)).map(k => store.delete(k))); await store.set(pre + gr.cm, String(Date.now())); } } catch (e) { gr = null; } }
    const benutzt = ok && mit && !(mit === "riesen" && !FGR[f]) ? mit : "";// Riesen-Köder bleibt erhalten, wenn kein messbarer Fisch anbeißt
    await Promise.all([NEBEN, benutzt ? store.set("x/koeder/" + nm + "/" + mit, String(kN - 1)) : null]);
    const erfNeu = [];
    if (ok) { const [B1, meister] = await Promise.all([buch(store, nm), meisterAngler(store, nm)]); if (ANGELSTELLEN.every(i => B1.some(e => e.art === "angeln" && e.id.startsWith(heute + "-" + i + "_"))) && (await erfGib("PETRI"))) erfNeu.push("PETRI");
      if (FISCHE[f] && FISCHE[f][2] === "sturm" && (await erfGib("STURMFANG"))) erfNeu.push("STURMFANG");
      if (FISCHE[f] && FISCHE[f][0] >= JACKPOT_AB && (await erfGib("JACKPOT"))) erfNeu.push("JACKPOT");// 🎰 27.12.: erster göttlicher oder kosmischer Fang
      if (benutzt === "premium" && FISCHE[f] && FISCHE[f][0] >= 2 && (await erfGib("GLUECKGLAS"))) erfNeu.push("GLUECKGLAS");// 23.12.: mit Premium-Köder mindestens „Selten“
      for (const [G, id] of [[VMFISCHE, "MONDFAENGER"], [NBFISCHE, "NEBELFAENGER"]]) if (G.includes(f)) { const hab = new Set((await liste(store, "x/fisch/" + nm + "/")).map(k => k.split("/")[3])); if (G.every(x => hab.has(x)) && (await erfGib(id))) erfNeu.push(id); }// 23.12.: alle vier Vollmond- bzw. Nebel-Fische
      if (stiefelN(B1) >= 5 && (await erfGib("STIEFEL"))) erfNeu.push("STIEFEL");// 🥾 23.12.: 5 alte Stiefel geangelt
      if (gr && gr.stufe >= 3 && (await erfGib("RIESENFANG"))) erfNeu.push("RIESENFANG");
      if (B1.filter(e => e.art === "angeln").length >= 100 && (await erfGib("ANGELMARA"))) erfNeu.push("ANGELMARA");// 14.12.: „Angel-Marathon“ – 100 Fänge
      if (meister && (await erfGib("MEISTERANGLER"))) erfNeu.push("MEISTERANGLER");// 14.12.: alle Fänge einer Insel// 📏 14.12.: „So'n Oschi!“ – Stufe Riesig oder Rekordverdächtig
      { const F = B1.filter(e => e.art === "angeln").map(e => { const u = e.id.indexOf("_"), [ff, ms] = e.id.slice(u + 1).split("~"); return { f: ff, t: ms ? Number(ms) : (Date.parse(e.id.slice(0, 10) + "T00:00:00+01:00") || 0) + Number(e.id.slice(11, u)) }; }).sort((a, b) => b.t - a.t);/* alte Fänge ohne Zeit: Mitternacht + Stellen-Nr. (eindeutige Reihenfolge) */
        if (F.length >= 2 && F[0].f === f && F[1].f === f && (await erfGib("DEJAVU"))) erfNeu.push("DEJAVU"); }// 1.12.: „Déjà-vu“ – zweimal hintereinander derselbe Fisch
      { const hh = berlinStunde(); if (hh >= 6 && hh < 8 && (await erfGib("FRUEHANGEL"))) erfNeu.push("FRUEHANGEL"); } }// 1.12.: „Frühe Angel“ – zwischen 6 und 8 Uhr gefangen
    const [B, koeder, fische] = await Promise.all([buch(store, nm), koederAlle(store, nm), liste(store, "x/fisch/" + nm + "/")]);
    return json({ ok, erfNeu, mit: ok ? mit : "", benutzt, koeder, grund: ok ? null : "schon", ab: angelAb(B, insel), fisch: ok ? f : null, betrag: ok ? betrag : 0, gr, stand: B.reduce((s, e) => s + e.a, 0), fische: fische.map(k => k.split("/")[3]) });
  }
  // 🌪️ Sturm-Treibgut: nur bei echtem Sturm (Gewitter oder Wind ab 35 km/h); Kiste = Stunde*100 + Insel*10 + Nr (aktuelle/letzte Stunde), je Kiste einmal, höchstens 6 pro Tag.
  // Inhalt wird hier gezogen: 50 % leer, 40 % 1–3 🐚, 10 % Fundstück fürs Fisch-Album (falls alle schon da: 3 🐚). 5 an einem Tag = Erfolg „Sturmjäger“.
  if (act === "treibgut") {
    const id = Math.floor(Number(d.id)), hJetzt = Math.floor((Date.now() - Date.UTC(2026, 0, 1)) / 3.6e6), hh = Math.floor(id / 100), ins = Math.floor(id / 10) % 10, k = id % 10;
    if (!(id >= 0) || hh < hJetzt - 1 || hh > hJetzt || ins > 1 || k > 2) return json({ ok: false, grund: "weg" });
    if (!(process.env.RB_TEST === "1" && d.test) && !bedingungOk("sturm", await wetterJetzt(), 0)) return json({ ok: false, grund: "kein" });
    const pre = "x/treibgut/" + nm + "/" + heute + "/", xk = pre + id;
    if (await store.get(xk)) return json({ ok: false, grund: "schon" });
    const n = (await liste(store, pre)).length;
    if (n >= 6) return json({ ok: false, grund: "genug" });
    const z = zz(); let art = "leer", betrag = 0, fund = null;
    if (z < 0.1) {
      const F = ins === 1 ? ["treibholz", "anker", "muenze", "kokosnuss"] : ["stiefel", "kompass", "schluessel", "amphore"];
      const hab = new Set((await liste(store, "x/fisch/" + nm + "/")).map(q => q.split("/")[3])), frei = F.filter(f => !hab.has(f));
      if (frei.length) { fund = frei[Math.floor(zz() * frei.length)]; art = "fund"; await store.set("x/fisch/" + nm + "/" + fund, String(Date.now())); try { if (await meisterAngler(store, nm)) await erfGib("MEISTERANGLER"); } catch (e) {} } else { art = "muscheln"; betrag = 1; }
    } else if (z < 0.5) { art = "muscheln"; betrag = 1; }
    await store.set(xk, art + (fund ? ":" + fund : "") + (betrag ? ":" + betrag : ""));
    if (betrag) await setze("treibgut", heute + "-" + id, betrag);
    const neu = n + 1 >= 5 && (await erfGib("STURM")) ? ["STURM"] : [], B = await buch(store, nm);
    return json({ ok: true, art, betrag, fund, neu, stand: B.reduce((s, e) => s + e.a, 0), fische: fund ? (await liste(store, "x/fisch/" + nm + "/")).map(q => q.split("/")[3]) : undefined });
  }
  if (act === "spielRang") { /* 26.12.: gleichzeitig statt nacheinander – die Preise betreffen nur abgeschlossene Wochen */ { const [R, T] = await Promise.all([spRang(store, nm), spTagStand(store, nm), spPreise(store).catch(() => {})]); return json({ ...R, schwer: T }); } }
  if (act === "duellNeu") {
    let L = null; try { L = JSON.parse((await store.get("x/spielletzt/" + nm)) || "null"); } catch (e) {}
    if (!L || Date.now() - L.t > 30 * 60000) return json({ ok: false, grund: "lauf" });
    if (L.duell) return json({ ok: true, id: L.duell, k: L.k, s: L.s, ...spD(L.k, L) });// derselbe Lauf = dasselbe Duell (mehrfach tippen erzeugt keine neuen)
    if ((await liste(store, "x/duellvon/" + nm + "/" + heute + "-")).length >= 20) return json({ ok: false, grund: "genug" });// 20 verschickte Duelle pro Tag (vorbereitete zählen nicht)
    const id = Math.random().toString(36).slice(2, 10);
    await store.set("x/duell/" + id, JSON.stringify({ k: L.k, seed: L.seed, s: L.s, ...spD(L.k, L), von: nm, t: Date.now() }));// 1.12.: nur vorbereitet – in „Meine Duelle“ erst nach „duellGeteilt“
    await store.set("x/spielletzt/" + nm, JSON.stringify({ ...L, duell: id }));
    return json({ ok: true, id, k: L.k, s: L.s, ...spD(L.k, L) });
  }
  if (act === "duellGeteilt") {
    // 1.12.: Duell wurde wirklich verschickt (Teilen-Menü oder Link kopiert) → erst jetzt in „Meine Duelle“
    const id = String(d.id || "").replace(/[^a-z0-9]/g, "").slice(0, 12); let D = null; try { D = JSON.parse((await store.get("x/duell/" + id)) || "null"); } catch (e) {}
    if (!D || D.von !== nm) return json({ ok: false });
    if (!D.geteilt) { D.geteilt = true; await store.set("x/duell/" + id, JSON.stringify(D)); await store.set("x/duellvon/" + nm + "/" + heute + "-" + id, id); }
    return json({ ok: true });
  }
  if (act === "duellAn") {// 15.12.: Duell direkt im Spiel an einen Bewohner schicken (statt Link teilen)
    const id = String(d.id || "").replace(/[^a-z0-9]/g, "").slice(0, 12), an = String(d.an || "").toLowerCase().trim().replace(/^@/, "");
    let D = null; try { D = JSON.parse((await store.get("x/duell/" + id)) || "null"); } catch (e) {}
    if (!D || D.von !== nm) return json({ ok: false, grund: "duell" });
    if (!an || !BEWOHNER.has(an)) return json({ ok: false, grund: "name" });
    if (an === nm) return json({ ok: false, grund: "selbst" });
    if (!D.geteilt) { D.geteilt = true; await store.set("x/duell/" + id, JSON.stringify(D)); await store.set("x/duellvon/" + nm + "/" + heute + "-" + id, id); }
    await store.set("x/duellein/" + an + "/" + id, JSON.stringify({ id, k: D.k, s: D.s, von: "@" + nm }));
    return json({ ok: true, an: "@" + an });
  }
  if (act === "duellAblehnen") {
    const id = String(d.id || "").replace(/[^a-z0-9]/g, "").slice(0, 12); let D = null; try { D = JSON.parse((await store.get("x/duell/" + id)) || "null"); } catch (e) {}
    if (D && D.von !== nm && (await store.get("x/duellerg/" + id + "/" + nm)) === null) await store.set("x/duellmeld/" + D.von + "/" + id + "-" + nm, JSON.stringify({ k: D.k, n: "@" + nm, abgelehnt: true, von_s: D.s }));
    return json({ ok: true });
  }
  if (act === "meineDuelle") {
    const out = []; for (const k of (await liste(store, "x/duellvon/" + nm + "/")).slice(-8).reverse()) { const I = await duellInfo(store, String(await store.get(k))); if (I.ok && (I.geteilt || I.antworten.length) && (I.antworten.length || !I.t || Date.now() - I.t < 7 * 864e5)) out.push(I); }/* 16.12.: ohne Antwort verschwindet ein Duell aus „Meine Duelle“ nach spätestens 7 Tagen */
    return json({ ok: true, duelle: out });
  }
  // 🎾 27.12. (Alex): Palm Court – Pong gegen Señor Smash. Bestwerte aller Zeiten, die Sortierung steckt im Schlüssel (Punkte absteigend, dann kürzere Zeit)
  if (act === "palmStart") { const id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8); await store.set("x/palmlauf/" + nm, JSON.stringify({ id, t: Date.now() })); return json({ ok: true, id }); }
  if (act === "palmEnde") {
    const lk = "x/palmlauf/" + nm; let L = null; try { L = JSON.parse((await store.get(lk)) || "null"); } catch (e) {}
    if (!L || L.id !== String(d.id || "")) return json({ ok: false, grund: "lauf" }); await store.delete(lk);
    const dz = Date.now() - L.t, s = Math.max(0, Math.min(99999, Math.floor(Number(d.score) || 0))); if (s > 25 + 3.5 * (dz / 1000)) return json({ ok: false, grund: "unplausibel" });
    const alt = (await palmAlle(store)).filter(x => x.nm === nm), a = alt[0], neu = s > 0 && (!a || s > a.s || (s === a.s && dz < a.d));
    if (neu) { const kk = "x/palm/" + String(99999 - s).padStart(5, "0") + "-" + String(Math.min(dz, 9999999)).padStart(7, "0") + "-" + nm; await store.set(kk, String(Date.now())); for (const x of alt) if (x.k !== kk) await store.delete(x.k); }
    const erfNeu = []; let bonus = 0; if (s >= 30 && (await setze("palmtag", heute, 3))) bonus = 3; if (s > PALMREK && (await erfGib("SMASH"))) erfNeu.push("SMASH");
    const T = palmMix((await palmAlle(store)).filter(x => x.nm === nm || (x.nm !== TST && BEWOHNER.has(x.nm)))), B = await buch(store, nm);
    return json({ ok: true, neu, best: neu ? s : a ? a.s : 0, platz: T.findIndex(x => x.n === "@" + nm) + 1 || null, top: T.slice(0, 5), bonus, heute: B.some(e => e.art === "palmtag" && e.id === heute), erfNeu, stand: B.reduce((x, e) => x + e.a, 0) });
  }
  if (act === "spielStart") {
    const k = String(d.spiel || ""); if (!SPIELE[k]) return json({ ok: false, grund: "spiel" });
    const lk = "x/spiellast/" + nm, last = Number(await store.get(lk)) || 0; if (Date.now() - last < 1500) return json({ ok: false, grund: "schnell" });
    await store.set(lk, String(Date.now()));
    let seed = Math.floor(zz() * 1e9), duell = null; const sch = d.schwer ? stag() : null; if (sch && (d.duell || spTagesSpiel(sch) !== k)) return json({ ok: false, grund: "tag" });
    if (d.duell) { duell = String(d.duell).replace(/[^a-z0-9]/g, "").slice(0, 12); let D = null; try { D = JSON.parse((await store.get("x/duell/" + duell)) || "null"); } catch (e) {} if (!D || D.k !== k) return json({ ok: false, grund: "duell" }); if (D.von === nm) return json({ ok: false, grund: "selbst" }); seed = D.seed; }
    const id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
    await store.set("x/spiellauf/" + nm + "/" + id, JSON.stringify({ k, seed, t: Date.now(), duell, ...(sch ? { sch } : {}) }));
    return json({ ok: true, id, seed });
  }
  if (act === "spielEnde") {
    const id = String(d.id || "").replace(/[^a-z0-9]/g, "").slice(0, 20), lk = "x/spiellauf/" + nm + "/" + id;
    let L = null; try { L = JSON.parse((await store.get(lk)) || "null"); } catch (e) {}
    if (!L) return json({ ok: false, grund: "lauf" }); await store.delete(lk);
    const k = L.k, R0 = SPIELE[k], dauerServer = Date.now() - L.t, dauer = Math.min(Number(d.dauer) || 0, dauerServer + 3000), s = Math.max(0, Math.floor(Number(d.score) || 0));
    if (!(dauer >= R0.min) || dauerServer + 3000 < dauer) return json({ ok: false, grund: "unplausibel" });
    if (k === "memory" ? s < 5000 : s > R0.grenze((dauer + 1000) / 1000)) return json({ ok: false, grund: "unplausibel" });
    if (L.sch) {// 🔥 schwere Tagesrunde: zählt für den Tag, an dem sie begonnen wurde
      const sk = "x/spiels/" + L.sch + "/" + k + "/" + nm; let a = null; try { a = JSON.parse((await store.get(sk)) || "null"); } catch (e) {}
      const neu = !a || (k === "memory" ? s < a.s : s > a.s || (s === a.s && dauerServer < (a.d || 9e9))); if (neu) await store.set(sk, JSON.stringify({ s, t: Date.now(), d: dauerServer }));
      const bonus = (await setze("spieltag", L.sch, 1)) ? 1 : 0; try { await forschDazu(store, nm, heute, 1, "spiel"); } catch (e) {}
      const T = await spTopTag(store, L.sch), i = T.findIndex(x => x.n === "@" + nm); let B = bonus ? await buch(store, nm) : null; let her = false, vorn = false; const erfNeu = [];
      try { await store.set("x/spielts/" + nm + "/" + k, "1"); if (await erfGib("HAERTE")) erfNeu.push("HAERTE"); if ((await liste(store, "x/spielts/" + nm + "/")).length >= SP_TAG.length && (await erfGib("HAERTE4"))) erfNeu.push("HAERTE4");
        await store.set("x/spielt/" + nm + "/" + k, "1"); if ((await liste(store, "x/spielt/" + nm + "/")).length >= Object.keys(SPIELE).length && (await erfGib("ALLROUNDER"))) erfNeu.push("ALLROUNDER"); } catch (e) {}// zählt auch für „Start 0/5“ und „Zocker-Gen“
      try { if (neu && L.sch !== stag()) await hofsNachtrag(store, nm, k, L.sch, s, dauerServer); } catch (e) {}
      try { if (neu && i === 0 && L.sch === stag()) { const q = await hofSchwer(store), r = q.s[k].r; her = !!(q.her && q.her.n === "@" + nm); vorn = her && !r; if (her && r && r.n !== "@" + nm && (await erfGib("KAMPFANSAGE"))) erfNeu.push("KAMPFANSAGE"); } } catch (e) {}
      if (erfNeu.length) B = await buch(store, nm);
      const E = await mitTest(store, T, nm, k, sk), j = nm === TST ? E.findIndex(x => x.n === "@" + nm) : i;
      return json({ ok: true, her, vorn, erfNeu, schwer: true, neu, ...spD(k, { d: dauerServer }), bestD: k === "memory" ? 0 : neu ? dauerServer : a.d || 0, best: neu ? s : a.s, platz: j + 1 || null, gegner: spGegner(E, j), bonus, ...(B ? { stand: B.reduce((x, e) => x + e.a, 0) } : {}) });
    }
    const w = spWoche(), bk = "x/spiel/" + w + "/" + k + "/" + nm; let alt = null; try { alt = JSON.parse((await store.get(bk)) || "null"); } catch (e) {}
    const schneller = k !== "memory" && alt && s === alt.s && dauerServer < (alt.d || 9e9);
    const besser = !alt || (k === "memory" ? s < alt.s : s > alt.s) || schneller;
    if (besser) await store.set(bk, JSON.stringify({ s, t: Date.now(), d: dauerServer }));
    const T = await spTop(store, w, k), platz = T.findIndex(x => x.n === "@" + nm) + 1;
    await store.set("x/spielletzt/" + nm, JSON.stringify({ k, seed: L.seed, s, d: dauerServer, t: Date.now() }));
    let duell = null;
    if (L.duell) { try { const D0 = JSON.parse((await store.get("x/duell/" + L.duell)) || "null"); if (D0) await store.set("x/duellmeld/" + D0.von + "/" + L.duell + "-" + nm, JSON.stringify({ k, n: "@" + nm, s, ...spD(k, { d: dauerServer }), von_s: D0.s, von_d: k !== "memory" && D0.d || 0, gewonnen: duellSieg(k, s, dauerServer, D0) })); } catch (e) {}
      const dk = "x/duellerg/" + L.duell + "/" + nm, a = await store.get(dk), [as, ad] = String(a).split("|").map(Number); if (a === null || duellSieg(k, s, dauerServer, { s: as, d: ad })) await store.set(dk, s + "|" + dauerServer); const I = await duellInfo(store, L.duell); if (I.ok) duell = { von: I.von, s: I.s, ...spD(k, I), mein: s, gewonnen: duellSieg(k, s, dauerServer, I) }; }
    const erfNeu = [];
    try { await store.set("x/spielt/" + nm + "/" + k, "1"); if ((await liste(store, "x/spielt/" + nm + "/")).length >= Object.keys(SPIELE).length && (await erfGib("ALLROUNDER"))) erfNeu.push("ALLROUNDER");
      const ak = "x/spielbest/" + nm + "/" + k, ab = await store.get(ak), aw = ab === null ? null : Number(ab);
      if (aw === null || (k === "memory" ? s < aw : s > aw)) { await store.set(ak, String(s)); if (aw !== null) { const rk = "x/rekorde/" + nm, rn = (Number(await store.get(rk)) || 0) + 1; await store.set(rk, String(rn)); if (rn >= 5 && (await erfGib("REKORD"))) erfNeu.push("REKORD"); } } } catch (e) {}
    try { if (duell && duell.gewonnen && (await erfGib("DUELLANT"))) erfNeu.push("DUELLANT"); } catch (e) {}
    try { if (duell && L.duell) { const D1 = JSON.parse((await store.get("x/duell/" + L.duell)) || "null"), gegner = D1 && D1.von;// 14.12.: Duell-Serie + Rache ist süß
      const ersterVersuch = (await store.get("x/duellzaehlt/" + nm + "/" + L.duell)) === null; await store.set("x/duellzaehlt/" + nm + "/" + L.duell, "1");
      if (ersterVersuch) { const sk = "x/duellserie/" + nm, sn = duell.gewonnen ? (Number(await store.get(sk)) || 0) + 1 : 0; await store.set(sk, String(sn)); if (sn >= 3 && (await erfGib("DUELLSERIE"))) erfNeu.push("DUELLSERIE"); }
      if (gegner) { if (duell.gewonnen) { if ((await store.get("x/duellverl/" + nm + "/" + gegner)) !== null && (await erfGib("RACHE"))) erfNeu.push("RACHE"); } else await store.set("x/duellverl/" + nm + "/" + gegner, "1"); if (duell.gewonnen) await store.set("x/duellverl/" + gegner + "/" + nm, "1"); } } } catch (e) {}// 1.12.: erstes gewonnenes Duell
    try { await forschDazu(store, nm, heute, 1, "spiel"); } catch (e) {}// 🔬 1 Punkt je beendetem Golden-Pearl-Spiel
    let her = false, vorn = false; try { if (besser && platz === 1) { const H = (await hofMeisseln(store)) || { s: {} }, h = await hofHer(store, H, k, w, T), r = (H.s[k] || []).find(hofWohnt); her = !!h && h.n === "@" + nm; vorn = her && !r; if (her && r && r.n !== "@" + nm && (await erfGib("KAMPFANSAGE"))) erfNeu.push("KAMPFANSAGE"); } } catch (e) {}
    const E = await mitTest(store, T, nm, k, bk), pl = nm === TST ? E.findIndex(x => x.n === "@" + nm) + 1 : platz;
    return json({ ok: true, neu: besser, erfNeu, ...spD(k, { d: dauerServer }), bestD: k === "memory" ? 0 : besser ? dauerServer : alt.d || 0, best: besser ? s : alt.s, platz: pl || null, duell, gegner: spGegner(E, pl - 1), her, vorn });
  }
  if (act === "neupaket") {
    const B0 = await buch(store, nm), P = await paketDa(B0); if (!P) return json({ ok: false, grund: "schon" }); if (Date.now() < P.ab) return json({ ok: false, grund: "zeit", ab: P.ab });
    const ok = await setze("neupaket", heute, 4), gut = ok && ticketVon(B0) < 2; if (gut) await setze("gutschein", heute, 0);/* mit Gold-Ticket fährt man schon kostenlos */ await store.delete("x/wpaket/" + nm).catch(() => {});
    const B = await buch(store, nm); return json({ ok, grund: ok ? null : "schon", betrag: ok ? 4 : 0, gutNeu: gut ? GUTF : 0, gut: gutRest(B), stand: B.reduce((s, e) => s + e.a, 0) });
  }
  if (act === "geschenk") {
    { const B0 = await buch(store, nm); if (await paketDa(B0)) return json({ ok: false, grund: "neu" }); if (B0.some(e => e.art === "neupaket" && e.id === heute)) return json({ ok: false, grund: "schon" }); }// erst das Willkommens-Paket, das Tagesgeschenk kommt am Tag danach
    const betrag = 1/* 23.12.: fest 1 statt 1–3 */, ok = await setze("geschenk", heute, betrag), B = await buch(store, nm);
    return json({ ok, grund: ok ? null : "schon", betrag: ok ? betrag : 0, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  // 👋 Anklopfen: 1× pro Tag bei einer fremden Hütte; der Bewohner sieht es beim nächsten Besuch
  // ❤️ Muschelpass liken: einmal je Pass (nochmal tippen = Like zurücknehmen); nie den eigenen
  if (act === "like" || act === "likeinfo") {
    const an = String(d.an || "").toLowerCase().replace(/^@/, "");
    if ((!BEWOHNER.has(an) && an !== "echter.alex") || an === nm) return json({ ok: false, grund: "wer" });// auch der Pass des Schöpfers kann geliked werden
    const k = "x/like/" + an + "/" + nm; let hab = !!(await store.get(k));
    if (act === "like") { if (hab) await store.delete(k); else await store.set(k, String(Date.now())); hab = !hab; }
    const erfNeu = []; if (act === "like" && hab) try { if (await store.get("x/like/" + nm + "/" + an)) { if (await erfFuer(store, nm, "GEGENLIEBE")) erfNeu.push("GEGENLIEBE"); if (BEWOHNER.has(an)) await erfMeld(store, an, "GEGENLIEBE"); } } catch (e) {}// 💞 beide Pässe gegenseitig geliked
    return json({ ok: true, erfNeu, hab, n: (await liste(store, "x/like/" + an + "/")).length });
  }
  if (act === "schenken") {// 🎁 14.12.: Muschel-Taler an einen Bewohner verschenken – 1× am Tag, 1, 5 oder 10 🐚
    const an = String(d.an || "").toLowerCase().replace(/^@/, ""), betrag = Math.floor(Number(d.betrag));
    if (!BEWOHNER.has(an) || an === nm) return json({ ok: false, grund: "wer" });
    if (![1, 5, 10].includes(betrag)) return json({ ok: false, grund: "betrag" });
    const beiNeu = istNeu(an), frei = !(await store.get("c/" + an));// 17.12.: auch an noch nicht verknüpfte Bewohner – die Muschel-Taler liegen bereit, bis sie verknüpfen
    const st = (await buch(store, nm)).reduce((s, e) => s + e.a, 0);
    if (st < betrag) return json({ ok: false, grund: "wenig" });
    if (!(await setze("schenken", heute, -betrag))) return json({ ok: false, grund: "heute" });
    if (beiNeu) try { await store.set("x/schenkneu/" + nm + "/" + heute, "1"); } catch (e) {}// für die Aufgabe „neuem Bewohner schenken“, falls das Abhaken nicht ankam
    await store.set("b/" + an + "/geschenk_in/" + heute + "-" + nm + "/" + betrag, String(Date.now()));
    await store.set("x/geschenkt/" + an + "/" + Date.now() + "-" + nm, JSON.stringify({ von: nm, m: betrag }));
    const erfNeu = []; try { if ((await buch(store, nm)).filter(e => e.art === "schenken").length >= 10 && (await erfGib("SPENDABEL"))) erfNeu.push("SPENDABEL"); if (await tausch(store, nm, an, heute)) erfNeu.push("TAUSCH"); if (!frei) await weckMerken(store, nm, an, heute); } catch (e) {}// 14.12.: „Spendabel“ – 10× verschenkt
    return json({ ok: true, stand: st - betrag, erfNeu, frei });
  }
  if (act === "klopf") {
    const an = String(d.an || "").toLowerCase().replace(/^@/, "");
    if (!BEWOHNER.has(an) || an === nm) return json({ ok: false, grund: "wer" });
    // 15.12.: bei jeder Hütte 1× am Tag anklopfen (höchstens 20 verschiedene pro Tag)
    const k = "x/klopft/" + nm + "/" + heute + "/" + an;
    const [schonK, alleK] = await Promise.all([store.get(k), liste(store, "x/klopft/" + nm + "/")]);// 27.12. (Tempo): Namen stehen im Schlüssel, nicht mehr einzeln nachlesen
    if (schonK) return json({ ok: false, grund: "heute" });
    if (alleK.filter(x => x.split("/")[3] === heute).length >= 20) return json({ ok: false, grund: "genug" });
    await Promise.all([store.set(k, an), store.set("x/klopfan/" + an + "/" + Date.now() + "-" + nm, "1")]);
    const verschieden = new Set([...alleK.map(x => x.split("/")[4]).filter(Boolean), an]);
    const kn = verschieden.size >= 20 && (await erfGib("KLOPF")) ? ["KLOPF"] : [];
    if (abcN(verschieden) >= 10 && (await erfGib("ABC"))) kn.push("ABC");// 1.1.2027: Buchstabensuppe
    try { const ander = checkNachbarn(nm, d.nb); if (ander.length && ander.every(x => verschieden.has(x)) && (await erfGib("NACHBARCHECK"))) kn.push("NACHBARCHECK"); } catch (e) {}
    const erfNeu = [...kn]; try {// 22.12.: Begrüßungskomitee, Gute Nachbarschaft, Weltenbummler
      if (istNeu(an)) { await store.set("x/gruss/" + an + "/" + nm, String(Date.now())); if (await erfFuer(store, nm, "BEGRUESS")) erfNeu.push("BEGRUESS"); }
      {// 👻 Ghosting: an 5 Tagen bei derselben Hütte geklopft, nie zurück
        if (await ghostN(store, nm, an) >= 5 && await erfFuer(store, nm, "GHOSTING")) erfNeu.push("GHOSTING"); }
      if (rundum(nm, d.um).includes(an) && await store.get("x/klopft/" + an + "/" + heute + "/" + nm)) { if (await erfFuer(store, nm, "GUTNACHBAR")) erfNeu.push("GUTNACHBAR"); await erfMeld(store, an, "GUTNACHBAR"); }
      if (INSEL[nm] != null && INSEL[an] != null && INSEL[an] !== INSEL[nm]) { const n = await bummlerN(store, nm, verschieden); for (const [z, id] of BUMMLER_ST) if (n >= z && await erfFuer(store, nm, id)) erfNeu.push(id); }
    } catch (e) {}
    return json({ ok: true, neu: [], erfNeu, begruesst: istNeu(an) });/* 24.12.: auch Klopf-Erfolge mit Pop-up statt nur kurzer Meldung */
  }
  // 💎 Premium-Shop einmal entsperrt → für immer offen
  if (act === "premium") { await store.set("x/premium/" + nm, String(Date.now())); return json({ ok: true }); }
  // 🔍 Detektiv: Muschelpässe von 50 verschiedenen Bewohnern angesehen
  if (act === "gesehen") {
    const an = String(d.an || "").toLowerCase().replace(/^@/, "");
    if (!BEWOHNER.has(an) || an === nm) return json({ ok: false });
    await store.set("x/gesehen/" + nm + "/" + an, "1");
    const n = (await liste(store, "x/gesehen/" + nm + "/")).length;
    const neu = n >= 50 && (await erfGib("DETEKTIV")) ? ["DETEKTIV"] : [];
    if (d.zw) try { const A = await ausruestungAlle(store); if (an !== "test.muschel" && gleichesOutfit(A[nm], A[an]) && (await erfGib("ZWILLING"))) neu.push("ZWILLING"); } catch (e) {}// 👯 25.12.: gleiches Shirt + gleiche Hose
    return json({ ok: true, n, neu });
  }
  // 🏃 Leg-Day: Strecke beim Erkunden (Meter); höchstens so viel, wie man seit der letzten Meldung schaffen kann (8 m/s)
  if (act === "strecke") {
    const sk = "x/strecke/" + nm, alt = JSON.parse((await store.get(sk)) || '{"m":0,"t":0}'), jetzt = Date.now();
    const dtS = Math.min(120, (jetzt - (alt.t || 0)) / 1000), m = Math.max(0, Math.min(Number(d.m) || 0, dtS * 8));
    if (dtS < 15) return json({ ok: false, m: alt.m });
    const neuM = alt.m + m; await store.set(sk, JSON.stringify({ m: neuM, t: jetzt }));
    const sn = neuM >= 42000 && (await erfGib("MARATHON")) ? ["MARATHON"] : []; sn.push(...await erkundErf());
    return json({ ok: true, m: Math.round(neuM), neu: sn });
  }
  // 🏟️ Volles Haus: Browser meldet alle 2 Min. „ich bin gerade beim Event“; 10 verschiedene Bewohner im selben 10-Minuten-Fenster → alle bekommen den Erfolg
  if (act === "evda") {
    const ev = String(d.ev || ""); if (nm === "test.muschel" || !BEWOHNER.has(nm) || !evAktiv(ev)) return json({ ok: false });
    const jetzt = Date.now(), b = Math.floor(jetzt / 3e5), pre = "x/evda/" + ev + "/", W = new Set([nm]);
    await store.set(pre + b + "/" + nm, "1");
    for (const k of await liste(store, pre)) { const [z, n] = k.slice(pre.length).split("/"); if (Number(z) >= b - 1) W.add(n); else await store.delete(k); }
    const erfNeu = [];
    if (W.size >= 10) { const hat = new Set((await liste(store, "x/vollhaus/")).map(k => k.slice(11)));
      await Promise.all([...W].filter(n => !hat.has(n)).map(async n => { if (n === nm) { if (await erfFuer(store, n, "VOLLHAUS")) erfNeu.push("VOLLHAUS"); } else await erfMeld(store, n, "VOLLHAUS"); await store.set("x/vollhaus/" + n, "1"); })); }
    const mk = "x/erfmeld/" + nm + "/VOLLHAUS"; if (await store.get(mk)) { await store.delete(mk); erfNeu.push("VOLLHAUS"); }// von einem anderen ausgelöst → gleich melden
    return json({ ok: true, da: W.size, erfNeu });
  }
  // 🧩 Sticker-Album: Ort besucht → Sticker (je Ort einmal)
  if (act === "sticker") {
    const id = String(d.id || ""); if (!STICKER.has(id) || id.startsWith("nv_")) return json({ ok: false });// nv_… gibt es nur über „natur“
    if (id === "advent" && !DEZEMBER()) return json({ ok: false, grund: "zeit" });
    if (id.startsWith("ev_")) {// Event-Sticker nur während des Events (Berliner Zeit)
      if (!evAktiv(id.slice(3))) return json({ ok: false, grund: "zeit" });
    }
    { const neuS = (await store.get("x/sticker/" + nm + "/" + id)) === null; await store.set("x/sticker/" + nm + "/" + id, String(Date.now())); if (neuS) try { await forschDazu(store, nm, heute, 2, "sticker"); } catch (e) {} }// 🔬 2 Punkte je neuem Sticker
    const stl = (await liste(store, "x/sticker/" + nm + "/")).map(k => k.split("/")[3]), neuE = [];
    {// 20.12.: Event-Erfolge
      const EV = { ev_quiz: "QUIZFUCHS", ev_sunset: "SUNSETFAN", ev_yoga: "STRANDYOGI", ev_turnier: "TURNIERGAST", ev_clubnacht: "NACHTSCHW" };
      if (EV[id] && await erfGib(EV[id])) neuE.push(EV[id]);
      if (EVENTPROFI_ST.every(k => stl.includes(k)) && await erfGib("EVENTPROFI")) neuE.push("EVENTPROFI");
    }
    return json({ ok: true, sticker: stl, neu: neuE });
  }
  if (act === "story") { // 20.11.: Muschelpass teilen = 1× pro Woche +10 🐚 aufs Konto (bis 3.12. zusätzlich +10 🐚 Inselkasse)
    const w = woche(heute), ok = await setze("story", w, 10);
    // 3.12.: keine +10 mehr für die Inselkasse – nur noch +10 🐚 aufs eigene Konto (weiterhin höchstens 1× pro Woche)
    return json({ ok, kasse: 0 });
  }
  // ⛵ Bootsfahrt zwischen den Anlegern: zu einer fremden Insel 2 🐚 (gehen in die Inselkasse), nach Hause kostenlos
  if (act === "boot") {
    const nach = Math.floor(Number(d.nach)), ab = INSEL_AB || [];
    if (nach === 98 && !DEZEMBER()) return json({ ok: false, grund: "insel" });// 98 = Winter-Herz (nur im Dezember)
    if (nach !== 99 && nach !== 98 && nach !== 97 && (!(nach >= 0) || nach >= ab.length || !(BEWOHNER.size > ab[nach]))) return json({ ok: false, grund: "insel" });// 99 = Sunken Pearl, 97 = Weltenbaum (immer erreichbar)
    const heim = INSEL && INSEL[nm] === nach, B = await buch(store, nm);
    const mitGut = !heim && nach !== 98 && gutRest(B) > 0, preis = heim || nach === 98 || mitGut ? 0 : 2 - ticketVon(B);// 🎄 Fahrt zum Winter-Herz ist geschenkt · 🎟️ Fähren-Ticket: Silber 1, Gold 0
    const stand = B.reduce((s, e) => s + e.a, 0);
    if (preis > stand) return json({ ok: false, grund: "muscheln", stand });
    if (preis) {
      const id = Date.now() + "-" + Math.random().toString(36).slice(2, 6);
      await store.set("b/" + nm + "/boot/" + id + "/" + (-preis), String(Date.now()));
      if (nm !== TST) await getStore({ name: "inselkasse", consistency: "strong" }).set("s/" + nm + "/" + id + "-boot/1", "1");/* 16.12.: genau 1 Muschel-Taler je bezahlter Fahrt geht in die Inselkasse – auch mit silbernem Fähren-Ticket (Gold: Fahrt kostenlos, nichts für die Kasse) */
    }
    if (mitGut) await store.set("b/" + nm + "/gutfahrt/" + Date.now() + "/0", String(Date.now()));
    // 1.12.: Erfolge „Boot Camp“ (10 Fahrten) und „Inselhüpfer“ (an einem Tag auf allen offenen Inseln – zählt künftige Inseln automatisch mit)
    const erfNeu = [];
    try {
      await store.set("x/fahrt/" + nm + "/" + Date.now(), String(nach));
      const fahrten = await liste(store, "x/fahrt/" + nm + "/");
      if (fahrten.length >= 10 && (await erfGib("SEEBAER"))) erfNeu.push("SEEBAER");
      if (fahrten.filter(k => tag(Number(k.split("/").pop())) === heute).length >= 5 && (await erfGib("PENDLER"))) erfNeu.push("PENDLER");// 1.12.: „Pendler“ – 5 Fahrten an einem Tag
      await store.set("x/inseltag/" + nm + "/" + heute + "/" + nach, "1");
      const da = new Set((await liste(store, "x/inseltag/" + nm + "/" + heute + "/")).map(k => Number(k.split("/").pop())));
      if (INSEL && INSEL[nm] != null) da.add(INSEL[nm]);
      const offen = [99, ...(DEZEMBER() ? [98] : []), ...ab.map((a, i) => i).filter(i => BEWOHNER.size > ab[i])];
      if (offen.every(i => da.has(i)) && (await erfGib("HUEPFER"))) erfNeu.push("HUEPFER");
    } catch (e) {}
    return json({ ok: true, preis, gut: gutRest(B) - (mitGut ? 1 : 0), stand: stand - preis + erfNeu.reduce((x, k) => x + erfTaler(k), 0), erfNeu });
  }
  if (act === "forschZeit") {
    // 🔬 Erkunden: 1 Punkt je 5 Minuten (der Browser meldet sich höchstens alle 5 Min.)
    const k = "x/fzeit/" + nm, last = Number(await store.get(k)) || 0;
    if (Date.now() - last < 280000) return json({ ok: false, grund: "zeit" });
    await store.set(k, String(Date.now()));
    return json({ ok: true, punkte: await forschDazu(store, nm, heute, 1, "zeit") });
  }
  // 🎯 Wochenziele: Stand + eigener Beitrag; mit abholen=1 werden fällige Belohnungen (diese und letzte Woche) gutgeschrieben
  if (act === "wochenziele") {
    const [S, B0] = await Promise.all([wzStand(store), buch(store, nm)]), ich = {}, gut = [];
    const hat = (pid, z) => B0.some(e => e.art === "wochenziel" && String(e.id) === pid + "-" + z.id) || gut.some(x => x.id === z.id && x.pid === pid);
    for (const [z, t] of S.Z) {
      const mein = t.pid && nm !== TST ? Number(await store.get("x/wz/" + t.pid + "/" + z.id + "/" + nm)) || 0 : 0, geschafft = (S.d[z.id] || {}).gesamt >= z.ziel;
      if (d.abholen && nm !== TST) {
        const pids = [[t.pid, mein, geschafft && t.nachher]];
        if (t.vorher) { const m = Number(await store.get("x/wz/" + t.vorher + "/" + z.id + "/" + nm)) || 0; if (m > 0 && !hat(t.vorher, z)) pids.push([t.vorher, m, ((await wzZaehlen(store, z, t.vorher)).gesamt >= z.ziel)]); }
        for (const [pid, m, ok] of pids) if (pid && m > 0 && ok && !hat(pid, z) && (await setze("wochenziel", pid + "-" + z.id, Number(z.belohnung) || 10))) gut.push({ id: z.id, pid, betrag: Number(z.belohnung) || 10 });
      }
      ich[z.id] = { ich: mein, abholbar: !!(mein > 0 && geschafft && t.nachher && !hat(t.pid, z)), abgeholt: !!(t.pid && hat(t.pid, z)) };
    }
    const B = gut.length ? await buch(store, nm) : B0;
    return json({ ok: true, lat: await latZahl(store), ziele: wzListe(S, ich), gut, stand: B.reduce((s, e) => s + e.a, 0) });
  }
  if (act === "forschung") {
    const [F, ich] = await Promise.all([forschStand(store, heute), nm === TST ? 0 : store.get("x/fpt/" + heute + "/" + nm)]);
    return json({ ok: true, gesamt: F.gesamt, stufen: FORSCH_STUFEN, top: F.top, forscher: F.forscher, max: FORSCH_MAX, ich: Number(ich) || 0 });
  }
  if (act === "koeder") {// 🪱 23.12.: Köder im Meerkauf (Preis siehe MEER), höchstens 3 je Sorte und Tag (ab 0 Uhr neu); der Vorrat im Inventar ist unbegrenzt
    const k = String(d.sorte || ""); if (!Object.hasOwn(KOEDER, k)) return json({ ok: false, grund: "sorte" });
    const pr = meerM(nm, k, heute); if (d.preis != null && +d.preis !== pr) return json({ ok: false, grund: "preis", markt: meerInfo(heute) });
    const n = await koederN(store, nm, k), B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    const kh = koederTag(B, heute); if (kh[k] >= KOEDER_MAX) return json({ ok: false, grund: "voll", stand, koederH: kh, koeder: await koederAlle(store, nm) });
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("koeder", heute + "-" + Date.now() + "-" + k, -pr))) return json({ ok: false, stand });
    await store.set("x/koeder/" + nm + "/" + k, String(n + 1));
    const erfNeu = await schnapp(k); return json({ ok: true, erfNeu, stand: stand - pr + (erfNeu.length ? ERFW_NEU.SCHNAEPP : 0), koederH: { ...kh, [k]: kh[k] + 1 }, koeder: await koederAlle(store, nm) });
  }
  if (act === "fortschritt") {// 📊 23.12.: genauer Zählerstand eines Stufen-Erfolgs, nur für das eigene Konto (Seite „Alle Erfolge“) – gleiche Zählweise wie bei der Vergabe
    const G = String(d.k || ""), viele = async p => (await liste(store, p)).length;
    const arten = async (p, i = 3) => new Set((await liste(store, p + nm + "/")).map(k => k.split("/")[i])), zahl = async k => Number(await store.get(k)) || 0, von = (L, H) => ({ n: L.filter(x => H.has(x)).length, z: L.length });
    const einmal = {// 23.12.: Erfolge mit einem Ziel; {n, z} = Ziel hängt von der Lage ab
      NEBELFAENGER: async () => von(NBFISCHE, await arten("x/fisch/")), MONDFAENGER: async () => von(VMFISCHE, await arten("x/fisch/")),
      MEISTERANGLER: async () => { const H = await arten("x/fisch/"), I = {}; for (const [id, [, i]] of Object.entries(FISCHE)) (I[i] = I[i] || []).push(id); return Object.values(I).map(L => von(L, H)).sort((a, b) => b.n / b.z - a.n / a.z)[0]; },
      SCHNAEPP: async () => { const H = await arten("x/schnapp/"); if ((await viele("b/" + nm + "/regal/"))) H.add("regal"); if (Number((await store.get("x/retter/" + nm)) || 0) > 0) H.add("retter"); return von(Object.keys(MEER), H); },
      GUTNACHBAR: async () => {// früher schon am selben Tag gegenseitig geklopft → nachtragen (beide)
        const R = new Set(rundum(nm, d.um)); if (!R.size) return null; let n = 0;
        for (const k of await liste(store, "x/klopft/" + nm + "/")) { const [, , , t, an] = k.split("/"); if (an && R.has(an) && await store.get("x/klopft/" + an + "/" + t + "/" + nm)) { n = 1; await erfMeld(store, an, "GUTNACHBAR"); break; } }
        return n; },
      KLEINGELD: () => viele("b/" + nm + "/shell/"),
      MOEWE: () => viele("x/moewe/" + nm + "/"), DRACHE: () => viele("x/drache/" + nm + "/"),
      REGPROFI: () => viele("x/regattaw/" + nm + "/"), SCHMETT5: async () => (await arten("x/schmett/")).size, SEEBAER: () => viele("x/fahrt/" + nm + "/"),
      PENDLER: async () => (await liste(store, "x/fahrt/" + nm + "/")).filter(k => tag(Number(k.split("/").pop())) === heute).length,
      HUEPFER: async () => { const da = new Set((await liste(store, "x/inseltag/" + nm + "/" + heute + "/")).map(k => Number(k.split("/").pop()))); if (INSEL && INSEL[nm] != null) da.add(INSEL[nm]); const ab = INSEL_AB || []; return von([99, ...(DEZEMBER() ? [98] : []), ...ab.map((a, i) => i).filter(i => BEWOHNER.size > ab[i])], da); },
      FREUND: async () => -(await buch(store, nm)).filter(e => e.art === "spende").reduce((q, e) => q + e.a, 0), GROSSHERZ: () => einmal.FREUND(),
      TYPWECHSEL: () => viele("x/frisurtrug/" + nm + "/"), STIEFEL: async () => stiefelN(await buch(store, nm)), DUELLSERIE: () => zahl("x/duellserie/" + nm), KLUG: () => zahl("x/fstreak/" + nm), REKORD: () => zahl("x/rekorde/" + nm),
      FREUNDE: async () => Math.max(0, ...(await freundSerien(store, nm, heute)).map(f => f.tage)),
      ANGELMARA: async () => (await buch(store, nm)).filter(e => e.art === "angeln").length, SPENDABEL: async () => (await buch(store, nm)).filter(e => e.art === "schenken").length, REGENBOGEN: async () => (await buch(store, nm)).filter(e => e.art === "regenbogen").length,
      PETRI: async () => { const B = await buch(store, nm); return { n: ANGELSTELLEN.filter(i => B.some(e => e.art === "angeln" && e.id.startsWith(heute + "-" + i + "_"))).length, z: ANGELSTELLEN.length }; },
      TORTENFAN: async () => new Set((await liste(store, "x/gebacken/" + nm + "/")).map(k => k.split("-").pop())).size,
      LABORRATTE: async () => { const T = await arten("x/fday/"); let n = 0, t = T.has(heute) ? heute : gestern(heute); while (T.has(t) && n < 400) { n++; t = gestern(t); } return n; },
      NACHBARCHECK: async () => { const g = checkNachbarn(nm, d.nb); if (!g.length) return null; return von(g, new Set(await Promise.all((await liste(store, "x/klopft/" + nm + "/")).map(k => store.get(k))))); },
      GHOSTING: async () => ({ n: Math.min(5, await ghostN(store, nm)), z: 5 }),
      ABC: async () => abcN(await arten("x/klopft/", 4)),
      KLOPF: async () => new Set(await Promise.all((await liste(store, "x/klopft/" + nm + "/")).map(k => store.get(k)))).size,
      EVENTPROFI: async () => von(EVENTPROFI_ST, await arten("x/sticker/")), WETTERNERD: async () => von(["sonne", "regen", "sturm", "gewitter"], await arten("x/wetter/")),
      ALLROUNDER: async () => ({ n: await viele("x/spielt/" + nm + "/"), z: Object.keys(SPIELE).length }), STURM: () => viele("x/treibgut/" + nm + "/" + heute + "/"),
      HERZ: () => viele("x/like/" + nm + "/"), DETEKTIV: () => viele("x/gesehen/" + nm + "/"), FORSCHALL: () => viele("x/fq/" + nm + "/"),
    };
    const F = { ...einmal,
      ZOO: async () => tiereN(await buch(store, nm)),
      MARATHON: async () => Math.floor((JSON.parse((await store.get("x/strecke/" + nm)) || "{}").m || 0) / 100) / 10,// 🏃 km, eine Nachkommastelle
      FINDER: () => geloest(store, nm),
      PATE: () => viele("x/pate/" + nm + "/"), STARTHILFE: () => viele("x/starthilfe-von/" + nm + "/"), BOTSCHAFTER: () => viele("b/" + nm + "/einladung/"),
      GIESSER: () => viele("x/giesstage/" + nm + "/"), GEBBOTE: () => viele("x/paketlog/" + nm + "/"), BAECKER: () => viele("x/gebacken/" + nm + "/"),
      GYMRAT: async () => new Set((await buch(store, nm)).filter(e => e.art === "shake").map(e => e.id.slice(0, 10))).size,
      SHOPPER: async () => Math.max(0, -(await buch(store, nm)).filter(e => e.art === "kauf").reduce((s, e) => s + e.a, 0)),
      AUFG: async () => (await buch(store, nm)).filter(e => e.art === "quest").length,
      BUMMLER: () => bummlerN(store, nm),
      TAG: async () => { const s = await serie(await buch(store, nm)), T = s.tage; let n = 0, t = T.has(heute) ? heute : gestern(heute); while ((T.has(t) || s.gerettet.has(t)) && n < 400) { if (T.has(t)) n++; t = gestern(t); } return n; },
    };
    if (!Object.hasOwn(F, G)) return json({ ok: false });
    const hat = [...new Set((await liste(getStore("erfolge"), "e/" + nm + "/")).map(k => k.split("/")[2]))].filter(k => k === G || (!Object.hasOwn(einmal, G) || G === "FREUNDE") && new RegExp("^" + G + "\\d+$").test(k));
    const w = await F[G](); if (w === null) return json({ ok: true, ohne: true, hat });
    const R = typeof w === "object" ? w : { n: w };
    // Ziel erreicht, aber der Erfolg fehlt noch (z. B. Zählung später angepasst) → jetzt vergeben, Pop-up beim nächsten Besuch
    const Z1 = { KLEINGELD: KLEING_ZIEL, GUTNACHBAR: 1, STIEFEL: 5, MOEWE: 5, DRACHE: 5, REGPROFI: 10, SCHMETT5: 5, SEEBAER: 10, PENDLER: 5, FREUND: 100, GROSSHERZ: 500, TYPWECHSEL: 5, DUELLSERIE: 3, KLUG: 10, REKORD: 5, ANGELMARA: 100, SPENDABEL: 10, REGENBOGEN: 3, TORTENFAN: 3, LABORRATTE: 7, KLOPF: 20, ABC: 10, STURM: 5, HERZ: 25, DETEKTIV: 50, FORSCHALL: 9 };
    for (const [z, id] of G === "BUMMLER" ? BUMMLER_ST : Object.hasOwn(einmal, G) && (R.z || Z1[G]) ? [[R.z || Z1[G], G]] : []) if (R.n >= z && !hat.includes(id)) { try { await erfMeld(store, nm, id); } catch (e) {} hat.push(id); }
    return json({ ok: true, ...R, hat });
  }
  if (act === "retter") {// 🛟 23.12.: Serien-Retter (Preis siehe MEER), man besitzt höchstens 1; erst wenn er eingesprungen ist, gibt es sofort wieder einen
    const pr = meerM(nm, "retter", heute); if (d.preis != null && +d.preis !== pr) return json({ ok: false, grund: "preis", markt: meerInfo(heute) });
    const B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    if (Number((await store.get("x/retter/" + nm)) || 0) > 0) return json({ ok: false, grund: "voll", stand, retter: 1 });
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("retter", heute + "-nr" + (B.filter(e => e.art === "retter").length + 1), -pr))) return json({ ok: false, stand });
    await store.set("x/retter/" + nm, "1");
    const erfNeu = await schnapp("retter"); return json({ ok: true, erfNeu, stand: stand - pr + (erfNeu.length ? ERFW_NEU.SCHNAEPP : 0), retter: 1 });
  }
  if (act === "regal") {// 🍪 23.12.: Keksregal (einmalig, Preis siehe MEER): Vorratskammer 4 statt 3 Plätze
    const pr = meerM(nm, "regal", heute); if (d.preis != null && +d.preis !== pr) return json({ ok: false, grund: "preis", markt: meerInfo(heute) });
    const B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    if (B.some(e => e.art === "regal")) return json({ ok: false, grund: "schon", stand });
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("regal", "keks", -pr))) return json({ ok: false, grund: "schon", stand });
    const erfNeu = await schnapp("regal"); return json({ ok: true, erfNeu, stand: stand - pr + (erfNeu.length ? ERFW_NEU.SCHNAEPP : 0), o: await ofenInfo(store, nm) });
  }
  if (act === "schatzkarte") {// 🗺️ Karte am Lagerfeuer aufgehoben (Buchung mit 0, erscheint nicht im Kontoauszug)
    const id = String(d.id || ""); if (!Object.hasOwn(SCHAETZE, id)) return json({ ok: false, grund: "schatz" });
    await setze("schatzkarte", id, 0); return json({ ok: true, schatz: schatzVon(await buch(store, nm)) });
  }
  if (act === "schatzgraben") {// nur mit Karte, Schaufel und genau am Punkt; je Schatz und Person einmal
    const id = String(d.id || ""), z = Object.hasOwn(SCHAETZE, id) ? SCHAETZE[id] : null; if (!z) return json({ ok: false, grund: "schatz" });
    const B = await buch(store, nm), S = schatzVon(B);
    if (S.fund.includes(id)) return json({ ok: false, grund: "schon", schatz: S });
    if (!S.karte.includes(id)) return json({ ok: false, grund: "karte" });
    if (!B.some(e => e.art === "schaufel")) return json({ ok: false, grund: "schaufel" });
    if (!(Math.hypot(Number(d.x) - z.x, Number(d.y) - z.y) < 4)) return json({ ok: false, grund: "ort" });
    if (!(await setze("schatz", id, z.taler))) return json({ ok: false, grund: "schon", schatz: schatzVon(await buch(store, nm)) });
    const hab = besitz(B); for (const [n, it] of SCHATZ_LOHN) if (S.fund.length + 1 >= n && !hab.includes(it)) await setze("kauf", heute + "-" + it, 0);
    // Platz noch leer → gleich anlegen; sonst fragt der Browser
    const aus = JSON.parse((await store.get("a/" + nm)) || "{}"), auto = [];
    for (const [n, it] of SCHATZ_LOHN) { const sl = SHOP.items[it][1]; if (S.fund.length + 1 >= n && !hab.includes(it) && !aus[sl]) { aus[sl] = it; auto.push(sl); } }
    if (auto.length) { await store.set("a/" + nm, JSON.stringify(aus)); const alle = await ausruestungAlle(store); alle[nm] = aus; await store.set("x/ausruestung", JSON.stringify(alle)); }
    const erfNeu = (await erfGib("SCHATZ")) ? ["SCHATZ"] : [], B2 = await buch(store, nm);
    return json({ ok: true, taler: z.taler, erfNeu, aus, auto, stand: B2.reduce((s, e) => s + e.a, 0), inv: besitz(B2), schatz: schatzVon(B2) });
  }
  if (act === "schaufel") {// 24.12.: Schaufel im Meerkauf, einmalig 5 Muschel-Taler; liegt nur im Inventar (nicht einsetzbar, nicht verkäuflich)
    const B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    if (B.some(e => e.art === "schaufel")) return json({ ok: false, grund: "schon", stand, schaufel: 1 });
    const pr = mitP(nm, "Meerkauf", 5);
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("schaufel", "schaufel", -pr))) return json({ ok: false, grund: "schon", stand, schaufel: 1 });
    return json({ ok: true, stand: stand - pr, schaufel: 1 });
  }
  if (act === "ticket") {// 🎟️ 23.12.: Fähren-Ticket im Meerkauf, einmalig und für immer: Silber 60 (jede Fahrt 1), Gold 130 (alle Fahrten kostenlos; mit Silber nur noch 70)
    const B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0), hat = ticketVon(B), gold = d.sorte === "gold", preis = tickM(nm, gold ? (hat === 1 ? "goldS" : "gold") : "silber", heute);
    if (hat >= (gold ? 2 : 1)) return json({ ok: false, grund: "schon", stand, ticket: hat });
    if (Number(d.preis) !== preis) return json({ ok: false, grund: "preis", stand, ticket: hat, markt: meerInfo(heute) });
    if (stand < preis) return json({ ok: false, grund: "geld", stand, ticket: hat });
    if (!(await setze("ticket", gold ? "gold" : "silber", -preis))) return json({ ok: false, grund: "schon", stand, ticket: ticketVon(await buch(store, nm)) });
    return json({ ok: true, stand: stand - preis, ticket: gold ? 2 : 1 });
  }
  if (act === "tunen") {// 🔧 25.12.: Tuning in der Moped-Werkstatt: je Fahrzeug einmal, dauerhaft 50 % schneller
    const fz = String(d.fz || ""), B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0), T = tuneVon(B);
    if (fz !== "start" && !((SHOP.items[fz] || [])[0] === "fahrzeug" && besitz(B).includes(fz))) return json({ ok: false, grund: "fahrzeug", stand });
    const st = (T[fz] || 0) + 1;
    if (st > 1 || Number(d.stufe) !== st) return json({ ok: false, grund: "schon", tune: T, stand });
    const pr = mitP(nm, "Werkstatt", TUNPREIS[st]);
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("tuning", fz + "." + st, -pr))) return json({ ok: false, stand });
    return json({ ok: true, stand: stand - pr, tune: { ...T, [fz]: st } });
  }
  if (act === "passGesehen") { await store.set("x/passda/" + nm, "1"); return json({ ok: true }); }// 26.12.: Starter-Schritt „Schau dir deinen Muschelpass an“
  if (act === "cappyFrage") {
    await store.set("x/cpfrage/" + nm, "1");
    // 🔬 28.12. (Alex): jede selbst getippte Frage = 1 Forschungspunkt (statt Fährfahrt; Tagesgrenze wie immer, höchstens alle 3 Sek.). Der Text wird nie mitgeschickt
    if (d.getippt === 1 && Date.now() - (CPFZ.get(nm) || 0) > 3000) { CPFZ.set(nm, Date.now()); if (CPFZ.size > 3000) CPFZ.clear(); try { await forschDazu(store, nm, heute, 1, "cappy"); } catch (e) {} }
    return json({ ok: true });
  }// 25.12.: Starter-Schritt „Frag Cappy etwas“ (ersetzt „Weltenbaum gießen“; wer bis 25.12. gegossen hat, behält den Haken) – nur dass gefragt wurde, nicht was
  if (act === "cappy") {// 🤍 25.12.: Cappy im Chat glücklich gemacht (das Wort wird nirgends im Spiel verraten): genau einmal je Spieler 1 Taler und der Erfolg „Cappys Liebling“. Der Text wird nur geprüft, nicht gespeichert
    if (!/melon|\u{1F349}|\u{1F348}/iu.test(String(d.t || "").slice(0, 200))) return json({ ok: false, grund: "text" });
    const ok = await setze("cappy", "cappy", 1), erfNeu = [];
    if (ok && await erfFuer(store, nm, "CAPPYGLUECK")) erfNeu.push("CAPPYGLUECK");
    const B = await buch(store, nm);
    return json({ ok, grund: ok ? null : "schon", betrag: ok ? 1 : 0, stand: B.reduce((s, e) => s + e.a, 0), erfNeu });
  }
  if (act === "shake") {// 🥤 22.12.: Shake an der Gymbar: 3 Muschel-Taler, 24 h zu Fuß 20 % schneller; Erfolg „Gym-Rat“ in Stufen 1/3/5/8/10 Tage
    const bis0 = Number((await store.get("x/shake/" + nm)) || 0), B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    if (bis0 > Date.now()) return json({ ok: false, grund: "schon", bis: bis0, stand });
    const pr = mitP(nm, "Bizeps-Bucht", 3);
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (!(await setze("shake", heute + "-" + Date.now(), -pr))) return json({ ok: false, stand });
    const bis = Date.now() + 864e5; await store.set("x/shake/" + nm, String(bis));
    const B1 = await buch(store, nm), neu = [], tage = new Set(B1.filter(e => e.art === "shake").map(e => e.id.slice(0, 10)));
    for (const g of [1, 3, 5, 8, 10]) if (tage.size >= g && (await erfGib("GYMRAT" + g))) neu.push("GYMRAT" + g);// Stufen nach Tagen
    return json({ ok: true, bis, stand: B1.reduce((s, e) => s + e.a, 0), neu });
  }
  if (act === "spende") {
    const a = Math.floor(Number(d.betrag));
    const B = await buch(store, nm), stand = B.reduce((s, e) => s + e.a, 0);
    if (!(a >= 1) || a > stand) return json({ ok: false, fehler: "Betrag", stand });
    // 26.11.: Spende gezielt für ein Bauprojekt („ziel“ = Bauplatz-Schlüssel, z. B. 1_2_-3) – Kennung endet dann auf „-Z<ziel>“
    const ziel = /^[0-9]_-?[0-9]{1,2}_-?[0-9]{1,2}$/.test(String(d.ziel || "")) ? String(d.ziel) : "";
    const id = Date.now() + "-" + Math.random().toString(36).slice(2, 8) + (ziel ? "-Z" + ziel : "");
    await store.set("b/" + nm + "/spende/" + id + "/" + (-a), String(Date.now()));
    if (nm !== TST) await getStore({ name: "inselkasse", consistency: "strong" }).set("s/" + nm + "/" + id + "/" + a, "1");
    try { await forschDazu(store, nm, heute, a / 10, "spende"); } catch (e) {}// 🔬 1 Punkt je 10 gespendete Muschel-Taler
    // Erfolg „Inselfreund“ ab insgesamt 100 gespendeten Muschel-Taler
    const gesp = -B.filter(e => e.art === "spende").reduce((s, e) => s + e.a, 0) + a;
    let freund = false;
    if (gesp >= 100) {
      const es = getStore("erfolge"), pre = "e/" + nm + "/FREUND/";
      if (!(await es.list({ prefix: pre })).blobs.length) { await es.set(pre + Date.now(), "1"); freund = true; await setze("erf", "FREUND", 10); }
    }
    const erfNeu = gesp >= 500 && (await erfGib("GROSSHERZ")) ? ["GROSSHERZ"] : [];// 1.12.: „Großes Herz“ ab 500 gespendeten Muschel-Taler
    return json({ ok: true, stand: stand - a + (freund ? 10 : 0) + erfNeu.reduce((x, k) => x + erfTaler(k), 0), gespendet: gesp, freund, erfNeu });
  }
  // 🎁 Winter-Herz (Dezember): 1× pro Tag ein leuchtendes Geschenk unter dem Baum – an ungeraden Tagen das nächste Stück Weihnachts-Deko (solange nicht alle da sind), sonst Muschel-Taler (5, jeden 7. Tag 10). Kein Zufall.
  if (act === "advgeschenk") {
    if (!DEZEMBER()) return json({ ok: false, grund: "zeit" });
    const B = await buch(store, nm);
    if (B.some(e => e.art === "advgeschenk" && e.id === heute)) return json({ ok: false, grund: "schon" });
    const XMAS = ["xmas_schneemann", "xmas_eiskristall", "xmas_eislaterne", "xmas_schneekugel", "xmas_schlitten", "xmas_pinguin", "xmas_winterkiefer", "xmas_kakao"];// 28.12. (Alex): 8 neue Winter-Stücke statt der Weihnachts-Deko; schon geschenkte alte Stücke bleiben im Inventar
    const tagD = Number(String(heute).slice(8, 10)) || 1, naechst = XMAS.find(id => !besitz(B).includes(id));
    const item = tagD % 2 === 1 && naechst ? naechst : null, betrag = item ? 0 : (tagD % 7 === 0 ? 10 : 5);
    if (!(await setze("advgeschenk", heute, betrag))) return json({ ok: false, grund: "schon" });
    if (item) await store.set("b/" + nm + "/kauf/" + heute + "-" + item + "/0", String(Date.now()));
    const B2 = await buch(store, nm);
    return json({ ok: true, item, betrag, stand: B2.reduce((x, e) => x + e.a, 0), inv: besitz(B2) });
  }
  if (act === "kauf") {
    const id = String(d.id || ""), it = SHOP.items[id];
    if (!it) return json({ ok: false, grund: "item" });
    if (SCHILD_FEST.has(id)) return json({ ok: false, grund: "angebot" });// 🌅 nur durch den Starter-Pfad, 🎄 nur durch den Geheimcode
    if (it[0] === "tier" && !tierheimOffen()) return json({ ok: false, grund: "angebot" });// Tiere nur im Tierheim
    if (it[4]) return json({ ok: false, grund: "angebot" });// 17.12.: Echtgeld-Sonderangebote nie mit Muschel-Taler (nur über Stripe)
    const [L, B] = await Promise.all([it[0] === "tier" ? tierAngebot(store, heute) : (it[0] === "frisur" || it[0] === "mode") ? Promise.resolve([id]) : angebot(store, heute), buch(store, nm)]);// 💇 Frisuren und 👗 Mode: alle immer vor Ort kaufbar// gleichzeitig laden (schneller)
    if (!L.includes(id)) return json({ ok: false, grund: "angebot" });
    const stand = B.reduce((s, e) => s + e.a, 0);
    if (besitz(B).includes(id)) return json({ ok: false, grund: "schon", stand });
    const pr = mitP(nm, RABORT[it[0]], it[3]);
    if (stand < pr) return json({ ok: false, grund: "geld", stand });
    if (it[2] === 10) {// Einzigartig: nur der erste Käufer bekommt es
      const ek = "x/einzig/" + id; if (await store.get(ek)) return json({ ok: false, grund: "weg", stand });
      await store.set(ek, nm); await new Promise(r => setTimeout(r, 300));
      if ((await store.get(ek)) !== nm) return json({ ok: false, grund: "weg", stand });
    }
    await store.set("b/" + nm + "/kauf/" + heute + "-" + id + "/" + (-pr), String(Date.now()));
    const erfNeu = it[0] === "tier" && (await erfGib("TIERFREUND")) ? ["TIERFREUND"] : [];
    if (it[2] === 9 && (await erfGib("KOSMOS"))) erfNeu.push("KOSMOS");// 🌠 27.12.: erster kosmischer Gegenstand
    if (it[0] === "tier") for (const [z, k] of ZOO) if (new Set([...B.filter(e => e.art === "kauf").map(e => e.id.slice(11)).filter(x => x.startsWith("tier_")), id]).size >= z && (await erfGib(k))) erfNeu.push(k);// 🐾 „Kleiner Zoo“
    /* 16.12.: Erfolge „Muschel-Shopper I–V“ – insgesamt 100/500/1.000/2.500/5.000 🐚 im Shop ausgegeben */
    try { const ausg = pr - B.filter(e => e.art === "kauf").reduce((s2, e) => s2 + e.a, 0); for (const [g, k] of [[100, "SHOPPER1"], [500, "SHOPPER2"], [1000, "SHOPPER3"], [2500, "SHOPPER4"], [5000, "SHOPPER5"]]) if (ausg >= g && (await erfGib(k))) erfNeu.push(k); } catch (e) {}
    return json({ ok: true, erfNeu, stand: stand - pr + erfNeu.reduce((s2, k) => s2 + (erfTaler(k)), 0), inv: [...besitz(B), id] });
  }
  if (act === "itemverkauf") {// 💰 19.12.: Gegenstand im Inventar verkaufen = 20 % vom Kaufpreis aufs Konto, zählt nicht für die Rangliste
    const id = String(d.id || ""), it = SHOP.items[id];
    if (SCHILD_FEST.has(id)) return json({ ok: false, grund: "item" });// 🌅 🎄 Erinnerungsstücke, nicht verkaufbar
    if (!it || it[2] === 10 || it[4]) return json({ ok: false, grund: "item" });
    const B = await buch(store, nm), gek = B.filter(e => e.art === "kauf" && e.id.slice(11) === id).sort((x, y) => (x.id < y.id ? -1 : 1));
    const ver = B.filter(e => e.art === "verkauf" && e.id.slice(14) === id).length;
    if (gek.length <= ver) return json({ ok: false, grund: "nicht" });
    const bez0 = -gek[ver].a, bezahlt = RABORT[it[0]] && bez0 === rab10(it[3]) ? it[3] : bez0/* mit Mitarbeiter-Rabatt gekauft: trotzdem 20 % vom normalen Preis, wie angezeigt */, erloes = Math.floor(bezahlt * 0.2);
    if (!(bezahlt > 0) || erloes < 1) return json({ ok: false, grund: "item" });
    await store.set("b/" + nm + "/verkauf/" + Date.now() + "-" + id + "/" + erloes, String(Date.now()));
    const a = JSON.parse((await store.get("a/" + nm)) || "{}");
    if (a[it[1]] === id) { delete a[it[1]]; await store.set("a/" + nm, JSON.stringify(a)); }
    const stand = B.reduce((s2, e) => s2 + e.a, 0) + erloes;
    return json({ ok: true, erloes, stand, inv: besitz([...B, { art: "verkauf", id: "0000000000000-" + id, a: erloes }]), aus: a });
  }
  if (act === "einmal") {// 👀 23.12.: einmalige Fenster (Insel-Willkommen, Job) je Spieler merken – gilt auf jedem Gerät
    const k = String(d.k || ""); if (!/^(iw|job|news|mit|cp):[^<>"\/\\]{1,60}$/.test(k)) return json({ ok: false });
    const L = await gesehenVon(store, nm); if (!L.includes(k)) await store.set("x/einmal/" + nm, JSON.stringify([...L, k].slice(-40)));
    return json({ ok: true });
  }
  if (act === "insel") {// 21.12.: Umzugs-Pop-up – merkt sich die letzte bekannte Insel; meldet, wenn sie sich geändert hat
    const neu = String(d.i || "").slice(0, 30); if (!neu) return json({ ok: false });
    const k = "x/inselstand/" + nm; let alt = await store.get(k); if (!alt && UMZUG[nm]) alt = UMZUG[nm];
    if (alt !== neu) await store.set(k, neu);
    return json({ ok: true, alt: alt && alt !== neu ? alt : null });
  }
  if (act === "figur") {// 26.12.: Geschlecht der Figur, genau 1× änderbar
    const g = ["f", "m", "d"].includes(d.g) ? d.g : ""; if (!g) return json({ ok: false, grund: "wert" });
    const k1 = "x/figur/" + nm, schon = await store.get(k1); if (schon && schon !== g) return json({ ok: false, grund: "schon", g: schon });
    if (!schon) await store.set(k1, g);
    for (let v = 0; v < 4; v++) {// wie bei der Hautfarbe: nach dem Schreiben prüfen
      let G = {}; try { G = JSON.parse((await store.get("x/figuren")) || "{}"); } catch (e) {}
      if (G[nm] === g) break;
      G[nm] = g; await store.set("x/figuren", JSON.stringify(G));
      await new Promise(r => setTimeout(r, 60 + Math.random() * 120));
    }
    return json({ ok: true, g });
  }
  if (act === "haut") {// 🎨 21.12.: eigene Hautfarbe (0–7, -1 = wie bisher/Zufall); öffentlich, damit andere sie sehen
    const ix = Math.floor(Number(d.haut)); if (!(ix >= -1 && ix <= 7)) return json({ ok: false, grund: "wert" }); let hautNeu = false;
    for (let v = 0; v < 4; v++) {// nach dem Schreiben prüfen: speichern zwei Leute gleichzeitig, geht sonst eine Wahl verloren
      let G = {}; try { G = JSON.parse((await store.get("x/hauttoene")) || "{}"); } catch (e) {}
      if (v && (ix < 0 ? !(nm in G) : G[nm] === ix)) break;
      if (!v) hautNeu = ix >= 0 && G[nm] !== ix;
      if (ix < 0) delete G[nm]; else G[nm] = ix;
      await store.set("x/hauttoene", JSON.stringify(G));
      await new Promise(r => setTimeout(r, 60 + Math.random() * 120));
    }
    const erfNeu = []; try { if (hautNeu && await undercover(store, nm, "haut")) erfNeu.push("UNDERCOVER"); } catch (e) {}
    return json({ ok: true, haut: ix, erfNeu });
  }
  // 🔎 28.12. (Alex): Vermissten-Brett – Anzeige annehmen/abgeben, eigene Anzeigen, Fenster nach der Rückkehr
  if (act === "vermisst") return json({ ok: true, mein: await meine(store, nm), n: await geloest(store, nm) });
  if (act === "vermAn" || act === "vermAb") { const n = String(d.n || "").toLowerCase().replace(/^@/, ""); if (nm === TST) return json({ ok: false, grund: "test" }); if (!BEWOHNER.has(n)) return json({ ok: false, grund: "weg" }); return json(await (act === "vermAn" ? annehmen : abgeben)(store, nm, n)); }
  if (act === "vermDa") return json({ ok: true, von: await gewaehlt(store, getStore("erfolge"), nm, String(d.von || "").toLowerCase().replace(/^@/, "")) });
  if (act === "vermOk") { for (const k of await liste(store, "x/vermneu/" + nm + "/")) await store.delete(k); return json({ ok: true }); }
  if (act === "ideeda") { if (!IDEENGEBER.includes(nm)) return json({ ok: false }); await store.set("x/ideeda/" + nm, String(Date.now())); return json({ ok: true }); }// 💡 Danke-Fenster gesehen
  if (act === "haustierda") {// 🐾 Fenster „ist eingezogen“ gesehen
    const k = "x/eigentier/" + String(d.id || ""); if (!HAUSTIERE.some(h => h[0] === d.id)) return json({ ok: false });
    let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (!v || !besitz(await buch(store, nm)).includes(d.id)) return json({ ok: false });
    if (v.neu) await store.set(k, JSON.stringify({ ...v, neu: 0 })); return json({ ok: true });
  }
  if (act === "tiername") {// 🐾 20.12.: Spitzname für ein gekauftes Haustier (mit Schimpfwortfilter)
    const id = String(d.id || ""); if (!SHOP.items[id] || SHOP.items[id][0] !== "tier" || !besitz(await buch(store, nm)).includes(id)) return json({ ok: false, grund: "item" });
    const name = String(d.tname || "").normalize("NFC").replace(/\s+/g, " ").trim();
    const tk = "x/tname/" + nm; let T0 = {}; try { T0 = JSON.parse((await store.get(tk)) || "{}"); } catch (e) {}
    const pub = async () => { let G = {}; try { G = JSON.parse((await store.get("x/tnamen")) || "{}"); } catch (e) {} if (Object.keys(T0).length) G[nm] = T0; else delete G[nm]; await store.set("x/tnamen", JSON.stringify(G)); };// öffentlich: andere sehen den Namen beim Haustier von Passanten
    if (!name) { delete T0[id]; await store.set(tk, JSON.stringify(T0)); await pub(); return json({ ok: true, name: "" }); }
    if (name.length > 16 || !/^[\p{L}\p{N} .'\-!?]+$/u.test(name)) return json({ ok: false, grund: "zeichen" });
    if (unerlaubt(name)) return json({ ok: false, grund: "wort" });
    T0[id] = name; await store.set(tk, JSON.stringify(T0)); await pub(); return json({ ok: true, name });
  }
  if (act === "anlegen") {
    // Slot belegen (id) oder leeren (id = null); nur eigene Items
    const slot = String(d.slot || ""), id = d.id ? String(d.id) : null;
    if (slot === "xmas" && id && !XMASZEIT()) return json({ ok: false, grund: "zeit" });// 🎄 Weihnachts-Platz nur 1.12.–6.1.
    if (!Object.values(SHOP.items).some(v => v[1] === slot)) return json({ ok: false });
    if (id && (!SHOP.items[id] || SHOP.items[id][1] !== slot || !besitz(await buch(store, nm)).includes(id))) return json({ ok: false });
    const a = JSON.parse((await store.get("a/" + nm)) || "{}"), vorher = a[slot] || null;
    if (id) a[slot] = id; else delete a[slot];
    if (slot === "hose" && id && KLEID(a.shirt)) delete a.shirt;// Unterteil anziehen = Kleid aus
    await store.set("a/" + nm, JSON.stringify(a));
    const alle = await ausruestungAlle(store);
    if (Object.keys(a).length) alle[nm] = a; else delete alle[nm];
    await store.set("x/ausruestung", JSON.stringify(alle));
    const erfNeu = [];// 14.12.: „Glow-Up“ – 5 verschiedene Frisuren getragen
    try { if (id && SHOP.items[id][0] === "frisur") { await store.set("x/frisurtrug/" + nm + "/" + id, "1"); if ((await liste(store, "x/frisurtrug/" + nm + "/")).length >= 5 && (await erfGib("TYPWECHSEL"))) erfNeu.push("TYPWECHSEL"); } } catch (e) {}
    try { if (slot === "frisur" && id && id !== vorher && (process.env.RB_TEST === "1" && d.test || bedingungOk("regen", await wetterJetzt(), 0)) && (await erfGib("BADHAIR"))) erfNeu.push("BADHAIR"); } catch (e) {}
    try { if (id && id !== vorher && ["frisur", "shirt", "hose", "kopf", "brille", "schuhe", "komplett"].includes(slot) && await undercover(store, nm, slot === "frisur" ? "frisur" : "outfit")) erfNeu.push("UNDERCOVER"); } catch (e) {}
    // 🌧️ 23.12.: Bad Hair Day – Frisur bei Regen gewechselt
    return json({ ok: true, aus: a, erfNeu });
  }
  // 21.12.: Selbstheilung – wer einen Schild-Code eingelöst hat, aber kein gespeichertes Namensschild hat (Code vor dem Update eingelöst), bekommt es nachgetragen
  if (act === "konto") {// 📡 leichter Kontostand-Abgleich (nur das eigene Kontobuch)
    const [bk, ek] = await Promise.all([liste(store, "b/" + nm + "/"), liste(getStore({ name: "erfolge", consistency: "strong" }), "e/" + nm + "/")]);
    return json({ ok: true, jetzt: START, stand: bk.reduce((x, k) => x + (Number(k.split("/")[4]) || 0), 0), verdient: verdient(bk), erfAnz: erfAnzahl(nm, bk, ek) });
  }
  if (act === "stand") {
    try {
      for (const c of CODES) if (c.schild) {
        const bl = (await store.list({ prefix: "b/" + nm + "/code/" + c.code + "/" })).blobs;
        if (!bl.length) continue;
        const soll = Number(c.muscheln) || 10;// 21.12.: zu früh/zu viel gebuchte Beträge (z. B. 10 statt 5) auf den Sollwert korrigieren – Zeitpunkt bleibt, zählt weiter nicht für die Rangliste
        for (const x of bl) { const bt = Number(x.key.split("/").pop()); if (bt !== soll) { const t = await store.get(x.key); await store.delete(x.key); await store.set("b/" + nm + "/code/" + c.code + "/" + soll, t || String(Date.now())); } }
        if (!(await liste(store, "b/" + nm + "/kauf/")).some(k => k.split("/")[3].slice(11) === "schild_" + c.schild)) await schildGeben(store, nm, c);
      }
    } catch (e) {}
  }
  if (act === "stand") {
    const [latS, dankS] = await Promise.all([latStand(), wzDank()]);// 🏮 vor dem Kontobuch, damit frischer Lohn gleich mitzählt
    // Alles Unabhängige gleichzeitig laden (deutlich schneller als nacheinander)
    const [einlL, live, likeL, klopfL, geschL, nachbar, premRoh, startRoh, stkL, fisL, sandRoh, ausRoh, fcmL] = await Promise.all([
      liste(store, "b/" + nm + "/einladung/"), liveErf(store, nm), liste(store, "x/like/" + nm + "/"), liste(store, "x/klopfan/" + nm + "/"),
      liste(store, "x/geschenkt/" + nm + "/"), nachbarErf(store, nm), store.get("x/premium/" + nm), store.get("x/start/" + nm),
      liste(store, "x/sticker/" + nm + "/"), liste(store, "x/fisch/" + nm + "/"), store.get("x/sand/" + woche(heute) + "/" + nm + "/" + heute), store.get("a/" + nm), liste(store, "x/fischcm/" + nm + "/")]);
    // neue angerechnete Einladungen einmal melden
    const eingeladen = [], WARTE = [];// 23.12. (Tempo): Unabhängiges läuft gleichzeitig weiter
    WARTE.push(...einlL.map(async k => { const n = k.split("/")[3], mk = "x/einlmeld/" + nm + "/" + n; if (!(await store.get(mk))) { await store.set(mk, "1"); eingeladen.push(n); } }));
    let einlVon = null; if (EINGELADEN_VON[nm]) WARTE.push((async () => { einlVon = await store.get("x/einlvon/" + nm); if (einlVon) await store.delete("x/einlvon/" + nm); })());// 24.12.: Nachgetragene Einladung auch dem eingeladenen Freund einmal melden
    const likeN = likeL.length;
    const klopfer = [];// wer hat seit dem letzten Besuch geklopft? (einmal melden, dann löschen)
    for (const k of klopfL) { const n = k.split("/")[3].split("-").slice(1).join("-"); if (n && !klopfer.includes(n)) klopfer.push(n); }
    const geschenke = [];// 🎁 Taler-Geschenke (Echtgeld) seit dem letzten Besuch: einmal melden, dann löschen
    WARTE.push(...klopfL.map(k => store.delete(k)), ...geschL.map(async k => { try { const g = JSON.parse((await store.get(k)) || "{}"); if (g.von) geschenke.push({ von: "@" + g.von, m: g.m }); } catch (e) {} await store.delete(k); }));
    // ⚔️ Duell-Meldungen, 🏆 Wochenpreise und serverseitig vergebene Erfolge: einmal melden, dann löschen
    const duelle = [], spielpreise = [], erfNeu = [], erfMeldL = [], duellein = [];
    WARTE.push(...[["x/duellmeld/", duelle], ["x/preismeld/", spielpreise], ["x/duellein/", duellein]].map(async ([pre, A]) => { for (const k of await liste(store, pre + nm + "/")) { try { A.push(JSON.parse(await store.get(k))); } catch (e) {} await store.delete(k); } }));
    WARTE.push((async () => { await Promise.all((await liste(store, "x/erfmeld/" + nm + "/")).map(k => { erfNeu.push(k.split("/").pop()); erfMeldL.push(k.split("/").pop()); return store.delete(k); })); })());
    if (nm === "buddiesmum91") WARTE.push((async () => { try { const mk = "x/bereinigt/forschall-" + nm; if (!(await store.get(mk)) && (await getStore("erfolge").list({ prefix: "e/" + nm + "/FORSCHALL/" })).blobs.length) { await store.set(mk, String(Date.now())); erfNeu.push("FORSCHALL"); erfMeldL.push("FORSCHALL"); } } catch (e) {} })());// 23.12.: Erfolg kam ohne Pop-up – einmal nachholen
    { const p = Object.fromEntries(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).formatToParts(new Date()).map(x => [x.type, x.value]));
      if (Number(p.hour) === 0 && Number(p.minute) < 5 && (await erfGib("MITTERNACHT"))) erfNeu.push("MITTERNACHT"); }// 1.12.: „Cinderella-Moment“ – zwischen 0:00 und 0:05 Uhr da
    WARTE.push((async () => { try {// ⭐ 14.12.: „OG-Spieler“ – am Release-Tag (20.12.2026) eingeloggt; vergeben 24 h nach diesem ersten Login
      const og = await liste(store, "b/" + nm + "/login/2026-12-20_");
      if (og.length) { const t0 = Number(await store.get(og[0])) || 0; if (t0 && Date.now() >= t0 + 24 * 3600e3 && (await erfGib("OG"))) erfNeu.push("OG"); } } catch (e) {} })());
    // 🔍 22.12.: Alex' Entscheidung – @buddiesmum91 bekommt den Detektiv einmalig nachgetragen (Pässe beim Erkunden wurden bis dahin nicht gezählt)
    if (nm === "buddiesmum91") try { const mk = "x/bereinigt/detektiv-" + nm; if (!(await store.get(mk))) { if (await erfGib("DETEKTIV")) erfNeu.push("DETEKTIV"); await store.set(mk, String(Date.now())); } } catch (e) {}
    if (JOBNEU.has(nm)) try { const mk = "x/bereinigt/bewerber-" + nm; if (!(await store.get(mk))) { if (await erfGib("BEWERBER")) erfNeu.push("BEWERBER"); await store.set(mk, String(Date.now())); } } catch (e) {}// 27.12. (Alex): „Traumjob gesucht“ für alle, die vom 20. bis 27.12. einen Job bekommen haben
    if (IDEENGEBER.includes(nm)) WARTE.push(setze("idee", "danke", 10));// 💡 28.12. (Alex): Dank an alle Ideengeber, einmalig, zählt nicht für die Rangliste
    await rueckenwindNachtrag(store); await vermNachtrag(store);// 💝 frühere Echtgeld-Käufe (läuft nur ein einziges Mal)
    // 🏡 26.12.: Alex' Entscheidung – Luana und Buddys Mom haben gegenseitig geklopft, der Erfolg kam nicht an → einmalig nachtragen
    if (nm === "luana.mus1c" || nm === "buddiesmum91") WARTE.push((async () => { try { if (await erfFuer(store, nm, "GUTNACHBAR")) { erfNeu.push("GUTNACHBAR"); erfMeldL.push("GUTNACHBAR"); } } catch (e) {} })());
    // 💝 23.12.: Alex' Entscheidung – @buddiesmum91 „Rückenwind“ + „Wunschdenken“ kamen nicht an → einmalig nachtragen
    if (nm === "buddiesmum91") try { const mk = "x/bereinigt/rueckenwind-" + nm; if (!(await store.get(mk))) { for (const k of ["RUECKENWIND", "WUNSCH"]) if (await erfGib(k)) erfNeu.push(k); await store.set(mk, String(Date.now())); } } catch (e) {}
    let freunde = []; WARTE.push((async () => { try { freunde = await freundSerien(store, nm, heute); if (freunde.some(f => f.tage >= 7) && (await erfGib("FREUNDE7"))) erfNeu.push("FREUNDE7"); if (freunde.some(f => f.tage >= 30) && (await erfGib("FREUNDE30"))) erfNeu.push("FREUNDE30"); } catch (e) {} })());// 👯 14.12.
    if (likeN >= 25 && (await erfGib("HERZ"))) erfNeu.push("HERZ");
    WARTE.push((async () => { try { const es = getStore("erfolge"); for (const x of await liste(store, "b/" + nm + "/erf/")) { const [, , , k] = x.split("/"); if (["DELFIN", "SCHMETTER", "TINTE"].includes(k) && !(await es.list({ prefix: "e/" + nm + "/" + k + "/" })).blobs.length) await es.set("e/" + nm + "/" + k + "/" + (Number(await store.get(x)) || Date.now()), "1"); } } catch (e) {} })());// 🐙 22.12.: diese drei wurden bisher von /api/erfolge abgelehnt (für andere unsichtbar) → nachtragen
    const VORAB = Promise.all([store.get("x/retter/" + nm), koederAlle(store, nm), store.get("x/shake/" + nm), tfStunde(store, nm), store.get("x/tname/" + nm), gesehenVon(store, nm)]);
    await Promise.all(WARTE);
    let B = await buch(store, nm);
    { // 🌠🐾 23.12.: Bedingung schon vor dem Erfolg erfüllt → bei jedem Besuch nachtragen (nicht erst beim nächsten Login-Bonus)
      const hat = new Set(B.filter(e => e.art === "erf").map(e => e.id)), zoo = tiereN(B), K = ZOO.filter(([z]) => zoo >= z).map(x => x[1]);
      if (B.some(e => e.art === "stern")) K.push("WUNSCH");
      if (fisL.some(k => (FISCHE[k.split("/")[3]] || [0])[0] >= JACKPOT_AB)) K.push("JACKPOT"); if ((await liste(store, "x/htkauf/" + nm + "/")).length) K.push("HERZTIER");/* 🐾 eigenes Haustier gekauft (stripe.mjs) */ if (B.some(e => e.art === "kauf" && (SHOP.items[e.id.slice(11)] || [])[2] === 9)) K.push("KOSMOS");/* auch gefunden, geschenkt oder früher gekauft */ if (B.filter(e => e.art === "shell").length >= KLEING_ZIEL) K.push("KLEINGELD"); if (stiefelN(B) >= 5) K.push("STIEFEL");// 27.12.: holt auch Reusen-Stiefel nach
      let dazu = 0; for (const k of K) if (!hat.has(k)) { try { if (await erfGib(k)) { erfNeu.push(k); dazu++; } } catch (e) {} }
      if (await rakete()) { erfNeu.push("RAKETE"); dazu++; }
      if (dazu) B = await buch(store, nm);
    }
    const sP = serie(B), startP = startPfad(B);// nach Nachbar-/LIVE-Erfolg, damit deren Buchungen schon drin sind
    const [XI, s, startL, [retterN, koederL, shakeB, tfL, tnRoh, gesehenL]] = await Promise.all([Promise.all([reuseInfo(store, nm, B), wbInfo(store, nm), ofenInfo(store, nm, true)]), sP, startP, VORAB]), eListe = await liste(getStore({ name: "erfolge", consistency: "strong" }), "e/" + nm + "/");// 3.12. (Tempo): gleichzeitig laden
    // 15.12.: Kontoauszug wirklich nach Zeit (neueste oben) – Buchungen ohne Datum in der ID (z. B. Erfolge) holen ihren Zeitpunkt aus dem Eintrag
    const posten0 = B.filter(e => e.a).map(e => ({ art: e.art, id: e.id, a: e.a, t: TEXT[e.art] || e.art }));
    await Promise.all(posten0.map(async x => {
      const m = String(x.id).match(/(\d{4}-\d\d-\d\d)/), t0 = +String(x.id).split("-")[0];
      x.z = m ? Date.parse(m[1] + "T12:00:00+01:00") : t0 > 1e12 ? t0 : 0;
      if (!x.z) { try { x.z = Number(await store.get("b/" + nm + "/" + x.art + "/" + x.id + "/" + x.a)) || 0; } catch (e) {} }
    }));
    const posten = posten0.sort((x, y) => (y.z - x.z) || (y.id > x.id ? 1 : -1)).slice(0, 300);/* 16.12.: Kontoauszug mit Tages-/Monatsgruppen braucht mehr Verlauf */
    return mitCookie(json({
      ok: true, bau: BAUT ? 1 : undefined, bauFertig: bauFertig || undefined, erfMeld: erfMeldL, erfIds: [...new Set([...B.filter(e => e.art === "erf").map(e => e.id), ...eListe.map(k => k.split("/")[2])])], jetzt: START, verdient: verdient(B.map(e => "b/x/" + e.art + "/x/" + e.a)), erfAnz: erfAnzahl(nm, B.map(e => "b/x/" + e.art + "/" + e.id), eListe),/* 1.12.: Erfolge laut Server – der Browser gleicht seinen Zwischenspeicher daran an (z. B. nach einem Zurücksetzen) */ advHeute: B.some(e => e.art === "advgeschenk" && e.id === heute), pinFehlt: !c.pin, nachbar, live, willkommen: klopfL.map(k => k.split("/")[3]).filter(x => istNeu(nm, Number(x.split("-")[0]))).map(x => x.split("-").slice(1).join("-")).filter((n, i, A) => n && A.indexOf(n) === i), eingeladen, einlVon, eingeladenAnz: einlL.length, klopfer, geschenke, duelle, spielpreise, duellein, premium: !!premRoh, startDa: !startRoh, likes: { n: likeN }, neu: erfNeu, sticker: stkL.map(k => k.split("/")[3]), fische: fisL.map(k => k.split("/")[3]), fischCm: Object.fromEntries(fcmL.map(k => { const t = k.split("/"); return [t[3], Number(t[4])]; })), angelnHeute: Object.fromEntries([0, 1, 2, 3].map(i => [i, angelAb(B, i) > Date.now() ? angelLetzt(B, i).f : null])), angelnAb: Object.fromEntries([0, 1, 2, 3].map(i => [i, angelAb(B, i)])),/* 1.12.: Fisch-Ids mit „_“ (sp_falter) nicht abschneiden; alle 6 h angeln */ sandHeute: !!sandRoh, geschenk: B.some(e => (e.art === "geschenk" || e.art === "neupaket") && e.id === heute), neuP: await paketDa(B), gut: gutRest(B), stand: B.reduce((s, e) => s + e.a, 0), serie: s,
      shells: B.filter(e => e.art === "shell" && e.id.startsWith(heute) && e.id.split("-").length === 6).map(e => e.id.split("-").slice(3).map(Number).join("-")),
      gesehen: gesehenL, seitV: Number(c.ts) || 0, markt: meerInfo(heute), retter: Number(retterN || 0), koeder: koederL, koederH: koederTag(B, heute), tune: tuneVon(B), ticket: ticketVon(B), schaufel: B.some(e => e.art === "schaufel") ? 1 : 0, schatz: schatzVon(B), ticketS: B.some(e => e.art === "ticket" && e.id === "silber"), shakeBis: Number(shakeB || 0),
      start: startL, startT: startTaler, login1: !B.some(e => e.art === "login"),// 26.12.: noch nie einen Login-Bonus geholt
      questsDone: B.filter(e => (e.art === "quest" || e.art === "quest2") && e.id.startsWith(heute)).map(e => Number(e.id.split("-").pop())),
      lat: latS, wzdank: dankS, vermDa: JSON.parse((await store.get("x/vermda/" + nm)) || "null") || undefined, vermNeu: (await liste(store, "x/vermneu/" + nm + "/")).map(k => k.split("/")[3]),
      keks: CODES.some(c => c.keks && B.some(e => e.art === "code" && e.id === c.code)) ? ((await store.get("x/keks/" + nm)) == null ? 1 : 2) : undefined,// 🥠 1 = noch zu, 2 = geöffnet
      ideeNeu: IDEENGEBER.includes(nm) && !(await store.get("x/ideeda/" + nm)) ? 1 : undefined, freunde, reuse: XI[0], wb: XI[1], ofen: XI[2], tierFunde: tfL.length, gespendet: -B.filter(e => e.art === "spende").reduce((s, e) => s + e.a, 0), posten, heute, inv: besitz(B), aus: JSON.parse(ausRoh || "{}"), tn: JSON.parse(tnRoh || "{}"), xi: nm === TST ? HAUSTIERE.filter(h => h[1] === TST).map(h => [h[0], h[2], h[3]]) : undefined, tierNeu: (await Promise.all(besitz(B).filter(x => x.startsWith("tier_eigen_")).map(async x => { try { const v = JSON.parse((await store.get("x/eigentier/" + x)) || "null"); return v && v.neu ? x : null; } catch (e) { return null; } }))).filter(Boolean)
    }), nm, String(d.token || ""));
  }
  return json({ fehler: "Aktion" }, 400);
};

export const config = { path: "/api/muscheln" };
