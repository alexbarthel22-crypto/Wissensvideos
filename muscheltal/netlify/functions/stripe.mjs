// Taler-Pakete mit Echtgeld (Stripe Checkout).
// POST {act:"checkout", name, token, paket} → sichere Stripe-Bezahlseite (Kartendaten berühren muscheltal.de nie).
// POST von Stripe (Webhook, signiert) → Gutschrift erst nach bestätigter Zahlung; Erstattung/Rückbuchung zieht die Muschel-Taler wieder ab.
// Geheime Schlüssel nur in Netlify (Umgebungsvariablen): STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET – nie im Code.
import { getStore } from "@netlify/blobs";
import { mitMarken } from "../lib/bewegung.mjs";
import { BEWOHNER } from "../lib/bewohner.mjs";
import { SHOP, HAUSTIER_AN } from "../lib/shop.mjs";
import { unerlaubt } from "../lib/wortfilter.mjs";
// 🐾 27.12.: „Dein eigenes Haustier“ (1,99 €, nie mit Rabatt). Gezeichnet wird von Hand nach den Fotos; Schalter: „angebot“ in daten/haustiere.json
export const HAUSTIER_CENT = 199;
const haustierAn = () => HAUSTIER_AN || process.env.HAUSTIER_TEST === "1";
const heuteBerlin = () => new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin" }).format(new Date());

export const PAKETE = {
  p150: { cent: 199, muscheln: 130 },// 20.12.: alle Pakete +10 % Muschel-Taler (auf volle 10 gerundet); 27.12.: 1,99 € +5, 4,99 € +10; 29.12.: alle rund +13 % (zweite Aufgaben-Runde)
  p250: { cent: 299, muscheln: 210 },
  p450: { cent: 499, muscheln: 360 },
  p800: { cent: 799, muscheln: 600 },
  p1100: { cent: 999, muscheln: 780 },
  p1750: { cent: 1499, muscheln: 1250 },
  start: { cent: 399, muscheln: 375, einmal: true },// Startangebot: nur einmal je Name
};
// alte Mengen (vor dem 20.12., 27.12. und 29.12.) – damit frühere Käufe in der Statistik dem richtigen Paket zugeordnet werden
export const PAKETE_ALT = { p150: [100, 110, 115], p250: [160, 180], p450: [280, 310, 320], p800: [480, 530], p1100: [630, 690], p1750: [1000, 1100], start: [300, 330] };
// 🎉 Follower-Rabatt (22.12.): 10 % auf alle Echtgeld-Preise, freigeschaltet per Knopf im Shop
export const nachlass = (cent) => Math.round(cent * .9);
const SEITE = "https://muscheltal.de";
const API = () => process.env.STRIPE_API_BASE || "https://api.stripe.com";
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const hex = (b) => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("");
async function sha(s) { return hex(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s))); }
async function hmac(key, msg) { const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]); return hex(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(msg))); }
const gleich = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };

// Stripe-Signatur prüfen (Header „Stripe-Signature: t=…,v1=…“, höchstens 5 Minuten alt)
async function signaturOk(roh, kopf, geheim) {
  if (!kopf || !geheim) return false;
  const teile = Object.fromEntries(kopf.split(",").map(x => x.split("=")).map(([k, ...v]) => [k, v.join("=")]));
  const v1 = kopf.split(",").filter(x => x.startsWith("v1=")).map(x => x.slice(3));
  const t = Number(teile.t);
  if (!t || Math.abs(Date.now() / 1000 - t) > 300 || !v1.length) return false;
  const soll = await hmac(geheim, t + "." + roh);
  return v1.some(s => gleich(s, soll));
}
// Buchung genau einmal (fester Schlüssel b/<name>/<art>/<kennung>/<betrag>, wie im Kontobuch der Taler-Konten)
async function buchen(store, nm, art, id, betrag) {
  const pre = "b/" + nm + "/" + art + "/" + id + "/";
  if ((await store.list({ prefix: pre })).blobs.length) return false;
  await store.set(pre + betrag, String(Date.now()));
  return true;
}

// Umsatzsteuer: Preise sind Endpreise inkl. 19 % USt. Damit Beleg und Rechnung den Steuersatz und -betrag ausweisen
// (Kleinbetragsrechnung, § 33 UStDV), wird einmalig ein inklusiver Steuersatz bei Stripe angelegt und gemerkt (je Live/Test).
async function ustSatz(store) {
  const modus = String(process.env.STRIPE_SECRET_KEY || "").includes("_live_") ? "live" : "test", k = "x/stripe/ust/" + modus;
  const da = await store.get(k); if (da) return da;
  const auth = { authorization: "Bearer " + process.env.STRIPE_SECRET_KEY };
  try {
    const l = await (await fetch(API() + "/v1/tax_rates?active=true&inclusive=true&limit=100", { headers: auth })).json();
    let t = (l.data || []).find(x => x.percentage === 19 && x.inclusive && x.country === "DE");
    if (!t) t = await (await fetch(API() + "/v1/tax_rates", { method: "POST", headers: { ...auth, "content-type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ display_name: "USt", description: "Umsatzsteuer Deutschland 19 % (im Preis enthalten)", percentage: "19", inclusive: "true", country: "DE", jurisdiction: "DE", tax_type: "vat" }) })).json();
    if (t && t.id) { await store.set(k, t.id); return t.id; }
  } catch (e) {}
  return null;// im Fehlerfall trotzdem verkaufen (dann ohne Steuerausweis)
}

// 💝 23.12.: Erfolge fürs Bezahlen (einmalig, ohne Muschel-Taler): „Rückenwind“ = erster Echtgeld-Kauf (Gegenstand, Set, Muschel-Taler), „Leuchtfeuer“ = freiwillige Spende – bekommt immer, wer bezahlt hat
const rueckenwind = (store, n) => erfolgGeben(store, n, "RUECKENWIND");
async function erfolgGeben(store, n, k) {
  try {
    if (!/^[a-z0-9._]{1,40}$/.test(n || "")) return;
    const es = getStore("erfolge"), ep = "e/" + n + "/" + k + "/";
    if (!(await es.list({ prefix: ep })).blobs.length) { await es.set(ep + Date.now(), "1"); await store.set("x/erfmeld/" + n + "/" + k, "1"); }
  } catch (e) {}// darf eine Gutschrift nie verhindern
}

export default async (req) => {
  if (req.method !== "POST") return json({ fehler: "Nur POST" }, 405);
  const store = mitMarken(getStore({ name: "muscheln", consistency: "strong" }));
  const roh = await req.text();
  const sig = req.headers.get("stripe-signature");

  // --- Webhook von Stripe ---
  if (sig) {
    if (!(await signaturOk(roh, sig, process.env.STRIPE_WEBHOOK_SECRET))) return json({ fehler: "Signatur" }, 400);
    const ev = JSON.parse(roh), o = ev.data && ev.data.object || {};
    if ((ev.type === "checkout.session.completed" || ev.type === "checkout.session.async_payment_succeeded") && o.payment_status === "paid") {
      // 💝 Freiwillige Spende (Payment Link, Betrag frei): Erfolg „Leuchtfeuer“, ohne Muschel-Taler. Kennung „ut-<Name in Hex>“
      const ut = /^ut-((?:[0-9a-f]{2}){1,40})$/.exec(String(o.client_reference_id || ""));
      if (o.payment_link) {
        const un = ut ? ut[1].match(/../g).map(x => String.fromCharCode(parseInt(x, 16))).join("") : "";
        const kenn = /^[a-z0-9._]{1,40}$/.test(un) && BEWOHNER.has(un);
        /* 💛 26.12.: für die Statistik (eigener Kasten, zählt nicht zum Umsatz der Käufe): x/unterst/<Stripe-Kennung> = {nm, cent, t, zur} */
        if (o.amount_total > 0 && /^[A-Za-z0-9_]{5,120}$/.test(o.id || "") && !(await store.get("x/unterst/" + o.id))) { await store.set("x/unterst/" + o.id, JSON.stringify({ nm: kenn ? un : "", cent: o.amount_total, t: (Number(o.created) || 0) * 1000 || Date.now(), zur: 0 })); if (o.payment_intent) await store.set("x/unterstpi/" + o.payment_intent, o.id); }
        if (!(o.amount_total > 0) || !kenn) return json({ ok: true, grund: "ohne Name" });
        await erfolgGeben(store, un, "LEUCHTFEUER");
        return json({ ok: true });
      }
      const nm = String((o.metadata && o.metadata.name) || "").toLowerCase();
      const rab = !!(o.metadata && o.metadata.rabatt === "1"), preis = (x) => rab ? nachlass(x) : x;
      // 🐾 Eigenes Haustier: Auftrag für die Statistik merken (x/haustier/<Stripe-Kennung> = {nm, tier, cent, t, zur})
      if (o.metadata && o.metadata.haustier === "1") {
        if (!/^[a-z0-9._]{1,40}$/.test(nm) || o.amount_total !== HAUSTIER_CENT || !/^[A-Za-z0-9_]{5,120}$/.test(o.id || "")) return json({ ok: false, grund: "daten" });
        if (await store.get("x/haustier/" + o.id)) return json({ ok: true, grund: "schon" });
        await rueckenwind(store, nm);
        await store.set("x/haustier/" + o.id, JSON.stringify({ nm, tier: String(o.metadata.tier || "").slice(0, 16), cent: o.amount_total, t: (Number(o.created) || 0) * 1000 || Date.now(), zur: 0 }));
        await store.set("x/htkauf/" + nm + "/" + o.id, "1");// 🏅 „Herzenstier“ beim nächsten Laden
        if (o.payment_intent) await store.set("x/euro/" + o.payment_intent, JSON.stringify({ nm, m: 0, cent: o.amount_total, sid: o.id, von: nm, haustier: true }));
        return json({ ok: true });
      }
      // 💎 Sonderangebot (Seltenheit Einzigartig, je Person 1×): Item statt Muschel-Taler gutschreiben
      const itId = o.metadata && o.metadata.item, itm = itId && SHOP.items[itId], setD = itId && (SHOP.bundles || {})[itId];
      if (setD) {// 🎁 Komplettset: alle Gegenstände auf einmal (je Person nur, was noch fehlt)
        const setC = preis(setD.cent || 0);
        if (!nm || !setD.cent || o.amount_total !== setC) return json({ ok: false, grund: "daten" });
        await rueckenwind(store, nm);
        const ks = (await store.list({ prefix: "b/" + nm + "/kauf/" })).blobs.map(b => b.key), n = setD.items.length;
        const heute = heuteBerlin(); let i = 0, rest = setC;
        for (const id of setD.items) { const teil = i === 0 ? setC - Math.floor(setC / n) * (n - 1) : Math.floor(setC / n); i++;
          if (!ks.some(k => k.includes("-" + id + "/"))) await buchen(store, nm, "kauf", heute + "-" + id, 0);
          await store.set("x/sonder/" + id + "/" + nm, JSON.stringify({ nm, cent: teil, t: Date.now(), set: itId, first: i === 1, setCent: setC })); rest -= teil; }
        if (o.payment_intent) await store.set("x/euro/" + o.payment_intent, JSON.stringify({ nm, m: 0, cent: setC, sid: o.id, von: nm, item: itId }));
        return json({ ok: true });
      }
      if (itId) {
        if (!nm || !itm || !itm[4] || o.amount_total !== preis(itm[4])) return json({ ok: false, grund: "daten" });
        if ((await store.list({ prefix: "b/" + nm + "/kauf/" })).blobs.some(b => b.key.includes("-" + itId + "/"))) return json({ ok: true, grund: "schon" });// jeder Gegenstand nur 1× je Person
        await rueckenwind(store, nm);
        await buchen(store, nm, "kauf", heuteBerlin() + "-" + itId, 0);
        if (o.payment_intent) await store.set("x/euro/" + o.payment_intent, JSON.stringify({ nm, m: 0, cent: preis(itm[4]), sid: o.id, von: nm, item: itId }));
        await store.set("x/sonder/" + itId + "/" + nm, JSON.stringify({ nm, cent: preis(itm[4]), t: Date.now() }));// für die Statistik
        return json({ ok: true });
      }
      const p = PAKETE[o.metadata && o.metadata.paket];
      if (!nm || !p || o.amount_total !== preis(p.cent)) return json({ ok: false, grund: "daten" });
      await rueckenwind(store, String((o.metadata && o.metadata.kaeufer) || "").toLowerCase() || nm);// beim Verschenken: wer bezahlt hat; vor der Gutschrift, damit beides zusammen ankommt
      const neu = await buchen(store, nm, "euro", o.id, p.muscheln);
      if (neu && rab) await store.set("x/rabatt/" + o.id + "/" + preis(p.cent), "1");// für die Statistik: tatsächlich bezahlter Preis
      const von = String((o.metadata && o.metadata.kaeufer) || "").toLowerCase();
      if (neu && von && von !== nm) await store.set("x/geschenkt/" + nm + "/" + o.id, JSON.stringify({ von, m: p.muscheln, t: Date.now() }));// Empfänger sieht es beim nächsten Besuch
      if (p.einmal) await store.set("x/start/" + nm, o.id);
      if (o.payment_intent) await store.set("x/euro/" + o.payment_intent, JSON.stringify({ nm, m: p.muscheln, cent: preis(p.cent), sid: o.id, von: von || nm }));
      return json({ ok: true });
    }
    // Erstattung oder Rückbuchung: Muschel-Taler (anteilig) wieder abziehen – auch ins Minus
    if (ev.type === "charge.refunded" || ev.type === "charge.dispute.created") {
      const pi = o.payment_intent;
      const k = pi && JSON.parse((await store.get("x/euro/" + pi)) || "null");
      if (!k) {
        const us = pi && await store.get("x/unterstpi/" + pi), u = us && JSON.parse((await store.get("x/unterst/" + us)) || "null");
        if (u) { await store.set("x/unterst/" + us, JSON.stringify({ ...u, zur: ev.type === "charge.refunded" ? Math.min(u.cent, o.amount_refunded || 0) : u.cent })); return json({ ok: true }); }
        return json({ ok: true, grund: "unbekannt" });
      }
      { const zur = ev.type === "charge.refunded" ? Math.min(k.cent, o.amount_refunded || 0) : k.cent; if (zur !== k.zur) await store.set("x/euro/" + pi, JSON.stringify({ ...k, zur })); }// 📱 für den App-Balken (weg.mjs)
      if (k.haustier) { const hk = "x/haustier/" + k.sid, h = JSON.parse((await store.get(hk)) || "null"); if (h) await store.set(hk, JSON.stringify({ ...h, zur: ev.type === "charge.refunded" ? Math.min(h.cent, o.amount_refunded || 0) : h.cent })); if (h && (ev.type !== "charge.refunded" || (o.amount_refunded || 0) >= h.cent)) await store.delete("x/htkauf/" + h.nm + "/" + k.sid); return json({ ok: true, haustier: true }); }
      const anteil = ev.type === "charge.refunded" ? Math.min(1, (o.amount_refunded || 0) / k.cent) : 1;
      if (k.item) {// 💎 Sonderangebot/Komplettset zurück: Items entziehen, Ausrüstung abnehmen
        if (anteil >= .99) {
          const ids = ((SHOP.bundles || {})[k.item] || {}).items || [k.item];
          for (const id of ids) {
          await store.delete("x/sonder/" + id + "/" + k.nm).catch(() => {});
          for (const b of (await store.list({ prefix: "b/" + k.nm + "/kauf/" })).blobs) if (b.key.includes("-" + id + "/")) await store.delete(b.key);
          try { const a = JSON.parse((await store.get("a/" + k.nm)) || "{}"), sl = SHOP.items[id] && SHOP.items[id][1]; if (sl && a[sl] === id) { delete a[sl]; await store.set("a/" + k.nm, JSON.stringify(a)); const al = JSON.parse((await store.get("x/ausruestung")) || "{}"); if (Object.keys(a).length) al[k.nm] = a; else delete al[k.nm]; await store.set("x/ausruestung", JSON.stringify(al)); } } catch (e) {}
          }
        }
        return json({ ok: true, item: true });
      }
      const m = Math.round(k.m * anteil);
      if (m > 0) await buchen(store, k.nm, "euro-zurueck", pi, -m);
      return json({ ok: true });
    }
    return json({ ok: true, ignoriert: ev.type });
  }

  // --- Bezahlseite für einen Taler-Paket-Kauf öffnen ---
  let d = {}; try { d = JSON.parse(roh || "{}"); } catch (e) {}
  if (d.act !== "checkout") return json({ fehler: "Aktion" }, 400);
  const name = String(d.name || "").trim().toLowerCase(), nm = name.replace(/^@/, "");
  if (!/^@[a-z0-9._]{1,40}$/.test(name) || !BEWOHNER.has(nm)) return json({ fehler: "Name" }, 400);
  const ht = d.haustier === true, tier = ht ? String(d.tier || "").normalize("NFC").replace(/\s+/g, " ").trim() : "";
  if (ht && !haustierAn()) return json({ fehler: "Item" }, 400);
  if (ht && (!tier || tier.length > 16 || !/^[\p{L}\p{N} .'\-!?]+$/u.test(tier))) return json({ fehler: "Tiername", grund: "zeichen" }, 400);
  if (ht && unerlaubt(tier)) return json({ fehler: "Tiername", grund: "wort" }, 400);
  const setD = d.item ? (SHOP.bundles || {})[String(d.item)] : null;
  const itm = setD ? ["set", "", 10, 0, setD.cent, setD.name] : d.item ? SHOP.items[String(d.item)] : null, itId = itm ? String(d.item) : "";
  if (ht && (d.item || d.paket || d.an)) return json({ fehler: "Paket" }, 400);
  if (d.item && (!itm || !itm[4])) return json({ fehler: "Item" }, 400);
  if (itm && SHOP.bis && Date.now() > Date.parse(SHOP.bis)) return json({ fehler: "abgelaufen" }, 410); // Sonderangebote nur bis zum Datum in daten/shop.json → sonder_bis
  const p0 = ht ? { cent: HAUSTIER_CENT, muscheln: 0 } : itm ? { cent: itm[4], muscheln: 0, item: itId } : PAKETE[d.paket];
  if (!p0) return json({ fehler: "Paket" }, 400);
  const rabatt = d.rabatt === true && !ht, p = rabatt ? { ...p0, cent: nachlass(p0.cent) } : p0;
  // Beanspruchung, Startangebot und Steuersatz gleichzeitig prüfen/laden (schneller zur Bezahlseite)
  const [cRoh, schonStart, hash, ustVorab] = await Promise.all([store.get("c/" + nm), p.einmal ? store.get("x/start/" + nm) : null, sha(String(d.token || "")), process.env.STRIPE_SECRET_KEY ? ustSatz(store) : null]);
  const c = JSON.parse(cRoh || "null");
  if (!c || (c.h !== hash && !(c.hs || []).includes(hash))) return json({ fehler: "Nicht beansprucht" }, 403);
  if (p.einmal && schonStart) return json({ fehler: "Startangebot schon genutzt" }, 409);
  // 🎁 Geschenk: Käufer zahlt, ein anderer Bewohner bekommt die Muschel-Taler (nicht beim Startangebot)
  const an = String(d.an || "").trim().toLowerCase().replace(/^@/, "");
  if (itm && an) return json({ fehler: "Sonderangebot nur für dich selbst" }, 400);
  if (itm && (await store.list({ prefix: "b/" + nm + "/kauf/" })).blobs.some(b => (setD ? setD.items.some(id => b.key.includes("-" + id + "/")) : b.key.includes("-" + itId + "/")))) return json({ fehler: "Schon im Besitz" }, 409);// jeder Gegenstand nur 1× je Person
  if (an) { if (p.einmal) return json({ fehler: "Startangebot nur für dich selbst" }, 400); if (an === nm || !/^[a-z0-9._]{1,40}$/.test(an) || !BEWOHNER.has(an)) return json({ fehler: "Empfänger" }, 400); }
  const ziel = an || nm, zielName = "@" + ziel;
  // Zustimmung zur sofortigen Ausführung + Kenntnis vom Verlust des Widerrufsrechts (§ 356 Abs. 5 BGB) ist Pflicht
  if (d.zustimmung !== true) return json({ fehler: "Zustimmung fehlt" }, 400);
  const zeit = new Date().toISOString();
  if (!process.env.STRIPE_SECRET_KEY) return json({ fehler: "Bezahlung noch nicht eingerichtet" }, 503);
  const f = new URLSearchParams({
    mode: "payment", locale: "de", submit_type: "pay",
    "line_items[0][quantity]": "1",
    "line_items[0][price_data][currency]": "eur",
    "line_items[0][price_data][unit_amount]": String(p.cent),
    "line_items[0][price_data][product_data][name]": itm ? itm[5] + (setD ? " – Komplettset (" + setD.items.length + " Einzigartig-Gegenstände)" : " (Einzigartig)") + " – Muschel-Tal" : p.muscheln.toLocaleString("de-DE") + " Muschel-Taler – Muschel-Tal",
    "line_items[0][price_data][product_data][description]": itm ? (setD ? "Digitale Gegenstände der Seltenheit Einzigartig für " : "Digitaler Gegenstand der Seltenheit Einzigartig für ") + name + " (sofort freigeschaltet, ohne Geldwert, nicht übertragbar)" : an ? "🎁 Geschenk: virtuelle Muschel-Taler für " + zielName + " von " + name + " (sofort gutgeschrieben, ohne Geldwert, nicht übertragbar)" : "Virtuelle Muschel-Taler für " + name + " (sofort gutgeschrieben, ohne Geldwert, nicht übertragbar)",
    client_reference_id: ziel,
    "metadata[name]": ziel, "metadata[paket]": itm ? "" : d.paket, "metadata[kaeufer]": nm,
    "payment_intent_data[metadata][name]": ziel, "payment_intent_data[metadata][paket]": itm ? "" : d.paket, "payment_intent_data[metadata][kaeufer]": nm,
    ...(itm ? { "metadata[item]": itId, "payment_intent_data[metadata][item]": itId } : {}),
    ...(rabatt ? { "metadata[rabatt]": "1", "payment_intent_data[metadata][rabatt]": "1" } : {}),
    "metadata[zustimmung]": zeit, "payment_intent_data[metadata][zustimmung]": zeit,
    "custom_text[submit][message]": "Du hast ausdrücklich verlangt, dass wir vor Ablauf der Widerrufsfrist mit der Ausführung beginnen (sofortige Gutschrift bzw. Freischaltung), und bestätigt, dass du dadurch dein Widerrufsrecht verlierst. Es gelten unsere AGB: muscheltal.de/agb.html",
    // Bestätigung auf dauerhaftem Datenträger: Rechnung per E-Mail mit Vertragsinhalt und Zustimmung (§ 312f Abs. 3 BGB)
    "invoice_creation[enabled]": "true",
    "invoice_creation[invoice_data][description]": itm ? itm[5] + " (digitaler Gegenstand, Seltenheit Einzigartig) für das Taler-Konto " + zielName + " auf muscheltal.de – sofort freigeschaltet." : p.muscheln.toLocaleString("de-DE") + " Muschel-Taler (virtuelle Spielwährung) für das Taler-Konto " + zielName + (an ? " (Geschenk von " + name + ")" : "") + " auf muscheltal.de – sofort gutgeschrieben.",
    "invoice_creation[invoice_data][custom_fields][0][name]": "Taler-Konto",
    "invoice_creation[invoice_data][custom_fields][0][value]": an ? zielName + " (Geschenk)" : name,
    "invoice_creation[invoice_data][custom_fields][1][name]": "Umsatzsteuer",
    "invoice_creation[invoice_data][custom_fields][1][value]": "Preis inkl. 19 % USt",
    "invoice_creation[invoice_data][footer]": "Bestätigung: Du hast am " + zeit.slice(0, 10) + " ausdrücklich verlangt, dass wir vor Ablauf der Widerrufsfrist mit der Ausführung des Vertrags beginnen (sofortige Gutschrift der Muschel-Taler bzw. Freischaltung des digitalen Gegenstands), und bestätigt, dass du dadurch mit Beginn der Ausführung dein Widerrufsrecht verlierst. Das Widerrufsrecht ist mit der Gutschrift bzw. Freischaltung erloschen (§ 356 Abs. 5 BGB). Muschel-Taler und Gegenstände haben keinen Geldwert und sind nicht übertragbar. Es gelten die AGB mit Widerrufsbelehrung: https://muscheltal.de/agb.html – Alcaba UG (haftungsbeschränkt), Grelckstr. 23a, 22529 Hamburg, HRB 180374, USt-IdNr. DE351239794.",
    success_url: SEITE + "/?kauf=ok&sid={CHECKOUT_SESSION_ID}" + (itm ? "&item=" + itId : ""),// Stripe setzt die Kauf-Nummer ein (für die Feier nach der Gutschrift)
    cancel_url: SEITE + "/?kauf=abbruch",
  });
  if (ht) {// 🐾 eigene Texte: wird erst nach den Fotos gezeichnet, nicht sofort freigeschaltet
    f.set("line_items[0][price_data][product_data][name]", "Dein eigenes Haustier „" + tier + "“ – Muschel-Tal");
    f.set("line_items[0][price_data][product_data][description]", "Wir zeichnen dein Tier nach deinen Fotos für " + name + " (digital, ohne Geldwert, nicht übertragbar). Fertig spätestens 1 Tag, nachdem deine Fotos da sind.");
    for (const v of ["metadata", "payment_intent_data[metadata]"]) { f.set(v + "[haustier]", "1"); f.set(v + "[tier]", tier); f.delete(v + "[paket]"); }
    f.set("custom_text[submit][message]", "Du hast ausdrücklich verlangt, dass wir vor Ablauf der Widerrufsfrist mit der Ausführung beginnen, und bestätigt, dass du dadurch dein Widerrufsrecht verlierst. Es gelten unsere AGB: muscheltal.de/agb.html");
    f.set("invoice_creation[invoice_data][description]", "Eigenes Haustier „" + tier + "“ (digital, nach deinen Fotos gezeichnet) für " + name + " auf muscheltal.de – fertig spätestens 1 Tag nach Eingang der Fotos.");
    f.set("invoice_creation[invoice_data][footer]", f.get("invoice_creation[invoice_data][footer]").replace(" (sofortige Gutschrift der Muschel-Taler bzw. Freischaltung des digitalen Gegenstands)", "").replace(" Das Widerrufsrecht ist mit der Gutschrift bzw. Freischaltung erloschen (§ 356 Abs. 5 BGB).", " Das Widerrufsrecht erlischt mit Beginn der Ausführung (§ 356 Abs. 5 BGB)."));
    f.set("success_url", SEITE + "/?kauf=ok&sid={CHECKOUT_SESSION_ID}&item=haustier");
  }
  const ust = ustVorab;
  if (ust) f.set("line_items[0][tax_rates][0]", ust);
  const r = await fetch(API() + "/v1/checkout/sessions", { method: "POST", headers: { authorization: "Bearer " + process.env.STRIPE_SECRET_KEY, "content-type": "application/x-www-form-urlencoded" }, body: f });
  const s = await r.json().catch(() => ({}));
  if (!r.ok || !s.url) return json({ fehler: "Stripe", info: s.error && s.error.message }, 502);
  return json({ ok: true, url: s.url });
};
export const config = { path: "/api/stripe" };
