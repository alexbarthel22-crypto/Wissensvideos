// Anonyme Besuchs-Statistik + Auswertung für den Betreiber.
// Besucher: Die Seite schickt ohne Cookies/ohne Speicher auf dem Gerät gesammelte Werte einer Sitzung (zufällige Sitzungs-Nummer,
// nur im Arbeitsspeicher) – keine Namen, keine IP-Adressen. Gespeichert als "s/<Tag>/<Sitzung>" (wird bei jeder Meldung überschrieben).
// Betreiber: GET mit Passwort (eigenes Passwort, nur als SHA-256-Hash hier) → Auswertung + Übersicht der
// beanspruchten Spieler aus den Spieldaten (Muschel-Taler, Serie, Aufgaben, Käufe, Erfolge).
import { CPFRAGEN } from "../lib/cappyfragen.mjs";
import { auffuellen, brett, verlassen, helfer, BRETT, LOHN } from "../lib/vermisst.mjs";
import { getStore } from "@netlify/blobs";
import { createHash, randomInt } from "node:crypto";
import { PAKETE, PAKETE_ALT } from "./stripe.mjs";
import { SHOP, HAUSTIERE } from "../lib/shop.mjs";
import { EINGELADEN_VON, BEWOHNER, INSTA, VERMISST_NIE } from "../lib/bewohner.mjs";
import { START, FEST, HEBEL, massText, lesen, hebel, reich, wirkung } from "../lib/hebel.mjs";
const SHOPNAME = { huette: "Muschel-Shop (Meine Muschel-Taler)", fahrt: "Muschel-Shop (Meine Muschel-Taler)", outfit: "Muschel-Shop (Meine Muschel-Taler)", pass: "Muschel-Shop (Meine Muschel-Taler)", tier: "Tierheim Pfotenkuss", frisur: "Friseur Föhn & Flut", mode: "Boutique Coast & Cotton" };
const PW_HASH = "e227d80e4bfb21510b4165198616f10483652d45a3b6c32872dedeab805994a5";
const TZ = "Europe/Berlin";
const tag = (t = Date.now()) => new Intl.DateTimeFormat("sv-SE", { timeZone: TZ }).format(new Date(t));
const stunde = (t) => Number(new Intl.DateTimeFormat("en-GB", { timeZone: TZ, hour: "2-digit", hourCycle: "h23" }).format(new Date(t)));
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const sha = async (t) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, "0")).join("");
// Liste aller Buchungen je Aufruf nur einmal laden. 🔴 25.12.: live – höchstens 2 s alt (vorher 60 s), damit Neuladen sofort alles zeigt
const BK = { t: 0, p: null };
function buchKeys(st) { if (!BK.p || Date.now() - BK.t > 2000) { BK.t = Date.now(); BK.p = buchListe(st).catch(e => { BK.p = null; throw e; }); } return BK.p; }
/* ⚡ 24.12.: Statistik schneller – alles, was geht, gleichzeitig laden. TikTok-Namen beginnen nur mit a–z, 0–9, _ oder . */
const ANF = [..."abcdefghijklmnopqrstuvwxyz0123456789_."];
async function buchListe(st) { return (await Promise.all(ANF.map(z => liste(st, "b/" + z)))).flat().sort(); }
const WERT = new Map();// Zeitpunkte von Buchungen ändern sich nie → im Speicher merken
async function zeiten(st, L) { const o = L.filter(k => !WERT.has(k)); for (let j = 0; j < o.length; j += 200) await Promise.all(o.slice(j, j + 200).map(async k => { const t = Number(await st.get(k)) || 0; if (t) WERT.set(k, t); })); return L.map(k => WERT.get(k) || 0); }
async function liste(store, prefix) { const out = []; let cursor; do { const r = await store.list({ prefix, cursor }); out.push(...r.blobs.map(b => b.key).filter(k => !k.split("/").includes("test.muschel")));/* 🧪 Testspieler zählt nirgends mit */ cursor = r.cursor; } while (cursor); return out; }
/* 🔴 25.12.: Besuche eines Tages live: Liste frisch holen, aber nur neue oder geänderte Einträge wirklich lesen (am „etag“ erkannt) – immer aktuell und trotzdem schnell */
const SITZ = new Map();
async function sitzungen(store, d) {
  const alt = SITZ.get(d) || new Map(), neu = new Map(), hol = []; let cursor;
  do { const r = await store.list({ prefix: "s/" + d + "/", cursor }); for (const b of r.blobs) { const a = alt.get(b.key); if (a && b.etag && a[0] === b.etag) neu.set(b.key, a); else hol.push(b); } cursor = r.cursor; } while (cursor);
  for (let j = 0; j < hol.length; j += 200) await Promise.all(hol.slice(j, j + 200).map(async b => { let v = null; try { v = JSON.parse((await store.get(b.key)) || "null"); } catch (e) {} if (v) neu.set(b.key, [b.etag, v]); }));
  SITZ.set(d, neu); while (SITZ.size > 3) SITZ.delete(SITZ.keys().next().value); return [...neu.values()].map(x => x[1]);
}
const W = /^[\p{L}\p{N}_:.\- &()]{1,40}$/u;
// Eingehende Werte streng begrenzen (nur bekannte Felder, Zahlen gedeckelt, Schlüssel kurz)
function sauber(d) {
  const zahl = (x, m) => Math.max(0, Math.min(m, Math.round(Number(x) || 0)));
  const map = (o, m, n = 80) => { const r = {}; let i = 0; for (const [k, v] of Object.entries(o && typeof o === "object" ? o : {})) { if (i++ >= n) break; if (W.test(k)) r[k] = zahl(v, m); } return r; };
  return {
    t0: zahl(d.t0, 4e12), dauer: zahl(d.dauer, 86400), sicht: zahl(d.sicht, 86400), geraet: ["handy", "tablet", "computer"].includes(d.geraet) ? d.geraet : "?",
    quelle: W.test(String(d.quelle || "")) ? String(d.quelle) : "?", seite: W.test(String(d.seite || "")) ? String(d.seite) : "?",
    bereiche: map(d.bereiche, 86400, 20), ereignisse: map(d.ereignisse, 1e4, 500)/* 26.12.: 200 war bei langen Besuchen zu knapp, späte Ereignisse fielen weg */, orte: map(d.orte, 86400, 60), heat: map(d.heat, 86400, 400),
    ende: W.test(String(d.ende || "")) ? String(d.ende) : "", letzt: W.test(String(d.letzt || "")) ? String(d.letzt).slice(0, 40) : "", laden: zahl(d.laden, 6e4), fps: zahl(d.fps, 240), zoom: map(d.zoom, 86400, 10), konto: d.konto ? 1 : 0, neu: d.neu === 0 ? 0 : 1
  };
}
const add = (a, b) => { for (const [k, v] of Object.entries(b || {})) a[k] = (a[k] || 0) + v; return a; };
// 26.12. (Alex: Quallen geschafft, Statistik 0): Der Browser meldet Mitmachen nicht immer. Darum gilt mindestens, was der Server je Tag als Belohnung gespeichert hat → { Tag: { lq: Anzahl } }
export async function neServer(st) {
  const N = {}, z = (d, t) => { if (/^\d{4}-\d\d-\d\d$/.test(d)) { const o = N[d] = N[d] || {}; o[t] = (o[t] || 0) + 1; } };
  await Promise.all([["natur", 0], ["gruss", 0], ["moewe", "m"], ["drache", "dk"], ["schmett", "sc"]].map(async ([p, t]) => { for (const k of await liste(st, "x/" + p + "/")) { const [, , , d, id] = k.split("/"); if (d) z(d, t || String(id).split("-")[0]); } }));
  return N;
}
function auswerten(S) {
  const A = { sitzungen: 0, seiten: {}, dauer: [], sicht: 0, geraet: {}, quelle: {}, bereiche: {}, ereignisse: {}, orte: {}, heat: {}, ende: {}, endeNach: {}, endeLetzt: {}, endeStunde: Array(24).fill(0), stunden: Array(24).fill(0), laden: [], fps: [], zoom: {}, konto: 0, aktiv: 0, trichter: {}, premium: {}, qk: {}, ka: 1/* Kaufweg je Art */ };
  const T = ["besuch", "suche", "pass_auf", "konto_auf", "erkunden", "aufgabe", "kauf"];
  for (const s of S) {
    // Neu geladen (gleicher Tab, F5/Neuladen) zählt nicht als neuer Besuch: Zeit, Bereiche, Orte usw. zählen mit, Besuch/Gerät/Quelle nicht
    const neu = s.neu !== 0, e0 = { ...(s.ereignisse || {}) }; if (!neu) delete e0.besuch;
    A.sicht += s.sicht; add(A.bereiche, s.bereiche); add(A.ereignisse, e0); add(A.orte, s.orte); add(A.heat, s.heat); add(A.zoom, s.zoom); if (s.fps) A.fps.push(s.fps);
    if (!neu) continue;
    A.sitzungen++; add(A.seiten, { [s.seite || "start"]: 1 });
    A.dauer.push(s.sicht || s.dauer); add(A.geraet, { [s.geraet]: 1 }); add(A.quelle, { [s.quelle]: 1 });
    if (s.ende) add(A.ende, { [s.ende]: 1 }); A.stunden[stunde(s.t0 || Date.now())]++;
    // 15.12.: Verlassen genauer – nach wie langer Zeit, letzte Aktion, Uhrzeit des Verlassens
    { const dd = s.sicht || s.dauer, b = dd < 10 ? "unter 10 s" : dd < 30 ? "10–30 s" : dd < 60 ? "30–60 s" : dd < 180 ? "1–3 Min." : dd < 600 ? "3–10 Min." : "über 10 Min."; add(A.endeNach, { [b]: 1 }); add(A.endeLetzt, { [s.letzt || "(keine Aktion)"]: 1 }); A.endeStunde[stunde((s.t0 || Date.now()) + (s.dauer || 0) * 1000)]++; }
    // Aktiv = mindestens eine echte Aktion (mehr als nur Seite geöffnet)
    if (Object.keys(s.ereignisse || {}).some(k => k !== "besuch" && !k.startsWith("fehler") && !k.startsWith("ne_"))) A.aktiv++; if (s.laden) A.laden.push(s.laden); A.konto += s.konto;
    if ((s.seite || "start") !== "start") continue;// Weg der Besucher und Premium-Weg nur für die Startseite
    { const Q = A.qk[s.quelle] = A.qk[s.quelle] || { b: 0, v: 0, k: 0 }; Q.b++; if ((s.ereignisse || {}).verknuepft) Q.v++; if (s.konto) Q.k++; }// 📱 22.12.: je Quelle Besuche, neu verknüpfte Namen, Besuche mit Konto (weiter anonym)
    const e = s.ereignisse || {}, hat = { besuch: 1, suche: e.suche, pass_auf: e.pass_auf, konto_auf: e.konto_auf, erkunden: e.erkunden_start || e.erkunden, aufgabe: e.aufgabe, kauf: e.kauf };
    for (const k of T) if (hat[k]) A.trichter[k] = (A.trichter[k] || 0) + 1;
    // Premium-Shop (Echtgeld): Weg pro Sitzung – Shop gesehen → entsperrt → Paket angetippt → Haken gesetzt → zur Bezahlung → bezahlt/abgebrochen
    // 23.12.: Echtgeld-Gegenstände (sonder_…) zählen genauso; ohne Haken kommt niemand zur Kasse → Kasse zählt immer auch als Haken
    const kasse = e.pak_kasse || e.sonder_kasse, auf = e.pak_auf || e.sonder_auf || e.sonder_auf_haustier;
    const pr = { gesehen: e.prem_gesehen || e.prem_gesehen_offen || auf || Object.keys(e).some(k => k.startsWith("sah_")), entsperrt: e.prem_entsperrt, paket: auf, haken: e.pak_haken || e.sonder_haken || kasse, kasse, bezahlt: e.kauf_ok, abbruch: e.kauf_abbruch, fehler: e.pak_fehler || e.sonder_fehler };
    for (const [k, v] of Object.entries(pr)) if (v) A.premium[k] = (A.premium[k] || 0) + 1;
    /* 27.12.: derselbe Weg getrennt nach Taler (t), Gegenständen (g) und eigenem Haustier (h) */
    { const ks = Object.keys(e), gAuf = ks.some(k => k.startsWith("sonder_auf_") && k !== "sonder_auf_haustier"), hAuf = !!e.sonder_auf_haustier, hK = !!e.kasse_haustier || (!!e.sonder_kasse && hAuf && !gAuf), gK = !!e.sonder_kasse && gAuf && (!e.kasse_haustier || e.sonder_kasse > e.kasse_haustier);
      const W = { t_gesehen: e.prem_gesehen || e.prem_gesehen_offen || e.pak_auf || e.pak_kasse, t_auf: e.pak_auf || e.pak_kasse, t_kasse: e.pak_kasse, g_gesehen: gAuf || ks.some(k => k.startsWith("sah_") && k !== "sah_haustier"), g_auf: gAuf, g_kasse: gK, h_gesehen: e.sah_haustier || hAuf, h_auf: hAuf, h_kasse: hK };
      for (const [k, v] of Object.entries(W)) if (v) A.premium[k] = (A.premium[k] || 0) + 1; }
  }
  const med = a => { if (!a.length) return 0; const b = [...a].sort((x, y) => x - y); return b[b.length >> 1]; };
  A.dauerMedian = med(A.dauer); A.dauerSchnitt = A.dauer.length ? Math.round(A.dauer.reduce((s, x) => s + x, 0) / A.dauer.length) : 0;
  A.kurz = A.dauer.filter(x => x < 10).length; A.lang = A.dauer.filter(x => x >= 300).length; A.ladenMedian = med(A.laden); A.fpsMedian = med(A.fps);
  delete A.dauer; delete A.laden; delete A.fps; return A;
}
// Echtgeld-Käufe aus den Buchungen (b/<name>/euro/<Sitzung>/<Muschel-Taler>, Rückbuchungen „euro-zurueck“) und x/euro/<Zahlung>
// 🎁 Eingelöste Video-Codes: Buchungen b/<name>/code/<CODE>/<Muschel-Taler> – Wert = Zeitpunkt der Einlösung
async function codeListe() {
  const st = getStore({ name: "muscheln", consistency: "strong" }), K = [];
  for (const k of await buchKeys(st)) { const [, n, art, id, bt] = k.split("/"); if (art === "code") K.push({ k, name: "@" + n, code: id, betrag: Number(bt) || 10 }); }
  (await zeiten(st, K.map(x => x.k))).forEach((t, i) => { K[i].zeit = t; delete K[i].k; });
  return K.sort((a, b) => b.zeit - a.zeit).slice(0, 500);
}
async function echtgeld(tageN, bisTag) {
  const st = getStore({ name: "muscheln", consistency: "strong" });
  const proM = {}; for (const [id, p] of Object.entries(PAKETE)) { proM[p.muscheln] = { id, cent: p.cent }; for (const m of PAKETE_ALT[id] || []) proM[m] = { id, cent: p.cent }; }
  const K = [], zur = {};
  for (const k of await buchKeys(st)) {
    const [, n, art, id, a] = k.split("/");
    if (art === "euro") K.push({ k, name: "@" + n, sid: id, muscheln: Number(a) || 0 });
    else if (art === "euro-zurueck") zur[n] = (zur[n] || 0) + (Number(a) || 0);
  }
  (await zeiten(st, K.map(x => x.k))).forEach((t, i) => { K[i].zeit = t; });
  const RAB = {}; for (const k of await liste(st, "x/rabatt/")) { const [, , sid, c] = k.split("/"); RAB[sid] = Number(c) || 0; }// 🎓 mit Rabatt bezahlt
  /* 25.12.: ganze Kalendertage wie bei den Besuchen (vorher die letzten 24 Stunden – kurz nach 0 Uhr zählte deshalb noch der Vorabend mit) */ const von = tag(Date.now() - (tageN - 1) * 864e5), imZR = t => tag(t) >= von && !(bisTag && tag(t) >= bisTag), KZR = new Set(), E = { kaeufe: 0, umsatzCent: 0, kaeufer: 0, wiederkaeufer: 0, startangebot: 0, pakete: {}, tage: {}, stunden: Array(24).fill(0), erstattetMuscheln: 0, entsperrt: 0, liste: [] };
  const proKunde = {};
  E.letzte = K.map(x => x.zeit || 0);/* 🔴 27.12.: Zeitpunkte aller Einnahmen (für die kleine Zahl in der Überschrift) */
  for (const x of K) {
    const p0 = proM[x.muscheln] || { id: "?", cent: 0 }, p = RAB[x.sid] ? { id: p0.id, cent: RAB[x.sid] } : p0; x.paket = p.id; x.cent = p.cent; x.tag = x.zeit ? tag(x.zeit) : "";
    proKunde[x.name] = (proKunde[x.name] || 0) + 1;
    if (x.zeit && !imZR(x.zeit)) continue;// „Gestern“: heutige Käufe nicht mitzählen
    KZR.add(x.name);
    E.kaeufe++; E.umsatzCent += p.cent; if (p.id === "start") E.startangebot++;
    const P = E.pakete[p.id] = E.pakete[p.id] || { n: 0, cent: 0 }; P.n++; P.cent += p.cent;
    if (x.tag) E.tage[x.tag] = (E.tage[x.tag] || 0) + p.cent; if (x.zeit) E.stunden[stunde(x.zeit)]++;
    E.liste.push({ name: x.name, tag: x.tag, zeit: x.zeit, paket: p.id, cent: p.cent, muscheln: x.muscheln });
  }
  // 💎 Sonderangebote (Einzigartig): x/sonder/<Item> = {nm, cent, t}
  const sonK = await liste(st, "x/sonder/"), sonV = await Promise.all(sonK.map(k => st.get(k)));
  for (const [i, k] of sonK.entries()) {
    let v = null; try { v = JSON.parse(sonV[i]); } catch (e) {} if (!v) continue;
    const nme = "@" + v.nm, zaehl = !v.set || v.first; if (zaehl) proKunde[nme] = (proKunde[nme] || 0) + 1;
    if (zaehl) E.letzte.push(v.t || 0); if (v.t && !imZR(v.t)) continue;
    KZR.add(nme);
    if (zaehl) E.kaeufe++; E.umsatzCent += v.cent; const P = E.pakete["sonder"] = E.pakete["sonder"] || { n: 0, cent: 0 }; if (zaehl) P.n++; P.cent += v.cent;
    const itId = k.split("/")[2], itD = SHOP.items[itId], shN = (itD && SHOPNAME[itD[0]]) || (itD ? itD[5] : itId);
    const SS = E.shops = E.shops || {}; const SA = SS[shN] = SS[shN] || { n: 0, cent: 0, items: {} }; if (zaehl) SA.n++; SA.cent += v.cent; const SI = SA.items[itId] = SA.items[itId] || { name: itD ? itD[5] : itId, n: 0, cent: 0 }; SI.n++; SI.cent += v.cent;
    const tg = v.t ? tag(v.t) : ""; if (tg) E.tage[tg] = (E.tage[tg] || 0) + v.cent; if (v.t) E.stunden[stunde(v.t)]++;
    if (v.set && v.first) { const ST = E.sets = E.sets || {}; const SD = ST[v.set] = ST[v.set] || { n: 0, cent: 0 }; SD.n++; SD.cent += v.setCent || ((SHOP.bundles || {})[v.set] || {}).cent || 0; }
    if (!v.set) E.liste.push({ name: nme, tag: tg, zeit: v.t || 0, paket: "sonder:" + itId, paketName: "💎 " + (itD ? itD[5] : itId) + " · " + shN, cent: v.cent, muscheln: 0 });
    else if (v.first) E.liste.push({ name: nme, tag: tg, zeit: v.t || 0, paket: "sonder:" + v.set, paketName: "🎁 " + ((SHOP.bundles || {})[v.set] || {}).name + " (Set) · " + shN, cent: v.setCent || ((SHOP.bundles || {})[v.set] || {}).cent || v.cent, muscheln: 0 });
  }
  /* 💛 26.12.: freiwillige Unterstützung, getrennt vom Umsatz der Käufe */
  const UK = await liste(st, "x/unterst/"), U = E.unterst = { n: 0, cent: 0, gesN: 0, gesCent: 0, liste: [] };
  for (const v of (await viele(UK, k => st.get(k))).map(js)) { if (!v) continue; const c = v.cent - (v.zur || 0); if (c > 0) { U.gesN++; U.gesCent += c; E.letzte.push(v.t || 0); } if (!imZR(v.t)) continue; if (c > 0) { U.n++; U.cent += c; } U.liste.push({ name: v.nm ? "@" + v.nm : "", zeit: v.t, cent: v.cent, zur: v.zur || 0 }); }
  U.liste.sort((a, b) => b.zeit - a.zeit); U.liste = U.liste.slice(0, 30);
  /* 🐾 27.12.: Aufträge „Dein eigenes Haustier“ – Liste immer vollständig (nicht nur im Zeitraum), Umsatz im Zeitraum */
  { const H = await liste(st, "x/haustier/"); E.haustiere = [];
    for (const v of (await viele(H, k => st.get(k))).map(js)) { if (!v) continue; const n = "@" + v.nm, c = v.cent - (v.zur || 0); E.haustiere.push({ name: n, tier: v.tier || "", zeit: v.t, cent: v.cent, zur: v.zur || 0 }); if (c <= 0) continue; E.letzte.push(v.t || 0); proKunde[n] = (proKunde[n] || 0) + 1; if (!imZR(v.t)) continue;
      KZR.add(n); E.kaeufe++; E.umsatzCent += c; const P = E.pakete.haustier = E.pakete.haustier || { n: 0, cent: 0 }; P.n++; P.cent += c; const tg = tag(v.t); E.tage[tg] = (E.tage[tg] || 0) + c; E.stunden[stunde(v.t)]++; E.liste.push({ name: n, tag: tg, zeit: v.t, paket: "haustier", paketName: "🐾 Eigenes Haustier „" + v.tier + "“", cent: c, muscheln: 0 }); }
    E.haustiere.sort((a, b) => b.zeit - a.zeit); E.haustiere = E.haustiere.slice(0, 200);
    /* 🐾 noch zu zeichnen: bezahlte Aufträge minus schon eingezogene Tiere, je Person die ältesten zuerst erledigt */ const da = {}; for (const h of HAUSTIERE) da[h[1]] = (da[h[1]] || 0) + 1; for (const h of [...E.haustiere].reverse()) { if (h.cent - h.zur <= 0) continue; const n = h.name.slice(1); if (da[n] > 0) da[n]--; else h.offen = 1; } }
  E.letzte = E.letzte.sort((a, b) => b - a).slice(0, 60);
  E.kaeufer = KZR.size; E.wiederkaeufer = [...KZR].filter(n => proKunde[n] > 1).length;// nur Käufer im Zeitraum
  E.erstattetMuscheln = -Object.values(zur).reduce((s, v) => s + v, 0);
  // Einmalig (6.12.): Premium-Entsperrungen aus der Testphase hinter der Sperrseite zurücksetzen
  if (!(await st.get("x/bereinigt/premium-1"))) { for (const k of await liste(st, "x/premium/")) await st.delete(k); await st.set("x/bereinigt/premium-1", String(Date.now())); }
  // 15.12.: nur Entsperrungen im gewählten Zeitraum (vorher alle seit Beginn)
  { const ks = await liste(st, "x/premium/"), v = await Promise.all(ks.map(k => st.get(k))); const auf = ks.filter((k, i) => Number(v[i]) && imZR(Number(v[i]))).map(k => "@" + k.slice(10)); E.entsperrt = auf.length; E.entKauf = auf.filter(n => KZR.has(n)).length; }
  E.liste.sort((a, b) => b.zeit - a.zeit);
  /* 27.12.: Taler, Gegenstände und eigenes Haustier getrennt ausgewertet (vor dem Kürzen der Liste) */
  E.arten = {}; for (const a of ["taler", "gegen", "haustier"]) E.arten[a] = { n: 0, cent: 0, k: new Set(), tage: {}, stunden: Array(24).fill(0) };
  for (const x of E.liste) { const a = E.arten[x.art = x.paket === "haustier" ? "haustier" : String(x.paket).startsWith("sonder:") ? "gegen" : "taler"]; a.n++; a.cent += x.cent; a.k.add(x.name); if (x.tag) a.tage[x.tag] = (a.tage[x.tag] || 0) + x.cent; if (x.zeit) a.stunden[stunde(x.zeit)]++; }
  for (const a of Object.values(E.arten)) { a.kaeufer = a.k.size; delete a.k; }
  { const n = { taler: 0, gegen: 0, haustier: 0 }; E.liste = E.liste.filter((x, i) => ++n[x.art] <= 100); }
  return E;
}
let AKTR = null, VTR = [];
/* 19.12.: Golden-Pearl-Ranglisten (aktuelle Wertung, je Spiel Top 10) */
async function gpRang() { const st = getStore({ name: "muscheln", consistency: "strong" }), K = await liste(st, "x/spiel/"), W = [...new Set(K.map(k => k.split("/")[2]))].sort(), w = W.pop(), out = { woche: w || "", spiele: {} }; if (!w) return out;
  for (const sp of ["taucher", "turm", "memory", "schleuder"]) out.spiele[sp] = [];// feste Reihenfolge
  await Promise.all(["taucher", "turm", "memory", "schleuder"].map(async sp => { const L = []; await Promise.all(K.filter(k => k.startsWith("x/spiel/" + w + "/" + sp + "/")).map(async k => { try { const v = JSON.parse((await st.get(k)) || "null"); if (v) L.push({ n: "@" + k.split("/").pop(), s: v.s, t: v.t }); } catch (e) {} })); L.sort((a, b) => (sp === "memory" ? a.s - b.s : b.s - a.s) || a.t - b.t); out.spiele[sp] = L.slice(0, 10).map(({ n, s }) => ({ n, s })); }));
  return out; }

// 👯 23.12.: Einladungen vor dem Verknüpfen – wie oft wurde ein Einladungslink geöffnet (ohne zu wissen von wem), dazu bestätigte, noch nicht verknüpfte Freunde
const KLICK = new Map();
async function einladungen() {
  const st = getStore({ name: "muscheln", consistency: "strong" }), K = (await liste(st, "x/klick/")).filter(k => !KLICK.has(k));
  for (let j = 0; j < K.length; j += 50) await Promise.all(K.slice(j, j + 50).map(async k => { try { KLICK.set(k, (JSON.parse((await st.get(k)) || "{}")).von || ""); } catch (e) { KLICK.set(k, ""); } }));
  const klicks = {}; for (const v of KLICK.values()) if (v) klicks["@" + v] = (klicks["@" + v] || 0) + 1;
  const ja = new Set((await liste(st, "x/eingeladen/")).map(k => k.slice(13))), offen = {};
  for (const [n, v] of Object.entries(EINGELADEN_VON)) if (!ja.has(n)) (offen["@" + v] = offen["@" + v] || []).push("@" + n);
  const geteilt = {}; await Promise.all((await liste(st, "x/teil/")).map(async k => { try { const v = JSON.parse((await st.get(k)) || "{}"); if (v.n > 0) geteilt["@" + k.slice(7)] = [v.n, v.ts]; } catch (e) {} }));
  return { klicks, offen, geteilt };
}
// 💶 25.12.: jede Echtgeld-Zahlung einzeln, beim Bezahlenden: {n, cent, zahl, t, was, an}. Erstattungen stehen als eigener Eintrag mit Minus
async function zahlungen(st) {
  const Z = [], [bL, rL, gL, sL] = await Promise.all([buchKeys(st), liste(st, "x/rabatt/"), liste(st, "x/geschenkt/"), liste(st, "x/sonder/")]);
  const RAB = {}; for (const k of rL) { const [, , sid, c] = k.split("/"); RAB[sid] = Number(c) || 0; }
  const VON = {}; await Promise.all(gL.map(async k => { try { const v = JSON.parse(await st.get(k)); if (v && v.von) VON[k.split("/")[3]] = v.von; } catch (e) {} }));
  const pak = m => Object.entries(PAKETE).map(([i, x]) => ({ id: i, ...x, alt: PAKETE_ALT[i] || [] })).find(x => x.muscheln === m || x.alt.includes(m)), E = [];
  for (const k of bL) { const [, n, art, id, a] = k.split("/"), v = Number(a) || 0; if (art !== "euro" && art !== "euro-zurueck") continue; const q = pak(Math.abs(v));
    if (art === "euro") E.push({ k, n: VON[id] || n, an: VON[id] && VON[id] !== n ? n : "", cent: RAB[id] || (q ? q.cent : 0), zahl: 1, was: v + " Muschel-Taler" });
    else E.push({ k, n, an: "", cent: q ? -q.cent : 0, zahl: q ? -1 : 0, was: "Erstattung (" + -v + " Muschel-Taler)" }); }
  (await zeiten(st, E.map(x => x.k))).forEach((t, i) => { const { k, ...x } = E[i]; Z.push({ ...x, t }); });
  await Promise.all(sL.map(async k => { try { const v = JSON.parse(await st.get(k)); if (!v || v.set && !v.first) return; const id = k.split("/")[2]; Z.push({ n: v.nm, an: "", cent: v.set ? v.setCent || 0 : v.cent, zahl: 1, t: v.t || 0, was: v.set ? ((SHOP.bundles || {})[v.set] || {}).name + " (Set)" : (SHOP.items[id] || [])[5] || id }); } catch (e) {} }));
  return Z.sort((a, b) => b.t - a.t);
}
async function spieler() {
  const st = getStore({ name: "muscheln", consistency: "strong" }), es = getStore({ name: "erfolge", consistency: "strong" });
  const [cL, bL, eL, ZA, dL] = await Promise.all([liste(st, "c/"), buchKeys(st), liste(es, "e/"), zahlungen(st), liste(st, "x/tagda/")]);
  /* 2.1.2027 (Alex): verknüpft ist nur, wer auf der Insel wohnt – Hütten im Bau zählen erst nach Bestätigung durch die Followerliste */
  const claimed = new Map(); for (const k of cL) { const n = k.slice(2); if (BEWOHNER.has(n) || n === "echter.alex") claimed.set(n, null); }
  claimed.delete("test.muschel"); const EIN = {}, VT = [];
  const P = {}; for (const n of claimed.keys()) P[n] = { name: "@" + n, serieBest: 0, einladAktiv: 0, stand: 0, logins: 0, letzter: "", serie: 0, aufgaben: 0, kaeufe: 0, ausgegeben: 0, erfolge: 0, tresor: false, code: 0, einladungen: 0, euro: 0, euroN: 0, l7: 0, tageDa: 0 };
  for (const z of ZA) if (P[z.n]) { P[z.n].euro += z.cent; P[z.n].euroN += z.zahl; }// 25.12.: alle Echtgeld-Käufe (Taler-Pakete, Premium-Gegenstände, Geschenke) beim Bezahlenden
  /* 25.12.: „da gewesen“ = irgendetwas gespielt, nicht nur Tagesbonus abgeholt: eigener Tages-Merker (x/tagda, ab diesem Update), datierte Buchungen, Erfolge mit Zeitpunkt (nur bis 25.12.) */
  const DA = {}, daT = (n, d) => { if (P[n] && /^\d{4}-\d\d-\d\d$/.test(d)) (DA[n] = DA[n] || new Set()).add(d); }, SELBST = new Set(["cappy", "login", "quest", "qbonus", "quest2", "qbonus2", "kauf", "giessen", "angeln", "reuse", "shell", "stern", "moewe", "drache", "natur", "treibgut", "tierfund", "flasche", "geschenk", "neupaket", "advgeschenk", "gebaeck", "koeder", "shake", "tuning", "schenken", "zurueck"]), REST = {};
  for (const k of dL) { const [, , n, d] = k.split("/"); daT(n, d); }
  for (const k of eL) { const [, n, K, z] = k.split("/"); if (Number(z) > 1e12 && tag(Number(z)) <= "2026-12-25" && !["ERSTER", "GRUENDER", "TESTER", "ERSTFOL", "OG", "LEBKUCHEN", "NACHBAR", "LIVE", "LEUCHTFEUER", "THRON", "UNANTAST", "ENDGEGNER", "EWIG"].includes(K)) daT(n, tag(Number(z))); }
  const tage = {}, EK = {};// Erfolge je Name: Server-Erfolge (e/) und im Browser verdiente (Buchung „erf“), jeder nur einmal
  for (const k of bL) {
    const [, n, art, id, a] = k.split("/"), p = P[n]; if (!p) continue; const v = Number(a) || 0; p.stand += v; if (SELBST.has(art)) daT(n, id.slice(0, 10)); else if (MSBUCH.has(art)) { const z = Number(id.slice(0, 13)); if (z > 1e12) daT(n, tag(z)); } else if (art === "erf") (REST[n] = REST[n] || []).push(k);
    if (art === "login") { p.logins++; const d = id.slice(0, 10); (tage[n] = tage[n] || new Set()).add(d); VT.push([d, "l", n, k]); }
    else if (art === "quest" || art === "quest2") { p.aufgaben++; VT.push([id.slice(0, 10), "q", n, k]); } else if (art === "kauf") { p.kaeufe++; p.ausgegeben -= v; } else if (art === "tresor") p.tresor = true; else if (art === "code") p.code++; else if (art === "einladung") { p.einladungen++; (EIN[n] = EIN[n] || []).push(id); }
    else if (art === "erf" && v > 0 && !["ERSTER", "GRUENDER", "TESTER", "ERSTFOL", "OG", "LEBKUCHEN"].includes(id)) (EK[n] = EK[n] || new Set()).add(id);
  }
  for (const k of eL) { const [, n, K] = k.split("/"); if (P[n] && !["ERSTER", "GRUENDER", "TESTER", "ERSTFOL", "OG", "LEBKUCHEN"].includes(K)) (EK[n] = EK[n] || new Set()).add(K); }
  for (const [n, s] of Object.entries(EK)) if (P[n]) { P[n].erfolge = s.size; P[n].erfolgListe = [...s].sort(); }
  for (const [n, s] of Object.entries(tage)) { let d = [...s].sort().pop(), z = 0; while (s.has(d)) { z++; const t = new Date(d + "T12:00:00Z"); t.setUTCDate(t.getUTCDate() - 1); d = t.toISOString().slice(0, 10); } P[n].serie = z; { let b = 0, r = 0, v = 0; for (const x of [...s].sort()) { const t = Date.parse(x + "T12:00:00Z"); r = v && t - v === 864e5 ? r + 1 : 1; v = t; if (r > b) b = r; } P[n].serieBest = b; } }
  for (const [n, L] of Object.entries(REST)) if (P[n] && !DA[n]) for (const t of await zeiten(st, L)) if (t > 1e12) daT(n, tag(t));// sonst keine Spur: Zeitpunkt der im Browser verdienten Erfolge
  { const ab = tag(Date.now() - 6 * 864e5); for (const [n, s] of Object.entries(DA)) { const L = [...s].sort(), p = P[n]; p.erster = L[0]; p.letzter = L[L.length - 1]; p.tageDa = L.length; p.l7 = L.filter(x => x >= ab).length; } }
  { const ab = tag(Date.now() - 6 * 864e5); for (const [n, L] of Object.entries(EIN)) P[n].einladAktiv = L.filter(x => P[x] && P[x].letzter >= ab).length; }// 👯 eingeladene Freunde, die in den letzten 7 Tagen da waren
  VTR = VT;
  { /* 18.12.: aktive Nutzer = mind. 1 Login in den 30 Tagen bis zum jeweiligen Tag (letzte 60 Tage) */ const R = [], h = new Date(); for (let i = 59; i >= 0; i--) { const t = new Date(h.getTime() - i * 864e5), d = t.toISOString().slice(0, 10), v = new Date(t.getTime() - 29 * 864e5).toISOString().slice(0, 10); let c = 0; for (const s of Object.values(DA)) { for (const x of s) if (x >= v && x <= d) { c++; break; } } R.push([d, c]); } AKTR = R; }
  return Object.values(P).sort((a, b) => (b.letzter > a.letzter ? 1 : b.letzter < a.letzter ? -1 : b.stand - a.stand));
}
// 📊 22.12.: Vergleich mit dem Zeitraum davor. „Heute“ wird mit gestern bis zur gleichen Uhrzeit verglichen (sonst sähe jeder Vormittag schlecht aus)
/* ⚡ 24.12.: Besuche von gestern ändern sich ab 3 Uhr nicht mehr → einmal zusammenfassen („roh/<Tag>“, nur der letzte Tag bleibt) statt jedes Mal einzeln lesen */
let ROH = { d: "", S: null };
async function gesternRoh(store, d) {
  if (ROH.d === d) return ROH.S; const g = await store.get("roh/" + d); if (g) { ROH = { d, S: JSON.parse(g) }; return ROH.S; }
  const ks = await liste(store, "s/" + d + "/"), S = []; for (let j = 0; j < ks.length; j += 200) S.push(...(await Promise.all(ks.slice(j, j + 200).map(k => store.get(k)))).filter(Boolean).map(x => JSON.parse(x)));
  if (stunde(Date.now()) >= 3) { await Promise.all((await liste(store, "roh/")).map(k => store.delete(k))); await store.set("roh/" + d, JSON.stringify(S)); ROH = { d, S }; }
  return S;
}
const SEITC = new Map();
async function seitListe(st, L) { const o = L.filter(n => !SEITC.has(n)); for (let j = 0; j < o.length; j += 200) await Promise.all(o.slice(j, j + 200).map(async n => { const t = (js(await st.get("c/" + n)) || {}).ts || 0; if (t) SEITC.set(n, t); })); return L.map(n => SEITC.get(n) || 0); }
async function vergleich(store, tageN, gestern, tagDaten, E, P) {
  const heuteN = tageN === 1 && !gestern, n = gestern ? 1 : tageN, off = gestern ? 1 : 0; if (n > 60) return null;
  const jetztT = [], vorT = []; for (let i = 0; i < n; i++) { jetztT.push(tag(Date.now() - (i + off) * 864e5)); vorT.push(tag(Date.now() - (i + off + n) * 864e5)); }
  const kurz = A => { const e = A.ereignisse || {}; return { b: A.sitzungen, s: A.sicht, k: A.kurz, sp: e.spielStart || 0, f: Object.entries(e).reduce((x, [k, v]) => x + (k.startsWith("fehler") ? v : 0), 0) }; };
  const sum = L => L.map(kurz).reduce((a, x) => { for (const k in x) a[k] = (a[k] || 0) + (x[k] || 0); return a; }, { b: 0, s: 0, k: 0, sp: 0, f: 0 });
  const J = sum(await Promise.all(jetztT.map(d => tagDaten(d)))), grenze = Date.now() - 864e5;
  let V; if (heuteN) { const S = await gesternRoh(store, vorT[0]); V = sum([auswerten(S.filter(x => (x.t0 || 0) <= grenze))]); } else V = sum(await Promise.all(vorT.map(d => tagDaten(d))));
  const st = getStore({ name: "muscheln", consistency: "strong" }), js = new Set(jetztT), vs = new Set(vorT), jl = new Set(), vl = new Set(); J.q = V.q = 0;
  let alt = VTR.filter(x => vs.has(x[0]));
  if (heuteN) { const z = await zeiten(st, alt.map(x => x[3])); alt = alt.filter((x, i) => z[i] <= grenze); }
  for (const x of VTR) if (js.has(x[0])) { if (x[1] === "l") jl.add(x[2]); else J.q++; }
  for (const x of alt) if (x[1] === "l") vl.add(x[2]); else V.q++;
  J.l = jl.size; V.l = vl.size; { const T = await seitListe(st, P.map(p => p.name.slice(1))); J.n = T.filter(t => t && js.has(tag(t))).length; V.n = T.filter(t => t && vs.has(tag(t)) && (!heuteN || t <= grenze)).length; }// neu = Name zum ersten Mal verknüpft
  J.e = E.umsatzCent; V.e = (await echtgeld(2 * n + off + 1, "")).liste.reduce((s, x) => s + (vs.has(x.tag) && (!heuteN || x.zeit <= grenze) ? x.cent : 0), 0); J.e = jetztT.reduce((s, d) => s + (E.tage[d] || 0), 0);
  return { art: heuteN ? "gestern bis zur gleichen Uhrzeit" : gestern ? "dem Tag davor" : "den " + n + " Tagen davor", jetzt: J, vor: V };
}
// 🆕 22.12.: die 10 zuletzt verknüpften Spieler mit allem, was sie laut Spieldaten gemacht haben (nur für den Betreiber, eigener Aufruf ?neueste=1)
const MSBUCH = new Set(["boot", "gutfahrt", "spende", "verkauf"]);// Kennung beginnt mit der Uhrzeit in ms
const js = t => { try { return JSON.parse(t || "null"); } catch (e) { return null; } };
const viele = async (L, f) => { const o = []; for (let j = 0; j < L.length; j += 50) o.push(...await Promise.all(L.slice(j, j + 50).map(f))); return o; };
// 25.12.: „zuletzt da“ zählt nur eigene Aktionen – was ohne die Person gebucht wird (Geschenk bekommen, Einladung erfüllt, Wochen-Preis, Erfolg durch andere), ist kein Besuch
const PASSIV = new Set(["erf", "geschenk_in", "einladung", "eingeladen", "spielpreis", "euro", "euro-zurueck", "null"]);
async function person(st, es, spiele, n, ts, max) {
    const [b, sti, fi, fa, ba, er, gesehen, klopf, duelle, ein] = await Promise.all([liste(st, "b/" + n + "/"), liste(st, "x/sticker/" + n + "/"), liste(st, "x/fisch/" + n + "/"), liste(st, "x/fahrt/" + n + "/"), liste(st, "x/gebacken/" + n + "/"), liste(es, "e/" + n + "/"), liste(st, "x/gesehen/" + n + "/"), liste(st, "x/klopft/" + n + "/"), liste(st, "x/duellvon/" + n + "/"), st.get("x/eingeladen/" + n)]);
    const L = [], Q = {}, tage = new Set(); let stand = 0;
    for (const d of new Set(b.map(k => k.split("/")).filter(t => t[2] === "quest" || t[2] === "quest2").map(t => t[3].slice(0, 10)))) Q[d] = [...(js(await st.get("q/" + n + "/" + d)) || []), ...(js(await st.get("q2/" + n + "/" + d)) || [])];
    await viele(b, async k => { const [, , art, id, a] = k.split("/"), v = Number(a) || 0; stand += v; if (art === "null") return; if (art === "login") tage.add(id.slice(0, 10));
      let was = id; if (art === "quest" || art === "quest2") was = (Q[id.slice(0, 10)] || [])[Number(id.slice(11))] || ""; else if (art === "kauf") { const i = id.replace(/^\d{4}-\d\d-\d\d-/, ""); was = (SHOP.items[i] || [])[5] || i; } else if (art === "angeln" || art === "reuse") was = (id.match(/([a-z][a-z_]*)~\d+$/) || [])[1] || ""; else if (!["erf", "code", "spende", "geschenk_in", "schenken", "einladung", "eingeladen"].includes(art)) was = "";
      const z = Number(await st.get(k)) || 0; L.push([z > 1e12 ? z : 0, art, was, v]); });
    const hab = new Set(L.filter(x => x[1] === "erf").map(x => x[2]));
    for (const k of er) { const [, , id, z] = k.split("/"); if (!hab.has(id)) L.push([Number(z) || 0, "erf", id, 0]); }
    await viele(sti, async k => L.push([Number(await st.get(k)) || 0, "sticker", k.split("/")[3], 0]));
    for (const k of fa) { const z = Number(k.split("/")[3]); L.push([z, "fahrt", String(await st.get(k)), 0]); }
    for (const k of ba) { const [z, s] = k.split("/")[3].split("-"); L.push([Number(z) || 0, "backen", s || "", 0]); }
    await viele(spiele.filter(k => k.endsWith("/" + n)), async k => { const v = js(await st.get(k)); if (v) L.push([v.t || 0, "spiel", k.split("/")[3], v.s]); });
    L.sort((x, y) => y[0] - x[0]);
    const zahl = {}; for (const x of L) zahl[x[1]] = (zahl[x[1]] || 0) + 1;
    return { name: "@" + n, seit: ts, zuletzt: Math.max(ts, (L.find(x => !PASSIV.has(x[1])) || [0])[0]), tage: tage.size, stand, zahl, fische: fi.length, besucht: gesehen.length, geklopft: klopf.length, duelle: duelle.length, von: (js(ein) || {}).von || "", anzahl: L.length, liste: L.slice(0, max) };
}
// 🔎 25.12.: ein Spieler im Detail (?user=<Name>), nur für den Betreiber
async function einUser(n) {
  if (!/^[a-z0-9._]{1,40}$/.test(n) || n === "test.muschel") return { da: false };
  const st = getStore({ name: "muscheln", consistency: "strong" }), es = getStore({ name: "erfolge", consistency: "strong" }), c = js(await st.get("c/" + n));
  if (!c) return { da: false, bewohner: BEWOHNER.has(n) };
  const [p, Z, a, hier, prem, lf] = await Promise.all([liste(st, "x/spiel/").then(sp => person(st, es, sp, n, c.ts || 0, 400)), zahlungen(st), st.get("a/" + n), st.get("x/hier/" + n), liste(st, "x/premium/" + n), liste(es, "e/" + n + "/LEUCHTFEUER/")]), h = js(hier);
  return { da: true, bewohner: BEWOHNER.has(n), person: p, zahlungen: Z.filter(z => z.n === n).map(({ n: _, ...z }) => z), bekommen: Z.filter(z => z.an === n).map(z => ({ von: z.n, was: z.was, t: z.t })), traegt: Object.values(js(a) || {}).map(id => (SHOP.items[id] || [])[5]).filter(Boolean), online: h && Date.now() - h.t < 150000 ? { seit: h.s, ort: h.o } : null, premium: prem.some(k => k.split("/")[2] === n), leuchtfeuer: lf.length > 0 };
}
let NEUE = { t: 0, d: null };
/* ⚡ 26.12. abends: Die Liste braucht nur Zahlen – die stecken schon in den Schlüsselnamen. Der Verlauf (hunderte Einzelabrufe je Person) wird erst beim Aufklappen über ?user= geholt */
async function kurz(st, es, spiele, n) {
  const [c0, b, sti, fi, fa, ba, er, gesehen, klopf, duelle, ein] = await Promise.all([st.get("c/" + n), ...["b/" + n + "/", "x/sticker/" + n + "/", "x/fisch/" + n + "/", "x/fahrt/" + n + "/", "x/gebacken/" + n + "/"].map(p => liste(st, p)), liste(es, "e/" + n + "/"), ...["x/gesehen/", "x/klopft/", "x/duellvon/"].map(p => liste(st, p + n + "/")), st.get("x/eingeladen/" + n)]);
  const zahl = {}, tage = new Set(), hab = new Set(); let stand = 0, login = "";
  for (const k of b) { const [, , art, id, a] = k.split("/"); stand += Number(a) || 0; if (art === "null") continue; zahl[art] = (zahl[art] || 0) + 1; if (art === "erf") hab.add(id); if (art === "login") { tage.add(id.slice(0, 10)); if (k > login) login = k; } }
  zahl.erf = (zahl.erf || 0) + er.filter(k => !hab.has(k.split("/")[2])).length; zahl.sticker = sti.length; zahl.fahrt = fa.length; zahl.backen = ba.length; zahl.spiel = spiele.filter(k => k.endsWith("/" + n)).length;
  return { name: "@" + n, seit: (js(c0) || {}).ts || 0, login, tage: tage.size, stand, zahl, fische: fi.length, besucht: gesehen.length, geklopft: klopf.length, duelle: duelle.length, von: (js(ein) || {}).von || "" };
}
/* Wer war zuletzt da: x/hier = gerade offen, x/zul/<Tag> = Seite verlassen (heute und gestern) */
async function zuletztDa(st) {
  const n = Date.now(), Z = new Map(), an = new Set(), T = [tag(n), tag(n - 864e5)], nimm = (k, t) => { if (k !== "test.muschel" && t > (Z.get(k) || 0)) Z.set(k, t); };
  const [H, U] = await Promise.all([liste(st, "x/hier/"), liste(st, "x/zul/")]);
  await Promise.all([viele(H, async k => { const a = js(await st.get(k)); if (a) { nimm(k.slice(7), a.t); if (n - a.t < 150000) an.add(k.slice(7)); } }), viele(U, async k => { if (T.includes(k.split("/")[2])) nimm(k.slice(17), Number(await st.get(k)) || 0); else await st.delete(k); })]);
  return { Z, an, T };
}
const CTS = new Map();// Verknüpfungszeit je Name (ändert sich praktisch nie; die 10 angezeigten werden immer frisch gelesen)
async function neueste() {
  if (NEUE.d && Date.now() - NEUE.t < 2000) return NEUE.d;
  const st = getStore({ name: "muscheln", consistency: "strong" }), es = getStore({ name: "erfolge", consistency: "strong" });
  const [C, spiele, D] = await Promise.all([liste(st, "c/"), liste(st, "x/spiel/"), zuletztDa(st)]);
  const o = C.map(k => k.slice(2)).filter(n => n !== "test.muschel" && (BEWOHNER.has(n) || n === "echter.alex") && !CTS.has(n)); for (let j = 0; j < o.length; j += 200) await Promise.all(o.slice(j, j + 200).map(async n => { const t = (js(await st.get("c/" + n)) || {}).ts || 0; if (t) CTS.set(n, t); }));
  const top = C.map(k => k.slice(2)).filter(n => CTS.has(n)).sort((a, b) => CTS.get(b) - CTS.get(a)).slice(0, 10);
  const out = await Promise.all(top.map(async n => { const { login, ...p } = await kurz(st, es, spiele, n); return { ...p, zuletzt: Math.max(p.seit, D.Z.get(n) || (login && Number(await st.get(login))) || 0), online: D.an.has(n) }; }));
  NEUE = { t: Date.now(), d: out }; return out;
}
let AKTIVE = { t: 0, d: null };
async function aktive() {
  if (AKTIVE.d && Date.now() - AKTIVE.t < 2000) return AKTIVE.d;
  const st = getStore({ name: "muscheln", consistency: "strong" }), es = getStore({ name: "erfolge", consistency: "strong" });
  const [{ Z, an, T }, spiele] = await Promise.all([zuletztDa(st), liste(st, "x/spiel/")]);
  if (Z.size < 10) { const LG = new Map(); for (const k of await buchKeys(st)) { const [, w, art, id] = k.split("/"); if (art === "login" && T.includes(id.slice(0, 10)) && !Z.has(w)) LG.set(w, k); } await viele([...LG], async ([w, k]) => Z.set(w, Number(await st.get(k)) || 0)); }
  const top = [...Z].sort((a, b) => an.has(b[0]) - an.has(a[0]) || b[1] - a[1]).slice(0, 10);
  const out = await Promise.all(top.map(async ([w, t]) => { const { login, ...p } = await kurz(st, es, spiele, w); return { ...p, zuletzt: t, online: an.has(w) }; }));
  AKTIVE = { t: Date.now(), d: out }; return out;
}
// Einmalig (Veröffentlichung nach 18.11., erneut nach 20.11. = voll-3, erneut nach 21.11. = voll-4, erneut nach 23.11. = voll-5): Statistik nochmal komplett zurücksetzen – läuft beim ersten Aufruf nach dem Deploy
let LEER2 = null, AUFR = "";
async function leeren2(store) {
  if (await store.get("x/bereinigt/voll-8")) return;// voll-8: erneut auf Wunsch (12.12.)
  await store.set("x/bereinigt/voll-2", String(Date.now())); await store.set("x/bereinigt/voll-3", String(Date.now())); await store.set("x/bereinigt/voll-4", String(Date.now())); await store.set("x/bereinigt/voll-5", String(Date.now())); await store.set("x/bereinigt/voll-6", String(Date.now())); await store.set("x/bereinigt/voll-7", String(Date.now())); await store.set("x/bereinigt/voll-8", String(Date.now()));
  for (const k of [...await liste(store, "s/"), ...await liste(store, "agg/")]) await store.delete(k);
}
// 🎯 24.12.: Hebel – gemerkte Maßnahmen unter hebel/<id> = {k, art, v, ab, text}
const darf = async req => (await sha(req.headers.get("x-pw") || "")) === PW_HASH || (req.headers.get("x-tok") || "") === (await sha(PW_HASH + ":merken"));
const marken = async store => (await Promise.all((await liste(store, "hebel/")).map(async k => { try { return { id: k.slice(6), ...JSON.parse(await store.get(k)) }; } catch (e) { return null; } }))).filter(x => x && x.k).sort((a, b) => a.t - b.t);
let HEB = { d: "", t: 0, P: null, A: null };
async function hebelDaten(store, tagDaten) {
  const heute = tag(), bis = tag(Date.now() - 864e5);
  if (HEB.d !== heute || Date.now() - HEB.t > 3600000) { const T = []; for (let i = 1; i <= 21; i++) { const d = tag(Date.now() - i * 864e5); if (d >= START) T.push(d); }
    const [K, W] = await Promise.all([buchKeys(getStore({ name: "muscheln", consistency: "strong" })), Promise.all(T.map(d => tagDaten(d)))]); HEB = { d: heute, t: Date.now(), P: lesen(K, bis), A: Object.fromEntries(T.map((d, i) => [d, W[i]])) }; }
  const M = await marken(store), gr = tag(Date.now() - 7 * 864e5), alt = M.filter(m => m.ab <= gr);// eine Maßnahme läuft 7 Tage, erst danach kommt der nächste Vorschlag
  return { tag: heute, bis, hebel: hebel(HEB.P, HEB.A, bis, alt), reich: reich(alt), wirkung: wirkung(HEB.P, HEB.A, bis, [...M].reverse().slice(0, 12).concat(FEST)), aktiv: M.filter(m => m.ab > gr).map(m => [m.k, m.art, m.id]) };
}
/* 🎬 28.12. (Alex): „Fürs nächste Video“ – jeden Abend 21 Uhr (Berlin) 10 Spieler, die seit mindestens 7 Tagen nicht da waren.
   Festgeschrieben unter "vl/<Tag>" = [[Name, letzter Tag], …]. Wer in den letzten 14 Tagen schon drauf stand, kommt erst wieder dran, wenn sonst niemand übrig ist.
   Zuerst, wer am meisten gespielt hat. Wer inzwischen wieder da war, bekommt beim Anzeigen zurück: 1. Nach 60 Tagen gelöscht */
export function videoWahl(P, stich, frueher, darf = () => true) {
  const ab = new Date(Date.parse(stich + "T12:00:00Z") - 7 * 864e5).toISOString().slice(0, 10), pkt = p => 3 * Math.min(p.logins, 10) + 2 * Math.min(p.aufgaben, 15) + 1.5 * Math.min(p.erfolge, 20) + 2 * Math.min(p.kaeufe, 8) + 5 * Math.min(p.einladungen, 3) + (p.euro ? 15 : 0);
  return P.filter(p => p.letzter && p.letzter <= ab && darf(p.name.slice(1))).sort((a, b) => { const x = frueher.get(a.name) || "", y = frueher.get(b.name) || ""; return x < y ? -1 : x > y ? 1 : pkt(b) - pkt(a) || (a.name < b.name ? -1 : 1); }).slice(0, 10).map(p => [p.name, p.letzter]);
}
async function videoListe(store) {
  const n = Date.now(), stich = stunde(n) >= 21 ? tag(n) : tag(Date.parse(tag(n) + "T12:00:00Z") - 864e5), minus = (d, k) => new Date(Date.parse(d + "T12:00:00Z") - k * 864e5).toISOString().slice(0, 10);
  const [P, K, VB] = await Promise.all([spieler(), liste(store, "vl/"), brett(getStore({ name: "muscheln", consistency: "strong" }))]), amBrett = new Set(VB.map(x => x.n)); let L = js(await store.get("vl/" + stich));
  if (!L || !L.length) {
    const F = new Map(); for (const k of K.sort()) { const d = k.slice(3); if (d < minus(stich, 60)) { await store.delete(k); continue; } if (d >= minus(stich, 14) && d < stich) for (const [w] of js(await store.get(k)) || []) F.set(w, d); }
    L = videoWahl(P, stich, F, w => BEWOHNER.has(w) && !VERMISST_NIE.includes(w) && !amBrett.has(w)/* 🔎 nie gleichzeitig am Vermissten-Brett */ && !["test.muschel", "echter.alex", "alex.erklaert", "muscheltal"].includes(w)); if (L.length) await store.set("vl/" + stich, JSON.stringify(L));
  }
  const M = new Map(P.map(p => [p.name, p])), h = tag(n);
  return { stand: stich, liste: L.filter(([w]) => BEWOHNER.has(w.slice(1)) && !VERMISST_NIE.includes(w.slice(1))).map(([w, l]) => { const z = (M.get(w) || {}).letzter || l; return { name: w, tage: Math.round((Date.parse(h + "T12:00:00Z") - Date.parse(l + "T12:00:00Z")) / 864e5), zurueck: z > l ? 1 : 0 }; }) };
}
/* 🔎 28.12. (Alex): Vermissten-Brett am Muschelpalast (öffentlich: nur Name, Plattform und wie viele schon helfen). Zuerst steht die Video-Liste fest, dann füllt sich das Brett ohne diese Namen */
let VBC = { t: 0, v: null };
async function vermisstBrett(store) {
  if (VBC.v && Date.now() - VBC.t < 30000) return VBC.v;
  const st = getStore({ name: "muscheln", consistency: "strong" }), es = getStore({ name: "erfolge", consistency: "strong" }), IG = new Set(INSTA.map(x => String(x).toLowerCase()));
  const darfB = n => BEWOHNER.has(n) && !VERMISST_NIE.includes(n) && !["test.muschel", "echter.alex", "alex.erklaert", "muscheltal"].includes(n);
  const V = await videoListe(store), tabu = new Set(V.liste.map(x => x.name.slice(1)));
  const B = await auffuellen(st, es, spieler, tag(Date.now()), tabu, darfB);
  const letzt = B.map(x => tag(x.t)).sort().pop(), frisch = B.filter(x => tag(x.t) === letzt).length <= 5 ? letzt : "";// 30.12. (Alex): die zuletzt dazugekommenen Fälle tragen immer „NEU“ (nicht, wenn das ganze Brett neu ist)
  const L = await Promise.all(B.slice(0, BRETT).map(async x => ({ n: x.n, ...(tag(x.t) === frisch ? { neu: 1 } : {}), ...(IG.has(x.n) ? { ig: 1 } : {}), h: (await helfer(st, x.n)).length })));
  VBC = { t: Date.now(), v: { ok: true, brett: L, verl: (await verlassen(st)).map(x => ({ n: x.n, ...(IG.has(x.n) ? { ig: 1 } : {}) })) } }; return VBC.v;
}
/* 🔎 28.12. (Alex): Zahlen zum Vermissten-Brett für die Statistik-Seite (nur mit Passwort): wer hängt da, wer sucht, was wurde gelöst */
async function vermisstZahlen(store) {
  await vermisstBrett(store);
  const st = getStore({ name: "muscheln", consistency: "strong" }), h = tag(), ok = n => BEWOHNER.has(n) && n !== "test.muschel";
  const [B, E, Z] = await Promise.all([brett(st), liste(st, "x/vermerf/"), liste(st, "x/vermalt/")]);
  const W = await Promise.all(Z.map(async k => [k.slice(10), Number(await st.get(k)) || 0])), ZM = new Map(W), T = new Map(), F = [];
  for (const k of E) { const [, , von, r] = k.split("/"), n = r.slice(0, r.lastIndexOf("-")); if (!ok(von)) continue; T.set(von, (T.get(von) || 0) + 1); F.push({ von, n, t: ZM.get(n) || 0 }); }
  return { brett: await Promise.all(B.map(async x => ({ n: x.n, tage: Math.round((Date.parse(h + "T12:00:00Z") - Date.parse(x.l + "T12:00:00Z")) / 864e5), h: (await helfer(st, x.n)).filter(ok) }))),
    zurueck: W.length, geloest: F.length, taler: F.length * 2 * LOHN, faelle: F.sort((a, b) => b.t - a.t).slice(0, 10), top: [...T].sort((a, b) => b[1] - a[1]).slice(0, 5) };
}
export default async (req) => {
  const store = getStore({ name: "statistik", consistency: "strong" });
  if (!LEER2) LEER2 = leeren2(store).catch(() => { LEER2 = null; });
  await LEER2;
  if (req.method === "POST") {
    let d = {}; try { const t = await req.text(); if (t.length > 30000) return json({ ok: false }, 413); d = JSON.parse(t); } catch (e) { return json({ ok: false }, 400); }
    if (d.hebel !== undefined) {// 🎯 „Mache ich“ merken oder wieder entfernen – nur für den Betreiber
      if (!(await darf(req))) return json({ fehler: "Passwort" }, 403);
      if (d.hebel === "weg") { const id = String(d.id || ""); if (!/^[a-z0-9-]{3,40}$/.test(id)) return json({ ok: false }, 400); await store.delete("hebel/" + id); return json({ ok: true }); }
      const k = String(d.k || ""), art = d.art === "spiel" ? "spiel" : "aussen", v = Math.max(0, Math.min(50, Math.floor(Number(d.v) || 0))); if (!HEBEL.includes(k)) return json({ ok: false }, 400);
      const id = k + "-" + art + "-" + tag(); await store.set("hebel/" + id, JSON.stringify({ k, art, v, ab: tag(Date.now() + 864e5), text: massText(k, art, v, String(d.tat || "")), t: Date.now() })); return json({ ok: true, id });
    }
    // 🔎 24.12.: gesuchter, nicht gefundener Name → "nf/<name>" = {a: Anzahl, e: zuerst, z: zuletzt, o: wo}; keine Angabe, wer gesucht hat; höchstens 1500 Namen
    if (d.nf !== undefined) {
      const n = String(d.nf).toLowerCase(), o = ["oben", "willkommen", "pass"].includes(d.o) ? d.o : "oben"; if (!/^(?=.*[a-z])[a-z0-9._]{3,24}$/.test(n) || BEWOHNER.has(n)) return json({ ok: false });
      let v = null; try { v = JSON.parse((await store.get("nf/" + n)) || "null"); } catch (e) {}
      if (!v && (await liste(store, "nf/")).length >= 1500) return json({ ok: false });
      await store.set("nf/" + n, JSON.stringify({ a: Math.min(9999, ((v && v.a) || 0) + 1), e: (v && v.e) || Date.now(), z: Date.now(), o })); return json({ ok: true });
    }
    // 🦫 25.12.: Fragen, auf die Cappy keine Antwort wusste → "cf/<Prüfsumme>" = {q, a: Anzahl, e, z, s: Spielbezug}; ohne Namen, höchstens 800 Fragen, nach 30 Tagen gelöscht
    // 🔑 26.12.: „PIN zurücksetzen“ – Einmal-Code für 24 Stunden; bis er benutzt wird, gilt die alte PIN weiter. Gespeichert wird nur der Fingerabdruck des Codes
    if (d.pinreset !== undefined) {
      if (!(await darf(req))) return json({ fehler: "Passwort" }, 403);
      const n = String(d.pinreset).trim().toLowerCase().replace(/^@/, ""); if (!/^[a-z0-9._]{1,40}$/.test(n) || n === "echter.alex") return json({ ok: false, grund: "name" });
      const st = getStore({ name: "muscheln", consistency: "strong" }); if (!(await st.get("c/" + n))) return json({ ok: false, grund: "frei" });
      for (const k of await liste(st, "x/pinreset/")) { let v = null; try { v = JSON.parse(await st.get(k)); } catch (e) {} if (!v || v.bis < Date.now()) await st.delete(k); }
      const Z = "ABCDEFGHJKMNPQRSTUVWXYZ23456789", code = Array.from({ length: 6 }, () => Z[randomInt(Z.length)]).join("");
      await st.set("x/pinreset/" + n, JSON.stringify({ h: createHash("sha256").update(n + "|" + code).digest("hex"), bis: Date.now() + 864e5, v: 0 }));
      return json({ ok: true, n, code });
    }
    if (d.cfweg !== undefined) { if (!(await darf(req))) return json({ fehler: "Passwort" }, 403); const id = String(d.cfweg); if (!/^[a-f0-9]{24}$/.test(id)) return json({ ok: false }, 400); await store.delete("cf/" + id); return json({ ok: true }); }
    // 🦫 25.12.: „Oft gefragt“ → "cq/<Prüfsumme>" = {q: vorbereitete Frage, a: Anzahl, g: davon selbst getippt, z}; nur bekannte Fragen, nie der eigene Text, 90 Tage nach der letzten Frage gelöscht
    if (d.cq !== undefined) {
      const q = String(d.cq); if (!Object.hasOwn(CPFRAGEN, q)) return json({ ok: false });
      const k = "cq/" + createHash("sha256").update(q).digest("hex").slice(0, 24); let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {}
      await store.set(k, JSON.stringify({ q, a: Math.min(99999, ((v && v.a) || 0) + 1), g: Math.min(99999, ((v && v.g) || 0) + (d.g ? 1 : 0)), z: Date.now() })); return json({ ok: true });
    }
    // 📩 25.12.: „An dich verwiesen“ → "cv/<Zeit>-<Zufall>" = {g: half|antwort, q: Frage (leer = Persönliches weggelassen oder Vorschlag angetippt), f: erkannte Frage, a: Cappys vorbereitete Antwort, z}; ohne Namen, höchstens 400, nach 30 Tagen gelöscht
    if (d.cvweg !== undefined) { if (!(await darf(req))) return json({ fehler: "Passwort" }, 403); const id = String(d.cvweg); if (!/^\d{13}-[a-f0-9]{8}$/.test(id)) return json({ ok: false }, 400); await store.delete("cv/" + id); return json({ ok: true }); }
    if (d.cv !== undefined) {
      const f = String(d.f || ""); if (!["half", "antwort"].includes(d.cv) || (f && !Object.hasOwn(CPFRAGEN, f)) || (d.cv === "antwort" && !f)) return json({ ok: false });
      let q = String(d.q || "").normalize("NFC").replace(/@\S+/g, "…").replace(/[^\p{L}\p{N} ?!.,'’…-]/gu, " ").replace(/\s+/g, " ").trim().slice(0, 120); if (/\d{4,}|(?:\d[ .-]?){6,}/.test(q)) q = "";
      if (!q && !f) return json({ ok: false });
      const a = f ? String(d.a || "").replace(/[\u0000-\u0009\u000b-\u001f<>]/g, " ").slice(0, 260) : "";
      if ((await liste(store, "cv/")).length >= 400) return json({ ok: false });
      await store.set("cv/" + Date.now() + "-" + createHash("sha256").update(q + f + Math.random()).digest("hex").slice(0, 8), JSON.stringify({ g: d.cv, q, f, a, z: Date.now() })); return json({ ok: true });
    }
    if (d.cf !== undefined) {
      const q = String(d.cf).normalize("NFC").replace(/@\S+/g, "…").replace(/[^\p{L}\p{N} ?!.,'’…-]/gu, " ").replace(/\s+/g, " ").trim().slice(0, 100), n = q.toLowerCase().replace(/[^\p{L}\p{N} ]/gu, "").replace(/\s+/g, " ").trim();
      if (n.length < 4 || !/\p{L}{2}/u.test(n) || /\d{4,}|(?:\d[ .-]?){6,}/.test(q)) return json({ ok: false });
      const id = createHash("sha256").update(n).digest("hex").slice(0, 24); let v = null; try { v = JSON.parse((await store.get("cf/" + id)) || "null"); } catch (e) {}
      const G = new Set((v && v.g) || []); if (d.b && ["iPhone", "iPad", "Android", "Mac", "Windows"].includes(d.g)) G.add(d.g);/* 🔧 b = Fehlermeldung, g = Gerätearten */
      if (!v && (await liste(store, "cf/")).length >= (d.b ? 1200 : 800)) return json({ ok: false });
      await store.set("cf/" + id, JSON.stringify({ q: (v && v.q) || q, a: Math.min(9999, ((v && v.a) || 0) + 1), e: (v && v.e) || Date.now(), z: Date.now(), s: d.s ? 1 : 0, ...(d.b || (v && v.b) ? { b: 1, g: [...G] } : {}) })); return json({ ok: true });
    }
    const sid = String(d.sid || ""); if (!/^[a-z0-9]{8,40}$/.test(sid)) return json({ ok: false }, 400);
    const s = sauber(d); await store.set("s/" + tag(s.t0 || Date.now()) + "/" + sid, JSON.stringify(s));
    return json({ ok: true });
  }
  if (new URL(req.url).searchParams.get("brett")) return new Response(JSON.stringify(await vermisstBrett(store)), { headers: { "content-type": "application/json", "cache-control": "public, max-age=0, must-revalidate", "netlify-cdn-cache-control": "public, s-maxage=60" } });
  // Auswertung nur mit Passwort
  if ((await sha(req.headers.get("x-pw") || "")) !== PW_HASH && (req.headers.get("x-tok") || "") !== (await sha(PW_HASH + ":merken"))) return json({ fehler: "Passwort" }, 403);// 10.12.: gemerkter Schlüssel (angemeldet bleiben)
  // Einmalig (18.11.): Testkäufe aus der Statistik entfernen – Kauf-Schritte (Haken, zur Bezahlung, bezahlt/abgebrochen, Fehler)
  // der Testtage 17./18.11. löschen und die Tagessummen neu berechnen lassen, als hätte es die Testkäufe nie gegeben
  // Einmalig (18.11.): Statistik komplett zurücksetzen – Start mit echten Besuchern (Testphase hinter der Zugangssperre zählt nicht)
  if (!(await store.get("x/bereinigt/voll-1"))) {
    for (const k of [...await liste(store, "s/"), ...await liste(store, "agg/")]) await store.delete(k);
    await store.set("x/bereinigt/voll-1", String(Date.now())); await store.set("x/bereinigt/testkauf-1", String(Date.now()));
  }
  if (!(await store.get("x/bereinigt/testkauf-1"))) {
    const TEST = /^(pak_haken|pak_kasse.*|pak_fehler|kauf_ok|kauf_abbruch)$/;
    for (const d of ["2026-11-17", "2026-11-18"]) {
      for (const k of await liste(store, "s/" + d + "/")) { const v = JSON.parse((await store.get(k)) || "null"); if (!v || !v.ereignisse) continue; let geaendert = false; for (const e of Object.keys(v.ereignisse)) if (TEST.test(e)) { delete v.ereignisse[e]; geaendert = true; } if (geaendert) await store.set(k, JSON.stringify(v)); }
      await store.delete("agg/" + d);
    }
    await store.set("x/bereinigt/testkauf-1", String(Date.now()));
  }
  // 🟢 23.12.: wer gerade spielt (?jetzt=1) – letzte Meldung höchstens 2,5 Min. alt; Älteres wird dabei aufgeräumt
  if (new URL(req.url).searchParams.get("jetzt")) {
    const st = getStore({ name: "muscheln", consistency: "strong" }), n = Date.now(), L = [];
    await Promise.all((await liste(st, "x/hier/")).map(async k => { let a = null; try { a = JSON.parse((await st.get(k)) || "null"); } catch (e) {} if (a && n - a.t < 150000) L.push({ name: "@" + k.slice(7), seit: a.s, bereich: a.o }); else if (!a || n - a.t > 6e5) { if (a && n - a.t < 1728e5) await st.set("x/zul/" + tag(a.t) + "/" + k.slice(7), String(a.t)); await st.delete(k); } }));
    return json({ jetzt: L.sort((a, b) => a.seit - b.seit) });
  }
  if (new URL(req.url).searchParams.get("verm")) return json(await vermisstZahlen(store));
  if (new URL(req.url).searchParams.get("wuensche")) {// 🏮 Wunsch-Laternen: alle Wünsche, neueste zuerst (nur mit Passwort)
    const st = getStore({ name: "muscheln", consistency: "strong" }), L = (await Promise.all((await liste(st, "x/lat/")).map(async k => { const v = js(await st.get(k)); return v ? { n: k.split("/")[3], tag: k.split("/")[2], t: v.t, w: v.w } : null; }))).filter(x => x && x.n !== "test.muschel").sort((a, b) => b.t - a.t);
    return json({ wuensche: L });
  }
  if (new URL(req.url).searchParams.get("video")) return json(await videoListe(store));
  if (new URL(req.url).searchParams.get("nichtgefunden")) {// 🔎 neueste zuerst; nach 30 Tagen gelöscht; da = inzwischen eingezogen
    const L = []; await Promise.all((await liste(store, "nf/")).map(async k => { let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (!v || Date.now() - v.z > 30 * 864e5) return store.delete(k); L.push({ n: k.slice(3), ...v, da: BEWOHNER.has(k.slice(3)) }); }));
    const bau = await Promise.all((await liste(getStore("muscheln"), "x/bau/")).map(async k => { let B = {}; try { B = JSON.parse((await getStore("muscheln").get(k)) || "{}"); } catch (e) {} return { n: k.slice(6), ts: B.ts || 0, q: B.q || "", da: BEWOHNER.has(k.slice(6)) }; }));// 🔨 Hütten im Bau
    return json({ nichtgefunden: L.sort((a, b) => b.z - a.z), bau: bau.sort((a, b) => b.ts - a.ts) });
  }
  if (new URL(req.url).searchParams.get("cappy")) {// 🦫 offene Fragen: häufigste zuerst
    const L = []; await Promise.all((await liste(store, "cf/")).map(async k => { let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (!v || Date.now() - v.z > 30 * 864e5) return store.delete(k); L.push({ id: k.slice(3), ...v }); }));
    const Q = []; await Promise.all((await liste(store, "cq/")).map(async k => { let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (!v || Date.now() - v.z > 90 * 864e5) return store.delete(k); Q.push({ ...v, v: CPFRAGEN[v.q] || 0 }); }));
    const V = []; await Promise.all((await liste(store, "cv/")).map(async k => { let v = null; try { v = JSON.parse((await store.get(k)) || "null"); } catch (e) {} if (!v || Date.now() - v.z > 30 * 864e5) return store.delete(k); V.push({ id: k.slice(3), ...v }); }));
    return json({ verwiesen: V.sort((a, b) => b.z - a.z), gefragt: Q.sort((a, b) => b.a - a.a || b.z - a.z), cappy: L.sort((a, b) => b.a - a.a || b.z - a.z) });
  }
  { const un = new URL(req.url).searchParams.get("user"); if (un) return json(await einUser(un.trim().toLowerCase().replace(/^@/, ""))); }
  if (new URL(req.url).searchParams.get("namen")) return json({ namen: [...BEWOHNER].filter(n => n !== "test.muschel"), insta: INSTA });
  if (new URL(req.url).searchParams.get("neueste")) return json({ neueste: await (new URL(req.url).searchParams.get("neueste") === "aktiv" ? aktive() : neueste()) });
  const u = new URL(req.url), gestern = u.searchParams.get("gestern") === "1", tageN = gestern ? 2 : Math.max(1, Math.min(360, Number(u.searchParams.get("tage")) || 7)), heute = tag();
  const out = { tage: [], gesamt: null };
  const alle = [];
  const tagListe = []; for (let i = tageN - 1; i >= (gestern ? 1 : 0); i--) tagListe.push(tag(Date.now() - i * 864e5));
  const sp = u.searchParams.get("spieler") ? Promise.all([spieler(), echtgeld(tageN, gestern ? heute : ""), gpRang(), codeListe(), einladungen().catch(() => null)]) : null;// läuft gleichzeitig mit den Tagen
  const TD = new Map(), tagDaten = d => { if (!TD.has(d)) TD.set(d, tagRechnen(d)); return TD.get(d); }, tagRechnen = async d => {
    if (d !== heute) { const c = await store.get("agg/" + d); if (c) { const o = JSON.parse(c); if ((o.qk && (o.ka || d < "2026-12-20")) || d < "2026-12-12") return o; } }// ältere Tagessummen ohne „je Quelle“ einmal neu rechnen
    const A = auswerten(await sitzungen(store, d));
    if (d < tag(Date.now() - 864e5) || (d < heute && stunde(Date.now()) >= 3)) await store.set("agg/" + d, JSON.stringify(A));// Tagessumme erst ab 3 Uhr festschreiben (Besuche über Mitternacht zählen dann ganz mit)
    return A;
  };
  if (u.searchParams.get("hebel")) return json(await hebelDaten(store, tagDaten));
  const neSrv = neServer(getStore({ name: "muscheln", consistency: "strong" })).catch(() => ({})), ergeb = await Promise.all(tagListe.map(tagDaten));
  tagListe.forEach((d, i) => { out.tage.push({ tag: d, ...ergeb[i] }); alle.push(ergeb[i]); });
  // Summe über den Zeitraum
  const G = { sitzungen: 0, seiten: {}, sicht: 0, geraet: {}, quelle: {}, bereiche: {}, ereignisse: {}, orte: {}, heat: {}, ende: {}, endeNach: {}, endeLetzt: {}, endeStunde: Array(24).fill(0), stunden: Array(24).fill(0), zoom: {}, konto: 0, aktiv: 0, trichter: {}, premium: {}, qk: {}, kurz: 0, lang: 0 };
  for (const A of alle) { G.sitzungen += A.sitzungen; G.sicht += A.sicht; G.kurz += A.kurz; G.lang += A.lang; G.konto += A.konto; G.aktiv += A.aktiv || 0; for (const k of ["geraet", "quelle", "bereiche", "ereignisse", "orte", "heat", "ende", "endeNach", "endeLetzt", "zoom", "trichter", "premium", "seiten"]) add(G[k], A[k] || {}); A.stunden.forEach((v, i) => G.stunden[i] += v); (A.endeStunde || []).forEach((v, i) => G.endeStunde[i] += v); }
  G.dauerSchnitt = G.sitzungen ? Math.round(G.sicht / G.sitzungen) : 0;
  for (const A of alle) for (const [k, v] of Object.entries(A.qk || {})) G.qk[k] = add(G.qk[k] || {}, v);
  { const N = await neSrv; tagListe.forEach((d, i) => { if (d < "2026-12-25") return; const E = ergeb[i].ereignisse || {}; for (const [t, n] of Object.entries(N[d] || {})) { const m = E["ne_mit_" + t] || 0, da = E["ne_da_" + t] || 0, mit = Math.max(m, n); add(G.ereignisse, { ["ne_mit_" + t]: mit - m, ["ne_da_" + t]: Math.max(da, mit) - da }); } }); }
  out.gesamt = G;
  if (sp) { const [a, b, gp, cl, ein] = await sp; out.einladungen = ein; out.spieler = a; out.echtgeld = b; out.gpRang = gp; out.codes = cl; out.aktivReihe = AKTR; try { out.vergleich = await vergleich(store, tageN, gestern, tagDaten, b, a); } catch (e) { out.vergleich = null; } }
  // Aufräumen laut Datenschutzerklärung: Einzelwerte älter als 14 Monate löschen (Tagessummen "agg/" bleiben)
  if (AUFR !== heute) { AUFR = heute; const mk = "x/aufgeraeumt/" + heute; if (!(await store.get(mk))) { await store.set(mk, "1"); for (let i = 425; i < 455; i++) for (const k of await liste(store, "s/" + tag(Date.now() - i * 864e5) + "/")) await store.delete(k); } }// 10.12.: nur 1× am Tag statt bei jedem Aufruf
  return json(out);
};
export const config = { path: "/api/stat" };
